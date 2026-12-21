# Neelkesar: setup guide

Follow this in order. Steps marked **(you)** need your own Shopify login.

## 0. Before you start (you)

1. Name check: on 21 Dec 2026, "Kesar Loom" and "Saanjh Weaves" were too close to real brands, so the store is **Neelkesar** ("neel" is indigo, "kesar" is saffron: the brand colours). A web search found no brand by that name. Search "neelkesar" on Instagram once more before you go live. Backups if needed: **Satluj Loom** or **Pind Loom**.
2. Make a free Shopify Partner account.
3. In the Dev Dashboard: **Stores → Create store → Dev**. Name it `neelkesar-demo`. The myshopify.com address can't be changed later.
4. Set a simple store password (Online Store → Preferences). You'll share it with clients.

## 1. Theme: Horizon

Horizon is Shopify's free block-based theme family (launched May 2025). It's what most new stores start on in 2026, so it's what clients will expect.

1. Online Store → Themes → **Theme library → Horizon → Add**. The default Horizon look is the best fit for this brand; Shopify also offers styled Horizon presets in the theme store, and any of them works with these files.
2. Publish it.

### Theme settings (Theme editor → gear icon)

Set these **before** any custom code, so every screenshot looks finished.

**Colours.** Make 4 colour schemes:

| Scheme | Background | Text | Button | Button text | Use for |
|---|---|---|---|---|---|
| 1 Base | `#FAF6EF` off-white | `#222222` | `#2F3A6B` indigo | `#FAF6EF` | Most of the site |
| 2 Indigo | `#2F3A6B` | `#FAF6EF` | `#D9962B` saffron | `#222222` | Footer, announcement bar, promise row |
| 3 Saffron | `#F6E3C2` pale saffron | `#222222` | `#2F3A6B` | `#FAF6EF` | Meet the weaver, newsletter |
| 4 Image overlay | transparent | `#FFFFFF` | `#FAF6EF` | `#2F3A6B` | Hero text on photos |

Sale price and badges: saffron `#D9962B`.

**Typography.** Headings: a warm serif such as **Fraunces** or **Cormorant**. Body: **Inter** or **Work Sans**. Heading scale a touch bigger than default. Turn on uppercase for small buttons and labels if offered.

**Layout.** Page width 1200 to 1400 px. Rounded corners small (4 to 6 px) on buttons, cards and inputs: it feels handmade, not techy.

**Product cards.** Image ratio **portrait (4:5)**, show second image on hover, show colour swatches on cards, show vendor off.

**Cart.** Cart type **drawer**. Turn on cart notes.

**Logo.** In Canva: "Neelkesar" in your heading font, indigo, with a small loom or thread mark in saffron. Export a transparent PNG at 600 px wide plus a square favicon at 512 px.

**Footer line.** Add this text in the footer: *Demo store built by Charu, not a real shop.*

## 2. Add the custom code

You need Node 20 or newer and Shopify CLI. Your Mac has Node 18 right now:

```bash
nvm install 22 && nvm use 22
```

```bash
npm install -g @shopify/cli
```

```bash
mkdir ~/Documents/Projects/neelkesar/horizon && cd ~/Documents/Projects/neelkesar/horizon && shopify theme pull --store neelkesar-demo
```

Then copy the files from `theme/` in this folder into the matching folders of the pulled theme:

| File | Goes to |
|---|---|
| `theme/sections/meet-the-weaver.liquid` | `sections/` |
| `theme/sections/whatsapp-button.liquid` | `sections/` |
| `theme/blocks/size-guide.liquid` | `blocks/` |
| `theme/blocks/sticky-add-to-cart.liquid` | `blocks/` |
| `theme/snippets/free-shipping-bar.liquid` | `snippets/` |
| `theme/assets/nk-free-shipping-bar.css` and `.js` | `assets/` |

Two small edits in Horizon's own files:

1. **`config/settings_schema.json`**: this file is a JSON list of setting groups. Paste the object from `theme/config/settings_schema.add.json` as a new item before the last `]`, with a comma after the item before it. This adds **Free shipping bar** to Theme settings.
2. **The cart drawer and cart page**: open `snippets/cart-drawer.liquid` (in some Horizon versions the drawer's contents are in `snippets/cart-products.liquid` or `sections/main-cart.liquid`; search for `cart.items`). Just above where the items are listed, add:

   ```liquid
   {% render 'free-shipping-bar' %}
   ```

   Put it outside any `{% if cart.empty? %}` check, so the bar is on the page from the start and fills up as items are added.

Preview while you work:

```bash
shopify theme dev --store neelkesar-demo
```

When it looks right:

```bash
shopify theme check
```

```bash
shopify theme push --unpublished
```

Review the unpublished copy in the admin, then publish it.

### Place the custom pieces in the theme editor

- **Home page:** Add section → **Meet the weaver**. Colour scheme 3 Saffron. Pick a weaver photo and link the Charcoal Khadi Kurta.
- **Footer group:** Add section → **WhatsApp button**. Use a placeholder number or your business number.
- **Product page:** in the product information area, Add block → **Size guide** (under the size picker) and **Sticky add to cart**. Check Horizon's own settings first: if your Horizon version already has a sticky add-to-cart option, use that one and skip this block.

## 3. Products and collections

### Metafield definitions first

Settings → Custom data → **Products → Add definition**, both with Storefronts access on:

| Name | Namespace and key | Type |
|---|---|---|
| Fabric | `custom.fabric` | Single line text |
| Care | `custom.care` | Multi-line text |

Then follow `docs/size-charts.md` for the Size chart metaobject.

### Import

Products → **Import** → `data/products.csv`. 12 products, 67 variants. Images come next (see section 5).

### Collections (automated, so they fill themselves)

| Collection | Condition |
|---|---|
| Women's kurtas | Product type is equal to `Women's Kurta` |
| Men's kurtas | Product type is equal to `Men's Kurta` |
| Dupattas and stoles | Product type is equal to `Dupatta` **or** `Stole` (any condition) |
| Home | Product type is equal to `Home` **or** `Gift Set` |
| Gifts | Product tag is equal to `Gift` |

Give each a 1-line description and a cover image.

### Menu

Main menu: Women · Men · Dupattas · Home · Gifts · Our weavers. Footer menu: Size guide · Shipping and returns · FAQ · Contact · Journal.

## 4. Pages and policies

Online Store → Pages → Add page, for each file in `content/pages/`. In the editor, click **Show HTML** (`<>`) and paste the file. Blog: Online Store → Blog posts → add `content/blog/how-to-wash-handloom-cotton.html` to a blog called **Journal**.

Policies: Settings → Policies → use Shopify's templates for refund, privacy, terms and shipping.

## 5. Images

See the README's image section. Run `npm run images` to convert and rename them, then upload under Content → Files and add them to each product.

## 6. Filters (Search & Discovery app, free)

Install **Search & Discovery** → Filters → add: **Availability**, **Price**, **Color** (variant option, shown as swatches), **Size** (variant option), **Fabric** (product metafield `custom.fabric`). Remove the default Product type and Vendor filters. Set swatch colours for each colour value:

| Colour | Hex |
|---|---|
| Indigo | `#2F3A6B` |
| Saffron | `#D9962B` |
| Ivory | `#F3EBDD` |
| Off-white | `#FAF6EF` |
| Rust | `#A4502B` |
| Olive | `#6B6B3A` |
| Charcoal | `#36383B` |
| Rose | `#D88C9A` |
| Mint | `#B5D6C3` |

## 7. Home page layout

1. Announcement bar (scheme 2): "Free shipping over ₹2,999 · Easy 15-day returns"
2. Hero: a wide fabric or weaver photo, scheme 4. Heading "Handwoven in Punjab, made for every day", button "Shop kurtas"
3. Collection list: Women · Men · Dupattas · Home, 4 tiles
4. Featured collection: Bestsellers (make a 6th collection with tag `Bestseller`)
5. **Meet the weaver** (scheme 3)
6. Our promise icon row (scheme 2): Handwoven · Natural dyes · Easy returns
7. Lookbook grid: 3 to 4 lifestyle images
8. Newsletter

No reviews: made-up reviews on a real-looking store read as fake.

## 8. Final checks

- Settings → Payments → turn on **Bogus Gateway** (Shopify's test gateway) and place 1 test order.
- Open every page on your phone.
- Run PageSpeed Insights on mobile and screenshot the score.
- Take the screenshots and record the walkthrough (see the README).
