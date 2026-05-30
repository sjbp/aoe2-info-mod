#!/usr/bin/env python3
"""
Package the mod for distribution. Produces two zips in dist/:

  - SpiesMarketIntel-website.zip : the 'resources' tree at the archive ROOT (+ info.json).
    This is the layout the ageofempires.com mod uploader expects (NO wrapping folder).
  - SpiesMarketIntel-local.zip   : the whole mod folder, for sharing a drop-in copy that
    someone can extract straight into their mods/local/ directory.

Run:  python3 tools/package.py   (run tools/build_mod.py first so the strings file exists)
"""
import os
import zipfile

HERE = os.path.dirname(__file__)
MOD_DIR = os.path.abspath(os.path.join(HERE, "..", "mod", "SpiesMarketIntel"))
DIST = os.path.abspath(os.path.join(HERE, "..", "dist"))
SKIP = {".DS_Store", "THUMBNAIL.txt"}  # placeholder note, not shipped


def files_under(root):
    for base, _dirs, names in os.walk(root):
        for n in sorted(names):
            if n in SKIP:
                continue
            yield os.path.join(base, n)


def build_website_zip():
    out = os.path.join(DIST, "SpiesMarketIntel-website.zip")
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for path in files_under(MOD_DIR):
            z.write(path, os.path.relpath(path, MOD_DIR))  # resources/..., info.json at root
    return out


def build_local_zip():
    out = os.path.join(DIST, "SpiesMarketIntel-local.zip")
    parent = os.path.dirname(MOD_DIR)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for path in files_under(MOD_DIR):
            z.write(path, os.path.relpath(path, parent))  # SpiesMarketIntel/...
    return out


def main():
    os.makedirs(DIST, exist_ok=True)
    for fn in (build_website_zip, build_local_zip):
        out = fn()
        print("wrote {} ({} bytes)".format(os.path.relpath(out, os.path.join(HERE, "..")), os.path.getsize(out)))


if __name__ == "__main__":
    main()
