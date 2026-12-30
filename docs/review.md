# Marketplace review and release

A contributor prepares the package. A maintainer other than the author reviews the exact commit. The release maintainer merges and verifies the published item. Record each decision on the pull request.

## Review queue

| Stage | Owner | Advance when |
| --- | --- | --- |
| Submitted | Author | Source, package, catalog, rights and test evidence are present |
| Triage | Maintainer | ID is available, scope is clear and the proposal adds a distinct capability |
| Technical review | Reviewer | Static checks, source comparison and Studio indexing pass |
| Studio test | Reviewer | Applicable acceptance scenarios below pass |
| Approved | Independent maintainer | No outstanding blockers and the latest commit is approved |
| Published | Release maintainer | Main contains the reviewed files and Studio installs the intended version |

Request changes for specific fixable defects. Give a reproduction step and a pass condition. Decline submissions with unresolved distribution rights, deceptive behavior or no distinct use case. Explain the reason. A new commit after approval requires another review.

## Technical review

1. Read the entire diff including automation, generated files, deletions and permission changes. Confirm all third-party materials can be redistributed. Verify the ID, author and license. Require a reason for each removed item.
2. Review the **Marketplace review / catalog** result. The workflow reads the target branch checker and inspects the proposed catalog and archives without launching plugins. It checks local paths, size, hashes, versions, plugin metadata and basic theme fields. It does not prove provenance or behavior. Review workflow changes separately.
3. In a disposable checkout of the proposed merge, use the trusted Studio indexer. Compare the resulting catalog to the submission. Any unexplained change must be resolved.

~~~powershell
$tool = Join-Path $env:STUDIO 'script-console\dev-tools\marketplace.cjs'
node $tool index .
if ($LASTEXITCODE) { throw 'Studio rejected the submission.' }
git diff --exit-code -- cengine-marketplace.json
~~~

4. Read plugin source before running anything. For standalone plugins, repack from reviewed source into a temporary directory with the trusted tool and compare both script and style with the submitted archive. The example compares complete archives built with the same tool version.

~~~powershell
$id = 'turn-notes'
$out = Join-Path ([IO.Path]::GetTempPath()) ([guid]::NewGuid().ToString())
node $tool pack-plugin "src/$id" $out
if ($LASTEXITCODE) { throw 'Repack failed.' }
$expected = (Get-FileHash "$out/$id.cengine-plugin").Hash
$actual = (Get-FileHash "plugins/$id.cengine-plugin").Hash
if ($actual -ne $expected) { throw 'Resolve the package difference before approval.' }
~~~

For generated collections, review the generator and shared code first. Rebuild only in an isolated environment with no personal projects or credentials. Compare the generated manifest contents and assets. Never blindly run a contributor's build.py, verify.py, test files or workflow changes. The collection test harness executes plugin JavaScript.

## Studio acceptance tests

Use a disposable profile and fictional project data. Record the Studio version, operating system, package ID, version and commit.

- **Themes** ? Install from Welcome. Confirm availability in two projects, a fixed Welcome appearance and no automatic application. Remove the global copy. Install from project A only and check that B cannot select it. Save and reopen A. Test protected login with theme branding enabled, startup splash, Home, keyboard focus and text contrast. Confirm updating or removing a local theme leaves global copies untouched.
- **Templates** ? Create two independent projects. Edit and save one. Reopen both, confirm the second remains unchanged and check the documented turn, assets, card bindings and player count.
- **Plugins** ? Compare each permission with actual calls. Test refusal, empty data, normal data, invalid input, cancellation and error recovery. Inspect saved output. Verify copy operations preserve the original project. Check keyboard interaction and readable feedback.
- **Updates** ? Install the previous release first. Confirm the correct upgrade appears, old data survives and uninstall leaves user projects intact. For the end-to-end marketplace test, use an isolated review repository with approved test content or the Studio marketplace test fixture. A local branch alone does not change the public listing.

## Decision record

Copy this into the pull request review.

~~~text
Decision (approve / request changes / decline)
Reviewed commit and package versions
Source and redistribution evidence
Static check and Studio index result
Studio build, platform and scenarios tested
Permission changes and justification
Outstanding issues or reasons for rejection
Reviewer and date
~~~

## Publish and recover

Merge only after independent approval and passing checks. Review the final main catalog, refresh Studio and install using a clean profile. Record the published version and smoke test result on the pull request. Mark the release verified only after that test.

If a package fails, document the affected ID, version and impact. Submit an expedited removal of the listing and package together, or repack known-good contents at a higher version. A version downgrade may leave users on the broken release. Reindex, review, merge and verify again. Delisting does not remove installed copies. Tell affected users how to remove or update them.

## One-time repository setup

The initial pull request introducing the checker needs a manual bootstrap review because main does not yet contain tools/check_submission.py. Review the checker source, run it locally against the prior catalog, and record the result. Once merged, run the workflow manually on main. In repository settings, configure the main branch to require pull requests, one independent approval, dismissal of stale approvals, resolved conversations and the catalog check. Restrict direct pushes. These settings require repository administration and are separate from the files in this repository.
