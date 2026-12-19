-- what people search for on /menu/ and what they open from it (no IPs, no cookies; sid lives only for one page view)
CREATE TABLE IF NOT EXISTS events (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  ts INTEGER NOT NULL,          -- unix seconds
  sid TEXT,                     -- random id for one page view
  kind TEXT NOT NULL,           -- search | pick
  q TEXT,                       -- the search as typed, lowercased
  artist TEXT,                  -- the artist the search resolved to, if any
  guide TEXT,                   -- pick: the guide opened
  style TEXT,                   -- pick: the style opened, if a style tile
  via TEXT,                     -- pick: guide | style | similar
  n INTEGER,                    -- search: guides shown
  dev TEXT,                     -- phone | desktop
  country TEXT                  -- two-letter country from Cloudflare
);
CREATE INDEX IF NOT EXISTS events_ts ON events(ts);

-- Deezer's similar artists, cached so each artist is looked up once (refreshed after 60 days; misses after 7).
-- Names and ids only: where an artist lands is worked out on the page from the current guides, so data fixes apply at once.
CREATE TABLE IF NOT EXISTS similar (
  q TEXT PRIMARY KEY,           -- the search, lowercased and trimmed
  id INTEGER,                   -- Deezer artist id, NULL when Deezer found no one
  name TEXT,                    -- Deezer's artist name
  rel TEXT,                     -- JSON list of related artist names, Deezer's order
  radio TEXT,                   -- JSON list of artists on the artist's Deezer radio, most played first
  ts INTEGER NOT NULL,          -- unix seconds, when fetched
  hits INTEGER NOT NULL DEFAULT 1 -- times looked up
);
