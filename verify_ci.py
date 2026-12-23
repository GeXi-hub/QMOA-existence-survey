#!/usr/bin/env python3
"""Repository integrity and selected finite checks; not peer review, proof of
every theorem, or certification of worldwide priority. No network requests.
Python assertions must be enabled. Frozen archives are checked internally,
never against files from the mutable main branch.
"""
from pathlib import Path, PurePosixPath
from urllib.parse import urlparse, unquote
import csv
import hashlib
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parent

def digest(data):
    return hashlib.sha256(data).hexdigest()

def require(condition, message):
    if not condition:
        raise ValueError(message)

def safe_path(name):
    require(isinstance(name, str) and name and '\\' not in name,
            f"Invalid path: {name!r}")
    p = PurePosixPath(name)
    require(not p.is_absolute() and '..' not in p.parts
            and not p.parts[0].endswith(':'),
            f"Unsafe path: {name!r}")
    return p

def local_file(name, base=ROOT):
    p = base / safe_path(name)
    require(p.is_file() and p.resolve().is_relative_to(base.resolve()),
            f"Missing or non-local file: {name}")
    return p

def archive(name, sha256):
    p = local_file(name)
    require(digest(p.read_bytes()) == sha256,
            f"Frozen ZIP SHA-256 mismatch: {name}")
    with zipfile.ZipFile(p) as z:
        files = [x.filename for x in z.infolist() if not x.is_dir()]
        require(len(files) == len(set(files)), "Duplicate ZIP member")
        for f in files:
            safe_path(f)
        manifests = [f for f in files if PurePosixPath(f).name == 'SHA256SUMS']
        require(len(manifests) == 1, "Expected exactly one internal SHA256SUMS")
        manifest = manifests[0]
        folder = PurePosixPath(manifest).parent
        listed = set()
        for line in z.read(manifest).decode('utf-8').splitlines():
            if not line.strip():
                continue
            match = re.fullmatch(r'([0-9a-fA-F]{64})[ 	]+\*?(.+)', line)
            require(match, f"Malformed internal manifest entry: {line!r}")
            expected, relative = match.groups()
            member = str(folder / safe_path(relative))
            require(member not in listed, f"Duplicate manifest path: {member}")
            require(member in files, f"Missing ZIP member: {member}")
            require(digest(z.read(member)) == expected.lower(),
                    f"ZIP member checksum mismatch: {member}")
            listed.add(member)
        require(set(files) - {manifest} == listed,
                "Frozen ZIP manifest does not account for every payload file")
    print(f"PASS: pinned frozen ZIP {name}; {len(listed)} internal SHA-256 entries.",
          flush=True)

def run(script, *args, timeout=120):
    p = local_file(script)
    print(f"Running: {script} {' '.join(args)}", flush=True)
    subprocess.run([sys.executable, '-B', str(p), *args], cwd=ROOT,
                   check=True, timeout=timeout)

def csv_rows(name):
    with local_file(name).open(encoding='utf-8-sig', newline='') as f:
        rows = list(csv.DictReader(f))
    require(rows and all(None not in r for r in rows), f"Invalid CSV: {name}")
    return rows

def unique(rows, keys, name):
    ids = [tuple(row[k] for k in keys) for row in rows]
    require(all(all(v is not None and str(v).strip() for v in i) for i in ids)
            and len(ids) == len(set(ids)), f"Missing or duplicate ID: {name}")

def sitemap(folder, public_url):
    base = ROOT / folder
    ns = {'s': 'http://www.sitemaps.org/schemas/sitemap/0.9'}
    tree = ET.parse(local_file('sitemap.xml', base))
    urls = [n.text for n in tree.findall('s:url/s:loc', ns)]
    require(urls and len(urls) == len(set(urls)), "Empty/duplicate sitemap")
    require(public_url in urls, "Website homepage missing from sitemap")
    for url in urls:
        require(url and url.startswith(public_url),
                f"Sitemap URL outside site: {url}")
        suffix = unquote(url[len(public_url):])
        require(not urlparse(url).query and not urlparse(url).fragment,
                f"Unexpected sitemap query/fragment: {url}")
        local_file(suffix or 'index.html', base)
    print(f"PASS: sitemap syntax and {len(urls)} local targets (not indexing).")

def certificate_payload(name):
    data = json.loads(local_file(name).read_text(encoding='utf-8'))
    count = 0
    for group in data['packages'].values():
        files = group.get('files', group)
        for filename, record in files.items():
            require(safe_path(filename).name == filename,
                    f"Invalid embedded filename: {filename}")
            require(digest(record['text'].encode('utf-8')) == record['sha256'],
                    f"Embedded payload checksum mismatch: {filename}")
            count += 1
    require(count > 0, 'No embedded certificate files')
    print(f"PASS: {count} embedded certificate payload checksums.")

if not __debug__:
    raise RuntimeError("Python assertions must be enabled")

sitemap('.', 'https://gexi-hub.github.io/QMOA-existence-survey/')
run('validate_catalog.py')
for name in ('METHOD.md', 'CONTRIBUTING.md', 'REVIEW_LOG.md'):
    local_file(name)
print("Scope: catalogue structure, ID uniqueness, CSV/JSON agreement, URL syntax, "
      "sitemap local targets and maintenance document presence.")
print("Does not verify source accessibility, literature claims or originality.")

run('verify_literature_points.py')
