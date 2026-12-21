// Usage: node reports/logs/strip-html.mjs <in.html> <out.txt>
import { readFileSync, writeFileSync } from 'node:fs';
const [, , input, output] = process.argv;
const html = readFileSync(input, 'utf8');
const body = html
  .replace(/<script[\s\S]*?<\/script>/gi, ' ')
  .replace(/<style[\s\S]*?<\/style>/gi, ' ')
  .replace(/<\/(p|div|li|h\d|tr)>/gi, '\n')
  .replace(/<[^>]+>/g, ' ')
  .replace(/&nbsp;/g, ' ')
  .replace(/&amp;/g, '&')
  .replace(/&#8217;|&rsquo;/g, "'")
  .replace(/&#8220;|&#8221;|&ldquo;|&rdquo;/g, '"')
  .replace(/[ \t]+/g, ' ')
  .replace(/\n\s*\n+/g, '\n');
writeFileSync(output, body);
console.log('wrote', output, body.length, 'chars');
