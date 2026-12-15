"""Refresh only the version and SHA of the Vinyl Tone cask."""
import hashlib
import json
import os
from pathlib import Path
import re
import urllib.request

REPO = "EugeneFender/vinyl-tone"
CASK = Path(__file__).resolve().parents[1] / "Casks/vinyl-tone.rb"
VERSION = r"[0-9]+\.[0-9]+(?:\.[0-9]+)?"
URL = "https://api.github.com/repos/" + REPO + "/releases?per_page=100"


def key(version):
    nums = tuple(map(int, version.split(".")))
    return nums + (0,) * (3 - len(nums))


def release(releases):
    candidates = []
    for item in releases:
        tag = item["tag_name"]
        if item["draft"] or item["prerelease"] or not re.fullmatch("v" + VERSION, tag):
            continue
        version = tag[1:]
        name = f"VinylTone-{version}.dmg"
        for asset in item["assets"]:
            if asset["name"] == name and asset["state"] == "uploaded":
                candidates.append((version, asset))
    if not candidates:
        raise ValueError("No published stable macOS DMG found")
    return max(candidates, key=lambda pair: key(pair[0]))


def download_hash(url):
    # Unauthenticated public asset download. Never forward a repository token.
    digest = hashlib.sha256()
    with urllib.request.urlopen(url, timeout=60) as response:
        for block in iter(lambda: response.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def refresh(source, releases, download=download_hash):
    old = re.search(r'^  version "(' + VERSION + r')"$', source, re.M)[1]
    previous = re.search(r'^  sha256 "([a-f0-9]{64})"$', source, re.M)[1]
    version, asset = release(releases)
    if key(version) < key(old):
        raise ValueError("Refusing a downgrade")
    url = f"https://github.com/{REPO}/releases/download/v{version}/VinylTone-{version}.dmg"
    if asset["browser_download_url"] != url:
        raise ValueError("Unexpected asset URL")
    checksum = asset.get("digest") or ""
    if not re.fullmatch("sha256:[a-f0-9]{64}", checksum):
        raise ValueError("Missing GitHub asset digest")
    if key(version) == key(old):
        if checksum != "sha256:" + previous:
            raise ValueError("Published DMG changed without a version bump")
        return source
    digest = download(url)
    if "sha256:" + digest != checksum:
        raise ValueError("Downloaded DMG differs from GitHub digest")
    return source.replace(f'version "{old}"', f'version "{version}"', 1).replace(previous, digest, 1)


if __name__ == "__main__":
    headers = {"Accept": "application/vnd.github+json"}
    if os.getenv("GH_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GH_TOKEN"]
    with urllib.request.urlopen(urllib.request.Request(URL, headers=headers), timeout=30) as response:
        releases = json.load(response)
    source = CASK.read_text()
    updated = refresh(source, releases)
    if updated != source:
        CASK.write_text(updated)
        print("Updated to", release(releases)[0])
    else:
        print("Already current:", release(releases)[0])
