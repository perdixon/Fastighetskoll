# Prevento – mockups

Alla 26 vyer finns som bilder i `mockups/bilder/`, som klickbara HTML-filer i `mockups/html/` och som originalfiler i `mockups/kallkod/`. Siffran först i bildernas filnamn anger sidan. Alla siffror och adresser är exempeldata.

Exempelbolag: "Gerds Fastighets AB" (grundflödet) och "Bryggans Fastigheter AB" (Plus och Autopilot). Exempelfastigheter: Storgatan 9A, Jungmansgatan 1, Kvarngatan 12, Bryggvägen 3, Snäckgatan 4 och Ekbacken 8.

## Sida 0 – Start (webb)

| Fil | Vy | Innehåll |
|---|---|---|
| Login | Logga in | Delad vy: budskap och ett exempellarm till vänster, inloggning med e-post och lösenord eller e-legitimation till höger, länk till onboarding för nya kunder. Mockup, inget skickas. |
| Dashboard | Risk (startsida) | Hälsning, ruta om kylan som är på väg, **Risker att agera på** (allt som behöver göras, sorterat efter brådska, med flikarna Behöver dig, Autopiloten hanterar och Alla, kostnad för att agera nu mot att vänta och en knapp per rad), fyra nyckeltal (förväntad kostnad, fel upptäckta före hyresgästen, vatten som rinner i onödan, autopilotens budget), fastigheter sorterade efter förväntad kostnad med datatäckning, elpatronens drifttimmar som diagram, väderprognos, risk per område och senaste händelser från autopiloten. Fungerar i mobil. |

Alla webbvyer har samma huvudmeny: Risk, Assistent, Benchmarking, Datakarta, Inventering och Autopilot. Mobilvyerna och fristående vyer (onboarding, ärendelistan, månadsrapporten) har en smal list överst med länk tillbaka till startsidan. Risk i menyn är startsidan (Dashboard). Den detaljerade riskmodellen (PlusRisk) och förbrukningsvakten (ForbVakt) nås via länkar därifrån.

## Sida 1 – Grundflöde (mobil och DinHyresvärd)

| Fil | Vy | Innehåll |
|---|---|---|
| Main | Hem – allt på en blick | Ruta överst om något behöver uppmärksamhet, status per fastighet i klartext, nytta senaste 30 dagarna. |
| Larm | Larm i klartext | Nytt larm med datum och brådska, vad som händer (skala Normal–Förhöjd–Hög), vad det kostar: åtgärda nu, om inget görs, möjlig besparing. Knapp "Skapa felanmälan". |
| Installera | Sätt upp en sensor | Tre steg i mobilen: skanna QR-kod, fota typskylten (AI läser av), välj plats. |
| Arenden | DinHyresvärd – ärendet skapas automatiskt | Felanmälningslistan i DinHyresvärds stil med ursprung "Sensor" och ett kort med sensorns underlag. |

## Sida 2 – Larm med väder

| Fil | Vy | Innehåll |
|---|---|---|
| VaderMild | Samma fel, +8 °C | Värmepumpen har stannat, men det är milt: inte akut, åtgärda inom 2 dagar. |
| VaderKallt | Samma fel, −14 °C | Exakt samma fel blir akut. Kostnaden om man väntar inkluderar frysskador och evakuering. Knapp "Ring jouren". |
| VaderPrognos | Kyla på väg | Femdygnsprognos och två komponenter som bör kollas innan kylan kommer. |

## Sida 3 – Onboarding (webb)

| Fil | Vy | Innehåll |
|---|---|---|
| Onb1System | Välj fastighetssystem | DinHyresvärd, Vitec, Pythagoras, Pigello. Alternativ utan system. "Vi läser bara." |
| Onb2Komponenter | Hämta och godkänn komponenter | 31 komponenter hittade, 9 rekommenderade att bevaka, med källa (underhållsplan eller felanmälningar). |
| Onb3Uppkoppling | Välj uppkoppling | Tre sätt: via styrsystemet, tillverkarens molntjänst, trådlös sensor. Förslag per komponent. Nätverk: 4G-gateway (förvald), eget nätverk, öppet LoRaWAN. |
| Onb4Klart | Sammanfattning och beställning | Vad som skickas, kostnad, beräknad besparing, vem som installerar, vad som händer sedan. |

## Sida 4 – Plus: risk och data (webb och mobil)

| Fil | Vy | Innehåll |
|---|---|---|
| PlusRisk | Riskmodell | Nyckeltal, riskmatris (sannolikhet × konsekvens), förklaring per fastighet, heatmap (fastighet × område), tabell sorterad efter förväntad kostnad. |
| PlusDatakarta | Datakarta | Per datakälla: datapunkter, AI-koppling med säkerhet, komponent och var datan används i riskmodellen. Lägen: säker, osäker (bekräfta), okänd. |
| PlusInventering | Inventering | Datatäckning per fastighet, vad som hittats automatiskt, status per område, tre steg för att fylla luckorna. |
| PlusInventeraMobil | Inventera rum för rum | Mobilflöde med foton och ja/nej-frågor, datatäckningen stiger. |
| PlusAssistent | AI-assistent | Veckans förslag (Gör nu, Planera, Investera, Ta reda på mer), agera nu mot vänta, budget, säkerhet och chatt. |
| PlusAssistentMobil | Veckans besked | Tre beslut med en knapptryckning var, röstinmatning. |
| PlusBenchmark | Benchmarking | Jämförelsegrupp, fem nyckeltal på skala bästa–sämsta 25 %, inomhustemperatur mot Folkhälsomyndighetens spann, största möjlighet, tabell per fastighet. |
| PlusBenchmarkMobil | Hur ligger vi till? | Fyra rutor i klartext, bästa tipset och något värt att kolla. |

## Sida 5 – El och vatten

| Fil | Vy | Innehåll |
|---|---|---|
| ForbVakt | Förbrukningsvakt | Avvikelser i el, vatten och värme, diagram över nattflöde, var datan kommer ifrån och hur felen hittas. |
| ForbToalett | Vatten rinner hela natten | Nattflödesdiagram, trolig orsak, färdigskrivet sms till hyresgästen. |
| ForbFonster | Fönster öppet i kylan | Temperaturfall, kostnad per timme, sms eller samtal till hyresgästen. |

## Sida 6 – Autopilot

| Fil | Vy | Innehåll |
|---|---|---|
| AutoInstallning | Slå på autopilot | Huvudbrytare, nivå per åtgärd (Av, Fråga först, Gör och rapportera), risknivå som styr arbetsordrar (med utfall för förra månaden, skärpning vid kyla och nivå per område), beloppsgränser, rapportmottagare, låsta spärrar. |
| AutoLogg | Loggen | Allt autopiloten gjort, varför, kostnad, status, underlag. |
| AutoRapport | Månadsrapport till beställaren | Rubrik i klartext, sammanfattning, nyckeltal, vad som gjorts, beslut att godkänna, läget per fastighet, utsikt. |
| AutoGodkann | När autopiloten behöver dig | Godkännande i mobilen för åtgärd över gränsen. |

## Designspråk

Mockuperna följer DinHyresvärds befintliga stil så att tjänsten känns som en del av produkten.

| Användning | Värde |
|---|---|
| Primärfärg, knappar och länkar | #1b7a70 (turkos) |
| Turkos, dekor | #2ba498 |
| Ljus turkos, positiva etiketter | #e6f4f2 med text #166a61 |
| Rubriktext | #2f2f31 |
| Brödtext | #4d4d4f |
| Sekundär text | #64666a |
| Sidbakgrund | #f4f5f6 |
| Kortkant | #dcdddf |
| Hogia gul, markering | #ffcc00, ljus #fff5cc |
| Varning | bakgrund #fdf4eb, text #8a3b00 |
| Fel och akut | bakgrund #fdecea, text #8c1d18, kant #b3261e |
| Typsnitt | Lato för text, Poppins för rubriker och stora siffror |

Principer: status visas alltid med text och inte bara färg, klickytor minst 44 px, "Okänd" visas med streckad ram, kostnader som inte är kända visas som "[belopp]".
