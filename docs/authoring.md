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

The builder uses the original Copper Table and Harvest Market packages as schema examples. Keep those files available. The index command reads the packages through Studio's parsers and sorts the catalog. Verification checks listed sizes, digests, previews and archive integrity, then runs the twelve report functions against the packaged projects.

## Add a report

Add a metadata tuple to the first loop in build.py and a matching lowercase, hyphenated file in src. For example, a Card Names report with columns ID|Name can use the following body.

~~~js
for(const card of cards) rows.push([card.id,title(card)]);
~~~

The shared report.js supplies cards, decks, entries, type and ID maps, search, safe text rendering and CSV export. Keep the number of cells equal to the header count. Add an assertion in src/test.cjs and run the commands above. Test Run, Refresh, filter, save and cancel in Studio before release.

## Add a palette or starter

Add a unique name and six-digit hex values to the palette list. Check text against surfaces and focus against selection in the generated preview and Studio. For a starter, supply two groups with four unique single-word names each. Keep the stat distinct from name, category and cost. Review the generated playtest table and open a fresh project to inspect bindings.

## Release checklist

Use unique stable IDs. The generator defaults to version 1.0.0 for new content. When revising an existing package, set its next version in the builder for both the listing and plugin payload before rebuilding. Review generated diffs, especially version numbers and permissions. Commit sources, documentation, previews, package bytes and catalog together. Publish to the default branch only after review.
