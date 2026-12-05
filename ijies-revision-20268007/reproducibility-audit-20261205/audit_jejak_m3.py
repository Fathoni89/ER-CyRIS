"""Read-only historical lineage audit. Does not rerun a model or create new evaluation data.
Usage: python audit_jejak_m3.py --source-root PATH --output PATH
PATH contains extracted historical archives; restricted CSVs remain local.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np
import pandas as pd


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def audit(root):
    code = root / 'hasil_pilot_oktober_agregat/m3_m4.py'
    records = root / 'kasus_46_RESTRICTED/hasil/hasil_pilot.json'
    cases_path = root / 'kasus_46_RESTRICTED/hasil/kasus_pseudonim_RESTRICTED.csv'
    feature_path = root / 'shap_5_kasus_RESTRICTED/hasil/shap_5_kasus_RESTRICTED.csv'
    five_path = root / 'shap_5_kasus_RESTRICTED/hasil/ringkasan_5_kasus_RESTRICTED.csv'
    record = json.loads(records.read_text())
    expected_hash = record['input_hashes']['m3_m4.py']
    actual_hash = digest(code)
    if expected_hash != actual_hash:
        raise ValueError('Recorded M3 source hash differs; stop lineage audit.')
    spec = importlib.util.spec_from_file_location('archived_m3', code)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    cases = pd.read_csv(cases_path)
    numeric = cases[['J', 'B', 'S', 'x']].to_numpy(dtype=float)
    if len(cases) != 46 or not np.isfinite(numeric).all():
        raise ValueError('Expected 46 finite stored diagnostic records.')
    error_mean = float(np.max(np.abs(numeric[:, 3] - numeric[:, :3].mean(axis=1))))
    by_source = cases['source_unverified_decision'].value_counts().to_dict()
    baseline = cases['assumed_source_baseline'].value_counts().to_dict()
    with_m3 = cases['assumed_source_with_m3'].value_counts().to_dict()
    if error_mean > 1e-12:
        raise ValueError('Stored aggregate scores differ from the arithmetic mean.')
    shap = pd.read_csv(feature_path)
    five = pd.read_csv(five_path)
    residuals = []
    shared_ids = set()
    for _, row in five.iterrows():
        sub = shap.loc[shap.case_id.eq(row.case_id)].sort_values('feature_index')
        if len(sub) != 22:
            raise ValueError('Incomplete selected-case attribution export.')
        result = module.diagnostics(sub.shap_original_raw_margin, sub.shap_probe_raw_margin, 10)
        if result['status'] != 'AVAILABLE':
            raise ValueError('Selected-case diagnostics unexpectedly unavailable.')
        residuals.extend(abs(result[k] - float(row['score_x' if k == 'x' else k])) for k in ['J','B','S','x'])
        corresponding = cases.loc[cases.case_id.eq(row.case_id)]
        if len(corresponding) != 1:
            raise ValueError('Selected case cannot be mapped uniquely to the stored 46 rows.')
        for k in ['J','B','S','x']:
            residuals.append(abs(result[k] - float(corresponding.iloc[0][k])))
        shared_ids.add(row.case_id)
    if max(residuals) > 1e-12:
        raise ValueError('Selected attribution reconstruction does not match stored diagnostics.')
    safe_files = [code, records, cases_path, feature_path, five_path]
    return {
        'audit_type': 'HISTORICAL_SOURCE_LINEAGE_AND_STORED_VALUE_CHECK',
        'new_independent_evaluation': False,
        'recorded_m3_sha256': expected_hash,
        'observed_m3_sha256': actual_hash,
        'recorded_source_hash_matches': actual_hash == expected_hash,
        'recorded_input_hashes': record['input_hashes'],
        'source_semantics': {
            'J': 'Top-k absolute attribution set Jaccard; lower-index tie break',
            'B': '1 - sum(abs(phi - probe)) / (sum(abs(phi)) + sum(abs(probe)))',
            'S': 'Sign agreement on the union top-k restricted to nonzero pairs',
            'x': 'Arithmetic mean of defined J, B and S; no undefined imputation',
            'equation_relation': 'Matches proposed diagnostics (3)-(5), not old UNSW (5a)-(5d)'
        },
        'stored_rows': int(len(cases)),
        'stored_all_components_defined': bool(np.isfinite(numeric).all()),
        'maximum_abs_stored_x_minus_component_mean': error_mean,
        'recorded_source_unverified_counts': {k: int(v) for k,v in by_source.items()},
        'assumed_source_baseline_counts': {k: int(v) for k,v in baseline.items()},
        'assumed_source_with_m3_counts': {k: int(v) for k,v in with_m3.items()},
        'selected_attribution_cases_checked': len(shared_ids),
        'maximum_abs_selected_recalculation_difference': float(max(residuals)),
        'input_hashes': {str(p.relative_to(root)): digest(p) for p in safe_files},
        'limits': [
            'No model, preprocessing, raw-log conversion or SHAP calculation was rerun.',
            'The 46-row execution record documents use of the matching module hash; this is a recorded lineage link, not an independently authenticated execution trace.',
            'Checking x against stored components does not independently verify the original computation of J, B and S for all 46 candidates.',
            'The five attribution exports are later reconstructions; agreement cannot establish bitwise identity with unarchived original pilot vectors.',
            'The complete 38-window runner and its exact per-window random-state handling have not been recovered in the inspected four archives.',
            'The archived single-window pilot.py uses k=10, seed=20261103, sigma=0.01, clipping [0,1], nonbinary transformed inputs and raw-margin tree_path_dependent SHAP; this alone does not establish every multiwindow execution setting.',
            'This audit does not meet the request for independent revised-M4 evaluation or comparative decision reconstruction.'
        ]
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--source-root', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    result = audit(args.source_root)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + '\n')
    print(json.dumps({k: v for k,v in result.items() if k not in ['input_hashes','limits']}, indent=2))
