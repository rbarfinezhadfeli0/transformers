# Keywords: convert_mbart_original_checkpoint_to_pytorch.py

**File**: `src/transformers/models/mbart/convert_mbart_original_checkpoint_to_pytorch.py`
**Keywords extracted**: 33

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_mbart_original_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](convert_mbart_original_checkpoint_to_pytorch.py_docs.md)

### `MBartConfig`

Occurrences: 2

Context: ...ch from torch import nn  from transformers import MBartConfig, MBartForConditionalGeneration   def remove_ignor...

[View in documentation](convert_mbart_original_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model.")     parser.add_argument(         "--hf_c...

[View in documentation](convert_mbart_original_checkpoint_to_pytorch.py_docs.md)

### `activation_function`

Occurrences: 1

Context: ...  if mbart_50 and finetuned:         mbart_config.activation_function = "relu"      state_dict["shared.weight"] = state...

[View in documentation](convert_mbart_original_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...mentParser()     # Required parameters     parser.add_argument(         "fairseq_path", type=str, help="bart.lar...

[View in documentation](convert_mbart_original_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ions and # limitations under the License.  import argparse  import torch from torch import nn  from transfor...

[View in documentation](convert_mbart_original_checkpoint_to_pytorch.py_docs.md)

### `checkpoint_path`

Occurrences: 2

Context: ...f convert_fairseq_mbart_checkpoint_from_disk(     checkpoint_path, hf_config_path="facebook/mbart-large-en-ro", fin...

[View in documentation](convert_mbart_original_checkpoint_to_pytorch.py_docs.md)

### `convert_fairseq_mbart_checkpoint_from_disk`

Occurrences: 2

Context: ...data = emb.weight.data     return lin_layer   def convert_fairseq_mbart_checkpoint_from_disk(     checkpoint_path, hf_config_path="facebook/mb...

[View in documentation](convert_mbart_original_checkpoint_to_pytorch.py_docs.md)

### `emb_size`

Occurrences: 2

Context: ...   def make_linear_from_emb(emb):     vocab_size, emb_size = emb.weight.shape     lin_layer = nn.Linear(voca...

[View in documentation](convert_mbart_original_checkpoint_to_pytorch.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...(state_dict)     vocab_size = state_dict["encoder.embed_tokens.weight"].shape[0]      mbart_config = MBartConfig...

[View in documentation](convert_mbart_original_checkpoint_to_pytorch.py_docs.md)

### `fairseq_path`

Occurrences: 2

Context: ...ired parameters     parser.add_argument(         "fairseq_path", type=str, help="bart.large, bart.large.cnn or a...

[View in documentation](convert_mbart_original_checkpoint_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...weight"].shape[0]      mbart_config = MBartConfig.from_pretrained(hf_config_path, vocab_size=vocab_size)     if mba...

[View in documentation](convert_mbart_original_checkpoint_to_pytorch.py_docs.md)

### `hf_config`

Occurrences: 2

Context: ...orch model.")     parser.add_argument(         "--hf_config",         default="facebook/mbart-large-cc25",   ...

[View in documentation](convert_mbart_original_checkpoint_to_pytorch.py_docs.md)

### `hf_config_path`

Occurrences: 3

Context: ..._mbart_checkpoint_from_disk(     checkpoint_path, hf_config_path="facebook/mbart-large-en-ro", finetuned=False, mb...

[View in documentation](convert_mbart_original_checkpoint_to_pytorch.py_docs.md)

### `ignore_keys`

Occurrences: 2

Context: ...ration   def remove_ignore_keys_(state_dict):     ignore_keys = [         "encoder.version",         "decoder.v...

[View in documentation](convert_mbart_original_checkpoint_to_pytorch.py_docs.md)

### `lin_layer`

Occurrences: 3

Context: ...:     vocab_size, emb_size = emb.weight.shape     lin_layer = nn.Linear(vocab_size, emb_size, bias=False)    ...

[View in documentation](convert_mbart_original_checkpoint_to_pytorch.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...dict(state_dict)      if finetuned:         model.lm_head = make_linear_from_emb(model.model.shared)      r...

[View in documentation](convert_mbart_original_checkpoint_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...nditionalGeneration(mbart_config)     model.model.load_state_dict(state_dict)      if finetuned:         model.lm_h...

[View in documentation](convert_mbart_original_checkpoint_to_pytorch.py_docs.md)

### `make_linear_from_emb`

Occurrences: 2

Context: ...gnore_keys:         state_dict.pop(k, None)   def make_linear_from_emb(emb):     vocab_size, emb_size = emb.weight.shape...

[View in documentation](convert_mbart_original_checkpoint_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...e ):     state_dict = torch.load(checkpoint_path, map_location="cpu", weights_only=True)["model"]     remove_ign...

[View in documentation](convert_mbart_original_checkpoint_to_pytorch.py_docs.md)

### `mbart_config`

Occurrences: 3

Context: ...dict["encoder.embed_tokens.weight"].shape[0]      mbart_config = MBartConfig.from_pretrained(hf_config_path, voc...

[View in documentation](convert_mbart_original_checkpoint_to_pytorch.py_docs.md)

### `output_projection`

Occurrences: 1

Context: ...rsion",         "_float_tensor",         "decoder.output_projection.weight",     ]     for k in ignore_keys:         ...

[View in documentation](convert_mbart_original_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...el is a fine-tuned checkpoint")     args = parser.parse_args()     model = convert_fairseq_mbart_checkpoint_fr...

[View in documentation](convert_mbart_original_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 2

Context: ...local filesystem."     )     parser.add_argument("pytorch_dump_folder_path", default=None, type=str, help="Path to the outpu...

[View in documentation](convert_mbart_original_checkpoint_to_pytorch.py_docs.md)

### `remove_ignore_keys_`

Occurrences: 2

Context: ... MBartConfig, MBartForConditionalGeneration   def remove_ignore_keys_(state_dict):     ignore_keys = [         "encoder...

[View in documentation](convert_mbart_original_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...finetuned, mbart_50=args.mbart_50     )     model.save_pretrained(args.pytorch_dump_folder_path) ...

[View in documentation](convert_mbart_original_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 8

Context: ...orConditionalGeneration   def remove_ignore_keys_(state_dict):     ignore_keys = [         "encoder.version", ...

[View in documentation](convert_mbart_original_checkpoint_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 2

Context: ...  )     parser.add_argument("--mbart_50", action="store_true", help="whether the model is mMART-50 checkpoint"...

[View in documentation](convert_mbart_original_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 3

Context: ...tions under the License.  import argparse  import torch from torch import nn  from transformers import MB...

[View in documentation](convert_mbart_original_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...argparse  import torch from torch import nn  from transformers import MBartConfig, MBartForConditionalGeneration...

[View in documentation](convert_mbart_original_checkpoint_to_pytorch.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...pop(k, None)   def make_linear_from_emb(emb):     vocab_size, emb_size = emb.weight.shape     lin_layer = nn.L...

[View in documentation](convert_mbart_original_checkpoint_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...= torch.load(checkpoint_path, map_location="cpu", weights_only=True)["model"]     remove_ignore_keys_(state_dict...

[View in documentation](convert_mbart_original_checkpoint_to_pytorch.py_docs.md)

