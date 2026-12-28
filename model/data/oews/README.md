# Employment and wages by occupation

`national_M2025_dl.xlsx`: Occupational Employment and Wage Statistics, national, May 2025, from https://www.bls.gov/oes/tables.htm (downloaded 2026-12-28). A US government work (public domain).

The Bureau of Labor Statistics site refuses automated downloads; to update, download "National" for the new year in a browser and put the `.xlsx` here. `aiwork.data.load_oews` reads the newest file in this folder.

Checked on load: 830 detailed occupations, 155,481,840 jobs, against the published total of 155,495,730.
