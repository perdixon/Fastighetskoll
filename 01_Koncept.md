# Fastighetskoll – koncept

## 1. Kort om idén

Mindre fastighetsbolag upptäcker oftast fel först när en hyresgäst ringer. Då är felet redan akut och dyrt. Fastighetskoll samlar data från sensorer, styrsystem, el-, vatten- och värmemätare, väderprognoser och felanmälningar, och gör om den till klara besked: vad håller på att gå sönder, hur bråttom är det, vad kostar det att vänta och vad ska jag göra.

Värdet växer med antalet kunder. Med data från många fastighetsägare lär sig modellerna hur komponenter beter sig innan de går sönder, och kunderna kan jämföra sig med liknande hus.

## 2. Målgrupp och grundprincip

- **Målgrupp:** mindre fastighetsbolag, ofta utan egen teknisk avdelning eller IT.
- **Grundprincip:** väldigt enkelt. Inga grafer i grundnivån. Klartext, en tydlig rekommendation och en knapp för att agera.
- **Mobil först** för ägaren eller fastighetsskötaren. Webb för översikt, inställningar och rapporter.

## 3. Nivåer och affärsmodell

| Nivå | Innehåll | Tanke |
|---|---|---|
| Förbrukningsvakt (instegsnivå) | Larm från el-, vatten- och värmedata: rinnande toalett, droppande kran, öppet fönster, trött värmepump. | Ingen hårdvara behövs om mätvärden per timme finns. Snabb nytta och bygger data i poolen. |
| Bas | Larm i klartext, automatisk felanmälan i DinHyresvärd, väderanpassad prioritet. | Låg månadskostnad per sensor eller komponent. |
| Plus | Riskmodell med matris och heatmap, datakarta med AI-koppling, inventering, AI-assistent, benchmarking. | Benchmarking är belöningen för att dela data. |
| Autopilot | AI:n agerar inom en fullmakt, skapar arbetsordrar och skickar rapporter till beställaren. | Prissätts mot förvaltarens tid snarare än antal sensorer. |

## 4. Arkitektur

```mermaid
flowchart TB
  subgraph Datakällor
    S[Sensorer<br/>vibration, temperatur, läckage]
    D[Styrsystem<br/>DUC och ÖS]
    M[Mätare<br/>el, vatten, värme]
    F[Felanmälningar<br/>facit för fel]
    P[Foton och besiktningar<br/>typskyltar, skador]
    V[Väder<br/>SMHI-prognos]
  end
  subgraph Plattform[Gemensam plattform, poolad och anonymiserad data]
    DM[Datamodell<br/>RealEstateCore eller Brick]
    KR[Komponentregister<br/>vad sitter var]
    AI[AI-modeller<br/>avvikelse, prognos, bild, koppling]
  end
  subgraph Tjänster
    T1[Larm och felanmälan]
    T2[Risk, benchmarking, assistent]
    T3[Autopilot och rapporter]
  end
  S --> Plattform
  D --> Plattform
  M --> Plattform
  F --> Plattform
  P --> Plattform
  V --> Plattform
  Plattform --> T1
  Plattform --> T2
  Plattform --> T3
  T1 -. utfall blir nytt facit .-> Plattform
```

## 5. Sensorer och kostnad

**Rumsmultisensorer.** Svenska Elsys (Umeå) ERS-serien mäter temperatur, fukt, ljus och rörelse, med varianter för CO2, ljud och VOC. ERS2 kostar runt 88 euro inklusive moms, alltså ungefär 1 000 kr. Batteriet räcker upp till tio år. Elsys EMS Lite mäter temperatur, fukt och vattenläckage.

**Vibrationssensorer** är det som ger verkligt prediktivt underhåll på pumpar och fläktar. Exempel: Advantech WISE-2410, runt 340 USD. Watteco har en sensor som lär sig maskinens normala vibrationsmönster under sju dagar och sedan larmar vid avvikelser.

**Övrigt:** anliggningsgivare för fram- och returtemperatur, differenstryck över filter, pulsräknare på energimätare.

**Infrastruktur:** en LoRaWAN-gateway per byggnad eller kvarter. Förslaget i onboardingen är en 4G-gateway som ingår i tjänsten, så att kunden inte behöver något nätverk eller IT-stöd.

**Hur många sensorer?** En sensor per kritisk komponent, inte per lägenhet. Tumregel för ett flerbostadshus:
- Undercentral: 2–4 temperaturgivare
- Cirkulationspumpar: en vibrationssensor per pump
- FTX-aggregat: 1–2 vibrationssensorer och en tryckgivare över filtret
- Referensmätning av rumstemperatur i 10–20 % av lägenheterna
- Läckagesensorer på de mest utsatta platserna

Det blir 10–20 sensorer per huskropp och grovt 20 000–50 000 kr i hårdvara per fastighet (uppskattning, inte offert).

## 6. Datakällor

- **Sensorer** (trådlösa, LoRaWAN).
- **Styrsystem** (DUC och överordnat system). Den billigaste källan till data där den finns.
- **Tillverkarens molntjänst**, till exempel för värmepumpar som redan är uppkopplade.
- **Förbrukning:** el (timvärden från elnätsbolaget), vatten (huvudmätare och lägenhetsmätare vid individuell mätning), värme (fjärrvärmemätare eller värmepumpens egen mätning). Kräver kundens godkännande för åtkomst.
- **Felanmälningar** från fastighetssystemet. Facit för när något faktiskt gick sönder.
- **Besiktningar**, inklusive myndighetsbesiktningar som OVK.
- **Foton:** typskyltar (AI läser fabrikat, modell och år och bygger komponentregistret), skador i felanmälningar, drönarbilder av tak och fasad. Foton kan innehålla personuppgifter och behöver regler.
- **Väder:** SMHI:s öppna prognoser och historik.
- **Energideklarationer:** uppvärmningssätt, ventilationstyp och energianvändning. Ger en första jämförelse innan egen data finns.
- **Underhållsplaner och fakturor:** vad som byttes, när och vad det kostade.

## 7. Öppna standarder

- **Datamodell (hur data beskrivs):** Brick Schema, RealEstateCore (svenska rötter), Project Haystack och Googles Digital Buildings. Ingen är en universell standard. ASHRAE 223P utvecklas för att knyta ihop dem och siktar på att bli ISO-standard.
- **Kommunikation:** LoRaWAN för trådlösa sensorer, BACnet och Modbus för styrsystem, MQTT vidare till plattformen.
- **Svensk klassificering:** BIP-koder för mätpunkter och CoClass för byggdelar.
- **Rekommendation:** bygg internt på RealEstateCore eller Brick, översätt från BIP-koder och var redo för 223P.

## 8. AI-koppling av data

AI:n kopplar varje datapunkt till rätt komponent och skickar den vidare till riskmodellen.

1. **Läser datan:** punktnamn, enheter och hur värdena rör sig över dygnet.
2. **Jämför** med komponentregistret, installationen och liknande anläggningar i poolen.
3. **Kopplar:** säkra kopplingar används direkt. Osäkra skickas till kunden för bekräftelse. Okända signaler används inte förrän någon kopplar dem manuellt.
4. **Lär sig:** varje bekräftelse förbättrar kopplingen för alla kunder.

Bara data som behövs används. Exempel: rumssensorns rörelsedata används inte, vilket är en tydlig integritetssignal.

## 9. Riskmodell

- **Risk = sannolikhet × konsekvens**, uttryckt som förväntad kostnad de kommande 90 dagarna.
- **Sannolikhet** från sensorns tillstånd (Normal, Förhöjd, Hög, Stopp), basrisk per komponenttyp och tidshorisont.
- **Konsekvens** = akut haverikostnad + följdskada vid kyla × kylfaktor.
- **Visualisering:** riskmatris (sannolikhet × konsekvens), heatmap (fastighet × område: värme, ventilation, vatten och läckage, inomhusklimat, el) och tabell sorterad efter förväntad kostnad.
- **Förklaring per fastighet**, uppdelad på datakälla: sensor, väder, felanmälningar, ålder.
- **Låg datatäckning** visas som "Okänd" med streckad ram, aldrig som låg risk.

Detaljerade formler finns i `02_Berakningsmodell.md`.

## 10. Väder

Vädret ändrar konsekvensen, inte sannolikheten. Samma fel kan vara "åtgärda inom 2 dagar" vid +8 °C och "ring jouren nu" vid −14 °C. Prognosen gör det också möjligt att varna i förväg: "Kyla på väg i helgen, kolla de här två sakerna innan fredag."

## 11. Förbrukningsvakt (el, vatten, värme)

- **Vatten:** går nattflödet aldrig ner till noll rinner något. En liten jämn ström är ofta en droppande kran, en större en toalett som står och rinner. Med lägenhetsmätare syns vilken lägenhet, med bara huvudmätare att det rinner i huset.
- **Värme:** stiger förbrukningen utan att det blivit kallare ute står något öppet eller så har styrningen fått fel. Med rumssensor syns ett öppet fönster som ett snabbt temperaturfall.
- **El:** slår värmepumpens elpatron på allt oftare orkar pumpen inte. Tidigt tecken på fel, går in i riskmodellen.
- **Första åtgärden** är ofta ett färdigskrivet sms till hyresgästen, inte en utryckning.
- **Kräver timvärden.** Månadsvärden räcker inte.

## 12. Benchmarking

- Jämför bara med liknande hus: byggår, storlek, värmesystem och region, normalårskorrigerat.
- Grupper med färre än 10 fastigheter visas inte, så ingen kan räkna ut vems hus det är.
- Nyckeltal: värme per m², inomhustemperatur vinter, vatten per lägenhet, akuta fel per 10 lägenheter, andel larm åtgärdade i tid.
- **Inomhustemperatur** visas mot Folkhälsomyndighetens spann (inte under 18 °C, inte över 24 °C vintertid), inte som "lägre är bättre".
- Kombinationen temperatur och energi ger de bästa insikterna: varmt och dyrt ger billig besparing (tumregel: en grad lägre ger cirka 5 % mindre energi till uppvärmning). Kallt med felanmälningar är ett komfortproblem.
- Där inomhustemperatur saknas: "Saknas – sätt 2 rumssensorer". Benchmarking blir då också ett säljargument.
- Kräver volym. Tills dess kan energideklarationerna ge en första jämförelse för värme.

## 13. AI-assistent

Svarar på "vad ska jag göra först?", inte bara "vad är risken?".

- **Fyra typer av förslag:** Gör nu, Planera, Investera, Ta reda på mer.
- **Agera nu eller vänta** visas sida vid sida för varje förslag.
- **Budgeten styr ordningen**, till exempel kvar i underhållsbudgeten för månaden.
- **Samordning:** föreslår att flera jobb bokas hos samma firma för att spara utryckningar.
- **Ärlig om säkerheten:** hög, medel eller låg, och vad den bygger på.
- **Fria frågor** i klartext, veckobesked i mobilen och röstinmatning.
- **Teknisk grund:** knappen "Skapa felanmälan" kan byggas på DinHyresvärds befintliga MCP-server, som redan kan skapa felanmälningar.

## 14. Autopilot

AI:n tar över det löpande arbetet inom en fullmakt och skickar rapporter till beställaren.

- **Per åtgärd:** Av, Fråga först eller Gör och rapportera. Åtgärder: skapa felanmälan, sms till hyresgäst, boka service hos avtalad firma, ringa jouren vid akut läge, ändra inställningar i styrsystemet, köpa sensorer och utrustning.
- **Risknivå som styr arbetsordrar:** kunden väljer Låg, Måttlig (rekommenderad), Förhöjd eller Hög. Varje nivå visar hur många arbetsordrar det hade blivit förra månaden. Möjlighet att skärpa nivån vid kyla (under −10 °C sänks gränsen ett steg för värme och vatten) och sätta egen nivå per område. Arbetsordern går till utförargruppen som har fastigheten i DinHyresvärd.
- **Beloppsgränser** per åtgärd och per månad. Allt över gränsen kräver godkännande i mobilen.
- **Låsta spärrar:** inköp kräver alltid godkännande. Ändringar i styrsystem är förvalt till "fråga först" och kan ångras i 24 timmar. Akuta lägen blir alltid arbetsorder och kunden blir uppringd. Vid osäkerhet frågar autopiloten i stället för att gissa. Allt loggas med underlag.
- **Logg** med vad som gjorts, varför, kostnad och status.
- **Månadsrapport till beställaren** (till exempel styrelsen): rubrik i klartext, sammanfattning, nyckeltal, vad som gjorts, beslut som väntar (godkänn direkt i rapporten), läget per fastighet, utsikt för nästa månad och jämförelse med liknande hus.

## 15. Onboarding

1. **Välj fastighetssystem:** Hogia DinHyresvärd (direktkoppling, snabbast), Vitec, Pythagoras eller Pigello (API-nyckel). Alternativ för den som saknar system: ladda upp Excel eller fota typskyltar. Tydligt budskap: "Vi läser bara, vi ändrar inget."
2. **Hämta och godkänn komponenter:** komponenter hämtas från underhållsplan och felanmälningar. Bara de som är värda att bevaka föreslås. Saknas uppgifter ombeds kunden fota typskylten.
3. **Välj uppkoppling** per komponent: via styrsystemet, tillverkarens molntjänst eller trådlös sensor. Nätverk: 4G-gateway (förvald), eget nätverk eller öppet LoRaWAN-nät.
4. **Sammanfattning och beställning:** vad som skickas, kostnad, beräknad besparing, vem som sätter upp sensorerna. De första två veckorna lär sig systemet hur komponenterna brukar låta.

Kompletteras med ett steg för att ge åtkomst till timvärden för el och vatten.

## 16. Inventering

För kunder som inte har koll på sin data. Visar först vad som hittats automatiskt (fastighetssystem, energideklaration, felanmälningar), sedan status per område (känt, delvis, saknas) och tre steg i den ordning de ger mest: ladda upp underhållsplanen, inventera teknikrummet med mobilen rum för rum, skicka korta frågor till fastighetsskötaren via sms.

## 17. Varför Hogia har ett bra läge

- Felanmälningar, besiktningar och komponentregister finns redan i DinHyresvärd. Det är facit som modellerna behöver.
- Sensorer är den billigaste pusselbiten att lägga till.
- DinHyresvärd bör vara bäst integrerat: automatisk felanmälan, felanmälningshistorik till kalkylen och komponenter i samma system. Ett argument för att byta, inte bara ett tillägg.

## 18. Risker och frågor att lösa

- **Dataägande och förtroende:** tydligt avtal om anonymisering. Ge något tillbaka direkt, till exempel benchmarking.
- **GDPR:** teknisk data från aggregat är oproblematisk. Lägenhetsdata (rörelse, CO2) och foton kan vara personuppgifter. Hyresgäster bör informeras om automatiska sms.
- **Säkerhet:** en plattform med data från många kunder är ett mål. Skrivbehörighet i styrsystem är en separat risk. Hänger ihop med NIS2 och ISO 27001.
- **Ansvar i autopiloten:** vem ansvarar om AI:n bokar fel eller missar något? Fullmakten bör godkännas av firmatecknare.
- **Integrationer mot Vitec, Pythagoras och Pigello:** vilka API:er som finns och på vilka villkor är inte verifierat.
- **Kallstart:** modellerna kräver historik. Första året handlar mest om avvikelselarm, prognoser kommer när data och facit finns. Börja med en pilot.
- **Antaganden i kalkylen** är exempel och ska ersättas med kundens egna siffror.

## 19. Förslag på pilot

1. Välj 3–4 kunder av olika storlek.
2. Sensorer på undercentraler, pumpar och ventilationsaggregat, 10–20 per huskropp.
3. Koppla larm till felanmälan och samla facit i 6–12 månader.
4. Mät hur många fel som upptäcktes innan hyresgästen märkte något.
