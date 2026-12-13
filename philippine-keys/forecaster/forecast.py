"""Forecast any time series with TimesFM 2.5 (Apache-2.0, OK for commercial use). No AI tokens, runs offline after the first download.

Usage:
  python forecast.py data.csv                      # first column = dates, last numeric column = values
  python forecast.py data.csv --horizon 18 --date-col TIME_PERIOD --value-col OBS_VALUE

Writes <data>_forecast.csv (date, low = 10th percentile, mid = median, high = 90th percentile) and <data>_forecast.png.
"""
import argparse, pathlib
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

ap = argparse.ArgumentParser()
ap.add_argument("csv"); ap.add_argument("--horizon", type=int, default=12)
ap.add_argument("--date-col"); ap.add_argument("--value-col")
ap.add_argument("--positive", action="store_true", help="values can never go below zero (sales, prices)")
a = ap.parse_args()

df = pd.read_csv(a.csv)
dcol = a.date_col or df.columns[0]
vcol = a.value_col or df.select_dtypes("number").columns[-1]
df = df[[dcol, vcol]].dropna()
df[dcol] = pd.to_datetime(df[dcol].astype(str))
df = df.sort_values(dcol)
y = df[vcol].to_numpy(float)
if len(y) < 24: raise SystemExit(f"Only {len(y)} rows; give it at least 24 points of history.")
if not 1 <= a.horizon <= 256: raise SystemExit("--horizon must be 1-256.")

import timesfm  # imported late so bad input fails fast, before the model loads
model = timesfm.TimesFM_2p5_200M_torch.from_pretrained("google/timesfm-2.5-200m-pytorch")
model.compile(timesfm.ForecastConfig(
    max_context=1024, max_horizon=256, normalize_inputs=True, use_continuous_quantile_head=True,
    force_flip_invariance=True, infer_is_positive=a.positive, fix_quantile_crossing=True))
_, q = model.forecast(horizon=a.horizon, inputs=[y[-1024:]])
low, mid, high = q[0, :, 1], q[0, :, 5], q[0, :, 9]  # index 0 is the mean; 1..9 are the 10th..90th percentiles
assert np.all(low <= mid + 1e-9) and np.all(mid <= high + 1e-9)

freq = pd.infer_freq(df[dcol].tail(12)) or pd.infer_freq(df[dcol])
if not freq: raise SystemExit("Dates are not evenly spaced (daily, weekly, monthly...). Fill the gaps first.")
fut = pd.date_range(df[dcol].iloc[-1], periods=a.horizon + 1, freq=freq)[1:]
stem = pathlib.Path(a.csv).with_suffix("")
out = pd.DataFrame({"date": fut.date, "low_p10": low, "mid_p50": mid, "high_p90": high}).round(3)
out.to_csv(f"{stem}_forecast.csv", index=False)

hist = df.tail(max(4 * a.horizon, 36))
fig, ax = plt.subplots(figsize=(9, 4.5))
ax.plot(hist[dcol], hist[vcol], color="#333", lw=1.5, label="history")
ax.plot(fut, mid, color="#1f6feb", lw=2, label="forecast (median)")
ax.fill_between(fut, low, high, color="#1f6feb", alpha=0.2, label="8 in 10 chance it lands here")
ax.set_title(f"{vcol}: next {a.horizon} steps (TimesFM 2.5)"); ax.legend(loc="upper left", frameon=False)
ax.spines[["top", "right"]].set_visible(False); fig.tight_layout(); fig.savefig(f"{stem}_forecast.png", dpi=150)
print(out.to_string(index=False)); print(f"\nSaved {stem}_forecast.csv and {stem}_forecast.png")
