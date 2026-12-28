# Employment and wages by occupation

Not included. The Bureau of Labor Statistics site refuses automated downloads, so get the file by hand:

1. Open https://www.bls.gov/oes/tables.htm in a browser.
2. Download "National" for the latest year (a zip with `national_M20XX_dl.xlsx`).
3. Put the `.xlsx` file in this folder.

`aiwork.data.load_oews` reads it directly. The data is a US government work (public domain).
