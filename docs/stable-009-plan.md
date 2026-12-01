# Stable009 — matching Stable012 snapshot

The owner authorized Stable012/v1.0.12 and its matching packages. Firmware source
is f955dcd563bfcc757a435f1e9fd2b496c6e76dd7, based on working Stable011 plus the
native Status/Energy/SD/optional Time panels, confirmed settings editor and
selective upstream fixes. Rejected005 is not the baseline. API88.23/F7 and private
feature ABI1005 remain unchanged.

Exact-main Build46697460053 and CodeQL46697466687 passed before the first v1.0.12
tag. Stock Release46699908874 passed and published the six firmware assets on
1 December2026. The manifest and native package ZIP were downloaded and checked
against their published SHA256 pins, with143 native files and34 cleanup rules.
Full SDK/DFU/updater/public-access verification remains a separate handoff check;
package publication must not silently treat an incomplete download as passed.

Use the existing stdlib firmwareSnapshot composer with the verified public
Stable012 manifest/ZIP pins, not a local rebuild. Preserve both existing data
overlays, utergrooll_em4100 and utergrooll_ds1990, byte-for-byte from Stable008.
Expected full inventory:143 native files plus two inherited datasets,145 total.
No app paths, captures, card data, settings, or cleanup rules are migrated here.
No source/feature expansion or firmware/FAP rebuild belongs to this control PR.

After plan/main CI:compose, independently verify all payloads and preserved data,
exercise actual Companion manifest/catalog models, publish four immutable assets
with the existing transaction, then separately activate current/index/lineage/
baseline with actual release/asset IDs and digests. Dev038, previous Stable
history, protected implementation pins and unresolved audit findings stay intact.

TumoCompanion1.13.0 adds the optional panel editor; firmware installation and the
catalog model remain usable independently with compatible existing Companion.
Native Settings → Desktop remains the firmware-side editor. No device is flashed
or SD data changed by this package publication.
