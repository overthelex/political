# Company figures from SEC filings

`companies.csv`: revenue, operating income and capital spending for the last twelve months (period ends in the file), 15 companies, from the SEC EDGAR company-facts API. Capital spending is cash paid for property and equipment worldwide; assets under finance leases are left out. Refresh with `SEC_USER_AGENT="Your Company you@example.com" python3 tools/fetch_sec.py`; SEC asks automated clients to give a contact address, which stays outside this repository. Fetched 2026-12-28.
