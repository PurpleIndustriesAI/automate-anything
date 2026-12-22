"""Validate the original docs/brand/skill without running any integration."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
from xml.etree import ElementTree as ET
import json
import re

base = Path(__file__).resolve().parent.parent

class Index(HTMLParser):
    def __init__(self):
        super().__init__()
        self.paths = []
        self.alts = []

    def handle_starttag(self, tag, attrs):
        fields = dict(attrs)
        if tag == "a":
            self.paths.append(fields["href"])
        if tag == "img":
            self.paths.append(fields["src"])
            self.alts.append(fields["alt"])

def local_link(parent, reference, current_file=None):
    u = urlsplit(reference)
    if u.scheme:
        assert u.scheme == "https"
        return 0
    if not u.path and not (u.fragment and current_file):
        return 0
    candidate = (parent / unquote(u.path)).resolve() if u.path else current_file.resolve()
    candidate.relative_to(base)
    assert candidate.is_file(), reference
    if u.fragment and candidate.suffix.lower() == ".md":
        slugs = {re.sub(r"[^a-z0-9 _-]", "", line.lower()).replace(" ", "-")
                 for line in re.findall(r"^#{1,6}\s+([^\n]+)$", candidate.read_text(encoding="utf-8"), re.M)}
        assert u.fragment in slugs, reference
    return 1

def contrast(color):
    values = [int(color[i:i+2], 16) / 255 for i in (1, 3, 5)]
    linear = [x/12.92 if x <= 0.04045 else ((x+0.055)/1.055)**2.4 for x in values]
    return .2126*linear[0] + .7152*linear[1] + .0722*linear[2]

links = 0
idx = Index()
idx.feed((base/"INDEX.html").read_text(encoding="utf-8"))
links += sum(local_link(base, x) for x in idx.paths)
assert len(idx.paths) == 23 and idx.alts == ["Automate Anything by Purple Industries", "MIT license, 25 offline tests, source preview"]
for p in base.rglob("*.md"):
    t = p.read_text(encoding="utf-8")
    assert not set(t).intersection({"—", "–"})
    links += sum(local_link(p.parent, x, p) for x in re.findall(r"\]\(([^)]+)\)", t))
    embedded = Index()
    embedded.feed(t)
    links += sum(local_link(p.parent, x, p) for x in embedded.paths)
canvas = json.loads((base/"wiki/Automate_Anything.canvas").read_bytes())
nodes = {x["id"] for x in canvas["nodes"]}
assert len(nodes) == len(canvas["nodes"]) == 8
assert len(canvas["edges"]) == 7
for n in canvas["nodes"]:
    links += local_link(base, n["file"])
for e in canvas["edges"]:
    assert {e["fromNode"], e["toNode"]} <= nodes
p = base/"skills/automate-anything/SKILL.md"
text = p.read_text(encoding="utf-8")
fm = re.match(r"\A---\nname: ([a-z0-9-]+)\ndescription: ([^\n]+)\nlicense: MIT\n---\n", text)
assert fm and fm[1] == p.parent.name and len(fm[2]) > 30 and len(text.splitlines()) < 50
assert not re.search(r"\]\(|\bhttps?://|\.\./|<script", text, re.I)
assert (p.parent/"LICENSE").read_bytes() == (base/"LICENSE").read_bytes()
manifest = json.loads((base/"docs/Branding.json").read_bytes())
assert manifest["project"] == manifest["window_title"] == "Automate Anything"
assert manifest["repository_slug"] == "automate-anything"
assert manifest["preferred_presentation"]["status"] == "proposal_only"
assert manifest["preferred_presentation"]["uses_upstream_code"] is False
assert manifest["fallback"]["status"] == "available as text"
assert len(manifest["assets"]) == 4
assert (base/"VERSION").read_text(encoding="ascii").strip() == "0.1.0"
assert not (base/".github").exists() and not (base/".git").exists()
ns = "{http://www.w3.org/2000/svg}"
colors = set()
for asset in manifest["assets"]:
    p = (base/"docs"/asset["path"]).resolve()
    p.relative_to(base)
    root = ET.parse(p).getroot()
    assert root.tag == ns+"svg" and root.get("role") == "img" and asset["license"] == "MIT"
    assert root.find(ns+"title").text and root.find(ns+"desc").text and asset["alt"]
    ids = {elem.get("id") for elem in root.iter() if elem.get("id")}
    assert set(root.get("aria-labelledby").split()) <= ids
    for elem in root.iter():
        assert elem.tag in {ns+n for n in ("svg","title","desc","rect","path","g","circle","text")}
        for key, value in elem.attrib.items():
            assert not (key.startswith("on") or "href" in key or "url(" in value)
            if re.fullmatch(r"#[a-fA-F0-9]{6}", value):
                colors.add(value)
for pair in manifest["contrast"]:
    assert {pair["foreground"],pair["background"]} <= colors
    a, b = sorted([contrast(pair["foreground"]), contrast(pair["background"])])
    assert (b+.05)/(a+.05) >= pair["minimum"]
fx = json.loads((base/"fixtures/Neutral_Cases.json").read_bytes())
assert fx["synthetic"] is True and len(fx["cases"]) == 5
assert len({x["case_id"] for x in fx["cases"]}) == 5
print(f"PASS: {links} local document/map links, self-contained skill shape, 4 local SVGs, 3 contrast pairs and 5 neutral fixtures")
