# V3 international build prompt

Use this existing static Caramel Digital Studio site as the visual and content reference for the **international/global V3 site**. The canonical build workflow is:

```text
HTML/CSS prototype → Next.js 15 / React → Tailwind CSS v4 → Vercel
```

Do not introduce Vite. Do not invent copy, prices, dates, payment credentials, domains, client claims or provider configuration. Work only inside the authorised scope.

## Existing source to preserve as evidence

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

The current ZAR prices, South African location, South African contact details and `en_ZA` metadata are historical local-market material found in the repository. They are not the active international V3 identity.

## International identity

V3 is the international/global CDS site. Keep South African-local location, ZAR pricing, Capitec wording and PayFast wording out of active V3 public pages. The current payment direction for V3 is Wise banking and Google Pay. Additional payment methods may be added later by Lily. Keep private Wise details, payment links, credentials and receiving identifiers out of public source.

The final V3 production domain, permanent international price ladder, contact route and legal jurisdiction are owner-controlled. Do not invent replacements. Until those values are supplied, use clear enquiry-led wording rather than local or fabricated values.

## Visual rules

- Lapis is the dominant background and depth system.
- White is used for H1, H2 and primary reading text.
- Pink Outfit in a light weight is used as a colour emphasis inside display headings.
- Green is used for eyebrow text, structural rules and focus treatment.
- Spring yellow is used for markers, prices or quote-state emphasis, form labels, buttons and notices.
- Use restrained glassmorphism and preserve negative space.
- Do not turn the site into a generic SaaS dashboard.
- Preserve the existing Outfit and JetBrains Mono typography direction.

## Pricing and quote state

Do not copy V5 South African ZAR prices into V3. Do not silently convert historical ZAR amounts into GBP, USD or EUR. Where the international price ladder is not supplied, say that the project is quoted internationally after enquiry and keep the quote request route clear.

## Payment state

V3 public payment wording should identify Wise banking and Google Pay as the current direction without publishing private receiving details or pretending that an automated checkout exists. A future provider may be added when Lily directs it.

## Verification before stopping

Check every active route for one useful H1, a unique title and description, correct global-language metadata, canonical and Open Graph consistency, internal links, accessible forms, image alt text, sitemap parity and truthful payment/privacy wording. Run the lightest local preview and link checks needed to support the result. Do not deploy or commit unless Lily has authorised that external action.
