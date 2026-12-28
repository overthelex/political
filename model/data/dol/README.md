# Unemployment insurance payments

`ar5159_2015_on.csv` is report ETA 5159, "Claims and Payment Activities", from the US Department of Labor, Employment and Training Administration: https://oui.doleta.gov/unemploy/DataDownloads.asp (file `ar5159.csv`, downloaded 2026-12-28). US federal government work, public domain. The original starts in 1971; this copy keeps the rows from January 2015 on, unchanged. Monthly, 50 states, DC, Puerto Rico and the Virgin Islands.

Columns used (from the Department's data map, table ar5159):

- `c21`, `c22`: continued weeks claimed, state programme (intrastate, interstate filed from agent state)
- `c38`: all weeks compensated; `c39`: weeks compensated for total unemployment
- `c45`: amount paid for all weeks; `c46`: amount paid for weeks of total unemployment
- `c51`: first payments; `c56`: final payments (people who used up their benefits)

The site refuses scripted downloads; the file was fetched with a browser.
