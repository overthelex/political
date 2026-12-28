# Andrew Yang: arguments and index of his writing

Research notes on the public writing of Andrew Yang (born 1975), compiled on 2026-12-28.

- [THESES.md](THESES.md): his main arguments by topic, each summarized and linked to the original post.
- [INDEX.md](INDEX.md): all 432 posts found (about 306,000 words), newest first, with links to the originals.
- `tools/fetch.py`: downloads the posts to `raw/` on your own machine.
- `tools/convert.py`: turns the downloaded HTML into Markdown files in `texts/` and rebuilds INDEX.md.

## What is not in this repository

The full texts are not included. They belong to the author and to the outlets that published them, so this repository holds only summaries, an index and the tools. `raw/` and `texts/` are in `.gitignore`; run the tools to build a local copy for personal reading.

## Sources

- `andrewyang.com/blog`: 242 posts, 2021-09-27 to 2025-04-14.
- `blog.andrewyang.com` (Substack newsletter): 190 posts, 2021-10 to 2026-12-23.

About 60 posts from 2021–2022 and 2024–2025 appear on both sites, so there are roughly 370 unique texts. Images, video and podcasts are not downloaded. One newsletter post (2026-02-12) is a video recording with no text.

## Usage

```
cd andrew-yang
python3 tools/fetch.py     # needs curl; the newsletter downloads slowly because of rate limits
python3 tools/convert.py   # needs the beautifulsoup4 package
```
