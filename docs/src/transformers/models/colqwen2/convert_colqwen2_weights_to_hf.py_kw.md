# Keywords: convert_colqwen2_weights_to_hf.py

**File**: `src/transformers/models/colqwen2/convert_colqwen2_weights_to_hf.py`
**Keywords extracted**: 71

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser(         description="""         This script conv...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ...ensors import safe_open  from transformers import AutoConfig, AutoModel from transformers.models.colqwen2 impo...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `AutoModel`

Occurrences: 2

Context: ...t safe_open  from transformers import AutoConfig, AutoModel from transformers.models.colqwen2 import ColQwen2...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `ColQwen2Config`

Occurrences: 2

Context: ...ers.models.colqwen2.configuration_colqwen2 import ColQwen2Config from transformers.utils import logging   logging....

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `ColQwen2ForRetrieval`

Occurrences: 2

Context: ...utoModel from transformers.models.colqwen2 import ColQwen2ForRetrieval from transformers.models.colqwen2.configuration_c...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `Path`

Occurrences: 2

Context: ...  import argparse import glob from pathlib import Path from typing import Any, Optional  import torch fr...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `PeftModel`

Occurrences: 2

Context: ...ace_hub import snapshot_download from peft import PeftModel from safetensors import safe_open  from transform...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `Qwen2VL`

Occurrences: 1

Context: ...            # The original ColQwen2 inherits from Qwen2VL, so we simply need to add the `vlm.` prefix      ...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...ict_keys_new)     if disjoint_keys:         raise ValueError(f"Incompatible keys: {disjoint_keys}")      # Sav...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...h_to_hub         ```         """     )     parser.add_argument(         "--model_id",         help="Model ID of ...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `allow_patterns`

Occurrences: 1

Context: ...o_id=model_id,         revision=revision,         allow_patterns=["*.safetensors"],     )      original_state_dict...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...0-hf-internal \     --push_to_hub ``` """  import argparse import glob from pathlib import Path from typing ...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `base_model`

Occurrences: 2

Context: ...             % vlm_name_or_path         )         base_model = AutoModel.from_pretrained(             vlm_name...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `convert_colqwen2_weights_to_hf`

Occurrences: 4

Context: ...  ```bash python src/transformers/models/colqwen2/convert_colqwen2_weights_to_hf.py \     --model_id vidore/colqwen2-v1.0-merged \...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `custom_text_proj`

Occurrences: 2

Context: ...in state_dict.items():         if key.startswith("custom_text_proj"):             new_key = key.replace("custom_text...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...rained(             vlm_name_or_path,             device_map="cpu",             trust_remote_code=True,       ...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `directory_path`

Occurrences: 2

Context: ...onal[str] = None) -> dict[str, torch.Tensor]:     directory_path = snapshot_download(         repo_id=model_id,   ...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `disjoint_keys`

Occurrences: 3

Context: ...ict_keys_new = set(model.state_dict().keys())     disjoint_keys = state_dict_keys_old.symmetric_difference(state_...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `dtype_precision`

Occurrences: 2

Context: ...:     # - Using `model.from_pretrained(..., dtype=dtype_precision)` doesn't convert the hyperparameters to the desi...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...ead.weight" not in original_state_dict and "model.embed_tokens.weight" in original_state_dict:         original_...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `embedding_dim`

Occurrences: 1

Context: ...nfig(         vlm_config=original_config,         embedding_dim=128,  # hardcoded in the original model     )    ...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `embedding_proj_layer`

Occurrences: 1

Context: ...       new_key = key.replace("custom_text_proj", "embedding_proj_layer")         else:             # The original ColQwe...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ..._dir}`")     else:         Path(output_dir).mkdir(exist_ok=True, parents=True)         model.save_pretrained...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...ginal model data     original_config = AutoConfig.from_pretrained(         model_id,         revision=revision,    ...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   ORIGINAL_DTYPE = torch.bfloat16   def...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `get_tensor`

Occurrences: 1

Context: ...                     original_state_dict[key] = f.get_tensor(key)      # Some weights are tied, so `lm.head`` ...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `glob`

Occurrences: 3

Context: ...    --push_to_hub ``` """  import argparse import glob from pathlib import Path from typing import Any, ...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...om typing import Any, Optional  import torch from huggingface_hub import snapshot_download from peft import PeftMod...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `is_composition`

Occurrences: 1

Context: ...  )     config.model_type = "colqwen2"     config.is_composition = False      # Load the untrained model     vlm_n...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `language_model`

Occurrences: 1

Context: ...               key = key.replace("model.", "model.language_model.")             if key.startswith("visual."):     ...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ...ot saved. Let's clone to load state dict.     if "lm_head.weight" not in original_state_dict and "model.emb...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `load_original_state_dict`

Occurrences: 2

Context: ...__name__)   ORIGINAL_DTYPE = torch.bfloat16   def load_original_state_dict(model_id: str, revision: Optional[str] = None) ->...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...PE}`")      # Load the original weights     model.load_state_dict(original_state_dict)     print("Loaded original m...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `logging`

Occurrences: 3

Context: ...ort ColQwen2Config from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `merge_and_unload`

Occurrences: 1

Context: ...(base_model, model_id)         model = peft_model.merge_and_unload()     else:         model = ColQwen2ForRetrieval(...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `model_id`

Occurrences: 11

Context: ...olqwen2/convert_colqwen2_weights_to_hf.py \     --model_id vidore/colqwen2-v1.0-merged \     --revision eecc...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... hardcoded in the original model     )     config.model_type = "colqwen2"     config.is_composition = False   ...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `new_key`

Occurrences: 3

Context: ...f key.startswith("custom_text_proj"):             new_key = key.replace("custom_text_proj", "embedding_proj...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `new_state_dict`

Occurrences: 3

Context: ...tate_dict: dict[str, Any]) -> dict[str, Any]:     new_state_dict: dict[str, Any] = {}     for key, value in state_...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...w_key] = value     return new_state_dict   @torch.no_grad() def convert_colqwen2_weights_to_hf(     model_i...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `original_config`

Occurrences: 5

Context: ...= None, ):     # Load the original model data     original_config = AutoConfig.from_pretrained(         model_id,  ...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `original_state_dict`

Occurrences: 12

Context: ...     allow_patterns=["*.safetensors"],     )      original_state_dict = {}     for path in glob.glob(f"{directory_path}...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `original_vlm_name_or_path`

Occurrences: 8

Context: ... eeccbae1d44bdcb0c83b1788127a2b2cad7d718e \     --original_vlm_name_or_path Qwen/Qwen2-VL-2B-Instruct \     --output_dir vido...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `output_dir`

Occurrences: 12

Context: ...lm_name_or_path Qwen/Qwen2-VL-2B-Instruct \     --output_dir vidore/colqwen2-v1.0-hf-internal \     --push_to_...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...",         default=None,     )      args = parser.parse_args()      convert_colqwen2_weights_to_hf(         mo...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ..._to_hub ``` """  import argparse import glob from pathlib import Path from typing import Any, Optional  imp...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `peft`

Occurrences: 1

Context: ...rom huggingface_hub import snapshot_download from peft import PeftModel from safetensors import safe_ope...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `peft_model`

Occurrences: 2

Context: ...        trust_remote_code=True,         )         peft_model = PeftModel.from_pretrained(base_model, model_id)...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 8

Context: ...tput_dir vidore/colqwen2-v1.0-hf-internal \     --push_to_hub ``` """  import argparse import glob from pathlib...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `rename_state_dict_keys`

Occurrences: 2

Context: ...t"].clone()      return original_state_dict   def rename_state_dict_keys(state_dict: dict[str, Any]) -> dict[str, Any]:   ...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `repo_id`

Occurrences: 1

Context: ...:     directory_path = snapshot_download(         repo_id=model_id,         revision=revision,         allo...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `safe_open`

Occurrences: 2

Context: ...rom peft import PeftModel from safetensors import safe_open  from transformers import AutoConfig, AutoModel f...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `safetensors`

Occurrences: 3

Context: ...snapshot_download from peft import PeftModel from safetensors import safe_open  from transformers import AutoCo...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ....mkdir(exist_ok=True, parents=True)         model.save_pretrained(output_dir)         print(f"Model saved to `{outp...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   ORIGINA...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `snapshot_download`

Occurrences: 2

Context: ...ptional  import torch from huggingface_hub import snapshot_download from peft import PeftModel from safetensors impor...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `state_dict`

Occurrences: 4

Context: ... original_state_dict   def rename_state_dict_keys(state_dict: dict[str, Any]) -> dict[str, Any]:     new_state...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `state_dict_keys_new`

Occurrences: 2

Context: ...ct_keys_old = set(original_state_dict.keys())     state_dict_keys_new = set(model.state_dict().keys())     disjoint_key...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `state_dict_keys_old`

Occurrences: 2

Context: ... # Sanity check: ensure all keys are the same     state_dict_keys_old = set(original_state_dict.keys())     state_dict_...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...r` instead of saving it locally",         action="store_true",         default=False,     )     parser.add_arg...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `symmetric_difference`

Occurrences: 1

Context: ...).keys())     disjoint_keys = state_dict_keys_old.symmetric_difference(state_dict_keys_new)     if disjoint_keys:       ...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `torch`

Occurrences: 5

Context: ...en2.  NOTE: This script was originally run using `torch==2.5.1` and with:  ```bash python src/transformer...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...sing `torch==2.5.1` and with:  ```bash python src/transformers/models/colqwen2/convert_colqwen2_weights_to_hf.py...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `transformers.models.colqwen2`

Occurrences: 2

Context: ...om transformers import AutoConfig, AutoModel from transformers.models.colqwen2 import ColQwen2ForRetrieval from transformers.mod...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `transformers.models.colqwen2.configuration_colqwen2`

Occurrences: 1

Context: ....models.colqwen2 import ColQwen2ForRetrieval from transformers.models.colqwen2.configuration_colqwen2 import ColQwen2Config from transformers.utils imp...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...configuration_colqwen2 import ColQwen2Config from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `trust_remote_code`

Occurrences: 1

Context: ...r_path,             device_map="cpu",             trust_remote_code=True,         )         peft_model = PeftModel.fr...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rgparse import glob from pathlib import Path from typing import Any, Optional  import torch from huggingfa...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `vlm_config`

Occurrences: 3

Context: ...e new config     config = ColQwen2Config(         vlm_config=original_config,         embedding_dim=128,  # ha...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

### `vlm_name_or_path`

Occurrences: 5

Context: ...ition = False      # Load the untrained model     vlm_name_or_path = getattr(config.vlm_config, "_name_or_path", Non...

[View in documentation](convert_colqwen2_weights_to_hf.py_docs.md)

