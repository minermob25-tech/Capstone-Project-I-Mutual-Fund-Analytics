"""Fetch historical NAV for the six requested AMFI scheme codes."""
from pathlib import Path
import time
import requests
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)

SCHEMES = {
    "HDFC Top 100 Direct": 125497,
    "SBI Bluechip": 119551,
    "ICICI Bluechip": 120503,
    "Nippon Large Cap": 118632,
    "Axis Bluechip": 119092,
    "Kotak Bluechip": 120841,
}

session = requests.Session()
session.headers.update({"User-Agent": "MutualFundAnalytics/1.0"})
for scheme_name, code in SCHEMES.items():
    url = f"https://api.mfapi.in/mf/{code}"
    try:
        response = session.get(url, timeout=30)
        response.raise_for_status()
        payload = response.json()
        records = payload.get("data", [])
        if not records:
            print(f"WARNING: API returned no NAV records for {code} ({scheme_name})")
            continue
        df = pd.DataFrame(records)
        df["date"] = pd.to_datetime(df["date"], dayfirst=True, errors="coerce")
        df["nav"] = pd.to_numeric(df["nav"], errors="coerce")
        df["amfi_code"] = code
        df["scheme_name_requested"] = scheme_name
        df = df[["amfi_code", "scheme_name_requested", "date", "nav"]]
        out = RAW_DIR / f"live_nav_{code}.csv"
        df.to_csv(out, index=False)
        print(f"{scheme_name} ({code}): {len(df):,} rows -> {out.relative_to(ROOT)}")
    except (requests.RequestException, ValueError, KeyError) as exc:
        print(f"ERROR fetching {scheme_name} ({code}): {exc}")
    time.sleep(0.25)
