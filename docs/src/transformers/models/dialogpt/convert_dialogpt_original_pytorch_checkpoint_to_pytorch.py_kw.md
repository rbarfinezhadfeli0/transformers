# Keywords: convert_dialogpt_original_pytorch_checkpoint_to_pytorch.py

**File**: `src/transformers/models/dialogpt/convert_dialogpt_original_pytorch_checkpoint_to_pytorch.py`
**Keywords extracted**: 15

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument("--dialogpt_path", defa...

[View in documentation](convert_dialogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](convert_dialogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `WEIGHTS_NAME`

Occurrences: 2

Context: ... os  import torch  from transformers.utils import WEIGHTS_NAME   DIALOGPT_MODELS = ["small", "medium", "large"] ...

[View in documentation](convert_dialogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 1

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--dialogpt_path", default=".", type=str)     arg...

[View in documentation](convert_dialogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ions and # limitations under the License.  import argparse import os  import torch  from transformers.utils ...

[View in documentation](convert_dialogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `checkpoint_path`

Occurrences: 4

Context: ...lm_head.weight"   def convert_dialogpt_checkpoint(checkpoint_path: str, pytorch_dump_folder_path: str):     d = tor...

[View in documentation](convert_dialogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `convert_dialogpt_checkpoint`

Occurrences: 2

Context: ....decoder.weight" NEW_KEY = "lm_head.weight"   def convert_dialogpt_checkpoint(checkpoint_path: str, pytorch_dump_folder_path: s...

[View in documentation](convert_dialogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `dialogpt_path`

Occurrences: 2

Context: ...parse.ArgumentParser()     parser.add_argument("--dialogpt_path", default=".", type=str)     args = parser.parse_...

[View in documentation](convert_dialogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...LD_KEY)     os.makedirs(pytorch_dump_folder_path, exist_ok=True)     torch.save(d, os.path.join(pytorch_dump...

[View in documentation](convert_dialogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ...MODELS = ["small", "medium", "large"]  OLD_KEY = "lm_head.decoder.weight" NEW_KEY = "lm_head.weight"   def ...

[View in documentation](convert_dialogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...t_path", default=".", type=str)     args = parser.parse_args()     for MODEL in DIALOGPT_MODELS:         check...

[View in documentation](convert_dialogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 5

Context: ...convert_dialogpt_checkpoint(checkpoint_path: str, pytorch_dump_folder_path: str):     d = torch.load(checkpoint_path, weight...

[View in documentation](convert_dialogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 3

Context: ...r the License.  import argparse import os  import torch  from transformers.utils import WEIGHTS_NAME   DI...

[View in documentation](convert_dialogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...e.  import argparse import os  import torch  from transformers.utils import WEIGHTS_NAME   DIALOGPT_MODELS = ["small",...

[View in documentation](convert_dialogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...r_path: str):     d = torch.load(checkpoint_path, weights_only=True)     d[NEW_KEY] = d.pop(OLD_KEY)     os.make...

[View in documentation](convert_dialogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

