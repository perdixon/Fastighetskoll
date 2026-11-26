"""Spelar in en produktdemo av Prevento-prototypen som MP4.

Kör:  pip install playwright imageio-ffmpeg
      python demo/record_demo.py

Skriptet startar en lokal webbserver för repot, klickar igenom prototypen i Chrome
(med textremsor och en synlig muspekare), fångar skärmen via Chrome DevTools och
kodar till demo/Prevento_demo.mp4 (1920x1080, 30 fps).
"""
import asyncio
import base64
import functools
import http.server
import pathlib
import shutil
import subprocess
import sys
import tempfile
import threading
import time

import imageio_ffmpeg
from playwright.async_api import async_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / 'demo' / 'Prevento_demo.mp4'
SRT = ROOT / 'demo' / 'Prevento_demo.srt'
MANUS = ROOT / 'demo' / 'manus.md'
PORT = 8765
BASE = f'http://127.0.0.1:{PORT}'
H = f'{BASE}/mockups/html/'
D = f'{BASE}/demo/'
VIEW = {'width': 1536, 'height': 864}   # x 1.25 = 1920 x 1080
DSF = 1.25
FPS = 30

# Textremsa, muspekare och klickring. Körs i varje sida (bara toppfönstret).
OVERLAY = r"""
(() => {
  if (window.top !== window.self) return;
  const init = () => {
    if (document.getElementById('demo-cap')) return;
    const st = document.createElement('style');
    st.textContent = `
      .pv-demobar{display:none!important}
      html{scroll-behavior:auto!important}
      #demo-cap{position:fixed;left:50%;bottom:36px;transform:translateX(-50%) translateY(8px);max-width:1080px;width:max-content;
        background:rgba(15,26,23,.95);color:#EFF2EC;border-radius:20px;padding:16px 26px 18px;z-index:2147483646;
        opacity:0;transition:opacity 250ms cubic-bezier(.2,.7,.2,1),transform 250ms cubic-bezier(.2,.7,.2,1);pointer-events:none}
      #demo-cap.on{opacity:1;transform:translateX(-50%)}
      #demo-cap .ch{display:flex;align-items:center;gap:8px;font:600 14px/18px Inter,Arial,sans-serif;color:#C8F25A;margin-bottom:6px;letter-spacing:.02em}
      #demo-cap .ch::before{content:"";width:9px;height:9px;border-radius:50%;background:#C8F25A}
      #demo-cap .tx{font:600 24px/32px 'Space Grotesk',Arial,sans-serif;letter-spacing:-0.01em}
      #demo-cur{position:fixed;left:0;top:0;width:30px;height:30px;z-index:2147483647;pointer-events:none;
        filter:drop-shadow(0 2px 3px rgba(15,26,23,.35))}
      .demo-ring{position:fixed;width:16px;height:16px;margin:-8px 0 0 -8px;border-radius:50%;border:3px solid #C8F25A;
        box-shadow:0 0 0 1px #0F1A17;z-index:2147483645;pointer-events:none;animation:demoring 500ms cubic-bezier(.2,.7,.2,1) forwards}
      @keyframes demoring{to{width:56px;height:56px;margin:-28px 0 0 -28px;opacity:0}}`;
    document.head.appendChild(st);
    const lk = document.createElement('link');
    lk.rel = 'stylesheet';
    lk.href = 'https://fonts.googleapis.com/css2?family=Inter:wght@400;600&family=Space+Grotesk:wght@600&display=swap';
    document.head.appendChild(lk);
    const cap = document.createElement('div');
    cap.id = 'demo-cap';
    cap.innerHTML = '<div class="ch"></div><div class="tx"></div>';
    document.body.appendChild(cap);
    const cur = document.createElement('div');
    cur.id = 'demo-cur';
    cur.innerHTML = '<svg width="30" height="30" viewBox="0 0 30 30"><path d="M5 3 L5 24 L10.5 18.8 L14.4 27 L18 25.4 L14.2 17.4 L21.6 17.2 Z" fill="#fff" stroke="#0F1A17" stroke-width="1.8" stroke-linejoin="round"/></svg>';
    cur.style.transform = `translate(${window.__cx || -60}px, ${window.__cy || -60}px)`;
    document.body.appendChild(cur);
  };
  window.__cap = (ch, tx) => {
    init();
    const c = document.getElementById('demo-cap');
    if (!tx) { c.classList.remove('on'); return; }
    const swap = () => { c.querySelector('.ch').textContent = ch || ''; c.querySelector('.tx').textContent = tx; c.classList.add('on'); };
    if (c.classList.contains('on')) { c.classList.remove('on'); setTimeout(swap, 260); } else swap();
  };
  window.__cur = (x, y) => {
    init();
    window.__cx = x; window.__cy = y;
    document.getElementById('demo-cur').style.transform = `translate(${x - 5}px, ${y - 3}px)`;
  };
  window.__glide = (x, y, ms) => new Promise(res => {
    init();
    const x0 = window.__cx ?? x, y0 = window.__cy ?? y, t0 = performance.now();
    const ease = t => t < .5 ? 4*t*t*t : 1 - Math.pow(-2*t + 2, 3) / 2;
    const step = now => {
      const t = Math.min(1, (now - t0) / ms), e = ease(t);
      window.__cur(x0 + (x - x0) * e, y0 + (y - y0) * e);
      t < 1 ? requestAnimationFrame(step) : res();
    };
    requestAnimationFrame(step);
  });
  window.__ring = (x, y) => {
    const r = document.createElement('div');
    r.className = 'demo-ring'; r.style.left = x + 'px'; r.style.top = y + 'px';
    document.body.appendChild(r); setTimeout(() => r.remove(), 600);
  };
  window.__scroll = (y, ms) => new Promise(res => {
    const y0 = window.scrollY, t0 = performance.now();
    const max = document.documentElement.scrollHeight - innerHeight;
    y = Math.max(0, Math.min(max, y));
    const ease = t => t < .5 ? 4*t*t*t : 1 - Math.pow(-2*t + 2, 3) / 2;
    const step = now => {
      const t = Math.min(1, (now - t0) / ms);
      window.scrollTo(0, y0 + (y - y0) * ease(t));
      t < 1 ? requestAnimationFrame(step) : res();
    };
    requestAnimationFrame(step);
  });
  if (document.readyState !== 'loading') init(); else document.addEventListener('DOMContentLoaded', init);
})();
"""


def serve():
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    handler = functools.partial(Quiet, directory=str(ROOT))
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', PORT), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


class Recorder:
    def __init__(self, page, cdp):
        self.page, self.cdp = page, cdp
        self.frames = []          # (timestamp, jpeg bytes)
        self.cx, self.cy = VIEW['width'] * 0.62, VIEW['height'] * 0.62
        self.offset, self.stopped_at = 0.0, None   # klipper bort laddningstid mellan sidor
        self.caps = []                              # (videotid, kapitel, text)
        self.end_ts = None
        cdp.on('Page.screencastFrame', self._frame)

    def _frame(self, p):
        self.frames.append((p['metadata']['timestamp'] - self.offset, base64.b64decode(p['data'])))
        asyncio.ensure_future(self.cdp.send('Page.screencastFrameAck', {'sessionId': p['sessionId']}))

    async def start(self):
        if self.stopped_at is not None:
            self.offset += max(0.0, time.time() - self.stopped_at - 0.15)
            self.stopped_at = None
        await self.cdp.send('Page.startScreencast', {'format': 'jpeg', 'quality': 92,
                                                     'maxWidth': 1920, 'maxHeight': 1080, 'everyNthFrame': 1})

    async def stop(self):
        try:
            await self.cdp.send('Page.stopScreencast')
        except Exception:
            pass
        if self.stopped_at is None:
            self.stopped_at = time.time()

    async def ready(self):
        await self.page.wait_for_load_state('networkidle')
        await self.page.evaluate('document.fonts.ready')
        await self.page.evaluate(f'__cur({self.cx}, {self.cy})')
        await self.start()

    async def goto(self, url):
        await self.stop()
        await self.page.goto(url)
        await self.ready()

    def now(self):
        return time.time() - self.offset

    async def cap(self, ch, tx=None):
        self.caps.append((self.now(), ch, tx))
        await self.page.evaluate('([c, t]) => __cap(c, t)', [ch, tx])

    async def hold(self, ms):
        await self.page.wait_for_timeout(ms)

    async def center(self, loc):
        b = await loc.bounding_box()
        return b['x'] + b['width'] / 2, b['y'] + b['height'] / 2

    async def glide(self, loc, ms=700, dx=0, dy=0):
        x, y = await self.center(loc)
        x, y = x + dx, y + dy
        await asyncio.gather(self.page.evaluate('([x, y, ms]) => __glide(x, y, ms)', [x, y, ms]),
                             self.page.mouse.move(x, y, steps=max(2, ms // 30)))
        self.cx, self.cy = x, y

    async def glide_xy(self, x, y, ms=700):
        await asyncio.gather(self.page.evaluate('([x, y, ms]) => __glide(x, y, ms)', [x, y, ms]),
                             self.page.mouse.move(x, y, steps=max(2, ms // 30)))
        self.cx, self.cy = x, y

    async def ring(self):
        await self.page.evaluate('([x, y]) => __ring(x, y)', [self.cx, self.cy])
        await self.hold(180)

    async def click(self, loc, ms=700, real=True):
        await self.glide(loc, ms)
        await self.hold(150)
        await self.ring()
        if real:
            await self.page.mouse.click(self.cx, self.cy)

    async def scroll_to(self, selector, offset=90, ms=1100):
        y = await self.page.evaluate(
            '([s, o]) => document.querySelector(s).getBoundingClientRect().top + scrollY - o', [selector, offset])
        await self.page.evaluate('([y, ms]) => __scroll(y, ms)', [y, ms])
        await self.hold(150)

    async def scroll_by(self, dy, ms=1100):
        await self.page.evaluate('([dy, ms]) => __scroll(scrollY + dy, ms)', [dy, ms])
        await self.hold(150)


async def demo(r: Recorder):
    p = r.page

    # 1. Titelkort
    await r.goto(D + 'card.html?k=intro')
    await p.evaluate('__cur(-80, -80)')
    await r.hold(4200)

    # 2. Logga in
    await r.goto(H + 'Login.html')
    await r.cap('Prevento', 'Prevento gör sensorer, förbrukning och väder till klara besked om vad som behöver göras.')
    await r.hold(3200)
    await r.click(p.locator('input[name=email]'))
    await p.locator('input[name=email]').press_sequentially('maria@exempel.se', delay=55)
    await r.click(p.locator('#pw'), ms=450)
    await p.locator('#pw').press_sequentially('hemligt1', delay=55)
    await r.hold(300)
    await r.glide(p.locator('#login button[type=submit]'), 600)
    await r.ring()
    await r.stop()
    async with p.expect_navigation():
        await p.mouse.click(r.cx, r.cy)
    await r.ready()

    # 3. Startsidan: risker att agera på
    await r.cap('Startsidan', 'Startsidan visar direkt det viktigaste: kyla är på väg, och en värmepump ligger i riskzonen.')
    await r.glide(p.locator('.alert h2'), 900)
    await r.hold(3600)
    await r.glide(p.locator('.alert .btn-primary'), 600)
    await r.ring()
    await r.scroll_to('#agera', offset=24, ms=1200)
    await r.cap('Risker att agera på', 'Varje risk i klartext: vad det gäller, vad det kostar att agera nu och vad det kostar att vänta.')
    rows = p.locator('#risk-list .risk')
    await r.glide(rows.nth(0).locator('.what b'), 800)
    await r.hold(1600)
    await r.glide(rows.nth(0).locator('.cost'), 700)
    await r.hold(1800)
    await r.glide(rows.nth(1).locator('.what b'), 700)
    await r.hold(1500)
    await r.click(rows.nth(0).locator('[data-done]'), 800)
    await r.cap('Risker att agera på', 'Klart med ett klick. Listan och siffrorna uppdateras direkt.')
    await r.hold(2800)
    await r.click(p.locator('.tabs button[data-f=auto]'), 800)
    await r.cap('Autopiloten', 'De två största riskerna har autopiloten redan hanterat: service är bokad till fredag.')
    await r.hold(4200)
    await r.click(p.locator('.tabs button[data-f=you]'), 600)
    await r.hold(600)

    # 4. Fastigheter och tidiga tecken
    await r.scroll_to('#props-h', offset=100, ms=1300)
    await r.cap('Dina fastigheter', 'Fastigheterna rangordnas efter förväntad kostnad. Låg datatäckning visas som osäkerhet, inte som låg risk.')
    trs = p.locator('#props-body tr')
    await r.glide(trs.nth(0).locator('.bar-wrap'), 800)
    await r.hold(2600)
    await r.glide(trs.nth(2).locator('.bar-wrap'), 700)
    await r.hold(2600)
    await r.scroll_to('#ep-h', offset=100, ms=1200)
    await r.cap('Tidiga tecken', 'Elpatronen går allt oftare. Det är ett tidigt tecken på att värmepumpen håller på att ge upp.')
    box = await p.locator('#ep-chart').bounding_box()
    y = box['y'] + box['height'] * 0.55
    await r.glide_xy(box['x'] + box['width'] * 0.08, y, 700)
    await r.glide_xy(box['x'] + box['width'] * 0.97, y, 3200)
    await r.hold(1800)

    # 5. Riskmodellen
    await r.scroll_to('#props-h', offset=100, ms=900)
    link = p.locator('a[href="PlusRisk.html"]').first
    await r.glide(link, 700)
    await r.ring()
    await r.stop()
    async with p.expect_navigation():
        await p.mouse.click(r.cx, r.cy)
    await r.ready()
    await r.cap('Riskmodell', 'Risk = sannolikhet × konsekvens. Sensorerna ger sannolikheten, komponent, väder och historik ger konsekvensen.')
    await r.glide(p.get_by_text('Kvarngatan 12', exact=True).first, 900)
    await r.hold(3800)
    await r.scroll_by(820, 1300)
    await r.cap('Riskmodell', 'Heatmapen visar var risken sitter: värme står för två tredjedelar av den förväntade kostnaden.')
    await r.hold(4200)

    # 6. Samma fel, olika väder
    await r.goto(D + 'stage.html?p=VaderMild,VaderKallt&l=%2B8%C2%B0%20ute,!%E2%88%9214%C2%B0%20ute')
    await r.cap('Väder', 'Samma fel, olika väder. Vid +8° kan det vänta två dagar. Vid −14° är det akut.')
    await r.hold(2500)
    kallt = p.frame_locator('iframe[name=ph1]')
    await r.glide(kallt.get_by_text('Ring jouren'), 1000)
    await r.hold(3600)

    # 7. Larmet i mobilen och felanmälan
    await r.goto(D + 'stage.html?p=Larm')
    await r.cap('Larm i mobilen', 'Larmet kommer i mobilen: vad som händer, hur bråttom det är och vad det kostar.')
    larm = p.frame_locator('iframe[name=ph0]')
    await r.glide(larm.get_by_text('Vad kostar det?'), 900)
    await r.hold(3000)
    await r.glide(larm.get_by_text('Skapa felanmälan'), 800)
    await r.ring()
    await r.hold(500)
    await r.goto(H + 'Arenden.html')
    await r.cap('Felanmälan', 'Felanmälan skapas automatiskt i fastighetssystemet, med sensorns underlag.')
    await r.glide(p.get_by_text('Från sensorn', exact=False).first, 1000)
    await r.hold(4200)

    # 8. Autopilot
    await r.goto(H + 'AutoInstallning.html')
    await r.cap('Autopilot', 'Med autopiloten agerar Prevento själv, inom en fullmakt som du bestämmer.')
    await r.glide_xy(VIEW['width'] * 0.5, VIEW['height'] * 0.45, 900)
    await r.hold(3200)
    await r.scroll_by(700, 1400)
    await r.cap('Autopilot', 'Inköp kräver alltid ditt godkännande. Allt loggas och rapporteras till dig.')
    await r.hold(3800)
    await r.goto(D + 'stage.html?p=AutoGodkann')
    await r.cap('Autopilot', 'Går en åtgärd över gränsen frågar autopiloten dig. Ett klick i mobilen räcker.')
    godk = p.frame_locator('iframe[name=ph0]')
    await r.glide(godk.get_by_text('Godkänn', exact=True).first, 1000)
    await r.hold(800)
    await r.ring()
    await r.hold(2600)

    # 9. Slutkort
    await r.goto(D + 'card.html?k=outro')
    await p.evaluate('__cur(-80, -80)')
    await r.hold(5200)
    r.end_ts = r.now()
    r.caps.append((r.end_ts, None, None))
    await r.stop()


def encode(frames, out, end_ts):
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    tmp = pathlib.Path(tempfile.mkdtemp(prefix='prevento_demo_'))
    lines = []
    for i, (ts, data) in enumerate(frames):
        f = tmp / f'f{i:05d}.jpg'
        f.write_bytes(data)
        nxt = frames[i + 1][0] if i + 1 < len(frames) else end_ts
        dur = min(max(nxt - ts, 0.001), 8.0)
        lines += [f"file '{f.as_posix()}'", f'duration {dur:.4f}']
    lines.append(f"file '{(tmp / f'f{len(frames) - 1:05d}.jpg').as_posix()}'")
    (tmp / 'list.txt').write_text('\n'.join(lines), encoding='utf-8')
    cmd = [ff, '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', str(tmp / 'list.txt'),
           '-vf', f'fps={FPS},scale=1920:1080:flags=lanczos:in_range=pc:out_range=tv,format=yuv420p',
           '-color_range', 'tv',
           '-c:v', 'libx264', '-preset', 'slow', '-crf', '20', '-movflags', '+faststart', str(out)]
    subprocess.run(cmd, check=True)
    shutil.rmtree(tmp, ignore_errors=True)


async def main():
    srv = serve()
    async with async_playwright() as pw:
        browser = await pw.chromium.launch(channel='chrome', headless=True)
        ctx = await browser.new_context(viewport=VIEW, device_scale_factor=DSF, locale='sv-SE')
        await ctx.add_init_script(OVERLAY)
        page = await ctx.new_page()
        cdp = await ctx.new_cdp_session(page)
        r = Recorder(page, cdp)
        await demo(r)
        await browser.close()
    srv.shutdown()
    t0 = r.frames[0][0]
    print(f'{len(r.frames)} bildrutor, {r.end_ts - t0:.1f} s')
    encode(r.frames, OUT, r.end_ts)
    write_texts(r.caps, t0)
    print('Klar:', OUT)


def stamp(t, srt=True):
    t = max(0.0, t)
    h, m, s = int(t // 3600), int(t % 3600 // 60), t % 60
    return f'{h:02d}:{m:02d}:{s:06.3f}'.replace('.', ',') if srt else f'{m}:{int(s):02d}'


def write_texts(caps, t0):
    # Varje textremsa gäller tills nästa byte (eller tills den tas bort).
    segs = []
    for i, (t, ch, tx) in enumerate(caps):
        if not tx:
            continue
        end = next((c[0] for c in caps[i + 1:]), t + 4)
        segs.append((t - t0 + 0.25, end - t0, ch, tx))
    srt = []
    for n, (a, b, ch, tx) in enumerate(segs, 1):
        srt += [str(n), f'{stamp(a)} --> {stamp(b)}', tx, '']
    SRT.write_text(chr(10).join(srt), encoding='utf-8')
    md = ['# Prevento – manus till produktdemon', '',
          'Texterna nedan visas som textremsor i `Prevento_demo.mp4`. Tiderna gäller videon.',
          'Vill du lägga på en speakerröst: läs texten i lugnt tempo när remsan visas. '
          'Undertexter finns också som `Prevento_demo.srt`.', '',
          '| Tid | Avsnitt | Text |', '|---|---|---|',
          f'| 0:00 | Titel | Prevento – Know before it breaks. Prediktivt underhåll för mindre fastighetsbolag. |']
    for a, b, ch, tx in segs:
        md.append(f'| {stamp(a, False)} | {ch} | {tx} |')
    md.append(f'| {stamp(segs[-1][1], False)} | Slut | Stoppa felen innan de kostar. Prova prototypen: perdixon.github.io/Fastighetskoll |')
    md += ['', 'Videon spelas in automatiskt med `python demo/record_demo.py` '
           '(kräver `pip install playwright imageio-ffmpeg` och Google Chrome).', '']
    MANUS.write_text(chr(10).join(md), encoding='utf-8')


if __name__ == '__main__':
    asyncio.run(main())
