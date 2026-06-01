"""Phase 2: Safe model loading and get_params extraction from pipeline objects inside joblib dicts."""
import joblib, json, os, csv

ROOT = r"C:\Users\user\Desktop\科研小论文\hea_v7"
model_dir = os.path.join(ROOT, "models", "feature_optimized_mainline_v2_refreeze_completion")
out_dir = os.path.join(ROOT, "reports", "derived_ml_hyperparameter_provenance_recovery_v1")
os.makedirs(out_dir, exist_ok=True)

files = sorted([f for f in os.listdir(model_dir) if f.endswith('.joblib')])
results = []

for fname in files:
    path = os.path.join(model_dir, fname)
    task = fname.replace('__v2_refreeze_candidate.joblib', '')
    d = joblib.load(path)
    pipe = d.get('pipeline')

    entry = {
        'task': task, 'file': fname,
        'kind': str(d.get('kind', '')),
        'subset_id': str(d.get('subset_id', '')),
        'model_name': str(d.get('model', '')),
        'feature_count': len(d.get('features', [])),
        'pipeline_class': '', 'status': '', 'params': {}, 'error': ''
    }

    if pipe is None:
        entry['status'] = 'no_pipeline_in_dict'
    elif hasattr(pipe, 'get_params'):
        entry['pipeline_class'] = type(pipe).__name__
        params = pipe.get_params(deep=True)
        entry['params'] = {k: str(v) for k, v in params.items()}
        entry['status'] = 'extracted'
    else:
        entry['status'] = 'no_get_params_on_pipeline'
        entry['error'] = str(type(pipe).__name__)

    results.append(entry)
    model_params = {k: v for k, v in entry['params'].items()
                    if k.startswith('model__') and not k.endswith('__random_state')}
    print("{}: {} | {} | model={} | features={}".format(
        task, entry['status'], entry['pipeline_class'],
        entry['model_name'], entry['feature_count']))
    for k, v in sorted(model_params.items()):
        print("    {} = {}".format(k, v))

# Write CSV
csv_path = os.path.join(out_dir, 'phase2_get_params_extraction.csv')
with open(csv_path, 'w', newline='', encoding='utf-8') as f:
    fields = ['task', 'file', 'kind', 'subset_id', 'model_name',
              'feature_count', 'pipeline_class', 'status', 'params_json', 'error']
    w = csv.DictWriter(f, fieldnames=fields)
    w.writeheader()
    for r in results:
        row = {k: r[k] for k in fields if k != 'params_json'}
        row['params_json'] = json.dumps(r['params'], ensure_ascii=False) if r['params'] else ''
        w.writerow(row)

# Write per-task JSON
for r in results:
    json_path = os.path.join(out_dir, "{}__params.json".format(r['task']))
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump({
            'task': r['task'], 'kind': r['kind'],
            'subset_id': r['subset_id'], 'model_name': r['model_name'],
            'feature_count': r['feature_count'],
            'pipeline_class': r['pipeline_class'], 'params': r['params']
        }, f, indent=2, ensure_ascii=False)

print("\nDone. {} models processed. Output: {}".format(len(results), csv_path))
