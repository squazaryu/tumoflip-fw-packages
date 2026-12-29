# Tumoflip FW Packages

This repository is the distribution and audit control plane for Tumoflip FAP
packages. Firmware source and firmware images remain in
[`squazaryu/tumoflip`](https://github.com/squazaryu/tumoflip).

Current Stable pair: **Stable013 / FW Packages Stable010**, an exact clean
API88.26/F7 snapshot with144 native payloads plus two preserved publisher data
files (146 total). The firmware promotes the Dev 012-016 line, including Main Menu
settings with the local Tumoflip layout, Filter Scout 1.7, iButton RW1990
low-power write, Read preset restore, NFC/Sub-GHz fixes and flash reductions.
Install Stable013 firmware/resources first, then Stable010. Compatible existing
TumoCompanion builds can install the pair; the optional phone panel editor uses
the existing Feather source. Physical and long-idle acceptance are separate from
automated release checks. Current Dev packages:
**Dev057**, a complete 144-file snapshot for exact clean **Dev013-004** /
commit `586cee8d0aca4a1649c2379610474fe0f57f44a7` / API 88.30 / F7. Install
firmware 013-004 first, then Dev057 with **TumoCompanion 1.12.0 or later**
through the existing Feather source. The firmware brings the Sub-GHz Ignore List
shared API and built-in scene, the BinRAW ignore guard and the WarDriving 0.2
port. Dev056/Dev013-003 and earlier snapshots remain immutable rollback pairs;
note Dev056's package manifest records a dirty packaging worktree and is excluded
from the protected audit target list. No app-data or capture migration, reset,
SD cleanup or ESP32 reflash is required.

## Trust model

- Every package is built from a full, immutable commit SHA of the firmware
  repository. Branch names are never accepted as build inputs.
- Release assets are verified by manifest `release_id`, SHA-256, size, ZIP
  membership, and target-path policy before publication.
- `stable` and `dev` package revisions are independent from firmware versions.
  Compatibility remains fail-closed on Flipper target, API, firmware lineage,
  and manifest evidence.
- A firmware-only release does not create a new package catalog. A package
  revision advances only when its manifest, archive, or accepted provenance
  changes; otherwise the existing catalog remains valid for compatible
  firmware revisions.
- Published releases are immutable. Corrections use a higher revision; releases
  and protected tags are never rewritten.
- Protected-app audit results use their own immutable release stream and do not
  share client-visible provenance identities.

## Independent catalog and rollback

FW Packages is an overlay catalog, not a firmware release. A firmware version
can advance without creating a package revision, and a package revision can be
used by every compatible firmware build. Compatibility depends on the explicit
install scope: independent `delta`/`baseline` catalogs use channel, target and
API-major rules; `firmwareSnapshot` catalogs (including Stable010, Stable009, Stable008 and Dev053) require the
exact clean firmware version, commit, API and target. For those snapshots the
firmware identity is an installation constraint, not merely provenance.

[`catalog-index.json`](catalog-index.json) is the client-facing history. It
contains every stable/dev revision, immutable asset digests, compatibility
evidence and an explicit `active`, `legacy` or `withdrawn` state. TumoCompanion
selects the highest compatible active revision automatically, while the user
can choose any compatible historical revision for rollback. Releases are never
deleted or overwritten; a bad release is withdrawn and corrected with a new
revision.

The complete lifecycle, rollback transaction and Community Pack reconciliation
are documented in [Catalog lifecycle](docs/CATALOG_LIFECYCLE.md).

## Channels and tags

| Stream | Tag | First native release |
| --- | --- | --- |
| Stable packages | `fw-packages-stable-NNN` | `fw-packages-stable-004` |
| Dev packages | `fw-packages-dev-NNN` | `fw-packages-dev-008` |
| Audit ledger | `audit-ledger-YYYYMMDD-NNN` | next successful audit |

The exact legacy `stable-001` and `dev-008` assets are seeded as byte-for-byte
mirrors so clients can switch repositories without losing the current catalog.
The legacy firmware repository remains an immutable fallback during migration.
Its raw audit branch is imported byte-for-byte from commit
`a95ee7dc6d8add5e5f4b25e7abbb426634fd0dca`; the checked-in bootstrap contract
pins the tree, every history object, and the strict schema-2 client ledger.

## Repository boundary

This repository owns catalog lineage, release assets, audit publication,
schemas, and distribution workflows. The firmware repository continues to own
application source, `fbt`, firmware builds, API checks, and firmware releases.
Package workflows check out that repository by exact commit and never copy its
source here.

Stable004 was the first independent stable baseline; current Stable010 is an
exact Stable013 snapshot. Stable009 remains the Stable012 rollback snapshot,
Stable008 remains the Stable011 snapshot, and Stable007 remains the Stable010
snapshot.
The index retains the
historical legacy stable001 and dev revisions, so a compatible older package
can be selected without restoring an old firmware image. Overlay builds start
from a complete immutable catalog snapshot and may replace only reviewed paths,
so a Community Pack category move cannot become a false duplicate. Firmware
promotions and package catalog revisions are separate operations.

Small SD datasets are additive `data` revisions. They use namespaced filenames,
are validated before publication, and carry `preserve_existing` metadata so an
existing user file is never overwritten; the same bytes are simply recognized
as already present.

The protected-app workflow likewise executes only this repository's audited
scanner. Firmware and Community Pack checkouts are read-only evidence. Package
and historical firmware targets are numeric-release-ID contracts; each audit
also resolves exactly one latest official Tumoflip stable release and one dev
prerelease through a fixed, fail-closed selector. The selected numeric release
ID, peeled tag commit, updater digest, resource manifest and resources digest
are frozen into the immutable audit evidence before any device bytes are
accepted. Publication is blocked unless GitHub reports immutable releases
enabled.

## Read-only upstream watch

`upstream-unleashed-watcher.yml` polls the public Unleashed `dev` branch and
published releases on a separate schedule. Its reviewed boundary is the exact
commit and release in `contracts/upstream-watchers.json`; the workflow cannot
advance that file, modify Tumoflip, merge an upstream change, or publish a
firmware/package release. It only maintains one canonical human-review issue
with exact branch/release refs and upstream lifecycle evidence. A reviewer records the
decision first, then advances the boundary only through a separate reviewed
control-plane pull request. Schema 3 contracts also retain a contiguous decision
ledger. Every commit between the former and new boundary must appear exactly
once as `covered`, `issueOnly`, or `metadataOnly`; the watcher replays the exact
GitHub comparison range and fails closed if a commit is missing, duplicated, or
reordered. Covered entries pin the corresponding Tumoflip commit, release, and
hardware-acceptance state, while issue-only entries keep unfinished engineering
work in the firmware repository instead of repeatedly rediscovering it.
When the reviewed boundary catches up, the canonical watcher issue closes and
will reopen automatically on the next exact upstream delta.

The lifecycle policy is `accepted-only`. It records open, draft, merged, and
closed-without-merge pull requests, issue resolution, required checks on exact
commits, branch inclusion, and release inclusion. Only a merged pull request
that remains on the tracked branch and passes every configured required check
on both the exact PR head and current branch head
is eligible to authorize creating a Tumoflip implementation task. Open or draft
work, issues without implementation evidence, `not planned` issues, and pull
requests closed without merge are retained as evidence but suppressed. Missing,
failed, or contradictory evidence fails closed. Upstream acceptance never
replaces Tumoflip build, API/C2, package, or physical-device acceptance.
For Unleashed the contract also pins the exact `unlshd-093` milestone, so old
open items remain observable even when their last update predates the reviewed
commit boundary; removal from that milestone is reported as deferred rather
than silently creating work.

See [Upstream lifecycle evidence](docs/UPSTREAM_LIFECYCLE.md) for the state and
task-eligibility matrix.

`esp-installer-audit.yml` keeps ESP installer review separate from package
publication. It writes immutable evidence first, then updates one bot-owned
comment on the pinned hardware-acceptance issue, and only afterwards fails
closed when a board recipe or its hardware evidence is still unapproved. A red
run therefore remains actionable instead of leaving the result hidden only in
an expiring workflow artifact.

See [Migration](docs/MIGRATION.md), [Release contract](docs/RELEASES.md), and
[Security](SECURITY.md).

## Protected implementation automation

The package control plane also checks the implementation surface independently
of package publication. `implementation-drift.yml` compares the reviewed
Tumoflip `dev` and `main` commits with the live branches, detects changes in
protected or NFC/Sub-GHz/loader paths, inventories new or removed
`applications_user` roots, and fails closed on stale audit pins. The separate
`source-matrix-watcher.yml` checks the exact ARF and ProtoPirate refs that are
not reliably covered by a generic GitHub release watcher. ARF additionally uses
the same accepted-only GitHub lifecycle policy and exact `build` check; a source
without a reachable provider API remains explicitly `gitOnly` and can authorize
review only through an exact branch-head change. Both workflows are
read-only and maintain one canonical review issue; they never update a
baseline, import code, build FAPs, or publish a release automatically.

See [Protected FAP automation](docs/PROTECTED_FAP_AUTOMATION.md) for the
provenance chain and the human decision boundary.
