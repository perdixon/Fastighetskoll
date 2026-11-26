# Prevento

> Hackathon-koncept: prediktivt underhåll med IoT-sensorer, förbrukningsdata och AI för mindre fastighetsbolag.

**▶ [Klicka runt i prototypen](https://perdixon.github.io/Fastighetskoll/)** · [Alla vyer](https://perdixon.github.io/Fastighetskoll/mockups/html/index.html)

Mindre fastighetsbolag upptäcker oftast fel först när en hyresgäst ringer, och då är felet redan akut och dyrt. Prevento samlar data från sensorer, styrsystem, el-, vatten- och värmemätare, väderprognoser och felanmälningar och gör om den till klara besked: **vad håller på att gå sönder, hur bråttom är det, vad kostar det att vänta och vad ska jag göra.**

## Pitch och produktdemo

[![Se pitch och produktdemo (3:22)](demo/poster_pitch_och_demo.png)](https://perdixon.github.io/Fastighetskoll/demo/Prevento_pitch_och_demo.mp4)

Pitchen (med ljud) följd av en genomgång av prototypen med svenska textremsor, 3:22: [spela upp](https://perdixon.github.io/Fastighetskoll/demo/Prevento_pitch_och_demo.mp4) eller [ladda ner MP4](demo/Prevento_pitch_och_demo.mp4). Undertexter till demodelen finns i [`demo/Prevento_pitch_och_demo.srt`](demo/Prevento_pitch_och_demo.srt).

Bara demon (1:48, utan ljud): [spela upp](https://perdixon.github.io/Fastighetskoll/demo/Prevento_demo.mp4). Manus med tider finns i [`demo/manus.md`](demo/manus.md).

[![Risk – startsidan](mockups/bilder/0_Dashboard.png)](https://perdixon.github.io/Fastighetskoll/mockups/html/Dashboard.html)

<p align="center">
  <img src="mockups/bilder/1_Main.png" width="30%" alt="Hem">
  <img src="mockups/bilder/1_Larm.png" width="30%" alt="Larm i klartext">
  <img src="mockups/bilder/2_VaderKallt.png" width="30%" alt="Samma fel vid −14 °C">
</p>

*Allt material är koncept och mockups. Siffror, bolag och adresser i mockuperna är exempeldata.*

## Nivåer

| Nivå | Innehåll |
|---|---|
| **Förbrukningsvakt** (instegsnivå) | Larm från el-, vatten- och värmedata: rinnande toalett, öppet fönster, trött värmepump. Ingen hårdvara. |
| **Bas** | Larm i klartext, automatisk felanmälan, väderanpassad prioritet. |
| **Plus** | Riskmodell (sannolikhet × konsekvens), datakarta, inventering, AI-assistent, benchmarking. |
| **Autopilot** | AI:n agerar inom en fullmakt, skapar arbetsordrar och rapporterar till beställaren – med spärrar. |

## Mockups

28 vyer: inloggning och startsidan Risk plus 26 vyer på sex sidor. Börja på [inloggningen](https://perdixon.github.io/Fastighetskoll/mockups/html/Login.html). Se [`03_Mockups.md`](03_Mockups.md) för en beskrivning av varje vy.

| Grundflöde | Larm med väder | Onboarding |
|---|---|---|
| <img src="mockups/bilder/1_Arenden.png" alt="Ärenden"> | <img src="mockups/bilder/2_VaderPrognos.png" alt="Väderprognos"> | <img src="mockups/bilder/3_Onb2Komponenter.png" alt="Onboarding"> |

| Plus: risk och data | El och vatten | Autopilot |
|---|---|---|
| <img src="mockups/bilder/4_PlusRisk.png" alt="Riskmodell"> | <img src="mockups/bilder/5_ForbVakt.png" alt="Förbrukningsvakt"> | <img src="mockups/bilder/6_AutoInstallning.png" alt="Autopilot"> |

## Innehåll

| Fil eller mapp | Vad den innehåller |
|---|---|
| [`01_Koncept.md`](01_Koncept.md) | Hela konceptet: problem, målgrupp, nivåer, arkitektur, sensorer, riskmodell, väder, autopilot, risker och öppna frågor. |
| [`02_Berakningsmodell.md`](02_Berakningsmodell.md) | Formler, standardvärden och faktortabeller. |
| [`03_Mockups.md`](03_Mockups.md) | Alla vyer, färger och typsnitt. |
| [`04_Kallor.md`](04_Kallor.md) | Källor för de fakta som används. |
| [`berakningsmodell/`](berakningsmodell/) | Kalkylen (Excel) med flikarna Kundkalkyl, Larmmodell och Faktorer. |
| [`mockups/bilder/`](mockups/bilder/) | Skärmbilder av alla vyer. |
| [`mockups/html/`](mockups/html/) | Klickbar prototyp – öppna `index.html` lokalt eller via länken ovan. |
| [`mockups/kallkod/`](mockups/kallkod/) | Originalfilerna från designytan och `canvas.json` (i den gamla turkosa stilen). |
| [`demo/`](demo/) | Produktdemon som MP4, manus, undertexter och skriptet som spelar in den (`python demo/record_demo.py`). |
| [`design/`](design/) | Preventos styleguide: PDF, logotyper, typsnitt och design tokens för CSS, Figma och Tailwind. |

Bakgrund och viktiga beslut finns i [`00_LAS_MIG_FORST.md`](00_LAS_MIG_FORST.md).
