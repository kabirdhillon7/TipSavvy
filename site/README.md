# TipSavvy website

The site's home page, privacy policy and support page. It's plain HTML with no build step, no analytics, and no third-party scripts, fonts or images, so it keeps the same promise the app does. It follows [brand.md](../docs/brand.md).

- `index.html` is written by hand. The receipt at the top works out a sample bill with a few lines of script at the bottom.
- `privacy.html`, `support.html` and `404.html` are built from `docs/privacy-policy.md`, `docs/support.md` and `Tools/site-page.html`. After changing any of them, run `python3 Tools/build-site-pages.py`. Don't edit the HTML.
- Screenshots in `img/` are the iPhone captures from `AppStoreScreenshots/captures/iphone/`, 660 px wide. Keep them straight. After re-shooting the App Store screenshots, update them with:
  `for n in 01-enter-the-bill 02-pick-the-tip 03-split-it-fairly 04-save-it; do sips -s format jpeg -s formatOptions 85 --resampleWidth 660 AppStoreScreenshots/captures/iphone/$n.png --out site/img/$n.jpg; done`
- `img/app-store-badge.svg` is Apple's official badge. Don't change it.
- `img/mark.svg` and `img/apple-touch-icon.png` are the app icon drawn flat for small sizes (no shadows or faint lines, which blur below about 64 px). Use them for the nav and home screen icon, not the full App Store artwork.
- `favicon.ico` (16, 32 and 48 px) and `img/favicon.svg` are the browser tab icon: a bigger receipt and a heavier percent sign, so it still reads at 16 px. Search engines and bookmarks ask for `/favicon.ico` directly, so it stays at the site root.
- Headings use `ui-rounded`, which is SF Pro Rounded on Apple devices. SF Pro Rounded can't be put on a website, so there are no font files.
- Privacy wording on the home page quotes `docs/privacy-policy.md`. If the policy changes, change the quotes too.
- To preview, run `python3 -m http.server 8787` in this folder and open http://127.0.0.1:8787.

## Hosting on Cloudflare (free)

`wrangler.jsonc` at the repo root tells Cloudflare to serve this folder as static files. No code runs, and `.assetsignore` keeps this README off the site.

1. In the Cloudflare dashboard, go to Workers & Pages, choose Create application, then From Git repository, and pick the TipSavvy repository. Let Cloudflare see only this repository.
2. Name the project `tipsavvy`. Leave the build command empty and the deploy command as `npx wrangler deploy`.
3. Deploy. The site is live at https://tipsavvy.kabirapps.workers.dev. Every push to main updates it. Other branches get a preview address.
4. Leave Web Analytics off.

The first deploy needs `wrangler.jsonc` on the branch Cloudflare builds. If the site isn't merged into main yet, set the production branch to `brand-color-pass` for now, then switch it back to `main` after merging.

With the next App Store release:
- Set the Privacy Policy URL in App Store Connect to https://tipsavvy.kabirapps.workers.dev/privacy.html and the Support URL to https://tipsavvy.kabirapps.workers.dev/support.html.
- Point `privacyPolicyURL` in `SettingsView.swift` at the new privacy page. It still opens the Google Doc, which mentions Crashlytics.
- Update the URL in `docs/ReleaseChecklist.md`.

Keep the Google Doc up until the App Store and the app use the new links.
