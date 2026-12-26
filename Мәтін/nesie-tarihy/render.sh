#!/bin/bash
# 4 бөлікті қатар шығарады -> .matin/nesie/p0..p3.mp4
cd "$(dirname "$0")"; O=../../.matin/nesie; P=(); for k in 0 1 2 3; do node render.js part $k 4 30 $O/p$k.mp4 2>$O/p$k.log & P+=($!); done
r=0; for p in "${P[@]}"; do wait $p || r=1; done; echo "аяқталды r=$r"; exit $r
