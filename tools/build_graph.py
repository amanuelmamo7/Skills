#!/usr/bin/env python3
"""Generate graph.html — an interactive view of the skills graph.

Embeds index.json into a self-contained HTML page (vis-network via CDN).
The embedded data is written one node or link per line so that git can
merge two branches that both changed index.json.

Run from the repo root:  python3 tools/build_graph.py
"""

import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO_URL = "https://github.com/amanuelmamo7/Skills"

# One colour per bucket. A bucket missing here falls back to FALLBACK and the
# build prints a warning, so a new bucket never ships as an unlabelled dot.
BUCKET_COLORS = {
    "attorney-workflow": "#b23a48",
    "agent-infrastructure": "#7a5c9e",
    "dev-operations": "#8a6240",
    "personal-assistant": "#4f8a4b",
    "general": "#3f8f8a",
    "market-analysis": "#3d6fa3",
    "web-application": "#d9822b",
    "software-architecture": "#8c8c84",
    "hedera": "#a8a032",
}
FALLBACK = "#555555"

LINK_GROUPS = {
    "works-with": ["use-with", "feeds", "depends-on", "overlaps-with", "about", "use-instead"],
    "provenance": ["copied-from", "distilled-from"],
    "review": ["reviewed-by"],
}

TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Skills graph</title>
<meta name="description" content="A hand-curated graph of __NSKILLS__ agent skills: where each came from and how they work together.">
<script src="https://unpkg.com/vis-network@9.1.9/standalone/umd/vis-network.min.js"></script>
<style>
  :root {
    --paper: #f7f4ec; --panel: #fffdf8; --ink: #1c1b18; --muted: #6b675e;
    --rule: #d8d2c4; --accent: #7b2d26;
    --serif: "Iowan Old Style", "Palatino Linotype", Palatino, Georgia, serif;
    --sans: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif;
  }
  * { box-sizing: border-box; }
  html, body { height: 100%; }
  body { margin: 0; background: var(--paper); color: var(--ink); font: 14px/1.45 var(--sans);
         display: grid; grid-template-columns: 320px 1fr; }
  aside { background: var(--panel); border-right: 1px solid var(--rule); padding: 22px 20px 28px;
          overflow-y: auto; height: 100vh; }
  h1 { font: 600 30px/1.05 var(--serif); margin: 0 0 8px; letter-spacing: -0.01em; }
  h1::after { content: ""; display: block; width: 44px; height: 3px; background: var(--accent); margin-top: 12px; }
  .lede { color: var(--muted); margin: 12px 0 14px; }
  .counts { font-variant-numeric: tabular-nums; margin: 0 0 4px; }
  .counts b { font: 600 18px var(--serif); margin-right: 3px; }
  .counts span { margin-right: 12px; color: var(--muted); }
  a { color: var(--accent); }
  h2 { font: 600 11px var(--sans); text-transform: uppercase; letter-spacing: 0.09em; color: var(--muted);
       margin: 22px 0 8px; padding-top: 14px; border-top: 1px solid var(--rule); }
  ul { list-style: none; margin: 0; padding: 0; }
  li { margin: 3px 0; }
  .sw { display: inline-block; width: 11px; height: 11px; border-radius: 50%; margin-right: 8px; vertical-align: -1px; }
  .sw.sq { border-radius: 2px; background: #56677a; }
  .sw.di { border-radius: 1px; background: #9a968b; transform: rotate(45deg) scale(0.85); }
  .sw.st { border-radius: 0; background: none; width: auto; height: auto; color: #c9a227; font-size: 14px; margin-right: 5px; }
  .n { color: var(--muted); font-variant-numeric: tabular-nums; }
  label { display: flex; gap: 8px; align-items: baseline; margin: 5px 0; cursor: pointer; }
  label small { display: block; color: var(--muted); }
  .line { display: inline-block; width: 22px; height: 0; border-top: 2px solid; vertical-align: 4px; margin-right: 2px; }
  input[type=search] { width: 100%; padding: 8px 10px; border: 1px solid var(--rule); border-radius: 4px;
                       background: #fff; font: inherit; color: inherit; }
  input:focus-visible, a:focus-visible, button:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
  #detail { min-height: 92px; }
  #detail h3 { font: 600 17px/1.2 var(--serif); margin: 0 0 2px; overflow-wrap: anywhere; }
  #detail .kind { color: var(--muted); font-size: 12px; margin-bottom: 6px; }
  #detail p { margin: 6px 0; }
  #detail .risk { font-size: 12px; color: var(--muted); }
  #detail ul { margin-top: 6px; font-size: 13px; }
  #detail button { background: none; border: 0; padding: 0; font: inherit; color: var(--accent); cursor: pointer;
                   text-decoration: underline; text-align: left; overflow-wrap: anywhere; }
  .hint { color: var(--muted); }
  main { position: relative; min-width: 0; }
  #graph { position: absolute; inset: 0; }
  #fit { position: absolute; right: 14px; bottom: 14px; z-index: 2; background: var(--panel); border: 1px solid var(--rule);
         border-radius: 4px; padding: 7px 12px; font: inherit; color: var(--ink); cursor: pointer; }
  noscript p { padding: 20px; }
  @media (max-width: 760px) {
    body { display: block; }
    aside { height: auto; border-right: 0; border-bottom: 1px solid var(--rule); padding: 16px 16px 14px; }
    h1 { font-size: 24px; }
    details.more > summary { cursor: pointer; color: var(--accent); margin-top: 10px; }
    main { height: 72vh; }
  }
  @media (min-width: 761px) { details.more > summary { display: none; } }
</style>
</head>
<body>
<aside>
  <h1>Skills graph</h1>
  <p class="lede">A hand-curated graph of every skill in this library: where each one came from and how they work together. The routing map that agents use is generated from the same data.</p>
  <p class="counts"><b>__NSKILLS__</b><span>skills</span><b>__NSOURCES__</b><span>sources</span><b>__NLINKS__</b><span>links</span></p>
  <p><a href="__REPO__">View the repository</a></p>

  <h2>Find a skill</h2>
  <input type="search" id="q" list="names" placeholder="Type a skill name" aria-label="Find a skill by name">
  <datalist id="names"></datalist>

  <h2>Selected</h2>
  <div id="detail" aria-live="polite"><p class="hint">Click a node, or search above, to see what it is and what it connects to.</p></div>

  <details class="more" open>
    <summary>Legend and filters</summary>
    <h2>Links</h2>
    <label><input type="checkbox" data-group="works-with" checked><span><span class="line" style="border-color:#7b2d26"></span> Works with<small>used together, feeds, depends on, overlaps</small></span></label>
    <label><input type="checkbox" data-group="provenance" checked><span><span class="line" style="border-color:#b9b3a4;border-top-style:dashed"></span> Came from<small>copied or distilled from a source</small></span></label>
    <label><input type="checkbox" data-group="review"><span><span class="line" style="border-color:#c9a227"></span> Reviewed by<small>every skill is reviewed by the owner; off by default to keep the picture readable</small></span></label>

    <h2>Skills by area</h2>
    <ul>__LEGEND__</ul>

    <h2>Other nodes</h2>
    <ul>
      <li><span class="sw di"></span>Source a skill came from <span class="n">__NSOURCES__</span></li>
      <li><span class="sw sq"></span>System a skill depends on <span class="n">__NSYSTEMS__</span></li>
      <li><span class="sw st">&#9733;</span>Reviewer</li>
    </ul>
  </details>
</aside>
<main>
  <div id="graph" role="img" aria-label="Network diagram of the skills library. The same information is listed as tables in the repository README."></div>
  <button id="fit" type="button">Reset view</button>
  <noscript><p>This page needs JavaScript. The same information is listed as tables in the <a href="__REPO__">repository README</a>.</p></noscript>
</main>
<script>
const data = __DATA__;
const bucketColors = __COLORS__;
const linkGroups = __GROUPS__;
const INK = "#1c1b18", MUTED = "#6b675e";
const groupOf = {};
for (const g in linkGroups) for (const t of linkGroups[g]) groupOf[t] = g;
const byId = {};
data.nodes.forEach(n => { byId[n.id] = n; });
const nameOf = n => n.type === "skill" ? n.id : n.name;

const nodes = new vis.DataSet(data.nodes.map(n => {
  const base = { id: n.id, label: nameOf(n), font: { size: 21, color: INK, face: "-apple-system, Segoe UI, Helvetica, Arial, sans-serif", strokeWidth: 4, strokeColor: "#f7f4ec" } };
  if (n.type === "human") return Object.assign(base, { shape: "star", size: 26, color: "#c9a227", hidden: true });
  if (n.type === "source") return Object.assign(base, { shape: "diamond", size: 15, color: "#9a968b" });
  if (n.type === "system") return Object.assign(base, { shape: "square", size: 12, color: "#56677a" });
  const c = bucketColors[(n.buckets || [])[0]] || "__FALLBACK__";
  return Object.assign(base, { shape: "dot", size: 13, color: { background: c, border: c, highlight: { background: c, border: INK }, hover: { background: c, border: INK } } });
}));

const edgeStyle = {
  "works-with": { color: { color: "#7b2d26", highlight: "#7b2d26", hover: "#7b2d26", opacity: 0.75 }, width: 1.6, dashes: false },
  "provenance": { color: { color: "#b9b3a4", highlight: "#6b675e", hover: "#6b675e", opacity: 0.9 }, width: 1, dashes: [4, 4] },
  "review": { color: { color: "#c9a227", highlight: "#c9a227", hover: "#c9a227", opacity: 0.55 }, width: 1, dashes: false }
};
const edges = new vis.DataSet(data.edges.map((e, i) => {
  const g = groupOf[e.type] || "works-with";
  return Object.assign({ id: i, from: e.from, to: e.to, arrows: { to: { enabled: true, scaleFactor: 0.5 } },
    label: g === "works-with" ? e.type.replace(/-/g, " ") : undefined,
    font: { size: 13, color: MUTED, strokeWidth: 3, strokeColor: "#f7f4ec" },
    hidden: g === "review", group: g }, edgeStyle[g]);
}));

const net = new vis.Network(document.getElementById("graph"), { nodes, edges }, {
  layout: { randomSeed: 7 },
  physics: { solver: "forceAtlas2Based",
             forceAtlas2Based: { gravitationalConstant: -70, springLength: 150, springConstant: 0.05, avoidOverlap: 0.8 },
             stabilization: { iterations: 400 } },
  interaction: { hover: true, tooltipDelay: 150, navigationButtons: false, keyboard: false },
  edges: { smooth: { type: "continuous" } }
});
net.once("stabilizationIterationsDone", () => { net.setOptions({ physics: false }); net.fit(); });

document.querySelectorAll("input[data-group]").forEach(box => box.addEventListener("change", () => {
  const g = box.dataset.group;
  edges.update(edges.get({ filter: e => e.group === g }).map(e => ({ id: e.id, hidden: !box.checked })));
  if (g === "review") nodes.update(data.nodes.filter(n => n.type === "human").map(n => ({ id: n.id, hidden: !box.checked })));
}));

const detail = document.getElementById("detail");
function el(tag, text, cls) { const x = document.createElement(tag); if (text) x.textContent = text; if (cls) x.className = cls; return x; }
function show(id) {
  const n = byId[id]; if (!n) return;
  detail.replaceChildren();
  detail.append(el("h3", nameOf(n)));
  const kind = n.type === "skill" ? "Skill · " + (n.buckets || []).join(", ") : n.type === "human" ? "Reviewer" : n.type.charAt(0).toUpperCase() + n.type.slice(1);
  detail.append(el("div", kind, "kind"));
  const body = n.description || n.role || n.location;
  if (body) detail.append(el("p", body));
  if (n.risk) detail.append(el("p", "Trust note: " + n.risk, "risk"));
  const rel = data.edges.filter(e => (e.from === id || e.to === id) && e.type !== "reviewed-by");
  if (rel.length) {
    const ul = el("ul");
    rel.slice(0, 14).forEach(e => {
      const other = e.from === id ? e.to : e.from, li = el("li");
      li.append(el("span", (e.from === id ? e.type.replace(/-/g, " ") + " " : "← " + e.type.replace(/-/g, " ") + " "), "n"));
      const b = el("button", nameOf(byId[other])); b.type = "button"; b.addEventListener("click", () => focusOn(other));
      li.append(b); ul.append(li);
    });
    if (rel.length > 14) ul.append(el("li", "and " + (rel.length - 14) + " more", "n"));
    detail.append(ul);
  }
}
function focusOn(id) {
  if (byId[id].type === "human") { const box = document.querySelector('input[data-group="review"]'); if (!box.checked) box.click(); }
  net.selectNodes([id]); net.focus(id, { scale: 0.8, animation: { duration: 500 } }); show(id);
}
net.on("selectNode", p => show(p.nodes[0]));

const names = document.getElementById("names"), lookup = {};
data.nodes.filter(n => n.type !== "human").forEach(n => { const o = document.createElement("option"); o.value = nameOf(n); names.append(o); lookup[nameOf(n).toLowerCase()] = n.id; });
document.getElementById("q").addEventListener("change", ev => { const id = lookup[ev.target.value.trim().toLowerCase()]; if (id) focusOn(id); });
document.getElementById("fit").addEventListener("click", () => { net.unselectAll(); net.fit({ animation: { duration: 400 } }); });
if (window.matchMedia("(max-width: 760px)").matches) document.querySelector("details.more").removeAttribute("open");
</script>
</body>
</html>
"""


def dump_data(index: dict) -> str:
    """index.json as a JS literal, one node or link per line (merge-friendly)."""

    def js(obj) -> str:
        return json.dumps(obj, ensure_ascii=False).replace("</", "<\\/")

    meta = {k: v for k, v in index.items() if k not in ("nodes", "edges")}
    parts = [f"  {js(k)}: {js(v)}," for k, v in meta.items()]
    parts.append('  "nodes": [')
    parts.append(",\n".join("    " + js(n) for n in index["nodes"]))
    parts.append("  ],")
    parts.append('  "edges": [')
    parts.append(",\n".join("    " + js(e) for e in index["edges"]))
    parts.append("  ]")
    return "{\n" + "\n".join(parts) + "\n}"


def main() -> None:
    index = json.loads((ROOT / "index.json").read_text(encoding="utf-8"))
    nodes = index["nodes"]
    skills = [n for n in nodes if n["type"] == "skill"]
    per_bucket = Counter((n.get("buckets") or ["?"])[0] for n in skills)

    missing = sorted(b for b in per_bucket if b not in BUCKET_COLORS)
    if missing:
        print(f"graph.html: WARNING no colour for bucket(s): {', '.join(missing)} — add to BUCKET_COLORS")

    legend = "".join(
        f'<li><span class="sw" style="background:{BUCKET_COLORS.get(b, FALLBACK)}"></span>{b} <span class="n">{c}</span></li>'
        for b, c in sorted(per_bucket.items(), key=lambda kv: (-kv[1], kv[0]))
    )
    known_types = {t for group in LINK_GROUPS.values() for t in group}
    unknown = sorted({e["type"] for e in index["edges"]} - known_types)
    if unknown:
        print(f"graph.html: WARNING link type(s) not in LINK_GROUPS: {', '.join(unknown)} — drawn as 'works with'")

    html = (
        TEMPLATE.replace("__DATA__", dump_data(index))
        .replace("__COLORS__", json.dumps(BUCKET_COLORS))
        .replace("__GROUPS__", json.dumps(LINK_GROUPS))
        .replace("__FALLBACK__", FALLBACK)
        .replace("__LEGEND__", legend)
        .replace("__REPO__", REPO_URL)
        .replace("__NSKILLS__", str(len(skills)))
        .replace("__NSOURCES__", str(sum(n["type"] == "source" for n in nodes)))
        .replace("__NSYSTEMS__", str(sum(n["type"] == "system" for n in nodes)))
        .replace("__NLINKS__", str(len(index["edges"])))
    )
    (ROOT / "graph.html").write_text(html, encoding="utf-8")
    print(f"graph.html: {len(nodes)} nodes, {len(index['edges'])} edges")


if __name__ == "__main__":
    main()
