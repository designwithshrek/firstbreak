# FirstBreak

AI jobs, internships and government openings in Hyderabad for M.Tech AI students and graduates.

- `index.html` – the page (hosted at firstbreak.srikardhulipalla.com)
- `data.json` – the listings, updated every Tuesday by a scheduled Claude task. The page loads this file directly from GitHub, so only `data.json` changes each week.

`data.json` is an array of check snapshots, newest first: `[{ "date": "YYYY-MM-DD", "items": [ ... ] }]`.

## Hosting
`index.html` and `.htaccess` are uploaded once to the subdomain's folder on BigRock. The page loads `data.json` from this repository, so weekly updates need no upload.

## Editing the design
Edit `src/src.html`, then rebuild (see `src/build.py`). The built `index.html` has no external scripts (CSS and Alpine.js are inlined); only Google Fonts load from outside.

## Corrections and removals
Anyone can open an issue titled "Correction or removal request". The weekly update checks these and acts on them.
