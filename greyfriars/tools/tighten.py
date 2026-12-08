# Remove awkward pauses from the VO: every silence longer than MAXGAP is shortened
# to KEEP seconds (cut from the middle so breaths/decays stay natural).
import json, re, subprocess, sys
src, words_in, out_audio, out_words = sys.argv[1:5]
MAXGAP, KEEP_HEAD, KEEP_TAIL = 0.30, 0.14, 0.10
log = subprocess.run(["ffmpeg","-i",src,"-af","silencedetect=noise=-40dB:d=0.25","-f","null","-"],
                     capture_output=True, text=True).stderr
starts=[float(x) for x in re.findall(r"silence_start: ([\d.]+)",log)]
ends=[float(x) for x in re.findall(r"silence_end: ([\d.]+)",log)]
dur=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",src],capture_output=True,text=True).stdout)
sil=list(zip(starts,ends))
cuts=[]  # (cut_start, cut_end) removed ranges
for s,e in sil:
    if s < 0.05:   # leading silence: keep 0.08s
        if e > 0.12: cuts.append((0.0, e-0.08)); continue
    if e-s > MAXGAP: cuts.append((s+KEEP_HEAD, e-KEEP_TAIL))
# trailing
keep=[]; t=0.0
for a,b in cuts:
    if a>t: keep.append((t,a))
    t=b
keep.append((t,dur))
def remap(x):
    removed=sum(min(b,x)-a for a,b in cuts if x>a)
    return round(x-removed,3)
words=[w for w in json.load(open(words_in))["words"] if w["type"]=="word" and not w["text"].startswith("[") and not w["text"].endswith("]")]
for w in words: w["start"]=remap(w["start"]); w["end"]=remap(w["end"])
json.dump(words,open(out_words,"w"),ensure_ascii=False,indent=0)
f="".join(f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={max(0,b-a-0.012):.3f}:d=0.012[s{i}];" for i,(a,b) in enumerate(keep))
f+="".join(f"[s{i}]" for i in range(len(keep)))+f"concat=n={len(keep)}:v=0:a=1,loudnorm=I=-15:TP=-1.5:LRA=9[out]"
subprocess.run(["ffmpeg","-v","error","-y","-i",src,"-filter_complex",f,"-map","[out]","-ar","48000","-c:a","pcm_s16le",out_audio],check=True)
print(f"removed {sum(b-a for a,b in cuts):.2f}s in {len(cuts)} cuts; {dur:.2f}s -> {remap(dur):.2f}s")
