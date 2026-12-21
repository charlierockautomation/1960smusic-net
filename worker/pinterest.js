// Pinterest auto-publish feeds (docs/pinterest-feeds.md).
// Pure functions: the schedule JSON is passed in, "today" is passed in, so the
// date filter can be unit tested (worker/pinterest.test.mjs).

export const FEED_NAMES = ['60s-songs', '60s-artists', 'on-this-day', '60s-music'];
const FEED_PATH = /^\/feeds\/pinterest-([a-z0-9-]+)\.xml$/;

const FEED_TITLES = {
  '60s-songs': '1960smusic.net song stories',
  '60s-artists': '1960smusic.net artist profiles',
  'on-this-day': '1960smusic.net On This Day in 1960s music',
  '60s-music': '1960smusic.net genre guides, year guides, tools and data'
};

export function esc(s) {
  return String(s)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&apos;');
}

// YYYY-MM-DD for the UTC day of `now` (a Date).
export function utcDay(now) {
  return now.toISOString().slice(0, 10);
}

// Items of one feed whose release date is today (UTC) or earlier, newest first.
export function releasedItems(schedule, feed, today) {
  return schedule.items
    .filter((i) => i.feed === feed && i.release <= today)
    .sort((a, b) => (a.release === b.release ? (a.url < b.url ? -1 : 1) : a.release < b.release ? 1 : -1));
}

export function feedXml(schedule, feed, today) {
  const items = releasedItems(schedule, feed, today);
  const parts = [
    '<?xml version="1.0" encoding="UTF-8"?>',
    '<rss version="2.0">',
    '<channel>',
    '<title>' + esc(FEED_TITLES[feed]) + '</title>',
    '<link>https://1960smusic.net/</link>',
    '<description>' + esc(FEED_TITLES[feed]) + '</description>',
    '<language>en-us</language>'
  ];
  for (const i of items) {
    parts.push(
      '<item>',
      '<title>' + esc(i.title.slice(0, 100)) + '</title>',
      '<description>' + esc(i.description.slice(0, 500)) + '</description>',
      '<link>' + esc(i.url) + '</link>',
      '<guid isPermaLink="true">' + esc(i.url) + '</guid>',
      '<pubDate>' + new Date(i.release + 'T00:00:00Z').toUTCString() + '</pubDate>',
      '<enclosure url="' + esc(i.image) + '" length="' + i.bytes + '" type="image/jpeg"/>',
      '</item>'
    );
  }
  parts.push('</channel>', '</rss>');
  return parts.join('\n') + '\n';
}

// Returns a Response for /feeds/pinterest-<name>.xml, or null for any other path.
export function handleFeed(request, schedule, now) {
  const m = FEED_PATH.exec(new URL(request.url).pathname);
  if (!m) return null;
  if (request.method !== 'GET' && request.method !== 'HEAD') {
    return new Response('Method not allowed.', { status: 405 });
  }
  if (!FEED_NAMES.includes(m[1])) {
    return new Response('Not found.', { status: 404, headers: { 'X-Robots-Tag': 'noindex' } });
  }
  const body = feedXml(schedule, m[1], utcDay(now || new Date()));
  return new Response(request.method === 'HEAD' ? null : body, {
    status: 200,
    headers: {
      'Content-Type': 'application/rss+xml; charset=utf-8',
      'X-Robots-Tag': 'noindex',
      'Cache-Control': 'public, max-age=3600'
    }
  });
}
