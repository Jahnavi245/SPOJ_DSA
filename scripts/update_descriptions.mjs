// scripts/update_descriptions.mjs
// Fetch full problem statements from SPOJ and add them to data/questions.json
// Requires node-fetch (already in package.json)

import fetch from 'node-fetch';
import { promises as fs } from 'fs';
import path from 'path';

const QUESTIONS_PATH = path.resolve('data', 'questions.json');
const OUTPUT_PATH = QUESTIONS_PATH; // overwrite in place

// Helper to extract description from SPOJ HTML
function extractDescription(html) {
  // Try to find the main problem description div
  const descMatch = html.match(/<div[^>]*class=["']?problem-body["']?[^>]*>([\s\S]*?)<\/div>/i) ||
                    html.match(/<div[^>]*class=["']?problem-description["']?[^>]*>([\s\S]*?)<\/div>/i);
  if (descMatch) {
    // Strip HTML tags
    const text = descMatch[1].replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim();
    return text;
  }
  return null;
}

async function fetchDescription(code) {
  const url = `https://www.spoj.com/problems/${code}/`;
  for (let attempt = 1; attempt <= 3; attempt++) {
    try {
      const res = await fetch(url, { headers: { 'User-Agent': 'Mozilla/5.0 (compatible; AntigravityBot/1.0)' } });
      if (!res.ok) {
        if (res.status === 403) {
          console.warn(`HTTP 403 Forbidden for ${code}, skipping.`);
          return null;
        }
        throw new Error(`HTTP ${res.status}`);
      }      const html = await res.text();
      const desc = extractDescription(html);
      if (desc) return desc;
      // if not found, fallback to raw HTML snippet
      return html.slice(0, 500);
    } catch (e) {
      console.warn(`Attempt ${attempt} failed for ${code}: ${e}`);
      await new Promise(r => setTimeout(r, 500 * attempt)); // backoff
    }
  }
  return null; // give up
}

async function main() {
  const raw = await fs.readFile(QUESTIONS_PATH, 'utf-8');
  const data = JSON.parse(raw);
  const questions = data.questions || data; // accommodate format variations

  console.log(`Processing ${questions.length} questions...`);

  for (let i = 0; i < questions.length; i++) {
    const q = questions[i];
    if (q.full_description) continue; // already populated
    const code = q.question_code || q.code;
    if (!code) continue;
    const desc = await fetchDescription(code);
    if (desc) {
      q.full_description = desc;
    } else {
      q.full_description = q.description || '';
    }
    if (i % 100 === 0) {
      console.log(`Processed ${i}/${questions.length}`);
    }
    // polite delay to avoid rate limits
    await new Promise(r => setTimeout(r, 200));
  }

  // Write back pretty‑printed JSON
  await fs.writeFile(OUTPUT_PATH, JSON.stringify(data, null, 2), 'utf-8');
  console.log('Update complete.');
}

main().catch(err => console.error('Fatal error:', err));
