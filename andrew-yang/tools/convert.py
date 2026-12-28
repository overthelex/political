"""Convert downloaded post JSON (raw/) into Markdown files (texts/) and INDEX.md.

Usage: python3 tools/convert.py   (run from the andrew-yang/ folder)
"""
import datetime, json, os, re
from bs4 import BeautifulSoup, NavigableString

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BLOCKS = ("p", "h1", "h2", "h3", "h4", "li", "blockquote", "figcaption")


def inline(node):
    out = []
    for c in node.children:
        if isinstance(c, NavigableString):
            out.append(str(c))
        elif c.name == "br":
            out.append("\n")
        elif c.name == "a" and c.get("href"):
            t = inline(c).strip()
            out.append("[%s](%s)" % (t, c["href"]) if t else "")
        elif c.name in ("strong", "b"):
            t = inline(c).strip()
            out.append("**%s**" % t if t else "")
        elif c.name in ("em", "i"):
            t = inline(c).strip()
            out.append("*%s*" % t if t else "")
        elif c.name in ("script", "style", "noscript", "button", "svg"):
            continue
        else:
            out.append(inline(c))
    return "".join(out)


def to_md(html):
    soup = BeautifulSoup(html or "", "html.parser")
    for t in soup(["script", "style", "noscript", "button", "svg", "form"]):
        t.decompose()
    lines = []
    for el in soup.find_all(BLOCKS):
        if el.name != "blockquote" and el.find_parent(("li", "blockquote", "figcaption")):
            continue
        if el.name == "blockquote" and el.find_parent("blockquote"):
            continue
        if el.name == "li" and el.find(("p",)) is None or el.name != "li":
            text = re.sub(r"[ \t\r\f\v]+", " ", inline(el)).strip()
        else:
            text = re.sub(r"\s+", " ", el.get_text(" ")).strip()
        text = re.sub(r"\n\s*", "\n", text)
        if not text:
            continue
        if el.name in ("h1", "h2", "h3", "h4"):
            text = "#" * (int(el.name[1]) + 1) + " " + text.replace("\n", " ")
        elif el.name == "li":
            text = "- " + text.replace("\n", " ")
        elif el.name == "blockquote":
            text = "\n".join("> " + l for l in text.split("\n"))
        elif el.name == "figcaption":
            text = "*" + text.replace("\n", " ") + "*"
        lines.append(text)
    return "\n\n".join(lines) + "\n"


def write(site, date, slug, title, url, body_html, subtitle=None):
    d = os.path.join(ROOT, "texts", site)
    os.makedirs(d, exist_ok=True)
    md = to_md(body_html)
    words = len(md.split())
    name = "%s-%s.md" % (date, re.sub(r"[^a-z0-9-]+", "-", slug.lower()).strip("-"))
    head = "# %s\n\n" % title.strip()
    if subtitle:
        head += "*%s*\n\n" % subtitle.strip()
    head += "- Author: Andrew Yang\n- Date: %s\n- Source: %s\n\n---\n\n" % (date, url)
    with open(os.path.join(d, name), "w") as f:
        f.write(head + md)
    return {"date": date, "title": title.strip(), "url": url, "file": "texts/%s/%s" % (site, name), "words": words}


def main():
    idx = []
    p = os.path.join(ROOT, "raw", "andrewyang-com.json")
    if os.path.exists(p):
        for i in json.load(open(p)):
            date = datetime.datetime.fromtimestamp(i["publishOn"] / 1000, datetime.timezone.utc).date().isoformat()
            slug = i["fullUrl"].rstrip("/").rsplit("/", 1)[1]
            idx.append(write("andrewyang.com", date, slug, i["title"], "https://www.andrewyang.com" + i["fullUrl"], i["body"]))
    p = os.path.join(ROOT, "raw", "blog-andrewyang-com.json")
    if os.path.exists(p):
        for i in json.load(open(p)):
            if not i.get("body_html"):
                continue
            idx.append(write("blog.andrewyang.com", i["post_date"][:10], i["slug"], i["title"], i["canonical_url"], i["body_html"], i.get("subtitle")))
    idx.sort(key=lambda x: x["date"], reverse=True)
    with open(os.path.join(ROOT, "INDEX.md"), "w") as f:
        f.write("# Andrew Yang: all downloaded posts\n\n%d posts, %d words. Newest first.\n\n| Date | Title | Words | Source |\n|---|---|---|---|\n" % (len(idx), sum(x["words"] for x in idx)))
        for x in idx:
            f.write("| %s | %s | %d | [%s](%s) |\n" % (x["date"], x["title"].replace("|", "/"), x["words"], x["url"].split("/")[2], x["url"]))
    print(len(idx), "posts", sum(x["words"] for x in idx), "words")


if __name__ == "__main__":
    main()
