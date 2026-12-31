# Current Release Checks

Martin Griffin | Imperial Machine Learning | 31 December 2026, 13:59 GMT

## Contents
1. Content corrections
2. Executed checks
3. Final synchronization

The current release replaces stale narratives, indexes, run instructions and superseded notebook/result copies. See the [scrub report](../Imperial_ML_Update_Review_Report_31Dec2026.pdf) and [Excel register](../Imperial_ML_Capstone_Compliance_31Dec2026.xlsx).

Seven notebook runs passed in a clean Python 3.12.16 environment. All 63 numerical tables reproduced within rtol 1e-8 and atol 1e-10, excluding measured runtime columns. The M9 build verified eight input hashes and reproduced its specified main results. Thirteen tests passed, including four release controls. `python validate_release.py` verifies current relative links, the pinned Excel dependency and 138 ZIP manifest entries.

These are content and calculation checks. The [final timestamped confirmation](https://drive.google.com/file/d/1xrRR3slT9G3mjNBm27BaNnJifOFhcNAU/view) and [manifest folder](https://drive.google.com/drive/folders/1p360fosmpKvDjYrMNiz2QapaLHco3agD) record the actual published commit and Drive readback. Original source lineage and course submission status remain separate, as specified in the checklist.
