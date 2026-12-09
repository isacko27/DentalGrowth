import subprocess
E="../es/"
# (file, src_start, src_end, out_time, vol, fadeout)
ev=[("whooshlow.mp3",0,1.5,0.10,0.9)]
for t in [4.49,5.57,6.69]:
    ev.append(("screw.mp3",1.80,2.75,t-0.9,0.6))
    ev.append(("drill.mp3",0,0.6,t-0.62,0.45))
for t in [4.49,5.57,5.73,6.69]:
    ev.append(("tick.mp3",0,0.12,t,1.0))
ev+=[("whoosh.mp3",0,2.4,7.15,0.55),
     ("click.mp3",0.22,0.32,10.37,1.0),("click.mp3",0.0,0.05,10.33,0.7),("boom.mp3",0,2.0,10.37,0.35),
     ("whooshlow.mp3",0,1.5,10.80,0.8),
     ("sparkle.mp3",0,2.5,12.55,0.55),
     ("boom.mp3",0,3.5,14.77,0.75),
     ("sparkle.mp3",0,2.0,15.9,0.35),
     ("tick.mp3",0,0.12,17.67,0.7)]
args=["ffmpeg","-v","error","-y"]; fc=[]
args+=["-i",E+"room.mp3"]; fc.append("[0]atrim=10:31,asetpts=PTS-STARTPTS,volume=1.5,afade=t=out:st=19.8:d=1[r]")
def peak(f,a,b):
    o=subprocess.run(["ffmpeg","-hide_banner","-i",E+f,"-af",f"atrim={a}:{b},volumedetect","-f","null","-"],capture_output=True,text=True).stderr
    return float(re.search(r"max_volume: (-?[\d.]+)",o).group(1))
import re
for i,(f,a,b,t,v) in enumerate(ev,1):
    g=10**((-3-peak(f,a,b))/20)*v
    args+=["-i",E+f]; ms=int(t*1000)
    fc.append(f"[{i}]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=out:st={max(0,b-a-0.05):.3f}:d=0.05,volume={g:.3f},adelay={ms}|{ms}[e{i}]")
n=len(ev)+1
fc.append("[r]"+"".join(f"[e{i}]" for i in range(1,n))+f"amix=inputs={n}:normalize=0,alimiter=limit=0.89,apad=whole_dur=20.87[o]")
args+=["-filter_complex",";".join(fc),"-map","[o]","-ar","48000","-ac","2","-t","20.87","sfx.wav"]
subprocess.run(args,check=True)
