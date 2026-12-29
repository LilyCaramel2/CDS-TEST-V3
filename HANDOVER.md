# Caramel Digital Studio — UI Handover Lock

**Owner:** Lily Godden
**Business:** Caramel Digital Studio
**Market:** International / global
**Email:** carameldigitalcontent@gmail.com
**Phone:** owner-controlled; not published in the international public route
**Current workspace:** `/home/ubuntu/cds-test-v3`
**Status:** visual exploration only; not fully approved; not deployed from this workspace.

## Core instruction

Do not lose the distinction between the **approved direction** and the **unapproved copy/UI experiments**. The user wants a modern, elegant, feminine-but-technical, agentic-era interface. It must not look like a generic masculine tech template, a WordPress theme, a card-heavy SaaS dashboard or a powder-blue design.

The user wants the UI to preserve meaningful negative space while ensuring that the four visual roles are visible throughout the interface—not only in the hero:

- **Lapis blue:** background, depth and atmosphere.
- **White:** primary reading text and main headings.
- **Pink:** elegant display emphasis, italic key phrases and selected highlights.
- **Green:** eyebrow text, H3/H4 content headings, structural rules and focus rings.
- **Spring yellow:** eyebrow side markers, section markers, prices, metadata, form labels, placeholders, buttons and functional emphasis.

The user specifically rejected a design where the green and yellow exist only as tiny details or where the first viewport shows mostly white and pink. Every significant content block and mobile view must have intentional places for pink, green and yellow to appear without becoming noisy.

## Current visual direction

V3 is the international/global CDS site. Keep South African-local market copy, ZAR pricing, Capitec wording and PayFast wording out of the active V3 public identity. The final global production domain and international commercial values remain owner-controlled; do not invent them.

- Near-navy background with restrained pink and yellow atmospheric glows.
- Outfit is the primary typeface for navigation, headings, body copy and buttons.
- JetBrains Mono is reserved for technical labels, eyebrow text and metadata.
- Pink is a sans-serif colour emphasis, not a serif or italic display font.
- Pricing uses quiet, elevated glass surfaces with fine borders, compact typography and clear spacing.
- Keep the interface intelligent, feminine, technical and calm rather than editorial or decorative.
- Preserve negative space and avoid oversized headings, heavy weights or compressed supporting copy.
- Spring-yellow controls and markers, soft pink borders/highlights and green structural/type accents remain visible without noise.

## Current colour tokens

These live-site values are the current brand reference:

```css
--lapis-0: #0B1424;
--lapis-1: #0B1424;
--lapis-2: #111D31;
--lapis-glow: #22324A;
--white: #FFFFFF;
--pink: #F3B6C7;
--green: #A9E59A;
--yellow: #FCE78B;
```

Do not replace these with powder blue, teal, gold, beige or a new accent palette.

## Typography system

The live brand uses:

- **Outfit:** body copy, headings, navigation brand text, buttons and pricing hierarchy.
- **JetBrains Mono:** eyebrow labels, technical metadata and compact system details.
- Pink emphasis remains Outfit in a light weight; do not use Instrument Serif or large italic display phrases.

H1 and H2 should be light, spacious and modern. H3/H4 headings use the green role without becoming heavy. Supporting copy must remain readable beside display headings. Prices use JetBrains Mono in spring yellow.

## Harmonic type and spacing specification

The implementation uses a fluid, human-readable scale rather than arbitrary jumps. The base body size is 16px. Outfit is the base family and JetBrains Mono is the technical family. The intended modular relationship is approximately 1.125 between adjacent roles, then widened where display typography needs presence: lead text is fluid at roughly 1.12–1.30rem, H3 is 1.52rem, H2 is fluid at roughly 2.25–4.35rem, and H1 is fluid at roughly 2.90–6.20rem depending on viewport. H1 line-height is 1.15 desktop and 1.18 mobile; lead line-height is 1.78 desktop and 1.75 mobile; pink Outfit emphasis line-height is 1.08. These values are documented as a deliberate fluid system, not a claim that every clamp endpoint is a strict geometric ratio.

Spacing uses an 8px-oriented rhythm with fluid section and hero ranges. The key anchors are 24px marker offset, 40px desktop action separation, 72px mobile section padding, 84–128px desktop section padding, 84px mobile hero top padding, and 112–170px desktop hero top padding. Label-to-heading, heading-to-lead and lead-to-action gaps must remain visibly distinct; negative space is intentional and must not be filled to compensate for a sparse viewport.

Glassmorphic treatment is restrained: blurred translucent notice, pricing and input surfaces, pink/yellow controls and restrained lapis atmospheric gradients; avoid excessive floating cards.

The current implementation is a strong provisional system and still requires Lily’s final visual approval. Do not replace the fluid scale with a heavier typeface, powder-blue text, oversized controls or compressed spacing.

## Form system

Only `contact.html` currently contains form controls. About and Services do not currently contain forms; their shared CSS is ready for future forms.

The current form roles are:

- Labels: spring yellow mono.
- Resting input border: spring green.
- Placeholder text: spring yellow at readable opacity.
- Focus border: spring yellow.
- Focus outline/ring: spring green.
- Input text: white/body font.
- Field background: deep lapis glass surface.
- CTA/buttons: compact spring-yellow controls.

Actual Contact placeholders were added:

- `Your name`
- `you@example.com`
- `Tell me what you are building, changing or trying to solve.`

Approximate contrast calculations used in testing:

- Yellow on lapis/input field: about 14:1.
- Green on lapis/input field: about 13.7:1.

## Current pages in workspace

- `index.html` — Home.
- `about.html` — About.
- `services.html` — Services with standard pricing.
- `summer-launch-special.html` — Summer Launch Special founding-client pricing.
- `blog.html` — Blog.
- `contact.html` — Contact and form.
- `style.css` — shared stylesheet.
- `CaramelWaterlilyLogo.png` — restored original uploaded logo.
- `robots.txt` and `sitemap.xml` — restored preview metadata.

Every internal HTML link was previously checked and returned successfully in the local preview.

## Business/campaign rules that must remain

- Main Services page uses standard pricing.
- Summer Launch Special page uses 50% founding-client pricing.
- Campaign dates: June 26–July 26, 2026.
- Summer Launch Special CTA must remain visible from the main site.
- The international contact route is owner-controlled and must not inherit South African location or payment assumptions.
- Do not deploy or commit without explicit approval of the final visual direction.

## Copy status

The current copy is only placeholder/prototype copy and is **not approved**. The user strongly dislikes generic marketing jargon such as “Websites with clarity, character, and room to grow.” Do not spend the next pass rewriting copy unless explicitly requested. The immediate priority is UI, typography, colour-role visibility, spacing and responsive behaviour.

## Latest unresolved visual issue

The user says the yellow is still not reliably visible and the four colours must appear across content blocks and mobile screens. The next test must not treat green as a hero-only role. Review the whole viewport and scrolling sections, not just the hero.

## Last useful previews

- `/tmp/cds-index-four-colour.png`
- `/tmp/cds-about-four-colour.png`
- `/tmp/cds-services-four-colour.png`
- `/tmp/cds-contact-form-tall.png`
- `/tmp/cds-contact-form-focus-tall.png`

These are local screenshots only.

## Safe next step

Render the actual Contact form at a tall mobile viewport with normal placeholders and one focused field. Confirm visually that yellow placeholders and green focus treatment are visible. Then review whether the same green/yellow role placeholders are visible in About and Services content sections. Do not change copy, deploy, or add new pages during that check.

## Existing local pricing material

The ZAR pricing below is historical/local-market material found in this repository and must not be treated as the active international V3 commercial model until Lily re-approves its use for V3.

## Existing pricing structure

Approved website pricing: Landing Page R1,750 launch / R3,500 standard; Compact Site R3,500 / R7,000; Starter Presence R5,200 / R10,400; Growth Brand Site R8,500 / R17,000; Authority Site R17,500 / R35,000. Approved monthly launch tiers: Essential Care R450; Managed Care R900; Care + SEO Growth R1,500; SEO Authority R2,500. Standard monthly tiers: R900; R1,800; R3,000; R5,000. This replaces the previous 19%-based test ladder.
