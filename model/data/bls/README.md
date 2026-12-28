# Labour-market series

`series.csv` holds monthly values, January 2017 to the latest month, of ten series from the BLS public data API (https://api.bls.gov/publicAPI/v1/timeseries/data/). US federal government work, public domain. `series_names.json` names each series. Refresh with `python3 tools/fetch_bls.py` (no key needed; 25 requests a day).
