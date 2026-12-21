// Converts product photos to 4:5 WebP under 200 KB, named after product handles.
//
// Put the photos for each product in images/raw/<product-handle>/ (the folders
// already exist). The first file, in name order, becomes the main image.
// Other images (hero, lookbook, weaver) go in images/raw/_site/ and keep their names.
//
// Run: npm run images   →   images/out/<handle>-1.webp, <handle>-2.webp, ...

import { readdir, mkdir, stat } from 'node:fs/promises';
import path from 'node:path';
import sharp from 'sharp';

const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const RAW = path.join(ROOT, 'images', 'raw');
const OUT = path.join(ROOT, 'images', 'out');
const MAX_BYTES = 200 * 1024;
const IMAGE_EXT = /\.(jpe?g|png|webp|avif|tiff?|heic)$/i;

async function encodeUnderLimit(input, { width, height }) {
  const base = sharp(input).rotate();
  const pipeline = width && height
    ? base.resize(width, height, { fit: 'cover', position: sharp.strategy.attention })
    : base.resize({ width: 2400, withoutEnlargement: true });

  let quality = 82;
  let buffer = await pipeline.clone().webp({ quality }).toBuffer();
  while (buffer.length > MAX_BYTES && quality > 40) {
    quality -= 6;
    buffer = await pipeline.clone().webp({ quality }).toBuffer();
  }
  // Still too big: scale down a step at a time.
  let scale = 0.9;
  while (buffer.length > MAX_BYTES && scale > 0.4) {
    const w = Math.round((width || 2400) * scale);
    const h = height ? Math.round(height * scale) : undefined;
    buffer = await sharp(input).rotate()
      .resize(w, h, { fit: 'cover', position: sharp.strategy.attention })
      .webp({ quality })
      .toBuffer();
    scale -= 0.1;
  }
  return { buffer, quality };
}

async function main() {
  await mkdir(OUT, { recursive: true });
  const folders = (await readdir(RAW, { withFileTypes: true })).filter((d) => d.isDirectory());
  let count = 0;

  for (const folder of folders) {
    const dir = path.join(RAW, folder.name);
    const files = (await readdir(dir)).filter((f) => IMAGE_EXT.test(f)).sort();
    const isSite = folder.name === '_site';

    for (const [i, file] of files.entries()) {
      const input = path.join(dir, file);
      const name = isSite
        ? `${path.parse(file).name.toLowerCase().replace(/[^a-z0-9]+/g, '-')}.webp`
        : `${folder.name}-${i + 1}.webp`;
      const size = isSite ? {} : { width: 1600, height: 2000 };
      const { buffer, quality } = await encodeUnderLimit(input, size);
      await sharp(buffer).toFile(path.join(OUT, name));
      const kb = Math.round((await stat(path.join(OUT, name))).size / 1024);
      console.log(`${name}  ${kb} KB  (q${quality})  ← ${folder.name}/${file}`);
      count += 1;
    }
  }

  console.log(count ? `\nDone: ${count} images in images/out/` : 'No images found in images/raw/<handle>/ yet.');
}

main().catch((error) => {
  console.error(error);
  process.exit(1);
});
