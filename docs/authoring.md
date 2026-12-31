# Authoring and verification

Use Python 3.10 or later with Pillow, Node.js and Windows with Segoe UI installed. Work from the marketplace repository root. Set STUDIO to a Studio checkout containing the marketplace development tool.

~~~powershell
python -m pip install Pillow playwright
python -m playwright install chromium
python build.py
node "$env:STUDIO\script-console\dev-tools\marketplace.cjs" index .
python gallery.py
python verify.py
git diff --stat
~~~

The builder uses the original Copper Table and Harvest Market packages as schema examples. Keep those files available. The index command reads the packages through Studio's parsers and sorts the catalog. Verification checks listed sizes, digests, previews and archive integrity, then runs the twenty report functions against the packaged projects.

## Add a report

Add a metadata tuple to the first loop in build.py and a matching lowercase, hyphenated file in src. For example, a Card Names report with columns ID|Name can use the following body.

~~~js
for(const card of cards) rows.push([card.id,title(card)]);
~~~

The shared report.js supplies cards, decks, entries, type and ID maps, search, safe text rendering and CSV export. Keep the number of cells equal to the header count. Add an assertion in src/test.cjs and run the commands above. Test Run, Refresh, filter, save and cancel in Studio before release.

## Add a palette or starter

Add a unique name and six-digit hex values to the palette list. Check text against surfaces and focus against selection in the generated preview and Studio. For a starter, supply two groups with four unique single-word names each. Keep the stat distinct from name, category and cost. Review the generated playtest table and open a fresh project to inspect bindings.

## Plugins that add to Studio

Table Kit adds controls to Screen Designer and Lantern Welcome changes the welcome screen. Their source is in the Studio repository, in `script-console/dev-tools/marketplace-example`. Pack them there, copy the files to `plugins`, then index. The index writes `details/<id>.json` with its screenshots and an `adds` field. Studio versions that cannot use such a plugin skip it because of that field, and still show every other item.

## Set a license

`node tools/license.cjs <license> --dry-run` shows how many items change. Without `--dry-run` it writes the license to the listing. `--author "Marketplace Toolkit"` limits it to one author. Packages stay the same, so no version goes up. Ask the owner which license to use.

## Items that come with Studio

`tools/builtins.cjs` copies Studio's starter games, writes the three project types that exist only in Studio's code, and packs Harbor Ink with its previews. Run it again after a Studio release changes them, then index.

~~~powershell
node tools/builtins.cjs $env:STUDIO
node "$env:STUDIO\script-console\dev-tools\marketplace.cjs" index .
node tools/downloads.cjs
node tools/install-all.cjs $env:STUDIO
~~~

`tools/downloads.cjs` refreshes the [download list](downloads.md). `tools/install-all.cjs` installs, uses and removes every item one at a time with Studio's own marketplace code. It reads this folder, so it also works before publishing.

## Release checklist

Use unique stable IDs. The generator defaults to version 1.0.0 for new content. When revising an existing package, set its next version in the builder for both the listing and plugin payload before rebuilding. Review generated diffs, especially version numbers and permissions. Commit sources, documentation, previews, package bytes and catalog together. Publish to the default branch only after review.
