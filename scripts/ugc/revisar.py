# Review generated clips: shot boundaries, speech segments, word timings, voice pitch, contact sheet.
# usage: review.py <outdir> <name>=<url-or-path> ...
import sys, os, subprocess, re, wave, json
import numpy as np
from PIL import Image
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
def sh(*a): return subprocess.run(a,capture_output=True,text=True)
def f0(a,sr):
    n=int(0.04*sr); h=int(0.01*sr); o=[]; lo=int(sr/400); hi=int(sr/75)
    for i in range(0,len(a)-n,h):
        x=a[i:i+n]
        if np.sqrt((x**2).mean())<0.02: continue
        x=x-x.mean(); ac=np.correlate(x,x,'full')[n-1:]
        if ac[0]<=0: continue
        ac=ac/ac[0]; k=lo+int(np.argmax(ac[lo:hi]))
        if ac[k]>0.45: o.append(sr/k)
    return float(np.median(o)) if o else 0
from faster_whisper import WhisperModel
m=WhisperModel('small',device='cpu',compute_type='int8')
res={}
for arg in sys.argv[2:]:
    name,src=arg.split('=',1); mp4=f'{out}/{name}.mp4'
    if src.startswith('http'): sh('curl','-sfL','-o',mp4,src)
    elif os.path.abspath(src)!=os.path.abspath(mp4): sh('cp',src,mp4)
    dur=float(sh('ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',mp4).stdout.strip())
    sc=sh('ffmpeg','-hide_banner','-i',mp4,'-vf',"select='gt(scene,0.2)',showinfo",'-an','-f','null','-').stderr
    cuts=[round(float(x),2) for x in re.findall(r'pts_time:([0-9.]+)',sc)]
    wav=f'{out}/{name}.wav'; sh('ffmpeg','-v','error','-y','-i',mp4,'-vn','-ac','1','-ar','16000',wav)
    w=wave.open(wav); a=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768; sr=16000
    h=int(0.025*sr); e=np.array([np.sqrt((a[i:i+h]**2).mean()) for i in range(0,len(a)-h,h)]); sp=e>0.012
    segs=[]; s=None
    for i,v in enumerate(sp):
        if v and s is None: s=i
        if not v and s is not None: segs.append([s*0.025,i*0.025]); s=None
    if s is not None: segs.append([s*0.025,len(sp)*0.025])
    mg=[]
    for x,y in segs:
        if mg and x-mg[-1][1]<0.22: mg[-1][1]=y
        else: mg.append([x,y])
    mg=[(round(x,2),round(y,2)) for x,y in mg if y-x>0.12]
    sg,info=m.transcribe(a,language='es',word_timestamps=True)
    words=[(x.word.strip(),round(x.start,2),round(x.end,2)) for s_ in sg for x in s_.words]
    b=[0]+cuts+[dur]; mids=[(b[i]+b[i+1])/2 for i in range(len(b)-1)]
    ims=[]
    for t in mids:
        fn=f'{out}/{name}_{t:.2f}.jpg'; sh('ffmpeg','-v','error','-y','-ss',f'{t:.2f}','-i',mp4,'-frames:v','1','-vf','scale=250:-2',fn); ims.append(Image.open(fn))
    W,H=ims[0].size; s_=Image.new('RGB',(len(ims)*(W+6),H),'#888')
    for i,im in enumerate(ims): s_.paste(im,(i*(W+6),0))
    s_.save(f'{out}/{name}-sheet.jpg',quality=84)
    res[name]=dict(dur=dur,cuts=cuts,speech=mg,words=words,f0=round(f0(a,sr),1))
    print(f"== {name} dur={dur:.2f} F0={res[name]['f0']} Hz\n cuts {cuts}\n speech {mg}\n text: {' '.join(x[0] for x in words)}\n words: {' '.join(f'{x[0]}@{x[1]}' for x in words)}")
json.dump(res,open(f'{out}/review.json','w'),ensure_ascii=False)
