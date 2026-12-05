"""Exercise M10's real local adapter through its HTTP application."""
import importlib
import json
import os
from pathlib import Path

os.environ.setdefault('HF_HUB_OFFLINE', '1')
os.environ.setdefault('TRANSFORMERS_OFFLINE', '1')
os.environ['M10_MODEL_PATH'] = str(Path('models/Qwen2.5-1.5B-Instruct').resolve())
os.environ['M10_ADAPTER_PATH'] = str(Path('models/artifacts/provisional-qlora-20261205/adapter').resolve())
from fastapi.testclient import TestClient

m10 = importlib.import_module('services.m10-scorer.main')
row = json.loads(Path('.tmp-t06-draft/validation.jsonl').read_text(encoding='utf-8').splitlines()[0])
payload = json.loads(row['messages'][1]['content'])
with TestClient(m10.app) as client:
    result = client.post('/score', json=payload)
    print(json.dumps({'status': result.status_code, 'response': result.json()}, ensure_ascii=False))
