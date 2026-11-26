# Prevento – läs mig först

Det här paketet samlar allt som tagits fram om **Prevento**: en tjänst för prediktivt underhåll med IoT-sensorer, förbrukningsdata och AI, riktad till mindre fastighetsbolag. Tjänsten är tänkt att byggas av Hogia Fastighetssystem med djupast integration mot DinHyresvärd, men även fungera mot Vitec, Pythagoras och Pigello.

Allt material är koncept och mockups. Siffror i mockuperna är exempeldata om inget annat anges. Källor finns i `04_Kallor.md`.

## Innehåll

| Fil eller mapp | Vad den innehåller |
|---|---|
| `01_Koncept.md` | Hela konceptet: problem, målgrupp, nivåer, datakällor, sensorer, standarder, AI-koppling, riskmodell, väder, förbrukning, benchmarking, assistent, autopilot, onboarding, risker och öppna frågor. |
| `02_Berakningsmodell.md` | Alla formler, standardvärden och faktortabeller i klartext. |
| `03_Mockups.md` | Beskrivning av alla 26 vyer, sida för sida, samt färger och typsnitt som används. |
| `04_Kallor.md` | Källor med länkar för de fakta som används. |
| `berakningsmodell/Prevento_berakningsmodell.xlsx` | Kalkylen med tre flikar: Kundkalkyl, Larmmodell och Faktorer. Alla formler är levande. |
| `mockups/bilder/` | Skärmbilder (PNG) av alla vyer. Siffran först i filnamnet anger vilken sida vyn hör till. |
| `mockups/html/` | Alla vyer som fristående HTML-filer. Öppna `index.html` för att klicka runt. |
| `mockups/kallkod/` | Originalfilerna från designytan (`.dc.html`) och `canvas.json` med layout, sidor och anteckningar. |
| `demo/` | Pitch och produktdemo i en film (`Prevento_pitch_och_demo.mp4`), demon separat (`Prevento_demo.mp4`), manus med tider, undertexter och skriptet som spelar in videon automatiskt. |
| `design/` | Preventos styleguide v1.0 med logotyper, typsnitt och design tokens. Mockuperna i `mockups/html/` följer den. |

## Förslag på hur du startar i en ny Claude-konversation

Ladda upp hela mappen (eller zip-filen) och skriv till exempel:

> Det här är ett konceptpaket för Prevento, en tjänst för prediktivt underhåll för mindre fastighetsbolag. Läs `00_LAS_MIG_FORST.md` och `01_Koncept.md` först, titta sedan på bilderna i `mockups/bilder`. Jag vill att du hjälper mig att [ta fram en säljpresentation / skriva en kravspecifikation / bygga en prototyp / ta fram en affärsplan].

## Viktiga beslut hittills

1. **Enkelt för mindre bolag.** Inga grafer i grundnivån, bara klartext: vad är fel, hur bråttom är det, vad kostar det, vad ska jag göra.
2. **Tre nivåer.** Bas (larm och automatisk felanmälan), Plus (riskmodell, datakarta, inventering, assistent, benchmarking) och Autopilot (AI agerar inom en fullmakt och rapporterar till beställaren). Förbrukningsvakten (el, vatten, värme) kan vara ett instegserbjudande utan hårdvara.
3. **Risk = sannolikhet × konsekvens.** Sensorer och förbrukning ger sannolikheten. Komponent, väder och historik ger konsekvensen.
4. **Poolad data är kärnan.** Data från många fastighetsägare gör modellerna bättre för alla. Felanmälningarna i DinHyresvärd är facit, vilket få konkurrenter har.
5. **Låg datatäckning visas som osäkerhet, inte som låg risk.**
6. **Autopiloten har spärrar.** Inköp kräver alltid godkännande, ändringar i styrsystem är förvalt till "fråga först", akuta lägen leder alltid till arbetsorder och samtal, allt loggas.
7. **Risknivå styr arbetsordrar.** Kunden väljer på vilken nivå (Låg, Måttlig, Förhöjd, Hög) autopiloten skapar en arbetsorder, med möjlighet att skärpa vid kyla och sätta egen nivå per område.

## Länkar till originalen i Claude

- Designyta med alla mockups: https://claude.ai/artifact/B5XqgmCkEyjQiEt4u4pDaP
- Beräkningsmodell (kalkylark): https://claude.ai/artifact/XqHrhi61xnHBjgeVMrs6na

Länkarna fungerar bara för den som har fått dem delade.
