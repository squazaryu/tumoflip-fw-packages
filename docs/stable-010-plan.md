# Stable010 — matching Stable013 snapshot

The owner authorized Stable013/v1.0.13 and its matching packages. Firmware source is
`09934c5828071263dbeb7da540e8dde5c4df4d61` (tag `v1.0.13`, release `489930564`),
the Stable013 promotion of the Dev 012-016 line with API 88.26, target 7 and the
4096-byte C2 reserve. Release workflow 50614477410 passed and published the six
firmware assets.

The public Stable013 manifest and native package ZIP were downloaded and checked
against their published SHA-256 pins: release id
`c118f3665eb28c03ebd636ce76d64f04e85fec3c186c09b49e4b4ed2deec8c24`, manifest
`67dae723fcff870d6c6f1d1e4e602fe6d5c93165b7f8ec02633eb035e8d1b732`, ZIP
`1f5feb6b76df5bfdab0369cc0c372e3ed341480e44650efd122624bb664264f8`.

Use the stdlib firmwareSnapshot composer with these verified public pins, not a
local rebuild. Preserve both existing data overlays, `utergrooll_em4100` and
`utergrooll_ds1990`, byte-for-byte from Stable009. Expected inventory: 144 native
files plus two inherited datasets, 146 total. No overlays are rebuilt or added;
no settings, captures or user data are migrated. After publication, activate
current/index/lineage/baseline/audit targets separately with the actual release and
asset IDs.
