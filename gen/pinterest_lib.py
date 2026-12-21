# -*- coding: utf-8 -*-
"""Shared helpers for the Pinterest pins and feeds (docs/pinterest-feeds.md).

Reads sitemap.xml, classifies each eligible URL into a pin type and one of
four feeds, and pulls H1, meta description and publish date from the page.
"""
import html
import os
import re
import subprocess
from datetime import date, datetime, timezone

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
BASE = "https://1960smusic.net"
SCHEDULE = os.path.join(ROOT, "worker", "pinterest-schedule.json")
PINS_DIR = os.path.join(ROOT, "pins")
CLAIM_TAG = '<meta name="p:domain_verify" content="c1414cd16e5e65540efd40a8e54f0460"/>'

EXCLUDED = {
    "/", "/about/", "/about/charlie/", "/contact/", "/privacy-policy/",
    "/terms-of-use/", "/blog/", "/blog/genres/", "/blog/artists/",
    "/blog/songs/", "/blog/trending/", "/blog/on-this-day/", "/tools/", "/data/",
}
FEEDS = ["60s-songs", "60s-artists", "on-this-day", "60s-music"]
KICKERS = {
    "song": "SONG STORY", "list": "BEST 60s SONGS", "artist": "ARTIST",
    "genre": "GENRE GUIDE", "otd": "ON THIS DAY", "trending": "TRENDING",
    "tool": "TOOL", "year": "1960s BY YEAR", "data": "DATA",
}
MONTHS = ["january", "february", "march", "april", "may", "june", "july",
          "august", "september", "october", "november", "december"]


def today_utc():
    return datetime.now(timezone.utc).date()


def sitemap_urls():
    with open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8") as f:
        return re.findall(r"<loc>(https://1960smusic\.net[^<]*)</loc>", f.read())


def classify(path):
    """Return (type, slug, feed) for an eligible path, else None."""
    if path in EXCLUDED:
        return None
    parts = [p for p in path.strip("/").split("/") if p]
    if path == "/best-60s-songs/":
        return "list", "best-60s-songs", "60s-songs"
    if path == "/1960s/":
        return "year", "1960s", "60s-music"
    if parts[0] == "1960s" and len(parts) == 2:
        return "year", parts[1], "60s-music"
    if parts[0] == "blog" and len(parts) == 3:
        t = {"songs": ("song", "60s-songs"), "artists": ("artist", "60s-artists"),
             "on-this-day": ("otd", "on-this-day"), "genres": ("genre", "60s-music"),
             "trending": ("trending", "60s-music")}.get(parts[1])
        if t:
            return t[0], parts[2], t[1]
    if parts[0] == "tools" and len(parts) == 2:
        return "tool", parts[1], "60s-music"
    if parts[0] == "data" and len(parts) == 2:
        return "data", parts[1], "60s-music"
    return None


def eligible():
    """Sorted list of dicts: url, path, type, slug, feed."""
    out = []
    for url in sitemap_urls():
        path = url[len(BASE):]
        c = classify(path)
        if c:
            out.append(dict(url=url, path=path, type=c[0], slug=c[1], feed=c[2]))
    return sorted(out, key=lambda e: e["url"])


def pin_name(e):
    return f"{e['type']}-{e['slug']}.jpg"


def read_page(path):
    rel = path.strip("/")
    with open(os.path.join(ROOT, rel, "index.html") if rel else os.path.join(ROOT, "index.html"),
              encoding="utf-8") as f:
        return f.read()


def strip_tags(s):
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s))).strip()


def page_info(path):
    t = read_page(path)
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", t, re.S)
    md = re.search(r'<meta name="description" content="([^"]*)"', t)
    pub = re.search(r'"datePublished"\s*:\s*"(\d{4}-\d{2}-\d{2})"', t)
    return dict(
        h1=strip_tags(h1.group(1)) if h1 else "",
        desc=html.unescape(md.group(1)).strip() if md else "",
        published=pub.group(1) if pub else None,
    )


def first_commit_date(path):
    rel = (path.strip("/") + "/index.html") if path != "/" else "index.html"
    out = subprocess.run(["git", "log", "--diff-filter=A", "--format=%cs", "--", rel],
                         cwd=ROOT, capture_output=True, text=True).stdout.split()
    return out[-1] if out else None


def otd_month_day(slug):
    m, d = slug.rsplit("-", 1)
    return MONTHS.index(m) + 1, int(d)


def next_occurrence(month, day, frm):
    for yr in (frm.year, frm.year + 1, frm.year + 2, frm.year + 3, frm.year + 4):
        try:
            c = date(yr, month, day)
        except ValueError:
            continue
        if c >= frm:
            return c
    return None
