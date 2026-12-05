# ER-CyRIS — Cycle 3 historical institutional prototype

This directory archives exploratory work with institutional SIUTER/SIAKAD logs, including a historical prototype, provisional risk mapping, near-real-time replay measurements, dashboard presentation, and a separate governance instrument. It does not establish independent end-to-end validation of the current M1–M6 architecture, the revised M4 rule, or organizational risk and response outcomes.

## Historical notebook and source code

- [Public v3.5 notebook](notebooks/ER_CyRIS_Siklus3_Corrected_Validation_v3_5_Gradio_Fixed2_UI_PUBLIC.ipynb): historical prototype code; the notebook release excluded executed event-level outputs and temporary share URLs.
- [Dashboard source](src/dashboard_gradio.py): Gradio/Plotly implementation for presentation of historical results.
- [Governance instrument](src/governance_validation_round1.gs): form generator, distinct from respondent data or evidence of comparative reconstruction by analysts.
- [Public log adapter template](src/siuter_log_to_dataset_public_template.py): template for log preparation, not a copy of the private converter.

The historical notebook documents temporal partitioning, preprocessing, detector fitting and calibration, stress testing, SHAP diagnostics, provisional risk mapping, triage, replay benchmarking, and dashboard generation. Treat each result according to its own data and protocol. The archived M7 → M3 arrow describes proposed feedback; it does not demonstrate automatic retraining.

## Current framework and reproducibility

The [main README](../README.md#m1m6-decision-contracts) describes the current M1–M6 contracts. Use the [IJIES revision artifacts](../ijies-revision-20268007/) for constructed checks and the [reproducibility audit](../ijies-revision-20268007/reproducibility-audit-20261205/) for the public UNSW reconstruction and M3 lineage summary. The retrospective SIUTER comparison reused historical records under scenario assumptions and does not replace evaluation on new independent data.

The [Cycle 3 dashboard](https://ercyris-bukti-siklus3.fathoni-ee4.workers.dev/) is a prototype for presenting historical outputs. Consult the [public data boundary](../docs/PUBLIC_DATA_BOUNDARY.md) for the separate handling of historical institutional artifacts. The notebook's output exclusions do not establish that all legacy files elsewhere in the repository have been reviewed for release.
