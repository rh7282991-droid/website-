# Jhenaidah Bar Association — Hosting Guide

The site is a **static site (46 HTML pages) + a small Python CMS server**.
`serve.py` powers the dashboard (`/admin.html`), saving content (`/api/save`)
and image upload (`/api/upload`).

That means: a plain static host gives you a permanent URL, **but the dashboard
becomes read-only**. For a fully working dashboard you need a host that can run
Python (the options below marked "full CMS").

---

## Option A — Netlify Drop (fastest, free, permanent URL, admin read-only)

1. Open https://app.netlify.com/drop
2. Drag the `jhenaidah-bar-site.zip` file (or the whole folder) into the page.
3. You get a permanent URL like `https://jhenaidah-bar.netlify.app`.
4. Content changes: edit locally (`python build.py`) and drag again, or connect a
   Git repo for auto-deploy.

No card, no CLI. Admin page loads but **cannot save** (no backend).

---

## Option B — Render / Railway / Fly (full CMS, free tier)

1. Push this folder to a GitHub repo.
2. On https://render.com → **New → Web Service** → pick the repo.
   - Build command: `python build.py`
   - Start command: `python serve.py`
   - Environment: `HOST=0.0.0.0`
3. `render.yaml` and `Dockerfile` are already in the repo, so Render can also
   deploy from the blueprint automatically.
4. Result: permanent URL **with a working dashboard** (save + image upload).

Note: free instances sleep after inactivity; first visit takes ~30 s.

---

## Option C — Your own server / VPS + domain (best for production)

On any Linux box with Python 3:

```bash
unzip jhenaidah-bar-site.zip -d /var/www/jba
cd /var/www/jba
python3 build.py          # regenerate pages
HOST=0.0.0.0 PORT=8000 python3 serve.py
```

Then put Nginx in front and point `jhenaidahbarcouncil.com` DNS to the server.
Anything that keeps the process running works: systemd, Docker, supervisor.

---

## What is inside

| Path | Purpose |
|---|---|
| `build.py` | Generates all 46 pages from `data/content.json` |
| `data/content.json` | All site content (editable from the dashboard) |
| `serve.py` | Local/production server + CMS API (`/api/save`, `/api/upload`) |
| `assets/img/` | Images; uploads go to `assets/img/uploads/` |
| `admin.html` | Dashboard (login is client-side only — see warning) |

## Security warning

The dashboard login is **client-side only** (any e-mail + 4-character password).
Before putting this on a public server, add real authentication
(e.g. HTTP Basic auth in Nginx, or a password gate in `serve.py`).
