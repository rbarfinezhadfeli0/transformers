# Keywords: convert_bart_original_pytorch_checkpoint_to_pytorch.py

**File**: `src/transformers/models/bart/convert_bart_original_pytorch_checkpoint_to_pytorch.py`
**Keywords extracted**: 61

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `BartConfig`

Occurrences: 2

Context: ...m torch import nn  from transformers import (     BartConfig,     BartForConditionalGeneration,     BartForSeq...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `BartForConditionalGeneration`

Occurrences: 2

Context: ...n  from transformers import (     BartConfig,     BartForConditionalGeneration,     BartForSequenceClassification,     BartModel...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `BartForSequenceClassification`

Occurrences: 3

Context: ...BartConfig,     BartForConditionalGeneration,     BartForSequenceClassification,     BartModel,     BartTokenizer, ) from transfo...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `BartModel`

Occurrences: 3

Context: ...eneration,     BartForSequenceClassification,     BartModel,     BartTokenizer, ) from transformers.utils imp...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `BartTokenizer`

Occurrences: 2

Context: ...BartForSequenceClassification,     BartModel,     BartTokenizer, ) from transformers.utils import logging   FAIRS...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2020 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `Path`

Occurrences: 3

Context: ...""  import argparse import os from pathlib import Path  import fairseq import torch from packaging impor...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model.")     parser.add_argument(         "--hf_c...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...ot torch.eq(tokens, tokens2).all():         raise ValueError(             f"converted tokenizer and pretrained...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument(         "fairseq_path", type=str, help="bart.lar...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...e License. """Convert BART checkpoint."""  import argparse import os from pathlib import Path  import fairse...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `bart_xsum`

Occurrences: 1

Context: ...art.large", "bart.large.mnli", "bart.large.cnn", "bart_xsum/model.pt"] extra_arch = {"bart.large": BartModel,...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `checkpoint_path`

Occurrences: 8

Context: ...ld)     dct[new] = val   def load_xsum_checkpoint(checkpoint_path):     """Checkpoint path should end in model.pt""...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `classification_head`

Occurrences: 4

Context: ...("model.classification_heads.mnli.dense.weight", "classification_head.dense.weight"),     ("model.classification_heads....

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `classification_heads`

Occurrences: 4

Context: ... cécé herlolip"  mnli_rename_keys = [     ("model.classification_heads.mnli.dense.weight", "classification_head.dense.we...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `convert_bart_checkpoint`

Occurrences: 2

Context: ....data     return lin_layer   @torch.no_grad() def convert_bart_checkpoint(checkpoint_path, pytorch_dump_folder_path, hf_che...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `emb_size`

Occurrences: 2

Context: ...   def make_linear_from_emb(emb):     vocab_size, emb_size = emb.weight.shape     lin_layer = nn.Linear(voca...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...model.shared.weight"] = state_dict["model.decoder.embed_tokens.weight"]         for src, dest in mnli_rename_key...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...tputs`")     Path(pytorch_dump_folder_path).mkdir(exist_ok=True)     model.save_pretrained(pytorch_dump_fold...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `extra_arch`

Occurrences: 1

Context: ...ge.mnli", "bart.large.cnn", "bart_xsum/model.pt"] extra_arch = {"bart.large": BartModel, "bart.large.mnli": Ba...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `extract_features`

Occurrences: 1

Context: ...bed_tokens.weight"]         fairseq_output = bart.extract_features(tokens)         if hf_checkpoint_name == "faceboo...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fairseq`

Occurrences: 5

Context: ...gparse import os from pathlib import Path  import fairseq import torch from packaging import version from t...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fairseq_output`

Occurrences: 7

Context: ...        model.load_state_dict(state_dict)         fairseq_output = bart.predict("mnli", tokens, return_logits=True...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fairseq_path`

Occurrences: 2

Context: ...ired parameters     parser.add_argument(         "fairseq_path", type=str, help="bart.large, bart.large.cnn or a...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...nt_path.replace(".", "-")     config = BartConfig.from_pretrained(hf_checkpoint_name)     tokens = bart.encode(SAMP...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...)   logging.set_verbosity_info() logger = logging.get_logger(__name__)  SAMPLE_TEXT = " Hello world! cécé herl...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_checkpoint_name`

Occurrences: 7

Context: ...kpoint(checkpoint_path, pytorch_dump_folder_path, hf_checkpoint_name=None):     """     Copy/paste/tweak model's weigh...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_config`

Occurrences: 2

Context: ...orch model.")     parser.add_argument(         "--hf_config", default=None, type=str, help="Which huggingface...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hub_interface`

Occurrences: 3

Context: ..._path, map_location="cpu", weights_only=True)     hub_interface = torch.hub.load("pytorch/fairseq", "bart.large.c...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ignore_keys`

Occurrences: 2

Context: ...s"), ]   def remove_ignore_keys_(state_dict):     ignore_keys = [         "encoder.version",         "decoder.v...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `lin_layer`

Occurrences: 3

Context: ...:     vocab_size, emb_size = emb.weight.shape     lin_layer = nn.Linear(vocab_size, emb_size, bias=False)    ...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ...e_dict(state_dict)             if hasattr(model, "lm_head"):                 model.lm_head = make_linear_fr...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 4

Context: ... "bart.large.cnn").eval()     hub_interface.model.load_state_dict(sd["model"])     return hub_interface   def make_...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load_xsum_checkpoint`

Occurrences: 2

Context: ...:     val = dct.pop(old)     dct[new] = val   def load_xsum_checkpoint(checkpoint_path):     """Checkpoint path should e...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...  BartTokenizer, ) from transformers.utils import logging   FAIRSEQ_MODELS = ["bart.large", "bart.large.mnl...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `make_linear_from_emb`

Occurrences: 2

Context: ..._dict(sd["model"])     return hub_interface   def make_linear_from_emb(emb):     vocab_size, emb_size = emb.weight.shape...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 1

Context: ... model.pt"""     sd = torch.load(checkpoint_path, map_location="cpu", weights_only=True)     hub_interface = tor...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mnli_rename_keys`

Occurrences: 2

Context: ...__)  SAMPLE_TEXT = " Hello world! cécé herlolip"  mnli_rename_keys = [     ("model.classification_heads.mnli.dense.w...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `new_model_output`

Occurrences: 1

Context: ...eError(             f"`fairseq_output` shape and `new_model_output` shape are different: {fairseq_output.shape=}, {n...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `new_model_outputs`

Occurrences: 7

Context: ...edict("mnli", tokens, return_logits=True)         new_model_outputs = model(tokens)[0]  # logits     else:  # no clas...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...a = emb.weight.data     return lin_layer   @torch.no_grad() def convert_bart_checkpoint(checkpoint_path, py...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `out_proj`

Occurrences: 4

Context: ...nse.bias"),     ("model.classification_heads.mnli.out_proj.weight", "classification_head.out_proj.weight"), ...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...lib import Path  import fairseq import torch from packaging import version from torch import nn  from transfo...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... to use: bart-large-xsum"     )     args = parser.parse_args()     convert_bart_checkpoint(args.fairseq_path, ...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...RT checkpoint."""  import argparse import os from pathlib import Path  import fairseq import torch from pac...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 5

Context: ...ad() def convert_bart_checkpoint(checkpoint_path, pytorch_dump_folder_path, hf_checkpoint_name=None):     """     Copy/paste...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `remove_ignore_keys_`

Occurrences: 3

Context: ...s", "classification_head.out_proj.bias"), ]   def remove_ignore_keys_(state_dict):     ignore_keys = [         "encoder...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...gnore_keys:         state_dict.pop(k, None)   def rename_key(dct, old, new):     val = dct.pop(old)     dct[ne...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `return_logits`

Occurrences: 1

Context: ...    fairseq_output = bart.predict("mnli", tokens, return_logits=True)         new_model_outputs = model(tokens)[0...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...retrained(hf_checkpoint_name).encode(SAMPLE_TEXT, return_tensors="pt").unsqueeze(0)     if not torch.eq(tokens, to...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ..._dump_folder_path).mkdir(exist_ok=True)     model.save_pretrained(pytorch_dump_folder_path)   if __name__ == "__mai...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... Exception("requires fairseq >= 0.9.0")   logging.set_verbosity_info() logger = logging.get_logger(__name__)  SAMPLE_T...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 17

Context: ...head.out_proj.bias"), ]   def remove_ignore_keys_(state_dict):     ignore_keys = [         "encoder.version", ...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 7

Context: ...s from pathlib import Path  import fairseq import torch from packaging import version from torch import n...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...ckaging import version from torch import nn  from transformers import (     BartConfig,     BartForConditionalGe...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...ication,     BartModel,     BartTokenizer, ) from transformers.utils import logging   FAIRSEQ_MODELS = ["bart.large", ...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `upgrade_state_dict`

Occurrences: 1

Context: ..._xsum_checkpoint(checkpoint_path)      bart.model.upgrade_state_dict(bart.model.state_dict())     if hf_checkpoint_nam...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `version`

Occurrences: 7

Context: ...import fairseq import torch from packaging import version from torch import nn  from transformers import ( ...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...ub_interface   def make_linear_from_emb(emb):     vocab_size, emb_size = emb.weight.shape     lin_layer = nn.L...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...= torch.load(checkpoint_path, map_location="cpu", weights_only=True)     hub_interface = torch.hub.load("pytorch...

[View in documentation](convert_bart_original_pytorch_checkpoint_to_pytorch.py_docs.md)

