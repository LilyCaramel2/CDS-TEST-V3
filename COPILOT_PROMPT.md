# GitHub Copilot build prompt

Convert this existing static Caramel Digital Studio site into a maintainable **Vite + Tailwind CSS v3.4 static site**. Work directly in the repository. Do not invent copy, change prices, change dates, deploy, or commit.

## Existing source to preserve

Use these files as the content and visual source:

- `index.html`
- `about.html`
- `services.html`
- `summer-launch-special.html`
- `blog.html`
- `contact.html`
- `style.css`
- `CaramelWaterlilyLogo.png`
- `robots.txt`
- `sitemap.xml`
- `HANDOVER.md`

Remove only obsolete preview screenshots or unused generated artifacts. Preserve the logo asset and all six routes.

## Required repository structure

Create this exact build structure:

```text
package.json
vite.config.js
tailwind.config.js
postcss.config.js
src/
  styles/tailwind.css
  components/site-header.html
  components/site-footer.html
  pages/index.html
  pages/about.html
  pages/services.html
  pages/summer-launch-special.html
  pages/blog.html
  pages/contact.html
public/
  CaramelWaterlilyLogo.png
  robots.txt
  sitemap.xml
```

If using Vite multi-page input, keep the six output URLs exactly as `index.html`, `about.html`, `services.html`, `summer-launch-special.html`, `blog.html` and `contact.html`. Use a small, transparent shared-partial approach: either Eleventy-style includes or a documented Vite-compatible component-generation step. Do not duplicate inconsistent headers and footers across pages.

The shared component files must exist at `src/components/site-header.html` and `src/components/site-footer.html`; page sources must exist at `src/pages/` as listed above. Copy the logo to `public/CaramelWaterlilyLogo.png`, `public/robots.txt` and `public/sitemap.xml`.

## Required config

Create `package.json` with scripts:

```json
{
  "scripts": {
    "dev": "vite",
    "build": "vite build",
    "preview": "vite preview"
  },
  "devDependencies": {
    "@vitejs/plugin-basic-ssl": "latest",
    "autoprefixer": "latest",
    "postcss": "latest",
    "tailwindcss": "3.4.17",
    "vite": "latest"
  }
}
```

Create `tailwind.config.js` with `content` covering `./index.html`, `./about.html`, `./services.html`, `./summer-launch-special.html`, `./blog.html`, `./contact.html` and `./src/**/*.{html,js}`. Define these named colours:

```js
lapis: { 0: '#0B1424', 1: '#0B1424', 2: '#111D31', glow: '#22324A' }
white: '#FFFFFF'
pink: '#F3B6C7'
green: '#A9E59A'
yellow: '#FCE78B'
```

Extend font families with Outfit for body, headings, navigation and buttons, and JetBrains Mono for eyebrow labels, technical metadata and prices. Pink emphasis must remain Outfit in a light weight; do not use Instrument Serif or italic display phrases. Define only the needed font weights; avoid heavy display weights.

Create `postcss.config.js` with Tailwind and Autoprefixer. Create `src/styles/tailwind.css` with `@tailwind base;`, `@tailwind components;` and `@tailwind utilities;`, plus minimal component layers for the aurora background, glass notice/input surfaces, compact yellow buttons and focus states.

## Visual rules that must not change

- Lapis is the dominant background and depth system.
- White is used for H1, H2 and primary reading text.
- Pink Outfit in a light weight is used as a colour emphasis inside display headings; no serif or italic display treatment.
- Green is used for eyebrow text, H3/H4 headings, subtle structural rules and focus rings.
- Spring yellow is used for eyebrow side markers, section markers, buttons, prices, form labels, placeholders, notices and focus borders.
- Buttons are compact glossy yellow controls; never use oversized green buttons.
- Use restrained glassmorphism: translucent blurred notices, pricing surfaces and form fields, subtle borders, soft pink highlights and restrained glow.
- Use layered lapis aurora gradients only; do not introduce powder blue, teal, gold, beige or a new accent palette.
- Preserve open sections, rules and negative space. Do not convert the site into a card-heavy SaaS dashboard.

## Typography and spacing

Preserve this fluid system: body 16px; lead 1.12–1.30rem; H3 1.52rem; H2 2.25–4.35rem; H1 2.90–6.20rem; body line-height 1.72; lead line-height 1.75–1.78; H1 line-height 1.15–1.18; pink Outfit emphasis line-height 1.08. Use an approximately 1.125 modular relationship between adjacent roles, with responsive `clamp()` values where necessary. Preserve the 8px-oriented spacing rhythm, generous section spacing, visible label-to-heading and heading-to-lead gaps, and intentional negative space.

## Content, pricing and forms

Do not alter approved copy or dates. Keep the Summer Launch Special campaign dates as **June 26–July 26, 2026**.

Keep the approved Summer Launch website prices exactly: Landing Page R1,750; Compact Site R3,500; Starter Presence R5,200; Growth Brand Site R8,500; Authority Site R17,500. Keep the approved standard Services website prices exactly: R3,500; R7,000; R10,400; R17,000; R35,000 in the same package order.

Keep the approved Summer Launch monthly tiers exactly: Essential Care R450/month; Managed Care R900/month; Care + SEO Growth R1,500/month; SEO Authority R2,500/month. Keep standard monthly tiers exactly: Essential Care R900/month; Managed Care R1,800/month; Care + SEO Growth R3,000/month; SEO Authority R5,000/month. Do not silently change rates or add packages.

Keep Contact form roles: yellow mono labels and placeholders, green resting border and focus ring, yellow focus border, white input text, deep lapis translucent field background, compact yellow submit button. Preserve real `placeholder` attributes and the existing contact details.

## Verification before stopping

Run `npm install` and `npm run build`. Confirm the build produces all six routes and copies the logo, robots file and sitemap. Run a local preview and check at 1440px, 768px and 390px widths. Check normal and focused Contact form states, no horizontal overflow, all internal links, logo loading, colour-role visibility while scrolling, and the exact prices above. Report files changed and any unresolved issue. Do not deploy or commit.
