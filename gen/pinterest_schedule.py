# -*- coding: utf-8 -*-
"""Maintain worker/pinterest-schedule.json: one release date per eligible page.

Rules (docs/pinterest-feeds.md): day one = first run, one item per feed; new
pages (not in the schedule yet) release the day after they are first seen,
ahead of everything; already-live On This Day pages release 14 days before
their next calendar date (those inside 14 days go one a day from day one);
the backlog fills what is left of 3 a day, newest first, different feeds
first. A release date that has passed is never changed.

Usage: python3 gen/pinterest_schedule.py
"""
import json
import os
import sys
from datetime import date, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pinterest_lib as L

DAILY_CAP = 3


def iso(d):
    return d.isoformat()


def plan(existing, pages, today):
    """existing: dict url->item (or {}); pages: list of page dicts; today: date.
    Returns (items list sorted, deploy_date iso)."""
    first_run = not existing
    deploy = today if first_run else date.fromisoformat(existing["__deploy__"])
    existing = {k: v for k, v in existing.items() if k != "__deploy__"}
    items = {}
    pool = []                       # backlog pages that need a date
    otd_base = []                   # first-run OTD pages
    for p in pages:
        old = existing.get(p["url"])
        item = dict(url=p["url"], feed=p["feed"], type=p["type"], title=p["title"],
                    description=p["description"], image=p["image"], bytes=p["bytes"],
                    published=p["published"])
        if old:
            item.update(release=old["release"], first_seen=old["first_seen"],
                        new=old["new"], kind=old["kind"])
            if date.fromisoformat(old["release"]) > today and old["kind"] == "backlog":
                pool.append(item)
            else:
                items[p["url"]] = item
            continue
        item.update(first_seen=iso(today))
        if first_run:
            item.update(new=False)
            if p["type"] == "otd":
                item.update(kind="otd")
                otd_base.append(item)
            else:
                item.update(kind="backlog")
                pool.append(item)
        else:
            item.update(new=True, kind="new", release=iso(today + timedelta(days=1)))
            items[p["url"]] = item
    # first-run On This Day: 14 days ahead of next calendar date; early ones one a day
    if otd_base:
        for it in otd_base:
            m, d = L.otd_month_day(it["url"].rstrip("/").rsplit("/", 1)[1])
            it["_d"] = (L.next_occurrence(m, d, today) - today).days
        otd_base.sort(key=lambda i: (i["_d"], i["url"]))
        early = 0
        for it in otd_base:
            if it["_d"] <= 14:
                it["release"] = iso(today + timedelta(days=early))
                early += 1
            else:
                it["release"] = iso(today + timedelta(days=it["_d"] - 14))
            del it["_d"]
            items[it["url"]] = it
    # first-run day one: newest backlog page of each non-OTD feed
    if first_run:
        for feed in L.FEEDS:
            cand = sorted([i for i in pool if i["feed"] == feed],
                          key=lambda i: (i["published"], i["url"]), reverse=True)
            if cand:
                cand[0]["release"] = iso(today)
                items[cand[0]["url"]] = cand[0]
                pool.remove(cand[0])
    # backlog: whatever is left of the daily cap, newest first, different feeds first
    load = {}
    for it in items.values():
        load[it["release"]] = load.get(it["release"], 0) + 1
    pool.sort(key=lambda i: (i["published"], i["url"]), reverse=True)
    day = today
    while pool:
        day += timedelta(days=1)
        room = DAILY_CAP - load.get(iso(day), 0)
        used = set()
        while room > 0 and pool:
            pick = next((i for i in pool if i["feed"] not in used), None) or pool[0]
            used.add(pick["feed"])
            pool.remove(pick)
            pick["release"] = iso(day)
            items[pick["url"]] = pick
            room -= 1
    out = sorted(items.values(), key=lambda i: (i["release"], i["feed"], i["url"]))
    return out, iso(deploy)


def build_pages():
    pages = []
    for e in L.eligible():
        info = L.page_info(e["path"])
        pin = os.path.join(L.PINS_DIR, L.pin_name(e))
        pages.append(dict(
            url=e["url"], feed=e["feed"], type=e["type"], title=info["h1"][:100],
            description=info["desc"][:500],
            image=f"{L.BASE}/pins/{L.pin_name(e)}", bytes=os.path.getsize(pin),
            published=info["published"] or L.first_commit_date(e["path"]) or iso(L.today_utc())))
    return pages


def main():
    existing = {}
    if os.path.exists(L.SCHEDULE):
        with open(L.SCHEDULE, encoding="utf-8") as f:
            data = json.load(f)
        existing = {i["url"]: i for i in data["items"]}
        existing["__deploy__"] = data["deploy_date"]
    items, deploy = plan(existing, build_pages(), L.today_utc())
    with open(L.SCHEDULE, "w", encoding="utf-8") as f:
        json.dump(dict(deploy_date=deploy, items=items), f, indent=1, ensure_ascii=False)
        f.write("\n")
    per = {}
    for i in items:
        per[i["feed"]] = per.get(i["feed"], 0) + 1
    back = [i["release"] for i in items if i["kind"] == "backlog"]
    print(f"pinterest_schedule: {len(items)} items {per}; last backlog release {max(back) if back else '-'}")


if __name__ == "__main__":
    main()
