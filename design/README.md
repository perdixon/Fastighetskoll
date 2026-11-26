# Prevento – styleguide v1.0

Styleguiden beskriver Preventos visuella uttryck, samma som i pitchdecket, så att appens design kan anpassas.

## Innehåll

| Fil eller mapp | Vad den innehåller |
|---|---|
| `Prevento_styleguide.pdf` | Styleguiden: grunderna, logotyp, färger, typografi, komponenter, form, rörelse och tonläge. |
| `styleguide.html` | Samma styleguide som webbsida. |
| `tokens/tokens.css` | CSS-variabler med prefix `--pv-`, ljust tema som standard och mörkt tema via `data-theme="dark"`. |
| `tokens/tokens.json` | Samma värden i W3C Design Tokens-format, för Figma (Tokens Studio) och Style Dictionary. |
| `tokens/tailwind.config.js` | Tema för Tailwind. |
| `logo/` | Logotyper som SVG med vektoriserad text: på mörkt, på ljust, på lime, med tagline och en symbol för appikon. |
| `fonts/` | Space Grotesk och Inter som variabla typsnitt, med licens (SIL Open Font License). |

## Snabbstart

1. Läs in `tokens/tokens.css` först i appens stilmall.
2. Använd de semantiska variablerna (`--pv-bg`, `--pv-text`, `--pv-action-bg` med flera) i stället för hex-värden.
3. Ladda typsnitten från Google Fonts eller från mappen `fonts/`.

## Tre regler att komma ihåg

- Lime används bara för det som kräver ett klick, och aldrig som text på ljus bakgrund.
- Korall används bara för akuta lägen och kostnader.
- Status visas alltid med text, aldrig bara med färg.
