import json
import os
import time
import traceback
from pathlib import Path

os.environ['HF_HUB_OFFLINE'] = '1'
os.environ['TRANSFORMERS_OFFLINE'] = '1'
os.environ['WANDB_DISABLED'] = 'true'
import bitsandbytes as bnb
import torch
from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig

root = Path(__file__).resolve().parents[2]
out = Path(__file__).resolve().parent
log = (out / 'metrics.jsonl').open('a', encoding='utf-8', buffering=1)
start = time.perf_counter()
def record(**data):
    data['elapsed_seconds'] = round(time.perf_counter() - start, 3)
    line = json.dumps(data, ensure_ascii=False)
    print(line, flush=True)
    log.write(line + '\n')

try:
    torch.manual_seed(42)
    torch.cuda.reset_peak_memory_stats()
    path = str(root / 'models' / 'Qwen2.5-1.5B-Instruct')
    tokenizer = AutoTokenizer.from_pretrained(path, local_files_only=True)
    rows = [json.loads(line) for line in (root / '.tmp-t06-draft' / 'train.jsonl').read_text(encoding='utf-8').splitlines() if line.strip()]
    samples = []
    for row in rows:
        messages = row['messages']
        if messages[-1]['role'] != 'assistant':
            continue
        prompt = tokenizer.apply_chat_template(messages[:-1], tokenize=True, add_generation_prompt=True, return_dict=False)
        full = tokenizer.apply_chat_template(messages, tokenize=True, add_generation_prompt=False, return_dict=False)
        if list(full[:len(prompt)]) != list(prompt):
            raise ValueError('Prompt is not a prefix of the full conversation')
        if len(prompt) < len(full) <= 1024:
            samples.append((row['id'], list(full), len(prompt)))
    if len(samples) < 11:
        raise ValueError(f'Only {len(samples)} eligible examples')
    dtype = torch.bfloat16 if torch.cuda.is_bf16_supported() else torch.float16
    record(event='start', gpu=torch.cuda.get_device_name(0), source='.tmp-t06-draft/train.jsonl', eligible_examples=len(samples), max_sequence_tokens=1024, dtype=str(dtype), torch=torch.__version__)
    quant = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type='nf4', bnb_4bit_use_double_quant=True, bnb_4bit_compute_dtype=dtype)
    model = AutoModelForCausalLM.from_pretrained(path, local_files_only=True, quantization_config=quant, device_map={'': 0}, dtype=dtype, use_kernels=False)
    model.config.use_cache = False
    model = prepare_model_for_kbit_training(model, use_gradient_checkpointing=True, gradient_checkpointing_kwargs={'use_reentrant': False})
    model = get_peft_model(model, LoraConfig(r=16, lora_alpha=32, lora_dropout=0.05, target_modules='all-linear', task_type='CAUSAL_LM'))
    model.train()
    trainable, total = model.get_nb_trainable_parameters()
    record(event='model_ready', trainable=trainable, total=total, nf4_layers=sum(isinstance(m, bnb.nn.Linear4bit) for m in model.modules()), gradient_checkpointing=model.is_gradient_checkpointing, allocated_mib=round(torch.cuda.memory_allocated()/2**20, 2))
    optimizer = torch.optim.AdamW((p for p in model.parameters() if p.requires_grad), lr=2e-4)
    for index, (example_id, tokens, prompt_length) in enumerate(samples[:11], 1):
        step_start = time.perf_counter()
        ids = torch.tensor([tokens], device='cuda')
        labels = ids.clone()
        labels[:, :prompt_length] = -100
        optimizer.zero_grad(set_to_none=True)
        loss = model(input_ids=ids, attention_mask=torch.ones_like(ids), labels=labels).loss
        if not torch.isfinite(loss):
            raise RuntimeError('Non-finite forward loss')
        loss.backward()
        grads = [p.grad for p in model.parameters() if p.requires_grad and p.grad is not None]
        if not grads or not all(torch.isfinite(g).all().item() for g in grads):
            raise RuntimeError('Missing or non-finite gradients')
        grad_norm = torch.nn.utils.clip_grad_norm_((p for p in model.parameters() if p.requires_grad), 1.0)
        probe = next(p for n, p in model.named_parameters() if 'lora_B' in n and p.grad is not None and torch.count_nonzero(p.grad).item())
        before = probe.detach().clone()
        optimizer.step()
        if not torch.isfinite(probe).all() or torch.equal(before, probe):
            raise RuntimeError('Optimizer did not produce a finite parameter update')
        torch.cuda.synchronize()
        seconds = time.perf_counter() - step_start
        record(event='step', step=index, example_id=example_id, loss=float(loss.detach()), gradient_norm=float(grad_norm), tokens=len(tokens), supervised_tokens=len(tokens)-prompt_length, seconds=round(seconds, 3), tokens_per_second=round(len(tokens)/seconds, 2), peak_allocated_mib=round(torch.cuda.max_memory_allocated()/2**20, 2), peak_reserved_mib=round(torch.cuda.max_memory_reserved()/2**20, 2), optimizer_update_verified=True)
    model.save_pretrained(out / 'adapter', safe_serialization=True)
    record(event='complete', steps=11, adapter='adapter', peak_allocated_mib=round(torch.cuda.max_memory_allocated()/2**20, 2), peak_reserved_mib=round(torch.cuda.max_memory_reserved()/2**20, 2))
except Exception as exc:
    record(event='error', error=repr(exc), traceback=traceback.format_exc())
    raise
finally:
    log.close()
