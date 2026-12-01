import numpy as np, json, subprocess, sys
W='/home/user/Italy/work/voice/'
sr=48000
subprocess.run(['ffmpeg','-v','error','-y','-i',W+'voice.m4a','-ac','1','-ar',str(sr),'-f','f32le',W+'v48.f32'],check=True)
a=np.fromfile(W+'v48.f32',dtype=np.float32)
hop=int(sr*0.01)
rms=np.array([np.sqrt((a[i:i+hop]**2).mean()+1e-12) for i in range(0,len(a)-hop,hop)])
db=20*np.log10(rms)
speech=db>-40
# hangover/closing: fill gaps shorter than 0.18s
idx=np.where(speech)[0]
regions=[]
s=idx[0];p=idx[0]
for i in idx[1:]:
    if i-p>18: regions.append([s,p+1]); s=i
    p=i
regions.append([s,p+1])
regions=[[r[0]*0.01,r[1]*0.01] for r in regions if (r[1]-r[0])>4]  # drop blips <40ms
# hard cuts: start of VO, the stumble, tail
CUT=[(0,3.30),(59.17,64.70),(84.62,85.62),(93.0,94.38),(96.30,999)]
def inside(t): return any(c0<=t<c1 for c0,c1 in CUT)
regions=[r for r in regions if not (inside(r[0]) and inside(r[1]-0.001))]
# clip regions to cut boundaries
out=[]
for r0,r1 in regions:
    for c0,c1 in CUT:
        if r0<c0<r1: r1=c0
        if r0<c1<r1: r0=c1
    if r1-r0>0.04: out.append([r0,r1])
PAD=0.07; GAP=0.10
segs=[]
for r0,r1 in out:
    s0=max(0,r0-PAD); s1=r1+PAD
    if segs and s0<=segs[-1][1]+GAP: segs[-1][1]=s1
    else: segs.append([s0,s1])
# build output with 8ms crossfade-ish fades
fade=int(sr*0.008)
pieces=[];mapping=[];t=0.0
for s0,s1 in segs:
    x=a[int(s0*sr):int(s1*sr)].copy()
    x[:fade]*=np.linspace(0,1,fade); x[-fade:]*=np.linspace(1,0,fade)
    mapping.append({'src0':round(s0,3),'src1':round(s1,3),'dst0':round(t,3)})
    pieces.append(x); t+=len(x)/sr
    pieces.append(np.zeros(int(sr*GAP),dtype=np.float32)); t+=GAP
y=np.concatenate(pieces)
y.astype(np.float32).tofile(W+'edit.f32')
json.dump(mapping,open(W+'mapping.json','w'),indent=0)
print('segments',len(segs),'orig',len(a)/sr,'new',len(y)/sr)
