"""Dress the Atelier theme for Neelkesar home textiles.

Sets the colour palette, the announcement bar, the footer and the home page
in the local Atelier pull (atelier/, gitignored), and copies the results into
theme/ so they are kept in git. Push with:

  shopify theme push --theme 192793084103 --path atelier --only \
    config/settings_data.json sections/header-group.json \
    sections/footer-group.json templates/index.json \
    templates/product.json

Palette:
  Porcelain #FAFAF8 background, Deep Indigo #1B2547 text and dark bands,
  Kesar #E39B2D buttons and accents, Saffron wash #F3C77A gifting band,
  Stone #ECECE8 quiet sections.
"""
import copy
import json
import pathlib
import shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
THEME = ROOT / "atelier"
KEEP = ROOT / "theme"

PORCELAIN, INDIGO, KESAR, SAFFRON, STONE = "#FAFAF8", "#1B2547", "#E39B2D", "#F3C77A", "#ECECE8"
FG, BG = "{{ settings.color_palette.foreground }}", "{{ settings.color_palette.background }}"

HERO_IMAGE = "shopify://shop_images/pexels-photo-18038058.jpg"
WEAVER_IMAGE = "shopify://shop_images/pexels-photo-8207648.jpg"
BEDROOM_IMAGE = "shopify://shop_images/pexels-photo-7765000.jpg"
GIFT_IMAGE = "shopify://shop_images/pexels-photo-11055170.jpg"


def load(path):
    text = path.read_text()
    i = text.index("{")
    return text[:i], json.loads(text[i:])


def save(path, header, data):
    path.write_text(header + json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def text_block(html, preset="rte", color=None, **extra):
    settings = {
        "text": html, "width": "fit-content", "max_width": "normal", "alignment": "left",
        "type_preset": preset, "font": "var(--font-body--family)", "line_height": "normal",
        "letter_spacing": "normal", "case": "none", "wrap": "pretty", "background": False,
        "background_color": "#00000026", "corner_radius": 0,
        "padding-block-start": 0, "padding-block-end": 0,
        "padding-inline-start": 0, "padding-inline-end": 0,
    }
    if color:
        settings["text_color"] = color
    settings.update(extra)
    return {"type": "text", "settings": settings, "blocks": {}}


def button_block(label, link, bg, fg):
    return {"type": "button", "settings": {
        "label": label, "link": link, "open_in_new_tab": False, "style_class": "button-custom",
        "custom_button_background": bg, "custom_button_text": fg, "custom_button_border": bg,
        "width": "fit-content", "custom_width": 100, "width_mobile": "fit-content",
        "custom_width_mobile": 100,
    }, "blocks": {}}


def palette():
    path = THEME / "config/settings_data.json"
    header, data = load(path)
    cur = data["current"]
    cur["color_palette"] = {"background": PORCELAIN, "foreground": INDIGO, "color1": KESAR, "color2": STONE}
    # Kesar buttons with indigo text (white on kesar is too faint to read).
    cur["palette_primary_button_background"] = "{{ settings.color_palette.color1 }}"
    cur["palette_primary_button_border"] = "{{ settings.color_palette.color1 }}"
    cur["palette_primary_button_text"] = FG
    cur["palette_secondary_button_border"] = FG
    cur["badge_sale_text_color"] = FG
    save(path, header, data)
    return path


def header_group():
    path = THEME / "sections/header-group.json"
    header, data = load(path)
    data["sections"]["announcements"] = {
        "type": "header-announcements",
        "name": "t:names.announcement_bar",
        "blocks": {"free_shipping": {"type": "_announcement", "settings": {
            "text": "Free shipping on orders over ₹2,999 · Easy 15-day returns",
            "link": "shopify://pages/shipping-and-returns",
            "font": "var(--font-body--family)", "font_size": "0.75rem",
            "letter_spacing": "loose", "case": "uppercase", "text_color": PORCELAIN,
        }, "blocks": {}}},
        "block_order": ["free_shipping"],
        "settings": {"speed": 5, "section_width": "page-width", "background_color": INDIGO,
                     "divider_width": 0, "padding-block-start": 10, "padding-block-end": 10},
    }
    data["order"] = ["announcements"] + [k for k in data["order"] if k != "announcements"]
    save(path, header, data)
    return path


def footer_group():
    path = THEME / "sections/footer-group.json"
    header, data = load(path)
    s = data["sections"]
    s["footer"]["settings"]["background_color"] = INDIGO
    s["logo_RVGHD7"]["settings"]["background_color"] = INDIGO
    s["utilities"]["settings"]["background_color"] = INDIGO
    s["utilities"]["settings"]["divider_color"] = "#34406A"

    cols = s["footer"]["blocks"]["group_acXtYY"]["blocks"]
    menus = cols["group_MTNPDR"]
    menus["blocks"]["menu_zf63TX"]["settings"].update(menu="main-menu", heading="Shop")
    menus["blocks"]["menu_H4cHLN"]["settings"].update(menu="footer", heading="Help")
    menus["blocks"].pop("menu_HFzgCj", None)
    menus["block_order"] = [b for b in menus.get("block_order", []) if b != "menu_HFzgCj"]

    news = cols["group_gz8NPq"]["blocks"]
    news["text_jXqmE4"]["settings"]["text"] = (
        "<h3>Letters from the loom</h3><p>New weaves, care notes and the odd story from Ludhiana. "
        "Once a month, never more.</p>")
    news["text_jXqmE4"]["settings"]["type_preset"] = "rte"
    signup = news["email_signup_XgpLx7"]["settings"]
    signup.update(input_background_color=PORCELAIN, input_text_color=INDIGO, input_border_color=PORCELAIN,
                  style_class="button-custom", custom_button_background=KESAR,
                  custom_button_text=INDIGO, custom_button_border=KESAR)

    s["whatsapp_button"] = {"type": "whatsapp-button", "settings": {}}
    if "whatsapp_button" not in data["order"]:
        data["order"].append("whatsapp_button")
    save(path, header, data)
    return path


def home():
    path = THEME / "templates/index.json"
    header, data = load(path)
    old = data["sections"]
    # Atelier's stock section ids on the first run, our own ids on later runs.
    for new_id, stock_id in (("hero", "hero_iyt6zg"), ("rooms", "collection_links_Ut4aMz"),
                             ("featured_bedcover", "featured_product_mTUbKC"),
                             ("living_picks", "product_list_UwRqN4"), ("gifting", "hero_MVUtj6")):
        if stock_id in old:
            old[new_id] = old[stock_id]
    sections = {}

    # 1. Hero: a calm room, words bottom-left over an indigo fade.
    hero = copy.deepcopy(old["hero"])
    hero["blocks"] = {
        "eyebrow": text_block("<p>Handwoven in Punjab</p>", "paragraph", PORCELAIN,
                              font="var(--font-body--family)", font_size="0.75rem",
                              letter_spacing="loose", case="uppercase"),
        "title": text_block("<h1>Woven slowly.<br/>Lived in daily.</h1>", "h1", PORCELAIN,
                            font="var(--font-heading--family)", line_height="tight"),
        "intro": text_block("<p>Bedcovers, durries, cushions and table linen from small handloom "
                            "families around Ludhiana. Made to be used, washed and loved for years.</p>",
                            "paragraph", PORCELAIN, max_width="narrow"),
        "cta": button_block("Shop the home", "shopify://collections/all", KESAR, INDIGO),
    }
    hero["block_order"] = ["eyebrow", "title", "intro", "cta"]
    hero["settings"].update({
        "image_1": HERO_IMAGE, "section_height": "full-screen",
        "content_direction": "column",
        "horizontal_alignment_flex_direction_column": "flex-start",
        "vertical_alignment_flex_direction_column": "flex-end",
        "gap": 20, "toggle_overlay": True, "overlay_color": "#1B254799",
        "overlay_style": "solid", "gradient_direction": "to top",
        "padding-block-start": 0, "padding-block-end": 72,
    })
    sections["hero"] = hero

    # 2. Shop by room.
    rooms = copy.deepcopy(old["rooms"])
    rooms["settings"].update(collection_list=["living", "bedroom", "dining", "bath", "gifts"],
                             layout="spotlight", background_color=BG)
    sections["rooms"] = rooms

    # 3. Living room picks.
    picks = copy.deepcopy(old["living_picks"])
    head = picks["blocks"]["static-header"]["blocks"]
    key = next(iter(head))
    head[key]["settings"]["text"] = "<h3>For the room you live in most</h3>"
    picks["settings"].update(collection="living", max_products=4, columns=4, background_color=BG)
    sections["living_picks"] = picks

    # 4. One hero product on a stone band.
    feat = copy.deepcopy(old["featured_bedcover"])
    feat["settings"].update(product="indigo-handloom-bedcover", layout="media-left",
                            background_color="{{ settings.color_palette.color2 }}")
    # Left panel: the khes bed, so the bedcover gallery on the right isn't repeated.
    feat["blocks"]["media"]["settings"].update(media_type="image", image=BEDROOM_IMAGE)
    sections["featured_bedcover"] = feat

    # 5. Meet the weaver on deep indigo.
    sections["meet_the_weaver"] = {"type": "meet-the-weaver", "settings": {
        "image": WEAVER_IMAGE, "image_position": "left",
        "eyebrow": "Meet the weaver", "weaver_name": "Kuldeep Kaur",
        "village": "Village near Ludhiana, Punjab",
        "quote": "My mother taught me on this loom. A khes takes me two days, "
                 "and I can tell you which thread came from which spool.",
        "story": "<p>Kuldeep has woven cotton for over twenty years. She works on a pit loom at home "
                 "and weaves the checked khes for our bedsheets, about two metres a day.</p>"
                 "<p><em>Illustrative profile: Neelkesar is a demo brand, and the photo is a stock image.</em></p>",
        "product": "punjabi-khes-checked-bedsheet", "product_label": "Woven by her",
        "background_color": INDIGO, "text_color": PORCELAIN,
    }}

    # 6. Gifting band in saffron wash, no photo.
    gift = copy.deepcopy(old["gifting"])
    gift["blocks"] = {
        "title": text_block("<h2>Gifts that get used every day</h2>", "h2", INDIGO,
                            font="var(--font-heading--family)", alignment="center"),
        "body": text_block("<p>Housewarmings, weddings, Diwali. Handwoven sets from ₹950, "
                           "wrapped in cloth, with a handwritten note.</p>",
                           "paragraph", INDIGO, alignment="center", max_width="narrow"),
        "cta": button_block("Shop gifts", "shopify://collections/gifts", INDIGO, PORCELAIN),
    }
    gift["block_order"] = ["title", "body", "cta"]
    gift["settings"].pop("image_2", None)
    # A photo under a near-solid saffron wash, so the band never falls back to the stock illustration.
    gift["settings"].update({
        "image_1": GIFT_IMAGE, "overlay_color": "#F3C77AE0", "overlay_style": "solid",
        "content_direction": "column", "horizontal_alignment_flex_direction_column": "center",
        "vertical_alignment_flex_direction_column": "center", "gap": 20,
        "section_height": "small", "background_color": SAFFRON, "toggle_overlay": True,
        "padding-block-start": 72, "padding-block-end": 72,
    })
    sections["gifting"] = gift

    data["sections"] = sections
    data["order"] = list(sections)
    save(path, header, data)
    return path


def product_page():
    path = THEME / "templates/product.json"
    header, data = load(path)
    def walk(blocks):
        for block in (blocks or {}).values():
            if block["type"] == "size-guide":
                block["settings"]["link_text"] = "Dimensions & care"
            walk(block.get("blocks"))

    for section in data["sections"].values():
        walk(section.get("blocks"))
    save(path, header, data)
    return path


if __name__ == "__main__":
    for p in (palette(), header_group(), footer_group(), home(), product_page()):
        rel = p.relative_to(THEME)
        dest = KEEP / (str(rel).replace("settings_data.json", "settings_data.atelier.json"))
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(p, dest)
        print("updated", rel, "->", dest.relative_to(ROOT))
