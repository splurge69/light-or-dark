# Light or dark?

Interactive field guides to music: UK dance, rock and hip hop. Each genre is plotted by tempo against how light or dark it feels, with where it came from, what it led to, and a short loop generated in the browser.

- `/` home: the three charts, with a link to every genre
- `/dance/`, `/rock/`, `/hiphop/`: the charts; `#genre-name` opens one genre (e.g. `rock/#grunge`)

Notable artists and Spotify links live in `src/artists.json`: set `pl` on a genre to a Spotify playlist URL to replace the search link with a hand-picked playlist.

Edit the pages in `src/`, then run `python3 build.py` to rebuild the site (adds the nav, the "Jump to" list and the home page).

## Hosting

- Cloudflare Workers (personal account): https://light-or-dark.hellogeorgetaylor.workers.dev. Run `./deploy.sh` to rebuild and deploy.
