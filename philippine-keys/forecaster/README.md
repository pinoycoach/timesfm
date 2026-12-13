# forecast.py: TimesFM forecasts with zero AI tokens

## One-time setup (your computer, Python 3.10 or newer)
```bash
git clone -b claude/fervent-hawking-q0xtmf https://github.com/pinoycoach/timesfm.git
cd timesfm
pip install -e ".[torch]" pandas matplotlib
cd philippine-keys/forecaster
```
The first run downloads the model (about 900 MB). After that it runs offline.

## Run it
```bash
python forecast.py yourdata.csv
python forecast.py yourdata.csv --horizon 18
python forecast.py sales.csv --positive   # for things that can't go below zero
```
- **Input:** a CSV with a date column and a number column. Rows must be evenly spaced (daily, weekly or monthly) and there must be at least 24 of them. By default the first column is the date and the last number column is the value. Use `--date-col` and `--value-col` to pick other columns.
- **Output:** `yourdata_forecast.csv` (low / mid / high for each future date) and `yourdata_forecast.png`.
- **Reading it:** "mid" is the middle guess. The real value should land between low and high about 8 times in 10.

## Limits
- It extends the patterns already in the numbers. It can't see wars, typhoons or policy changes coming.
- On Philippine inflation it beat the "same as last month" guess on size of error. It did not beat it on calling above or below 6%.
- It uses TimesFM 2.5, which is Apache-2.0, so commercial use is OK. Don't swap in TimesFM 3.0 for anything you sell: its weights are non-commercial.
