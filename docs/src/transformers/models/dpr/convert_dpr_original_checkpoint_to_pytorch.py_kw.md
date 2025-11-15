# Keywords: convert_dpr_original_checkpoint_to_pytorch.py

**File**: `src/transformers/models/dpr/convert_dpr_original_checkpoint_to_pytorch.py`
**Keywords extracted**: 53

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `BertConfig`

Occurrences: 4

Context: ...efault_restore_location  from transformers import BertConfig, DPRConfig, DPRContextEncoder, DPRQuestionEncoder...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `CheckpointState`

Occurrences: 4

Context: ...PRContextEncoder, DPRQuestionEncoder, DPRReader   CheckpointState = collections.namedtuple(     "CheckpointState", ...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `DPRContextEncoderState`

Occurrences: 2

Context: ... if comp_type.startswith("c"):             return DPRContextEncoderState(*args, **kwargs)         if comp_type.startswith(...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `DPRQuestionEncoderState`

Occurrences: 2

Context: ... if comp_type.startswith("q"):             return DPRQuestionEncoderState(*args, **kwargs)         if comp_type.startswith(...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `DPRReaderState`

Occurrences: 2

Context: ... if comp_type.startswith("r"):             return DPRReaderState(*args, **kwargs)         else:             raise ...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `DPRState`

Occurrences: 6

Context: ...     return CheckpointState(**state_dict)   class DPRState:     def __init__(self, src_file: Path):         ...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...file      def load_dpr_model(self):         raise NotImplementedError      @staticmethod     def from_type(comp_type: s...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `Path`

Occurrences: 9

Context: ...t argparse import collections from pathlib import Path  import torch from torch.serialization import def...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... type=str, default=None, help="Path to the output PyTorch model directory.")     args = parser.parse_args()...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...(*args, **kwargs)         else:             raise ValueError("Component type must be either 'ctx_encoder', 'qu...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...ointState(**state_dict)   class DPRState:     def __init__(self, src_file: Path):         self.src_file = sr...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--type", type=str, help="Type of the co...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ions and # limitations under the License.  import argparse import collections from pathlib import Path  impo...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `bert_model`

Occurrences: 9

Context: ...06de976756d4948ecbcd0c0ca3         state_dict = {"bert_model.embeddings.position_ids": model.ctx_encoder.bert_...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `collections`

Occurrences: 2

Context: ...ations under the License.  import argparse import collections from pathlib import Path  import torch from torch...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `comp_type`

Occurrences: 6

Context: ...ementedError      @staticmethod     def from_type(comp_type: str, *args, **kwargs) -> "DPRState":         if ...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `convert`

Occurrences: 4

Context: ...state_dict(state_dict)         return model   def convert(comp_type: str, src_file: Path, dest_dir: Path): ...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `ctx_encoder`

Occurrences: 5

Context: ... raise ValueError("Component type must be either 'ctx_encoder', 'question_encoder' or 'reader'.")   class DPRCo...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `ctx_model`

Occurrences: 1

Context: ...le)         encoder, prefix = model.ctx_encoder, "ctx_model."         # Fix changes from https://github.com/h...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `default_restore_location`

Occurrences: 2

Context: ...ath  import torch from torch.serialization import default_restore_location  from transformers import BertConfig, DPRConfig, ...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `dest_dir`

Occurrences: 10

Context: ...del   def convert(comp_type: str, src_file: Path, dest_dir: Path):     dest_dir = Path(dest_dir)     dest_di...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `dpr_state`

Occurrences: 2

Context: ...(dest_dir)     dest_dir.mkdir(exist_ok=True)      dpr_state = DPRState.from_type(comp_type, src_file=src_file...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `encode_proj`

Occurrences: 3

Context: ...prefix) :]                 if not key.startswith("encode_proj."):                     key = "bert_model." + key...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `encoder_params`

Occurrences: 1

Context: ...izer_dict", "scheduler_dict", "offset", "epoch", "encoder_params"] )   def load_states_from_checkpoint(model_file:...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...     dest_dir = Path(dest_dir)     dest_dir.mkdir(exist_ok=True)      dpr_state = DPRState.from_type(comp_ty...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...l()     model.save_pretrained(dest_dir)     model.from_pretrained(dest_dir)  # sanity check   if __name__ == "__mai...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `from_type`

Occurrences: 2

Context: ...se NotImplementedError      @staticmethod     def from_type(comp_type: str, *args, **kwargs) -> "DPRState":  ...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `get_config_dict`

Occurrences: 3

Context: ... model = DPRContextEncoder(DPRConfig(**BertConfig.get_config_dict("google-bert/bert-base-uncased")[0]))         pri...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `https`

Occurrences: 4

Context: ..._encoder, "ctx_model."         # Fix changes from https://github.com/huggingface/transformers/commit/614f...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `load_dpr_model`

Occurrences: 5

Context: ... Path):         self.src_file = src_file      def load_dpr_model(self):         raise NotImplementedError      @st...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 3

Context: ...          state_dict[key] = value         encoder.load_state_dict(state_dict)         return model   class DPRQuest...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `load_states_from_checkpoint`

Occurrences: 4

Context: ...ct", "offset", "epoch", "encoder_params"] )   def load_states_from_checkpoint(model_file: str) -> CheckpointState:     print(f"...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...     state_dict = torch.load(         model_file, map_location=lambda s, l: default_restore_location(s, "cpu"), ...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `model_dict`

Occurrences: 4

Context: ... collections.namedtuple(     "CheckpointState", ["model_dict", "optimizer_dict", "scheduler_dict", "offset", "...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `model_file`

Occurrences: 3

Context: ...oder_params"] )   def load_states_from_checkpoint(model_file: str) -> CheckpointState:     print(f"Reading sav...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `optimizer_dict`

Occurrences: 1

Context: ...amedtuple(     "CheckpointState", ["model_dict", "optimizer_dict", "scheduler_dict", "offset", "epoch", "encoder_p...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...tput PyTorch model directory.")     args = parser.parse_args()      src_file = Path(args.src)     dest_dir = f...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...License.  import argparse import collections from pathlib import Path  import torch from torch.serializatio...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `position_ids`

Occurrences: 6

Context: ...0ca3         state_dict = {"bert_model.embeddings.position_ids": model.ctx_encoder.bert_model.embeddings.positio...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `question_encoder`

Occurrences: 5

Context: ...or("Component type must be either 'ctx_encoder', 'question_encoder' or 'reader'.")   class DPRContextEncoderState(DP...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `question_model`

Occurrences: 1

Context: ...       encoder, prefix = model.question_encoder, "question_model."         # Fix changes from https://github.com/h...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...     model = dpr_state.load_dpr_model()     model.save_pretrained(dest_dir)     model.from_pretrained(dest_dir)  # ...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `saved_state`

Occurrences: 6

Context: ...ding DPR biencoder from {self.src_file}")         saved_state = load_states_from_checkpoint(self.src_file)     ...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `scheduler_dict`

Occurrences: 1

Context: ...eckpointState", ["model_dict", "optimizer_dict", "scheduler_dict", "offset", "epoch", "encoder_params"] )   def lo...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `span_predictor`

Occurrences: 2

Context: ...ncoder.bert_model.embeddings.position_ids": model.span_predictor.encoder.bert_model.embeddings.position_ids       ...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `src_file`

Occurrences: 16

Context: ...te_dict)   class DPRState:     def __init__(self, src_file: Path):         self.src_file = src_file      def...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 11

Context: ...int(f"Reading saved model from {model_file}")     state_dict = torch.load(         model_file, map_location=la...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 3

Context: ...port collections from pathlib import Path  import torch from torch.serialization import default_restore_l...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `torch.serialization`

Occurrences: 1

Context: ...tions from pathlib import Path  import torch from torch.serialization import default_restore_location  from transformer...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...rialization import default_restore_location  from transformers import BertConfig, DPRConfig, DPRContextEncoder, ...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...=lambda s, l: default_restore_location(s, "cpu"), weights_only=True     )     return CheckpointState(**state_dic...

[View in documentation](convert_dpr_original_checkpoint_to_pytorch.py_docs.md)

