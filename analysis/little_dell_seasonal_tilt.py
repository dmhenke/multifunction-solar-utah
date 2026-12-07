"""Little Dell — seasonally adjustable tilt schedules vs fixed tilt, and a specific-yield check.
Reuses the irradiance model of little_dell_tilt.py (same equations, same calibration). numpy port of the
'seasonal' block in little_dell_engineering.R."""
import numpy as np, json, sys, importlib.util, types
src = open(__file__.replace("little_dell_seasonal_tilt.py", "little_dell_tilt.py")).read()
head = src.split("# precompute per-draw")[0]            # definitions only (geometry, poa)
ns = {}; exec(compile(head, "little_dell_tilt_head", "exec"), ns)
poa, H0, KT_MEAN, NDM = ns["poa"], ns["H0"], ns["KT_MEAN"], ns["NDM"]
rng = np.random.default_rng(20261207); N = 300
LAT = ns["LAT"]
d21 = np.radians(-23.44); w10 = np.radians(-30)
alt = np.arcsin(np.sin(LAT)*np.sin(d21)+np.cos(LAT)*np.cos(d21)*np.cos(w10)); az = np.arcsin(np.cos(d21)*np.sin(w10)/np.cos(alt))
gcr = lambda b: min(0.90, 1/(np.cos(np.radians(b))+np.sin(np.radians(b))*np.cos(az)/np.tan(alt)))
M = np.arange(12)
SCHED = {   # month index 0=Jan
 "Fixed 12° (baseline)":            [12]*12,
 "Fixed 39° (annual optimum)":      [39]*12,
 "Two-position: 15° Apr–Sep / 60° Oct–Mar": [60,60,60,15,15,15,15,15,15,60,60,60],
 "Three-position (notes): 20° May–Aug / 40° Mar–Apr & Sep–Oct / 65° Nov–Feb": [65,65,40,40,20,20,20,20,40,40,65,65],
 "Three-position, winter vertical (notes' snow mode): 20 / 40 / 90°": [90,90,40,40,20,20,20,20,40,40,90,90],
 "Monthly optimum (upper bound)":   None,
}
res = {k: {"module": [], "acre": []} for k in SCHED}; extra = {"winter_share_12": [], "poa_12_kwh_m2": [], "snow_loss_12_annual": []}
TILTS = np.arange(0, 91)
for k in range(N):
    kt = np.clip(KT_MEAN + rng.normal(0, 0.035, 12), 0.3, 0.8)
    rho = np.full(12, rng.uniform(0.05, 0.08)); rho[[11,0,1]] = rng.uniform(0.25, 0.70)
    L0 = rng.uniform(0.15, 0.45); bs = rng.uniform(40, 60); bif = rng.uniform(0.65, 0.80)
    E = np.array([poa(kt, rho, t, 0.0, bif=0.10*bif) for t in TILTS]) * NDM          # 91 x 12, kWh/m²/month
    raw12 = E[12].sum()
    sl = L0*np.clip(1-TILTS/bs, 0, 1); loss = np.zeros_like(E); loss[:, [11,0,1]] = sl[:, None]; loss[:, [10,2]] = 0.5*sl[:, None]
    E = E*(1-loss)
    best = E.max(0).sum(); ref_acre = 0.90*E[2:12].max()  # unused placeholder
    fixed39 = E[39].sum()
    for name, sch in SCHED.items():
        if sch is None:
            tot = E.max(0).sum(); steep = TILTS[E.argmax(0)].max()
        else:
            tot = sum(E[sch[m], m] for m in M); steep = max(sch)
        res[name]["module"].append(tot/fixed39)
        res[name]["acre"].append(tot*gcr(steep))
    extra["winter_share_12"].append(E[12, [11,0,1]].sum()/E[12].sum())
    extra["poa_12_kwh_m2"].append(E[12].sum())
    extra["snow_loss_12_annual"].append(1-E[12].sum()/raw12)
q = lambda x: [float(np.percentile(x, p)) for p in (2.5, 50, 97.5)]
base_acre = np.array(res["Fixed 12° (baseline)"]["acre"])
out = {}
for name in SCHED:
    out[name] = {"per_module_vs_fixed39": q(res[name]["module"]), "per_acre_vs_fixed12": q(np.array(res[name]["acre"])/base_acre)}
out["_winter_share_of_annual_at_12deg"] = q(extra["winter_share_12"])
out["_annual_POA_at_12deg_kWh_m2"] = q(extra["poa_12_kwh_m2"])
out["_snow_loss_annual_at_12deg"] = q(extra["snow_loss_12_annual"])
pr = np.random.default_rng(1).uniform(0.78, 0.86, len(extra["poa_12_kwh_m2"]))   # performance ratio incl. over-water cooling
out["_specific_yield_at_12deg_kWh_per_kWp"] = q(np.array(extra["poa_12_kwh_m2"])*pr)
json.dump(out, open(sys.argv[1], "w"), indent=1)
for k, v in out.items(): print(k, "→", v)
