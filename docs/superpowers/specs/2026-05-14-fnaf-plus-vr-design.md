# FNAF Plus VR - Design Specifikation

## Overblik

Konvertering af FNAF Plus (Five Nights at Freddy's Plus) til et fuldt VR-spil til PC VR (SteamVR/Oculus Link).

### Projektinfo
- **Type:** Personligt projekt (læring + sjov)
- **Platform:** PC VR (SteamVR, Quest via Link, Valve Index, HTC Vive)
- **Engine:** Unreal Engine 5 med Blueprints (ingen C++)
- **Assets:** Ekstraheret fra FNAF Plus installation
- **Tilgang:** Seated VR med motion controllers

---

## Arkitektur

### Projektstruktur
```
FNAFPlusVR/
├── Content/
│   ├── Maps/           # Kontor-level
│   ├── Characters/     # Animatronics (Freddy, Bonnie, Chica, Foxy)
│   ├── Props/          # Møbler, kameraer, døre
│   ├── Audio/          # Lyde, musik, jumpscare
│   ├── UI/             # Kamera-tablet, strømmåler
│   └── Blueprints/     # Al spilmekanik
├── Config/             # VR-indstillinger
└── Source/             # Minimal C++ (kun hvis nødvendigt)
```

### Hovedkomponenter
| Blueprint | Ansvar |
|-----------|--------|
| `BP_GameMode` | Nat-progression, win/lose conditions |
| `BP_VRPlayer` | VR-spilleren med hænder og interaktion |
| `BP_SecuritySystem` | Kameraer og tablet |
| `BP_DoorSystem` | Døre og lys |
| `BP_AnimatronicAI` | Fjendernes adfærd |
| `BP_PowerSystem` | Strømforbrug og blackout |

---

## VR Interaktion

### Spillerens Setup (Seated VR)
- Sidder i kontorstolen, kan dreje hovedet 360 grader
- To motion controllers = hænder
- Fast position (ingen teleportering/walking)

### Input Mapping
| Handling | Input |
|----------|-------|
| Kig rundt | Hovedbevægelse |
| Åbn tablet (kameraer) | Venstre hånd op foran ansigt |
| Luk venstre dør | Ræk ud mod venstre + træk håndtag |
| Luk højre dør | Ræk ud mod højre + træk håndtag |
| Tænd lys | Tryk på fysisk knap ved dør |
| Skifte kamera | Peg på tablet + trigger |
| Zoom/freeze animatronic | Peg + hold trigger på kamera |
| Scrubber (panorér kamera) | Swipe gesture på tablet |

### Komfortfunktioner
- Vignette ved hurtige bevægelser (reducerer motion sickness)
- Siddende kalibrering (tilpasser til spillerens stol)
- Panic button (begge grips = pause/dæmp horror)

---

## Kamerasystem (FNAF Plus Specifik)

### Mekanik
- 13 kameraer med vinkeljustering via scrubber øverst på tablet
- Zoom-in mekanik: Peg og hold på animatronic for at "fryse" den
- Animatronics gemmer sig i hjørner - aktiv søgning påkrævet
- Mørkere, grynede kamerafeed

### Kamera-positioner
Show Stage, Dining Area, Backstage, Pirate Cove, West Hall A, West Hall B, East Hall A, East Hall B, Supply Closet, Restrooms, Kitchen (kun lyd), West Hall Corner, East Hall Corner

### Tablet UI
- Fysisk tablet i venstre hånd
- Løft hånd op = aktiver tablet
- Sænk hånd = deaktiver (kig rundt i kontor)
- Live 3D-rendering af hvert rum
- Statisk/støj-effekt ved kameraskift

---

## Animatronic Adfærd

### Bonnie
- **Rute:** Show Stage → venstre side af pizzeria → venstre dør
- **Special:** Kan "jamme" døren hvis spilleren ikke reagerer i tide
  - Jammet dør = døren kan ikke lukkes i 5 sekunder
  - Giver Bonnie (eller andre) fri adgang
- **Kamera:** Mini-jumpscare på kamera (ikke dødelig, kun scare)
- **Freeze:** Standard zoom-in mekanik

### Chica
- **Start:** Nat 1-2 på Show Stage, Nat 3+ i Backstage
- **Nat 3 Event:** River sin kæbe af (permanent ændring)
- **Special:** Går til Electrical Room og dræner strøm
- **Strøm-drain:** 5% per 3 sekunder hun er i Electrical Room
- **Counter:** Overvåg hende på kamera for at stoppe strøm-drain (hun forlader efter 2 sek observation)
- **Rute:** Backstage → East Hall → Electrical Room ELLER højre dør

### Foxy
- **Fase 1:** Pirate Cove - freeze med zoom, progressiv aggression
- **Fase 2:** Gemmer sig i hallerne - find ham eller han rusher
- **Nat 4 Event:** Prøver at flygte gennem indgangen (ikke trussel)
- **Counter:** Regelmæssige kamera-checks

### Freddy Fazbear
- **AI:** Mest avanceret, kan gå næsten alle steder
- **Adfærd:** Følger mørke - kun aktiv når kameraer er nede
- **Nat 5 Special:** Lunger mod spilleren fra begge sider
- **Dør-kamp:** Griber fat i dørrammen, spilleren skal lukke i tide

---

## Strømsystem

### Basis Mekanik
- Starter med 100% strøm per nat (undtagen Nat 6: 50%)
- Strøm drænes af: lukkede døre, lys, tablet (minimal)
- Kameraer bruger minimal/ingen strøm (anderledes end FNAF 1)

### Blackout Sekvens (Normal/Nightmare)
1. Strøm = 0%
2. Alt lys slukker, døre åbner
3. Uret tikker stadig
4. Freddy's Music Box (Toreador March) spiller
5. Musik stopper, tilfældig delay (2-10 sek)
6. Enten 6 AM (overlever!) eller Freddy jumpscare (game over)

### Blackout (IMPOSSIBLE NIGHT)
- Strøm = 0% betyder INSTANT game over
- Ingen musik, ingen chance, ingen nåde

---

## Game Modes

### Normal Mode
- Altid tilgængelig
- Standard sværhedsgrad
- Læringsvenlig progression

### Nightmare Mode
- Altid tilgængelig fra start
- Visuelle ændringer: råddent pizzeria, ødelagte animatronics, næsten pitch black
- Intense jumpscares: længere, tættere på ansigt, screen shake
- Gameplay: +30% animatronic hastighed, hurtigere reaktionstid påkrævet
- Lyd: whispers, heartbeat, distorted music, metal scraping

### Nat 6
- Låst indtil Nat 1-5 gennemført
- Alle animatronics på maksimal aggression
- 50% start-strøm
- Én fejl = game over
- Muligt men ekstremt svært

### IMPOSSIBLE NIGHT
- Låst indtil Nat 6 (Nightmare) gennemført
- Nightmare æstetik + ekstreme mekanikker

#### "Fortjent Sejr" System
```
Forsøg 1-2:  UMULIGT at vinde (usynlige buffs på animatronics)
Forsøg 3-7:  MULIGT at vinde (kun med perfekt spil)
Forsøg 8+:   Tilbage til umuligt

Ved fejl i forsøg 3-7:
    → Tælleren nulstilles
    → 3-7 nye forsøg før det er muligt igen
```

**Persistence:** Forsøgstælleren gemmes til disk og overlever mellem sessions. Spilleren kan ikke "reset" ved at genstarte spillet.

#### Strøm-Balance
- Frame perfect run = præcis 1% strøm tilbage ved 6 AM
- Ingen buffer, ingen fejlmargin
- Hver unødvendig dør-lukning = potentielt tab

#### Perfekt Spil Krav
- 0 spildt strøm
- Ingen missede Foxy checks
- Chica må aldrig røre electrical room
- Frame-perfect door timings (under 200ms reaktionstid)
- Konstant optimal kamera-rotation

#### Definition: "Frame Perfect"
- I VR ved 90 FPS = 1 frame er ~11ms
- "Frame perfect" i IMPOSSIBLE NIGHT = maksimalt 200ms reaktionsvindue
- Dør skal lukkes inden for 200ms af animatronic ankomst
- Til sammenligning: Normal mode = 3000ms, Nightmare = 2000ms

---

## Sværhedsgrad Filosofi

### Kerneprincip: "Svært Men Fair"
- Alt kan klares med skill og strategi
- Ingen RNG-deaths - du dør kun af egne fejl
- Lærbare patterns
- Tight men mulige timings

### Balance Tabel
| Element | Normal | Nightmare | Nat 6 | IMPOSSIBLE |
|---------|--------|-----------|-------|------------|
| Reaktionstid dør | 3 sek | 2 sek | 1.5 sek | Frame perfect |
| Foxy check interval | 15 sek | 10 sek | 6 sek | Konstant |
| Strøm start | 100% | 100% | 50% | 100% (tight) |
| Animatronic hastighed | Base | +30% | +50% | +50% |

### Fair Design Regler
1. Altid audio cues før angreb
2. Visuelle hints (skygger, bevægelse)
3. Konsistent adfærd
4. Ingen "gotcha" moments
5. Hver død lærer dig noget

---

## Lyd Design

### 3D Spatial Audio
- Retningsbestemte fodtrin
- Foxy's accelererende løb
- Dør-bang ved for sen lukning
- Freddy's latter med ekko
- Chica's electrical room bzzzzt

### Nightmare Mode Lyd
- Whispers (børnestemmer)
- Heartbeat (accelererer ved fare)
- Distorted Toreador March
- Metal scraping
- Tung vejrtrækning

### IMPOSSIBLE NIGHT Lyd
- Dead silence moments
- Reverse audio
- Whispers der lyder som dit navn
- Tinnitus effect ved stress

---

## Jumpscares

### Normal Mode
- Animatronics kommer ind i rummet
- Adaptive baseret på spillerens blik
- Standard længde og intensitet

### Nightmare Mode
- Længere varighed
- Tættere på ansigt i VR
- Skrig + distortion + lavfrekvent bass
- Screen shake + flicker
- Efterbilleder i periferien

### VR-Specifik Horror
- Periferi-skræk (ting i øjenkrogen)
- Rummet ændrer sig når du kigger væk
- Controller vibration ved proximity
- Blackout moments

### Comfort Options
- Jumpscare intensitet slider
- Reduceret screen shake
- Kortere jumpscare varighed

---

## Asset Pipeline

### Extraction Flow
```
FNAF Plus Installation
    ↓
UModel/FModel (extraction tool)
    ↓
├── 3D Modeller (.fbx)
├── Teksturer (.png)
├── Lyde (.wav/.ogg)
└── Animationer
    ↓
Import til Unreal Engine 5
    ↓
VR Optimization (LOD, collision, interaction)
```

### Genbrugte Assets
- Animatronic 3D modeller
- Environment assets
- Teksturer
- Lydeffekter og musik
- Jumpscare animationer (tilpasset VR)

### Nylavet Indhold
- VR interaktionssystem
- Tablet UI til VR
- Controller hånd-modeller
- VR-specifikke effekter
- Nightmare Mode ændringer
- IMPOSSIBLE NIGHT mechanics

---

## Tekniske Krav

### Minimum PC Specs
- GPU: RTX 2060 / RX 5700
- CPU: Intel i5-9400 / Ryzen 5 3600
- RAM: 16 GB
- VR: Quest 2 via Link, Valve Index, HTC Vive

### Performance Mål
- 90 FPS stabilt (kritisk for VR comfort)
- Under 20ms latency
- Ingen frame drops under jumpscares

### Unreal Engine 5 Setup
- Lumen: SLÅET FRA (performance)
- Baked lighting
- VR Template som base
- OpenXR support (alle headsets)

---

## Unlock Progression

```
SPILSTART
├── Normal Mode (tilgængelig)
└── Nightmare Mode (tilgængelig)

EFTER NAT 1-5 (enten mode)
└── Nat 6 (ulåst)

EFTER NAT 6 NIGHTMARE
└── IMPOSSIBLE NIGHT (ulåst)

EFTER IMPOSSIBLE NIGHT GENNEMFØRT
├── TRUE SURVIVOR achievement
├── Secret ending cutscene
└── Extras menu (concept art, dev commentary)
```

---

## Playtesting Mål

- Erfarne horror-spillere: 70% clear rate på Nat 6
- Nightmare Nat 6: 30% clear rate
- IMPOSSIBLE NIGHT: <5% clear rate (men 100% muligt)
- Frame perfect IMPOSSIBLE run = præcis 1% strøm tilbage
- Hvis nogen siger "det er umuligt" uden at forsøge 3-7 gange = working as intended
- Hvis nogen med perfekt spil ikke kan klare det = vi har fejlet

---

## Næste Skridt

1. Opsæt Unreal Engine 5 projekt med VR template
2. Ekstrahér assets fra FNAF Plus
3. Byg kontor-environment
4. Implementér basis VR interaktion
5. Tilføj kamerasystem
6. Implementér animatronic AI én ad gangen
7. Tilføj strømsystem
8. Implementér progression (nætter)
9. Tilføj Nightmare Mode varianter
10. Implementér IMPOSSIBLE NIGHT mechanics
11. Lyddesign og polish
12. Playtesting og balancering
