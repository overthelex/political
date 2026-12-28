"""Loaders: assumptions, AI exposure by occupation, OEWS employment and wages."""
import csv
import re
import tomllib
import zipfile
from dataclasses import dataclass
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}


def load_assumptions(path=ROOT / "assumptions.toml"):
    with open(path, "rb") as f:
        return tomllib.load(f)


def load_exposure(path=ROOT / "data" / "exposure" / "occ_level.csv", measure="dv_rating_beta"):
    """Exposure by 6-digit SOC code: mean over the O*NET-SOC occupations under it."""
    groups = {}
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            if row[measure] == "":
                continue
            groups.setdefault(row["O*NET-SOC Code"][:7], []).append(float(row[measure]))
    return {soc: sum(v) / len(v) for soc, v in groups.items()}


@dataclass(frozen=True)
class Occupation:
    soc: str
    title: str
    employment: float
    annual_mean_wage: float | None


def _col_index(ref):
    n = 0
    for ch in re.match(r"[A-Z]+", ref).group(0):
        n = n * 26 + ord(ch) - 64
    return n - 1


def read_xlsx(path):
    """First sheet of an .xlsx file as a list of rows (lists of strings). Standard library only."""
    with zipfile.ZipFile(path) as z:
        shared = []
        if "xl/sharedStrings.xml" in z.namelist():
            for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall("m:si", NS):
                shared.append("".join(t.text or "" for t in si.iter("{%s}t" % NS["m"])))
        sheet = sorted(n for n in z.namelist() if n.startswith("xl/worksheets/sheet"))[0]
        rows = []
        for r in ET.fromstring(z.read(sheet)).iter("{%s}row" % NS["m"]):
            cells = []
            for c in r.findall("m:c", NS):
                i = _col_index(c.get("r"))
                v = c.find("m:v", NS)
                if c.get("t") == "inlineStr":
                    text = "".join(t.text or "" for t in c.iter("{%s}t" % NS["m"]))
                elif v is None:
                    text = ""
                elif c.get("t") == "s":
                    text = shared[int(v.text)]
                else:
                    text = v.text
                cells.extend([""] * (i - len(cells) + 1))
                cells[i] = text
            rows.append(cells)
        return rows


def _number(text):
    """OEWS marks suppressed or top-coded values with *, **, #."""
    text = (text or "").replace(",", "").strip()
    try:
        return float(text)
    except ValueError:
        return None


def load_oews(path):
    """Detailed occupations from a national OEWS file (.xlsx or .csv), cross-industry rows only."""
    path = Path(path)
    if path.suffix.lower() == ".csv":
        with open(path, newline="") as f:
            rows = list(csv.reader(f))
    else:
        rows = read_xlsx(path)
    head = [h.strip().upper() for h in rows[0]]
    col = {name: head.index(name) for name in ("OCC_CODE", "OCC_TITLE", "O_GROUP", "TOT_EMP", "A_MEAN")}
    naics = head.index("NAICS") if "NAICS" in head else None
    out = []
    for r in rows[1:]:
        r = r + [""] * (len(head) - len(r))
        if r[col["O_GROUP"]].strip().lower() != "detailed":
            continue
        if naics is not None and r[naics].strip() not in ("000000", "0"):
            continue
        emp = _number(r[col["TOT_EMP"]])
        if emp is None:
            continue
        out.append(Occupation(r[col["OCC_CODE"]].strip(), r[col["OCC_TITLE"]].strip(), emp, _number(r[col["A_MEAN"]])))
    return out


def find_oews(folder=ROOT / "data" / "oews"):
    files = sorted(p for p in Path(folder).glob("*") if p.suffix.lower() in (".xlsx", ".csv"))
    if not files:
        raise FileNotFoundError("No OEWS file in %s: see README.md there" % folder)
    return files[-1]


def join(occupations, exposure):
    """Pairs (occupation, exposure) plus the list of occupations with no exposure score."""
    matched, missing = [], []
    for o in occupations:
        if o.soc in exposure:
            matched.append((o, exposure[o.soc]))
        else:
            missing.append(o)
    return matched, missing


def fill_missing(missing, exposure, occupations):
    """Exposure for occupations the direct join misses. Returns ([(occupation, exposure, method)], still_missing).

    OEWS publishes some occupations as groups of detailed codes (31-1120 = 31-1121 + 31-1122), and the
    exposure file has no rows for the residual "All Other" occupations.
    - "group": mean of the exposure codes that share the first five digits and are not published on their own.
    - "residual": for "All Other" titles, mean of the exposure codes in the same broad group (first four digits).
      This is an imputation, not a measurement.
    The grouping rule is inferred from the codes; it has not been checked against the BLS list of OEWS groups.
    """
    published = {o.soc for o in occupations}
    filled, still = [], []
    for o in missing:
        residual = o.title.rstrip().endswith("All Other")
        if not residual:
            parts = [e for c, e in exposure.items() if c[:6] == o.soc[:6] and c not in published]
            if parts:
                filled.append((o, sum(parts) / len(parts), "group"))
                continue
        near = [e for c, e in exposure.items() if c[:5] == o.soc[:5]]
        if residual and near:
            filled.append((o, sum(near) / len(near), "residual"))
        else:
            still.append(o)
    return filled, still
