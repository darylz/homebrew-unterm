"""Refresh both Homebrew packages from GitHub's latest stable release."""

import json
import re
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
API = "https://api.github.com/repos/zhitongblog/unterm/releases/latest"
DOWNLOAD = "https://github.com/zhitongblog/unterm/releases/download/"
VERSION = re.compile(r'^  version "([0-9]+(?:\.[0-9]+){1,2})"$', re.M)
URL = re.compile(r'^ +url "([^"]+)"', re.M)
SHA = re.compile(r'^ +sha256 "([a-f0-9]{64})"$', re.M)


def refresh(release, root=ROOT):
    tag = release["tag_name"]
    if release["draft"] or release["prerelease"] or not re.fullmatch(r"v\d+(?:\.\d+){1,2}", tag):
        raise ValueError("Expected a stable vX.Y or vX.Y.Z release")
    version = tag[1:]
    assets = {a["browser_download_url"]: a.get("digest") for a in release["assets"]}
    changes = {}
    for directory, count in (("Casks", 1), ("Formula", 2)):
        path = root / directory / "unterm.rb"
        original = path.read_text()
        old, = VERSION.findall(original)
        if tuple(map(int, version.split("."))) < tuple(map(int, old.split("."))):
            raise ValueError(f"Refusing downgrade from {old} to {version}")
        updated = VERSION.sub(f'  version "{version}"', original)
        urls = URL.findall(updated)
        matches = list(SHA.finditer(updated))
        if len(matches) != count or len(urls) != count:
            raise ValueError(f"Unexpected package layout in {path}")
        for template, match in zip(urls, matches):
            url = template.replace("#{version}", version)
            digest = assets.get(url)
            if not url.startswith(f"{DOWNLOAD}{tag}/") or not re.fullmatch(r"sha256:[a-f0-9]{64}", digest or ""):
                raise ValueError(f"Missing asset or invalid SHA-256 for {url}")
            if old == version and match[1] != digest[7:]:
                raise ValueError(f"Checksum changed for existing release asset {url}")
            start, end = match.span(1)
            updated = updated[:start] + digest[7:] + updated[end:]
        if updated != original:
            changes[path] = updated

    # Validate every platform before writing either package.
    for path, contents in changes.items():
        path.write_text(contents)
    return tag, len(changes)


if __name__ == "__main__":
    with urlopen(API, timeout=30) as response:
        tag, count = refresh(json.load(response))
    print(f"Unterm {tag}, updated {count} files")
