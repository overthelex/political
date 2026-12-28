# Labour-market series

`series.csv` holds monthly values, January 2017 to the latest month, of ten series from the BLS public data API (https://api.bls.gov/publicAPI/v1/timeseries/data/). US federal government work, public domain. `series_names.json` names each series. Refresh with `python3 tools/fetch_bls.py` (no key needed; 25 requests a day).

`state_unemployment.csv`: monthly unemployment rate, seasonally adjusted, 50 states, DC and Puerto Rico (series `LASST` + state code + `0000000000003`). In November 2026 only Puerto Rico (6.1%) is above 5.5%, the lowest trigger for longer benefits in the Wyden bill.
