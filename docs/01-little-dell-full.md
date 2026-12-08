# Little Dell Reservoir — Elevated Over-Water Photovoltaic Pre-Feasibility Site Plan

> **Design basis:** modules are mounted on racks several feet above the water, carried on piles fixed in the reservoir bed. Nothing rests on the water surface. This replaces the floating-array basis used in earlier drafts.

**Site:** Little Dell Reservoir, Parleys Canyon, Salt Lake County, Utah
**Owner/operator:** Salt Lake City Department of Public Utilities (SLCDPU)
**Date:** 17 August 2026
**Companion drawings:** `assets/little-dell-site-plan.svg` (plan) · `assets/elevated-over-water-pv-section.svg` (cross-section) · `assets/little-dell-ice-tolerant-scaffold.svg` (ice-tolerant scaffold) · `assets/little-dell-tilt-analysis.svg` (inclination)
**Companion strategy document:** *Multifunction Solar on Utah's Public Waters and Working Lands*

---

## 1. Status, Purpose and Limitations

This is a **Class 5 pre-feasibility site plan** (AACE International classification; expected accuracy −30% / +50%). It exists to make a specific, quantified proposition discussable with SLCDPU, not to support permitting or construction.

**What this document is not:** it is not based on survey, bathymetry, geotechnical, or metocean data. Shoreline geometry, bathymetric contours, pile lengths, and the positions of the intake tower, spillway, access road, and any existing electrical service are **schematic**. Every one of them must be replaced with as-built and survey data before this advances.

**Where Little Dell sits in the overall strategy.** Little Dell is a **Phase 4** site in the companion strategy document — deliberately *not* a first mover. The reason is structural: the drinking-water framing that makes the site attractive is the same framing that makes its owner maximally risk-averse. This site plan should be used as a credibility artifact and a conversation opener with SLCDPU, and as the target that Phase 2 demonstration data is designed to unlock. Section 14 identifies the site that should be built first.

---

## 2. Site Parameters

### 2.1 Verified or well-attested

| Parameter | Value | Source confidence |
|---|---|---|
| Storage capacity | 20,500 acre-feet | Attested by multiple sources |
| Full-pool surface area | ≈249 acres | Attested; internally consistent with capacity |
| Mean depth (derived) | 82 ft (20,500 af ÷ 249 ac) | Derived — this cross-check validates the pair above |
| Maximum depth | ≈200 ft | Consistent with a 224 ft dam |
| Dam | Zoned earthfill, 224 ft high, ≈1,700 ft crest | Attested |
| Constructed | 1987–1993 | Attested |
| Project sponsors | USACE, Metropolitan Water District of Salt Lake City, Salt Lake County | Attested |
| Authorized purposes | Culinary water supply, flood control, wildlife enhancement | Attested |
| Watershed status | Parleys Canyon Protected Watershed; ≈25% of SLCDPU service-area culinary supply originates in these watersheds | Attested (SLCDPU) |
| Use restrictions | No motorized craft, no paddleboards, no dogs, no swimming; fishing permitted, artificial lures only | Attested (SLCDPU) |
| Fishery | Bonneville cutthroat trout brood stock (catch-and-release), plus brook and brown trout | Attested |
| Nearby cultural resource | Little Dell Station, NRHP-listed 1971, ≈1,000 ft NE of the reservoir's north tip | Attested |

### 2.2 Assumed — must be replaced with site data

| Parameter | Assumed value | Note |
|---|---|---|
| Full-pool water surface elevation | ≈5,790 ft | Published figures range 5,774–5,798 ft. Obtain the operating stage–area–capacity table from SLCDPU. |
| Gross annual lake evaporation | 3.0 ft/yr | **The weakest number in this plan.** A cold, deep, canyon-shaded, high-elevation reservoir plausibly evaporates 2.2–3.0 ft/yr. Regional pan data is not adequate. |
| Seasonal stage range and flood-control pool | Not established | Sets the rack height (underside ≥ 6 ft above the maximum design water surface) and the exposed pile length at minimum pool. Non-negotiable data need. |
| Bathymetry | Not established | **Decides where piles are feasible at all** (§5.2). |
| Ice-cover duration and thickness | Not established | Drives a first-order feasibility question (§6.4). |
| Existing electrical service at dam/recreation area | Not established | Determines whether interconnection is trivial or project-defining. |
| Design wind speed / fetch-limited wave height | Not established | Canyon channelling may produce a directional wind regime worse than regional averages suggest. |

---

## 3. Siting Constraints Inventory

The array zones in §4 are what remains after subtracting the following. Each exclusion is shown on the drawing.

| # | Constraint | Basis | Effect on layout |
|---|---|---|---|
| C-1 | **Dam safety exclusion** | Embankment protection, spillway approach hydraulics, intake-tower access, emergency drawdown | 500 ft standoff from the dam axis; no piles, no array, no cable crossing within the zone |
| C-2 | **Inflow delta exclusion** | Dell Creek delta sediment deposition; shallow and stage-variable; tributary access for spawning fish | Northern basin fully excluded (≈35 acres) |
| C-3 | **Littoral shelf — re-scoped** | Bonneville cutthroat and brook/brown trout littoral habitat; macrophyte zone; drawdown-exposed bench | The floating plan excluded the whole band, partly because floats would ground at drawdown. Piles remove that reason. The remaining reason is habitat: no piles or canopy over spawning areas or dense macrophyte beds identified with Utah DWR; elsewhere, wider row spacing to admit light. |
| C-8 | **Water-depth limit (pile feasibility)** | Precedent over-water pile arrays stand in ≈3–13 ft of water; cost rises steeply with depth | Arrays limited to full-pool depth ≲ 40 ft pending geotechnical work (§5.2) |
| C-4 | **Parleys Creek diversion inflow** | Localized mixing and turbidity plume; SLCDPU operational access | Local standoff on the west shore |
| C-5 | **Recreation and navigation** | Hand-launch ramp, shore fishing access, non-motorized craft circulation | Clear corridor from the ramp to open water; array kept off the west shore near the day-use area |
| C-6 | **Primary viewshed** | Little Mountain Pass / Emigration Canyon overlook; Little Dell Station NRHP setting | Coverage cap; low-profile, non-reflective, dark-toned components; no onshore structures visible from the overlook |
| C-7 | **Drinking Water Source Protection** | Utah Admin. Code R309-605; Zone 1 for reservoirs = ½ mile from the high-water mark | Requires a DWSP Plan amendment covering the entire project footprint including staging areas |

---

## 4. Array Configuration

### 4.1 Schedule of areas

| Zone | Phase | Area (ac) | Coverage of full pool | Capacity (MW_dc) | Energy (MWh/yr) | Evaporation saved (af/yr) |
|---|---|---|---|---|---|---|
| **A** | 1 — Demonstration | 12.45 | 5.0% | 4.98 | ≈8,200 | ≈14 |
| **B** | 2 — Build-out | 30.00 | 12.1% | 12.00 | ≈19,800 | ≈34 |
| **C** | 3 — Build-out | 20.00 | 8.0% | 8.00 | ≈13,200 | ≈23 |
| **Total** | | **62.45** | **25.1%** | **24.98** | **≈41,200** | **≈71** (95% UI 31–122) |

### 4.2 Basis of the numbers

- **Power density 0.40 MW_dc/acre.** Carried over from the earlier low-tilt basis. Elevated arrays spaced more widely to let light reach the water would carry less capacity per acre — a trade-off to settle with Utah DWR (C-3).
- **Specific yield 1,650 MWh/MW_dc·yr** — *probably ≈10% optimistic. Lac des Toules (5,938 ft) measured 1,418 kWh/kWp against >1,800 projected, and this project's irradiance model gives ≈1,500 [1,400, 1,620] kWh/kWp at 12°. Read the energy figures in this plan as upper-end; see `docs/07-high-elevation-precedents-and-talking-points.md`.* This is *lower* than the 1,750 figure used in the companion strategy document's generic screening, and deliberately so: over-water arrays are normally installed at 10–15° tilt for wind-load reasons rather than the ≈30° latitude-optimal tilt, which costs roughly 5–8% of annual yield. A gain of several percent from module cooling over water is netted against that penalty. At 5,790 ft with meaningful winter snow, low tilt also sheds snow poorly — see §6.5.
- **Evaporation suppression ≈40% beneath the elevated canopy (95% UI ≈18–64%).** No lake measurement exists for elevated arrays. Floating arrays measure 44% at full scale and canal-top studies assume 44–90% for fully covered canals; an open-sided canopy blocks radiation but lets wind pass beneath, so suppression is set lower than both. A small downwind-sheltering bonus is added. Values in the table are medians with 95% uncertainty intervals from the Monte Carlo projections (`docs/05-quantitative-ecological-projections.md`). Note that whole-reservoir suppression is *not* simply suppression × coverage: an array alters wind field and surface temperature beyond its own footprint, in both directions. The number above should be read as an upper bound pending measurement.
- **Module count:** ≈8,300 modules at 600 W for Zone A; ≈41,600 at full build-out.

### 4.3 Context for the energy number

Full build-out (≈41,200 MWh/yr) is roughly the annual consumption of **4,500–5,000 Utah households**, or a meaningful fraction of SLCDPU's own pumping and treatment load. Zone A alone (≈8,200 MWh/yr) is a real, non-token quantity.

### 4.4 Context for the water number — read this before using it

Full build-out saves about **71 acre-feet per year (95% UI 31–122)**, which is approximately **0.08% (0.04–0.14%) of SLCDPU's annual water delivery** (≈80,000–97,000 acre-ft/yr). This is a genuinely small number.

**Do not present Little Dell as a water conservation project.** The evaporation benefit is real, measurable, and worth quantifying — but it is not the case for the project and will not survive a competent engineer's scrutiny as such. The case for Little Dell is:

1. Distributed generation at a site with existing access, existing land control, and proximity to load;
2. A water-quality intervention — reduced solar radiation at the surface suppresses algal production and may reduce disinfection-byproduct precursor loading, which is a direct benefit to SLCDPU's treatment obligation;
3. The best-instrumented over-water PV research site in the Intermountain West.

---

## 5. Elevated Structure and Pile Foundations

![Cross-section of an elevated, pile-mounted over-water PV array](../assets/elevated-over-water-pv-section.svg)

### 5.1 Design concept

**Nothing rests on the water.** Modules sit on fixed racks whose underside is at least **6 ft above the maximum design water surface**, carried on piles driven or drilled into the reservoir bed. Because Little Dell is a flood-control reservoir, the design water surface is the top of the flood-control pool plus surcharge, wave run-up and ice — **not** normal full pool. Those elevations must be obtained from SLCDPU and USACE (§15).

- **10–15° fixed tilt**, rows oriented east–west, azimuth due south. Rows spaced so that a share of direct and diffuse light still reaches the water (§9 monitors the result).
- **Maintenance from walkways on the rack structure**, not from boats on the water wherever practicable; any boat access by non-motorized or electric craft only, consistent with the existing restriction.
- **No hydraulic actuation, no tracking, no fluids on the structure.**
- **What the change from floating removes:** floats in contact with drinking water, mooring lines and anchors that move with the stage, the risk of the array grounding on the shelf at drawdown, and ice sheets bearing directly on the array. The water surface beneath stays open to air and wind, which is why the projected oxygen penalty is roughly a third of the floating case (§9, `docs/05-quantitative-ecological-projections.md`).
- **What it adds:** foundations in the reservoir bed, pile installation noise and sediment disturbance, ice loads on piles, and a taller visual profile.

### 5.2 The depth constraint — the decisive finding for this site

Every large pile-mounted over-water array found stands in **shallow water**. The 1 GW HG14 offshore array in Shandong (commissioned December 2025) uses fixed piles in **1–4 m (≈3–13 ft)** of water; Chinese aquaculture and reservoir arrays are similar. Little Dell has a **mean depth of 82 ft and a maximum of about 200 ft**.

| Option | Where | Pile length (water + embedment) | Assessment |
|---|---|---|---|
| **1. Shallow-margin siting** | Upper basin and perimeter areas with full-pool depth ≲ 40 ft | ≈60–90 ft | Buildable with conventional marine piling. Overlaps the littoral shelf that the floating plan excluded — see C-3. |
| **2. Deep-basin siting** | Central basin as drawn in the floating layout (≈80–200 ft deep) | ≈120–250+ ft | Offshore-scale foundations in a drinking-water reservoir, with pile-installation vibration near an earthfill dam. **Not recommended.** |

**Recommendation: Option 1, at demonstration scale (Zone A) only, pending a bathymetric survey.** The zone positions on the site-plan drawing are schematic and must be moved to the shallowest qualifying water once bathymetry exists. The ≲ 40 ft limit is a planning assumption, not a design value; the geotechnical investigation sets the real one.

### 5.3 Piles

- **Count:** a projected **≈310 [110, 650]** piles for Zone A and **≈1,550 [540, 3,250]** at full build-out (95% uncertainty intervals), depending mainly on span. Large-span truss platforms need far fewer piles than short-span pond racks.
- **Bed footprint:** ≈160 m² [40, 540] for Zone A — under 0.1% of the zone's water surface.
- **Material (culinary source):** precast, fully cured prestressed-concrete piles, or stainless/duplex steel. **No zinc galvanizing, no coal-tar or biocidal coatings, no in-situ grouting below water.**
- **Installation:** drilled or vibratory installation preferred over impact driving, to limit underwater noise and vibration transmitted toward the dam; silt curtains around each work area; installation outside cutthroat spawning windows.
- **No piles within the dam safety exclusion zone** under any configuration.

### 5.4 What must be modelled before this is credible

1. Bathymetric survey and the resulting area with full-pool depth ≲ 40 ft outside the dam-safety and delta exclusions.
2. Design water surface: top of flood-control pool, surcharge, wave run-up and ice.
3. Ice loads on piles — sheet-ice thrust, and **ice-jacking** (ice frozen to piles lifting them as the stage rises).
4. Geotechnical capacity and embedment of reservoir-bed sediments; scour around piles.
5. Vibration transmission from pile installation toward the embankment, reviewed by dam-safety engineers.

### 5.5 Module orientation option — vertical bifacial

![Tilted versus vertical bifacial orientation](../assets/module-orientation-options.svg)

Option V mounts two-sided modules vertically, facing east and west, in rows running north–south on the same piles and racks. Same footprint, median [95% uncertainty interval]:

| | Tilted (baseline) | Vertical bifacial |
|---|---|---|
| Capacity, full build-out | 25.0 MW_dc | 12.6 [10.1, 15.4] MW_dc |
| Annual energy, full build-out | 41,200 [39,300, 43,100] MWh/yr | 18,700 [14,500, 23,700] MWh/yr |
| Evaporation saved | 71 [31, 122] acre-ft/yr | 35 [12, 72] acre-ft/yr |
| Light reduction under the array | 60% [40, 79] | 24% [11, 42] |
| Oxygen deficit under the array | 0.41 [0.09, 0.87] mg/L | 0.18 [0.04, 0.43] mg/L |
| Piles, full build-out | ≈1,550 [540, 3,250] | ≈1,050 [390, 2,180] |

- **For:** far less shading of the water, a smaller oxygen penalty, snow sheds from vertical faces (a real problem for 10–15° tilt at 5,790 ft), and morning and evening output peaks.
- **Against:** water reflects only 5–8% of light, so the rear faces gain little and output per MW falls; wide row spacing halves the capacity per acre; vertical faces carry larger wind loads onto the piles. Matching tilted output would need ≈137 [109, 176] acres of water under ~40 ft deep — more than the reservoir is likely to offer.
- **Recommendation:** split Zone A into paired tilted and vertical blocks. The demonstration then measures evaporation, light, oxygen, snow and energy for both orientations at the same site.

### 5.6 Engineering screening — inclination, wind and ice

Full analysis: `docs/06-little-dell-engineering-tilt-wind-ice.md`. Medians with 95% uncertainty intervals.

| Question | Finding |
|---|---|
| Best tilt, summer (June–August) | **11° [10, 12]** |
| Best tilt per module, whole year | **39° [36, 43]** with snow losses; 34° without |
| Best tilt, winter | 68° [64, 72] |
| Best layout per acre (the binding limit here) | **East–west dual tilt at ≈10°**: 98% of maximum energy per acre, 1.21× the 12° south layout, lowest wind load |
| Vertical bifacial vs 12° baseline, per module | 96% [90, 101] |
| Wind (105 mph, Exposure D, 5,790 ft) | ≈20 psf; force per metre of row is 2.4× higher at 39° than at 12°, and 2.6× for portrait vertical rows |
| Ice, typical winter maximum | ≈9 in; ≥ 12 in in about 1 winter in 4 |
| Ice, 1-in-50 / 1-in-100 winter | ≈18.5 in / ≈20 in → **design 12 in operating, 20 in structural** |
| Ice load, 0.6 m pile, 12 in ice | 200–270 kN bare; ≈100 kN with a conical collar |

**Recommended structure:** long-span truss platforms (≈35 m × 60 m on 4–6 piles; ≈100–150 piles for Zone A instead of ≈310). Each pile carries a **pile-guided buoy collar**: a foam-filled HDPE downward-breaking cone that rides up and down with the ice, removing ice-jacking uplift and roughly halving the lateral load. Thermostat-switched bubblers serve as backup. A buoy-supported (floating) scaffold was considered and rejected: the modules would then rest on floats, and the ice would lock the buoys.

---

## 6. Drinking-Water Materials and Contamination-Control Protocol

**This is the section that determines whether the project happens.** SLCDPU's institutional risk calculus reduces to one question: does this introduce a contamination pathway into a culinary source? The correct response is not a probability argument. It is engineered elimination of the pathway, documented item by item.

### 6.1 Prohibited on the water

| Prohibited | Rationale |
|---|---|
| Polymer-backsheet PV modules | Backsheet degradation and fluoropolymer (PFAS) release into the water column |
| Galvanized steel, zinc anodes, any sacrificial anode | Zinc and cadmium leaching |
| Copper-bearing or biocidal antifouling coatings | Direct toxicant introduction |
| Hydraulic systems, oil-filled transformers, oil-filled switchgear, engine-driven equipment | Petroleum-product release pathway |
| Batteries or energy storage on the water | Electrolyte release pathway |
| PVC in submerged service | Plasticizer leaching |
| Wet-cast concrete placement in or over water | Uncured cement leachate, high pH plume |

### 6.2 Required

| Requirement | Specification |
|---|---|
| Modules | **Glass–glass, frameless or anodized-aluminium-framed, no polymer backsheet.** Chosen for leachate control and durability — the bifacial gain over water is small (water albedo ≈5–8%) and is not the justification. |
| Piles | Precast, fully cured prestressed concrete or stainless/duplex steel; leachate-tested; no zinc, coal-tar or biocidal coatings |
| Racks | 316 stainless or anodized aluminium; all components above the design water surface |
| Fasteners and hardware | 316 stainless steel throughout; no dissimilar-metal couples |
| Cabling | Double-insulated, halogen-free, within continuous HDPE conduit; no jointed splices below water |
| Pile installation | Drilled or vibratory; silt curtains; no in-situ grouting below water |
| Power electronics | **All inverters, transformers, switchgear and metering onshore.** DC only on the structure. |
| Transformer | Dry-type, or natural-ester fluid within full secondary containment sized to 110% of fluid volume |
| Onshore compound | Bunded, impermeable-surfaced, sited outside the R309-605 immediate protection area to the extent feasible |
| Construction | Pile installation from a barge or from the shore at drawdown, with deployed spill boom; refuelling and any hydraulic maintenance strictly onshore |

### 6.3 Verification programme

- Pre-installation leachate testing of every water-contacting material under site-representative temperature and pH.
- Baseline water-quality monitoring for a **minimum of 12 months before installation** — this is what makes any subsequent claim defensible, and it is the single most common omission in over-water PV proposals.
- Post-installation monitoring on the schedule in §9, with pre-registered thresholds and an agreed removal trigger (§11).

### 6.4 Ice

At ≈5,790 ft, sheet ice will form. Elevating the array keeps ice off the modules, but the piles must carry **sheet-ice thrust** and resist **ice-jacking** — ice frozen to a pile lifting it as the stage rises, a known failure mode for piles in freezing reservoirs. Options are (a) embed piles deep enough to resist uplift and size them for thrust, (b) fit low-adhesion sleeves or ice collars at the waterline band, or (c) a bubbler system around pile groups, which adds equipment and energy demand. **This must be resolved analytically before Zone A is proposed to SLCDPU**, because it will otherwise be the first question a dam-safety engineer asks.

**Quantified (December 2026):** typical winter maximum ≈9 in; ≥ 12 in in about 1 winter in 4; ≈18.5 in at 1-in-50 and ≈20 in at 1-in-100. Design for 12 in operating and 20 in structural ice. The recommended answer is pile-guided buoy collars on long-span platforms, with bubblers as backup — see §5.6 and `docs/06-little-dell-engineering-tilt-wind-ice.md`.

### 6.5 Snow

Low tilt (10–15°) sheds snow poorly. Expect material winter production losses and specify structural snow loading accordingly. Do not model this site with a flat annual capacity factor.

---

## 7. Electrical and Interconnection

**Configuration:** DC collection on the water → submarine DC cable in continuous conduit → shore transition vault → onshore inverter/transformer compound → point of interconnection.

- 1500 V DC collection minimizes conductor size and loss over the ≈300–600 m water-to-shore run.
- The onshore compound is sited near the existing access road terminus to avoid new ground disturbance and to keep all serviceable equipment outside the water body.

**Who owns the grid.** Salt Lake City does not operate an electric utility. Rocky Mountain Power (RMP) serves the city and Parleys Canyon, so "connecting to the grid" means either an RMP interconnection or wiring directly to an existing SLCDPU meter.

**What is known about nearby infrastructure.** No public source found names the substation or line voltage serving Little Dell. RMP describes one of its two main transmission feeds to Park City and the Wasatch Back as running up Parleys Canyon, almost certainly along the I‑80 corridor. That places a transmission line roughly 1–2 miles from the dam (an inference from the map, not a stated figure).

### 7.1 Candidate connection points, nearest first

| Option | Approx. distance | Suits | Notes |
|---|---|---|---|
| Existing service at Little Dell Dam and the recreation area | On site | Pilot, ≈0.1–1 MW | Dam instrumentation, outlet gates and recreation facilities must already have RMP service. Probably small, but the cheapest first step. |
| Little Dell penstock and bypass-pipeline works | On site to ≈1 mi | Pilot or on-site use | SLCDPU is building a new penstock and a bypass pipeline from Little Dell to the Parleys treatment plant. Any valves or pumps there are SLCDPU load the array could serve directly. |
| RMP distribution lines along SR‑65 / I‑80 near Mountain Dell | ≈1–2 mi | Zone A, ≈5 MW | Mountain distribution lines can often take a few MW; a full 5 MW may require an upgrade. RMP's study decides. |
| Parleys Canyon transmission line | ≈1–2 mi (estimate) | Full build-out, ≈25 MW | Above ≈20 MW this becomes a transmission interconnection with an on-site substation: higher cost, longer queue. |
| Parleys Water Treatment Plant (SLCDPU load) | ≈7–9 mi down canyon | Large SLCDPU load | A dedicated line this far is rarely economic; use a billing arrangement (7.2, item 2) instead. |

### 7.2 Commercial structures, in order of value — all require verification

1. **On-site use at retail value.** Offsetting SLCDPU load at the dam is worth the most per MWh, but the load there probably supports only a pilot.
2. **Credit against SLCDPU loads elsewhere.** Ask RMP and the Public Service Commission whether a government customer can apply credit from this site to bills at other SLCDPU sites (meter aggregation), and whether Salt Lake City's renewable-supply arrangements (as used for the 80 MW Elektron Solar farm) could include an on-system array.
3. **Net billing export (Schedule 137).** The export credit rate was *lowered* effective 1 March 2026, which weakens export economics.
4. **Sale for the full build-out.** A qualifying-facility sale to RMP, or a supply contract through Utah Renewable Communities, at roughly wholesale value.

### 7.3 First steps

- **Ask RMP:** which substation and feeder serve Little Dell Dam, at what voltage and capacity; and request a pre-application screen for ≈5 MW and ≈25 MW at the dam.
- **Ask SLCDPU:** the dam's electric service details, 12 months of meter data, and planned loads for the penstock project.
- **Desk check:** Open Infrastructure Map (openinframap.org) shows mapped lines and substations around Mountain Dell and Parleys Summit. Treat it as a first look and confirm with RMP.
- **Size the pilot to the dam's existing service** so the first phase avoids a full interconnection study.

*Sources:* [KPCW — RMP transmission feeds via Parleys and Provo canyons](https://www.kpcw.org/park-city/2023-05-08/rocky-mountain-power-wildfire-mitigation-project-nears-completion); [Utah PSC docket 16-035-09](https://pscdocs.utah.gov/electric/16docs/1603509/271955RMPPetRev2-19-2016.pdf); [Sunrise Engineering — Little Dell–Parleys bypass pipeline](https://sunrise-eng.com/?p=784); [SLC — Elektron Solar](https://www.slc.gov/sustainability/climate-positive/elektron-solar/); [Utah PSC — Schedule 137 update, March 2026](https://pscdocs.utah.gov/electric/26docs/26035T03/343975TrfAprvlLtrfromPSC2-23-2026.pdf).

---

## 8. Construction Access and Staging

- **Access:** existing paved switchback road from the SR-65 gate to the water. Confirm load rating; the road was built for recreation traffic, not pile, rack and module deliveries.
- **Staging and assembly:** the existing day-use area is the only realistic flat ground for pile and rack laydown. Assess whether it suffices without expanding the disturbed footprint.
- **Pile installation:** from a small barge, or — for shallow-margin piles — from the exposed bed during drawdown, which avoids in-water work and turbidity altogether. Any barge launch arrangement must be temporary and fully restorable.
- **Season:** construction window constrained by winter access closure and ice. Assume a single summer–autumn season for Zone A.
- **Sediment and runoff control** throughout, per R309-605 obligations, with the recognition that any turbidity event in a culinary source is a reportable and reputationally costly incident.

---

## 9. Monitoring and Instrumentation Plan

The monitoring programme is not an add-on. **It is the reason this project should be approved**, and its cost should be presented as such. Design it to be publishable.

### 9.1 Design

Paired treatment–control (BACI: Before–After, Control–Impact), with a **minimum 12-month pre-installation baseline**, treatment stations under the array (T1, T2) and a depth-matched control station in open water (C1). Pre-register hypotheses and the analysis plan before installation.

### 9.2 Instrumentation

| Parameter | Method | Stations |
|---|---|---|
| Evaporation | Evaporation pans beneath the canopy and in open water, plus an eddy-covariance mast; independent estimate via energy-balance closure | T1, C1 |
| Water temperature profile | Thermistor chain, 1 m resolution to 20 m, 15-minute logging | T1, T2, C1 |
| Dissolved oxygen | Optical sondes at 3 depths | T1, C1 |
| PAR attenuation | Sensors at surface, 0.5, 1, 2, 5 m | T1, C1 |
| Chlorophyll-a, phycocyanin | In-situ fluorometry plus periodic grab verification | T1, C1 |
| DBP precursors | TOC, DOC, UV254, SUVA — monthly, plus event sampling | T1, C1, raw intake |
| Trace metals | Zn, Cu, Pb, Sb, Cr, Ni — quarterly | T1, C1, raw intake |
| Microplastics / polymer fragments | Annual, standardized protocol | T1, C1 |
| Fish movement | Acoustic telemetry array, tagged Bonneville cutthroat | Reservoir-wide |
| Avian use | Point counts plus time-lapse camera; nesting and perching survey | Array and control shorelines |
| Meteorology | Wind speed/direction, RH, air temperature, GHI/POA | Array mast |
| Water level and waves | Pressure transducer, wave staff | Array |
| PV performance | Module-level output, back-of-module temperature | Array |
| Pile and rack integrity | Strain gauges on representative piles; ice-load and uplift monitoring; annual dive/ROV inspection of pile bases and scour | Array |

### 9.3 Pre-registered primary hypotheses

- **H1:** Under-array evaporation is reduced relative to the depth-matched control, with the effect size estimated rather than assumed.
- **H2:** Under-array PAR attenuation reduces phytoplankton biomass, with a measurable change in DBP precursor concentration at the raw intake.
- **H3:** No detectable increase in regulated or unregulated contaminants attributable to array materials, evaluated against pre-registered detection thresholds.
- **H4:** Array presence does not alter Bonneville cutthroat habitat occupancy or thermal refuge use beyond the pre-specified equivalence bounds.

Note that **H3 and H4 are framed as equivalence tests, not null-hypothesis tests.** Failing to reject a null is not evidence of safety, and a regulator with a good statistician will say so.

---

## 10. Preliminary Cost (Class 5, −30% / +50%)

| Item | Zone A (4.98 MW) | Full build-out (24.98 MW) |
|---|---|---|
| Elevated pile-mounted system, shallow-water piles, at ≈$2.10/W_dc | $10.5 M | $52.5 M |
| Monitoring programme (baseline + 3 yr operation) | $0.6 – 1.0 M | $1.2 – 1.8 M |
| Permitting, studies, ice/wave/geotech analysis | $0.4 – 0.8 M | $0.8 – 1.5 M |
| Decommissioning bond (see §11) | to be set | to be set |
| **Indicative total** | **$11.5 – 12.3 M** | **$54.5 – 55.8 M** |

**Caveat:** ≈$2.10/W_dc is an assumption for shallow-water piles; no US price data for pile-mounted over-water PV were found. It excludes ice-hardening, and it does **not** apply to deep-basin siting (Option 2, §5.2), which is unpriced and would cost several times more. Treat capital cost as the least certain number in this plan.

Levelized cost lands near **$118/MWh** in the playbook's screening model run on the elevated basis ($2.10/W_dc, 1,650 kWh/kWp); at the ≈1,500 kWh/kWp yield check it is ≈$130/MWh. At wholesale power values this does not pay for itself on electrons alone — which is precisely why §7 option 1 (retail-rate load offset) is the pivotal commercial question.


### 10.1 Funding

Grants can fund the research programme but not the array. A realistic split:

| Phase | Likely funders |
|---|---|
| Evidence base (baseline monitoring, Signal Hill, treatment-basin pilot) | NSF CBET (EWRE or Transport Phenomena; accepted anytime), Wilkes Center seed grant, USGS 104(b) via the Utah Center for Water Resources Research, Rocky Mountain Power Blue Sky, Clean Water SRF loans for a wastewater-plant array |
| Site characterization (bathymetry, geotechnical work, ice-collar prototype) | SLCDPU budget, Utah Energy Research Grant (*verify*), DOE or NSF SBIR if the venture leads |
| Zone A construction (≈$11.5–12.3 M) | SLCDPU capital, bonds or a third-party PPA; up to $3 M from WaterSMART Enhancing Water Resources Projects with SLCDPU as applicant (next deadline 8 Sept 2027) |

No federal tax credit is likely, and universities cannot apply to WaterSMART. Full catalogue: `docs/08-funding-and-grants.md`.

---

## 11. Removal and Reversibility

Removability is the single strongest structural argument available for this project, and it should be written into the approval rather than merely asserted.

- **Complete removal capability:** modules, racks and cabling recoverable; piles extracted, or cut at the bed and the stubs shown to be inert.
- **Decommissioning bond** posted before installation, sized to full removal and site restoration at third-party rates.
- **Pre-agreed removal triggers,** written into the agreement, e.g. any confirmed exceedance of a pre-registered water-quality threshold attributable to the array; any dam-safety finding; any structural failure event; failure to meet H3/H4 equivalence bounds at the 3-year review.
- **Time-limited initial term** for Zone A (suggest 5 years) with renewal contingent on the monitoring record.

An owner who can revoke cheaply approves more readily than one who cannot. Design for that.

---

## 12. Approval Sequence

| Step | Body | Instrument | Notes |
|---|---|---|---|
| 1 | SLCDPU | Internal feasibility concurrence | The real gate. Everything else follows or fails here. |
| 2 | Metropolitan Water District of Salt Lake & Sandy | Concurrence as project partner | Confirm current property and operating interest |
| 3 | **USACE** | To be determined | **Critical unknown.** Little Dell was a federal joint venture; determine whether USACE retains a real-property, dam-safety, or authorization interest that creates a federal approval pathway (and potentially NEPA). Resolve this early — it can change the entire timeline. |
| 4 | Salt Lake County | Land use / co-sponsor concurrence | |
| 5 | Utah Division of Drinking Water | DWSP Plan amendment under R309-605 | |
| 6 | Utah Division of Water Quality | Section 401 certification if a federal permit is triggered; UPDES review | |
| 7 | Utah Division of Water Rights, Dam Safety | Review of any effect on the dam, spillway, or outlet works | |
| 8 | Utah DWR | Fisheries consultation — Bonneville cutthroat brood stock | Engage early; DWR is a potential ally if the telemetry study is well-designed |
| 9 | USACE Regulatory | CWA §404 applicability | Jurisdictional status post-*Sackett* to be confirmed; pile placement may constitute a discharge of fill |
| 10 | SHPO | Section 106 if a federal nexus exists — Little Dell Station NRHP setting | |
| 11 | Rocky Mountain Power | Interconnection application | |
| 12 | Salt Lake City Council | Public process, likely required regardless of legal necessity | Assume a contested public hearing and prepare for it |

---

## 13. Risk Register

| ID | Risk | Likelihood | Consequence | Mitigation |
|---|---|---|---|---|
| R-1 | SLCDPU declines on contamination-risk grounds | **High** | Project ends | Materials protocol (§6); build the evidence base at a non-culinary site first (§14) |
| R-2 | Ice thrust or ice-jacking damage to piles | **High** | Structural failure, debris in a culinary source | Design ice 12 in operating / 20 in structural; pile-guided buoy collars (downward-breaking cones) on long-span platforms; bubbler backup; instrumented prototype pile; §11 removal trigger |
| R-3 | Interconnection capacity inadequate at build-out scale | Medium-high | Zone B/C uneconomic | Confirm early; phase to match available capacity; pursue retail-offset structure |
| R-4 | Public/recreation opposition on viewshed grounds | **High** | Delay, political defeat | Visual simulations, coverage cap, siting away from the overlook axis, early engagement |
| R-5 | Evaporation benefit measures far below assumption | Medium | Credibility damage if oversold | Do not lead with the water claim (§4.4); measure before claiming |
| R-6 | Fisheries impact finding | Medium | Condition or denial | Telemetry study co-designed with Utah DWR; littoral exclusion |
| R-7 | USACE federal interest triggers NEPA | Medium | Multi-year delay | Resolve jurisdiction in Phase 0, before committing resources |
| R-8 | Pile or rack failure dropping debris near the intake or spillway | Low | Severe — dam safety and supply interruption | Conservative pile design, strain monitoring, dam-safety exclusion zone, removal trigger |
| R-9 | Capital cost exceeds estimate due to ice hardening | Medium-high | Project uneconomic | Price the ice solution before committing; treat current capex as unpriced in this respect |
| R-10 | Too little water ≲ 40 ft deep outside exclusions | Medium-high | Demonstration cannot be sited | Bathymetric survey first; fall back to SLCDPU non-culinary basins (§14) |
| R-11 | Pile installation noise or vibration | Medium | Fish injury; dam-safety concern | Drilled or vibratory installation; seasonal timing; vibration monitoring at the embankment |

---

## 14. Recommendation: De-Risk Inside SLCDPU's Own System First

Approaching SLCDPU with Little Dell as the opening proposition asks them to accept an unquantified risk to a culinary source with no prior local evidence. That is a low-probability ask.

**A far better first ask, with the same institutional counterparty:** propose the demonstration on **SLCDPU's own non-culinary water surfaces** — treatment plant basins, backwash and solids-handling ponds, or finished-water storage where an appropriately-rated cover system is already contemplated. These sites carry no raw-source ecological mandate, sit directly adjacent to significant treatment and pumping load (which unlocks the retail-offset economics of §7 option 1), and are under the same director's authority.

That sequence lets you return to Little Dell in three years with SLCDPU's own operating data, generated on SLCDPU's own equipment, answering SLCDPU's own contamination question. It converts the hardest conversation in this plan into the easiest one.

---

## 15. Immediate Data Requests to SLCDPU

Send these as a single, short, non-advocacy information request. It is also the natural pretext for a first meeting.

1. Stage–area–capacity table and current operating rule curve.
2. Historical daily or monthly water surface elevation record (10+ years).
3. Any existing meteorological, evaporation, or water-quality monitoring at or near the reservoir.
4. Bathymetric survey, if one exists post-construction — **the first item that decides whether pile-mounting is feasible here.**
5. Ice-cover observations or records.
6. Location, capacity, and metering arrangement of any existing electrical service at the dam or recreation area.
7. Current Drinking Water Source Protection Plan for the Little Dell / Parleys source.
8. Confirmation of USACE's current real-property and dam-safety interest.
9. Any prior study of solar, hydropower, or other energy development at SLCDPU watershed facilities.
10. Flood-control pool, surcharge and spillway-design water-surface elevations (with USACE) — these set the rack height.
11. Any geotechnical data on reservoir-bed sediments from dam construction.

---

*Class 5 pre-feasibility. Not for construction. All geometry schematic pending survey.*
