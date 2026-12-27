"""Check the directory tables without making network requests."""
import re
import sys
from pathlib import Path
from urllib.parse import parse_qs, urlsplit


def fail(message):
    sys.exit(f"README.md:{number}: {message}")


rows = set()
hosts = set()
headings = []
contents = []
readme = Path("README.md").read_text(encoding="utf-8")
columns = 4 if readme.startswith("# Awesome Paid ") else 3
link = re.compile(r"\[([^\]]+)\]\((https://[^\s)]+)\)")
section = None
for number, line in enumerate(readme.splitlines(), 1):
    contents.extend(re.findall(r"\]\(#([a-z0-9-]+)\)", line))
    if line.startswith("## "):
        section = line[3:].lower().replace(" ", "-")
        continue
    if not line.startswith("|"):
        continue
    if not line.endswith("|") or line.count("|") != columns + 1:
        fail(f"expected {columns} columns")
    cells = [cell.strip() for cell in line.split("|")[1:-1]]
    if cells[0] == "Directory":
        headings.append(section)
        previous = ""
        continue
    if cells[0] == "---":
        continue
    entry = link.fullmatch(cells[0])
    if not entry or not link.fullmatch(cells[-1]) or not cells[-2]:
        fail("include a directory link, instructions and an example or policy link")
    if not headings or section != headings[-1]:
        fail("missing table heading")
    if columns == 4 and not re.fullmatch(r"\$[0-9]+(?:\.[0-9]{2})?", cells[1]):
        fail("use a dollar amount for the price")
    for _, url in link.findall(line):
        parsed = urlsplit(url)
        params = parse_qs(parsed.query.lower(), keep_blank_values=True)
        if not parsed.hostname or parsed.username is not None or any(
            key.startswith("utm_") or key in {"ref", "aff", "affiliate", "gclid", "fbclid"}
            for key in params
        ):
            fail("use a direct URL without credentials or tracking")
    name = entry[1].casefold()
    host = urlsplit(entry[2]).hostname.removeprefix("www.")
    if name in rows or host in hosts:
        fail(f"duplicate directory: {name}")
    if name < previous:
        fail(f"out of order: {name}")
    previous = name
    rows.add(name)
    hosts.add(host)

if not rows or contents != headings or len(set(headings)) != len(headings):
    sys.exit("Check the section links, order and directory tables.")
print(f"Checked {len(rows)} listings across {len(headings)} tables.")
