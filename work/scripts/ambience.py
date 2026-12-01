import subprocess, numpy as np
sr=48000; T=83.0
bed=np.zeros(int(sr*T),dtype=np.float32)
gain={1:0.55,2:0.45,34:0.42,36:0.42,38:0.15}
for n,line in enumerate(open('edl.tsv'),1):
    t0,t1,clip,mi=line.split('\t'); t0=float(t0); t1=float(t1); mi=float(mi)
    ext='.mov' if clip in ('IMG_3992','IMG_2792') else '.MOV'
    d=t1-t0+0.15
    raw=subprocess.run(['ffmpeg','-nostdin','-v','error','-ss',str(mi),'-t',str(d),'-i','footage/'+clip+ext,'-vn','-ac','1','-ar',str(sr),'-af','highpass=f=60,lowpass=f=12000','-f','f32le','-'],capture_output=True).stdout
    x=np.frombuffer(raw,dtype=np.float32).copy()
    if len(x)==0: continue
    x/= (np.sqrt((x**2).mean())+1e-6)/0.1   # normalise each to same rms
    f=int(sr*0.08); f=min(f,len(x)//2)
    x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f)
    g=gain.get(n,0.22)
    s=int(t0*sr); e=min(s+len(x),len(bed))
    bed[s:e]+=x[:e-s]*g
bed=np.clip(bed,-0.99,0.99)
bed.tofile('amb.f32')
