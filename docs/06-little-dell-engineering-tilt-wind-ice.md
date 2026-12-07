# Little Dell Reservoir — Engineering Screening: Module Inclination, Wind and Ice

**Date:** 5 December 2026
**Design basis:** modules on racks several feet above the water, carried on piles fixed in the reservoir bed; nothing rests on the water.
**Method:** Monte Carlo screening models in `analysis/little_dell_engineering.R` (base R reference), executed with the numpy ports in `analysis/` (results in `analysis/little_dell_engineering_results.json`). Intervals are 95% uncertainty intervals over uncertain inputs, not sampling-based confidence intervals.
**Status:** Screening only. Final design needs ASCE 7 wind analysis with wind-tunnel testing, USACE ice-engineering methods with site ice measurements, and a full PV performance simulation.

---

## 1. Module inclination

![Module inclination versus energy at Little Dell](../assets/little-dell-tilt-analysis.svg)

**Model.** Monthly-mean solar geometry for 40.785° N; Erbs diffuse fraction; Collares-Pereira & Rabl hourly split; HDKR sky model. Monthly clearness indices are calibrated so modelled global horizontal irradiation is ≈1,750 kWh/m²/yr, matching the published ≈1,739 kWh/m²/yr for Salt Lake City (≈1.9 kWh/m²/day in January, ≈7.8 in June). Water albedo 0.05–0.08; winter ice-and-snow albedo 0.25–0.70; snow-cover losses on low-tilt faces (15–45% of December–February output at 0°, falling to zero at 40–60°). Online solar tools (NREL PVWatts, NASA POWER) could not be queried from this environment, so these results should be confirmed with them.

### 1.1 Optimal inclination by objective (south-facing)

| Objective | Optimal tilt, median [95% UI] |
|---|---|
| Annual energy per module, including snow losses | **39° [36, 43]** |
| Annual energy per module, no snow losses | 34° [32, 35] |
| Summer energy per module (June–August) | **11° [10, 12]** |
| Winter energy per module (December–February) | 68° [64, 72] |
| Annual energy per acre (rows spaced for no shading at 10:00 on 21 December) | Near flat; practical minimum 5–10° for rain and snow drainage |

### 1.2 Relative output of candidate configurations

| Configuration | Per module (vs 39° optimum) | Per acre | Wind force vs 12° |
|---|---|---|---|
| South 12° (current baseline) | 92% [89, 94] | 81% of maximum | 1.00 |
| South 25° | 98% [96, 99] | 66% | 1.78 |
| South 39° (per-module optimum) | 100% | 57% | 2.36 |
| **East–west dual tilt 10°** (back-to-back pairs) | 84% [81, 85] | **98% of maximum — 1.21× the 12° south layout** | 0.85 per side |
| Vertical bifacial, east/west-facing | 88% [83, 93]; 96% [90, 101] of the 12° baseline | low (wide row spacing) | 2.61 (portrait) / 1.31 (landscape) |

At 12°, 38% of annual energy arrives in June–August, versus 32% at 39°. That matches the evaporation season and Utah's summer peak demand.

### 1.3 Predicted optimal inclination for Little Dell

The per-module optimum (≈39°) is the wrong target here, for two reasons. Usable water is limited by pile depth (≲ 40 ft), so **energy per acre** is the binding measure. And wind load rises steeply with tilt.

- **Recommended: east–west dual tilt at ≈10°.** It gives 98% of the maximum energy per acre (21% more than 12° south rows), carries the lowest wind load, and sheds rain. Its cost is snow losses and per-module output (84% of optimum). It also shades more water, so it saves more evaporation and cuts more light; the ecological model should be re-run for this layout before it is adopted.
- **If module count or cost becomes binding:** south ≈25°. It keeps 98% of per-module output for 1.8× the 12° wind load, against 2.4× at 39°.
- **Vertical bifacial:** this model gives 96% [90, 101] of the 12° baseline per module, at the high end of the 78–102% range assumed in the ecological projections. The vertical-option energy figures there are therefore about 6% conservative.

---

### 1.4 Seasonal adjustment and realistic yield

Seasonally adjustable tilt (the three-position 20° / 40° / 65° schedule) gives 1.07× the per-module energy of the best fixed tilt, but only 0.67× the per-acre energy of the fixed 12° layout, because rows must be spaced for the steepest position. December–February supplies only ≈11% of annual energy at 12°, and snow costs ≈4% (Lac des Toules measured 3.5%). The model's specific yield at 12° is ≈1,500 [1,400, 1,620] kWh/kWp, below the 1,650 used in the site plans. Details: `docs/07-high-elevation-precedents-and-talking-points.md`.

## 2. Wind and the sail effect

**Design basis.** Basic wind speed 105 mph (Salt Lake City, Risk Category II, ASCE 7-22). Exposure D over open water. Ground-elevation factor Ke ≈ 0.81 at 5,790 ft. Velocity pressure ≈ **20 psf (0.96 kPa)** at 15 ft. Canyon channelling along Dell Creek and Parleys Canyon east winds may raise local design pressures; this needs on-site anemometry and a site-specific topographic and wind study.

| Configuration | Normal force per metre of row | Overturning moment per metre | Force vs 12° |
|---|---|---|---|
| South 12°, 2.0 m module chord | 1.03 kN/m | 0.21 kN·m/m | 1.00 |
| South 25° | 1.83 kN/m | 0.77 kN·m/m | 1.78 |
| South 39° | 2.43 kN/m | 1.53 kN·m/m | 2.36 |
| East–west dual tilt 10°, per side | 0.88 kN/m | 0.15 kN·m/m | 0.85 |
| Vertical, portrait (2.2 m high) | 2.69 kN/m | 2.96 kN·m/m | 2.61 |
| Vertical, landscape (1.1 m high) | 1.35 kN/m | 0.74 kN·m/m | 1.31 |

*Force coefficients for tilted plates use Hoerner's flat-plate relation (a relative indicator, not a code value). Vertical rows use a freestanding-wall coefficient of 1.5. Final design must use ASCE 7 provisions and wind-tunnel data (ASCE 49).*

### 2.1 Does tilting or offsetting the panels help?

- **Lowering the tilt is the single most effective measure.** Normal force at 12° is 0.42× that at 39°.
- **Alternating ("offset") east–west pairs** form a low, closed ridge that carries the least force (0.85× per side) and braces itself.
- **Small tilts off vertical do almost nothing.** A plate inclined more than about 40° to the wind is fully stalled, so tilting a vertical module to 75–80° barely changes its load. The load only falls meaningfully below about 30°.
- **Offsetting modules with gaps** (staggered, porous rows) helps modestly against drag and more against uplift. The ASCE porosity factor gives 0.91 of the solid-panel load at 20% open area and 0.84 at 30%. Gaps also break up the correlation of gust peaks along a row.

### 2.2 Other ways to reduce the sail effect

| Measure | Typical effect | Fit at Little Dell |
|---|---|---|
| Porous perimeter wind fence | Steady loads reduced up to tenfold; ≈2.5× net once added turbulence is counted (NASA, 1980) | Good on the windward edges; visual impact |
| Edge deflectors or fairings | Up to 50% uplift reduction in rooftop wind-tunnel tests | Good for edge rows |
| Array sheltering | Interior rows carry ≈0.3–0.6 of edge-row load | Keep blocks compact; heavier edge rows only |
| Single-module-high vertical rows | Half the force, a quarter of the overturning moment | Recommended for any vertical block |
| Align vertical rows with the dominant wind | North–south rows run roughly parallel to the Dell Creek valley axis | Confirm with anemometry; Parleys east winds may cross them |
| Stiff, damped connections | Avoid vortex-shedding and galloping resonance | Required |
| Skirts that block flow beneath the array | Reduce uplift | **Not recommended** — they defeat the open-air surface that keeps oxygen up |
| Hinged or tracking modules that stow flat | Large reductions | Not for a first phase over a culinary source |

---

## 3. Ice: typical and maximum

**Model.** Daily air temperatures simulated for 20,000 winters, built from Mountain Dell Dam's NOAA 1991–2020 normals (5,420 ft, ≈2.5 miles away). Monthly means are −0.8 °C in December, −1.3 °C in January and +1.3 °C in February. Adjustments: −0.5 ± 0.7 °C for Little Dell's higher elevation (partly offset by valley inversions); a whole-winter anomaly with an SD of 2 °C; day-to-day SD of 3.5–5.5 °C. Freeze-up occurs once the 7-day mean falls below −2 °C after 1 December, plus 0–21 days for the deep reservoir to lose heat. Ice then grows by the Stefan relation h = α√FDD with α = 1.7–2.4 cm/(°C·day)^0.5 (lake ice with snow cover), and thaw days erode it.

| Statistic | Annual maximum ice thickness |
|---|---|
| Typical winter (median) | **≈9 in** |
| 1 winter in 10 | ≈15 in |
| 1 winter in 50 | **≈18.5 in** |
| 1 winter in 100 | ≈20 in |
| Probability a winter reaches ≥ 12 in | ≈25% |
| Probability a winter reaches ≥ 18 in | ≈2.6% |
| Winters without full ice cover | ≈4% |

**Context.** Jordanelle, in the colder Heber Valley at ~6,200 ft, has reported 16 in and, in the severe winter of 2022–23, 28 in. Steinaker has reported 5–10 in. Little Dell sits between these. **12 in is therefore a typical-to-heavy winter, not a maximum.** Recommended values are 12 in as the *operating* ice thickness and **20 in for structural design**, both to be replaced with site measurements from at least two winters.

### 3.1 Ice loads on one pile (kN; 1 kN ≈ 0.225 kip)

| Case | 0.6 m pile, 12 in ice | 0.9 m pile, 12 in ice | 0.6 m pile, 18.5 in ice (1-in-50) |
|---|---|---|---|
| Crushing, frozen-in thermal expansion | 200 [98, 305] | 260 [130, 400] | 370 [180, 555] |
| Crushing, moving sheet or break-up floes | 270 [160, 380] | 355 [210, 500] | 495 [295, 695] |
| **With a conical (flexural-failure) collar** | **100 [55, 170]** | 135 [72, 225] | 190 [100, 310] |
| Adfreeze uplift on a bare pile if the stage rises under ice | 350 [130, 565] | 520 [190, 850] | 535 [195, 870] |

*Crushing uses the Korzhavin equation, F = k1 k2 k3 h w σc, with σc of 0.3–1.0 MPa (thermal) and 1.0–2.5 MPa (moving ice). The collar is taken to carry 25–50% of the crushing load, an assumption to be confirmed by test. Adfreeze bond strength is 0.2–1.0 MPa on bare concrete or steel. Whether the stage changes under ice depends on SLCDPU's winter operating rule — a data gap.*

---

## 4. Proposal: ice-tolerant scaffold with pile-guided buoy collars

![Ice-tolerant scaffold with pile-guided buoy collars](../assets/little-dell-ice-tolerant-scaffold.svg)

### Option A — fixed scaffold with buoy collars (recommended)

- **Long-span scaffold.** Truss platforms of about 35 m × 60 m, each on 4–6 piles, as in the HG14 "four-pile platform" design. Zone A needs about 24 platforms and roughly 100–150 piles, against ≈310 for short-span racks. That means far fewer places where ice meets the structure. Fewer, larger piles (≈0.9 m) are easier to protect.
- **Buoy collar on every pile.**
  - **Construction:** a foam-filled, rotomoulded HDPE collar (NSF/ANSI 61 for potable-water contact), about 1.6 m across at the waterline and about 1.4 m tall, sliding on UHMW-PE bearing pads.
  - **Buoyancy:** about 1.0–1.5 m³ of displacement against a mass of about 200–300 kg, so it floats at the waterline in open water.
  - **Under ice:** ice freezes to the collar, not the pile. When the stage rises or falls the collar rides with the sheet, which removes ice-jacking uplift.
  - **Cone shape:** the face is a **downward-breaking cone**, widest at the waterline. Advancing ice bends downward and breaks there, away from the racks, at roughly half the crushing load.
  - **Travel:** guide stops limit travel to the winter operating range.
- **Bubbler backup.** One thermostat-switched diffuser (≈0.5–0.75 kW) per platform keeps a moat of open water around the pile group during cold snaps or if a collar is damaged. About 24 units running ≈1,200 hours a year use ≈16 MWh, about 0.2% of Zone A's output. Bubblers raise oxygen under the ice and mix locally. They must stay well away from the intake and carry open-water warning signs.
- **Clearance.** Rack underside at least 6 ft above the maximum design water surface (flood-control pool plus surcharge, wave run-up and ice).

### Option B — bubblers only (backup, not primary)

Lowest capital cost. But a power outage during a cold snap would leave the bare piles exposed to full ice loads with no warning.

> **Discussion — alternative considered and excluded.** A platform carried on pile-guided spar buoys, rising and falling with the stage, was examined and is not part of this proposal. It would put the modules on floats, contrary to the design basis, and in winter the ice sheet locks the buoys so their large waterline area carries the full ice thrust.

### What must be confirmed before Zone A

1. SLCDPU's winter rule curve: does the stage change under ice, and by how much?
2. On-site ice thickness and temperature measurements for at least two winters.
3. A winter prototype test of one collar on an instrumented pile, with strain gauges.
4. Dam-safety review of pile installation and of bubbler operation near the embankment.
5. A site wind study, and wind-tunnel testing of the chosen layout.

---

## 5. What this changes in the Little Dell plan

- **Zone A pairing:** the "tilted" half of the paired demonstration should be **east–west 10° dual tilt**, compared against **single-module-high vertical bifacial** rows. Both sit on long-span platforms with buoy collars.
- **Ice is now quantified:** 12 in operating and 20 in structural design ice, replacing the earlier "unresolved" statement.
- **Cost:** collars, bubblers and long-span trusses are not yet priced. Carry a structural contingency until they are.

---

## Sources

- [Salt Lake City design criteria, 2024 IBC/IRC (basic wind speed)](https://www.slc.gov/buildingservices/wp-content/uploads/sites/9/2026/07/SLC-Design-Criteria-2024-IBC_IRC.pdf)
- [FEMA: ASCE 7-22 wind highlights](https://FEMA.gov/sites/default/files/documents/fema_asce-7-22-wind-highlights_fact-sheet_2022.pdf)
- [Mountain Dell Dam climate normals, NOAA 1991–2020 (Climate-Charts)](https://climate-charts.com/USA-Stations/UT/USC00425892.html)
- [Salt Lake City monthly solar radiation (MyPerfectWeather)](https://myperfectweather.com/api/cityinfo/49035Sal/degF/Average-Weather-in-Salt-Lake-City-Utah-United-States-Year-Round)
- [Average solar production in Utah (NREL-based table), Shrink That Footprint](https://shrinkthatfootprint.com/average-solar-production-in-utah-usa/)
- [USACE EM 1110-2-1612, Ice Engineering](https://www.damtoolbox.org/images/8/8a/Ice_Engeering_USACE_Document.pdf)
- [Ice loads: crushing (Korzhavin) and flexural (cone) failure](https://rwu.pressbooks.pub/oceanhydro/chapter/ice-loads/)
- [CRREL: ice-induced vertical forces and jacking on piles](https://openpolar.no/Record/ftdtic:ADA159350)
- [Stefan's equation for ice growth](https://en.wikipedia.org/wiki/Stefan%27s_equation)
- [Jordanelle Reservoir State Park reports 16 inches of ice](https://sportfishingreport.com/fish_reports/196634/jordanelle-reservoir-state-park-is-reporting-16-inches-of-ice.php)
- [Steinaker reservoir fully capped with 5–10 inches of ice](https://www.sportfishingreport.com/fish_reports/196114/the-reservoir-is-now-fully-capped-with-an-ice-thickness-of-5-10-inches.php)
- [NASA (1980): wind loads on flat-plate photovoltaic arrays — fences and load alleviation](https://ntrs.nasa.gov/citations/19800003315)
- [Solar panel wind deflector — wind-tunnel uplift reduction (patent US9003739)](https://patents.google.com/patent/US9003739)
- [SERI/Colorado State heliostat wind-load study — porosity and sheltering (NREL)](https://www.nrel.gov/docs/legosti/old/2169.pdf)
- [China commissions 1 GW open-sea pile-mounted solar (HG14), pv magazine](https://www.pv-magazine.com/2025/12/29/china-commissions-worlds-largest-1-gw-open-sea-offshore-solar-project/)
- [Optimization and performance of bifacial modules: global perspective, arXiv](https://arxiv.org/pdf/1709.10026)
