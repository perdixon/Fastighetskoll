# Fastighetskoll – beräkningsmodell

Modellen finns som Excel i `berakningsmodell/Fastighetskoll_berakningsmodell.xlsx` med tre flikar. Gula celler är indata. Värdena nedan är exempel och antaganden om inget annat anges.

## 1. Kundkalkyl – lönar det sig för kunden?

### Indata (exempelvärden)

| Indata | Värde | Kommentar |
|---|---|---|
| Antal huskroppar | 10 | |
| Antal lägenheter | 300 | |
| Sensorer per huskropp | 12 | Undercentral, pumpar, ventilation, läckage, referenslägenheter |
| Pris per sensor, snitt (engång) | 1 500 kr | Rumssensorer runt 1 000 kr, vibrationssensorer 3 000–5 000 kr |
| Installation per huskropp (engång) | 3 000 kr | Antagande |
| Abonnemang per sensor och månad | 25 kr | Exempelpris |
| Akuta tekniska fel per huskropp och år | 2 | Hämtas från kundens felanmälningar |
| Andel som upptäcks i tid | 40 % | Antagande, kalibreras med poolad data |
| Kostnad för ett akut fel | 25 000 kr | Jour, akut byte, följdarbete |
| Kostnad för samma fel planerat | 10 000 kr | Service på dagtid |
| Lägenheter per vattenskada och år | 59 | Källa: KTH (Folke Björk) |
| Snittkostnad per vattenskada | 60 000 kr | Källa: KTH (Folke Björk) |
| Andel av kostnaden som undviks med läckagelarm | 30 % | Antagande |
| Andel akuta fel vid sträng kyla | 15 % | Antagande |
| Extra följdskada per fel vid sträng kyla | 50 000 kr | Frysskador, vattenskador, evakuering |
| Sparade timmar per huskropp och år | 4 | Antagande |
| Timkostnad | 600 kr | Antagande |

### Formler

- Besparing akuta fel = huskroppar × fel per huskropp × andel i tid × (akut kostnad − planerad kostnad)
- Besparing vattenskador = lägenheter ÷ lägenheter per skada × snittkostnad × andel som undviks
- Besparing följdskador vid kyla = huskroppar × fel per huskropp × andel i tid × andel vid kyla × extra följdskada
- Besparing tid = huskroppar × timmar × timkostnad
- Total besparing per år = summan av de fyra
- Engångskostnad = huskroppar × sensorer × pris per sensor + huskroppar × installation
- Löpande kostnad per år = huskroppar × sensorer × abonnemang × 12
- Nettonytta per år = total besparing − löpande kostnad
- Återbetalningstid (månader) = engångskostnad ÷ (nettonytta per år ÷ 12)
- Nettonytta över 5 år = 5 × nettonytta per år − engångskostnad

### Resultat med exempelvärdena

| Post | Belopp |
|---|---|
| Besparing akuta fel | 120 000 kr |
| Besparing vattenskador | ≈ 91 500 kr |
| Besparing följdskador vid kyla | 60 000 kr |
| Besparing tid | 24 000 kr |
| **Total besparing per år** | **≈ 295 500 kr** |
| Löpande kostnad per år | 36 000 kr |
| Engångskostnad | 210 000 kr |
| Nettonytta per år | ≈ 259 500 kr |
| Återbetalningstid | ≈ 9,7 månader |
| Nettonytta över 5 år | ≈ 1 088 000 kr |

**Viktigt:** exempelvärdena ger ett optimistiskt resultat. I försäljning bör "akuta fel per huskropp" och kostnaderna bytas mot kundens egna siffror från felanmälningar och fakturor.

## 2. Larmmodell – prioritet och kostnad per larm

### Indata per larm

Tillstånd från sensorn (Normal, Förhöjd, Hög, Stopp), lägsta temperatur i prognosen, kostnad att åtgärda nu, kostnad vid akut haveri, följdskada vid sträng kyla, basrisk för haveri per år och tidshorisont (90 dagar).

### Formler

- **Kylfaktor** = slås upp i tabellen nedan utifrån lägsta temperatur i prognosen.
- **Om inget görs** = akut haveri + följdskada vid sträng kyla × kylfaktor
- **Möjlig besparing** = om inget görs − åtgärda nu
- **Sannolikhet för haveri inom horisonten** = 1 om tillståndet är Stopp, annars 1 − e^(−basrisk × riskfaktor × horisont/365)
- **Förväntad kostnad inom horisonten** = sannolikhet × om inget görs
- **Prioritet** (regelmotor):
  - Stopp och kylfaktor ≥ 50 % → Akut – i dag
  - Stopp → Inom 2 dagar
  - Hög → Inom 1 vecka
  - Förhöjd och kylfaktor ≥ 50 % → Inom 1 vecka
  - Förhöjd → Inom 2 veckor
  - Normal → Bevaka

### Exempel (samma som i mockuperna)

| Larm | Tillstånd | Lägsta temp | Prioritet | Möjlig besparing |
|---|---|---|---|---|
| Cirkulationspump, Storgatan 9A | Förhöjd | +5 °C | Inom 2 veckor | 15 000 kr |
| Värmepump, Jungmansgatan 1 (november) | Stopp | +5 °C | Inom 2 dagar | 25 000 kr |
| Värmepump, Jungmansgatan 1 (januari) | Stopp | −14 °C | Akut – i dag | 175 000 kr |
| Rör i tvättstugan, Storgatan 9A | Förhöjd | −18 °C | Inom 1 vecka | 68 000 kr |

## 3. Faktorer – kalibreras med poolad data

### Riskfaktor efter tillstånd

| Tillstånd | Riskfaktor |
|---|---|
| Normal | 1 |
| Förhöjd | 10 |
| Hög | 40 |
| Stopp | Sannolikhet 100 % |

### Kylfaktor efter lägsta temperatur

| Från temperatur | Andel av följdskadan |
|---|---|
| Under −10 °C | 100 % |
| −10 till −5 °C | 50 % |
| −5 till 0 °C | 25 % |
| 0 till +5 °C | 10 % |
| Över +5 °C | 0 % |

Faktorerna är startvärden. När poolad data finns kalibreras de mot verkliga haverier och felanmälningar.

## 4. Risknivåer i heatmap och autopilot

Nivåerna Låg, Måttlig, Förhöjd och Hög sätts utifrån förväntad kostnad inom 90 dagar. I autopiloten väljer kunden vid vilken nivå en arbetsorder skapas. Akuta lägen skapar alltid arbetsorder. Exakta beloppsgränser för nivåerna är inte bestämda och bör sättas i förhållande till fastighetens storlek.

## 5. Tumregler som används

- En grad lägre inomhustemperatur ger cirka 5 % mindre energi till uppvärmning.
- Folkhälsomyndighetens råd: inte under 18 °C inomhus, och högst 24 °C under vår, höst och vinter.
- En droppande kran kan dra 25–800 liter per dygn, en rinnande toalett 200–1 000 liter per dygn. En person förbrukar i snitt runt 140 liter per dygn.
