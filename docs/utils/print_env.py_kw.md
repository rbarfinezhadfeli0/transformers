# Keywords: print_env.py

**File**: `utils/print_env.py`
**Keywords extracted**: 16

---

## Keyword Index

### `AttributeError`

Occurrences: 1

Context: ...Error:     print("FFmpeg version:", None) except (AttributeError, KeyError, RuntimeError):     print("Failed to ge...

[View in documentation](print_env.py_docs.md)

### `DeepSpeed`

Occurrences: 2

Context: ...n:", None)  try:     import deepspeed      print("DeepSpeed version:", deepspeed.__version__) except ImportEr...

[View in documentation](print_env.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: .../env python3  # coding=utf-8 # Copyright 2020 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](print_env.py_docs.md)

### `ImportError`

Occurrences: 3

Context: ...PUs available:", torch.hpu.device_count()) except ImportError:     print("Torch version:", None)  try:     impo...

[View in documentation](print_env.py_docs.md)

### `KeyError`

Occurrences: 1

Context: ...("FFmpeg version:", None) except (AttributeError, KeyError, RuntimeError):     print("Failed to get FFmpeg v...

[View in documentation](print_env.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ...ersion:", None) except (AttributeError, KeyError, RuntimeError):     print("Failed to get FFmpeg version") ...

[View in documentation](print_env.py_docs.md)

### `deepspeed`

Occurrences: 2

Context: ...   print("Torch version:", None)  try:     import deepspeed      print("DeepSpeed version:", deepspeed.__vers...

[View in documentation](print_env.py_docs.md)

### `device_count`

Occurrences: 3

Context: ...    print("Number of GPUs available:", torch.cuda.device_count())         print("NCCL version:", torch.cuda.nccl...

[View in documentation](print_env.py_docs.md)

### `ffmpeg_version`

Occurrences: 1

Context: ...versions()     print("FFmpeg version:", versions["ffmpeg_version"]) except ImportError:     print("FFmpeg version:...

[View in documentation](print_env.py_docs.md)

### `get_ffmpeg_library_versions`

Occurrences: 1

Context: ...mport torchcodec      versions = torchcodec._core.get_ffmpeg_library_versions()     print("FFmpeg version:", versions["ffmpeg_v...

[View in documentation](print_env.py_docs.md)

### `is_available`

Occurrences: 1

Context: ...rsion__)     accelerator = "NA"     if torch.cuda.is_available():         accelerator = "CUDA"     elif is_torch...

[View in documentation](print_env.py_docs.md)

### `is_torch_hpu_available`

Occurrences: 2

Context: ...sys  import transformers from transformers import is_torch_hpu_available, is_torch_xpu_available   os.environ["TF_CPP_MIN_...

[View in documentation](print_env.py_docs.md)

### `is_torch_xpu_available`

Occurrences: 2

Context: ... from transformers import is_torch_hpu_available, is_torch_xpu_available   os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"  print...

[View in documentation](print_env.py_docs.md)

### `torch`

Occurrences: 11

Context: ...ion:", transformers.__version__)  try:     import torch      print("Torch version:", torch.__version__)  ...

[View in documentation](print_env.py_docs.md)

### `torchcodec`

Occurrences: 2

Context: ...int("DeepSpeed version:", None)   try:     import torchcodec      versions = torchcodec._core.get_ffmpeg_libra...

[View in documentation](print_env.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...out the environment  import os import sys  import transformers from transformers import is_torch_hpu_available, ...

[View in documentation](print_env.py_docs.md)

