#!/usr/bin/env node
// Placeholder gate: fails if any publicly served text file still contains a placeholder token.
const fs = require("fs"), path = require("path");
const root = path.resolve(__dirname, "..");
const mark = "{" + "{";
const skipDir = new Set([".git", "node_modules"]);
const textExt = new Set([".html", ".css", ".js", ".json", ".txt", ".xml", ".md", ".svg", ".csv"]);
const bad = [];
(function walk(d){
  for (const f of fs.readdirSync(d)) {
    if (skipDir.has(f)) continue;
    const p = path.join(d, f);
    if (fs.statSync(p).isDirectory()) walk(p);
    else if (textExt.has(path.extname(f)) || f === "CNAME" || f === "robots.txt") {
      const rel = path.relative(root, p);
      // This checker script and the changelog may mention the rule in words; still flag a raw token.
      if (rel === "scripts/check-placeholders.js") continue;
      fs.readFileSync(p, "utf8").split("\n").forEach((l, i) => { if (l.includes(mark)) bad.push(rel + ":" + (i + 1)); });
    }
  }
})(root);
if (bad.length) { console.error("Placeholder tokens found in public files:\n" + bad.join("\n")); process.exit(1); }
console.log("check-placeholders: OK, no placeholder tokens in public files");
