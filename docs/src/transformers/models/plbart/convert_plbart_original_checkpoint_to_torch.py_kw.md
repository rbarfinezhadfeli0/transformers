# Keywords: convert_plbart_original_checkpoint_to_torch.py

**File**: `src/transformers/models/plbart/convert_plbart_original_checkpoint_to_torch.py`
**Keywords extracted**: 35

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_plbart_original_checkpoint_to_torch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](convert_plbart_original_checkpoint_to_torch.py_docs.md)

### `PLBartConfig`

Occurrences: 2

Context: ...ch from torch import nn  from transformers import PLBartConfig, PLBartForConditionalGeneration, PLBartForSequenc...

[View in documentation](convert_plbart_original_checkpoint_to_torch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model.")     parser.add_argument(         "--hf_c...

[View in documentation](convert_plbart_original_checkpoint_to_torch.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...mentParser()     # Required parameters     parser.add_argument("fairseq_path", type=str, help="model.pt on local...

[View in documentation](convert_plbart_original_checkpoint_to_torch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ions and # limitations under the License.  import argparse  import torch from torch import nn  from transfor...

[View in documentation](convert_plbart_original_checkpoint_to_torch.py_docs.md)

### `checkpoint_path`

Occurrences: 2

Context: ... convert_fairseq_plbart_checkpoint_from_disk(     checkpoint_path, hf_config_path="uclanlp/plbart-base", finetuned=...

[View in documentation](convert_plbart_original_checkpoint_to_torch.py_docs.md)

### `classification_head`

Occurrences: 4

Context: ...r_from_emb(model.model.shared)      else:         classification_head = {}         for key, value in state_dict.copy()....

[View in documentation](convert_plbart_original_checkpoint_to_torch.py_docs.md)

### `classification_heads`

Occurrences: 2

Context: ...ct.copy().items():             if key.startswith("classification_heads.sentence_classification_head"):                 c...

[View in documentation](convert_plbart_original_checkpoint_to_torch.py_docs.md)

### `convert_fairseq_plbart_checkpoint_from_disk`

Occurrences: 2

Context: ...data = emb.weight.data     return lin_layer   def convert_fairseq_plbart_checkpoint_from_disk(     checkpoint_path, hf_config_path="uclanlp/plb...

[View in documentation](convert_plbart_original_checkpoint_to_torch.py_docs.md)

### `emb_size`

Occurrences: 2

Context: ...   def make_linear_from_emb(emb):     vocab_size, emb_size = emb.weight.shape     lin_layer = nn.Linear(voca...

[View in documentation](convert_plbart_original_checkpoint_to_torch.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...(state_dict)     vocab_size = state_dict["encoder.embed_tokens.weight"].shape[0]      plbart_config = PLBartConf...

[View in documentation](convert_plbart_original_checkpoint_to_torch.py_docs.md)

### `fairseq_path`

Occurrences: 2

Context: ...   # Required parameters     parser.add_argument("fairseq_path", type=str, help="model.pt on local filesystem.")...

[View in documentation](convert_plbart_original_checkpoint_to_torch.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...ight"].shape[0]      plbart_config = PLBartConfig.from_pretrained(hf_config_path, vocab_size=vocab_size)      state...

[View in documentation](convert_plbart_original_checkpoint_to_torch.py_docs.md)

### `hf_config`

Occurrences: 2

Context: ...orch model.")     parser.add_argument(         "--hf_config",         default="uclanlp/plbart-base",         ...

[View in documentation](convert_plbart_original_checkpoint_to_torch.py_docs.md)

### `hf_config_path`

Occurrences: 3

Context: ...plbart_checkpoint_from_disk(     checkpoint_path, hf_config_path="uclanlp/plbart-base", finetuned=False, classific...

[View in documentation](convert_plbart_original_checkpoint_to_torch.py_docs.md)

### `ignore_keys`

Occurrences: 2

Context: ...cation   def remove_ignore_keys_(state_dict):     ignore_keys = [         "encoder.version",         "decoder.v...

[View in documentation](convert_plbart_original_checkpoint_to_torch.py_docs.md)

### `lin_layer`

Occurrences: 3

Context: ...:     vocab_size, emb_size = emb.weight.shape     lin_layer = nn.Linear(vocab_size, emb_size, bias=False)    ...

[View in documentation](convert_plbart_original_checkpoint_to_torch.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...ate_dict)         if finetuned:             model.lm_head = make_linear_from_emb(model.model.shared)      e...

[View in documentation](convert_plbart_original_checkpoint_to_torch.py_docs.md)

### `load_state_dict`

Occurrences: 3

Context: ...onalGeneration(plbart_config)         model.model.load_state_dict(state_dict)         if finetuned:             mod...

[View in documentation](convert_plbart_original_checkpoint_to_torch.py_docs.md)

### `make_linear_from_emb`

Occurrences: 2

Context: ...gnore_keys:         state_dict.pop(k, None)   def make_linear_from_emb(emb):     vocab_size, emb_size = emb.weight.shape...

[View in documentation](convert_plbart_original_checkpoint_to_torch.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...e ):     state_dict = torch.load(checkpoint_path, map_location="cpu", weights_only=True)["model"]     remove_ign...

[View in documentation](convert_plbart_original_checkpoint_to_torch.py_docs.md)

### `output_projection`

Occurrences: 1

Context: ...rsion",         "_float_tensor",         "decoder.output_projection.weight",     ]     for k in ignore_keys:         ...

[View in documentation](convert_plbart_original_checkpoint_to_torch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...lassification checkpoint"     )     args = parser.parse_args()     model = convert_fairseq_plbart_checkpoint_f...

[View in documentation](convert_plbart_original_checkpoint_to_torch.py_docs.md)

### `plbart_config`

Occurrences: 3

Context: ...dict["encoder.embed_tokens.weight"].shape[0]      plbart_config = PLBartConfig.from_pretrained(hf_config_path, vo...

[View in documentation](convert_plbart_original_checkpoint_to_torch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 2

Context: ...t on local filesystem.")     parser.add_argument("pytorch_dump_folder_path", default=None, type=str, help="Path to the outpu...

[View in documentation](convert_plbart_original_checkpoint_to_torch.py_docs.md)

### `remove_ignore_keys_`

Occurrences: 2

Context: ...Generation, PLBartForSequenceClassification   def remove_ignore_keys_(state_dict):     ignore_keys = [         "encoder...

[View in documentation](convert_plbart_original_checkpoint_to_torch.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...assification=args.classification,     )     model.save_pretrained(args.pytorch_dump_folder_path) ...

[View in documentation](convert_plbart_original_checkpoint_to_torch.py_docs.md)

### `sentence_classification_head`

Occurrences: 2

Context: ...          if key.startswith("classification_heads.sentence_classification_head"):                 classification_head[key.replac...

[View in documentation](convert_plbart_original_checkpoint_to_torch.py_docs.md)

### `state_dict`

Occurrences: 11

Context: ...rSequenceClassification   def remove_ignore_keys_(state_dict):     ignore_keys = [         "encoder.version", ...

[View in documentation](convert_plbart_original_checkpoint_to_torch.py_docs.md)

### `store_true`

Occurrences: 2

Context: ... )     parser.add_argument("--finetuned", action="store_true", help="whether the model is a fine-tuned checkpo...

[View in documentation](convert_plbart_original_checkpoint_to_torch.py_docs.md)

### `torch`

Occurrences: 3

Context: ...tions under the License.  import argparse  import torch from torch import nn  from transformers import PL...

[View in documentation](convert_plbart_original_checkpoint_to_torch.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...argparse  import torch from torch import nn  from transformers import PLBartConfig, PLBartForConditionalGenerati...

[View in documentation](convert_plbart_original_checkpoint_to_torch.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...pop(k, None)   def make_linear_from_emb(emb):     vocab_size, emb_size = emb.weight.shape     lin_layer = nn.L...

[View in documentation](convert_plbart_original_checkpoint_to_torch.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...= torch.load(checkpoint_path, map_location="cpu", weights_only=True)["model"]     remove_ignore_keys_(state_dict...

[View in documentation](convert_plbart_original_checkpoint_to_torch.py_docs.md)

