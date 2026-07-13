# Broadway Boxing Gym — One-Time Setup (Backend + CMS)

This is the **one-time** setup so your team can edit the site with no code. You (or a tech-comfortable helper) do this **once**. After that, the team uses `EDITING-GUIDE.md`.

Total time: ~20 minutes. Cost: **$0** on free tiers.

---

## How it all fits together (the architecture)

```
   ┌─────────────────┐     edits text/photos      ┌──────────────────────┐
   │   YOUR TEAM      │  ───────────────────────▶  │   /admin  (Decap CMS)│
   │  (no code)       │     in a friendly form     │   yoursite.com/admin │
   └─────────────────┘                             └──────────┬───────────┘
                                                              │ saves changes to
                                                              ▼
                                              ┌────────────────────────────┐
                                              │  content/*.json  (in Git)  │  ◀── single source of truth
                                              └──────────────┬─────────────┘
                                                             │ triggers
                                                             ▼
                                   ┌──────────────────────────────────────────┐
                                   │  Netlify runs  `python3 build.py`         │
                                   │  → regenerates the HTML from the JSON     │
                                   │  → publishes the live site (~1 min)       │
                                   └──────────────────────────────────────────┘
                                                             │
                                                             ▼
                                                    ┌──────────────────┐
                                                    │  LIVE WEBSITE     │
                                                    │  fast static HTML │
                                                    └──────────────────┘
```

**Plain English:** All the words and pictures live in simple files (`content/*.json`). The team edits them through a friendly dashboard at `/admin`. Every save rebuilds the site automatically. Visitors get a fast, plain HTML site (great for Google + speed); the team gets easy editing. Best of both.

- **CMS:** [Decap CMS](https://decapcms.org) — free, open-source, no monthly fee.
- **Host:** [Netlify](https://netlify.com) — free tier is plenty.
- **Logins:** Netlify Identity — invite teammates by email, no GitHub account needed for them.

---

## Step 1 — Put the code on GitHub (5 min)

1. Create a free account at [github.com](https://github.com) if you don't have one.
2. Create a new **empty repository** named `broadway-boxing`.
3. Upload this whole folder to it. Easiest way if you don't use Git:
   - On the new repo page, click **"uploading an existing file"**, drag in all the files/folders, and commit.
   - (Or, if you use Git: `git init && git add . && git commit -m "Broadway site" && git branch -M main && git remote add origin <your-repo-url> && git push -u origin main`)

> The site's default branch should be **`main`**. If yours is `master`, open `admin/config.yml` and change `branch: main` to `branch: master`.

---

## Step 2 — Connect to Netlify (5 min)

1. Create a free account at [netlify.com](https://netlify.com) (log in with GitHub — easiest).
2. Click **Add new site → Import an existing project → GitHub** → pick your `broadway-boxing` repo.
3. Netlify reads `netlify.toml` automatically, so the settings are pre-filled:
   - **Build command:** `python3 build.py`
   - **Publish directory:** `.`
4. Click **Deploy**. In ~1 minute your site is live at a `something.netlify.app` address.

> Test it: visit the `.netlify.app` URL. The full site should load.

---

## Step 3 — Turn on team logins (5 min)

This is what lets your team edit at `/admin`.

1. In your site's Netlify dashboard, go to **Integrations** (or **Identity** on older UIs) → enable **Identity**.
   - *Newer Netlify accounts:* Identity may be under **"Add-ons"** or you may need to click **"Enable Identity"**. If you don't see it, it's still available on the free tier — search Netlify docs for "enable Identity".
2. Under **Identity → Registration**, set it to **Invite only** (so randoms can't sign up).
3. Under **Identity → Services → Git Gateway**, click **Enable Git Gateway**. *(This is what lets the CMS save changes back to your code.)*
4. Go to **Identity → Invite users** and invite your team by email (including yourself).

Each person gets an email invite → they set a password → they can now edit at `yoursite.com/admin`.

---

## Step 4 — Point your domain (optional, 5 min)

1. Netlify dashboard → **Domain settings → Add a custom domain** → enter `broadwayboxing.la` (or whatever you own).
2. Follow Netlify's instructions to update your domain's DNS (they walk you through it).
3. Netlify adds a free SSL certificate automatically.
4. Update the domain in two files (via the CMS is fine, or edit directly): `robots.txt` and `sitemap.xml` currently use the placeholder `broadwayboxing.la`.

---

## Step 5 — Tell your team

Send them `EDITING-GUIDE.md` and the link `yoursite.com/admin`. Done.

---

## Notes & troubleshooting

- **"The build failed on Netlify."** Netlify's build image includes Python 3, so `python3 build.py` works out of the box. If a build ever fails, open the deploy log — it will name the file. The most common cause is a broken edit in a JSON file; the CMS prevents most of these.
- **Editors don't need GitHub.** Only *you* (the setup person) touch GitHub/Netlify. Editors only ever see `/admin`.
- **Testing the CMS locally (optional, for devs):** run `npx decap-server` then `python3 -m http.server 8000`, and visit `http://localhost:8000/admin/`. `local_backend: true` in `config.yml` enables this.
- **Rolling back a bad change:** every edit is a Git commit. In GitHub you can revert any change, or in Netlify you can one-click "Publish deploy" on any previous deploy.
- **Adding more editable fields later:** your developer edits `content/*.json` (the data), `pages.py` (where it appears), and `admin/config.yml` (the editing form). The three stay in sync.

Built with pride in South Central.
