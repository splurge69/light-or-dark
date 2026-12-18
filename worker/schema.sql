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
