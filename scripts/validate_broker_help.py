from html.parser import HTMLParser
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]

class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title = False
        self.h1 = False
        self.canonical = False
        self.links = []
        self.in_title = False
        self.in_h1 = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "title":
            self.in_title = True
        if tag == "h1":
            self.in_h1 = True
        if tag == "link" and attrs.get("rel") == "canonical" and attrs.get("href"):
            self.canonical = True
        if tag == "a" and attrs.get("href"):
            self.links.append(attrs["href"])

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
        if tag == "h1":
            self.in_h1 = False

    def handle_data(self, data):
        if self.in_title and data.strip():
            self.title = True
        if self.in_h1 and data.strip():
            self.h1 = True

pages = sorted((ROOT / "brokers").rglob("index.html"))
if len(pages) < 15:
    raise SystemExit(f"Expected broker landing page plus at least 14 articles; found {len(pages)}")

for page in pages:
    parser = PageParser()
    parser.feed(page.read_text(encoding="utf-8"))
    if not parser.title or not parser.h1 or not parser.canonical:
        raise SystemExit(f"Missing title, H1 or canonical URL: {page.relative_to(ROOT)}")
    for href in parser.links:
        if href.startswith("/brokers/"):
            relative = href.lstrip("/")
            target = ROOT / relative
            if href.endswith("/"):
                target = target / "index.html"
            if not target.exists():
                raise SystemExit(f"Broken broker link in {page.relative_to(ROOT)}: {href}")

tree = ET.parse(ROOT / "sitemap.xml")
locs = {node.text for node in tree.findall(".//{*}loc")}
for page in pages:
    relative = page.parent.relative_to(ROOT).as_posix()
    url = "https://help.15dwings.com.ng/" + (relative + "/" if relative != "brokers" else "brokers/")
    if url not in locs:
        raise SystemExit(f"Missing sitemap URL: {url}")

print(f"Validated {len(pages)} broker HTML pages, internal broker links and sitemap entries.")
