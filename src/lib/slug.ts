// Astro 5 keeps the .md extension on a content entry's id. Anything that turns an
// id into a URL has to strip it, or the link points at /stories/slug.md/ and takes
// a 301 on the way to the real page (see public/_redirects for the legacy map).
export function entrySlug(id: string): string {
  return id.replace(/\.md$/, '');
}

// Sort key for an Almanac row: the birth year, negative for BC. "b. 1961" -> 1961,
// "c. 1294–1336" -> 1294, "551–479 BC" -> -551. Unknown sorts last.
export function bornYear(lifespan?: string): number {
  if (!lifespan) return 9999;
  const m = lifespan.match(/(\d{1,4})/);
  if (!m) return 9999;
  const y = parseInt(m[1], 10);
  return /BC/.test(lifespan) ? -y : y;
}

// In an Almanac row the subject's name is already printed above the title, so drop a
// leading "Johnny Cash: " from the title to avoid saying the name twice.
export function rowTitle(title: string, subject?: string): string {
  if (subject && title.startsWith(`${subject}:`)) return title.slice(subject.length + 1).trim();
  return title;
}
