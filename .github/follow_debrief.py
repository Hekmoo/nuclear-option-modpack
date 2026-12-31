"""Keeps Debrief in pack.json on the newest version its author has released, pre-releases included.

Run by .github/workflows/debrief.yml in the root of the repo. Changes nothing when the pack is up to date or has no
Debrief. Otherwise it puts the mod's files under files/Debrief/<version>/, rewrites its entry, raises the pack version
and prints the commit message. debrief-state.json remembers the last release, so its zip is downloaded only once.
"""
import datetime
import hashlib
import io
import json
import os
import pathlib
import re
import shutil
import sys
import urllib.parse
import urllib.request
import zipfile

MOD = "Debrief"
API = os.environ.get("DEBRIEF_API", "https://api.github.com/repos/bitrb0/Debrief/releases?per_page=100")
PACK = pathlib.Path("pack.json")
STATE = pathlib.Path(".github/debrief-state.json")


def get(url):
    request = urllib.request.Request(url, headers={"User-Agent": "nuclear-option-modpack"})
    if url.startswith("https://api.github.com/") and os.environ.get("GITHUB_TOKEN"):
        request.add_header("Authorization", "Bearer " + os.environ["GITHUB_TOKEN"])
    with urllib.request.urlopen(request, timeout=60) as response:
        return response.read()


def version_key(tag):
    """0.18.0-beta.2 < 0.18.0-beta.10 < 0.18.0 < 0.18.1; None for tags that are no version."""
    match = re.fullmatch(r"v?(\d+(?:\.\d+)*)(?:-(.+))?", tag)
    if not match:
        return None
    numbers = [int(n) for n in match[1].split(".")]
    while numbers and numbers[-1] == 0:
        numbers.pop()
    suffix = [(0, int(p), "") if p.isdigit() else (1, 0, p) for p in re.findall(r"\d+|[^\d.]+", match[2] or "")]
    return numbers, match[2] is None, suffix


def newest_release():
    releases = [r for r in json.loads(get(API)) if not r["draft"] and version_key(r["tag_name"])]
    if not releases:
        sys.exit("No Debrief release found.")
    release = max(releases, key=lambda r: version_key(r["tag_name"]))
    zips = [a for a in release["assets"] if a["name"].lower().endswith(".zip")]
    if len(zips) != 1:
        sys.exit(f"{release['tag_name']} has {len(zips)} zip files, expected 1.")
    return release, zips[0]


def mod_files(data):
    """The files of the zip's Debrief folder by path; meta.json is left out, NOMM Plus writes its own."""
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        names = [n for n in archive.namelist() if not n.endswith("/")]
        roots = [n[: -len("Debrief.dll")] for n in names if n.endswith("Debrief/Debrief.dll")]
        if len(roots) != 1:
            sys.exit(f"The zip has {len(roots)} Debrief/Debrief.dll, expected 1.")
        files = {n[len(roots[0]):]: archive.read(n) for n in names if n.startswith(roots[0])}
    files.pop("meta.json", None)
    if any(".." in path.split("/") or "\\" in path or ":" in path for path in files):
        sys.exit("The zip has an unsafe path.")
    return files


def content(files):
    return sorted((f["path"], f["sha256"]) for f in files)


def main():
    pack = json.loads(PACK.read_text("utf-8"))
    entry = next((m for m in pack["mods"] if m["id"] == MOD), None)
    if entry is None:
        return

    release, asset = newest_release()
    version = release["tag_name"].removeprefix("v")
    source = {"url": asset["browser_download_url"], "updated": asset["updated_at"]}
    state = json.loads(STATE.read_text("utf-8")) if STATE.exists() else {}
    if (state.get("source") == source and entry["version"] == version
            and content(entry["files"]) == content(state["files"])):
        return

    data = get(asset["browser_download_url"])
    if asset.get("digest") and asset["digest"] != "sha256:" + hashlib.sha256(data).hexdigest():
        sys.exit("The zip does not match the checksum GitHub lists for it.")
    files = mod_files(data)

    # A folder per version: GitHub serves an old copy of a changed file for a few minutes, which fails the checksum.
    folder = pathlib.Path("files", MOD)
    if folder.exists():
        shutil.rmtree(folder)
    listed = []
    for path, blob in sorted(files.items()):
        target = folder / version / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(blob)
        listed.append({
            "path": path,
            "url": urllib.parse.quote(target.as_posix()),
            "sha256": hashlib.sha256(blob).hexdigest(),
            "size": len(blob),
        })

    kind = "pre-release" if release["prerelease"] else "release"
    note = f"Debrief {version} ({kind}, updated automatically). What's new: {release['html_url']}"
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    entry.update(source="files", version=version, files=listed, archive=None)
    pack["version"] += 1
    pack["published"] = now
    pack["changelog"].insert(0, {"version": pack["version"], "date": now, "notes": note})
    # The same layout as NOMM Plus writes, so that its next publish shows only real changes.
    PACK.write_bytes(json.dumps(pack, indent=4, ensure_ascii=False).encode("utf-8"))
    STATE.write_bytes((json.dumps({"source": source, "files": listed}, indent=4) + "\n").encode("utf-8"))
    print(f"Pack v{pack['version']}: Debrief {version} ({kind}, automatic)")


main()
