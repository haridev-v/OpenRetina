"""Analyse a single isolated photodiode shutter pulse; not a calibrated tester."""
import argparse
import csv
import json
import math


def analyze(samples, dark, open_reference, threshold=0.05):
    if not all(math.isfinite(v) for v in (dark, open_reference, threshold)):
        raise ValueError("Calibration and threshold must be finite")
    if open_reference <= dark or not 0 < threshold < 1:
        raise ValueError("Require open_reference > dark and 0 < threshold < 1")
    rows = list(samples)
    if len(rows) < 3 or any(not math.isfinite(x) for row in rows for x in row):
        raise ValueError("At least three finite samples required")
    ts = [r[0] for r in rows]
    dt = [b-a for a,b in zip(ts, ts[1:])]
    if any(d <= 0 for d in dt):
        raise ValueError("Timestamps must increase strictly")
    raw = [(r[1]-dark)/(open_reference-dark) for r in rows]
    ys = [max(0.0,y) for y in raw]
    active = [i for i,y in enumerate(ys) if y >= threshold]
    if not active or active[0] == 0 or active[-1] == len(ys)-1:
        raise ValueError("Capture one pulse with below-threshold baseline at both ends")
    first,last=active[0],active[-1]
    if any(ys[i] < threshold for i in range(first,last+1)):
        raise ValueError("Multiple threshold-separated events; isolate or inspect waveform")
    def cross(i,j):
        return ts[i]+(threshold-ys[i])*(ts[j]-ts[i])/(ys[j]-ys[i])
    rise,fall=cross(first-1,first),cross(last,last+1)
    effective=sum(d*(a+b)/2 for d,a,b in zip(dt,ys,ys[1:]))
    warnings=[]
    if max(raw)>1.0+1e-9: warnings.append("Signal exceeds open reference; inspect calibration/saturation")
    if min(raw)<-0.01: warnings.append("Signal below dark reference; inspect baseline/noise")
    if (fall-rise)/max(dt)<50: warnings.append("Fewer than 50 worst-case sample intervals across pulse; check time resolution")
    return {"effective_time_ms":effective*1000,"threshold_width_ms":(fall-rise)*1000,
            "threshold_fraction":threshold,"peak_normalized":max(raw),
            "max_sample_interval_ms":max(dt)*1000,"sample_count":len(rows),
            "warnings":warnings,"qualification":"none; instrument calibration required"}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path")
    parser.add_argument("--dark",type=float,required=True)
    parser.add_argument("--open-reference",type=float,required=True)
    parser.add_argument("--threshold",type=float,default=0.05)
    a=parser.parse_args()
    try:
        with open(a.csv_path,newline="",encoding="utf-8") as f:
            rows=[(float(r["time_s"]),float(r["signal"])) for r in csv.DictReader(f)]
        print(json.dumps(analyze(rows,a.dark,a.open_reference,a.threshold),indent=2))
    except (OSError,ValueError,KeyError) as e:
        parser.error(str(e))

if __name__ == "__main__":
    main()
