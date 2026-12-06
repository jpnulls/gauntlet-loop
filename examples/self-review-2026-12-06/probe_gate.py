#!/usr/bin/env python3
"""Independent CLI boundary probes; all generated files stay beside this script."""
from __future__ import annotations

import copy
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import time

AUDIT = Path(os.environ.get('PROOFCRAFT_AUDIT_DIR', 'proofcraft-probe-output')).resolve()
AUDIT.mkdir(parents=True, exist_ok=True)
SKILL = Path(os.environ.get('PROOFCRAFT_SKILL_DIR', 'skills/jp-proofcraft')).resolve()
GATE = SKILL / 'scripts/gate.py'
ROLES = ['design', 'content', 'language', 'visual_qa']
ENV = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', TMPDIR=str(AUDIT / 'tmp'))
(AUDIT / 'tmp').mkdir(exist_ok=True)


def write_json(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=False,
                      allow_nan=False).encode('utf-8')


def digest(value):
    return hashlib.sha256(canonical(value)).hexdigest()


def capture(command, cwd, receipt):
    start = time.monotonic()
    result = subprocess.run(command, cwd=cwd, env=ENV, text=True, capture_output=True,
                            timeout=60)
    record = {'command': command, 'cwd': str(cwd), 'exit_code': result.returncode,
              'stdout': result.stdout, 'stderr': result.stderr,
              'elapsed_seconds': time.monotonic() - start,
              'environment_overrides': {k: ENV[k] for k in ['PYTHONDONTWRITEBYTECODE', 'TMPDIR']}}
    write_json(receipt, record)
    return record


def base_fixture(name):
    root = AUDIT / 'fixtures' / name
    root.mkdir(parents=True, exist_ok=True)
    (root / 'artifact.txt').write_text('Arithmetic fixture: 2 + 2 = 4.\n', encoding='utf-8')
    capture([sys.executable, '-c', 'assert 2 + 2 == 4; print(4)'], root,
            root / 'arithmetic-receipt.json')
    contract = {
        'schema_version': 2,
        'run_id': 'independent-gate-audit-' + name,
        'threshold': 9,
        'visual_mode': 'text',
        'max_rounds': None,
        'deliverables': ['artifact.txt'],
        'required_checks': ['arithmetic'],
        'check_evidence_kinds': {'arithmetic': ['test']},
        'required_coverage': [{'id': 'primary-content', 'deliverable': 'artifact.txt',
                               'description': 'Synthetic parser fixture: arithmetic statement.',
                               'evidence_kinds': ['source'], 'review_roles': ROLES}],
        'criteria': {role: ['c0', 'c1', 'c2', 'c3', 'c4'] for role in ROLES},
        'brief': {'purpose': 'Boundary test of record validation; not a claim of actual quality.'},
    }
    files = {p: hashlib.sha256((root / p).read_bytes()).hexdigest()
             for p in ['artifact.txt', 'arithmetic-receipt.json']}
    snapshot = {'id': digest({'files': files}), 'files': files}
    report = {
        'schema_version': 2, 'round': 1, 'contract_hash': digest(contract),
        'snapshot': snapshot,
        'evidence': {'artifact': {'path': 'artifact.txt', 'kind': 'source'},
                     'check': {'path': 'arithmetic-receipt.json', 'kind': 'test'}},
        'coverage': [{'id': 'primary-content', 'evidence': ['artifact']}],
        'critics': [{'role': role, 'snapshot_id': snapshot['id'], 'review': 'full',
                    'criteria': [{'id': 'c' + str(i), 'points': 2, 'evidence': ['artifact'],
                                  'reason': 'Synthetic structural fixture, not a real quality review.'}
                                 for i in range(5)], 'findings': []}
                   for role in ROLES],
        'checks': [{'id': 'arithmetic', 'status': 'pass', 'evidence': ['check']}],
        'elapsed_seconds': None, 'cost': None,
    }
    return root, contract, report


def fixture_snapshot(root, report, paths):
    files = {p: hashlib.sha256((root / p).read_bytes()).hexdigest() for p in paths}
    report['snapshot'] = {'id': digest({'files': files}), 'files': files}
    for critic in report['critics']:
        critic['snapshot_id'] = report['snapshot']['id']


def execute(name, expected_decision, expected_code, mutator=lambda r, c, p: None):
    root, contract, report = base_fixture(name)
    mutator(root, contract, report)
    report['contract_hash'] = digest(contract)
    write_json(root / 'contract.json', contract)
    write_json(root / 'report.json', report)
    command = [sys.executable, str(GATE), 'check', '--root', str(root), '--contract',
               str(root / 'contract.json'), '--report', str(root / 'report.json')]
    receipt = capture(command, root, root / 'gate-receipt.json')
    try:
        observed = json.loads(receipt['stdout'])
    except json.JSONDecodeError:
        observed = {'decision': 'NON_JSON_OUTPUT'}
    result = {'name': name, 'expected_decision': expected_decision,
              'expected_exit_code': expected_code, 'observed_exit_code': receipt['exit_code'],
              'observed': observed,
              'matched': observed.get('decision') == expected_decision
                         and receipt['exit_code'] == expected_code,
              'receipt': str(root / 'gate-receipt.json')}
    return result


def missing_primary(root, contract, report):
    fixture_snapshot(root, report, ['arithmetic-receipt.json'])
    report['evidence'].pop('artifact')
    for critic in report['critics']:
        for criterion in critic['criteria']:
            criterion['evidence'] = ['check']
    contract['required_coverage'][0]['evidence_kinds'] = ['test']
    report['coverage'][0]['evidence'] = ['check']


def second_output_without_coverage(root, contract, report):
    (root / 'second.txt').write_text('Second output fixture.\n', encoding='utf-8')
    contract['deliverables'].append('second.txt')
    contract['required_coverage'].append({'id': 'second-output', 'deliverable': 'second.txt',
                                        'description': 'Separate second-output coverage.',
                                        'evidence_kinds': ['source'], 'review_roles': ROLES})
    fixture_snapshot(root, report, ['artifact.txt', 'arithmetic-receipt.json', 'second.txt'])


def uncited_coverage(root, contract, report):
    report['evidence']['uncited'] = {'path': 'artifact.txt', 'kind': 'source'}
    report['coverage'][0]['evidence'] = ['uncited']


def changed_bytes(root, contract, report):
    (root / 'artifact.txt').write_text('Changed after the declared review.\n', encoding='utf-8')


def budget_time(seconds):
    def mutate(root, contract, report):
        contract['time_limit_minutes'] = 1
        report['elapsed_seconds'] = seconds
    return mutate


def budget_cost(amount, measurement='metered', currency='USD'):
    def mutate(root, contract, report):
        contract['cost_limit'] = {'amount': 1, 'currency': 'USD'}
        report['cost'] = {'amount': amount, 'currency': currency, 'measurement': measurement}
    return mutate


def at_cap(root, contract, report):
    contract['max_rounds'] = 1


def capped_gap(root, contract, report):
    at_cap(root, contract, report)
    report['critics'][0]['criteria'][0]['evidence'] = []


def capped_failure(root, contract, report):
    at_cap(root, contract, report)
    report['critics'][0]['criteria'][0]['points'] = 0


def after_cap(root, contract, report):
    at_cap(root, contract, report)
    report['round'] = 2


def mixed_coverage_kinds(root, contract, report):
    report['coverage'][0]['evidence'] = ['artifact', 'check']


def mixed_check_kinds(root, contract, report):
    report['checks'][0]['evidence'] = ['check', 'artifact']


def serious_finding(root, contract, report):
    report['critics'][0]['findings'] = [{'severity': 'major', 'location': 'artifact.txt',
                                       'problem': 'Synthetic declared defect.', 'criteria': ['c0']}]


def ordinary_major(root, contract, report):
    serious_finding(root, contract, report)
    report['critics'][0]['criteria'][0]['points'] = 1.5


def both_overruns(root, contract, report):
    budget_time(61)(root, contract, report)
    budget_cost(1.01)(root, contract, report)


def receipt_in_snapshot(root, contract, report):
    contract['execution_receipt'] = 'arithmetic-receipt.json'


def legacy_limitations(root, contract, report):
    contract['schema_version'] = report['schema_version'] = 1
    contract['time_limit_minutes'] = 1
    report['elapsed_seconds'] = 61


def main():
    tracked = ['scripts/gate.py', 'scripts/test_gate.py', 'references/protocol.md', 'SKILL.md']
    original_hashes = {p: hashlib.sha256((SKILL / p).read_bytes()).hexdigest() for p in tracked}
    suite = capture([sys.executable, '-m', 'unittest', 'discover', '-s', str(SKILL / 'scripts'),
                     '-p', 'test_gate.py', '-v'], AUDIT, AUDIT / 'existing-tests-receipt.json')
    probes = [
        ('complete_v2', 'PASS', 0, lambda r, c, p: None),
        ('primary_omitted', 'BLOCKED', 1, missing_primary),
        ('second_output_uncovered', 'BLOCKED', 1, second_output_without_coverage),
        ('coverage_not_cited', 'BLOCKED', 1, uncited_coverage),
        ('coverage_valid_plus_wrong_kind', 'BLOCKED', 1, mixed_coverage_kinds),
        ('check_valid_plus_wrong_kind', 'BLOCKED', 1, mixed_check_kinds),
        ('post_review_artifact_change', 'BLOCKED', 1, changed_bytes),
        ('cached_review', 'VERIFY', 1,
         lambda r, c, p: p['critics'][0].update(review='cached')),
        ('cap_valid_final_candidate', 'PASS', 0, at_cap),
        ('cap_evidence_gap', 'BLOCKED', 1, capped_gap),
        ('cap_quality_failure', 'ROUND_LIMIT', 1, capped_failure),
        ('beyond_candidate_cap', 'INVALID', 2, after_cap),
        ('time_unknown', 'BLOCKED', 1, budget_time(None)),
        ('time_exact_boundary', 'PASS', 0, budget_time(60)),
        ('time_overrun', 'TIME_LIMIT', 1, budget_time(60.001)),
        ('cost_unknown', 'BLOCKED', 1, budget_cost(None, 'unknown')),
        ('cost_estimated', 'BLOCKED', 1, budget_cost(0.5, 'estimated')),
        ('cost_wrong_currency', 'BLOCKED', 1, budget_cost(0.5, 'metered', 'EUR')),
        ('cost_exact_boundary', 'PASS', 0, budget_cost(1)),
        ('cost_overrun', 'COST_LIMIT', 1, budget_cost(1.01)),
        ('both_overruns', 'TIME_LIMIT', 1, both_overruns),
        ('major_full_score_contradiction', 'INVALID', 2, serious_finding),
        ('major_still_above_threshold', 'REVISE', 1, ordinary_major),
        ('execution_receipt_in_snapshot', 'INVALID', 2, receipt_in_snapshot),
        ('schema1_known_limitations', 'PASS', 0, legacy_limitations),
    ]
    results = [execute(*probe) for probe in probes]
    final_hashes = {p: hashlib.sha256((SKILL / p).read_bytes()).hexdigest() for p in tracked}
    summary = {'suite_exit_code': suite['exit_code'], 'suite_stderr': suite['stderr'],
               'source_hashes_before': original_hashes, 'source_hashes_after': final_hashes,
               'installed_files_unchanged': original_hashes == final_hashes,
               'probe_count': len(results), 'matched_count': sum(r['matched'] for r in results),
               'results': results}
    write_json(AUDIT / 'summary.json', summary)
    print(json.dumps({'suite_exit_code': suite['exit_code'],
                      'installed_files_unchanged': summary['installed_files_unchanged'],
                      'probe_count': len(results), 'matched_count': summary['matched_count'],
                      'mismatches': [r for r in results if not r['matched']]}, indent=2))
    return 0 if suite['exit_code'] == 0 and all(r['matched'] for r in results) else 1


if __name__ == '__main__':
    raise SystemExit(main())
