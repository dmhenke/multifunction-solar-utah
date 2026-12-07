# High-Elevation Over-Water Solar — Precedents, Critiques and Talking Points

**Date:** 6 December 2026
**Source material:** project notes *"Seasonally Adjustable Floating Photovoltaics for High-Elevation Lakes and Reservoirs"* and *"High-Elevation Floating Solar Installations: Engineering Challenges of Snow and Ice"*. Each factual claim was checked against primary or operator sources, and each design proposal was tested against the Little Dell screening models (`analysis/little_dell_engineering.R`; seasonal results in `analysis/little_dell_engineering_results.json`).

**How to read this document.** The notes describe *floating* systems. This project's design basis is *elevated, pile-mounted* arrays, where nothing rests on the water. The precedents remain highly relevant: they show what snow, ice, wind and water-level change actually do to over-water solar above 5,000 ft. Some of the notes' proposals transfer directly. Others conflict with the design basis or fail at Little Dell for site-specific reasons, as set out in §5.

---

## 1. Case studies (verified)

### 1.1 Lac des Toules, Switzerland — the alpine benchmark

| Parameter | Verified value | Source |
|---|---|---|
| Elevation | 1,810 m (5,938 ft) — within 150 ft of Little Dell | Romande Energie / IEA-PVPS 2024 |
| Capacity, layout | 448 kWp; 1,400 frameless bifacial modules on 35 floaters, plus 1 floater for inverters and transformer | IEA-PVPS 2024 |
| Tilt and row spacing | 37° floating, 32° when aground; 1.95 m row spacing | IEA-PVPS 2024 |
| Climate | Up to 2 m of snow in 24 h; ice up to 60 cm (24 in); −25 °C to +25 °C | IEA-PVPS 2024 |
| Design wind | 42.8 m/s gust (≈96 mph), 50-year return | IEA-PVPS 2024 |
| Water-level range | 17.4 m; **the array rests aground on a prepared platform from mid-December to May** | IEA-PVPS 2024 |
| Measured yield | **635 MWh/yr = 1,418 kWh/kWp**, against 1,469 simulated and >1,800 from the 2013 land-based pilot | IEA-PVPS 2024 |
| Versus lowland PV | "FPV benefit" +29.1% in the operator's yield breakdown | IEA-PVPS 2024 |
| Snow loss | −3.5% of annual yield | IEA-PVPS 2024 |

**What worked**
- Steep tilt (32–37°) shed snow as forecast even at low irradiance — *except around the winter solstice*.
- Bifacial modules plus snow albedo and cold temperatures gave the large "alpine benefit".
- Four years of operation with no particular ageing process identified.
- Technical feasibility confirmed. Romande Energie is planning a 13.5 MWp, 20 ha extension.

**What did not**
- **Snowdrift overload:** wind-blown snow builds up in preferred areas, and photographs from February 2021 show modules tilting under the load. Press reporting of the operator's account adds deformation, buckling and torn-out welds.
- **Ice movement ripped off earthing components.**
- **The grounding platform was unstable:** internal erosion from rain and snowmelt, with local soil compaction of more than 80 cm.
- **The anchoring system** needs a large area around the plant and is unsuitable for larger water-level variations.
- **Winter access** to the inverters and transformer depends on natural hazards (ice, avalanches).
- **String layout:** strings span two platforms, which complicates maintenance on the water.
- **Yield fell below projection:** 1,418 kWh/kWp measured against >1,800 from the pilot (−21%), mainly from near and far shading and from lower albedo once floating.
- **For the extension,** the operator is developing *horizontal single-axis tracking "for wind safety"*.

### 1.2 Walden, Colorado — the highest, and the smallest

| Parameter | Verified value | Source |
|---|---|---|
| Elevation | ≈2,500 m (≈8,100 ft) | Glint Solar 2024; CBS |
| Capacity, layout | 74–75 kW; 208 × 355 W modules on Ciel & Terre Classic Hydrelio floats; 1,320 m², 52% of a water-treatment settling pond | Glint Solar 2024 |
| Commissioned / cost | October 2018; ≈$400,000, half from a government grant | Glint Solar 2024 |
| Climate | ≈160 cm of snow a year; lows to about −44 °C; just over 40 frost-free days a year | Glint Solar 2024 |

**What worked**
- Wind clears light snow.
- Colorado sun melts snow quickly after storms.
- Very little wind in the coldest periods kept ice-driven movement small.
- No float punctures so far, even with floats partly embedded in ice.
- Covers 100% of the plant's load at summer peak.
- Inspired Signal Hill.

**What did not**
- **Mooring lines froze into the ice in the first winter** and stressed the floaters. The fix was to float the mooring lines on floats.
- **An unplanned winter water-level change** stressed the mooring.
- **2 ft of snow fell in 24 hours** in the first year.
- **Steeper tilt was considered but rejected:** retrofitting was too expensive, and wider row spacing did not fit the small pond.
- **The plant relies on the grid for about three winter months.**
- **The operator's main worry is ice, not snow:** in particular, long-term ice damage to the HDPE floats.

### 1.3 Signal Hill, Park City, Utah — the local precedent

| Parameter | Verified value | Source |
|---|---|---|
| Elevation | ≈7,000 ft, a windswept hilltop holding pond | Solar Power World 2025 |
| Capacity, layout | 587.5 kWp; 1,078 JA Solar 545 W modules; Ciel & Terre Hydrelio floats; about 1 acre of water | Solar Power World 2025 |
| Electrical | Three inverters, **all power electronics on land** | Solar Power World 2025 |
| Anchoring | Mooring to **onshore ballast anchors**, because the lined pond bed could not be penetrated; slack lines allow for full drainage (≈10 ft of level change) every few years | Solar Power World 2025 |
| Output / economics | ≈871,000 kWh/yr; offsets ≈92% of the plant's grid energy; $400,000 Rocky Mountain Power Blue Sky grant; 10-year payback | Ameresco; Solar Power World 2025 |
| Commissioned | September 2024 | Ameresco |

**What worked**
- Smooth permitting with little community pushback.
- Onshore assembly in sections.
- Onshore electronics make winter maintenance safer.
- Low expected O&M.

**Still unknown**
- First-winter and later snow, ice and yield data have not been published. The project "almost died" three times for economic reasons before the grant.

### 1.4 HG14, Shandong, China — the pile-mounted precedent

A 1 GW open-sea array on 11,736 fixed steel piles in 1–4 m of water, completed December 2025. Its four-pile truss platforms are designed for waves, tides, strong winds and *occasional sea ice*. It is the precedent for Little Dell's elevated design, and it confirms the shallow-water limit (§1.3 of `docs/06-little-dell-engineering-tilt-wind-ice.md`).

---

## 2. Corrections to the notes

| Claim in the notes | What the sources say | Status |
|---|---|---|
| Lac des Toules extreme temperature −30 °C | −25 °C to +25 °C | Corrected |
| Lac des Toules wind up to 120 km/h (75 mph) | Design gust 42.8 m/s ≈ 154 km/h (96 mph), 50-year return | Corrected — design wind is higher |
| Lac des Toules: 36 floating units | 35 PV floaters + 1 inverter/transformer floater | Consistent |
| ≈29% more electricity than lowland references | +29.1% "FPV benefit" in the operator's yield breakdown | Confirmed |
| 15 panels failed under snowdrift loading in winter 2021–22; 2–4% loss | Operator slides show modules tilting under snow overload in February 2021; press reports deformation, buckling and torn welds | **Panel count and % loss not independently verified** — cite the Swiss Federal Office of Energy final report directly before using them |
| Lac des Toules rests on the lakebed in winter | Aground mid-December to May on a prepared platform — which itself eroded and compacted | Confirmed, with a further lesson |
| Walden elevation 8,054 ft | ≈8,100 ft (≈2,500 m) | Consistent |
| Walden panels snow-covered 4–5 months a year (2020 study) | The operator describes wind clearing light snow and grid reliance for ~3 winter months; the 4–5-month figure was not found in sources reviewed | **Unverified** — check the 2020 *Sustainability* paper directly |
| Walden: "relatively low maintenance" (2025) | Consistent with operator interviews (2024) | Plausible |
| Signal Hill "Hydrelio aiR Optim" | Sources say Ciel & Terre Hydrelio; model variant not confirmed | Unverified detail |
| Signal Hill elevation "mountain location" | ≈7,000 ft | Added |
| Wind force on a vertical 2 m² panel at 100 mph ≈ 660 lb | Correct at sea-level density with Cd 1.2. At 5,790 ft air density is ≈0.81×, so ≈535 lb, but code gust and over-water exposure factors raise design values again | Use ASCE 7, not the sea-level table |

---

## 3. What works and what doesn't — cross-case synthesis

| Theme | Works | Fails or remains uncertain | Little Dell response |
|---|---|---|---|
| **Snow on modules** | Tilt ≥ 30–37° sheds snow; wind clears light snow; sunny climate melts it fast | Shedding fails near the winter solstice; snowdrift overloads preferred areas | Design racks for *drift* loads, not just uniform snow. Snow is worth ≈4% of annual energy at 12° (model) and 3.5% measured at Lac des Toules — do not over-engineer for it |
| **Ice** | Little wind in deep cold limits movement | Mooring frozen into ice (Walden); earthing ripped off by ice movement (Lac des Toules); operator's biggest worry | No moorings at all (fixed piles). Pile-guided buoy collars ride with the ice. Cabling and earthing kept above the ice zone and fixed to the rigid structure |
| **Water-level change** | Slack mooring to shore anchors (Signal Hill) | Unplanned winter level change stressed moorings (Walden); anchoring unsuited to large ranges (Lac des Toules) | The array does not move with the stage. Collars track the ice. Obtain SLCDPU's winter rule curve before design |
| **Seasonal grounding** | Avoids winter ice entirely (Lac des Toules) | The grounding platform eroded and compacted | Not applicable to an elevated array, which never needs to ground |
| **Electronics and access** | Onshore inverters (Signal Hill) | Winter access hazardous (Lac des Toules); strings across platforms complicate maintenance | All electronics onshore; strings kept within one platform; designed to need **no winter intervention** |
| **Tilt decisions** | Steep tilt at Lac des Toules worked for snow | Walden could not retrofit steeper tilt — too costly, and no room for spacing | Decide tilt and spacing at design stage, testing alternatives in the Zone A pilot |
| **Yield** | +29% over lowland PV at altitude | Measured 21% below pilot-based projection | Apply a realistic specific yield (§6) |
| **Wind** | Lac des Toules designed for a 96 mph gust | Its extension is moving to horizontal tracking "for wind safety" | Low tilt or east–west pairs; single-module-high vertical rows; wind-tunnel testing |
| **Economics** | Grants made both US projects viable (Walden, Signal Hill) | Signal Hill "almost died" three times on economics | Budget for grants; put the research value up front |

---

## 4. Talking points

**For SLCDPU, regulators and the public**

1. **This has been done at this altitude.** Lac des Toules (5,938 ft, Swiss Alps) has run for four years through 2 m snowfalls and 24 in of ice, with no ageing problems identified. Walden, Colorado (8,100 ft) has run since 2018. Park City's Signal Hill (7,000 ft) began in 2024.
2. **Altitude helps production.** The Swiss operator attributes a 29% yield advantage over lowland solar to altitude, snow albedo and cold.
3. **Snow is a smaller problem than people expect.** It costs about 3.5% of annual output at Lac des Toules, and about 4% at Little Dell on our model.
4. **Ice and moving water are the real problems, and we designed for them.** Every documented failure at these sites involved moorings, anchoring, earthing or platform movement. Little Dell has no moorings and no floats under the modules; the array stands on fixed piles, and buoy collars ride with the ice.
5. **We learned from Walden's mistakes.** Its mooring froze into the ice and a winter water-level change stressed it. Our structure does not depend on the water level, and the winter operating rule is the first data request.
6. **Nothing touches the drinking water except the piles.** Electronics stay onshore, as at Signal Hill.
7. **We are honest about yield.** Lac des Toules produced 21% less than its pilot predicted. Our projections now use a realistic specific yield, and the demonstration exists to measure it.
8. **Utah has already done the hard part once.** Signal Hill was permitted smoothly with little community pushback. It was funded by a $400,000 Rocky Mountain Power Blue Sky grant and has a 10-year payback.

**Anticipating pushback**

| Objection | Response |
|---|---|
| "Ice will destroy it." | Ice damaged *moorings and earthing* on floating systems. Little Dell has no moorings; collars isolate the piles; design ice is 20 in (≈1-in-100). |
| "Snow will bury the panels." | Snow costs about 4% of annual energy here; the precedents shed snow at 30°+ tilt or with wind; racks are designed for drifts. |
| "Why not just copy Lac des Toules?" | It works by resting on the drained lakebed for five months a year. Little Dell is a culinary reservoir, not a hydropower reservoir drawn down to the bed, and its grounding platform still failed. |
| "Floating is cheaper." | It is, but floats cover the water and cut oxygen, and their moorings are the documented failure point in ice. The elevated design trades capital cost for those risks. |

---

## 5. Critique of the "seasonally adjustable, insulated floating" concept

The notes propose an integrated alpine system: continuous insulated flotation, bifacial panels on shared rotating shafts with summer, winter-snow and extreme-wind positions, supplemental panel heating, snow-discharge channels, perimeter aeration and automated control. Several of its principles are sound and are adopted below. Others do not survive contact with Little Dell.

### 5.1 Seasonal tilt adjustment — gains per panel, loses per acre

Little Dell model results (300 Monte Carlo draws; median [95% UI]):

| Schedule | Energy per panel vs fixed 39° | **Energy per acre vs fixed 12°** |
|---|---|---|
| Fixed 12° (current baseline) | 0.92 [0.90, 0.94] | 1.00 |
| Fixed 39° (annual optimum) | 1.00 | 0.70 [0.69, 0.72] |
| Two-position: 15° Apr–Sep / 60° Oct–Mar | 1.07 [1.06, 1.09] | 0.67 [0.65, 0.69] |
| Notes' three-position: 20° / 40° / 65° | **1.07 [1.06, 1.09]** | **0.67 [0.65, 0.68]** |
| Notes' snow mode: 20° / 40° / 90° | 1.06 [1.04, 1.07] | 0.71 [0.69, 0.73] |
| Monthly optimum (upper bound) | 1.09 [1.07, 1.10] | 0.67 [0.66, 0.69] |
| *East–west dual tilt 10°, fixed (from `docs/06`)* | 0.84 | **1.21** |

- **Per panel, the notes are right.** Seasonal adjustment captures most of the theoretical gain: +7% over the best fixed tilt and +17% over 12°.
- **Per acre, it loses about a third.** Rows must be spaced so the steepest winter position does not shade the next row. At Little Dell, shallow water rather than panel count is the binding constraint, so adjustable tilt is the wrong trade there. It makes sense where area is cheap and panels are the cost, which is not the case over water.
- **Winter is a small share of the year.** December–February supplies only ≈11% [9, 12] of annual energy at 12°, and snow costs ≈4% [2, 7]. The whole winter problem the concept targets is worth single-digit percent of annual output, which matches the 3.5% measured at Lac des Toules.

### 5.2 Vertical "winter snow mode" collides with wind

Winter storms bring snow *and* wind together. The notes' snow position (80–90°) is also the maximum-sail position: 2.6× the force of 12° per metre of row (see `docs/06`). The notes rightly add an extreme-wind mode, but the two modes are triggered by the same storm. The controller would have to choose between shedding snow and surviving wind at the moment both matter. Lac des Toules' operator is developing *horizontal* tracking for its extension "for wind safety", which points the other way. **Passive safety must not depend on the mechanism**, which the notes themselves say.

### 5.3 Continuous insulated flotation — conflicts with the design basis and concentrates ice load

- **Contrary to the design basis.** It rests on the water and covers it completely. That eliminates reaeration under the array — the very effect the elevated design was chosen to avoid (oxygen deficit ≈0.4 vs ≈1.2 mg/L for a floating array, from the ecological model). It also puts large areas of foam and HDPE in contact with a culinary source.
- **Unproven heat benefit.** Delaying ice beneath the platform has not been demonstrated; the notes say so themselves.
- **Ice load scales with width.** A continuous platform presents a long, wide edge to the ice sheet. Thermal ice thrust on wide structures is typically designed at roughly 5–10 kip per linear foot (≈73–146 kN/m; USACE practice for dams), so a 100 m platform edge could see on the order of 7–15 MN. The pile-and-collar design limits the ice to ≈0.1 MN per pile.
- **Precedent.** Ice movement already ripped components off Lac des Toules.

### 5.4 Heated panels — test, don't assume

At most, heating recovers the ≈4% of annual energy lost to snow. Its net value depends on heating energy and timing, and on the niche the notes identify correctly: freezing rain and ice adhesion, which vertical or steep panels do not solve. That makes it a pilot measurement, not a design feature: net kWh recovered minus kWh used.

### 5.5 Mechanisms over a culinary source

Actuators and torque tubes bring lubricants, freezing joints and winter maintenance on the water. Lac des Toules shows winter access is hazardous. Any adjustable mechanism at Little Dell must be electric (no hydraulics), sealed, lockable in a passive safe position, and reachable from the rack walkways rather than from boats.

### 5.6 What to adopt from the notes

- **Passive structural safety independent of motors, sensors or heaters** — already the principle behind the collars and fixed scaffold.
- **Mechanical locking independent of actuators.**
- **Perimeter aeration as a backup**, not the primary ice defence — already the bubbler backup.
- **Monitoring:** snow load, ice thickness, water temperature, dissolved oxygen, structural strain, heating energy — already in, or added to, the monitoring plan.
- **Questions for operators** (§7).
- **Structured pilot comparison with two winters of monitoring** — adapted in §8.

---

## 6. Yield reality check

| Source | Specific yield |
|---|---|
| Lac des Toules, pilot-based projection | >1,800 kWh/kWp |
| Lac des Toules, simulation | 1,469 kWh/kWp |
| **Lac des Toules, measured** | **1,418 kWh/kWp** |
| Little Dell, irradiance model at 12°, performance ratio 0.78–0.86 | **≈1,500 [1,400, 1,620] kWh/kWp** |
| Little Dell, value used in site plans and ecological projections | 1,650 kWh/kWp |

**The site plans' 1,650 kWh/kWp is probably about 10% optimistic.** A realistic planning value is ≈1,500 kWh/kWp at 12°. The energy figures elsewhere in this project (for example ≈8,200 MWh/yr for Zone A and ≈41,200 MWh/yr at full build-out) should be read as upper-end until they are revised. Water, ecology and area figures are unaffected.

---

## 7. Questions for existing operators

From the notes, retained:

1. Does ice form beneath the floats, or mainly between and around them?
2. Has horizontal ice expansion caused structural damage?
3. How much annual production is lost to snow?
4. Have electrically heated modules been evaluated?
5. Have winter water temperatures beneath the arrays been measured?
6. Could continuous insulated flotation reduce ice formation and structural risk?
7. What extra construction and maintenance costs come from winter conditions?
8. How do the structures cope with water-level changes while surrounded by ice?
9. Has localized aeration or another active ice-prevention method been considered?
10. Are maintenance and winter production records available for research?

Added for Little Dell:

11. *(Lac des Toules)* How many modules failed under snowdrift, in which locations, and what design changes followed?
12. *(Lac des Toules)* What did ice movement do to cabling and earthing, and how were they rerouted?
13. *(Walden)* How large was the unplanned winter water-level change, and what loads did it produce?
14. *(Signal Hill)* What snow cover, ice thickness and production were recorded in the 2024–25 and 2025–26 winters?
15. *(All)* Has dissolved oxygen been measured under the arrays in winter, under ice?
16. *(All)* What is the measured specific yield (kWh/kWp) by month?

---

## 8. Adapted pilot design for Little Dell Zone A

The notes' four-group comparison is retained, but rebuilt on the elevated design and Little Dell's binding constraint (energy per acre):

| Group | Structure | Module layout | Active heating | Primary question |
|---|---|---|---|---|
| A — Baseline | Fixed scaffold + buoy collars | East–west dual tilt 10° | No | Per-acre yield, snow loss, ice loads |
| B | Fixed scaffold + buoy collars | Vertical bifacial, landscape, single-module-high | No | Snow-free winter yield, wind load, ecology |
| C | Fixed scaffold + buoy collars | Two-position manual adjustment (15° / 60°) on one platform | No | Real seasonal gain vs per-acre loss, mechanism reliability |
| D | Fixed scaffold + buoy collars | As A, with heating on a sub-array | Yes | Net energy of heating; freezing-rain performance |

Monitor for at least two winters. Measure gross and net production, specific yield by month, snow cover and drift, ice thickness and loads (strain-gauged piles and collars), dissolved oxygen and water temperature under each group, and maintenance hours.

---

## Sources

- [Kaufmann, A. (2024). Floating PV in alpine environment — return of experience after 4 years. IEA-PVPS](https://iea-pvps.org/wp-content/uploads/2024/10/08_A.-Kaufmann_High-Altitude-FPV-Power-Plants.pdf)
- [Floating in the Alps, pv magazine (2019)](https://www.pv-magazine.com/2019/11/18/floating-in-the-alps/)
- [Romande Energie press release (2023)](https://www.romande-energie.ch/images/files/communiques_archives/230427_communique_en.pdf)
- [Floating solar park lands on gravel pad (Lac des Toules aground), Autonoción](https://www.autonocion.com/us/floating-solar-park-lands-gravel-pad-sank/)
- [Swiss Federal Office of Energy — Lac des Toules final report (Aramis)](https://www.aramis.admin.ch/Default?DocumentID=70270&Load=true)
- [Lac des Toules, Wikipedia](https://en.wikipedia.org/wiki/Lac_des_Toules)
- [What I learned at the world's highest floating solar installation, Glint Solar (2024)](https://www.glintsolar.com/blog/what-i-learned-at-the-worlds-highest-floating-solar-installation)
- [Walden harnesses the power of the sun with floating solar panels, CBS Colorado](https://www.cbsnews.com/colorado/news/walden-solar-power-floating-panels)
- [Unveiling Colorado's first floating solar array, GRID Alternatives](https://gridalternatives.org/regions/colorado/news/unveiling-colorado’s-first-floating-solar-array)
- [Floating solar project overlooks skiing capital of Utah, Solar Power World (2025)](https://www.solarpowerworldonline.com/2025/01/floating-solar-project-overlooks-skiing-capital-of-utah/)
- [Mountain Regional Water Special Service District, Ameresco](https://www.ameresco.com/portfolio-item/mountain-regional-water-special-service-district-ut)
- [Floating solar array expected to offset 90% of Utah water treatment plant power, EnergyTech](https://energytech.com/distributed-energy/article/55235234/floating-solar-array-expected-to-offset-90-of-utah-water-treatment-plant-power-consumption)
- [China commissions world's largest 1 GW open-sea offshore solar project, pv magazine](https://www.pv-magazine.com/2025/12/29/china-commissions-worlds-largest-1-gw-open-sea-offshore-solar-project/)
- [The land sparing, water surface use efficiency, and water surface transformation of FPV installations, *Sustainability* (2020)](https://doi.org/10.3390/su12198154)
- [U.S. Bureau of Reclamation — Floating PV considerations report (2021)](https://www.usbr.gov/power/NHRE/FPV_Considerations_Report_11-2021.pdf)
- [DNV-RP-0584: Design, development and operation of floating solar PV systems](https://www.dnv.com/energy/standards-guidelines/dnv-rp-0584-design-development-and-operation-of-floating-solar-photovoltaic-systems/)
- [U.S. DOE — Solar PV hardening for resilience: winter weather](https://www.energy.gov/cmei/femp/solar-photovoltaic-hardening-resilience-winter-weather)
- [Experimental investigation of snow removal from PV panels by electrical heating, *Solar Energy* (2018)](https://www.sciencedirect.com/science/article/pii/S0038092X18306789)
- [USACE EM 1110-2-1612, Ice Engineering](https://www.damtoolbox.org/images/8/8a/Ice_Engeering_USACE_Document.pdf)
