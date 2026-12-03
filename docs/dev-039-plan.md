# Dev039 — full matched snapshot for Dev012-001

The owner authorized the next useful Dev after upstream review. Dev012-001 is
based on working Stable012 and preserves its native panels/settings. It adapts
Unleashed PR1228's device-header include and shortens one nonfatal sidecar warning
to retain the strict4096-byte physical reserve. No function/ABI was removed.

Exact source efa9b179cf28d5b77d98c1e9e98c8452728c09f1 is an ancestor of merged
Dev0d24f1b596 and has exactly the same tree. Full1553 host tests, normal/diagnostic
Linux47072392041, PR610 checks and exact CodeQL47072397479 passed. The SDK/ELF,
source/version metadata, boot vectors, DfuSe/updater/CRC/native resources and
physical page boundary were independently checked before firmware publication.
The earlier12-byte reserve shortfall was rejected, not waived.

The already-published firmware tag supplies the pinned143-file manifest and ZIP.
Native payload ZIP7bf8bfb8 is identical to the native Stable012 ZIP: this plan is
not a hidden FAP feature update or rebuild. The independent Dev039 snapshot gives
the new exact firmware identity a compatible full catalog; TumoCompanion compares
per-file hashes and skips already-matching files. Current Dev038 remains its
immutable143-file predecessor with34 unchanged cleanup entries. Stable009 and
its two additional preserved dictionaries remain untouched. This plan does not
move/delete any user files or change existing application paths.

After plan/main CI, use the existing stdlib firmwareSnapshot composer and its
independent verifier against the public firmware assets and Dev038 predecessor.
Check released/current Companion models, publish four immutable package assets,
verify anonymous public bytes, then activate through a separate current/index/
lineage/baseline PR using actual release/asset IDs. Preserve prior history,
implementation pins and unresolved audit findings. No source rebuild, device
installation, SD cleanup or firmware/FAP protocol expansion belongs to this plan.

TumoCompanion1.13.1 separately fixes explicit catalog revalidation and Auto pack
selection; no reset, re-pairing, baseline reset or app deletion is needed.
