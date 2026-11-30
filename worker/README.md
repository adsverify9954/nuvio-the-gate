# The Gate worker (live backend)

Production source of truth: `my-anime-gate.js` (deployed as Cloudflare Worker `my-anime-gate`).

## Ye file hi deploy karo

```
wrangler deploy --no-bundle --keep-vars
```

`--keep-vars` zaroori hai: saare secrets dashboard par hain (STREAMTAPE_KEY/USER, MIXDROP_KEY/EMAIL,
UFOLOAD_*, ABYSS_API_KEY, BYSE_API_KEY, DOODSTREAM_API_KEY, EARNVIDS_API_KEY, TMDB_API_KEY, SYNC_KEY,
UPLOADS_JSON). Config mein sirf `DB` (D1) binding + cron `* * * * *` hai.

## Fixes included

- TMDB pe match na hone par bhi upload catalog mein aata hai (title-only row + playable host URL).
  Pehle `tmdbMatch` null hote hi worker `continue` kar deta tha, isliye naye videos app par nahi dikhte the.
- Filename sanitizer (`(GROUP)-`, `CineVood`, `Dubbed Movie`, `South` etc. hata ke TMDB match).
- `Thumb_*.jpg` / non-video files skip (pehle junk cards ban rahe the).
- Listing cache 3 min + 900 KB (pehle 15 min + 60 KB truncation se cache JSON toot jata tha).
- `Too many subrequests` par crash nahi, sync agle run mein continue.

## Endpoints

`/health`, `/debug/sync`, `/debug/runsync`, `/debug/clearcache`, `/debug/names`, `/debug/db`,
`/api/catalog?q=`, `/catalog/:type/:id.json`, `/meta/:type/:id.json`, `/stream/:type/:id.json`.
## D1 free-tier read limit (5M rows/day)

Nov 2026 me account ne 5M rows read limit cross kiya tha, jisse D1 reads block ho gaye the.
Isliye ye changes kiye gaye:

- Indexes (migration, ek baar D1 par run karna):
  `idx_media_tmdb_type`, `idx_media_type_active`, `idx_media_active_updated`, `idx_media_title`, `idx_uploads_host`
- Catalog endpoints (`/api/catalog`, `/catalog/*`, `/manifest.json`) 45s ke liye Workers Cache API me cache hote hain.
- Catalog query limit 500 -> 300 rows.
- Cron har 1 minute ki jagah har 2 minute; listing cache 5 minute.

Agar traffic badhe to Workers Paid ($5/mo) le lo — 25B reads/month milte hain, free tier (5M/day) bahut tight hai.