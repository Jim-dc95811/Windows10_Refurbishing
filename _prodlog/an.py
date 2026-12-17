import csv, statistics as st
rows=list(csv.DictReader(open("_prodlog/p.csv")))
def f(x):
    try:return float(x)
    except:return 0.0
for r in rows:
    for k in ("ms","interval","grab","hash","coal","enc","unacct","regions","f"):
        r[k]=f(r.get(k))
dur=rows[-1]["ms"]/1000
nf=len(rows)
print(f"frames {nf}  run {dur:.0f}s  producer fps {nf/max(dur,.1):.1f}  (source clip 30)")
print("\nper-stage ms (median / p90 / p99 / max):")
for k in ("grab","hash","coal","enc","unacct","interval"):
    v=sorted(r[k] for r in rows)
    print(f"  {k:8s} {v[len(v)//2]:7.1f} /{v[int(len(v)*.9)]:7.1f} /{v[int(len(v)*.99)]:7.1f} /{v[-1]:8.1f}")
# stalls: interval (frame period) > 500 ms
stalls=[r for r in rows if r["interval"]>500]
print(f"\nstalls (frame period >500ms): {len(stalls)}  (one every ~{dur/max(1,len(stalls)):.1f}s)")
# attribute each stall to the dominant stage
from collections import Counter
attr=Counter()
tot=Counter()
for r in stalls:
    cand={"grab":r["grab"],"hash":r["hash"],"coal":r["coal"],"enc":r["enc"],"unacct":r["unacct"]}
    st_=max(cand,key=cand.get)
    attr[st_]+=1
    tot[st_]+=cand[st_]
print("  dominant stage of each stall:")
for s,c in attr.most_common():
    print(f"    {s:8s}: {c:3d} stalls, total {tot[s]/1000:6.1f}s, avg {tot[s]/c:5.0f}ms each")
# biggest stalls detail
print("\n  12 biggest stalls (period ms -> which stage ate it):")
for r in sorted(stalls,key=lambda r:-r["interval"])[:12]:
    cand={"grab":r["grab"],"enc":r["enc"],"unacct":r["unacct"],"hash":r["hash"],"coal":r["coal"]}
    s=max(cand,key=cand.get)
    print(f"    t+{r['ms']/1000:6.1f}s  period {r['interval']:6.0f}  grab {r['grab']:5.0f}  enc {r['enc']:5.0f}  unacct {r['unacct']:6.0f}  regions {r['regions']:3.0f}  => {s}")
# does enc scale with regions / is enc ever big?
print(f"\n  enc vs regions: max enc {max(r['enc'] for r in rows):.0f}ms  median enc {st.median(r['enc'] for r in rows):.1f}ms")
print(f"  grab: frames with grab>300ms: {sum(1 for r in rows if r['grab']>300)}  (max {max(r['grab'] for r in rows):.0f})")
print(f"  unacct: frames with unacct>300ms: {sum(1 for r in rows if r['unacct']>300)}  (max {max(r['unacct'] for r in rows):.0f})")
# total time lost to stalls, by stage
print(f"\n  TOTAL seconds lost to stalls: {sum(r['interval'] for r in stalls)/1000:.1f}s of the {dur:.0f}s run")
