# FirstBreak

AI jobs, internships and government openings in Hyderabad for M.Tech AI students and graduates.

- `index.html` – the page (hosted at firstbreak.srikardhulipalla.com)
- `data.json` – the listings, updated every Tuesday by a scheduled Claude task. The page loads this file directly from GitHub, so only `data.json` changes each week.

`data.json` is an array of check snapshots, newest first: `[{ "date": "YYYY-MM-DD", "items": [ ... ] }]`.
