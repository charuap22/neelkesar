# Neelkesar: a Shopify demo store

A demo Shopify store for **Neelkesar**, a fictional handloom brand from Ludhiana selling home textiles: bedcovers, khes, durries, cushions, table linen and towels. It runs on Shopify's free **Atelier** theme, with custom Liquid sections and blocks that store owners can edit themselves in the theme editor.

> Demo build for my portfolio. Neelkesar is not a real shop.

**Store:** [neelkesar-demo.myshopify.com](https://neelkesar-demo.myshopify.com) (password on request) · **Screenshots:** [`portfolio/`](portfolio/)

![Neelkesar home page](portfolio/desktop/01-home-hero.jpg)

## Custom code

| File | What it does |
|---|---|
| [`theme/sections/meet-the-weaver.liquid`](theme/sections/meet-the-weaver.liquid) | A story section: weaver photo, name, village, quote, short story and a linked product card. Every part is editable in the theme editor, with photo left or right, background and text colours, and padding. |
| [`theme/blocks/size-guide.liquid`](theme/blocks/size-guide.liquid) | A "Dimensions & care" link by the size picker that opens a slide-out drawer with a **cm / inches** switch. Charts are metaobjects, so each collection (or product) gets its own chart: bedding sizes for Bedroom, cushion, throw and rug sizes for Living. Uses a native `<dialog>`: keyboard, focus and Escape work. |
| [`theme/snippets/free-shipping-bar.liquid`](theme/snippets/free-shipping-bar.liquid) | "You're ₹650 away from free shipping", with an animated bar that fills as items are added. Shown in the cart drawer and on the cart page. Threshold and text are set in Theme settings. Updates on any cart change, from the theme or an app. |
| [`theme/sections/whatsapp-button.liquid`](theme/sections/whatsapp-button.liquid) | A floating WhatsApp chat button with a ready-made message. On product pages it adds the product name and link. |
| [`theme/blocks/page-content.liquid`](theme/blocks/page-content.liquid) | Page body with smaller sub-headings and a readable line length, used on the FAQ, Dimensions & care and other content pages. |
| [`scripts/build_atelier_home.py`](scripts/build_atelier_home.py) | Dresses Atelier from code: colour palette, announcement bar, footer, the home page sections and the product page link. Rerunnable, so the whole look can be rebuilt or tweaked in one place. |

All of it respects `prefers-reduced-motion`, uses scoped CSS, and loads no apps or libraries.

[`theme/blocks/sticky-add-to-cart.liquid`](theme/blocks/sticky-add-to-cart.liquid) is a mobile add-to-cart bar from the earlier Horizon build. It isn't on the Atelier theme.

## What's in this folder

```
theme/        Custom sections, blocks, snippets and assets, plus the Atelier settings, home page,
              product page, header and footer that build_atelier_home.py writes
data/         home-products.csv (11 home textiles, 25 variants) and build_home_products.py that makes it;
              products.csv is the earlier clothing range, now archived in the store
content/      Page copy (Our weavers, Dimensions & care, FAQ, Shipping and returns, Contact) and a Journal post
docs/         setup-guide.md and size-charts.md, written for the first Horizon build
scripts/      build_atelier_home.py (theme setup) and convert-images.mjs (photos → 4:5 WebP)
images/       image-credits.txt (every photo, with its photographer) and raw/ folders for your own photos
portfolio/    Desktop and phone screenshots of the live store
```

### Rebuilding the theme

The theme is Shopify's free **Atelier**. With the Shopify CLI logged in to the store, pull it into `atelier/` (kept out of git), then dress and push it:

```bash
shopify theme pull --theme <theme-id> --path atelier
```

```bash
python3 scripts/build_atelier_home.py
```

```bash
shopify theme push --theme <theme-id> --path atelier
```

The custom files in `theme/` go into the same folders in `atelier/`. [`docs/setup-guide.md`](docs/setup-guide.md) still covers the store setup (account, products, collections, pages), but its theme steps are for Horizon.

## Product images

Every photo is from [Pexels](https://help.pexels.com/hc/en-us/articles/360042332714-What-are-the-rules-for-using-Pexels-photos-or-videos), whose licence allows use in a store, and is credited in [`images/image-credits.txt`](images/image-credits.txt). Don't imply the people shown endorse the brand. [Burst](https://shopify.com/stock-photos/), Shopify's free library, works too.

Shopify fetches each photo straight from its Pexels address: on a product page, **Add media → link icon → paste the URL**. Photos over 25 megapixels are refused, so add `?auto=compress&cs=tinysrgb&w=2400` to the address.

Search for "handloom", "bedspread", "durrie", "cushion", "table runner", "cotton towel" and "weaver". Prefer calm rooms and fabric close-ups, and skip any image with a visible logo, label or printed text. Never take photos from Google Images, Instagram or other stores.

For your own photos, put them in `images/raw/<product-handle>/` and run `npm install`, then `npm run images`. The results in `images/out/` are 4:5 WebP files under 200 KB, named after the product.

To change products or prices, edit `data/build_home_products.py` and run `python3 data/build_home_products.py`, then import `data/home-products.csv` under Products → Import.

## Portfolio entry

**Neelkesar: Shopify store for a handloom home-textiles brand (demo build)**

A demo Shopify store I designed and built end to end. Neelkesar is a fictional handloom brand from Punjab selling bedcovers, durries, cushions, table linen and towels.

- Atelier theme customised to the brand: indigo and saffron palette, announcement bar, header, footer and newsletter signup
- Home page built from editable sections: full-screen hero, shop-by-room list, featured product, Meet the weaver story and a gifting band
- Custom Liquid I coded: a Meet the weaver story section, a "Dimensions & care" drawer with a cm / inches switch, a free-shipping progress bar in the cart and a WhatsApp chat button
- Dimension charts as metaobjects, so each collection shows its own chart
- 13 products in Living, Bedroom, Dining, Bath and Gifts collections, set up by CSV import
- Prices in whole rupees (₹2,950) and copy written for Indian shoppers

Store: [neelkesar-demo.myshopify.com](https://neelkesar-demo.myshopify.com) (password on request). Code: [github.com/charuap22/neelkesar](https://github.com/charuap22/neelkesar).

**One line for each bid:** "Here's a demo store I built on Shopify's Atelier theme with my own custom sections: https://neelkesar-demo.myshopify.com (password: ask me). Code and screenshots: https://github.com/charuap22/neelkesar"

### Screenshots

| Desktop | Phone |
|---|---|
| ![Meet the weaver section](portfolio/desktop/05-home-meet-the-weaver.jpg) | ![Home page on a phone](portfolio/mobile/01-home-hero.jpg) |
| ![Product page](portfolio/desktop/09-product-bedcover.jpg) | ![Products on a phone](portfolio/mobile/03-home-living-picks.jpg) |

All 14 shots (9 desktop, 5 phone) are in [`portfolio/`](portfolio/).
