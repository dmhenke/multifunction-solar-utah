import json, math, sys
V=105.0; Kz=1.03; Kzt=1.0; Kd=0.85; Ke=math.exp(-0.0000362*5790); G=0.85
q_psf=0.00256*Kz*Kzt*Kd*Ke*V**2; q=q_psf*0.04788   # kPa
cn=lambda a: 1/(0.222+0.283/math.sin(math.radians(a)))   # Hoerner flat plate, 2-D (relative indicator)
cfg={"South 12°, 2.0 m chord":(cn(12),2.0,math.sin(math.radians(12))*2.0),
     "South 25°, 2.0 m chord":(cn(25),2.0,math.sin(math.radians(25))*2.0),
     "South 39° (annual optimum), 2.0 m chord":(cn(39),2.0,math.sin(math.radians(39))*2.0),
     "E–W dual tilt 10°, per side":(cn(10),2.0,math.sin(math.radians(10))*2.0),
     "Vertical, portrait 2.2 m high":(1.5,2.2,2.2),
     "Vertical, landscape 1.1 m high":(1.5,1.1,1.1)}
out={"q_kPa":q,"q_psf":q_psf,"Ke":Ke,"configs":{}}
for k,(c,L,h) in cfg.items():
    F=q*G*c*L; M=F*h/2
    out["configs"][k]={"Cn":round(c,2),"force_kN_per_m":round(F,2),"moment_kNm_per_m":round(M,2)}
base=out["configs"]["South 12°, 2.0 m chord"]["force_kN_per_m"]
for k,v in out["configs"].items(): v["force_vs_12deg"]=round(v["force_kN_per_m"]/base,2)
out["mitigation_multipliers"]={
 "Interior rows sheltered by upwind rows":"0.3–0.6 of edge-row load (heliostat field studies)",
 "Porous perimeter wind fence":"≈0.4 (steady load ÷10, turbulence offsets; net ÷2.5 — NASA 1980)",
 "Edge wind deflectors / fairings":"up to 0.5 of uplift (wind-tunnel, rooftop arrays)",
 "Gaps between modules, solidity ε (ASCE sign factor 1−(1−ε)^1.5)":"20% open → 0.91; 30% open → 0.84",
 "Single-module-high vertical (landscape vs portrait)":"force 0.5, overturning moment 0.25",
 "Lower tilt 12° vs 39°":f"{round(cn(12)/cn(39),2)} of normal force per metre of row"}
json.dump(out,open(sys.argv[1],"w"),indent=1); print(json.dumps(out,indent=1))
