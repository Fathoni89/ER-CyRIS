"""Reconstruct archived Table 8; does not retrain detectors or recompute SHAP/AP.
Only Python's standard library is required. See README for the reproduction scope.
"""
import argparse
import csv
import gzip
import hashlib
import io
import json
from pathlib import Path


def run(summary_path, instances_path, outdir):
    summary = json.loads(summary_path.read_text())
    compressed = instances_path.read_bytes()
    raw = gzip.decompress(compressed)
    digest = hashlib.sha256(compressed).hexdigest()
    if digest != summary['per_instance_csv_sha256']:
        raise ValueError('Compressed candidate export does not match archived SHA-256.')
    rows = list(csv.DictReader(io.StringIO(raw.decode('utf-8-sig'))))
    if len(rows) != summary['per_instance_count']:
        raise ValueError('Candidate row count does not match archive.')
    table, comparisons = [], []
    keys = [(r['model'],r['condition'],r['source_file'],r['source_row_zero_based']) for r in rows]
    if len(keys) != len(set(keys)):
        raise ValueError('Duplicate candidate identifiers within model-condition.')
    for model, conditions in summary['metrics'].items():
        for condition, archived in conditions.items():
            group = [r for r in rows if (r['model'], r['condition']) == (model, condition)]
            gate, margin = [], []
            for r in group:
                D = float(r['m_d_margin']) >= summary['config']['gate_thresholds'][model]['tau_d']
                X = float(r['r_x_local_shap']) >= summary['config']['gate_thresholds'][model]['tau_x']
                observed_margin = str(r['margin_only_accept']).strip().lower() in ['true','1','1.0']
                action = 'accept' if D and X else ('abstain' if not D and not X else 'warn')
                if observed_margin != D or r['two_domain_action'] != action:
                    raise ValueError('Recorded legacy disposition differs from archived threshold rule.')
                margin.append(observed_margin)
                gate.append(action)
            positives = sum(int(r['y_true']) for r in group)
            detector = archived['detector']
            observed = {'candidate_alerts':len(group),'candidate_TP':positives,'candidate_FP':len(group)-positives}
            checks = {'candidate_count': len(group) == detector['TP']+detector['FP'],
                      'candidate_TP': positives == detector['TP'],
                      'candidate_FP': len(group)-positives == detector['FP']}
            for name, actions in [('margin_only',['accept' if v else 'warn' for v in margin]),('two_domain_gate',gate)]:
                metrics = {'candidate_alerts':len(group),
                           'accept':actions.count('accept'), 'warn':actions.count('warn'),'abstain':actions.count('abstain'),
                           'TP_accept':sum(int(r['y_true']) for r,a in zip(group,actions) if a=='accept'),
                           'FP_accept':sum(1-int(r['y_true']) for r,a in zip(group,actions) if a=='accept')}
                metrics['accept_coverage'] = metrics['accept']/len(group)
                metrics['true_alerts_not_accepted'] = positives-metrics['TP_accept']
                for k,v in metrics.items():
                    checks[name+'/'+k] = abs(v-archived[name][k]) < 1e-12
                observed[name]=metrics
            checks['accepted_members_identical'] = all(m==(g=='accept') for m,g in zip(margin,gate))
            f1 = 2*detector['TP']/(2*detector['TP']+detector['FP']+detector['FN'])
            checks['F1_from_archived_confusion'] = abs(f1-detector['F1']) < 1e-12
            paired = {}
            for m,g in zip(margin,gate):
                transition = ('accept' if m else 'warn')+' -> '+g
                paired[transition] = paired.get(transition,0)+1
            comparisons.append({'model':model,'condition':condition,'expected':archived,'observed_from_candidate_rows':observed,
                                'F1_recalculated_from_archived_confusion':f1,'AP_read_from_archive_not_recalculated':detector['AP'],
                                'paired_transitions':paired,'checks':checks})
            table.append({'model':model,'condition':condition,'detector_F1_from_archived_confusion':f1,
                          'detector_AP_archived_only':detector['AP'],'candidates':len(group),
                          'margin_accept':sum(margin),'gate_accept':gate.count('accept'),
                          'accepted_TP':observed['two_domain_gate']['TP_accept'],
                          'accepted_FP':observed['two_domain_gate']['FP_accept'],
                          'gate_warn':gate.count('warn'),'gate_abstain':gate.count('abstain'),
                          'accepted_members_identical':checks['accepted_members_identical']})
    passed = all(all(g['checks'].values()) for g in comparisons)
    result={'scope':'ARCHIVED_TABLE_RECONSTRUCTION_AND_PAIRED_CANDIDATE_AUDIT_NOT_FULL_PIPELINE',
            'all_checks_passed':passed,'paired_export_rows':len(rows),'compressed_export_sha256':digest,
            'decompressed_export_sha256':hashlib.sha256(raw).hexdigest(),
            'source_commit':'1f053ee40eb4d643f79dcd169e1201c4ec8193a4','comparisons':comparisons,
            'limits':['No detector training, full 4500-record inference, preprocessing, SHAP or source verification was rerun.',
                      'Average precision is copied from the archived summary; full 4500 prediction scores are not present in this package.',
                      'The 550 rows are candidate-model-condition entries, not 550 independent events or a complete split manifest.',
                      'The summary records a manifest SHA-256; a hash does not substitute for the manifest contents.',
                      'This package does not meet the independent revised-M4 evaluation request.']}
    outdir.mkdir(parents=True,exist_ok=True)
    (outdir/'table8_audit.json').write_text(json.dumps(result,indent=2)+'\n')
    with (outdir/'table8_reconstructed.csv').open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(table[0]));writer.writeheader();writer.writerows(table)
    if not passed:raise ValueError('A reproduction check failed; inspect table8_audit.json.')
    print(json.dumps({'all_checks_passed':passed,'paired_rows':len(rows),'comparisons':len(comparisons)}))


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--summary',type=Path,required=True)
    p.add_argument('--instances',type=Path,required=True)
    p.add_argument('--outdir',type=Path,required=True)
    a=p.parse_args();run(a.summary,a.instances,a.outdir)
