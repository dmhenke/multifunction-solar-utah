"""Little Dell — optimal module inclination (Monte Carlo). numpy port of analysis/little_dell_engineering.R (tilt block)."""
import numpy as np, json, sys
rng = np.random.default_rng(20261205)
N = 1000
LAT = np.radians(40.785)
DAYS = np.array([17,47,75,105,135,162,198,228,258,288,318,344]); NDM = np.array([31,28,31,30,31,30,31,31,30,31,30,31])
KT_MEAN = np.array([0.47,0.52,0.56,0.60,0.64,0.67,0.675,0.68,0.67,0.62,0.52,0.46])   # calibrated: Jan GHI≈1.9–2.1, Jun≈7.8 kWh/m²/d
GSC = 1367.0
dec = np.radians(23.45*np.sin(np.radians(360*(284+DAYS)/365)))
ws  = np.arccos(-np.tan(LAT)*np.tan(dec))
E0  = 1+0.033*np.cos(np.radians(360*DAYS/365))
H0  = 24*3600*GSC/np.pi*E0*(np.cos(LAT)*np.cos(dec)*np.sin(ws)+ws*np.sin(LAT)*np.sin(dec))/3.6e6   # kWh/m²/d
NT = 96
def month_hours(m):
    w = np.linspace(-ws[m], ws[m], NT+2)[1:-1]; dt = (2*ws[m]/(NT+1))*12/np.pi   # hours per step
    return w, dt
TILTS = np.arange(0, 91)
def poa(kt, rho, beta_deg, gamma_deg, bif=0.0, rear_shade=0.5):
    """monthly-mean daily POA (kWh/m²/d) for each month, HDKR sky model; returns array [12]."""
    out = np.zeros(12)
    b = np.radians(beta_deg); g = np.radians(gamma_deg)
    for m in range(12):
        w, dt = month_hours(m)
        H = kt[m]*H0[m]
        ws_d = np.degrees(ws[m])
        Kt = kt[m]
        fd = (1.391-3.560*Kt+4.189*Kt**2-2.137*Kt**3) if ws_d <= 81.4 else (1.311-3.022*Kt+3.427*Kt**2-1.821*Kt**3)
        Hd = fd*H
        a = 0.409+0.5016*np.sin(ws[m]-np.pi/3); bb = 0.6609-0.4767*np.sin(ws[m]-np.pi/3)
        den = np.sin(ws[m])-ws[m]*np.cos(ws[m])
        rd = (np.pi/24)*(np.cos(w)-np.cos(ws[m]))/den
        rt = rd*(a+bb*np.cos(w))
        I = rt*H; Id = np.minimum(rd*Hd, I); Ib = I-Id                       # kWh/m² per hour -> per-hour irradiation
        cz = np.cos(LAT)*np.cos(dec[m])*np.cos(w)+np.sin(LAT)*np.sin(dec[m])
        Io = GSC*E0[m]*cz/1000                                              # kW/m² extraterrestrial horizontal
        Ai = np.clip(Ib/np.maximum(Io,1e-6), 0, 1)
        f = np.sqrt(np.clip(Ib/np.maximum(I,1e-9), 0, 1))
        ct = (np.sin(dec[m])*np.sin(LAT)*np.cos(b)-np.sin(dec[m])*np.cos(LAT)*np.sin(b)*np.cos(g)
              +np.cos(dec[m])*np.cos(LAT)*np.cos(b)*np.cos(w)+np.cos(dec[m])*np.sin(LAT)*np.sin(b)*np.cos(g)*np.cos(w)
              +np.cos(dec[m])*np.sin(b)*np.sin(g)*np.sin(w))
        Rb = np.where(cz > 0.05, np.maximum(ct, 0)/np.maximum(cz, 0.05), 0)
        front = (Ib+Id*Ai)*Rb + Id*(1-Ai)*(1+np.cos(b))/2*(1+f*np.sin(b/2)**3) + I*rho[m]*(1-np.cos(b))/2
        rear = Id*(1-Ai)*(1-np.cos(b))/2 + I*rho[m]*(1+np.cos(b))/2*rear_shade
        out[m] = np.sum((front + bif*rear)*dt)/1.0
    return out

# precompute per-draw
draw = []
for k in range(N):
    kt = np.clip(KT_MEAN + rng.normal(0, 0.035, 12), 0.3, 0.8)
    rho_w = rng.uniform(0.05, 0.08)
    rho_winter = rng.uniform(0.25, 0.70)              # ice/snow on the reservoir Dec–Feb
    rho = np.full(12, rho_w); rho[[11,0,1]] = rho_winter
    L0 = rng.uniform(0.15, 0.45); bslide = rng.uniform(40, 60)   # snow-cover loss on tilted faces
    bif = rng.uniform(0.65, 0.80)
    draw.append((kt, rho, L0, bslide, bif))
SUMMER = [5,6,7]; WINTER = [11,0,1]
res = {k: [] for k in ["opt_annual","opt_annual_nosnow","opt_summer","opt_winter","opt_acre","gain_vs12","vert_rel","vert_rel_vs12","ew_module_rel","ew_acre_rel","ghi_annual","acre_rel_12","rel_11","rel_25","summer_share_12","summer_share_opt"]}
# sun position for row-spacing rule: Dec 21, 10:00 solar time
d21 = np.radians(-23.44); w10 = np.radians(-30)
alt = np.arcsin(np.sin(LAT)*np.sin(d21)+np.cos(LAT)*np.cos(d21)*np.cos(w10))
az = np.arcsin(np.cos(d21)*np.sin(w10)/np.cos(alt))
def gcr(beta):
    b = np.radians(beta)
    return np.minimum(0.90, 1/(np.cos(b)+np.sin(b)*np.cos(az)/np.tan(alt)))
GCR = gcr(TILTS)
curves = []
for k,(kt,rho,L0,bslide,bif) in enumerate(draw):
    ghi = np.sum(kt*H0*NDM); res["ghi_annual"].append(ghi)
    E = np.zeros((len(TILTS),12))
    for i,t in enumerate(TILTS):
        E[i] = poa(kt, rho, t, 0.0, bif=0.10*bif)     # tilted glass–glass: small rear gain over dark water
    loss = np.zeros((len(TILTS),12))
    sl = L0*np.clip(1-TILTS/bslide, 0, 1)
    for m in WINTER: loss[:,m] = sl
    for m in [10,2]: loss[:,m] = 0.5*sl
    E = E*(1-loss)*NDM
    ann = E.sum(1); summ = E[:,SUMMER].sum(1); win = E[:,WINTER].sum(1)
    acre = ann*GCR
    vE = poa(kt, rho, 90, -90, bif=0)*NDM; vW = poa(kt, rho, 90, 90, bif=0)*NDM
    vert = vE.sum() + bif*vW.sum()  # east-facing front + west-facing rear (incl. afternoon beam) × bifaciality
    ew = 0.5*(poa(kt,rho,10,-90,bif=0.10*bif)+poa(kt,rho,10,90,bif=0.10*bif))*NDM
    ew = ew*(1-np.where(np.isin(np.arange(12),WINTER), L0*(1-10/bslide), np.where(np.isin(np.arange(12),[10,2]),0.5*L0*(1-10/bslide),0)))
    E0s = np.array([poa(kt,rho,t,0.0,bif=0.10*bif) for t in range(20,51)])*NDM
    res["opt_annual_nosnow"].append(20+E0s.sum(1).argmax())
    res["rel_11"].append(ann[11]/ann.max()); res["rel_25"].append(ann[25]/ann.max())
    res["summer_share_12"].append(summ[12]/ann[12]); res["summer_share_opt"].append(summ[ann.argmax()]/ann.max())
    res["vert_rel_vs12"].append(vert/ann[12]); res["ew_module_rel"].append(ew.sum()/ann.max())
    res["opt_annual"].append(TILTS[ann.argmax()]); res["opt_summer"].append(TILTS[summ.argmax()]); res["opt_winter"].append(TILTS[win.argmax()])
    res["opt_acre"].append(TILTS[acre.argmax()])
    res["gain_vs12"].append(ann.max()/ann[12]-1)
    res["vert_rel"].append(vert/ann.max())
    res["ew_acre_rel"].append(0.90*ew.sum()/acre.max())
    res["acre_rel_12"].append(acre[12]/acre.max())
    if k < 400: curves.append(np.vstack([ann/ann.max(), summ/summ.max(), win/win.max(), acre/acre.max()]))
q = lambda x: [float(np.percentile(x,p)) for p in (2.5,50,97.5)]
out = {k: q(v) for k,v in res.items()}
cm = np.median(np.array(curves),0)
out["curve_median"] = {"tilts": TILTS.tolist(), "annual": cm[0].tolist(), "summer": cm[1].tolist(), "winter": cm[2].tolist(), "per_acre": cm[3].tolist()}
out["gcr_by_tilt"] = {str(t): float(GCR[t]) for t in [0,10,12,15,20,25,30,35,40,45,60]}
out["ghi_monthly_mean_kwh_m2_d"] = (KT_MEAN*H0).round(2).tolist()
json.dump(out, open(sys.argv[1],"w"), indent=1)
for k in res:
    print(f"{k:14} median {out[k][1]:.3f}  95% [{out[k][0]:.3f}, {out[k][2]:.3f}]")
print("monthly GHI (kWh/m²/d):", out["ghi_monthly_mean_kwh_m2_d"])
print("GCR by tilt:", out["gcr_by_tilt"])
