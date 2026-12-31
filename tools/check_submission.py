"""Check local marketplace submissions without executing their scripts."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import zipfile

CATALOG = "cengine-marketplace.json"
TYPES = {"theme": ("theme", 3), "plugin": ("plugin", 2), "template": ("project", 16)}
PERMISSIONS = {"project:read", "project:copy", "file:save"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def version(value):
    require(re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", value), "use a numeric major.minor.patch version")
    return tuple(map(int, value.split(".")))


def digest(data):
    return hashlib.sha256(data).hexdigest()


def local(root, name, limit):
    path = root / name
    require(not path.is_symlink() and path.resolve().is_relative_to(root), "invalid path")
    require(path.is_file() and 0 < path.stat().st_size <= limit, f"missing, empty or oversized file {name}")
    return path


def check(root, base=None):
    root = Path(root).resolve()
    doc = json.loads(local(root, CATALOG, 1024**2).read_bytes())
    require(doc["format"] == "cengine-marketplace-v1" and 0 < len(doc["items"]) <= 500, "invalid catalog")
    old = {r["id"]: r for r in json.loads(Path(base).read_bytes())["items"]} if base else {}
    seen = set()
    files = set()
    for row in doc["items"]:
        key = row["id"]
        kind = row["type"]
        require(re.fullmatch("[a-z0-9][a-z0-9-]{0,63}", key) and key not in seen, f"invalid or duplicate ID {key}")
        seen.add(key)
        require(kind in TYPES and "repository" not in row, f"{key} needs a local package")
        suffix, mib = TYPES[kind]
        name = f"{kind}s/{key}.cengine-{suffix}"
        require(row["file"] == name, f"{key} expected {name}")
        files.add(name)
        path = local(root, name, mib * 1024**2)
        require(path.stat().st_size == row["size"] and digest(path.read_bytes()) == row["sha256"], f"{key} reindex changed bytes")
        current = version(row["version"])
        if key in old:
            prior = old[key]
            previous = version(prior["version"])
            require(prior["type"] == kind, f"{key} changed type")
            require(current >= previous and (prior["sha256"] == row["sha256"] or current > previous), f"{key} increase the version")
        if "preview" in row:
            require(re.fullmatch(r"previews/[a-z0-9._-]+\.(png|jpe?g|webp)",row["preview"]), f"{key} invalid preview path")
            local(root,row["preview"],512*1024)
        page = root / f"details/{key}.json"
        if page.exists():
            for shot in json.loads(page.read_bytes()).get("screenshots", []):
                require(re.fullmatch(rf"details/{key}/[a-z0-9._-]+\.(png|jpe?g|webp)", shot["file"]), f"{key} invalid screenshot path")
                local(root, shot["file"], 1024**2)
        with zipfile.ZipFile(path) as z:
            require(sum(i.file_size for i in z.infolist()) <= mib*1024**2, f"{key} oversized archive")
            require(len(set(z.namelist())) == len(z.namelist()), f"{key} duplicate entries")
            raw = z.read("manifest.json")
            require(digest(raw) == z.read("manifest.sha256").decode().strip(), f"{key} invalid manifest digest")
            manifest = json.loads(raw)
            require(manifest["format"] == "card-engine-portable-package-v1" and manifest["kind"] == kind, f"{key} wrong package type")
            payload = manifest["payload"]
            if kind == "plugin":
                for field in ("id","version","name","permissions"):
                    require(row[field] == payload[field], f"{key} plugin {field} mismatch")
                require(set(row["permissions"]) <= PERMISSIONS and (payload.get("script", "").strip() or payload.get("contributes")), f"{key} check permissions and script")
                require(row.get("adds") or not (payload.get("contributes") or payload.get("details")), f"{key} index again: older Studio versions need the adds field to leave it out")
            elif kind == "theme":
                require(payload["name"] == row["name"] and payload.get("login") and payload.get("splash") and row.get("preview"), f"{key} include login, splash and preview")
            else:
                require(payload["template"]["name"] == row["name"], f"{key} template name mismatch")
    disk = {p.relative_to(root).as_posix() for kind in TYPES for p in (root/(kind+"s")).rglob("*.cengine-*")}
    require(disk == files, f"unlisted or missing packages {disk ^ files}")
    for key in sorted(old.keys()-seen):
        print("Review removal of",key)
    print(len(seen),"packages passed static checks")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--root",default=".")
    parser.add_argument("--base",help="previous catalog JSON")
    args = parser.parse_args()
    check(args.root,args.base)
