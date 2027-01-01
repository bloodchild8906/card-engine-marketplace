# Upload a package

This guide covers local packages submitted to [Card Engine Marketplace](https://github.com/bloodchild8906/card-engine-marketplace). No GitHub release attachment is needed. Studio downloads the files listed in the default branch catalog.

## 1. Prepare a branch

Install Git, Node.js and Python 3.10 or newer. Use a CardEngineStudio checkout containing the marketplace development tool. If you lack write access, fork the marketplace on GitHub and clone your fork instead. The commands assume a fresh checkout. If you have one already, open it, check for unsaved work and start from an up-to-date main.

~~~powershell
git clone https://github.com/bloodchild8906/card-engine-marketplace.git
Set-Location card-engine-marketplace
git switch -c submit/turn-notes
$env:STUDIO = 'D:\CardEngineStudio'
$tool = Join-Path $env:STUDIO 'script-console\dev-tools\marketplace.cjs'
if (!(Test-Path $tool)) { throw 'Select a Studio checkout with the marketplace tool.' }
~~~

Choose an unused lowercase ID of at most 64 letters, digits and hyphens. Start with a letter or digit. Use the same ID in filenames and future updates. Start at 1.0.0. Search the catalog and Studio's built-in tools before adding a plugin. Explain what existing tools cannot do.

## 2. Prepare one package

### Plugin

Put editable files under `src/turn-notes/`. Include plugin.js, plugin.json and optional plugin.css. This example provides a small notes pad with user-selected text export.

**plugin.json**

~~~json
{
  "id": "turn-notes",
  "name": "Turn Notes",
  "version": "1.0.0",
  "description": "Write session notes and save a text file.",
  "author": "Your display name",
  "permissions": ["file:save"]
}
~~~

**plugin.js**

~~~js
const notes = document.createElement('textarea');
notes.setAttribute('aria-label', 'Session notes');
const save = document.createElement('button');
save.textContent = 'Save notes';
const status = document.createElement('p');
status.setAttribute('role', 'status');
save.onclick = async () => {
  try {
    const result = await studio.saveFile({name:'notes.txt', text:notes.value});
    status.textContent = result.ok ? 'Saved' : 'Cancelled';
  } catch (error) {
    status.textContent = error.message;
  }
};
document.getElementById('app').append(notes, save, status);
~~~

~~~powershell
node $tool pack-plugin src/turn-notes plugins
~~~

Try the resulting file through **Marketplace > Installed > Install plugin from file** in a test profile. Check typing, saving, cancelling and reopening. This example keeps unsaved notes in memory only. Request project:read for project data, project:copy for a changed copy and file:save for user-selected exports. Justify each permission. Bundle all dependencies. The plugin limit is 2 MiB.

### Theme

Export the finished theme to `themes/your-id.cengine-theme` (3 MiB maximum). Include the protected login layout and project startup splash inside the package. Add a combined preview of login, splash and the Home dashboard of an open project. Keep Welcome locked. Label conceptual previews. Include a palette and document how the theme was built. Follow the [gallery](themes.md) for examples.

### Project template

Export a clean starter to `templates/your-id.cengine-project` (16 MiB maximum). Remove personal data and private assets. Create a new project from the export, save, reopen, and walk through a sample turn. Explain what runs automatically and which steps require manual play. Include a guide like [these playtests](playtests.md).

## 3. Index and check

~~~powershell
node $tool index .
if ($LASTEXITCODE) { throw 'Fix the package before continuing.' }
~~~

Open cengine-marketplace.json and find the new ID. Add a short description, author, redistribution license, tags and a preview path where applicable. Plugin names, descriptions, permissions and authors come from the package. Use up to eight short tags. Save previews under previews/ as lowercase PNG, JPEG or WebP filenames, each at most 512 KiB. Use a relative path such as `previews/turn-notes.png`. Include minStudio only when you know the minimum compatible version.

~~~powershell
node $tool index .
if ($LASTEXITCODE) { throw 'Index failed.' }
python -I tools/check_submission.py
if ($LASTEXITCODE) { throw 'Submission checks failed.' }
git status --short
git diff -- cengine-marketplace.json
~~~

The indexer calculates bytes and SHA-256. For updates, raise the plugin version before packing. The indexer bumps changed theme and template patch versions. Preserve the same ID and inspect the final version. Do not run build.py for a standalone package. It rebuilds the maintained collections. Their [authoring guide](authoring.md) covers that workflow.

## 4. Upload and request review

For the example plugin, stage its source, archive and listing. Add your actual guide, tests, license and preview paths if applicable.

~~~powershell
git add -- src/turn-notes plugins/turn-notes.cengine-plugin cengine-marketplace.json
git diff --cached --stat
git diff --cached --check
git commit -m "Submit Turn Notes 1.0.0"
git push -u origin submit/turn-notes
~~~

Open [New pull request](https://github.com/bloodchild8906/card-engine-marketplace/compare), choose the marketplace main branch as base and your submission branch as compare. For a fork, choose compare across forks. Complete the submission form, attach evidence and request a maintainer review. To address feedback, commit fixes and push to the same branch. Repack and reindex whenever package bytes change.

**Using GitHub Desktop** works too. After preparing and checking files locally, select the repository, review the changed files, commit only the submission, publish the branch and choose Create Pull Request. Use the same review form.

## 5. Confirm publication

After merge, refresh Marketplace in Studio. Check the listed version, installation, launch or application, and removal using a test profile. A stale listing can take several minutes to refresh. If the item is absent, confirm the default branch contains both the catalog entry and the exact file path. For checksum errors, reindex the intended package and submit a correction through review.

## Product artwork and detail pages

Publish a distinct cover PNG under `previews/<id>-cover.png` (up to 512 KiB), linked as `preview` in the catalogue. Include an icon under `icons/<id>.png`. Keep screenshots separate from cover artwork. A native `details/<id>.json` uses format `cengine-item-details-v1` with an about text, labelled screenshot paths, optional version changes and HTTPS links. Studio loads this file when the customer opens Details. Add a Markdown product page under `details/<id>.md` and link it from the catalogue index.
