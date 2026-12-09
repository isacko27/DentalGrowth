# usage: retime.py in.mp4 out.mp4 map.json   (time-remap with smooth raised-cosine speed ramps)
import sys, json, math, subprocess, os, tempfile
inp, out, mapf = sys.argv[1:4]
# speed zones in SOURCE time: (start, end, speed); ramps of R seconds on each side
ZONES=[(5.05,5.95,2.2),(7.45,8.3,2.0)]
R=0.3; END=11.4; FPS_OUT=30; HI=96
def v(s):
    sp=1.0
    for a,b,k in ZONES:
        if a<=s<=b: w=1
        elif a-R<s<a: w=0.5-0.5*math.cos(math.pi*(s-(a-R))/R)
        elif b<s<b+R: w=0.5+0.5*math.cos(math.pi*(s-b)/R)
        else: w=0
        sp=max(sp,1+(k-1)*w)
    return sp
# integrate tau(s)
ds=1/2000; s=0; tau=0; pts=[(0,0)]
while s<END:
    tau+=ds/v(s+ds/2); s+=ds; pts.append((tau,s))
T=tau; n=int(T*FPS_OUT)
src=[]; j=0
for k in range(n):
    t=k/FPS_OUT
    while pts[j+1][0]<t: j+=1
    src.append(pts[j][1])
json.dump({"out_dur":T,"tau_of_s":[(round(a,4),round(b,4)) for a,b in pts[::20]]},open(mapf,'w'))
idx=[round(x*HI) for x in src]
tmp=tempfile.mkdtemp(dir=os.path.dirname(os.path.abspath(out)))
hi=os.environ.get("HICACHE") or os.path.join(tmp,"hi.mp4")
if not os.environ.get("HICACHE"): subprocess.run(["ffmpeg","-v","error","-y","-i",inp,"-t",str(END+0.2),"-vf",f"minterpolate=fps={HI}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1","-an","-c:v","libx264","-crf","14","-preset","fast",hi],check=True)
expr="+".join(f"eq(n\\,{i})" for i in idx)
# select + duplicate by using frame list: build concat via select then setpts with mapping
sel=os.path.join(tmp,'sel.txt'); open(sel,'w').write(expr)
# simpler/robust: dump needed frames via select, then re-sequence with repeat counts
assert len(set(idx))==len(idx), "duplicate source frames"
subprocess.run(["ffmpeg","-v","error","-y","-i",hi,"-vf",f"select='{expr}',setpts=N/{FPS_OUT}/TB","-r",str(FPS_OUT),"-fps_mode","cfr","-c:v","libx264","-crf","15","-pix_fmt","yuv420p",out],check=True)
print("out_dur",round(T,3),"frames",n)
