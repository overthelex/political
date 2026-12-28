"""Download Andrew Yang's posts into raw/ (run from the andrew-yang/ folder).

andrewyang.com      -> Squarespace JSON listing (?format=json), paged by offset
blog.andrewyang.com -> Substack: sitemap.xml for slugs, then /api/v1/posts/<slug>
Substack rate-limits (HTTP 429 "Too Many Requests"): keep the pause and the retries.
"""
import json, os, re, subprocess, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "raw")
KEEP = ("title", "subtitle", "slug", "post_date", "canonical_url", "audience", "type",
        "wordcount", "body_html", "description", "truncated_body_text")


def get(url):
    return subprocess.run(["curl", "-sL", "-A", "Mozilla/5.0", url], capture_output=True).stdout


def squarespace():
    items, url = [], "https://www.andrewyang.com/blog?format=json"
    while url:
        d = json.loads(get(url))
        for i in d.get("items", []):
            items.append({k: i.get(k) for k in ("title", "fullUrl", "publishOn", "body", "excerpt", "author")})
        p = d.get("pagination") or {}
        url = "https://www.andrewyang.com/blog?format=json&offset=%s" % p["nextPageOffset"] if p.get("nextPage") else None
        time.sleep(0.5)
    json.dump(items, open(os.path.join(RAW, "andrewyang-com.json"), "w"))
    print("andrewyang.com:", len(items))


def substack():
    sm = get("https://blog.andrewyang.com/sitemap.xml")
    open(os.path.join(RAW, "blog-andrewyang-com-sitemap.xml"), "wb").write(sm)
    slugs = re.findall(r"<loc>https://blog\.andrewyang\.com/p/([^<]+)</loc>", sm.decode())
    out = os.path.join(RAW, "blog-andrewyang-com.json")
    res = json.load(open(out)) if os.path.exists(out) else []
    have = {x["slug"] for x in res}
    for s in slugs:
        if s in have:
            continue
        for attempt in range(4):
            try:
                d = json.loads(get("https://blog.andrewyang.com/api/v1/posts/" + s))
                res.append({k: d.get(k) for k in KEEP})
                break
            except Exception:
                time.sleep(20 * (attempt + 1))
        else:
            print("failed:", s)
        json.dump(res, open(out, "w"))
        time.sleep(2.5)
    print("blog.andrewyang.com:", len(res))


if __name__ == "__main__":
    os.makedirs(RAW, exist_ok=True)
    squarespace()
    substack()
