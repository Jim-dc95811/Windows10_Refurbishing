#!/usr/bin/env python3
# Measure a webm's audio against the known fingerprint: tone for original second s = 500+100*s Hz.
# Reports, per output time window: dominant freq, which ORIGINAL second it maps to, and RMS.
# Then summarizes alignment vs the ideal (mapped second should equal floor(output time)).
import sys, subprocess, numpy as np

def decode(path):
    p = subprocess.run(['ffmpeg','-v','error','-i',path,'-ac','1','-ar','48000','-f','f32le','-'],
                        capture_output=True)
    return np.frombuffer(p.stdout, dtype=np.float32), 48000

def tone_to_second(hz):
    s = round((hz-500)/100)
    return s if (0 <= s <= 19 and abs(hz-(500+100*s)) < 40) else None

def timeline(x, sr, hop=0.1, win=0.3):
    w, h = int(win*sr), int(hop*sr); out=[]
    for i in range(0, max(1, len(x)-w+1), h):
        seg = x[i:i+w]
        rms = float(np.sqrt(np.mean(seg**2))) if len(seg) else 0.0
        if rms < 0.01:
            out.append((i/sr, 0.0, None, rms)); continue
        X = np.abs(np.fft.rfft(seg*np.hanning(len(seg)))); f = np.fft.rfftfreq(len(seg), 1/sr)
        dom = float(f[X.argmax()])
        out.append((i/sr, dom, tone_to_second(dom), rms))
    return out

def summarize(tl, label):
    secs = len(tl)*0.1
    silent = [t for (t,_,m,r) in tl if r < 0.01]
    nonsil = [(t,dom,m,r) for (t,dom,m,r) in tl if r >= 0.01]
    unreadable = [(t,dom) for (t,dom,m,r) in nonsil if m is None]
    # ordered distinct mapped seconds seen
    seq=[]
    for (_,_,m,_) in tl:
        if m is not None and (not seq or seq[-1]!=m): seq.append(m)
    # alignment: judge at the window CENTER, skipping windows that straddle a 1s tone boundary
    WIN=0.3
    aligned=mis=0; max_off=0; offs=[]
    for (t,dom,m,r) in nonsil:
        if m is None: continue
        c = t + WIN/2
        if abs(c - round(c)) < 0.2: continue          # boundary-straddle zone: skip
        off = m - int(c//1)
        offs.append((round(c,2),off))
        if off==0: aligned+=1
        else: mis+=1; max_off=max(max_off,abs(off))
    # longest silence run (in windows -> seconds)
    run=mx=0
    for (t,_,m,r) in tl:
        if r<0.01: run+=1; mx=max(mx,run)
        else: run=0
    print(f"\n=== {label} ===")
    print(f"  audio length ~{secs:.1f}s   windows={len(tl)}")
    print(f"  tone order seen: {seq}")
    print(f"  expected order : {list(range(20))}")
    print(f"  seq == 0..19 ascending, no repeats/skips: {seq==list(range(20))}")
    print(f"  silent windows: {len(silent)}  (longest silent run ~{mx*0.1:.1f}s)")
    print(f"  unreadable non-silent windows (no clean tone): {len(unreadable)}")
    print(f"  alignment vs original (mapped second == floor(t)): {aligned} ok / {mis} off  (max off {max_off}s)")
    return dict(seq=seq, silent=len(silent), max_sil=mx*0.1, unreadable=len(unreadable),
                aligned=aligned, mis=mis, length=secs)

if __name__ == "__main__":
    for path in sys.argv[1:]:
        x, sr = decode(path)
        summarize(timeline(x, sr), path)
