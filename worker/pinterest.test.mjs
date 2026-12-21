// Run: node --test worker/pinterest.test.mjs
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { feedXml, handleFeed, releasedItems, utcDay } from './pinterest.js';

const item = (url, feed, release) => ({
  url, feed, release, title: 'T ' + url, description: 'D & <b>', image: url + 'pin.jpg', bytes: 1234
});
const schedule = {
  items: [
    item('https://1960smusic.net/a/', '60s-songs', '2026-12-19'),
    item('https://1960smusic.net/b/', '60s-songs', '2026-12-20'),
    item('https://1960smusic.net/c/', '60s-songs', '2026-12-21'),
    item('https://1960smusic.net/d/', '60s-artists', '2026-12-20')
  ]
};

test('nothing future-dated appears', () => {
  const xml = feedXml(schedule, '60s-songs', '2026-12-20');
  assert.ok(xml.includes('/a/') && xml.includes('/b/'));
  assert.ok(!xml.includes('/c/'));
  assert.ok(!xml.includes('/d/'), 'other feed items never leak in');
});

test('an item stays once released', () => {
  assert.equal(releasedItems(schedule, '60s-songs', '2027-06-01').length, 3);
});

test('every item has exactly one enclosure and no other image tag', () => {
  const xml = feedXml(schedule, '60s-songs', '2026-12-21');
  assert.equal((xml.match(/<enclosure /g) || []).length, 3);
  assert.equal((xml.match(/<item>/g) || []).length, 3);
  assert.ok(!xml.includes('<image') && !xml.includes('media:content'));
  assert.ok(xml.includes('D &amp; &lt;b&gt;'));
});

test('utcDay uses UTC, not local time', () => {
  assert.equal(utcDay(new Date('2026-12-20T23:59:59-06:00')), '2026-12-21');
});

test('handleFeed: headers, 404 on unknown name, null for other paths', async () => {
  const now = new Date('2026-12-20T12:00:00Z');
  const ok = handleFeed(new Request('https://1960smusic.net/feeds/pinterest-60s-songs.xml'), schedule, now);
  assert.equal(ok.status, 200);
  assert.equal(ok.headers.get('Content-Type'), 'application/rss+xml; charset=utf-8');
  assert.equal(ok.headers.get('X-Robots-Tag'), 'noindex');
  assert.equal(ok.headers.get('Cache-Control'), 'public, max-age=3600');
  assert.ok(!(await ok.text()).includes('/c/'));
  const bad = handleFeed(new Request('https://1960smusic.net/feeds/pinterest-nope.xml'), schedule, now);
  assert.equal(bad.status, 404);
  assert.equal(handleFeed(new Request('https://1960smusic.net/api/leaderboard'), schedule, now), null);
});

test('real schedule: no feed item is future-dated for today', () => {
  const real = JSON.parse(readFileSync(new URL('./pinterest-schedule.json', import.meta.url)));
  const today = utcDay(new Date());
  for (const f of ['60s-songs', '60s-artists', 'on-this-day', '60s-music']) {
    for (const i of releasedItems(real, f, today)) assert.ok(i.release <= today);
  }
});
