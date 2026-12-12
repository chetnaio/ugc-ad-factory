#!/usr/bin/env python3
"""Merge logged avatar glitches into cover slots. No dependencies.

CSV columns: start,end,type,severity   (seconds)
  python3 scripts/glitch_timeline.py glitches.csv --handle 2 --fps 30
"""
import argparse, csv

p = argparse.ArgumentParser()
p.add_argument("csv")
p.add_argument("--handle", type=int, default=2, help="frames added each side")
p.add_argument("--fps", type=float, default=30)
a = p.parse_args()

h = a.handle / a.fps
rows = []
with open(a.csv) as f:
    for r in csv.DictReader(f):
        rows.append([max(0.0, float(r["start"]) - h), float(r["end"]) + h,
                     {r.get("type", "?")}, int(r.get("severity", 1) or 1)])
rows.sort()
merged = []
for r in rows:
    if merged and r[0] <= merged[-1][1]:
        m = merged[-1]; m[1] = max(m[1], r[1]); m[2] |= r[2]; m[3] = max(m[3], r[3])
    else:
        merged.append(r)
print("slot  start    end      length  severity  types")
total = 0
for i, (s, e, t, sev) in enumerate(merged, 1):
    total += e - s
    print(f"{i:>4}  {s:7.2f}  {e:7.2f}  {e-s:6.2f}s  {sev:>8}  {', '.join(sorted(t))}")
print(f"\n{len(merged)} cover slots, {total:.2f}s to cover")
