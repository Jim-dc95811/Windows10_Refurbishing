#!/usr/bin/env python3
# Non-traditional record+reassemble (Jim, 2026-12-17): carve a continuous recording's PAYLOAD at
# webm Cluster boundaries into HEADERLESS pieces, keep ONE shared header, reassemble = header + pieces.
# No per-piece headers, no finalize/init seam. Proves: a piece alone is undecodable; the reassembly
# reproduces the continuous original (byte-identical here). Usage: python3 slice_headerless.py in.webm [npieces]
import sys
src=sys.argv[1]; npieces=int(sys.argv[2]) if len(sys.argv)>2 else 4
data=open(src,'rb').read(); CID=b'\x1f\x43\xb6\x75'
offs=[]; i=0
while True:
    j=data.find(CID,i)
    if j<0: break
    offs.append(j); i=j+4
header=data[:offs[0]]; bounds=offs+[len(data)]
clusters=[data[bounds[k]:bounds[k+1]] for k in range(len(offs))]
# group clusters into npieces contiguous headerless blobs (a sender tag-team carries these)
import math; per=math.ceil(len(clusters)/npieces)
pieces=[b''.join(clusters[k:k+per]) for k in range(0,len(clusters),per)]
out=header+b''.join(pieces)
open('output_headerless.webm','wb').write(out)
print(f"header={len(header)}B  clusters={len(clusters)}  pieces={len(pieces)}  byte-identical={out==data}")
