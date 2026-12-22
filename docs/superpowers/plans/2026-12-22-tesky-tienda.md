# Tesky Tienda Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Turn the existing Shopify store (Nimbret) into Tesky: a mobile-first store for new cellphones on credit with free shipping, built on a new unpublished theme the owner can preview and show to his father.

**Architecture:** Duplicate the unpublished theme "Helio" (Shopify Horizon 4.5.0) into a new theme named "Tesky" and build there with the Shopify connector (`theme_bash` → `theme_screenshot` → `theme_commit`). Tesky's look lives in global theme settings plus one stylesheet; Tesky-specific features are new sections/blocks/snippets prefixed `tk-`. Store data (products, collections, menus, pages, policies, metafields) is created with Admin GraphQL, never faked in theme code.

**Tech Stack:** Shopify Horizon 4.5.0 (Liquid, JSON templates, theme blocks), vanilla JS web components, CSS custom properties, Shopify Admin GraphQL, Shopify Forms/contact form, Shopify Email + Flow, Shopify Bundles, Judge.me (free).

**Spec:** `docs/superpowers/specs/2026-12-22-tesky-tienda-design.md`

## Global Constraints

- Theme to work on: the duplicate named **"Tesky"** only. Never edit "Nimbret v3" (live), "Nimbret", "Nimbret v2" or "Helio". **Never call `theme_publish`** without the owner's explicit yes in the conversation.
- `theme_bash` is rate-limited: batch reads and edits per call; separate commands with newlines or `&&` (no `;`, no `||`). On `rate_limited`, wait 60 s.
- Read the theme's `AGENTS.md` before the first edit; follow Horizon conventions (blocks, `{% doc %}`, `t:` keys in `locales/`, `| money` for every price).
- Colors: navy `#0B1026`, lime `#C6FF3D`, white `#FFFFFF`, navy elevated `#151B3A`, ink grey `#5B6178`, mist `#F3F4F8`, border `#E3E5EE`, error `#E5484D`, success text `#5E8F00`. Lime never carries white text and is never text on white.
- Type: display **Archivo** (700–900, expanded widths) from Shopify's font library via the theme's `font_picker` settings; if the library lacks the expanded width, self-host one variable woff2 in `assets/` with `font-display: swap`. Body: a readable grotesk from the Shopify library that is not Inter (first choice **Instrument Sans**). No external font CDN.
- Radius 16 px on cards; min tap target 44 px; min font 13 px; body 16 px.
- All shopper-facing copy in Colombian Spanish, sentence case, editable in the theme editor (text settings/blocks), default strings in `locales/es.default.json` (create `es` locale; set as store default language via `shopLocaleEnable`/publish if not present).
- Money: COP without decimals (`$1.299.900`). Requires the owner to switch store currency to COP (Task 0).
- **No invented installment figures.** A cuota appears only when the theme setting `tk_ref_plan_enabled` is true and the product has metafield `tesky.cuota_desde`. Otherwise cards say "Paga a cuotas"; cuota filter and "Compra por cuota" section are hidden.
- No fake urgency, no invented reviews, no "factura electrónica" seal, no claim that PayJoy/Krediya work with shipping.
- Motion only with `transform`/`opacity`, gated by `prefers-reduced-motion`.
- Legal identity for footer and policies: Tesky · persona natural · NIT 79723501 · Carrera 2 # 6-26 (verify exact address from the owner's Maps link before publishing), Facatativá, Cundinamarca.
- Every task ends with: JSON validated (`sed '/^\/\*/,/\*\//d' <file> | jq empty`), `theme_screenshot` at `mobile` (and `desktop` for layout tasks) reviewed section by section, then `theme_commit`. Mirror a short note of what changed in `docs/build-log.md` in git and commit.

## Review Focus

1. Product without `tesky.cuota_desde` or with reference plan off → card and product page show "Paga a cuotas", never `$0/mes` or `NaN` (Task 5, 6).
2. Very long product title (e.g. "Samsung Galaxy A56 5G 256 GB 12 GB RAM Awesome Graphite") on a 360 px two-column card → wraps to max 2 lines, price row stays aligned (Task 5).
3. Sold-out variant on product page → sticky bar shows "Agotado" disabled plus "Avísame", WhatsApp stays active (Task 6).
4. Cart with accessories only below the free-shipping threshold → progress bar shows remaining amount; with a phone in cart → shows "Envío gratis" full (Task 7).
5. "Conoce tu cupo" form submitted without the data-consent checkbox, or with a non-numeric cédula → blocked with a Spanish inline error, nothing sent (Task 8).

---

### Task 0 (owner): store currency and language

- [ ] Owner switches store currency to **COP** and timezone to **(GMT-05:00) Bogotá** in Settings → General. If Shopify refuses because of the existing order, owner contacts Shopify Support; fallback is a new store (stop and re-plan).
- [ ] Verify: `graphql_query` `{ shop { currencyCode ianaTimezone } }` → `COP`, `America/Bogota`.

Only the sample products in Task 3 (and the screenshots that need them in Tasks 4–7) depend on this; all theme code can be built first.

### Task 1: Tesky theme, design system and DESIGN.md

**Files (theme):** `DESIGN.md` (create), `config/settings_data.json`, `config/settings_schema.json`, `assets/tk-base.css` (create), `layout/theme.liquid`, `locales/es.default.json`

**Produces:** theme id of "Tesky" recorded in `docs/build-log.md`; CSS tokens `--tk-navy --tk-navy-2 --tk-lime --tk-ink --tk-mist --tk-border --tk-error --tk-success --tk-radius`; utility classes `.tk-cut` (diagonal corner clip echoing the logo "k"), `.tk-badge-cuota`, `.tk-btn-lime`; global settings `tk_whatsapp_number` (text), `tk_ref_plan_enabled` (checkbox, default false), `tk_ref_plan_label` (text), `tk_free_shipping_threshold` (number, COP), `tk_legal_name`, `tk_legal_nit`, `tk_legal_address` (text).

- [ ] `graphql_mutation` `themeDuplicate` on `gid://shopify/OnlineStoreTheme/168156266725` with name "Tesky"; record the new id.
- [ ] Read `AGENTS.md`, `config/settings_schema.json`, `config/settings_data.json`, `layout/theme.liquid`.
- [ ] Upload the five logo PNGs from `brand/` to store Files (`upload_file`); set logo (white-on-transparent wordmark for navy header) and favicon (app icon) through settings.
- [ ] Write `DESIGN.md` in the required shape (brand overview, thesis, colors, typography, spacing, components, dos/don'ts, motion) from spec §6. Thesis: "El corte de la k: tecnología seria, pagada a tu ritmo".
- [ ] Set color schemes in `settings_data.json`: scheme "Marca" (navy bg, white text, lime primary button with navy label), scheme "Tienda" (white bg, navy text, navy primary button), scheme "Niebla" (mist bg). Set fonts, radius 16, button style.
- [ ] Add the `tk_*` global settings under a new settings group "Tesky"; add `assets/tk-base.css` with tokens/utilities and load it per the theme's stylesheet convention.
- [ ] Verify: screenshot `/` mobile + desktop shows navy/lime system and Archivo headings; contrast of lime button label ≥ 4.5:1; commit "Sistema visual Tesky".

### Task 2: Header, announcement bar, footer, mobile bottom nav, WhatsApp

**Files:** `sections/header-group.json`, `sections/footer-group.json`, `sections/tk-bottom-nav.liquid` (create), `snippets/tk-whatsapp-link.liquid` (create), `assets/tk-bottom-nav.css` (create), locales.

**Interfaces:**
- Produces: `{% render 'tk-whatsapp-link', message: string, class: string %}` → `<a href="https://wa.me/<tk_whatsapp_number>?text=<urlencoded message>">`; renders nothing if the number setting is blank.
- Store data: menus `main-menu` (Celulares, Accesorios, Audio, Relojes, Tecnología, Ofertas, Crédito, Nuestra tienda) and `footer` via `menuCreate`/`menuUpdate`.

- [ ] Announcement bar with three rotating editable messages: "Envío gratis en todos los celulares", "Paga a cuotas, solo con tu cédula", "12 años en Facatativá".
- [ ] Bottom nav (mobile only, fixed, safe-area padding): Inicio · Categorías · Crédito · Carrito (with count) · WhatsApp. Hidden on product template (replaced by Task 7's bar) and on cart/checkout. Each item a section block with link + icon settings.
- [ ] Footer: legal name, NIT, address from settings; policy links; SIC link (`https://www.sic.gov.co`); IMEI check link (`https://www.imeicolombia.com.co`); payment icons.
- [ ] Verify: mobile screenshot shows nav not covering content (body bottom padding), 5 targets ≥ 44 px; blank WhatsApp number → no WhatsApp item; commit.

### Task 3: Store data — catalogue structure and metafields

**Interfaces — Produces (product metafields, namespace `tesky`, storefront-visible):**
`cuota_desde` (number_integer, COP/month) · `memoria` (single_line_text) · `ram` · `pantalla` · `bateria` · `camara` · `red` (single_line_text: "4G"/"5G") · `en_la_caja` (list.single_line_text) · `garantia_meses` (number_integer) · `accesorios` (list.product_reference).
Collections (handles): `celulares`, `accesorios`, `audio`, `relojes`, `tecnologia`, `ofertas`, `mas-vendidos`, plus smart collections by vendor `samsung`, `xiaomi`, `motorola`, `tecno`, `honor`.

- [ ] Create metafield definitions (`metafieldDefinitionCreate`) and collections (`collectionCreate`, smart rules by `product_type`/`vendor`).
- [ ] Archive (not delete) the Nimbret pillow product — **only after the owner confirms** (spec §13.9); until then leave it and exclude it via collections.
- [ ] After Task 0: create 8 phones + 6 accessories as **sample products clearly tagged `muestra`** using real current models and official press images uploaded to Files, prices placeholder until the owner sends his list. No `cuota_desde` values (reference plan is off).
- [ ] Verify: `{ collections(first:20){nodes{handle productsCount{count}}} }` lists all handles.

### Task 4: Home page

**Files:** `templates/index.json`; new sections `sections/tk-hero.liquid`, `tk-trust-strip.liquid`, `tk-budget-picker.liquid`, `tk-pay-methods.liquid`, `tk-local-store.liquid`, `tk-compare.liquid`, `tk-club.liquid`; reuse Horizon `product-list`, `collection-links`, FAQ accordion blocks.

- [ ] Order per spec §7.1 (1–13). Hero: full-bleed navy, diagonal lime cut, headline "Tu celular nuevo, a cuotas y con envío gratis", featured product picker, buttons "Ver celulares" → `/collections/celulares`, "Conoce tu cupo" → `/pages/credito#cupo`.
- [ ] `tk-budget-picker` renders only when `settings.tk_ref_plan_enabled`.
- [ ] `tk-pay-methods`: one block per method (name, one-line text, mode badge "Al pagar" / "Con asesor"), seeded: Addi, Sistecrédito, Sumas (Al pagar — each block has a "visible" checkbox, default off until active), PayJoy, Krediya (Con asesor), Contraentrega, PSE y tarjetas.
- [ ] `tk-local-store`: image picker (seed with the storefront photo only if the owner supplies a clean one), "12 años en Facatativá", address, hours text, map link button to `https://maps.app.goo.gl/tK3m5J7Usx9P9J7u8`, WhatsApp button.
- [ ] Reviews section present but hidden (no reviews yet).
- [ ] Verify: mobile screenshot — first viewport communicates phones + cuotas + envío gratis + CTA; run the "reskin self-check" from the design reference; commit.

### Task 5: Collection page and product card

**Files:** `templates/collection.json`, Horizon product-card blocks, `snippets/tk-cuota.liquid` (create), `blocks/tk-card-cuota.liquid` (create).

**Interfaces — Produces:** `{% render 'tk-cuota', product: product, size: 'card'|'pdp' %}` → if `settings.tk_ref_plan_enabled` and `product.metafields.tesky.cuota_desde` is a positive integer: "Desde {{ value | money_without_trailing_zeros }}/mes"; else the string `t: tesky.pay_in_installments` ("Paga a cuotas").

- [ ] Two-column mobile grid; card = image, vendor, title (2-line clamp), `tk-cuota`, cash price, "Envío gratis" tag for `product_type == 'Celular'`.
- [ ] Filters via Shopify Search & Discovery fields (vendor, price, `tesky.memoria`, `tesky.ram`, `tesky.red`); sort default best-selling.
- [ ] Verify Review Focus 1 and 2 with a sample product lacking the metafield and one with a long title; mobile screenshot of `/collections/celulares`; commit.

### Task 6: Product page

**Files:** `templates/product.json`; new blocks `blocks/tk-price-box.liquid`, `tk-cuota-calculator.liquid`, `tk-delivery-estimate.liquid`, `tk-promise.liquid`, `tk-complete-it.liquid`, `tk-specs.liquid`; `sections/tk-sticky-buy.liquid`; `assets/tk-calculator.js`.

**Interfaces:**
- `tk-cuota-calculator` block: plans are section-level blocks `{ entidad: text, plazos: text "3,6,12", tasa_mensual: number %, cuota_inicial_pct: number, activa: checkbox }`. JS: `cuota(precio, inicialPct, tasaMensual, n) = P·i / (1 − (1+i)^−n)` with `P = precio·(1−inicialPct/100)`; `i = 0` → `P/n`. Rounded up to the nearest $100. Renders nothing if no plan is `activa`; always shows the legend "Valor aproximado. Sujeto a aprobación y a la tasa de la entidad."
- `tk-complete-it`: lists `product.metafields.tesky.accesorios.value`; checkboxes add the selected variants together with the phone in one `/cart/add.js` call.
- `tk-sticky-buy`: fixed bottom bar with `tk-cuota` (or price), lime "Comprar" (submits the product form), WhatsApp icon with message "Hola, me interesa el {{ product.title }}".

- [ ] Layout order per spec §7.3. Delivery estimate block: text settings per zone (Bogotá y Sabana / principales / resto) and "Recoge hoy en Faca"; no computed dates until carriers are chosen.
- [ ] Promise list seeded with: nuevo y sellado · IMEI registrado y homologado · garantía · envío asegurado (no "factura electrónica").
- [ ] Unit-check the formula in the sandbox with node if available, else by hand in the build log: `cuota(1200000, 0, 0, 12) = 100000`; `cuota(1000000, 20, 2, 10)` → `89100` (P=800000, i=0.02 → 89061.2 → 89100).
- [ ] Verify Review Focus 3 (sold-out variant) and 1; mobile screenshot of a sample product; commit.

### Task 7: Cart drawer and upsell

**Files:** `sections/cart-drawer-section.liquid` / Horizon cart blocks, `blocks/tk-shipping-progress.liquid`, `blocks/tk-cart-upsell.liquid`.

- [ ] Progress: if any line item has `product_type == 'Celular'` → full bar "Tu envío es gratis"; else remaining = `tk_free_shipping_threshold − cart.total_price` ("Te faltan $X para envío gratis"); threshold 0/blank → block hidden.
- [ ] Upsell "Protege tu equipo": union of `tesky.accesorios` of phones in cart, minus items already in cart, max 3, one-tap add.
- [ ] Buttons: checkout + "Finalizar por WhatsApp" (message lists items and total).
- [ ] Verify Review Focus 4 both ways; commit.

### Task 8: Trust pages and credit page

**Store data:** pages `credito`, `nuestra-tienda`, `preguntas-frecuentes`, `rastrea-tu-pedido`, `contacto` (replace English "Contact", "Customer stories" → unpublish after owner's OK).
**Files:** `templates/page.credito.json`, `page.nuestra-tienda.json`, `page.faq.json`; `sections/tk-credit-steps.liquid`, `sections/tk-cupo-form.liquid`.

- [ ] Credit page: per-entity cards (3 steps, requirements, mode), headline "Si una no te aprueba, otra sí puede", anchor `#cupo`.
- [ ] `tk-cupo-form`: Shopify `{% form 'contact' %}` with fields nombre, cédula (`inputmode=numeric`, pattern `[0-9]{6,10}`), celular, ciudad, equipo de interés, cuota inicial disponible, required consent checkbox linking to the privacy policy; hidden tag field "solicitud-credito"; success state "Recibimos tu solicitud. Te escribimos por WhatsApp en horario de atención."
- [ ] Verify Review Focus 5; submit one test entry and confirm it arrives at the store email; commit.

### Task 9: Policies (Spanish, Colombian law)

- [ ] Draft and set with `shopPolicyUpdate`: Reembolsos/Devoluciones (incl. retracto 5 días hábiles, art. 47 Ley 1480; reversión del pago, art. 51), Privacidad (Ley 1581 de 2012; responsable: Tesky, NIT 79723501), Términos (incl. financiación por terceros: PayJoy, Krediya y demás entidades deciden la aprobación y sus tasas), Envíos (zonas y tiempos as placeholders marked "por confirmar" until carriers are chosen), Contacto/Aviso legal. Add a separate page `garantia` (garantía legal, cómo tramitarla en el local o por envío).
- [ ] These overwrite six existing English policies → **list them to the owner and get his yes before writing** (bulk overwrite rule).
- [ ] Each draft starts in the build log with the note that it needs review by a lawyer/accountant.

### Task 10: Demand — email, reviews, bundles, tracking, SEO

- [ ] Draft the six email flows of spec §10 as copy in `docs/emails/*.md` (subject, preview, body, timing). Building them inside Shopify Email/Flow is done in the admin: give the owner the exact admin pages (read the connector's `admin-pages` skill).
- [ ] Owner installs Shopify Bundles and Judge.me (free plans) → then add review stars block to card/PDP and create one sample combo.
- [ ] SEO: title/description templates per product type, `LocalBusiness` JSON-LD in `tk-local-store`, redirects from old Nimbret URLs (`urlRedirectCreate`), `es` meta language.
- [ ] Tracking (GA4, Meta, TikTok) only when the owner has the accounts; list as launch checklist.

### Task 11: Demo hand-off and launch checklist

- [ ] Full pass at 390 px and 1440 px on `/`, `/collections/celulares`, a product, cart, `/pages/credito`, `/pages/nuestra-tienda`, 404. Run the polish pass from the design reference; fix findings.
- [ ] Give the owner the theme preview link (admin → Online Store → Themes → Tesky → Preview) to show his father. Do not publish.
- [ ] Write `docs/lanzamiento.md`: remaining owner items from spec §13 with status.
