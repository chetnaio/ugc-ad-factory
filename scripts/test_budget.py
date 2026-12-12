#!/usr/bin/env python3
"""Spend needed per creative test cell. No dependencies.

  python3 scripts/test_budget.py --cpa 40 --conversions 20 --cells 6 [--daily 300]
"""
import argparse, math

p = argparse.ArgumentParser(description="Budget a creative test")
p.add_argument("--cpa", type=float, required=True, help="expected cost per conversion")
p.add_argument("--conversions", type=int, default=20, help="conversions wanted per cell")
p.add_argument("--cells", type=int, required=True, help="number of variants incl. control")
p.add_argument("--daily", type=float, default=0, help="daily budget available (optional)")
a = p.parse_args()

per_cell = a.cpa * a.conversions
total = per_cell * a.cells
print(f"Per cell : {per_cell:,.0f}  ({a.conversions} conversions at {a.cpa:,.2f})")
print(f"Total    : {total:,.0f}  across {a.cells} cells")
if a.daily:
    days = math.ceil(total / a.daily)
    print(f"Days     : {days} at {a.daily:,.0f}/day" + ("  -> under 7 days, run 7 anyway" if days < 7 else ""))
    if days > 28:
        fewer = max(2, int(a.daily * 28 // per_cell))
        print(f"Too slow : cut to {fewer} cells or test on a cheaper proxy event")
