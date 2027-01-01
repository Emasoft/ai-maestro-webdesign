# Development archive (2027-01-01)

Development records that were only on the maintainer's machine, saved before the move to the cloud.
They live on this branch, not on `main`, so they are not part of the shipped plugin.
Private paths, emails and credentials were redacted, so scripts that had a fixed path need it set again.

| Folder | Contents | Original place |
|---|---|---|
| `docs/` | source inventories, compatibility audits, migration notes, drafts | `docs_dev/` |
| `scripts/` | one-off maintenance scripts (table-of-contents and link fixers) | `scripts_dev/` |
| `tests/` | sample pages and layouts for the page-to-ASCII tool | `tests_dev/` |
| `reports/` | compatibility, acceptance and release reports | `reports/`, `reports_dev/` |
| `batch9/` | inventory and safety verdicts of the batch 9 sources | `reports_dev/batch9/` |
| `concurrent-restructure-stash/` | partial restructure of `amw-ascii-diagrams-reference` | `reports_dev/` |
| `sources/` | manifest of every third-party source file | `SKILLS-TO-INTEGRATE/` |

## Third-party sources

The source archives are other people's work with mixed or missing licences, so they are not republished here.
`sources/MANIFEST.tsv` lists each file with its size and, for archives, the SHA-256, the GitHub commit id (stored by GitHub inside the zip)
and, where the archive's own README names it, the likely repository (229 of the 441 zips with a commit id, matched by name from README links). Use those to download the same version again.

## Stashes

The branch `archive/stashes-20270101` keeps the 22 local git stashes. Its tip is a merge commit whose parents are
the stash commits, newest first. They are superseded or unfinished work: do not merge that branch into `main`.
To see one: `git diff --stat origin/archive/stashes-20270101^<n>^1 origin/archive/stashes-20270101^<n>`, where `^2` is the newest stash.
Stashes 2 and 3 (`^4` and `^5`) were saved without their untracked files, which held a local path.

## Not saved here

The source archives themselves, `claude-design-principles/` (the original text that `skills/amw-design-principles/`
translates), chat history, private memory notes, raw reports and old `docs_dev/backups/`.
