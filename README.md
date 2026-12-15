# globalcommsllc.com

Website for Global Communications LLC, AT&T Authorized Retailer in Houston.

- `public/` is the live site. Cloudflare Pages publishes this folder (no build command, output directory `public`).
- `tools/` holds the source: `data.py` (stores, team, services, reviews), `posts.json` (news & events), `styles.css`, and `build.py`, which regenerates every page in `public/`.

To update: edit `tools/data.py` or `tools/posts.json`, run `python3 tools/build.py`, commit and push. Cloudflare redeploys automatically.
