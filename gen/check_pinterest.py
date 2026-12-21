# -*- coding: utf-8 -*-
"""Gate for the Pinterest pins and slow-release schedule (docs/pinterest-feeds.md).

Fails (exit 1) if: the home page lacks the claim tag; an eligible sitemap URL
has no schedule entry or no pin; a page published after the deploy is scheduled
later than the day after it went live; a pin is not 1000x1500 or is over 300 KB;
an item link is not in sitemap.xml; a URL is in two feeds; an item has anything
other than one pin image of the right size; or more than 3 items share a release
date after day one, unless the extras are newly published pages.

Usage: python3 gen/check_pinterest.py
"""
import json
import os
import sys
from datetime import date, timedelta

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pinterest_lib as L

errors = []


def fail(msg):
    errors.append(msg)


def main():
    with open(os.path.join(L.ROOT, "index.html"), encoding="utf-8") as f:
        if L.CLAIM_TAG not in f.read():
            fail("home page lacks the p:domain_verify claim tag")
    if not os.path.exists(L.SCHEDULE):
        print("FAIL: worker/pinterest-schedule.json missing")
        return 1
    with open(L.SCHEDULE, encoding="utf-8") as f:
        data = json.load(f)
    deploy = data["deploy_date"]
    items = data["items"]
    sitemap = set(L.sitemap_urls())
    elig = {e["url"]: e for e in L.eligible()}

    seen = {}
    for i in items:
        if i["url"] in seen:
            fail(f"{i['url']} appears twice (feeds {seen[i['url']]} and {i['feed']})")
        seen[i["url"]] = i["feed"]
        if i["url"] not in sitemap:
            fail(f"item link not in sitemap.xml: {i['url']}")
        e = elig.get(i["url"])
        if e and e["feed"] != i["feed"]:
            fail(f"{i['url']} is in feed {i['feed']}, expected {e['feed']}")
        if len(i["title"]) > 100 or len(i["description"]) > 500 or not i["title"] or not i["description"]:
            fail(f"bad title/description length: {i['url']}")
        want = f"{L.BASE}/pins/{L.pin_name(e)}" if e else None
        if e and i["image"] != want:
            fail(f"{i['url']}: image {i['image']} != {want}")

    for url, e in elig.items():
        if url not in seen:
            fail(f"eligible URL has no schedule entry: {url}")
        pin = os.path.join(L.PINS_DIR, L.pin_name(e))
        if not os.path.exists(pin):
            fail(f"no pin image for {url}")
            continue
        size = os.path.getsize(pin)
        if size > 300 * 1024:
            fail(f"pin over 300 KB ({size}): {pin}")
        with Image.open(pin) as im:
            if im.size != (1000, 1500) or im.format != "JPEG":
                fail(f"pin not 1000x1500 JPEG: {pin} {im.size} {im.format}")
        entry = next((i for i in items if i["url"] == url), None)
        if entry and entry["bytes"] != size:
            fail(f"schedule bytes {entry['bytes']} != file size {size} for {pin}")

    per_day = {}
    for i in items:
        rel = date.fromisoformat(i["release"])
        if i["new"]:
            if rel > date.fromisoformat(i["first_seen"]) + timedelta(days=1):
                fail(f"new page scheduled later than the day after it went live: {i['url']}")
        elif i["published"] > deploy and rel > date.fromisoformat(i["published"]) + timedelta(days=1):
            fail(f"page published {i['published']} after deploy scheduled too late: {i['url']}")
        d = per_day.setdefault(i["release"], dict(total=0, new=0, feeds={}))
        d["total"] += 1
        d["new"] += 1 if i["new"] else 0
        d["feeds"][i["feed"]] = d["feeds"].get(i["feed"], 0) + 1
    for day, d in sorted(per_day.items()):
        if day == deploy:
            if any(d["feeds"].get(f) != 1 for f in L.FEEDS):
                fail(f"day one must have exactly one item in each feed: {d['feeds']}")
        elif d["total"] - d["new"] > 3:
            fail(f"{day}: {d['total'] - d['new']} non-new items share a release date (max 3)")

    if errors:
        for m in errors:
            print("FAIL:", m)
        print(f"check_pinterest: {len(errors)} problem(s)")
        return 1
    print(f"check_pinterest OK: {len(items)} items, {len(elig)} pins, deploy {deploy}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
