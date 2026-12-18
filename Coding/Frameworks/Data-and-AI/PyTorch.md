---
id: coding.frameworks.data-and-ai.pytorch
title: "PyTorch"
type: reference
domain: Coding
related:
  - Coding/Languages/General-Purpose/python.md
  - Coding/Frameworks/Data-and-AI/TensorFlow.md
---

# PyTorch

## Kapan dipakai
Riset dan production deep learning; ekosistem utama untuk model modern.

## Sintaks inti
```python
import torch
from torch import nn

device = "cuda" if torch.cuda.is_available() else "cpu"
model = nn.Sequential(nn.Linear(20, 64), nn.ReLU(), nn.Linear(64, 2)).to(device)
opt = torch.optim.AdamW(model.parameters(), lr=3e-4)
loss_fn = nn.CrossEntropyLoss()

model.train()
for x, y in train_loader:
    x, y = x.to(device), y.to(device)
    opt.zero_grad()
    loss = loss_fn(model(x), y)
    loss.backward()
    opt.step()

model.eval()
with torch.inference_mode():
    preds = model(x_val.to(device)).argmax(dim=1)

torch.save(model.state_dict(), "model.pt")
model.load_state_dict(torch.load("model.pt", map_location=device, weights_only=True))
```

## Idiom
- `Dataset` + `DataLoader`; custom model turunan `nn.Module`.
- Mixed precision dengan `torch.autocast`.
- `torch.compile(model)` untuk percepatan.
- Multi-GPU: `DistributedDataParallel` atau FSDP.

## Pitfalls
- `CrossEntropyLoss` menerima logits, jangan softmax dulu.
- Lupa `zero_grad`, `train()`, atau `eval()`.
- Menyimpan `loss` (bukan `loss.item()`) menahan graph dan memori.
- Shape broadcasting yang salah tanpa error.
- `torch.load` pada file tak tepercaya.
- TorchScript sudah deprecated; untuk deployment baru gunakan `torch.export`.

## Tooling dan testing
- Test shape, overfit satu batch, set seed (`torch.manual_seed`).
- `torch.profiler`, TensorBoard atau Weights & Biases.
- Library terkait: Lightning, Hugging Face Transformers.
