"""Check local links, anchors and downloads in the generated site."""

from html.parser import HTMLParser
from pathlib import Path
import sys
from urllib.parse import unquote, urljoin, urlsplit


ROOT = Path(__file__).resolve().parents[1] / "site"
BASE_PATH = "/claude-course/"


class PageLinks(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.anchors = set()
        self.links = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.anchors.add(attrs["id"])
        if tag == "a" and attrs.get("name"):
            self.anchors.add(attrs["name"])
        attribute = "href" if tag in {"a", "link"} else "src"
        if tag in {"a", "link", "script", "img", "iframe", "source"}:
            if attrs.get(attribute):
                self.links.append(attrs[attribute])


def main():
    if not (ROOT / "index.html").is_file():
        sys.exit("Bygg sidan med mkdocs build innan länkarna kontrolleras.")
    pages = {}
    for path in ROOT.rglob("*.html"):
        parser = PageLinks()
        parser.feed(path.read_text(encoding="utf-8"))
        pages[path.resolve()] = parser
    errors = []
    checked = 0
    for page, parser in pages.items():
        page_url = "/" + page.relative_to(ROOT).as_posix()
        for link in parser.links:
            original = urlsplit(link)
            if original.scheme or original.netloc:
                continue
            resolved = urlsplit(urljoin(page_url, link))
            path = unquote(resolved.path)
            if path.startswith(BASE_PATH):
                path = "/" + path[len(BASE_PATH):]
            target = (ROOT / path.lstrip("/")).resolve()
            if not target.is_relative_to(ROOT.resolve()):
                errors.append(f"{page.name}: länk utanför webbplatsen: {link}")
                continue
            if target.is_dir():
                target /= "index.html"
            if not target.is_file():
                errors.append(f"{page.name}: fil saknas: {link}")
            elif resolved.fragment and target in pages:
                if unquote(resolved.fragment) not in pages[target].anchors:
                    errors.append(f"{page.name}: ankare saknas: {link}")
            checked += 1
    if errors:
        sys.exit("\n".join(errors))
    print(f"Kontrollerade {checked} interna länkar i {len(pages)} HTML-filer.")


if __name__ == "__main__":
    main()
