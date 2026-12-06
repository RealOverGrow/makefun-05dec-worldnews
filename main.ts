// make.fun news-image-20261205 entry (Node 22, standard library only).
// The entry is the finished front page in entry.png, drawn by render.py
// (Pillow, run locally while building). This program copies those exact
// bytes to /output/entry.png, so both grader runs write identical output.
//
// Local check:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
import { existsSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const HERE = dirname(fileURLToPath(import.meta.url));
const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const SRC = join(HERE, "entry.png");
const DEST = join(OUT_DIR, "entry.png");

// The gate's limits for this bounty: a whole PNG or JPEG, at most
// 1 MiB and at most 1024 by 1024 pixels.
const MAX_BYTES = 1048576;
const MAX_SIDE = 1024;
const PNG_MAGIC = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];

function fail(message: string): never {
  console.error(`main.ts: ${message}`);
  process.exit(1);
}

const bytes = readFileSync(SRC);
if (bytes.length > MAX_BYTES) {
  fail(`entry.png is ${bytes.length} bytes, over the ${MAX_BYTES} byte cap`);
}
if (!PNG_MAGIC.every((v, i) => bytes[i] === v)) {
  fail("entry.png is not a PNG (bad magic bytes)");
}
// PNG width/height live in the IHDR chunk: bytes 16-19 and 20-23, big-endian.
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width > MAX_SIDE || height > MAX_SIDE || width < 1 || height < 1) {
  fail(`entry.png is ${width}x${height}, outside the 1x1..1024x1024 limit`);
}
if (!existsSync(OUT_DIR)) mkdirSync(OUT_DIR, { recursive: true });
writeFileSync(DEST, bytes);
console.log(`main.ts: wrote ${DEST} (${bytes.length} bytes, ${width}x${height})`);
