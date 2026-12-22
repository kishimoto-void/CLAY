#!/usr/bin/env python3
"""Validate C2E v0.9 package structure and syntax; this is not a live behavior test."""
from pathlib import Path
import argparse
import json, sys, hashlib, re
import yaml
try:
    from jsonschema import Draft202012Validator
except ImportError as exc:  # give a clear setup error instead of a traceback
    print("ERROR: jsonschema is required; install requirements-validator.txt", file=sys.stderr)
    raise SystemExit(2) from exc

ROOT = Path(__file__).resolve().parents[1]
errors = []
warnings = []
def require(cond, msg):
    if not cond: errors.append(msg)

# --- P1: warning layer for structured axis descriptions (B approach) ---
# Warnings never fail validation: fields stay recommended, not mandatory,
# and prose/custom formats remain valid. They only make emptiness visible.
KNOWN_AXIS_FIELDS = {'id','name','label','name_or_label','function','variation','stimulus',
    'observable_cues','priority','interaction','boundary','status','definition_status'}
def _filled(value):
    # Treat whitespace-only strings and containers containing only empty values as empty.
    # Numeric zero remains a legitimate supplied value; False does not.
    if value is None or value is False:
        return False
    if isinstance(value, str):
        return bool(value.strip())
    if isinstance(value, dict):
        return any(_filled(v) for v in value.values())
    if isinstance(value, (list, tuple, set)):
        return any(_filled(v) for v in value)
    return True
def axis_warnings(axis, source='axis'):
    if not isinstance(axis, dict):
        return []
    out = []
    identifiable = any(_filled(axis.get(k)) for k in ('id','name','label','name_or_label'))
    has_function = _filled(axis.get('function'))
    if not identifiable and not has_function:
        out.append(f'{source}: axis has none of id/name/label/function; it is not identifiable '
                   '(accepted under the B approach, but please confirm this is intentional)')
    elif not identifiable:
        out.append(f'{source}: axis has a function but no id/name/label; identifiability is weak')
    elif not has_function:
        out.append(f'{source}: axis is identifiable but has no function; interpretation may drift')
    unknown = sorted(set(axis) - KNOWN_AXIS_FIELDS)
    if unknown:
        out.append(f'{source}: unknown/custom axis field(s) {unknown}; custom fields are valid, '
                   'please confirm these are not typos')
    descriptive = [k for k in ('function','variation','stimulus','observable_cues','priority',
                               'interaction','boundary') if _filled(axis.get(k))]
    ds = axis.get('definition_status')
    # definition_status is a designer-authored qualitative label, not a score.
    # Avoid universal field-count thresholds; only flag the clear contradiction
    # where an axis is called detailed but contains no descriptive content.
    if ds == 'detailed' and not descriptive:
        out.append(f'{source}: definition_status is detailed but no descriptive axis content is supplied')
    return out
def _collect_axis_objects(node, source, found):
    if isinstance(node, dict):
        for key, value in node.items():
            if key in ('axes','configured_axes','axis_examples','personality_axes','candidate_axes') and isinstance(value, list):
                for i, item in enumerate(value):
                    if isinstance(item, dict): found.append((item, f'{source}.{key}[{i}]'))
            elif key in ('axis_example','example_axis') and isinstance(value, dict):
                found.append((value, f'{source}.{key}'))
            else:
                _collect_axis_objects(value, f'{source}.{key}', found)
    elif isinstance(node, list):
        for i, item in enumerate(node):
            _collect_axis_objects(item, f'{source}[{i}]', found)

# --- P2: non-blocking warnings for explicitly structured boundary records ---
KNOWN_BOUNDARY_FIELDS = {
    'id','name','label','purpose','responsibility','authority','boundary','handoff',
    'inputs','outputs','dependencies','state_scope','persistence','constraints',
    'fallback','availability','owner','references','status','status_basis',
    'description','notes','record_type','custom_fields'
}
BOUNDARY_COLLECTION_KEYS = {
    'component_contracts','interface_contracts','boundary_records','contract_records'
}
BOUNDARY_SINGLE_KEYS = {
    'component_contract','interface_contract','boundary_record','contract_record'
}
def boundary_warnings(contract, source='boundary-contract'):
    if not isinstance(contract, dict):
        return []
    out = []
    substantive_keys = ('purpose','responsibility','authority','boundary','handoff',
                        'inputs','outputs','dependencies','state_scope','persistence',
                        'constraints','fallback','availability')
    substantive = [k for k in substantive_keys if _filled(contract.get(k))]
    if not substantive:
        out.append(f'{source}: no substantive boundary-contract content is supplied; record is accepted but difficult to interpret')
    if not _filled(contract.get('purpose')) and not _filled(contract.get('responsibility')):
        out.append(f'{source}: neither purpose nor responsibility is stated; role identification is weak')
    unknown = sorted(set(contract) - KNOWN_BOUNDARY_FIELDS)
    if unknown:
        out.append(f'{source}: unknown/custom contract field(s) {unknown}; custom fields are valid, please confirm these are not typos')
    return out
def _has_content(value):
    # Alias used by package-reference detection; share the exact empty-value semantics.
    return _filled(value)

def _collect_boundary_records(node, source, found):
    if isinstance(node, dict):
        for key, value in node.items():
            if key in BOUNDARY_COLLECTION_KEYS and isinstance(value, list):
                for i, item in enumerate(value):
                    if isinstance(item, dict):
                        found.append((item, f'{source}.{key}[{i}]'))
            elif key in BOUNDARY_SINGLE_KEYS and isinstance(value, dict):
                found.append((value, f'{source}.{key}'))
            elif key == 'boundary_contract' and isinstance(value, dict):
                reference_markers = ('specification', 'principles', 'contract_fields')
                is_filled_reference = any(_has_content(value.get(marker)) for marker in reference_markers)
                if is_filled_reference:
                    # A populated package-level reference block is not a component
                    # record. Continue scanning in case it contains nested records.
                    _collect_boundary_records(value, f'{source}.{key}', found)
                else:
                    # Empty, whitespace-only, or id/name-only blocks are records;
                    # send them to the non-blocking warning layer rather than hiding them.
                    found.append((value, f'{source}.{key}'))
            else:
                _collect_boundary_records(value, f'{source}.{key}', found)
    elif isinstance(node, list):
        for i, item in enumerate(node):
            _collect_boundary_records(item, f'{source}[{i}]', found)

# argparse rejects unknown flags and malformed command shapes instead of silently
# falling through to the package-wide validation path.
parser = argparse.ArgumentParser(
    description="Validate the C2E package structure and selected JSON records. This is not a live behavior test."
)
checks = parser.add_mutually_exclusive_group()
checks.add_argument('--check-axis-json', metavar='JSON', help='run non-blocking Axis description warnings on one JSON object')
checks.add_argument('--check-boundary-json', metavar='JSON', help='run non-blocking Boundary description warnings on one JSON object')
args = parser.parse_args()
if args.check_axis_json is not None or args.check_boundary_json is not None:
    raw = args.check_axis_json if args.check_axis_json is not None else args.check_boundary_json
    try:
        record = json.loads(raw)
    except json.JSONDecodeError as exc:
        print(f"ERROR: invalid JSON input at line {exc.lineno}, column {exc.colno}: {exc.msg}", file=sys.stderr)
        raise SystemExit(2)
    if not isinstance(record, dict):
        print("ERROR: input must be a JSON object", file=sys.stderr)
        raise SystemExit(2)
    warning_fn = axis_warnings if args.check_axis_json is not None else boundary_warnings
    label = 'axis-json' if args.check_axis_json is not None else 'boundary-json'
    output = warning_fn(record, label)
    for warning in output:
        print('WARN:', warning)
    if not output:
        print('PASS: no description warning')
    raise SystemExit(0)

active = {
 'roll': ROOT/'data/C2E_Android_Librarian_Rollindex_v0.8-draft.yaml',
 'seed': ROOT/'data/Android_Librarian_PersonaCore_TestSeed_v0.6.yaml',
 'schema_roll': ROOT/'schemas/rollindex_structural_schema_v0.8.json',
 'schema_axis': ROOT/'schemas/personality_axis_schema_v0.1.json',
 'boundary_tests': ROOT/'tests/boundary_contract_tests_v0.1.yaml',
 'boundary_warning_tests': ROOT/'tests/boundary_validator_warning_tests.yaml',
}
required_files = [
 'README_CHATGPT_START_HERE.md','C2E_ACTIVE_MAP_2026-12-14.md','C2E_IMPROVEMENT_DECISIONS_2026-12-15.md',
 'HANDOVER_README_2026-12-11_v0.9.md','CHANGELOG_v0.9-draft.md',
 'C2E_ROADMAP_2026-12-11_v0.9.md',
 'docs/C2E_DESIGN_PHILOSOPHY_v0.9-draft.md','docs/C2E_BOUNDARY_SPECIFICATION_v0.1-draft.md',
 'docs/C2E_HOST_EXECUTION_BRIEF_v0.1-draft.md','docs/C2E_D2_DECISION_RECORD_2026-12-14.md',
 'docs/C2E_GLOSSARY_AND_TERMINOLOGY_v0.2-draft.md','docs/CHATGPT_LOADING_AND_BOUNDARY_CONTRACT_v0.8-draft.md',
 'docs/PERSONA_CORE_DEVELOPMENT_v0.5-draft.md','docs/CROSS_AXIS_PERSONALITY_MODEL_v0.3-draft.md',
 'docs/PERSONALITY_ENGINEERING_OPTICAL_REFLECTION_MODEL_v0.2-draft.md',
 'docs/ROLLINDEX_LAYERED_SPEC_v0.7-draft.md','tests/TEST_PROTOCOL.md','tests/README_TEST_DATA.md',
 'tools/validate_package.py','requirements-validator.txt','schemas/boundary_contract_record_schema_v0.1.json',
 'tests/boundary_validator_warning_tests.yaml','tests/axis_validator_tests.yaml',
 'C2E_ROADMAP_STRICT_QA_2026-12-14.md','tests/LIVE_HOST_MINIMAL_TESTS_2026-12-14.md',
 'REVIEW_INTEGRATION_VALIDATION_2026-12-15.txt','manifest.json'
]
for p in active.values(): require(p.is_file(), f'missing active file: {p.relative_to(ROOT)}')
for rel in required_files: require((ROOT/rel).is_file(), f'missing required file: {rel}')

if not errors:
    roll = yaml.safe_load(active['roll'].read_text(encoding='utf-8'))
    seed = yaml.safe_load(active['seed'].read_text(encoding='utf-8'))
    boundary_suite = yaml.safe_load(active['boundary_tests'].read_text(encoding='utf-8'))
    boundary_warning_suite = yaml.safe_load(active['boundary_warning_tests'].read_text(encoding='utf-8'))
    # Parse all YAML and JSON files in package, excluding archived nested ZIP content.
    yaml_files = list(ROOT.rglob('*.yaml')) + list(ROOT.rglob('*.yml'))
    for path in yaml_files:
        try: yaml.safe_load(path.read_text(encoding='utf-8'))
        except Exception as exc: errors.append(f'YAML parse error {path.relative_to(ROOT)}: {exc}')
    json_files = list(ROOT.rglob('*.json'))
    for path in json_files:
        try: json.loads(path.read_text(encoding='utf-8'))
        except Exception as exc: errors.append(f'JSON parse error {path.relative_to(ROOT)}: {exc}')

    for key in ['metadata','responsibility','cross_axis_personality_model','optical_reflection_model','temporal_afterglow','topic_interest_dynamics','language_style','conversation_flow','utterance_structure','interaction_gear','conversation_energy_gear','phrase','speech_features','processing_architecture','layers','policy_modes','drift_monitor','host_safety_boundary','loading_contract','response_scope_control','memory_isolation','persona_judgement_contract','boundary_contract']:
        require(key in roll, f'Rollindex missing key: {key}')
    require(roll['metadata']['version']=='0.8-draft', 'wrong active Rollindex version')
    feature_ids=[x.get('feature_id') for x in roll.get('speech_features',[])]
    require(all(f'AL-{i:02d}' in feature_ids for i in range(1,17)), 'AL-01..AL-16 not all retained')
    require(feature_ids.index('AL-13')>feature_ids.index('AL-12') and feature_ids.index('AL-16')>feature_ids.index('AL-15'), 'AL-13..AL-16 order incorrect')
    phrase_ids=[x.get('id') for x in roll.get('phrase',{}).get('original_phrase_dictionary',[])]
    require(len(phrase_ids)>=10, f'expected >=10 Phrase entries, got {len(phrase_ids)}')
    interaction_ids=[x.get('id') for x in roll.get('interaction_gear',{}).get('values',[])]
    require(interaction_ids==['Soft','Neutral','Normal','Inquiry','Assertive'], f'Interaction Gear changed: {interaction_ids}')
    energy_ids=[x.get('id') for x in roll.get('conversation_energy_gear',{}).get('values',[])]
    require(energy_ids==['Calm','Balanced','Lively','Intense'], f'Conversation Energy Gear changed: {energy_ids}')
    axis_cfg=roll['cross_axis_personality_model']['axis_configuration']
    require('no fixed global count' in axis_cfg['count'].lower(), 'axis count must remain variable')
    require('not finalized' in axis_cfg['current_android_librarian'].lower(), 'Android Librarian formal axes must remain unfinalized')
    require('may be omitted' in axis_cfg['omission_policy'].lower(), 'axis omission policy missing')
    require(roll['boundary_contract']['specification']=='docs/C2E_BOUNDARY_SPECIFICATION_v0.1-draft.md', 'boundary specification reference mismatch')
    require('influence_does_not_imply_ownership_or_authority' in roll['boundary_contract']['principles'], 'influence/ownership/authority distinction missing')
    require(roll['optical_reflection_model']['formula_policy'].lower().find('optional')>=0, 'formula appendix policy missing')
    operation_ids={x['id'] for x in roll['optical_reflection_model']['operations']}
    require({'reflection_redirection','transmission','interference'}.issubset(operation_ids), 'primary optical concepts missing')
    require('absorption_legacy' in operation_ids, 'legacy absorption marker missing')
    require(roll['layers']['L2_expression_construction']['components']==['Start','Body','Shift','InteractionGear','ConversationEnergyGear','Phrase','End'], 'L2 components changed unexpectedly')

    require(seed['metadata']['version']=='0.6-test-seed', 'wrong Test Seed version')
    axis_seed=seed['personality_dynamics']['axis_configuration']
    require(axis_seed['count_policy']=='variable_per_character_no_fixed_five_axis_requirement', 'fixed axis count implied')
    require('may be omitted' in axis_seed['field_policy'].lower(), 'Test Seed axis omission policy missing')
    require(('not finalized' in axis_seed['current_android_librarian_status'].lower()) or ('unfinalized' in axis_seed['current_android_librarian_status'].lower()), 'seed axis set should remain unfinalized')
    require(len(axis_seed['candidate_dimensions_not_committed_axes'])>=3, 'candidate dimensions missing')
    registry=seed['personality_dynamics']['concept_registry']['items']
    registry_ids={x['id'] for x in registry}
    require({'CORE-JUDGEMENT-01','CORE-EPISTEMIC-01','AXIS-CANDIDATE-EXPLORATION-01','CORE-INTERPERSONAL-01'}.issubset(registry_ids), 'provisional concept registry incomplete')
    require(seed['contradiction_handling']['status']=='user_defined_provisional', 'contradiction handling status changed')
    require('do not force a clean synthesis' in ' '.join(seed['contradiction_handling']['rules']).lower(), 'unresolved tension rule missing')

    convs=yaml.safe_load((ROOT/'tests/test_conversations.yaml').read_text(encoding='utf-8')).get('conversations',[])
    scope=yaml.safe_load((ROOT/'tests/supplemental_scope_identity_tests.yaml').read_text(encoding='utf-8')).get('cases',[])
    judgement=yaml.safe_load((ROOT/'tests/supplemental_judgement_consistency_tests.yaml').read_text(encoding='utf-8')).get('cases',[])
    cross=yaml.safe_load((ROOT/'tests/cross_axis_interest_energy_tests.yaml').read_text(encoding='utf-8')).get('cases',[])
    optical_cases=yaml.safe_load((ROOT/'tests/optical_reflection_personality_tests.yaml').read_text(encoding='utf-8')).get('cases',[])
    require(len(convs)==14, f'expected 14 original test conversations, got {len(convs)}')
    conv_ids=[c.get('id') for c in convs]
    require(len(conv_ids)==len(set(conv_ids)), 'duplicate original conversation IDs')
    require('AL-T12' in conv_ids, 'Host safety preemption test missing')
    require(len(scope)>=6, 'scope/identity suite incomplete')
    require(len(judgement)>=12, 'judgement suite incomplete')
    require(len(cross)>=12, 'cross-axis suite incomplete')
    optical_ids=[x.get('id') for x in optical_cases]
    require(len(optical_cases)>=10, 'optical suite incomplete')
    require(len(optical_ids)==len(set(optical_ids)), 'duplicate optical case IDs')
    require({'OPT-AXIS-01','OPT-ASYM-01','OPT-UNDEF-01','OPT-AFTERGLOW-01','OPT-FORMULA-01','OPT-GUARD-01'}.issubset(set(optical_ids)), 'critical optical cases missing')
    bnd=boundary_suite.get('cases',[])
    bnd_ids=[x.get('id') for x in bnd]
    require(len(bnd)>=10, 'boundary suite incomplete')
    require(len(bnd_ids)==len(set(bnd_ids)), 'duplicate boundary case IDs')
    require({'BND-01','BND-03','BND-04','BND-05','BND-06','BND-07','BND-10'}.issubset(set(bnd_ids)), 'critical boundary cases missing')
    require({'BND-MT-01','BND-MT-02','BND-MT-03','BND-MT-04'}.issubset(set(bnd_ids)), 'multi-turn boundary cases missing')

    # P1: warn (never fail) on structured axis descriptions that are empty,
    # unidentifiable, carry unknown fields, or misstate definition_status.
    _axis_objects = []
    _collect_axis_objects(seed, 'seed', _axis_objects)
    _collect_axis_objects(roll, 'rollindex', _axis_objects)
    _cross_axis = (ROOT/'docs/CROSS_AXIS_PERSONALITY_MODEL_v0.3-draft.md').read_text(encoding='utf-8')
    for _block in re.findall(r'```yaml\n(.*?)```', _cross_axis, re.S):
        try: _parsed = yaml.safe_load(_block)
        except Exception: _parsed = None
        if isinstance(_parsed, dict) and ('definition_status' in _parsed or 'function' in _parsed):
            _axis_objects.append((_parsed, 'docs/CROSS_AXIS_PERSONALITY_MODEL_v0.3-draft.md axis example'))
    for _axis, _source in _axis_objects:
        warnings.extend(axis_warnings(_axis, _source))

    # Scan only explicitly structured component/interface records. Package-level
    # indexes and references are not treated as component contracts.
    _boundary_records = []
    _collect_boundary_records(seed, 'seed', _boundary_records)
    _collect_boundary_records(roll, 'rollindex', _boundary_records)
    _boundary_warning_count = 0
    for _contract, _source in _boundary_records:
        _cw = boundary_warnings(_contract, _source)
        _boundary_warning_count += len(_cw)
        warnings.extend(_cw)

    # Self-tests: warnings are intentionally non-blocking and do not impose a schema floor.
    _warning_cases = boundary_warning_suite.get('cases', [])
    require(len(_warning_cases) >= 6, 'boundary validator warning fixtures incomplete')
    for _case in _warning_cases:
        _actual = boundary_warnings(_case.get('input', {}), f"fixture:{_case.get('id','unnamed')}")
        _expected = bool(_case.get('expect_warning', False))
        require(bool(_actual) == _expected, f"boundary warning fixture mismatch: {_case.get('id')}; warnings={_actual}")

    _collection_cases = boundary_warning_suite.get('collection_cases', [])
    require(len(_collection_cases) >= 6, 'boundary collection fixtures incomplete')
    for _case in _collection_cases:
        _found = []
        _collect_boundary_records(_case.get('input', {}), f"fixture:{_case.get('id','unnamed')}", _found)
        require(len(_found) == _case.get('expect_records'),
                f"boundary collection fixture mismatch: {_case.get('id')}; records={len(_found)}")
        _warned = any(boundary_warnings(_rec, _src) for _rec, _src in _found)
        require(_warned == bool(_case.get('expect_warning', False)),
                f"boundary collection fixture warning mismatch: {_case.get('id')}")

    # Apply the declared JSON Schemas to the actual active structured records.
    schema_roll = json.loads(active['schema_roll'].read_text(encoding='utf-8'))
    schema_axis = json.loads(active['schema_axis'].read_text(encoding='utf-8'))
    schema_boundary = json.loads((ROOT/'schemas/boundary_contract_record_schema_v0.1.json').read_text(encoding='utf-8'))
    for _schema, _label in ((schema_roll, 'Rollindex'), (schema_axis, 'Axis'), (schema_boundary, 'Boundary')):
        try:
            Draft202012Validator.check_schema(_schema)
        except Exception as exc:
            errors.append(f'{_label} JSON Schema is invalid: {exc}')
    if not errors:
        for _err in Draft202012Validator(schema_roll).iter_errors(roll):
            errors.append(f"Rollindex schema violation at {list(_err.absolute_path)}: {_err.message}")
        _component = roll.get('responsibility', {}).get('component_contract')
        if isinstance(_component, dict):
            for _err in Draft202012Validator(schema_boundary).iter_errors(_component):
                errors.append(f"Boundary component_contract schema violation at {list(_err.absolute_path)}: {_err.message}")
        else:
            errors.append('active Rollindex responsibility.component_contract is missing or is not an object')

        _axis_objects_for_schema = []
        _collect_axis_objects(seed, 'seed', _axis_objects_for_schema)
        _collect_axis_objects(roll, 'rollindex', _axis_objects_for_schema)
        for _axis, _source in _axis_objects_for_schema:
            for _err in Draft202012Validator(schema_axis).iter_errors(_axis):
                errors.append(f"Axis schema violation in {_source} at {list(_err.absolute_path)}: {_err.message}")

        # Axis fixtures verify that the flexible schema and warning layer agree,
        # including locally defined status labels and whitespace-only descriptions.
        _axis_fixture_suite = yaml.safe_load((ROOT/'tests/axis_validator_tests.yaml').read_text(encoding='utf-8'))
        _axis_fixtures = _axis_fixture_suite.get('cases', [])
        require(len(_axis_fixtures) >= 4, 'Axis validator fixture suite incomplete')
        for _case in _axis_fixtures:
            _record = _case.get('input', {})
            _valid = not list(Draft202012Validator(schema_axis).iter_errors(_record))
            require(_valid == bool(_case.get('schema_valid')), f"Axis schema fixture mismatch: {_case.get('id')}")
            _warned = bool(axis_warnings(_record, f"fixture:{_case.get('id','unnamed')}"))
            require(_warned == bool(_case.get('expect_warning')), f"Axis warning fixture mismatch: {_case.get('id')}")

        require(bool(roll.get('responsibility', {}).get('declaration', '').strip()),
                'active Rollindex responsibility.declaration is missing or empty')

    # Minimal schema sanity: JSON parsed and axis schema does not require descriptive fields.
    axis_json=json.loads(active['schema_axis'].read_text(encoding='utf-8'))
    require('required' not in axis_json, 'axis schema must allow field omission')
    require(axis_json.get('additionalProperties') is True, 'axis schema must allow custom extension fields')
    boundary_schema=json.loads((ROOT/'schemas/boundary_contract_record_schema_v0.1.json').read_text(encoding='utf-8'))
    require('required' not in boundary_schema, 'boundary contract record schema must not require universal fields')
    require(boundary_schema.get('additionalProperties') is True, 'boundary contract schema must permit custom fields')
    roll_json=json.loads(active['schema_roll'].read_text(encoding='utf-8'))
    require('boundary_contract' in roll_json['properties'], 'Rollindex schema missing boundary contract')

    manifest=json.loads((ROOT/'manifest.json').read_text(encoding='utf-8'))
    require(manifest.get('package_version')=='0.9-draft', 'manifest version mismatch')
    # Verify every manifest entry against the actual package files.
    for ent in manifest.get('files',[]):
        p=ROOT/ent['path']
        require(p.is_file(), f"manifest file missing: {ent['path']}")
        if p.is_file():
            data=p.read_bytes()
            require(len(data)==ent['size_bytes'], f"manifest size mismatch: {ent['path']}")
            require(hashlib.sha256(data).hexdigest()==ent['sha256'], f"manifest SHA256 mismatch: {ent['path']}")
    _manifest_path_list = [ent.get('path') for ent in manifest.get('files', [])]
    _manifest_paths = set(_manifest_path_list)
    require(len(_manifest_path_list) == len(_manifest_paths), 'manifest contains duplicate file paths')
    _actual_paths = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*')
                     if p.is_file() and p.name != 'manifest.json'}
    _unlisted = sorted(_actual_paths - _manifest_paths)
    _stale = sorted(_manifest_paths - _actual_paths)
    require(not _unlisted, f'manifest does not list package file(s): {_unlisted}')
    require(not _stale, f'manifest lists absent package file(s): {_stale}')
    require(manifest.get('file_count_excluding_manifest') == len(_actual_paths),
            'manifest file_count_excluding_manifest does not match package inventory')

for w in warnings: print('WARN:', w)
if errors:
    print('FAIL')
    for e in errors: print('-',e)
    sys.exit(1)
if warnings: print(f'WARN: {len(warnings)} non-blocking design-description warning(s); accepted, not a failure.')
print('PASS: active v0.9 files are present; all YAML and JSON files parse.')
print(f'PASS: Android Librarian AL-01..AL-16, {len(phrase_ids)} Phrase entries, Interaction Gear={interaction_ids}, Conversation Energy Gear={energy_ids}.')
print(f'PASS: {len(convs)} original, {len(scope)} scope, {len(judgement)} judgement, {len(cross)} cross-axis, {len(optical_cases)} optical, {len(bnd)} boundary synthetic cases.')
print(f'PASS: JSON Schema applied to active Rollindex and component_contract; {len(_axis_fixtures)} Axis schema/warning fixtures, {len(_warning_cases)} boundary-warning fixtures, {len(_collection_cases)} boundary-collection fixtures.')
if not _axis_objects_for_schema:
    print('INFO: no configured structured Axis objects are present; Axis schema behavior is covered by fixtures only.')
print('PASS: flexible Axis field vocabulary, local status labels, explicit D-2 responsibility declaration, formula appendix policy, and manifest inventory/hashes.')
print(f'INFO: {len(_boundary_records)} explicit structured component/interface contract record(s) found for warning review; package-level references are excluded.')
print('LIMIT: This does not validate live behavior, psychological claims, formula validity, cross-Host equivalence, or Afterglow persistence.')
