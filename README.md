# Ali Hassan portfolio

Static site: HTML, CSS, JavaScript, Bootstrap 5, GSAP and a Three.js hero. No build step is needed to run it.

## Run it locally
The 3D hero loads as an ES module, so open the site through a local server (double-clicking index.html will not show it):
- VS Code: install "Live Server", right-click index.html, "Open with Live Server"
- or: `npx serve .`   or   `python3 -m http.server`

## Edit it
1. Open `tools/build.py`. Change the CONFIG block at the top (email, links, site URL, form key) and the page copy below it.
2. Run `python3 tools/build.py` to regenerate the five pages.
   (You can also edit the .html files directly. Re-running the script overwrites them.)
3. Colours and fonts are CSS variables at the top of `assets/css/style.css`.
4. Hero scene source: `tools/src/hero3d.js`. To rebuild it: `npm i three esbuild`, then
   `npx esbuild tools/src/hero3d.js --bundle --minify --format=esm --outfile=assets/js/hero3d.bundle.js`

## Before you publish
- Replace alihassan.pk.dev@gmail.com, the Upwork, LinkedIn and GitHub links, and the site URL.
- Contact form: get a free access key at web3forms.com and put it in FORM_KEY. Until then the form opens the visitor's email app.
- Replace the placeholder project copy with your real projects. The booking project is marked "sample build".
- Add real testimonials when you have them.

## Deploy (free)
Drag the folder onto Netlify Drop, or push to GitHub and connect it to Netlify, Vercel or Cloudflare Pages. Then point your domain at it.
