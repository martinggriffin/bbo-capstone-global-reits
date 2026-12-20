"""Pull 10-year government bond yields for the global extension (run on your own machine).
Needs an EODHD key with the GBOND exchange in its plan.
Usage: EODHD_KEY=... python3 pull_global_bonds.py out_dir"""
import os, sys, time, urllib.request

CODES = ["US10Y", "DE10Y", "FR10Y", "IT10Y", "ES10Y", "NL10Y", "JP10Y", "AU10Y", "CA10Y", "CH10Y", "SE10Y", "UK10Y"]

key, out = os.environ["EODHD_KEY"], sys.argv[1]
os.makedirs(out, exist_ok=True)
for c in CODES:
    url = f"https://eodhd.com/api/eod/{c}.GBOND?api_token={key}&fmt=csv&from=1995-01-01"
    try:
        data = urllib.request.urlopen(url, timeout=60).read()
        open(os.path.join(out, f"{c}.GBOND.csv"), "wb").write(data)
        print(c, len(data))
    except Exception as e:
        print(c, "failed:", e)
    time.sleep(0.5)
