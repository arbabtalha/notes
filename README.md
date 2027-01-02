# Notis

Fast, private notes, lists, drawings and voice memos — one self-contained HTML app.
Everything is stored locally on the device (IndexedDB); nothing is uploaded anywhere.

## Live

- **App:** https://arbabtalha.github.io/notes/
- Old link (still works, redirects): https://arbabtalha.github.io/notes/Notis.html

Install it like an app: open the link in Chrome / Edge / Safari, then choose
**Install app** (Android/desktop) or **Add to Home Screen** (iPhone/iPad).
It works offline after the first visit.

> Why the link used to be broken: GitHub Pages serves the folder's `index.html`
> as the home page and this repository only had `Notis.html`, so
> `https://arbabtalha.github.io/notes/` returned **404**. The app now lives in
> `index.html` (and `Notis.html` forwards to it), so the plain link works.

## Run locally

```bash
npm start          # http://localhost:8080
# or
node server.mjs 3000
# or, without Node:
python3 -m http.server 8080
```

The local server is a zero-dependency `server.mjs`; it binds `0.0.0.0` so it also
works inside containers and preview sandboxes. Opening `index.html` directly from
disk still works too.

## Files

| File | Purpose |
| --- | --- |
| `index.html` | The whole app (UI, styles, data layer) |
| `Notis.html` | Redirect from the old URL to `index.html` |
| `manifest.webmanifest` | PWA manifest (name, icons, standalone display) |
| `sw.js` | Service worker — offline app shell |
| `icons/` | App icons (192, 512, maskable 512) |
| `404.html` | Sends unknown paths back to the app |
| `server.mjs` | Local static server for development |
| `.nojekyll` | Tells GitHub Pages to serve files as-is (no Jekyll) |

## Deploying

GitHub Pages is configured to publish the **default branch (`main`) at `/`**.
Push to `main` and the site rebuilds automatically — no build step, no dependencies.

## Notis Android app (APK)

The same app ships as a signed Android APK (Android 8.1 / API 27 and newer).
Newer Android versions (9, 10, 11, 12, 13, 14+) are supported by the same
build: the app uses only stable framework APIs (WebView, AccountManager) with
no version-specific code paths, and every network/UI call is guarded so a
missing feature degrades to a message instead of a crash. The JavaScript
engine is kept parseable by the older WebView versions that Android 8.1
phones ship with, which also keeps it fast on new ones.

- **Download:** https://github.com/arbabtalha/notes/releases/latest — grab
  `Notis-<version>.apk` from the newest release, open it on the phone, and
  allow installing from that source if Android asks.
- **Updates:** the app checks this repo's `version.json` when online and shows
  a red dot in Settings → About when a newer release exists.
- **Crash reports:** if the app ever closes unexpectedly, the next launch
  offers a "Share report" button (a copy is also saved at
  `Android/data/com.arbabtalha.notis/files/crash_last.txt`). Share that text
  with an issue to get the exact cause fixed fast.
- Build pipeline: `.github/workflows/build-apk.yml` builds and signs the APK
  from `Notis_APK_Phase1.zip` on every push that touches it.

## Google Drive sync (v2.0.0)

Inside the APK, Settings has a **Google Drive sync** section and the menu has
**Sync now**. Everything (notes, lists, drawings, voice memos, daily account)
stays on the phone first; when the phone is online it syncs a private backup to
the signed-in user's own Google Drive **app folder** (invisible to other apps
and not shared). Merge rule per record: the newer edit wins; deletions sync too.

The GitHub Pages web app (this repo's `index.html`) ships the same app shell,
so it has the same screens, including the Drive section. In the browser the
Drive buttons say that sync runs inside the Android APK, and **Check for
updates** compares this copy against `version.json`.

### One-time setup (Google account owner)

1. Go to https://console.cloud.google.com/ → create a project (any name, e.g. **Notis**).
2. **APIs & Services → Library** → search **Google Drive API** → **Enable**.
3. **APIs & Services → OAuth consent screen** → External → fill the app name
   (**Notis**) and support email → add the scope
   `https://www.googleapis.com/auth/drive.appdata` → add your own Gmail address
   under **Test users** → Save. (Testing mode is enough for personal use.)
4. **APIs & Services → Credentials → Create credentials → OAuth client ID** →
   type **Android**:
   - Package name: `com.arbabtalha.notis`
   - SHA-1 fingerprint: `ACF3DCE831FFC9E04169A2ADE9424C6D6100C621`
     (colon form: `AC:F3:DC:E8:31:FF:C9:E0:41:69:A2:AD:E9:42:4C:6D:61:00:C6:21`)
   - SHA-256 fingerprint: `87C168B57310B079F3136A9DA717D5F1ACAE1487A315E7E0074F8B42C3A1677A`
     (colon form: `87:C1:68:B5:73:10:B0:79:F3:13:6A:9D:A7:17:D5:F1:AC:AE:14:87:A3:15:E7:E0:07:4F:8B:42:C3:A1:67:7A`)
   - No client secret is needed for Android clients; nothing secret goes in the repo.
5. Install the latest Notis APK → Settings → **Sign in with Google** → pick the
   account → **Sync now**. Sync also runs automatically when the phone comes
   online and after changes (with a quiet limit so it never loops or drains battery).

Until sign-in is set up, the app behaves exactly like v1.1.0 — nothing changes.

## Data & privacy

Notes, lists, drawings, images and voice memos live in the browser's IndexedDB
(plus a small `localStorage` draft journal). Clearing site data or using a
private window removes them, so export/back up from Settings if the notes matter.

## Browser support

Chrome/Edge 105+, Safari 15.4+, Firefox 110+. Voice memos need microphone
permission and a secure origin (`https://` or `localhost`).
