# AIT-LDS V2.1 held-out M4 comparison (IJIES 20268007, Table 13)

## Files
- `PROTOCOL.md`: selection rules and analysis plan, committed before the results.
- `run_m4.py`: preprocessing, detector training, calibration check, M3 diagnostics, rules A, B and C, and the paired bootstrap.
- `calibration.json`: calibration decisions that the script must reproduce before it scores the test simulations.
- `AIT_v3_Holdout_Hasil.json`: recorded results for the 175 candidate windows.

## Data
AIT Log Data Set V2.1, doi: 10.5281/zenodo.19483937. The script downloads the `_no-pcaps.zip` archives for santos and fox (training), russellmitchell (calibration), and harrison and wilson (test), and checks their MD5 values. The archives are not redistributed here.

## Settings
Random forest: 200 trees, maximum depth 4, minimum 2 samples per leaf, `class_weight='balanced_subsample'`, `random_state=42`. Probe: Gaussian noise, standard deviation 0.01, seed prefix 20261103. Bootstrap: 10,000 draws, seed 20261224. No pretrained weights are deposited; the script retrains the detector.

## Run (Google Colab; the script writes to `/content`)

    !git clone https://github.com/Fathoni89/ER-CyRIS /content/ER-CyRIS
    !git -C /content/ER-CyRIS checkout 717a58cb8e034e75cf82b6adc7202647c342d8ef
    !pip install shap==0.48.0 scikit-learn==1.6.1 numpy==1.26.4 numba==0.61.2
    %env M4_FROZEN_COMMIT=717a58cb8e034e75cf82b6adc7202647c342d8ef
    !python /content/ER-CyRIS/ijies-revision-20268007/ait-m4-v3/run_m4.py

Output: `/content/AIT_v3_Holdout_Hasil.json`.

## Expected outcomes

| Rule | Accept | Warn | Abstain |
|---|---|---|---|
| A: without M3 | 50 | 125 | 0 |
| B: with M3 | 50 | 123 | 2 |
| C: detector score, matched coverage | 50 | 125 | 0 |

## Limits
Windows containing an unparseable request are excluded, including attack-annotated log lines in wilson. Annotations are benchmark references, not incident adjudications. These files do not reproduce the SIUTER analyses.
