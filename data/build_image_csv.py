"""Writes data/product-images.csv: one Pexels photo per product.

Note (2026-12-21): Shopify's importer accepted this file but did not attach
the images, likely because the URLs end in a query string. The photos were
added instead on each product page: Add media > link icon > paste the URL
from this file. The list still serves as the record of which photo goes where.
Credits for every photo are in images/image-credits.txt.
"""
import csv, pathlib

TITLES = {r["Handle"]: r["Title"] for r in csv.DictReader(open(pathlib.Path(__file__).with_name("products.csv"), encoding="utf-8")) if r["Title"]}

PHOTOS = {  # handle: (pexels id, photographer, alt text)
    "indigo-dabu-straight-kurta": (13554746, "Nandu Vasudevan", "Woman in a soft blue cotton kurta standing in tall grass"),
    "saffron-khadi-a-line-kurta": (8771006, "Gustavo Fring", "Woman in a saffron yellow A-line kurta"),
    "rust-mangalgiri-cotton-kurta": (12279088, "Surendra Basnet", "Woman laughing in a rust and peach cotton kurta"),
    "ivory-chanderi-kurta-zari-border": (20788490, "Xena Fashion", "Model in an ivory kurta with an embroidered border"),
    "off-white-jamdani-short-kurta": (18059057, "veeru edits", "Man in an off-white short kurta"),
    "charcoal-khadi-kurta": (33785213, "Jinshu Pulpatta", "Man in a charcoal khadi kurta walking in a garden"),
    "phulkari-style-cotton-dupatta": (34251604, "ArrN Capture", "Woman in a saffron Phulkari-style dupatta"),
    "kota-doria-dupatta": (13860638, "Samir Ali", "Woman with a sheer beige dupatta over her head"),
    "indigo-ikat-stole": (6850847, "Teona Swift", "Woman holding up an indigo striped stole"),
    "ikat-cushion-covers-set-of-2": (37023122, "Sami Raad", "Two handwoven cushion covers in neutral tones"),
    "handwoven-table-runner": (34232560, "Марина Кулясова", "Striped handwoven table runner on a set table"),
    "gift-set-dupatta-cushion-pair": (11055170, "Ayşin S.", "Stack of handwoven textiles and cushions"),
}

def url(pid):
    return f"https://images.pexels.com/photos/{pid}/pexels-photo-{pid}.jpeg?auto=compress&cs=tinysrgb&w=1600&h=2000&fit=crop"

out = pathlib.Path(__file__).with_name("product-images.csv")
with out.open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["Handle", "Title", "Image Src", "Image Position", "Image Alt Text"])
    for handle, (pid, _, alt) in PHOTOS.items():
        w.writerow([handle, TITLES[handle], url(pid), 1, alt])
print(f"wrote {out} ({len(PHOTOS)} products)")
