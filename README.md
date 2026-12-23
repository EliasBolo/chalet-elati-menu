# Chalet Elati — Limited Christmas Menu

Dark-themed, minimal, mobile-first digital menu for **Chalet Elati** (Elati, Arcadia), built with Next.js (App Router, TypeScript, Tailwind CSS) and configured for static export on Netlify.

## Features
- Official Chalet Elati metallic gold logo on an obsidian dark luxury palette (`#0c0c0b` / `#151412` / `#c8a96a`)
- Greek (`EL`, default) & English (`EN`) toggle in the header
- Sticky category navigation bar with active section tracking
- Typography with native Greek support (`EB Garamond` + `Manrope`) and tabular prices
- Static export (`output: "export"`) ready for instant Netlify deployment

## Local Development
```bash
npm install
npm run dev
```

## Production Build
```bash
npm run build
```
Outputs static files to `out/`.

## Netlify Deployment
`netlify.toml` is already configured:
- **Build command:** `npm run build`
- **Publish directory:** `out`

Connect this GitHub repository in Netlify (or run `npx netlify-cli deploy --prod --dir=out` once authenticated).

## Print-Ready QR Table Card (A6 @ 300 DPI)
Once the live Netlify URL is ready, generate the print-ready dark-themed PNG and PDF table cards:
```bash
python3 qr/generate_qr_card.py https://your-live-url.netlify.app
```
Outputs `qr/chalet-elati-qr-card.png` and `qr/chalet-elati-qr-card.pdf`.
