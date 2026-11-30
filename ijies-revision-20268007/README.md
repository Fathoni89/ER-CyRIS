# ER-CyRIS constructed routing reproduction package

This package is publicly available in the `ijies-revision-20268007/` directory of the ER-CyRIS GitHub repository for IJIES manuscript 20268007. It provides the reference implementation, constructed inputs, expected outputs, recorded results, and instructions for bounded routing checks. Public availability does not establish independent operational validation or complete reproduction of the reported research pipeline.

Run with Python 3.10 or later, standard library only:

    python3 reproduce_all.py

The entry point runs copies in a temporary directory and writes reproduced outputs into `reproduced/`; archived outputs remain untouched.

Contents and evidence units:
- `fixtures_31`: 31 earlier constructed entries: 14 M4, 9 handoff and 8 authorization. M4-03 and M4-05 duplicate one input (13 distinct M4 inputs).
- `fixtures_4`: coverage audit of those 31 plus 4 supplementary M4 checks. Do not count the repeated 31 again as new inputs.
- `fixtures_tambahan_konflik.py`: 2 newly constructed policy-conflict inputs plus 2 existing authorization checks repeated. These are not 4 new unique cases.
- `m4_contract`: 24 targeted fixtures and a 72-combination bounded grid, with 11 inputs in common (85 distinct inputs across 96 checks). Also contains numerical boundary unit checks, source hashes, declared input conventions and the archived reason-loss diagnostic.

The 31-entry routing code and the revised M4 contract are DIFFERENT executable interfaces. Historical M4 receives a supplied candidate and margin. The revised contract receives a supplied detector score, validates it, and calculates the margin before routing; both consume supplied source/explanation evidence. Never use the new checks to retroactively claim that the UNSW or SIUTER experiments ran the revised contract.

All expected outcomes and routing code derive from the same written specification. This package does not compute SHAP, independently verify provenance, label incidents, calculate institutional risk, select an actual institutional playbook, or execute response actions. No statistical independence, empirical superiority or operational validation is claimed.

Excluded on purpose: SIUTER logs, per-record institutional exports, transformed SIUTER features, completed review forms or reviewer identifiers, institutional model artifacts, and UNSW source data. The restricted research archives remain separately retained. This package does not reproduce the full detector, preprocessing, data-split, model-training, or SHAP pipeline.

## Version identification and evidence boundary

For reproducible citation, identify the exact GitHub commit containing this directory. A commit-specific URL identifies the deposited version; this README does not claim a separate DOI-backed archival deposit. `SHA256SUMS.json` records file checksums and must be updated when a listed file changes. No additional license terms are introduced by this documentation update. Earlier research artifacts are retained separately in the repository. Publication-status notes in historical subdirectory documents describe their original preparation context; the current public availability of this consolidated package is stated here.

Public package: https://github.com/Fathoni89/ER-CyRIS/tree/main/ijies-revision-20268007

These materials support bounded checks using supplied inputs and do not reproduce the complete detector, preprocessing, SHAP, or organizational evaluation pipeline.
