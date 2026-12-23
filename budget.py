#!/usr/bin/env python3
"""Monthly GPU budget from prices.csv: hours you really use, not hours in a month.

usage: python3 budget.py --gpus 1 --hours-per-day 8 --days 22 [--gpu H100]
"""
import argparse, csv, pathlib

p = argparse.ArgumentParser()
p.add_argument("--gpus", type=int, default=1)
p.add_argument("--hours-per-day", type=float, default=24)
p.add_argument("--days", type=float, default=30.4)
p.add_argument("--gpu", default="", help="filter, e.g. H100")
a = p.parse_args()

hours = a.hours_per_day * a.days * a.gpus
rows = csv.DictReader(open(pathlib.Path(__file__).with_name("prices.csv")))
rows = [r for r in rows if a.gpu.lower() in r["gpu"].lower()]
rows.sort(key=lambda r: float(r["usd_per_gpu_hour"]))
print(f"{hours:.0f} GPU-hours ({a.gpus} GPU x {a.hours_per_day} h x {a.days} days)")
for r in rows:
    cost = hours * float(r["usd_per_gpu_hour"])
    print(f"{r['provider']:<11} {r['gpu']:<28} {r['offer']:<22} ${float(r['usd_per_gpu_hour']):>5.2f}/h  ${cost:>9,.0f}")
