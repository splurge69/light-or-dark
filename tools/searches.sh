#!/bin/sh
# What people search for on /menu/ and what they open. Usage: tools/searches.sh [days, default 7]
cd "$(dirname "$0")/.."
D=${1:-7}
q() { echo "\n== $1"; npx wrangler --profile personal d1 execute lod-events --remote --json --command "$2" 2>/dev/null \
  | python3 -c "import json,sys;r=json.load(sys.stdin)[0]['results'];[print('  '+'  ·  '.join(str(v) for v in x.values())) for x in r] or print('  (none)')"; }
SINCE="ts >= unixepoch() - $D*86400"
q "Searches, pages and picks (last $D days)" "SELECT COUNT(*) FILTER (WHERE kind='search') AS searches, COUNT(DISTINCT sid) FILTER (WHERE kind='search') AS page_views_searching, COUNT(*) FILTER (WHERE kind='pick') AS picks FROM events WHERE $SINCE"
q "Top searches: search · times · artist · picked a guide after" "SELECT s.q, COUNT(*) n, MAX(s.artist), SUM(EXISTS(SELECT 1 FROM events p WHERE p.kind='pick' AND p.sid=s.sid AND p.q=s.q)) picked FROM events s WHERE s.kind='search' AND s.$SINCE GROUP BY s.q ORDER BY n DESC LIMIT 30"
q "Searches with no guide match" "SELECT q, COUNT(*) n FROM events WHERE kind='search' AND n=0 AND $SINCE GROUP BY q ORDER BY n DESC LIMIT 20"
q "Guides opened from search: guide · via · times" "SELECT guide, via, COUNT(*) n FROM events WHERE kind='pick' AND $SINCE GROUP BY guide, via ORDER BY n DESC LIMIT 30"
q "Latest 15: when · search · what happened" "SELECT datetime(ts,'unixepoch'), q, CASE kind WHEN 'pick' THEN 'opened '||guide||COALESCE(' / '||style,'')||' ('||via||')' ELSE 'searched, '||n||' guides' END FROM events WHERE $SINCE ORDER BY ts DESC LIMIT 15"
