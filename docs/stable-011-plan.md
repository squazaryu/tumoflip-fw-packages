# Stable011 — matching Stable014 snapshot

The owner authorized Stable014/v1.0.14 and its matching packages. Firmware source
is `2a175e5734d630c769a522f21f9adaf84dd85c51` (tag `v1.0.14`, release
`507543116`), the Stable014 promotion of the Dev 013-009 line with API 88.31,
target 7 and the 4096-byte C2 reserve. Release workflow 53290574333 passed and
published the six firmware assets.

The public Stable014 manifest and native package ZIP were downloaded and checked
against their published SHA-256 pins: release id
`d5b0f5f4598c8405ca136996423feedad3ee5185947035cce9025abc43e0c769`, manifest
`0e57fc4ad43144ec89d65150acd2040b3801b0511e6a15b57144ac5c5127c4f0`, ZIP
`0e35d137eb9455441df291f750b3464485f1fd34ca229ffbb7d1b3e13128ad8d`.

Use the stdlib firmwareSnapshot composer with these verified public pins, not a
local rebuild. Preserve both existing data overlays, `utergrooll_em4100` and
`utergrooll_ds1990`, byte-for-byte from Stable010. Expected inventory: 145 native
files (including the new `apps/Sub-GHz/remote_analyzer.fap`) plus two inherited
datasets, 147 total. No overlays are rebuilt or added; no settings, captures or
user data are migrated. After publication, activate
current/index/lineage/baseline/audit targets separately with the actual release
and asset IDs.
