#!/usr/bin/env node
// Rebuilds the README images and the directory icon.
//
// Needs Playwright and an installed Google Chrome. The package resolves from the current
// directory, so run it from any folder where `playwright` is installed:
//
//   node /path/to/agent-skill-floreo/scripts/readme-images.mjs
//
// Writes to the repo's assets/ folder, whatever the current directory.

import { createRequire } from "node:module";
import { readFile, writeFile } from "node:fs/promises";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const require = createRequire(path.join(process.cwd(), "noop.js"));
const { chromium } = require("playwright");

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const SITE = "https://plugins.ryanuesato.com";
const SAMPLE = "/samples/harbor-receipts-retro";
const PAGE_VIEWPORT = { width: 1280, height: 1600 };
const WEBP_QUALITY = 0.9;
const MAX_BYTES = 500 * 1024;

const TEMPLATES = [
  { src: `${SITE}/samples/harbor-submission-review.html`, label: "Review report" },
  { src: "docs/session-close-cross-client-plugins-2026-12-02.html", label: "Session-close summary" },
  { src: "docs/how-floreo-works-2026-09-29.html", label: "Explainer report" },
];

const resolveSrc = (src) =>
  src.startsWith("https:") ? src : pathToFileURL(path.join(ROOT, src)).href;

const FRAME_CSS = `
  * { box-sizing: border-box; margin: 0; }
  body { background: #ffffff; font: 14px/1.4 -apple-system, "Segoe UI", system-ui, sans-serif; color: #44403c; }
  #frame { display: flex; gap: 24px; padding: 32px; background: #ffffff; }
  .pane { flex: 1; min-width: 0; display: flex; flex-direction: column; gap: 10px; }
  .label { font-size: 13px; font-weight: 600; letter-spacing: .02em; color: #57534e; }
  .label code { font: 12px ui-monospace, "SF Mono", Menlo, monospace; color: #78716c; font-weight: 400; margin-left: 6px; }
  .window { border: 1px solid #d6d3d1; border-radius: 8px; overflow: hidden; background: #ffffff; }
  .window img { display: block; width: 100%; }
  pre { font: 12.5px/1.6 ui-monospace, "SF Mono", Menlo, monospace; padding: 20px 22px; background: #fafaf9; color: #292524; white-space: pre-wrap; overflow: hidden; }
  pre .meta { color: #a8a29e; }
  pre .fence { color: #0f766e; }
  pre .hint { color: #c2410c; }
`;

const escapeHtml = (text) =>
  text.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");

function highlightDraft(markdown) {
  let inFrontmatter = false;
  return markdown
    .split("\n")
    .map((line, i) => {
      if (line === "---") inFrontmatter = i === 0 ? true : false;
      const html = escapeHtml(line).replace(
        /&lt;hint&gt;.*?&lt;\/hint&gt;/g,
        (m) => `<span class="hint">${m}</span>`,
      );
      if (inFrontmatter || line === "---") return `<span class="meta">${html}</span>`;
      if (line.startsWith("```")) return `<span class="fence">${html}</span>`;
      return html;
    })
    .join("\n");
}

async function shootPage(context, url) {
  const page = await context.newPage();
  await page.goto(url, { waitUntil: "networkidle" });
  await page.evaluate(() => document.fonts.ready);
  const png = await page.screenshot({ type: "png" });
  await page.close();
  return `data:image/png;base64,${png.toString("base64")}`;
}

async function composeWebp(context, body, width) {
  const page = await context.newPage();
  await page.setViewportSize({ width, height: 800 });
  await page.setContent(`<style>${FRAME_CSS}</style>${body}`, { waitUntil: "load" });
  const png = await page.locator("#frame").screenshot({ type: "png" });
  const webp = await page.evaluate(
    async ({ src, quality }) => {
      const img = new Image();
      img.src = src;
      await img.decode();
      const canvas = document.createElement("canvas");
      canvas.width = img.naturalWidth;
      canvas.height = img.naturalHeight;
      canvas.getContext("2d").drawImage(img, 0, 0);
      return canvas.toDataURL("image/webp", quality).split(",")[1];
    },
    { src: `data:image/png;base64,${png.toString("base64")}`, quality: WEBP_QUALITY },
  );
  await page.close();
  return Buffer.from(webp, "base64");
}

async function save(relPath, bytes) {
  if (bytes.length > MAX_BYTES) {
    throw new Error(`${relPath} is ${bytes.length} bytes, over the ${MAX_BYTES} byte budget`);
  }
  await writeFile(path.join(ROOT, relPath), bytes);
  console.log(`${relPath}  ${(bytes.length / 1024).toFixed(0)} KB`);
}

const browser = await chromium.launch({ channel: "chrome" });
const context = await browser.newContext({
  viewport: PAGE_VIEWPORT,
  deviceScaleFactor: 1,
  colorScheme: "light",
});
await context.route("**/*", (route) => {
  const url = route.request().url();
  const allowed = url.startsWith(SITE) || url.startsWith("file:") || url.startsWith("data:");
  return allowed ? route.continue() : route.abort();
});

try {
  const draft = await (await fetch(`${SITE}${SAMPLE}.md`)).text();
  const rendered = await shootPage(context, `${SITE}${SAMPLE}.html`);
  const draftLines = draft.split("\n").slice(0, 44).join("\n");
  await save(
    "assets/readme/draft-to-render.webp",
    await composeWebp(
      context,
      `<div id="frame">
        <div class="pane"><div class="label">Draft<code>harbor-receipts-retro.md</code></div>
          <div class="window" style="height:900px"><pre>${highlightDraft(draftLines)}</pre></div></div>
        <div class="pane"><div class="label">Rendered<code>harbor-receipts-retro.html</code></div>
          <div class="window" style="height:900px"><img src="${rendered}" alt=""></div></div>
      </div>`,
      1600,
    ),
  );

  const thumbs = [];
  for (const { src: from, label } of TEMPLATES) {
    const src = await shootPage(context, resolveSrc(from));
    thumbs.push(
      `<div class="pane"><div class="window" style="height:560px"><img src="${src}" alt=""></div>
        <div class="label">${escapeHtml(label)}</div></div>`,
    );
  }
  await save(
    "assets/readme/templates.webp",
    await composeWebp(context, `<div id="frame">${thumbs.join("")}</div>`, 1600),
  );

  const icon = await context.newPage();
  await icon.setViewportSize({ width: 512, height: 512 });
  const svg = await readFile(path.join(ROOT, "assets/icon.svg"), "utf8");
  await icon.setContent(
    `<style>*{margin:0}body{background:transparent}svg{display:block;width:512px;height:512px}</style>${svg}`,
  );
  await save(".claude-plugin/icon.png", await icon.locator("svg").screenshot({ type: "png", omitBackground: true }));
} finally {
  await browser.close();
}
