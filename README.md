# Kesar Loom: a Shopify demo store

A demo Shopify store for **Kesar Loom**, a fictional handloom brand from Ludhiana selling kurtas, dupattas and home textiles. It's built on Shopify's free **Horizon** theme, with custom Liquid sections and blocks that store owners can edit themselves in the theme editor.

> Demo build for my portfolio. Kesar Loom is not a real shop.

## Custom code

| File | What it does |
|---|---|
| [`theme/sections/meet-the-weaver.liquid`](theme/sections/meet-the-weaver.liquid) | A story section: weaver photo, name, village, quote, short story and a linked product card. Every part is editable in the theme editor, with photo left or right, colour scheme and padding settings. |
| [`theme/blocks/size-guide.liquid`](theme/blocks/size-guide.liquid) | A "Size guide" link by the size picker that opens a slide-out drawer with a **cm / inches** switch. Charts are metaobjects, so each collection (or product) gets its own chart. Uses a native `<dialog>`: keyboard, focus and Escape work. |
| [`theme/snippets/free-shipping-bar.liquid`](theme/snippets/free-shipping-bar.liquid) | "You're ₹650 away from free shipping", with an animated bar that fills as items are added. Threshold and text are set in Theme settings. Updates on any cart change, from the theme or an app. |
| [`theme/blocks/sticky-add-to-cart.liquid`](theme/blocks/sticky-add-to-cart.liquid) | On phones, an add-to-cart bar slides up once the main button scrolls away. It presses the theme's own button, so the chosen variant and cart drawer just work. |
| [`theme/sections/whatsapp-button.liquid`](theme/sections/whatsapp-button.liquid) | A floating WhatsApp chat button with a ready-made message. On product pages it adds the product name and link. |

All of it respects `prefers-reduced-motion`, uses scoped CSS, and loads no apps or libraries.

## What's in this folder

```
theme/        Custom sections, blocks, snippet, assets and a settings fragment to copy into Horizon
data/         products.csv (12 products, 67 variants) and the script that builds it
content/      Page copy (Our weavers, Size guide, FAQ, Shipping and returns, Contact) and a Journal post
docs/         setup-guide.md (start here) and size-charts.md
scripts/      convert-images.mjs: photos → 4:5 WebP under 200 KB, named after product handles
images/       raw/<product-handle>/ folders for your photos, and image-credits.txt
```

**To build the store, follow [`docs/setup-guide.md`](docs/setup-guide.md).**

## Product images

Use only free libraries whose licence allows use in a store:

- [Burst](https://shopify.com/stock-photos/), Shopify's free photo library. Read its Free Photo Terms once.
- [Pexels](https://help.pexels.com/hc/en-us/articles/360042332714-What-are-the-rules-for-using-Pexels-photos-or-videos). Don't imply the people shown endorse the brand.

Search for "handloom", "khadi", "kurta", "Indian textile", "ikat", "cushion" and "weaver". Prefer flat-lays and fabric close-ups: they match each other better than model shots from different photographers. Skip any image with a visible logo or label. Never take photos from Google Images, Instagram or other stores.

1. Put about 3 photos per product in `images/raw/<product-handle>/`. The first, by file name, becomes the main image. Hero, lookbook and weaver photos go in `images/raw/_site/`.
2. Run:

   ```bash
   npm install
   ```

   ```bash
   npm run images
   ```

3. Upload `images/out/` in Shopify under Content → Files, and add each to its product.
4. Log every image in `images/image-credits.txt`.

To change products or prices, edit `data/build_products.py` and run `npm run products`.

## Portfolio entry

**Kesar Loom: Shopify store for a handloom clothing brand (demo build)**

A demo Shopify store I designed and built end to end. Kesar Loom is a fictional handloom brand selling kurtas, dupattas and home textiles.

- Horizon theme customised to the brand: colours, fonts, header, footer and mobile menu
- Custom Liquid sections I coded: a Meet the weaver story section, a size guide drawer, a free-shipping progress bar in the cart, a sticky mobile add-to-cart bar and a WhatsApp chat button
- 12 products with size and colour variants, set up by CSV import
- Collection filters for fabric, colour, size and price, with colour swatches
- Checkout tested with Shopify's test payment gateway, mobile PageSpeed score of [your score]

Store: [link], password: [password]. 90-second walkthrough: [video link]. Code: [GitHub link].

**One line for each bid:** "Here's a demo store I built on Shopify's Horizon theme with my own custom sections: [link] (password: [password]). A 90-second walkthrough is here: [video link]."

### Screenshots to take

1. Home page, full length, on desktop
2. Home page on your phone
3. A collection with the filters open
4. A product page with the size guide drawer open
5. The Meet the weaver section
6. The cart drawer with the free-shipping bar part-filled
7. The theme editor showing your section's settings
8. Your PageSpeed Insights mobile score
9. The test order confirmation

**Walkthrough video:** record your phone screen for 60 to 90 seconds: home, a collection with filters, a product with the size guide, add to cart, then the theme editor. Upload it unlisted on YouTube so clients can watch without a password.
