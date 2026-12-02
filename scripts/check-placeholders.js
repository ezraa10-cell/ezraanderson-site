#!/usr/bin/env node
// Placeholder gate: fails if any shipped HTML still contains a {{TOKEN}}.
// Sections whose content is missing are left out by scripts/build.py, so nothing hidden should remain.
const fs = require("fs"), path = require("path");
const root = path.resolve(__dirname, "..");
const bad = [];
(function walk(d){
  for (const f of fs.readdirSync(d)) {
    if (f.startsWith(".") || f === "scripts" || f === "node_modules") continue;
    const p = path.join(d, f);
    if (fs.statSync(p).isDirectory()) walk(p);
    else if (f.endsWith(".html")) {
      fs.readFileSync(p, "utf8").split("\n").forEach((l, i) => { if (l.includes("{{")) bad.push(`${path.relative(root, p)}:${i + 1}`); });
    }
  }
})(root);
if (bad.length) { console.error("Placeholder tokens found in shipped HTML:\n" + bad.join("\n")); process.exit(1); }
console.log("check-placeholders: OK, no {{ tokens in shipped HTML");
