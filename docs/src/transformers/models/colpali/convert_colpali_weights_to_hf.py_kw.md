# Keywords: convert_colpali_weights_to_hf.py

**File**: `src/transformers/models/colpali/convert_colpali_weights_to_hf.py`
**Keywords extracted**: 64

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser(         description="""         This script conv...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ...ensors import safe_open  from transformers import AutoConfig from transformers.models.colpali import ColPaliFo...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `ColPali`

Occurrences: 3

Context: ... and # limitations under the License. """ Convert ColPali weights from the original repository to the HF mo...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `ColPaliConfig`

Occurrences: 2

Context: ...rmers.models.colpali.configuration_colpali import ColPaliConfig from transformers.utils import logging   logging....

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `ColPaliForRetrieval`

Occurrences: 2

Context: ...utoConfig from transformers.models.colpali import ColPaliForRetrieval from transformers.models.colpali.configuration_co...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `Path`

Occurrences: 2

Context: ...  import argparse import glob from pathlib import Path from typing import Any, Optional  import torch fr...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...ict_keys_new)     if disjoint_keys:         raise ValueError(f"Incompatible keys: {disjoint_keys}")      # Sav...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...h_to_hub         ```         """     )     parser.add_argument(         "--model_id",         help="Model ID of ...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `allow_patterns`

Occurrences: 1

Context: ...o_id=model_id,         revision=revision,         allow_patterns=["*.safetensors"],     )      original_state_dict...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...lpali-v1.3-hf \     --push_to_hub ``` """  import argparse import glob from pathlib import Path from typing ...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `configuration_colpali`

Occurrences: 1

Context: ...PaliForRetrieval from transformers.models.colpali.configuration_colpali import ColPaliConfig from transformers.utils impo...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `convert_colpali_weights_to_hf`

Occurrences: 5

Context: ...:  ```bash python src/transformers/models/colpali/convert_colpali_weights_to_hf.py \     --model_id vidore/colpali-v1.2-merged \ ...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `custom_text_proj`

Occurrences: 2

Context: ...         new_key = key         if key.startswith("custom_text_proj"):             new_key = key.replace("custom_text...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `directory_path`

Occurrences: 2

Context: ...onal[str] = None) -> dict[str, torch.Tensor]:     directory_path = snapshot_download(         repo_id=model_id,   ...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `disjoint_keys`

Occurrences: 3

Context: ...ict_keys_new = set(model.state_dict().keys())     disjoint_keys = state_dict_keys_old.symmetric_difference(state_...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `dtype_precision`

Occurrences: 2

Context: ...:     # - Using `model.from_pretrained(..., dtype=dtype_precision)` doesn't convert the hyperparameters to the desi...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...ate_dict[             "model.language_model.model.embed_tokens.weight"         ].clone()      return original_st...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `embedding_dim`

Occurrences: 1

Context: ...nfig(         vlm_config=original_config,         embedding_dim=128,  # hardcoded in the original model     )    ...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `embedding_proj_layer`

Occurrences: 1

Context: ...       new_key = key.replace("custom_text_proj", "embedding_proj_layer")         if key.startswith("model."):           ...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ..._dir}`")     else:         Path(output_dir).mkdir(exist_ok=True, parents=True)         model.save_pretrained...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...ginal model data     original_config = AutoConfig.from_pretrained(         model_id,         revision=revision,    ...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   ORIGINAL_DTYPE = torch.bfloat16   def...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `get_tensor`

Occurrences: 1

Context: ...                     original_state_dict[key] = f.get_tensor(key)      # Some weights are tied, so `lm.head`` ...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `glob`

Occurrences: 3

Context: ...    --push_to_hub ``` """  import argparse import glob from pathlib import Path from typing import Any, ...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...om typing import Any, Optional  import torch from huggingface_hub import snapshot_download from safetensors import ...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `is_composition`

Occurrences: 1

Context: ...   )     config.model_type = "colpali"     config.is_composition = False      # Load the untrained model     model...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `language_model`

Occurrences: 5

Context: ...inal_state_dict:         original_state_dict["vlm.language_model.lm_head.weight"] = original_state_dict[          ...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ...ot saved. Let's clone to load state dict.     if "lm_head.weight" not in original_state_dict:         origi...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `load_original_state_dict`

Occurrences: 2

Context: ...[new_key] = value     return new_state_dict   def load_original_state_dict(model_id: str, revision: Optional[str] = None) ->...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...PE}`")      # Load the original weights     model.load_state_dict(original_state_dict)     print("Loaded original m...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `logging`

Occurrences: 3

Context: ...port ColPaliConfig from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `model_id`

Occurrences: 11

Context: .../colpali/convert_colpali_weights_to_hf.py \     --model_id vidore/colpali-v1.2-merged \     --revision 89fd9...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... hardcoded in the original model     )     config.model_type = "colpali"     config.is_composition = False    ...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `new_key`

Occurrences: 4

Context: ...    for key, value in state_dict.items():         new_key = key         if key.startswith("custom_text_proj...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `new_state_dict`

Occurrences: 3

Context: ...tate_dict: dict[str, Any]) -> dict[str, Any]:     new_state_dict = {}     for key, value in state_dict.items():   ...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ....clone()      return original_state_dict   @torch.no_grad() def convert_colpali_weights_to_hf(     model_id...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `original_config`

Occurrences: 5

Context: ...= None, ):     # Load the original model data     original_config = AutoConfig.from_pretrained(         model_id,  ...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `original_state_dict`

Occurrences: 11

Context: ...     allow_patterns=["*.safetensors"],     )      original_state_dict = {}     for path in glob.glob(f"{directory_path}...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `original_vlm_name_or_path`

Occurrences: 9

Context: ... 89fd9736194236a1ecb7a9ec9b04f537f6f896af \     --original_vlm_name_or_path google/paligemma-3b-mix-448 \     --output_dir vi...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `output_dir`

Occurrences: 13

Context: ..._name_or_path google/paligemma-3b-mix-448 \     --output_dir vidore/colpali-v1.2-hf-internal \     --push_to_h...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...l",         default=None,     )     args = parser.parse_args()      convert_colpali_weights_to_hf(         mod...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ..._to_hub ``` """  import argparse import glob from pathlib import Path from typing import Any, Optional  imp...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `prefixed_mapping`

Occurrences: 3

Context: ...e:         prefix = "vlm.language_model."         prefixed_mapping = {             f"{prefix}{target}": f"{prefix}{s...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 9

Context: ...utput_dir vidore/colpali-v1.2-hf-internal \     --push_to_hub  python src/transformers/models/colpali/convert_c...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `rename_state_dict_keys`

Occurrences: 2

Context: ...__name__)   ORIGINAL_DTYPE = torch.bfloat16   def rename_state_dict_keys(state_dict: dict[str, Any]) -> dict[str, Any]:   ...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `repo_id`

Occurrences: 1

Context: ...:     directory_path = snapshot_download(         repo_id=model_id,         revision=revision,         allo...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `safe_open`

Occurrences: 2

Context: ... import snapshot_download from safetensors import safe_open  from transformers import AutoConfig from transfo...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `safetensors`

Occurrences: 3

Context: ...rom huggingface_hub import snapshot_download from safetensors import safe_open  from transformers import AutoCo...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ....mkdir(exist_ok=True, parents=True)         model.save_pretrained(output_dir)         print(f"Model saved to `{outp...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   ORIGINA...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `snapshot_download`

Occurrences: 2

Context: ...ptional  import torch from huggingface_hub import snapshot_download from safetensors import safe_open  from transform...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `state_dict`

Occurrences: 4

Context: ...YPE = torch.bfloat16   def rename_state_dict_keys(state_dict: dict[str, Any]) -> dict[str, Any]:     new_state...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `state_dict_keys_new`

Occurrences: 2

Context: ...ct_keys_old = set(original_state_dict.keys())     state_dict_keys_new = set(model.state_dict().keys())     disjoint_key...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `state_dict_keys_old`

Occurrences: 2

Context: ... # Sanity check: ensure all keys are the same     state_dict_keys_old = set(original_state_dict.keys())     state_dict_...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...r` instead of saving it locally",         action="store_true",         default=False,     )     parser.add_arg...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `symmetric_difference`

Occurrences: 1

Context: ...).keys())     disjoint_keys = state_dict_keys_old.symmetric_difference(state_dict_keys_new)     if disjoint_keys:       ...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `torch`

Occurrences: 5

Context: ...ali.  NOTE: This script was originally run using `torch==2.5.1` and with:  ```bash python src/transformer...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `transformers`

Occurrences: 7

Context: ...sing `torch==2.5.1` and with:  ```bash python src/transformers/models/colpali/convert_colpali_weights_to_hf.py \...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `transformers.models.colpali`

Occurrences: 2

Context: ...fe_open  from transformers import AutoConfig from transformers.models.colpali import ColPaliForRetrieval from transformers.mode...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `transformers.models.colpali.configuration_colpali`

Occurrences: 1

Context: ...rs.models.colpali import ColPaliForRetrieval from transformers.models.colpali.configuration_colpali import ColPaliConfig from transformers.utils impo...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...i.configuration_colpali import ColPaliConfig from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rgparse import glob from pathlib import Path from typing import Any, Optional  import torch from huggingfa...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

### `vlm_config`

Occurrences: 1

Context: ...he new config     config = ColPaliConfig(         vlm_config=original_config,         embedding_dim=128,  # ha...

[View in documentation](convert_colpali_weights_to_hf.py_docs.md)

