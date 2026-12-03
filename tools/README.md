# First diagnostic software — shutter trace analysis

Python 3.10+ standard library only. Run from repository root:

```sh
python tools/shutter_trace.py data/synthetic_shutter.csv --dark 0.1 --open-reference 1.1
python -m unittest discover -s tests -v
```

CSV columns `time_s,signal`; time in seconds, signal in consistent units. The input must capture a single isolated event with closed-shutter baseline before and after. `--dark` and `--open-reference` must come from an independent calibration for actual data. The demonstration is synthetic, not a Retina trace. The analyser integrates normalized transmission, clips negative noise values to zero but does not clip values above the calibrated open reference; it flags these as a calibration warning. A 5% threshold width is an instrument-defined proxy, not a Kodak total-time measurement. Linear interpolation used at threshold crossings; trapezoidal integration. Baseline noise, uncertainty, detector geometry, multiple pulses, saturation and inadequate sampling must be investigated separately. The tool rejects nonfinite/unsorted samples, no event, endpoints above threshold and separated above-threshold events. It is a numerical starter, not an instrument, and cannot certify shutter speed. Keep raw data and calibration metadata. See engineering/verification.md.
