"""Builds home-products.csv: the handloom home textiles range for Neelkesar.

Neelkesar moved from clothing to home textiles on 2026-12-21, so the portfolio
has a home decor store next to a fashion one. This file adds the new products.
The two home pieces already in the store (ikat cushion covers, table runner)
stay as they are; only their Type changes in the admin (Living, Dining).

Run: python3 data/build_home_products.py
Import: Products > Import, leave "Overwrite" unticked. Image Src points at the
plain Pexels file (no query string): the importer skipped URLs with one.
Collections are automated by Type: Living, Bedroom, Dining, Bath; Gifts by tag.
"""

import csv
from pathlib import Path

from build_products import HEADERS, body_html, sku, variants

COTTON_CARE = "Machine wash cold on a gentle cycle. Dry in shade. Iron warm on the reverse."


def img(pid):
    return f"https://images.pexels.com/photos/{pid}/pexels-photo-{pid}.jpeg"


# (pexels id, photographer) are also listed in images/image-credits.txt.
PRODUCTS = [
    {
        "handle": "phulkari-embroidered-cushion-cover",
        "title": "Phulkari Embroidered Cushion Cover",
        "type": "Living",
        "fabric": "Khaddar cotton, silk floss",
        "tags": ["Living", "Cushion", "Phulkari", "Hand embroidered", "Gift", "Bestseller"],
        "option_name": "Size",
        "option_values": [("16 x 16 inch", 1450), ("18 x 18 inch", 1650)],
        "colours": None,
        "grams": 250,
        "photo": (39333410, "José Maria Ali Anaya Ccallocunto"),
        "alt": "Two saffron cushions with flower embroidery on a bed",
        "description": (
            "Phulkari means flower work. Women in Punjab have stitched it for generations, darning "
            "silk floss into handwoven khaddar from the back of the cloth. Each cover takes a "
            "Ludhiana embroiderer about four days, so no two are quite the same. Hidden zip, "
            "insert not included."
        ),
        "care": "Hand wash cold, inside out. Do not wring. Dry flat in shade. Iron on the reverse.",
    },
    {
        "handle": "khadi-striped-throw",
        "title": "Khadi Striped Throw",
        "type": "Living",
        "fabric": "Hand-spun khadi cotton",
        "tags": ["Living", "Throw", "Khadi", "Handloom", "Gift"],
        "option_name": "Colour",
        "option_values": [("Indigo stripe", 2850), ("Natural stripe", 2850)],
        "colours": None,
        "grams": 900,
        "photo": (15221845, "Dhally Romy"),
        "alt": "Striped cotton throw with tassels draped over a blue sofa",
        "description": (
            "A light, all-year throw in hand-spun khadi, 130 x 180 cm, woven in narrow stripes and "
            "finished with knotted tassels. Warm enough for a cool evening, light enough to leave "
            "on the sofa in summer. The slub in the yarn is the mark of the charkha."
        ),
        "care": COTTON_CARE,
    },
    {
        "handle": "panja-cotton-durrie",
        "title": "Panja Cotton Durrie",
        "type": "Living",
        "fabric": "Cotton",
        "tags": ["Living", "Rug", "Durrie", "Panja weave", "Handloom"],
        "option_name": "Size",
        "option_values": [("4 x 6 ft", 4200), ("5 x 8 ft", 6400)],
        "colours": None,
        "grams": 3500,
        "photo": (36819963, "Ayşegül Aytören"),
        "alt": "Handwoven flat rugs with red and black geometric patterns",
        "description": (
            "A flat-woven cotton rug made on an upright loom with the panja, the claw-shaped comb "
            "that beats each row tight. Bold geometric borders in red, black and natural. "
            "Reversible, so it wears evenly, and flat enough to sit under a door."
        ),
        "care": "Shake or vacuum weekly. Spot clean, or professional wash for a deep clean.",
    },
    {
        "handle": "indigo-handloom-bedcover",
        "title": "Indigo Handloom Bedcover",
        "type": "Bedroom",
        "fabric": "Cotton, natural indigo",
        "tags": ["Bedroom", "Bedcover", "Indigo", "Natural dye", "Handloom", "Bestseller"],
        "option_name": "Size",
        "option_values": [("Single, 150 x 230 cm", 2950), ("Double, 230 x 260 cm", 3950), ("King, 260 x 275 cm", 4450)],
        "colours": None,
        "grams": 1400,
        "photo": (13466076, "Caro S"),
        "alt": "Bed made up with a deep indigo cover and cushions",
        "description": (
            "A heavy handloom cotton bedcover, dyed in natural indigo and woven with a fine self "
            "stripe. Lay it over a sheet in summer or a quilt in winter. Indigo deepens and softens "
            "with every wash; expect a little colour to bleed in the first two."
        ),
        "care": "Wash separately in cold water for the first few washes. Dry in shade.",
    },
    {
        "handle": "punjabi-khes-checked-bedsheet",
        "title": "Punjabi Khes Checked Bedsheet",
        "type": "Bedroom",
        "fabric": "Cotton",
        "tags": ["Bedroom", "Bedsheet", "Khes", "Handloom", "Gift"],
        "option_name": "Size",
        "option_values": [("Double, with 2 pillow covers", 2650), ("King, with 2 pillow covers", 2950)],
        "colours": None,
        "grams": 1300,
        "photo": (7765000, "Anastasia Prideina"),
        "alt": "Double bed with blue and white checked bedding",
        "description": (
            "Khes is Punjab's own handwoven cotton, a thick double-cloth check that every family "
            "once had in a trunk. Ours is woven on pit looms near Ludhiana in indigo and white. It "
            "gets softer with every wash and lasts for years. With two pillow covers."
        ),
        "care": COTTON_CARE,
    },
    {
        "handle": "mulmul-cotton-dohar",
        "title": "Mulmul Cotton Dohar",
        "type": "Bedroom",
        "fabric": "Mulmul cotton",
        "tags": ["Bedroom", "Dohar", "Mulmul", "Gift"],
        "option_name": "Size",
        "option_values": [("Single", 2250), ("Double", 3150)],
        "colours": None,
        "grams": 1100,
        "photo": (20191562, "Beyzaa"),
        "alt": "Folded cream cotton blanket tied with a fabric ribbon",
        "description": (
            "A dohar is three layers of soft mulmul cotton, quilted lightly so it drapes rather "
            "than puffs. Made for air-conditioned rooms and the in-between months. Folds small and "
            "comes tied with a cloth ribbon, ready to give."
        ),
        "care": COTTON_CARE,
    },
    {
        "handle": "mulmul-napkins-set-of-4",
        "title": "Mulmul Napkins, set of 4",
        "type": "Dining",
        "fabric": "Mulmul cotton",
        "tags": ["Dining", "Napkins", "Mulmul", "Gift"],
        "option_name": "Colour",
        "option_values": [("Sage", 950), ("Natural", 950), ("Indigo", 950)],
        "colours": None,
        "grams": 200,
        "photo": (13756216, "Amar Preciado"),
        "alt": "Sage cotton napkins on a dinner table set with floral plates",
        "description": (
            "Four 45 cm napkins in handwoven mulmul with a fine frayed edge. Soft from the first "
            "use and quick to dry. Pair them with the table runner for a dressed-up dinner, or use "
            "them every day."
        ),
        "care": COTTON_CARE,
    },
    {
        "handle": "handwoven-placemats-set-of-4",
        "title": "Handwoven Placemats, set of 4",
        "type": "Dining",
        "fabric": "Cotton and cane",
        "tags": ["Dining", "Placemats", "Handwoven"],
        "option_name": "Shape",
        "option_values": [("Round, 38 cm", 1350), ("Rectangle, 33 x 48 cm", 1350)],
        "colours": None,
        "grams": 600,
        "photo": (19870051, "Jonathan Borba"),
        "alt": "Round woven placemat under a plate and folded napkin",
        "description": (
            "Placemats woven in a tight spiral of cotton cord and cane. They protect the table from "
            "hot plates and give a meal a bit of texture. Wipe clean, no ironing ever."
        ),
        "care": "Wipe with a damp cloth. Dry flat in shade.",
    },
    {
        "handle": "handloom-striped-bath-towel",
        "title": "Handloom Striped Bath Towel",
        "type": "Bath",
        "fabric": "Cotton",
        "tags": ["Bath", "Towel", "Handloom", "Gift"],
        "option_name": "Colour",
        "option_values": [("Indigo stripe", 1250), ("Saffron stripe", 1250), ("Grey stripe", 1250)],
        "colours": None,
        "grams": 450,
        "photo": (30982437, "Karen Laårk Boshoff"),
        "alt": "Stack of striped cotton towels with fringed ends",
        "description": (
            "A flat-woven cotton towel, 90 x 170 cm, the kind that dries you fast and dries itself "
            "faster. Light enough to pack for the beach, big enough to wrap up in. Hand-knotted "
            "fringe at both ends."
        ),
        "care": "Machine wash warm. Tumble dry low or line dry. No fabric softener.",
    },
    {
        "handle": "cotton-hand-towels-set-of-2",
        "title": "Cotton Hand Towels, set of 2",
        "type": "Bath",
        "fabric": "Cotton",
        "tags": ["Bath", "Towel", "Handloom"],
        "option_name": "Colour",
        "option_values": [("Natural", 650), ("Indigo", 650)],
        "colours": None,
        "grams": 250,
        "photo": (2672634, "Engin Akyurt"),
        "alt": "Rolled beige cotton hand towel on striped fabric",
        "description": (
            "Two 40 x 70 cm hand towels in a soft waffle weave. They soak up more than they look "
            "like they would and get softer with every wash."
        ),
        "care": "Machine wash warm. Tumble dry low or line dry. No fabric softener.",
    },
    {
        "handle": "gift-set-runner-and-cushion-pair",
        "title": "Gift Set: Runner and Cushion Pair",
        "type": "Gift Set",
        "fabric": "Cotton",
        "tags": ["Gift", "Gift set", "Bundle", "Bestseller"],
        "option_name": "Colourway",
        "option_values": [("Saffron and Indigo", 1999), ("Natural and Rust", 1999)],
        "compare_at": 2250,
        "colours": None,
        "grams": 650,
        "photo": (11055170, "Ayşin S."),
        "alt": "Stack of handwoven textiles and cushions",
        "description": (
            "Our handwoven table runner with a matching pair of ikat cushion covers, packed in a "
            "cloth gift bag with a handwritten card. Save ₹251 against buying them separately. A "
            "housewarming, wedding or Diwali gift, ready to hand over."
        ),
        "care": "See the care notes for each piece on the card inside.",
    },
]


def main():
    out = Path(__file__).with_name("home-products.csv")
    with out.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=HEADERS)
        writer.writeheader()
        for p in PRODUCTS:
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
                        "Vendor": "Neelkesar",
                        "Type": p["type"],
                        "Tags": ", ".join(p["tags"]),
                        "Published": "TRUE",
                        "Image Src": img(p["photo"][0]),
                        "Image Position": 1,
                        "Image Alt Text": p["alt"],
                        "Gift Card": "FALSE",
                        "SEO Title": f"{p['title']} | Neelkesar",
                        "SEO Description": p["description"].split(". ")[0][:155] + ".",
                        "Fabric (product.metafields.custom.fabric)": p["fabric"],
                        "Care (product.metafields.custom.care)": p["care"],
                        "Status": "active",
                    })
                writer.writerow(row)
    print(f"Wrote {out} ({len(PRODUCTS)} products)")


if __name__ == "__main__":
    main()
