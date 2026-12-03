#!/usr/bin/env node
// Banned-words gate: fails if any shipped file (text content or file name) contains a banned term, case-insensitive.
// The pattern is assembled from fragments so this file does not match itself.
const fs = require("fs"), path = require("path");
const root = path.resolve(__dirname, "..");
const a = ["door", "[\\s-]*", "to", "[\\s-]*", "door"].join("");
const re = new RegExp([a, "\\b" + "fib" + "er\\b", "\\b" + "fib" + "re\\b", "\\bd2" + "d\\b", "\\bdo" + "ors\\b", "knock(ing)?\\s+on", "c[\\s-]*" + "spire", "csp" + "ire", "no\\s+" + "pressure", "\\bi\\s+" + "call\\s+you", "\\bleg" + "it\\b", "commis" + "sion", "earn" + "ings"].join("|"), "i");
const skip = new Set([".git", "node_modules"]);
const textExt = new Set([".html", ".css", ".js", ".json", ".txt", ".xml", ".md", ".svg", ".py", ".csv"]);
const bad = []; let files = 0;
(function walk(d) {
  for (const f of fs.readdirSync(d)) {
    if (skip.has(f)) continue;
    const p = path.join(d, f), rel = path.relative(root, p);
    if (re.test(rel)) bad.push("FILENAME " + rel);
    if (fs.statSync(p).isDirectory()) { walk(p); continue; }
    files++;
    if (textExt.has(path.extname(f)) || f === "CNAME") {
      fs.readFileSync(p, "utf8").split("\n").forEach((l, i) => { const m = l.match(re); if (m) bad.push(rel + ":" + (i + 1) + " matched \"" + m[0] + "\""); });
    }
  }
})(root);
if (bad.length) { console.log("BANNED WORDS FOUND:\n" + bad.join("\n")); process.exit(1); }
console.log("check-banned-words: OK (" + files + " files scanned, file names and text content), 0 matches");
