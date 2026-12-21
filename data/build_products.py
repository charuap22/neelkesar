"""Builds products.csv, the Shopify product import file for the Kesar Loom demo.

Run: python3 data/build_products.py
Prices are made up for the demo. Edit PRODUCTS below and run again.
"""

import csv
from pathlib import Path

WOMEN_SIZES = ["XS", "S", "M", "L", "XL", "XXL"]
MEN_SIZES = ["S", "M", "L", "XL", "XXL"]

CARE_COTTON = "Hand wash cold or gentle machine wash, inside out. Dry in shade. Iron warm."
CARE_DELICATE = "Dry clean the first time, then hand wash cold. Dry flat in shade. Iron low on the reverse."

PRODUCTS = [
    {
        "handle": "indigo-dabu-straight-kurta",
        "title": "Indigo Dabu Straight Kurta",
        "type": "Women's Kurta",
        "fabric": "Cotton",
        "tags": ["Women", "Kurta", "Dabu print", "Handloom", "Natural dye", "Bestseller"],
        "sizes": WOMEN_SIZES,
        "colours": ["Indigo"],
        "price": 2450,
        "grams": 300,
        "description": (
            "A straight kurta in soft handloom cotton, block-printed by hand with dabu, a mud-resist "
            "technique, then dipped in natural indigo. The print is a little different on every piece. "
            "Three-quarter sleeves, side slits and a round neck with a short placket. Easy to wear to "
            "work, easier still on a slow Sunday."
        ),
        "care": CARE_COTTON,
    },
    {
        "handle": "saffron-khadi-a-line-kurta",
        "title": "Saffron Khadi A-line Kurta",
        "type": "Women's Kurta",
        "fabric": "Khadi",
        "tags": ["Women", "Kurta", "Khadi", "Handloom", "Bestseller"],
        "sizes": WOMEN_SIZES,
        "colours": ["Saffron", "Ivory"],
        "price": 2150,
        "grams": 320,
        "description": (
            "Hand-spun, handwoven khadi cut into a flared A-line that moves as you walk. The slub in "
            "the weave is the mark of the spinning wheel, not a flaw. Breathes in summer and layers "
            "well in winter. Mandarin collar, wooden buttons and two side pockets, because a kurta "
            "should have pockets."
        ),
        "care": CARE_COTTON,
    },
    {
        "handle": "ivory-chanderi-kurta-zari-border",
        "title": "Ivory Chanderi Kurta with Zari Border",
        "type": "Women's Kurta",
        "fabric": "Chanderi",
        "tags": ["Women", "Kurta", "Chanderi", "Handloom", "Festive", "Gift"],
        "sizes": WOMEN_SIZES,
        "colours": ["Ivory"],
        "price": 3200,
        "grams": 260,
        "description": (
            "Light, sheer Chanderi woven with a fine gold zari border at the hem and sleeves. Comes "
            "with a soft cotton lining so it sits well and isn't see-through. Made for festive "
            "evenings and family functions, light enough to wear all day. Pairs with our Kota Doria "
            "dupatta in saffron."
        ),
        "care": CARE_DELICATE,
    },
    {
        "handle": "rust-mangalgiri-cotton-kurta",
        "title": "Rust Mangalgiri Cotton Kurta",
        "type": "Women's Kurta",
        "fabric": "Mangalgiri cotton",
        "tags": ["Women", "Kurta", "Mangalgiri", "Handloom"],
        "sizes": WOMEN_SIZES,
        "colours": ["Rust", "Indigo", "Olive"],
        "price": 1950,
        "grams": 300,
        "description": (
            "Crisp Mangalgiri cotton with its signature woven nizam border, in a relaxed straight "
            "cut. The fabric softens with every wash and keeps its shape. Full sleeves you can roll "
            "up, a V-neck and side slits. Our most everyday kurta, in three colours that go with "
            "almost everything."
        ),
        "care": CARE_COTTON,
    },
    {
        "handle": "charcoal-khadi-kurta",
        "title": "Charcoal Khadi Kurta",
        "type": "Men's Kurta",
        "fabric": "Khadi",
        "tags": ["Men", "Kurta", "Khadi", "Handloom", "Bestseller"],
        "sizes": MEN_SIZES,
        "colours": ["Charcoal"],
        "price": 2300,
        "grams": 380,
        "description": (
            "A classic men's kurta in handwoven charcoal khadi, with a band collar, a half placket "
            "and horn-look buttons. Mid-thigh length, so it works over jeans as well as pyjamas. "
            "The texture of hand-spun yarn gives it depth that mill cotton can't match. Gets softer "
            "and better with age."
        ),
        "care": CARE_COTTON,
    },
    {
        "handle": "off-white-jamdani-short-kurta",
        "title": "Off-white Jamdani Short Kurta",
        "type": "Men's Kurta",
        "fabric": "Jamdani cotton",
        "tags": ["Men", "Kurta", "Jamdani", "Handloom", "Festive"],
        "sizes": MEN_SIZES,
        "colours": ["Off-white"],
        "price": 2650,
        "grams": 330,
        "description": (
            "A short kurta in off-white cotton with small jamdani motifs woven into the cloth on the "
            "loom, thread by thread, not printed. Hip length with a straight hem and a mandarin "
            "collar. Smart enough for a wedding lunch, relaxed enough for a weekend. Wear it with "
            "trousers or straight over chinos."
        ),
        "care": CARE_DELICATE,
    },
    {
        "handle": "phulkari-style-cotton-dupatta",
        "title": "Phulkari-style Cotton Dupatta",
        "type": "Dupatta",
        "fabric": "Cotton",
        "tags": ["Women", "Dupatta", "Phulkari", "Embroidered", "Gift", "Bestseller"],
        "sizes": None,
        "colours": ["Saffron", "Indigo", "Rose"],
        "price": 1450,
        "grams": 220,
        "description": (
            "A soft cotton dupatta with Phulkari-style floral embroidery along both ends, the "
            "flower-work Punjab is known for. Each one is stitched by hand over several days. "
            "Lightweight and 2.3 metres long, so it drapes well over a plain kurta and turns it "
            "into an outfit."
        ),
        "care": "Hand wash cold, separately. Dry in shade. Iron on the reverse, avoiding the embroidery.",
    },
    {
        "handle": "indigo-ikat-stole",
        "title": "Indigo Ikat Stole",
        "type": "Stole",
        "fabric": "Ikat cotton",
        "tags": ["Unisex", "Stole", "Ikat", "Handloom", "Natural dye", "Gift"],
        "sizes": None,
        "colours": ["Indigo"],
        "price": 1250,
        "grams": 150,
        "description": (
            "A cotton stole in double ikat, where the yarn is tie-dyed before weaving so the pattern "
            "appears as the cloth is made. Its soft, blurred edges are the sign of the real thing. "
            "Dyed with natural indigo. Wear it as a scarf, over the shoulders, or as a light wrap on "
            "summer evenings."
        ),
        "care": CARE_COTTON,
    },
    {
        "handle": "kota-doria-dupatta",
        "title": "Kota Doria Dupatta",
        "type": "Dupatta",
        "fabric": "Kota Doria",
        "tags": ["Women", "Dupatta", "Kota Doria", "Handloom"],
        "sizes": None,
        "colours": ["Ivory", "Saffron", "Mint", "Rose"],
        "price": 1350,
        "grams": 120,
        "description": (
            "Airy Kota Doria, woven in the small square checks, called khats, that make it almost "
            "weightless. A fine tissue border finishes both ends. Light enough for the hottest days "
            "and sheer enough to layer. Four soft colours that pair with almost any kurta in the "
            "collection."
        ),
        "care": CARE_DELICATE,
    },
    {
        "handle": "ikat-cushion-covers-set-of-2",
        "title": "Ikat Cushion Covers, set of 2",
        "type": "Home",
        "fabric": "Ikat cotton",
        "tags": ["Home", "Cushion", "Ikat", "Handloom", "Gift"],
        "option_name": "Size",
        "option_values": [("16 x 16 inch", 1100), ("18 x 18 inch", 1250)],
        "colours": None,
        "grams": 350,
        "description": (
            "Two cushion covers in heavy handloom ikat, in indigo and saffron. Hidden zip, piped "
            "edges, and the same pattern on both sides. Inserts not included. They're the easiest "
            "way to bring handloom into a room: one set changes a sofa."
        ),
        "care": "Machine wash cold, inside out, zip closed. Dry in shade. Iron warm on the reverse.",
    },
    {
        "handle": "handwoven-table-runner",
        "title": "Handwoven Table Runner",
        "type": "Home",
        "fabric": "Cotton",
        "tags": ["Home", "Table", "Handloom", "Gift"],
        "option_name": "Length",
        "option_values": [("150 cm (4 to 6 seats)", 950), ("180 cm (6 to 8 seats)", 1150)],
        "colours": None,
        "grams": 280,
        "description": (
            "A cotton table runner, 35 cm wide, woven with saffron and indigo stripes and finished "
            "with hand-knotted tassels. Thick enough to protect the table, soft enough to fold away. "
            "Made for everyday meals and dressed-up dinners alike. Comes in two lengths."
        ),
        "care": "Machine wash cold. Dry in shade. Iron warm. Comb the tassels straight while damp.",
    },
    {
        "handle": "gift-set-dupatta-cushion-pair",
        "title": "Gift Set: Dupatta and Cushion Pair",
        "type": "Gift Set",
        "fabric": "Cotton",
        "tags": ["Gift", "Gift set", "Home", "Dupatta", "Bundle"],
        "option_name": "Colour pair",
        "option_values": [("Saffron and Indigo", 2199), ("Ivory and Rust", 2199), ("Rose and Charcoal", 2199)],
        "compare_at": 2550,
        "colours": None,
        "grams": 600,
        "description": (
            "Our Phulkari-style dupatta with a matching set of two ikat cushion covers, packed in a "
            "cloth gift bag with a handwritten card. Save ₹351 against buying them separately. A "
            "thoughtful housewarming, wedding or Diwali gift, ready to hand over."
        ),
        "care": "See the care notes for each piece on the card inside.",
    },
]

HEADERS = [
    "Handle", "Title", "Body (HTML)", "Vendor", "Type", "Tags", "Published",
    "Option1 Name", "Option1 Value", "Option2 Name", "Option2 Value",
    "Variant SKU", "Variant Grams", "Variant Inventory Tracker", "Variant Inventory Qty",
    "Variant Inventory Policy", "Variant Fulfillment Service", "Variant Price",
    "Variant Compare At Price", "Variant Requires Shipping", "Variant Taxable",
    "Variant Weight Unit", "Image Src", "Image Position", "Image Alt Text", "Gift Card",
    "SEO Title", "SEO Description",
    "Fabric (product.metafields.custom.fabric)",
    "Care (product.metafields.custom.care)",
    "Status",
]


def body_html(p):
    return f"<p>{p['description']}</p>\n<p><strong>Fabric:</strong> {p['fabric']}</p>"


def sku(p, *parts):
    code = "".join(w[0] for w in p["handle"].split("-"))[:5].upper()
    suffix = "-".join(x.split(" ")[0].upper().replace("(", "") for x in parts if x)
    return f"KL-{code}-{suffix}" if suffix else f"KL-{code}"


def variants(p):
    """Yields (option1 name, value, option2 name, value, price, compare_at)."""
    compare = p.get("compare_at", "")
    if p.get("option_values"):
        for value, price in p["option_values"]:
            yield p["option_name"], value, "", "", price, compare
        return
    colours = p["colours"]
    sizes = p["sizes"]
    if sizes:
        for colour in colours:
            for size in sizes:
                yield "Color", colour, "Size", size, p["price"], compare
    else:
        for colour in colours:
            yield "Color", colour, "", "", p["price"], compare


def main():
    out = Path(__file__).with_name("products.csv")
    with out.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=HEADERS)
        writer.writeheader()
        for p in PRODUCTS:
            tags = list(p["tags"])
            if p.get("colours"):
                tags += [f"Colour_{c}" for c in p["colours"]]
            for i, (o1n, o1v, o2n, o2v, price, compare) in enumerate(variants(p)):
                first = i == 0
                row = {
                    "Handle": p["handle"],
                    "Option1 Name": o1n if first else "",
                    "Option1 Value": o1v,
                    "Option2 Name": o2n if first else "",
                    "Option2 Value": o2v,
                    "Variant SKU": sku(p, o1v, o2v),
                    "Variant Grams": p["grams"],
                    "Variant Inventory Tracker": "shopify",
                    "Variant Inventory Qty": 12,
                    "Variant Inventory Policy": "deny",
                    "Variant Fulfillment Service": "manual",
                    "Variant Price": f"{price:.2f}",
                    "Variant Compare At Price": f"{compare:.2f}" if compare else "",
                    "Variant Requires Shipping": "TRUE",
                    "Variant Taxable": "TRUE",
                    "Variant Weight Unit": "g",
                }
                if first:
                    row.update({
                        "Title": p["title"],
                        "Body (HTML)": body_html(p),
                        "Vendor": "Kesar Loom",
                        "Type": p["type"],
                        "Tags": ", ".join(tags),
                        "Published": "TRUE",
                        "Gift Card": "FALSE",
                        "SEO Title": f"{p['title']} | Kesar Loom",
                        "SEO Description": p["description"].split(". ")[0][:155] + ".",
                        "Fabric (product.metafields.custom.fabric)": p["fabric"],
                        "Care (product.metafields.custom.care)": p["care"],
                        "Status": "active",
                    })
                writer.writerow(row)
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
