# Keywords: convert_roberta_prelayernorm_original_pytorch_checkpoint_to_pytorch.py

**File**: `src/transformers/models/roberta_prelayernorm/convert_roberta_prelayernorm_original_pytorch_checkpoint_to_pytorch.py`
**Keywords extracted**: 32

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_roberta_prelayernorm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ... import hf_hub_download  from transformers import AutoTokenizer, RobertaPreLayerNormConfig, RobertaPreLayerNormFo...

[View in documentation](convert_roberta_prelayernorm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_roberta_prelayernorm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `LayerNorm`

Occurrences: 2

Context: ... state_dict         if tensor_key.endswith(".self.LayerNorm.weight") or tensor_key.endswith(".self.LayerNorm....

[View in documentation](convert_roberta_prelayernorm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `PreLayerNorm`

Occurrences: 1

Context: ...limitations under the License. """Convert RoBERTa-PreLayerNorm checkpoint."""  import argparse  import torch fro...

[View in documentation](convert_roberta_prelayernorm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...   required=True,         help="Path the official PyTorch dump, e.g. 'andreasmadsen/efficient_mlm_m0.40'.",...

[View in documentation](convert_roberta_prelayernorm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `RobertaPreLayerNormConfig`

Occurrences: 2

Context: ...download  from transformers import AutoTokenizer, RobertaPreLayerNormConfig, RobertaPreLayerNormForMaskedLM from transformers...

[View in documentation](convert_roberta_prelayernorm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--checkpoint-repo",         default=Non...

[View in documentation](convert_roberta_prelayernorm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...nvert RoBERTa-PreLayerNorm checkpoint."""  import argparse  import torch from huggingface_hub import hf_hub_...

[View in documentation](convert_roberta_prelayernorm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `checkpoint_repo`

Occurrences: 5

Context: ...onvert_roberta_prelayernorm_checkpoint_to_pytorch(checkpoint_repo: str, pytorch_dump_folder_path: str):     """    ...

[View in documentation](convert_roberta_prelayernorm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `convert_roberta_prelayernorm_checkpoint_to_pytorch`

Occurrences: 2

Context: ...nfo() logger = logging.get_logger(__name__)   def convert_roberta_prelayernorm_checkpoint_to_pytorch(checkpoint_repo: str, pytorch_dump_folder_path: s...

[View in documentation](convert_roberta_prelayernorm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...figuration     config = RobertaPreLayerNormConfig.from_pretrained(         checkpoint_repo, architectures=["Roberta...

[View in documentation](convert_roberta_prelayernorm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def convert_roberta_prelayernorm_chec...

[View in documentation](convert_roberta_prelayernorm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...rgparse  import torch from huggingface_hub import hf_hub_download  from transformers import AutoTokenizer, RobertaP...

[View in documentation](convert_roberta_prelayernorm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...heckpoint."""  import argparse  import torch from huggingface_hub import hf_hub_download  from transformers import ...

[View in documentation](convert_roberta_prelayernorm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...yerNormForMaskedLM from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_roberta_prelayernorm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `original_state_dict`

Occurrences: 2

Context: ...ForMaskedLM"]     )      # convert state_dict     original_state_dict = torch.load(         hf_hub_download(repo_id=che...

[View in documentation](convert_roberta_prelayernorm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...he output PyTorch model."     )     args = parser.parse_args()     convert_roberta_prelayernorm_checkpoint_to_...

[View in documentation](convert_roberta_prelayernorm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pretrained_model_name_or_path`

Occurrences: 1

Context: ...aPreLayerNormForMaskedLM.from_pretrained(         pretrained_model_name_or_path=None, config=config, state_dict=state_dict     ) ...

[View in documentation](convert_roberta_prelayernorm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 5

Context: ...rnorm_checkpoint_to_pytorch(checkpoint_repo: str, pytorch_dump_folder_path: str):     """     Copy/paste/tweak roberta_prela...

[View in documentation](convert_roberta_prelayernorm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pytorch_model`

Occurrences: 1

Context: ...f_hub_download(repo_id=checkpoint_repo, filename="pytorch_model.bin"), weights_only=True     )     state_dict = {...

[View in documentation](convert_roberta_prelayernorm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 1

Context: ..._state_dict = torch.load(         hf_hub_download(repo_id=checkpoint_repo, filename="pytorch_model.bin"), w...

[View in documentation](convert_roberta_prelayernorm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `roberta_prelayernorm`

Occurrences: 2

Context: ...p_folder_path: str):     """     Copy/paste/tweak roberta_prelayernorm's weights to our BERT structure.     """     # co...

[View in documentation](convert_roberta_prelayernorm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...fig=config, state_dict=state_dict     )     model.save_pretrained(pytorch_dump_folder_path)      # convert tokenize...

[View in documentation](convert_roberta_prelayernorm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def con...

[View in documentation](convert_roberta_prelayernorm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 6

Context: ...rtaPreLayerNormForMaskedLM"]     )      # convert state_dict     original_state_dict = torch.load(         hf_...

[View in documentation](convert_roberta_prelayernorm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `tensor_key`

Occurrences: 7

Context: ...ights_only=True     )     state_dict = {}     for tensor_key, tensor_value in original_state_dict.items():    ...

[View in documentation](convert_roberta_prelayernorm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `tensor_value`

Occurrences: 2

Context: ...rue     )     state_dict = {}     for tensor_key, tensor_value in original_state_dict.items():         # The tra...

[View in documentation](convert_roberta_prelayernorm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 2

Context: ...LayerNorm checkpoint."""  import argparse  import torch from huggingface_hub import hf_hub_download  from...

[View in documentation](convert_roberta_prelayernorm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...from huggingface_hub import hf_hub_download  from transformers import AutoTokenizer, RobertaPreLayerNormConfig, ...

[View in documentation](convert_roberta_prelayernorm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...erNormConfig, RobertaPreLayerNormForMaskedLM from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_roberta_prelayernorm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...d=checkpoint_repo, filename="pytorch_model.bin"), weights_only=True     )     state_dict = {}     for tensor_key...

[View in documentation](convert_roberta_prelayernorm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

