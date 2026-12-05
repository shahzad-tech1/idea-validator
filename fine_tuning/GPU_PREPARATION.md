# Isolated GPU environment preparation

## Installed environment

The isolated `.venv-t06-gpu` environment was installed with authorization and
tested locally. Python 3.11.9, PyTorch 2.11.0+cu128, transformers 5.26.0,
peft 0.22.0, accelerate 1.16.0, bitsandbytes 0.50.2, datasets 5.2.0, and
trl 1.19.0 are installed. The complete package listing is in
`.venv-t06-gpu/installed-versions.txt`. PyTorch detected the RTX 4060 Laptop
GPU with 8,188 MiB of VRAM, a CUDA tensor calculation succeeded, and
bitsandbytes NF4 quantization/dequantization ran on the GPU. `pip check`
reported no broken requirements. Trainer imports and configuration creation
worked; a real model load or training run has not been verified. No model
weights have been downloaded. The original interpreter remains CPU-only.

The commands below document the earlier preparation and are not required to
reinstall the environment.

## Earlier preparation

Before installation, observed locally: RTX 4060 Laptop GPU, 8,188 MiB VRAM, NVIDIA driver 616.92,
Python 3.11.9, and PyTorch 2.15.0+cpu (`torch.version.cuda` is None and CUDA is
unavailable). Transformers, PEFT, Accelerate, bitsandbytes, datasets and TRL
are not installed in this interpreter. D: reported approximately 44.31 GiB free.
At that point no model or training package had been downloaded for this setup.

The following commands illustrate how to prepare a separate virtual
environment rather than altering the existing interpreter:

```powershell
python -m venv .venv-t06-gpu
.\.venv-t06-gpu\Scripts\python -m pip install --upgrade pip
.\.venv-t06-gpu\Scripts\python -m pip install torch --index-url https://download.pytorch.org/whl/cu128
.\.venv-t06-gpu\Scripts\python -m pip install transformers peft accelerate bitsandbytes datasets trl
.\.venv-t06-gpu\Scripts\python -c "import torch; print(torch.__version__, torch.version.cuda, torch.cuda.is_available())"
```

This is a candidate, not a tested compatibility matrix: resolve and record the
actual package versions, confirm the CUDA-enabled wheel and bitsandbytes work on
Windows, and check the model and library licenses before training. PyTorch's
official Windows selector lists CUDA 12.8; Hugging Face documents Windows and
NVIDIA support for bitsandbytes. Downloads can consume multiple GiB plus model
storage; exact sizes depend on resolved wheels and have not been measured.
The existing trainer is LoRA, not a verified 4-bit QLoRA configuration; 8 GB
fit is not guaranteed. Do not start training until data, human reviews, held-out
evaluation and explicit training authorization are ready.

Sources: https://pytorch.org/get-started/locally/ and
https://huggingface.co/docs/bitsandbytes/installation
