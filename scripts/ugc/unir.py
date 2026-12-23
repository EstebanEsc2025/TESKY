# Join segments of clips into one video. usage: join.py out.mp4 file:start:end [file:start:end ...]
import sys, subprocess
out=sys.argv[1]; segs=[s.split(':') for s in sys.argv[2:]]
files=[]; 
for f,_,_ in segs:
    if f not in files: files.append(f)
fc=[]; vs=[]; as_=[]
for i,(f,a,b) in enumerate(segs):
    k=files.index(f); a=float(a); b=float(b); d=b-a
    fc.append(f"[{k}:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}]")
    fc.append(f"[{k}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.02,afade=t=out:st={d-0.03:.3f}:d=0.03[a{i}]")
    vs.append(f"[v{i}]"); as_.append(f"[a{i}]")
n=len(segs)
fc.append(''.join(vs)+f"concat=n={n}:v=1:a=0[v]"); fc.append(''.join(as_)+f"concat=n={n}:v=0:a=1[a]")
cmd=['ffmpeg','-v','error','-y']
for f in files: cmd+=['-i',f]
cmd+=['-filter_complex',';'.join(fc),'-map','[v]','-map','[a]','-r','24','-c:v','libx264','-crf','20','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart',out]
r=subprocess.run(cmd,capture_output=True,text=True); print(r.stderr[-500:] if r.returncode else 'ok',out)
