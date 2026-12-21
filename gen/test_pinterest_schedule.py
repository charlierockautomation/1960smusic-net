# -*- coding: utf-8 -*-
"""Unit tests for pinterest_schedule.plan(). Run: python3 gen/test_pinterest_schedule.py"""
import os
import sys
import unittest
from datetime import date, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pinterest_schedule as S

TODAY = date(2026, 12, 20)
FEEDS = ["60s-songs", "60s-artists", "60s-music"]


def page(slug, feed, typ, published):
    base = {"60s-songs": "blog/songs", "60s-artists": "blog/artists", "60s-music": "tools",
            "on-this-day": "blog/on-this-day"}[feed]
    return dict(url=f"https://1960smusic.net/{base}/{slug}/", feed=feed, type=typ, title=slug,
                description="d", image="https://1960smusic.net/pins/x.jpg", bytes=10, published=published)


def baseline(n=12):
    pages = []
    for i in range(n):
        for f, t in zip(FEEDS, ["song", "artist", "tool"]):
            pages.append(page(f"{t}{i}", f, t, f"2026-10-{i + 1:02d}"))
    pages += [page("december-20", "on-this-day", "otd", "2026-12-01"),
              page("january-10", "on-this-day", "otd", "2026-12-02"),
              page("january-3", "on-this-day", "otd", "2026-12-02"),
              page("march-15", "on-this-day", "otd", "2026-12-03")]
    return pages


def as_existing(items, deploy):
    d = {i["url"]: i for i in items}
    d["__deploy__"] = deploy
    return d


class Plan(unittest.TestCase):
    def test_day_one_one_per_feed(self):
        items, deploy = S.plan({}, baseline(), TODAY)
        day1 = [i for i in items if i["release"] == TODAY.isoformat()]
        self.assertEqual(sorted(i["feed"] for i in day1), sorted(S.L.FEEDS))

    def test_otd_14_days_ahead_and_early_ones_one_a_day(self):
        items, _ = S.plan({}, baseline(), TODAY)
        by = {i["url"].rsplit("/", 2)[1]: i["release"] for i in items if i["type"] == "otd"}
        self.assertEqual(by["december-20"], "2026-12-20")           # inside 14 days: day one
        self.assertEqual(by["january-3"], "2026-12-21")             # inside 14 days: day two
        self.assertEqual(by["january-10"], "2026-12-27")            # 21 days out: 14 ahead
        self.assertEqual(by["march-15"], (date(2027, 3, 15) - timedelta(days=14)).isoformat())

    def test_backlog_cap_and_newest_first(self):
        items, _ = S.plan({}, baseline(), TODAY)
        per = {}
        for i in items:
            if i["release"] > TODAY.isoformat():
                per[i["release"]] = per.get(i["release"], 0) + 1
        self.assertTrue(all(n <= 3 for n in per.values()))
        back = sorted([i for i in items if i["kind"] == "backlog" and i["release"] > TODAY.isoformat()],
                      key=lambda i: i["release"])
        first_day = [i for i in back if i["release"] == back[0]["release"]]
        self.assertEqual(len({i["feed"] for i in first_day}), len(first_day))  # different feeds
        newest = max(i["published"] for i in back)
        self.assertIn(newest, [i["published"] for i in first_day])            # newest first
        for feed in FEEDS:
            rel = [i for i in sorted(back, key=lambda i: i["release"]) if i["feed"] == feed]
            pubs = [i["published"] for i in rel]
            self.assertEqual(pubs, sorted(pubs, reverse=True))

    def test_new_pages_release_next_day_ahead_of_backlog_and_past_dates_never_move(self):
        pages = baseline()
        items, deploy = S.plan({}, pages, TODAY)
        tomorrow = TODAY + timedelta(days=1)
        extra = [page(f"fresh{n}", "60s-songs", "song", tomorrow.isoformat()) for n in range(5)]
        items2, _ = S.plan(as_existing(items, deploy), pages + extra, tomorrow)
        for old in items:
            if old["release"] <= tomorrow.isoformat():
                new = next(i for i in items2 if i["url"] == old["url"])
                self.assertEqual(new["release"], old["release"], "passed release date moved")
        fresh = [i for i in items2 if "fresh" in i["url"]]
        self.assertEqual({i["release"] for i in fresh}, {(tomorrow + timedelta(days=1)).isoformat()})
        self.assertTrue(all(i["new"] for i in fresh))
        # all five release that day even though the cap is 3; backlog yields
        day = (tomorrow + timedelta(days=1)).isoformat()
        others = [i for i in items2 if i["release"] == day and not i["new"] and i["kind"] == "backlog"]
        self.assertEqual(others, [])

    def test_new_page_never_later_than_day_after_first_seen(self):
        pages = baseline()
        items, deploy = S.plan({}, pages, TODAY)
        later = TODAY + timedelta(days=9)
        items2, _ = S.plan(as_existing(items, deploy), pages + [page("zz", "60s-artists", "artist", "x")], later)
        z = next(i for i in items2 if i["url"].endswith("/zz/"))
        self.assertEqual(z["release"], (later + timedelta(days=1)).isoformat())


if __name__ == "__main__":
    unittest.main()
