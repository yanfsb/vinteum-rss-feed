#!/usr/bin/env python3
"""Generate a shareable OPML file from the blogs.txt registry."""

from __future__ import annotations

import argparse
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


def load_blogs(path: Path) -> list[tuple[str, str, str]]:
    blogs: list[tuple[str, str, str]] = []
    seen_feeds: set[str] = set()
    for line_number, raw_line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        parts = [part.strip() for part in line.split("|")]
        if len(parts) != 3 or not all(parts):
            raise ValueError(f"{path}:{line_number}: expected name|website|feed URL")
        name, website, feed_url = parts
        if not website.startswith(("https://", "http://")) or not feed_url.startswith(("https://", "http://")):
            raise ValueError(f"{path}:{line_number}: website and feed URL must be HTTP(S) URLs")
        if feed_url in seen_feeds:
            raise ValueError(f"{path}:{line_number}: duplicate feed URL: {feed_url}")
        seen_feeds.add(feed_url)
        blogs.append((name, website, feed_url))
    if not blogs:
        raise ValueError(f"{path}: no blogs configured")
    return blogs


def generate_opml(blogs: list[tuple[str, str, str]]) -> bytes:
    root = ET.Element("opml", version="2.0")
    ET.SubElement(root, "head").append(ET.Element("title"))
    root.find("head/title").text = "Vinteum blogs"  # type: ignore[union-attr]
    body = ET.SubElement(root, "body")
    group = ET.SubElement(body, "outline", text="Vinteum", title="Vinteum")
    for name, website, feed_url in blogs:
        ET.SubElement(
            group,
            "outline",
            text=name,
            title=name,
            type="rss",
            xmlUrl=feed_url,
            htmlUrl=website,
        )
    return ET.tostring(root, encoding="utf-8", xml_declaration=True) + b"\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=Path("blogs.txt"))
    parser.add_argument("--output", type=Path, default=Path("site/vinteum.opml"))
    args = parser.parse_args()
    try:
        output = generate_opml(load_blogs(args.input))
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        return 1
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_bytes(output)
    print(f"Generated {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
