# Size charts (for the size guide drawer)

The size guide drawer reads its chart from a **metaobject** called Size chart. You make the definition once, add two entries, and link them to the kurta collections.

## 1. Create the metaobject definition

Admin → **Settings → Custom data → Metaobjects → Add definition**

- Name: `Size chart`, type (handle): `size_chart`
- Fields:

| Field name | Key | Type |
|---|---|---|
| Name | `name` | Single line text |
| Columns | `columns` | Single line text |
| Rows | `rows` | Multi-line text |
| Note | `note` | Multi-line text |

Turn on **Storefronts** access for the definition, or the theme can't read it.

## 2. Add two entries

Admin → **Content → Metaobjects → Size chart → Add entry**. Paste these in. All numbers are in cm; the drawer converts them to inches.

### Women's kurtas

- Name: `Women's kurta size guide`
- Columns: `Size, Bust, Waist, Hip, Length`
- Rows:

```
XS, 81, 66, 89, 112
S, 86, 71, 94, 112
M, 91, 76, 99, 114
L, 97, 81, 104, 114
XL, 102, 86, 109, 116
XXL, 107, 91, 114, 116
```

- Note: `Body measurements. Between two sizes? Pick the larger one: handloom cotton can shrink 2 to 3% in the first wash.`

### Men's kurtas

- Name: `Men's kurta size guide`
- Columns: `Size, Chest, Shoulder, Length, Sleeve`
- Rows:

```
S, 97, 43, 99, 61
M, 102, 44.5, 102, 62
L, 107, 46, 104, 63
XL, 112, 47.5, 107, 64
XXL, 117, 49, 109, 65
```

- Note: `Body measurements. For a relaxed fit, go one size up.`

## 3. Link charts to collections

Admin → **Settings → Custom data → Collections → Add definition**

- Name: `Size chart`, namespace and key: `custom.size_chart`
- Type: **Metaobject**, reference: Size chart
- Storefronts access: on

Then open the **Women's kurtas** collection, scroll to Metafields, and pick the women's chart. Do the same for **Men's kurtas**.

Optional: add the same `custom.size_chart` definition under **Products** if one product ever needs its own chart. A product's chart wins over its collection's.

## 4. Show it on the product page

Theme editor → Products → Default product → in the product information area, **Add block → Size guide**. Drag it just under the size picker. Pick the Size guide page under "Full size guide page".

Rows are comma-separated. A cell can be a range like `86-91`; both numbers convert.
