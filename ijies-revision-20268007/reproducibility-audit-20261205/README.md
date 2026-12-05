# Additional reproducibility audit for IJIES manuscript 20268007

Prepared 5 December 2026. This is an additive package; it does not replace historical artifacts.
It has not yet been uploaded to GitHub. Do not cite a live URL for this package until upload and commit verification.

## 1. Reconstruct the archived Table 8

Python 3 standard library only; no installation is needed for this command.
Run from this directory:

```bash
python reproduce_table8.py --summary unsw_file2_holdout_final_summary.json --instances unsw_file2_holdout_final_instances.csv.gz --outdir output
```

Expected console result: all_checks_passed=true, paired_rows=550, comparisons=4.
Expected and observed metrics, individual check statuses and paired transition counts are written to output/table8_audit.json.
The reconstructed table is output/table8_reconstructed.csv. Recorded outputs from the present audit are under recorded_output/.
The compressed file SHA-256 is verified against the archived summary before computation.

Scope: candidate-level paired checks use the 550 stored rows; detector F1 uses archived confusion counts.
Average precision is copied from the archived summary, not independently recalculated.
This script does not retrain a model, execute all 4500 predictions, recalculate SHAP or reconstruct the complete split manifest.
The original split manifest (unsw_locked_split_manifest.csv) and its protocol summary (unsw_lock_summary.json) are included in this directory. The manifest contains 34,500 records, including 4,500 file-2 holdout records. Its SHA-256 matches the archived experiment record. All 550 candidate-level entries match holdout records and labels in the manifest. The Table 8 reconstruction script uses archived outputs and does not rerun the full experiment.

The two input files were retrieved from repository Fathoni89/ER-CyRIS at commit
1f053ee40eb4d643f79dcd169e1201c4ec8193a4 under cycle-3/results/.
Their original archived filenames are retained. They document an earlier rule, not revised M4 validation.

## 2. Audit historical M3 source lineage using restricted local artifacts

The safe aggregate result is Hasil_Audit_Jejak_M3.json. The recovered m3_m4.py is included unchanged.
Its SHA-256 is 43ac12c4aa086a31b03542026effe0f7ba58b0480ac77fad6ae1c2c173704b30.
The archived 46-candidate execution record names this exact source hash.
The module implements proposed J, signed-vector B and eligible-nonzero-pair S; it is not the earlier UNSW magnitude-only score.

For an authorized custodian with the four original ZIPs, extract them into separate directories bearing their archive stems:
kasus_46_RESTRICTED, shap_5_kasus_RESTRICTED, hasil_pilot_oktober_agregat, hasil_SIUTER_M3_M4_historis.
Install the tested NumPy and pandas versions from requirements-m3-audit.txt if needed.
From this directory use the actual parent directory in place of SOURCE_ROOT:

```bash
python audit_jejak_m3.py --source-root SOURCE_ROOT --output local_m3_audit.json
```

Expected: source hashes match, 46 stored rows, stored mean residual <= 1e-12, five selected reconstructed-attribution cases checked with residual <= 1e-12.
The original pilot attribution vectors for all 46 candidates were not archived.
The five reconstructed vectors cannot establish bitwise identity with original pilot vectors.
The complete 38-window execution script and per-window random-state handling were not recovered in the four inspected archives.
No restricted original ZIP, per-case identifier or raw SIUTER log is included here.
Restricted access remains subject to actual PUSDATIN authorization; this README does not grant or promise access.

## 3. Existing constructed routing checks

From the repository root, the existing separately published package uses:

```bash
python ijies-revision-20268007/reproduce_all.py
```

That command runs constructed routing checks only. Its scope was inspected, but it was not rerun as part of this 5 December audit.
It does not generate Table 8; use the separate command above.

## 4. Publication and remaining evidence gaps

Suggested additive repository location: ijies-revision-20268007/reproducibility-audit-20261205/.
After upload, use the actual new commit SHA in manuscript, Supplement and response-letter URLs.
Do not use the old snapshot SHA as a link to these new files, which are absent from that snapshot.
The original split manifest has been recovered, and its SHA-256 matches the value recorded for the Table 8 experiment. The package supports reconstruction of Table 8 from archived outputs; the full experimental pipeline has not been rerun.
