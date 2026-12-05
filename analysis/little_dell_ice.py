"""Little Dell — reservoir ice thickness (typical & extreme) and ice loads on piles. numpy port of the R ice block."""
import numpy as np, json, sys
rng = np.random.default_rng(20261206)
W = 20000                                   # simulated winters
# Mountain Dell Dam (5,420 ft), NOAA 1991–2020 normals: monthly mean = (max+min)/2, °F -> °C, Nov..Mar
tmax = {"Nov":52.3,"Dec":39.5,"Jan":39.8,"Feb":44.8,"Mar":54.1}; tmin = {"Nov":30.1,"Dec":21.8,"Jan":19.4,"Feb":23.9,"Mar":30.4}
months = ["Nov","Dec","Jan","Feb","Mar"]; ndays = [30,31,31,28,31]
mu = np.concatenate([np.full(n, ((tmax[m]+tmin[m])/2-32)*5/9) for m,n in zip(months,ndays)])   # daily climatology, step by month
# smooth month steps
k = np.ones(15)/15; mu = np.convolve(np.pad(mu,7,mode='edge'), k, mode='valid')
D = len(mu)
lapse  = rng.normal(-0.5, 0.7, W)              # 5,420 -> ~5,790 ft; inversions can offset the lapse rate
anom   = rng.normal(0.0, 2.0, W)               # whole-winter anomaly (cold/warm winters)
sd_d   = rng.uniform(3.5, 5.5, W)              # day-to-day SD of daily mean temperature
phi    = 0.7
alpha  = rng.uniform(1.7, 2.4, W)              # Stefan coefficient, cm/(°C·d)^0.5 — lake with snow cover (USACE / Michel)
delay  = rng.uniform(0, 21, W)                 # extra days for a deep (82 ft mean) reservoir to lose heat before freeze-up
e = np.zeros((W, D)); z = rng.normal(0,1,(W,D))
e[:,0] = z[:,0]
for t in range(1,D): e[:,t] = phi*e[:,t-1] + np.sqrt(1-phi**2)*z[:,t]
T = mu[None,:] + lapse[:,None] + anom[:,None] + sd_d[:,None]*e
# freeze-up: first day (from Dec 1) when the 7-day mean is below −2 °C, plus the heat-storage delay
dec1 = 30
run7 = np.apply_along_axis(lambda r: np.convolve(r, np.ones(7)/7, mode='same'), 1, T)
hmax = np.zeros(W); fdd_tot = np.zeros(W); fu_day = np.full(W, np.nan)
for i in range(W):
    idx = np.where(run7[i, dec1:] < -2.0)[0]
    if idx.size == 0: continue
    start = dec1 + idx[0] + int(delay[i])
    if start >= D: continue
    fu_day[i] = start
    S = 0.0; best = 0.0
    for t in range(start, D):
        S = max(0.0, S - T[i,t]) if T[i,t] < 0 else max(0.0, S - 0.5*T[i,t])   # thaw degree-days erode at half rate
        best = max(best, S)
    hmax[i] = alpha[i]*np.sqrt(best)               # cm
    fdd_tot[i] = best
h_in = hmax/2.54
q = lambda x, ps=(2.5,50,97.5): [float(np.nanpercentile(x,p)) for p in ps]
out = {
 "max_ice_in_median_UI": q(h_in),
 "max_ice_in_p90": float(np.percentile(h_in,90)), "max_ice_in_p98_1in50": float(np.percentile(h_in,98)),
 "max_ice_in_p99_1in100": float(np.percentile(h_in,99)),
 "P_ice_ge_12in": float(np.mean(h_in >= 12)), "P_ice_ge_18in": float(np.mean(h_in >= 18)),
 "P_no_full_ice_cover": float(np.mean(hmax == 0)),
 "peak_FDD_C_median_UI": q(fdd_tot),
 "climatology_monthly_mean_C": {m: round(((tmax[m]+tmin[m])/2-32)*5/9,2) for m in months},
}
# ---- ice loads on a single pile (Korzhavin crushing; cone flexure; adfreeze uplift) ----
def loads(h_m, w_m, n=200000):
    k1 = 0.9; k3 = np.sqrt(1+5*h_m/w_m)
    sig_th  = rng.uniform(0.3, 1.0, n)    # MPa — slow thermal expansion / creep of frozen-in ice
    sig_mv  = rng.uniform(1.0, 2.5, n)    # MPa — wind-driven sheet or break-up floes
    F_th = k1*1.0*k3*h_m*w_m*sig_th*1000   # kN (frozen-in contact k2=1)
    F_mv = k1*0.5*k3*h_m*w_m*sig_mv*1000   # kN (moving ice k2=0.5)
    cone = rng.uniform(0.25, 0.5, n)       # flexural/crushing load ratio for a conical collar (assumption)
    tau  = rng.uniform(0.2, 1.0, n)        # MPa adfreeze bond, bare concrete/steel
    F_up = tau*np.pi*w_m*h_m*1000          # kN potential uplift on a bare pile when stage rises under ice
    return {"crush_thermal_kN": q(F_th), "crush_moving_kN": q(F_mv), "cone_collar_kN": q(np.maximum(F_th,F_mv)*cone), "adfreeze_uplift_bare_kN": q(F_up)}
out["loads_12in_D0.6m"] = loads(0.305, 0.6)
out["loads_12in_D0.9m"] = loads(0.305, 0.9)
h50 = out["max_ice_in_p98_1in50"]*0.0254
out["loads_1in50_D0.6m"] = loads(h50, 0.6)
json.dump(out, open(sys.argv[1],"w"), indent=1)
print(json.dumps(out, indent=1))
