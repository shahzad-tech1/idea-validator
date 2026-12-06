"""Evaluate the existing adapter on three unchanged validation examples."""
import json
import os
from pathlib import Path

os.environ['HF_HUB_OFFLINE'] = '1'
os.environ['TRANSFORMERS_OFFLINE'] = '1'
import torch
from peft import PeftModel
from transformers import AutoModelForCausalLM, AutoTokenizer

base = 'models/Qwen2.5-1.5B-Instruct'
adapter = '.tmp-t06-provisional-qlora-v2/adapter'
rows = [json.loads(x) for x in Path('.tmp-t06-draft/validation.jsonl').read_text(encoding='utf-8').splitlines()][:3]
t = AutoTokenizer.from_pretrained(base, local_files_only=True)
m = AutoModelForCausalLM.from_pretrained(base, local_files_only=True, device_map='auto', use_kernels=False)
m = PeftModel.from_pretrained(m, adapter).eval()
for row in rows:
    inputs = t.apply_chat_template(row['messages'][:-1], tokenize=True, add_generation_prompt=True, return_tensors='pt', return_dict=False).to(m.device)
    with torch.inference_mode():
        out = m.generate(inputs, max_new_tokens=1024, do_sample=False, pad_token_id=t.eos_token_id)
    raw = t.decode(out[0][inputs.shape[-1]:], skip_special_tokens=True)
    try:
        from services.shared.schemas import ScoreResponse
        result = ScoreResponse.model_validate_json(raw)
        print(json.dumps({'id': row['id'], 'valid': True, 'dimensions': len(result.scores), 'tokens': out.shape[-1]-inputs.shape[-1]}), flush=True)
    except Exception as e:
        print(json.dumps({'id': row['id'], 'valid': False, 'error': str(e)[:250], 'tokens': out.shape[-1]-inputs.shape[-1], 'tail': raw[-150:]}), flush=True)
