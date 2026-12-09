# usage: mix3.py map.json total_dur out.wav   events in SOURCE seconds -> output seconds via retime map
import json, sys, re, subprocess, bisect
mp=json.load(open(sys.argv[1])); TOT=float(sys.argv[2]); OUT=sys.argv[3]
taus=[a for a,b in mp["tau_of_s"]]; ss=[b for a,b in mp["tau_of_s"]]
def T(s):
    if s>=ss[-1]: return taus[-1]+(s-ss[-1])
    i=bisect.bisect_left(ss,s); 
    if i==0: return 0
    a0,b0,a1,b1=taus[i-1],ss[i-1],taus[i],ss[i]; return a0+(a1-a0)*(s-b0)/(b1-b0)
E="/tmp/claude-0/s/882392115494/scratchpad/es3/"
BODY=mp["out_dur"]
ev=[]  # (file, a, b, out_time, gain, pre)  pre = seconds of sound before the sync point
def add(f,a,b,s,g,pre=0.0,src=True): ev.append((f,a,b,(T(s) if src else s)-pre,g))
add("whooshlow.mp3",0,1.5,0.9,0.7,pre=0.5)            # push-in accelerating
add("whoosh.mp3",0,2.4,2.3,0.45,pre=0.3)               # arrive into macro
for k,s in enumerate([3.40,3.50,3.60,3.70,3.80,3.90]): # upper implants emerge
    add("tick.mp3",0,0.12,s,0.85-0.05*(k%2))
add("drill.mp3",0,0.7,3.35,0.4)
for k,s in enumerate([4.38,4.48,4.58,4.68,4.78,4.88]): # lower implants
    add("tick.mp3",0,0.12,s,0.8-0.05*(k%2))
add("drill.mp3",0,0.7,4.33,0.4)
add("whooshlow.mp3",0,1.5,6.0,0.55,pre=0.2)            # upper bridge glides in
add("click.mp3",0.22,0.32,6.58,1.0); add("boom.mp3",0,1.2,6.58,0.25)
add("click.mp3",0.0,0.05,7.25,1.0); add("click.mp3",0.22,0.32,7.27,0.8); add("boom.mp3",0,1.5,7.27,0.35)
add("sparkle.mp3",0,2.2,7.5,0.35)
add("whoosh.mp3",0,2.4,8.5,0.55,pre=0.2)               # pull-back
add("sparkle.mp3",0,2.5,10.85,0.55)                    # smile revealed
add("boom.mp3",0,3.0,BODY+0.35,0.45,src=False)          # endcard lands
add("tick.mp3",0,0.12,BODY+0.75,0.6,src=False)
def peak(f,a,b):
    o=subprocess.run(["ffmpeg","-hide_banner","-i",E+f,"-af",f"atrim={a}:{b},volumedetect","-f","null","-"],capture_output=True,text=True).stderr
    return float(re.search(r"max_volume: (-?[\d.]+)",o).group(1))
args=["ffmpeg","-v","error","-y","-i",E+"room.mp3"]
fc=[f"[0]atrim=10:{10+TOT},asetpts=PTS-STARTPTS,volume=1.6,afade=t=in:d=0.3,afade=t=out:st={TOT-0.8}:d=0.8[r]"]
for i,(f,a,b,t,g) in enumerate(ev,1):
    args+=["-i",E+f]; ms=max(0,int(t*1000)); gg=10**((-3-peak(f,a,b))/20)*g
    fc.append(f"[{i}]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=out:st={max(0,b-a-0.06):.3f}:d=0.06,volume={gg:.3f},adelay={ms}|{ms}[e{i}]")
n=len(ev)+1
fc.append("[r]"+"".join(f"[e{i}]" for i in range(1,n))+f"amix=inputs={n}:normalize=0,alimiter=limit=0.89,apad=whole_dur={TOT}[o]")
subprocess.run(args+["-filter_complex",";".join(fc),"-map","[o]","-ar","48000","-ac","2","-t",str(TOT),OUT],check=True)
for e in ev: print("%-14s out=%.2f"%(e[0],e[3]))
