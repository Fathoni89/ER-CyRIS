# ER-CyRIS — Explainable and Reliable Cyber-Risk Incident Response

ER-CyRIS is a dissertation research framework for qualifying log-derived alerts before conditional organizational risk assessment and response recommendation. It defines what evidence each decision needs, records why an alert is forwarded or held, and identifies when a decision cannot proceed. A detector score or SHAP attribution does not, on its own, verify a threat, establish organizational risk, or authorize action.

Start with the [IJIES research artifacts](ijies-revision-20268007/) for the current framework manuscript or with the [research archives](#research-sequence-and-evidence) for prior experiments. The repository contains specifications, reference checks, archived experiments and a historical prototype; these provide different kinds of evidence.

## Current framework manuscript and reproducibility

**ER-CyRIS: An Auditable Framework for Cybersecurity Alert Triage, Conditional Risk Assessment, and Governed Response** — IJIES manuscript **20268007**, under revision. This is the M1–M6 design manuscript. It is distinct from the published IJEECS preprocessing article and is not listed as a publication.

| Artifact | What it supports |
| --- | --- |
| [Constructed routing checks](ijies-revision-20268007/) | Reference implementations, fixtures, expected and recorded outcomes, and instructions for selected qualification and organizational handoff checks using supplied inputs. |
| [Table 8 reproduction and M3 source audit](ijies-revision-20268007/reproducibility-audit-20261205/) | The original UNSW-NB15 split manifest, protocol summary, archived results, paired candidate-level export, reconstruction script, and recorded outputs. The public M3 lineage summary documents the recorded module version; underlying historical institutional case archives remain restricted. |
| [Verified repository snapshot](https://github.com/Fathoni89/ER-CyRIS/tree/3252bc80f8089291d1e53fb10cfc59cc59739e20/ijies-revision-20268007) | A commit-pinned snapshot containing both packages. Cite the commit for the files used, rather than the moving `main` branch. |

The Table 8 script reconstructs reported results from archives and checks paired outputs for 550 candidate rows across four conditions. It does not retrain the detectors, repeat preprocessing or SHAP, or provide an independent test of revised M4.

## Research sequence and evidence

| Stage | Role | Evidence boundary |
| --- | --- | --- |
| Pre-research | Two literature reviews identify gaps in ML-based security risk management and in the use of XAI beyond model interpretation. | Motivation and requirements for the design. |
| [Cycle 1](cycle-1/) | Benchmark and stress testing, operational weakness mapping (W1–W6), and SHAP-guided failure diagnostics. | Technical evidence under specified conditions. Algorithmic alert inflation is not measured analyst fatigue. |
| [Cycle 2](cycle-2/) | Preprocessing and explanation experiments inform the design of the full M1–M6 framework and its failure states. | The published IJEECS ablations and the historical UNSW qualification test address specific technical questions. The IJIES manuscript documents the broader framework design and bounded implementation checks. |
| [Cycle 3](cycle-3/) | Historical institutional prototype, SIUTER retrospective checks, and governance materials. | Historical prototype and retrospective SIUTER evidence. A comparative study tested decision reconstruction with and without an active-evidence index using constructed cases; it did not demonstrate an accuracy gain or time saving. Independent evaluation of the revised M4 rule and organizational risk and response validation remain outstanding. |

**Keep the module labels separate.** M0–M4 in the IJEECS paper are preprocessing ablation configurations. They are not the architectural M1–M4 below. The historical M1–M7 prototype labels also do not map one-to-one to the current M1–M6 framework. Its M7 → M3 arrow describes proposed feedback rather than demonstrated automatic retraining.

## M1–M6 decision contracts

| Module | Contract |
| --- | --- |
| **M1 — Context and Evidence Intake** | Preserve source identity, time, observation unit, representation version, and data conditions. Feature completeness `q_e` is separate from verified provenance. |
| **M2 — Robust Detection** | Use a versioned detector, preprocessing, and threshold to identify candidates and calculate detector margin. An invalid or unavailable detector result gives `DETECTION_UNAVAILABLE`, rather than `no_alert`. |
| **M3 — Explanation Reliability** | Record the explanation target and background and report local diagnostics under specified probes, including undefined or unavailable results. Local consistency and global FSS measure different properties; neither alone establishes explanation fidelity. |
| **M4 — Alert Qualification** | A valid non-candidate gives `no_alert`. For candidates, evaluate source, completeness, detector margin, and explanation evidence to assign `accept`, `warn`, or `abstain` with reasons. Only `accept` can enable M5. |
| **M5 — Risk Translation** | Compute a conditional ordinal risk band only when the required threat evidence, time-valid asset, approved scenario and likelihood, confidentiality/integrity/availability impacts, and risk policy are supported. Otherwise record the reason and a noncomputable state. |
| **M6 — Governed Response and Feedback** | Use the applicable approved playbook to recommend a response when prerequisites are met. Keep recommendation, authorization, execution, and observed outcome distinct; action execution is external to the reference implementation. |

In the four archived UNSW-NB15 comparisons, the earlier explanation condition did not alter the accepted set relative to margin alone. In the retrospective SIUTER comparison, adding the explanation condition moved two of 46 candidates from `accept` to `warn` when source requirements were assumed satisfied. The two analyses use different conditions and do not establish that revised M4 improves triage or reduces false alerts. Constructed M5/M6 scenarios check rule behavior; they do not measure organizational outcomes.

## Dashboard and data handling

The [Cycle 3 prototype dashboard](https://ercyris-bukti-siklus3.fathoni-ee4.workers.dev/) presents historical research outputs. It is not evidence of end-to-end operational validation. Some archived outputs label a metric `PR_AUC` even when the producing function is `average_precision_score`; verify the function and report Average Precision (AP) where appropriate.

The IJIES reproduction subpackage is separate from the historical Cycle 3 archive. Consult the [public data boundary](docs/PUBLIC_DATA_BOUNDARY.md) before reusing or redistributing legacy institutional artifacts. Public visibility does not establish that row-level derivatives, assessment material, or other institutional records have been cleared for reuse.

## Publications and citations

| Output | Publication record | Role |
| --- | --- | --- |
| IEEE ICAISD and IEEE CITSM, 2025 | [ICAISD SLR](https://doi.org/10.1109/ICAISD68166.2025.11385757) · [CITSM SLR](https://doi.org/10.1109/CITSM67730.2025.11291277) | Research gap. |
| MATRIK 25(3), 2026, pp. 491–508 | [Published](https://doi.org/10.30812/matrik.v25i3.6147) | Cycle 1 operational weakness mapping. |
| JUTIF 7(5), 2026, pp. 4148–4163 | [Published 10 October 2026](https://doi.org/10.52436/1.jutif.2026.7.5.5711) | Cycle 1 SHAP failure casebook and SOC triage rationale. |
| IJEECS 43(3), 2026, pp. 871–879 | [Published](https://doi.org/10.11591/ijeecs.v43.i3.pp871-879) | Cycle 2 dual-view preprocessing and global feature-set stability. |

Cite the study that produced the result; for the current IJIES work, identify manuscript 20268007 as a manuscript under revision and give the commit-pinned artifact link.

<details>
<summary>BibTeX for the published studies</summary>

```bibtex
@inproceedings{mahardika2025slrisrm,
  author    = {Mahardika, Fathoni and Utami, Ema and Kusrini and Wibowo, Ferry Wahyu},
  title     = {A Systematic Literature Review on Machine Learning-Based Information Security Risk Management for Higher Education Institutions},
  booktitle = {2025 IEEE International Conference on Advanced Information Scientific Development (ICAISD)},
  year      = {2025},
  pages     = {84--89},
  address   = {Jakarta, Indonesia},
  publisher = {IEEE},
  doi       = {10.1109/ICAISD68166.2025.11385757},
  isbn      = {979-8-3315-7499-4}
}
@inproceedings{mahardika2025slrxai,
  author    = {Mahardika, Fathoni and Utami, Ema and Kusrini and Wibowo, Ferry Wahyu},
  title     = {Towards Transparent Cyber Threat Detection: A Systematic Literature Review on the Role of Explainable {AI} ({XAI}) in Information Security Risk Management (2018-2025)},
  booktitle = {2025 13th International Conference on Cyber and IT Service Management (CITSM)},
  year      = {2025},
  pages     = {1--4},
  address   = {Jakarta, Indonesia},
  publisher = {IEEE},
  doi       = {10.1109/CITSM67730.2025.11291277},
  isbn      = {979-8-3315-7585-4}
}
@article{mahardika2026weakness,
  author  = {Mahardika, Fathoni and Utami, Ema and Kusrini and Wibowo, Ferry Wahyu},
  title   = {Operational Weakness Mapping of Machine Learning--Based Intrusion
             Detection Systems under Realistic Deployment Scenarios},
  journal = {MATRIK: Jurnal Manajemen, Teknik Informatika dan Rekayasa Komputer},
  volume  = {25},
  number  = {3},
  pages   = {491--508},
  year    = {2026},
  doi     = {10.30812/matrik.v25i3.6147},
  url     = {https://journal.universitasbumigora.ac.id/matrik/article/view/6147}
}
@article{mahardika2026diagnostics,
  author  = {Mahardika, Fathoni and Utami, Ema and Kusrini and Wibowo, Ferry Wahyu},
  title   = {Operational Diagnostics for Intrusion Detection: {SHAP}-Guided Failure
             Casebook and {SOC} Triage Rationale with {XGBoost} and {RandomForest}},
  journal = {JUTIF: Jurnal Teknik Informatika},
  volume  = {7},
  number  = {5},
  year    = {2026},
  pages   = {4148--4163},
  doi     = {10.52436/1.jutif.2026.7.5.5711},
  url     = {https://jutif.if.unsoed.ac.id/index.php/jurnal/article/view/5711},
  issn    = {2723-3871}
}
@article{mahardika2026dualview,
  author  = {Mahardika, Fathoni and Utami, Ema and Kusrini and Wibowo, Ferry Wahyu},
  title   = {Dual View Explainability-aware Log Preprocessing for Robust Anomaly
             Detection toward {ER-CyRIS}},
  journal = {Indonesian Journal of Electrical Engineering and Computer Science},
  year    = {2026},
  volume  = {43},
  number  = {3},
  pages   = {871--879},
  doi     = {10.11591/ijeecs.v43.i3.pp871-879},
  url     = {https://ijeecs.iaescore.com/index.php/IJEECS/article/view/46518},
  issn    = {2502-4760}
}
```

</details>

<details>
<summary>Historical acceptance records (IJEECS and JUTIF)</summary>

These transcriptions document prior acceptance notices; the publication table above gives the current records.

### Transcription — IJEECS acceptance notice

Provided as a text record alongside the source file.

> **Paper ID# 46518**
>
> Dear Prof/Dr/Mr/Mrs: Fathoni Mahardika,
>
> It is my great pleasure to inform you that your paper entitled *"Dual View Explainability-aware Log Preprocessing for Robust Anomaly Detection toward ER-CyRIS"* is ACCEPTED and will be published on the Indonesian Journal of Electrical Engineering and Computer Science later, after all final documents have been completed and reached us.
>
> Your paper will be scheduled for publication in an upcoming issue (tentatively the September 2026 issue) of the journal.
>
> Best Regards,
> Prof. Dr. Ir. Tole Sutikno, Editor, IJEECS

Received 19 August 2026 from the IJEECS editorial office.

---

### Transcription — JUTIF Letter of Acceptance

> **No. 5711/LoA/JUTIF/II/2026** — Letter of Acceptance, 24 February 2026
>
> Jurnal Teknik Informatika (JUTIF), Universitas Jenderal Soedirman.
> P-ISSN 2723-3863, E-ISSN 2723-3871. Accredited SINTA 2 based on Decree No. 177/E/KPT/2024.
>
> Title: *Operational Diagnostics for Intrusion Detection: SHAP-Guided Failure Casebook and SOC Triage Rationale with XGBoost and RandomForest*
>
> Authors: Fathoni Mahardika (Universitas Sebelas April), Ema Utami (Universitas Amikom Yogyakarta), Kusrini (Universitas Amikom Yogyakarta), Ferry Wahyu Wibowo (Universitas Amikom Yogyakarta)
>
> Based on the review results, the article is ACCEPTED for publication in JUTIF, Volume 7 Number 5, October 2026.
>
> Chief Editor: Dr. Ir. Lasmedi Afuan, S.T., M.Cs., IPM.

</details>

## License

See [LICENSE](LICENSE) for the MIT terms that apply to repository code. The license does not cover the institutional SIUTER/SIAKAD dataset.
