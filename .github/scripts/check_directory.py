"""Check the directory lists without making network requests."""
import re
import sys
from pathlib import Path
from urllib.parse import parse_qs, urlsplit


def fail(message):
    sys.exit(f"README.md:{number}: {message}")


names = set()
hosts = set()
headings = []
contents = []
readme = Path("README.md").read_text(encoding="utf-8")
paid = readme.startswith("# Awesome Paid ")
link = re.compile(r"\[([^\]]+)\]\((https://[^\s)]+)\)")
entry = re.compile(r"- " + link.pattern + r" - (.+)\. \(" + link.pattern + r"\)")
section = None
previous = ""
for number, line in enumerate(readme.splitlines(), 1):
    contents.extend(re.findall(r"\]\(#([a-z0-9-]+)\)", line))
    if line.startswith("## "):
        section = line[3:].lower().replace(" ", "-")
        previous = ""
        continue
    if line.startswith("|"):
        fail("use a Markdown bullet for each directory")
    if not line.startswith("- "):
        if previous and line.strip():
            fail("expected a directory bullet")
        continue
    match = entry.fullmatch(line)
    if not match or not section:
        fail("expected '- [Name](URL) - Description. ([Example](URL))' under a heading")
    if not previous:
        headings.append(section)
    if paid and not re.match(r"\$[0-9]+(?:\.[0-9]{2})? · \S", match[3]):
        fail("start the description with the dollar price and a middle dot")
    for _, url in link.findall(line):
        parsed = urlsplit(url)
        params = parse_qs(parsed.query.lower(), keep_blank_values=True)
        if not parsed.hostname or parsed.username is not None or any(
            key.startswith("utm_") or key in {"ref", "aff", "affiliate", "gclid", "fbclid"}
            for key in params
        ):
            fail("use a direct URL without credentials or tracking")
    name = match[1].casefold()
    host = urlsplit(match[2]).hostname.removeprefix("www.")
    if name in names or host in hosts:
        fail(f"duplicate directory: {name}")
    if name < previous:
        fail(f"out of order: {name}")
    previous = name
    names.add(name)
    hosts.add(host)

if not names or contents != headings or len(set(headings)) != len(headings):
    sys.exit("Check the section links, order and directory sections.")
print(f"Checked {len(names)} listings across {len(headings)} sections.")
