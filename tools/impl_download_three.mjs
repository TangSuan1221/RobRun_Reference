// 把 three.js 需要的模块抓到本地 vendor/，页面不依赖任何 CDN。
// 用法: node tools/impl_download_three.mjs <目标目录>
import fs from "node:fs";
import path from "node:path";

const BASE = "https://unpkg.com/three@0.160.1/";
const ROOT = process.argv[2] || "据点实机渲染";
const VENDOR = path.join(ROOT, "vendor");

const SEEDS = [
  "build/three.module.js",
  "examples/jsm/controls/OrbitControls.js",
  "examples/jsm/loaders/GLTFLoader.js",
];

function localFor(rel) {
  if (rel === "build/three.module.js") return path.join(VENDOR, "three.module.js");
  if (rel.startsWith("examples/jsm/")) return path.join(VENDOR, "addons", rel.slice("examples/jsm/".length));
  return path.join(VENDOR, "_misc", rel.replace(/^build\//, ""));
}

function importsOf(src) {
  const out = new Set();
  const re = /(?:import|export)[\s\S]{0,400}?from\s*["']([^"']+)["']/g;
  let m;
  while ((m = re.exec(src))) {
    const spec = m[1];
    if (spec === "three" || spec.startsWith("three/")) continue;
    if (spec.startsWith(".") || spec.startsWith("../")) out.add(spec);
  }
  // 动态 import()
  const re2 = /import\(\s*["']([^"']+)["']\s*\)/g;
  while ((m = re2.exec(src))) {
    const spec = m[1];
    if (spec.startsWith(".") || spec.startsWith("../")) out.add(spec);
  }
  return [...out];
}

const queue = [];
const seen = new Set();
for (const s of SEEDS) queue.push({ rel: s, from: null });

let n = 0;
while (queue.length && n < 40) {
  const item = queue.shift();
  let rel = item.rel;
  if (item.from) {
    // 相对当前文件解析到 unpkg 路径
    rel = path.posix.normalize(path.posix.join(path.posix.dirname(item.from), rel));
  }
  if (seen.has(rel)) continue;
  seen.add(rel);
  const url = BASE + rel;
  const res = await fetch(url);
  if (!res.ok) {
    console.log("  ! %s -> HTTP %d", rel, res.status);
    continue;
  }
  const src = await res.text();
  const dest = localFor(rel);
  fs.mkdirSync(path.dirname(dest), { recursive: true });
  fs.writeFileSync(dest, src);
  n++;
  console.log("  + %-56s %7.1f KB -> %s", rel, src.length / 1024, path.relative(ROOT, dest));
  for (const dep of importsOf(src)) {
    if (!seen.has(dep)) queue.push({ rel: dep, from: rel });
  }
}
console.log("downloaded %d files into %s", n, VENDOR);
