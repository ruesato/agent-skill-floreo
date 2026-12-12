#!/usr/bin/env node
// Screenshot a rendered style sample in light, dark, print and phone widths.
//
//   python3 scripts/render-style-sample.py .floreo/styles/riso.md /tmp/riso.html
//   node scripts/style-screenshots.mjs /tmp/riso.html /tmp/riso-shots
//
// Needs Playwright (resolved from the current directory). Writes
// <outdir>/{light,dark,print,phone}.png. Hand-run, like the style checker.

import { createRequire } from "node:module";
import { mkdir } from "node:fs/promises";
import path from "node:path";
import { pathToFileURL } from "node:url";

const require = createRequire(path.join(process.cwd(), "noop.js"));
const { chromium } = require("playwright");

const [src, outDir] = process.argv.slice(2);
if (!src || !outDir) {
  console.error("usage: style-screenshots.mjs <file.html> <outdir>");
  process.exit(2);
}
await mkdir(outDir, { recursive: true });
const url = pathToFileURL(path.resolve(src)).href;

const browser = await chromium.launch();
const shots = [
  { name: "light", scheme: "light", media: "screen", width: 1100 },
  { name: "dark", scheme: "dark", media: "screen", width: 1100 },
  { name: "print", scheme: "dark", media: "print", width: 820 },
  { name: "phone", scheme: "light", media: "screen", width: 390 },
];
for (const s of shots) {
  const ctx = await browser.newContext({ viewport: { width: s.width, height: 900 }, colorScheme: s.scheme, deviceScaleFactor: 1 });
  const page = await ctx.newPage();
  await page.emulateMedia({ media: s.media, colorScheme: s.scheme });
  await page.goto(url);
  await page.screenshot({ path: path.join(outDir, `${s.name}.png`), fullPage: true });
  await ctx.close();
}
await browser.close();
console.log(`wrote ${shots.length} screenshots to ${outDir}`);
