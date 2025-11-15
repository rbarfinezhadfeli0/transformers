# Keywords: convert_dalle_to_flava_codebook.py

**File**: `src/transformers/models/flava/convert_dalle_to_flava_codebook.py`
**Keywords extracted**: 34

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument("--pytorch_dump_folder_...

[View in documentation](convert_dalle_to_flava_codebook.py_docs.md)

### `Encoder`

Occurrences: 3

Context: ...ansformers design.     """     from dall_e import Encoder      encoder = Encoder()     if os.path.exists(ch...

[View in documentation](convert_dalle_to_flava_codebook.py_docs.md)

### `FlavaImageCodebook`

Occurrences: 2

Context: ...import os  import torch  from transformers import FlavaImageCodebook, FlavaImageCodebookConfig   def rreplace(s, old, ...

[View in documentation](convert_dalle_to_flava_codebook.py_docs.md)

### `FlavaImageCodebookConfig`

Occurrences: 3

Context: ...rch  from transformers import FlavaImageCodebook, FlavaImageCodebookConfig   def rreplace(s, old, new, occurrence):     li =...

[View in documentation](convert_dalle_to_flava_codebook.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...8 # Copyright 2022 Meta Platforms authors and The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](convert_dalle_to_flava_codebook.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model.")     parser.add_argument("--checkpoint_pa...

[View in documentation](convert_dalle_to_flava_codebook.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--pytorch_dump_folder_path", default=None, type=...

[View in documentation](convert_dalle_to_flava_codebook.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ions and # limitations under the License.  import argparse import os  import torch  from transformers import...

[View in documentation](convert_dalle_to_flava_codebook.py_docs.md)

### `checkpoint_path`

Occurrences: 6

Context: ...e   @torch.no_grad() def convert_dalle_checkpoint(checkpoint_path, pytorch_dump_folder_path, config_path=None, save...

[View in documentation](convert_dalle_to_flava_codebook.py_docs.md)

### `config_path`

Occurrences: 5

Context: ...kpoint(checkpoint_path, pytorch_dump_folder_path, config_path=None, save_checkpoint=True):     """     Copy/pas...

[View in documentation](convert_dalle_to_flava_codebook.py_docs.md)

### `convert_dalle_checkpoint`

Occurrences: 2

Context: ...loat()      return upgrade   @torch.no_grad() def convert_dalle_checkpoint(checkpoint_path, pytorch_dump_folder_path, config...

[View in documentation](convert_dalle_to_flava_codebook.py_docs.md)

### `count_parameters`

Occurrences: 3

Context: ...it(old, occurrence)     return new.join(li)   def count_parameters(state_dict):     # encoder.embeddings are double ...

[View in documentation](convert_dalle_to_flava_codebook.py_docs.md)

### `dall_e`

Occurrences: 1

Context: ... weights to transformers design.     """     from dall_e import Encoder      encoder = Encoder()     if os...

[View in documentation](convert_dalle_to_flava_codebook.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...t None:         config = FlavaImageCodebookConfig.from_pretrained(config_path)     else:         config = FlavaImag...

[View in documentation](convert_dalle_to_flava_codebook.py_docs.md)

### `group_key`

Occurrences: 4

Context: ...for key, value in state_dict.items():         for group_key in group_keys:             if group_key in key:  ...

[View in documentation](convert_dalle_to_flava_codebook.py_docs.md)

### `group_keys`

Occurrences: 2

Context: ...ade_state_dict(state_dict):     upgrade = {}      group_keys = ["group_1", "group_2", "group_3", "group_4"]   ...

[View in documentation](convert_dalle_to_flava_codebook.py_docs.md)

### `hf_count`

Occurrences: 2

Context: ...ct)     hf_state_dict = hf_model.state_dict()     hf_count = count_parameters(hf_state_dict)     state_dict_...

[View in documentation](convert_dalle_to_flava_codebook.py_docs.md)

### `hf_model`

Occurrences: 4

Context: ...         config = FlavaImageCodebookConfig()      hf_model = FlavaImageCodebook(config).eval()     state_dic...

[View in documentation](convert_dalle_to_flava_codebook.py_docs.md)

### `hf_state_dict`

Occurrences: 5

Context: ...eval()     state_dict = encoder.state_dict()      hf_state_dict = upgrade_state_dict(state_dict)     hf_model.loa...

[View in documentation](convert_dalle_to_flava_codebook.py_docs.md)

### `load_state_dict`

Occurrences: 2

Context: ...er):         ckpt = ckpt.state_dict()     encoder.load_state_dict(ckpt)      if config_path is not None:         co...

[View in documentation](convert_dalle_to_flava_codebook.py_docs.md)

### `load_state_dict_from_url`

Occurrences: 1

Context: ...hts_only=True)     else:         ckpt = torch.hub.load_state_dict_from_url(checkpoint_path)      if isinstance(ckpt, Encoder...

[View in documentation](convert_dalle_to_flava_codebook.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...key] = value.float()      return upgrade   @torch.no_grad() def convert_dalle_checkpoint(checkpoint_path, p...

[View in documentation](convert_dalle_to_flava_codebook.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...nfig.json of model to convert")     args = parser.parse_args()      convert_dalle_checkpoint(args.checkpoint_p...

[View in documentation](convert_dalle_to_flava_codebook.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 4

Context: ...d() def convert_dalle_checkpoint(checkpoint_path, pytorch_dump_folder_path, config_path=None, save_checkpoint=True):     """...

[View in documentation](convert_dalle_to_flava_codebook.py_docs.md)

### `res_path`

Occurrences: 3

Context: ...group_key}.", f"{group_key}.group.")          if "res_path" in key:             key = key.replace("res_path....

[View in documentation](convert_dalle_to_flava_codebook.py_docs.md)

### `rreplace`

Occurrences: 3

Context: ...lavaImageCodebook, FlavaImageCodebookConfig   def rreplace(s, old, new, occurrence):     li = s.rsplit(old, ...

[View in documentation](convert_dalle_to_flava_codebook.py_docs.md)

### `save_checkpoint`

Occurrences: 2

Context: ...path, pytorch_dump_folder_path, config_path=None, save_checkpoint=True):     """     Copy/paste/tweak model's weigh...

[View in documentation](convert_dalle_to_flava_codebook.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...l=1e-3)      if save_checkpoint:         hf_model.save_pretrained(pytorch_dump_folder_path)     else:         retur...

[View in documentation](convert_dalle_to_flava_codebook.py_docs.md)

### `state_dict`

Occurrences: 10

Context: ...e)     return new.join(li)   def count_parameters(state_dict):     # encoder.embeddings are double copied in o...

[View in documentation](convert_dalle_to_flava_codebook.py_docs.md)

### `state_dict_count`

Occurrences: 2

Context: ...   hf_count = count_parameters(hf_state_dict)     state_dict_count = count_parameters(state_dict)      assert torch....

[View in documentation](convert_dalle_to_flava_codebook.py_docs.md)

### `torch`

Occurrences: 5

Context: ...r the License.  import argparse import os  import torch  from transformers import FlavaImageCodebook, Fla...

[View in documentation](convert_dalle_to_flava_codebook.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...e.  import argparse import os  import torch  from transformers import FlavaImageCodebook, FlavaImageCodebookConf...

[View in documentation](convert_dalle_to_flava_codebook.py_docs.md)

### `upgrade_state_dict`

Occurrences: 2

Context: ...lse 0 for key, param in state_dict.items())   def upgrade_state_dict(state_dict):     upgrade = {}      group_keys = [...

[View in documentation](convert_dalle_to_flava_codebook.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...path):         ckpt = torch.load(checkpoint_path, weights_only=True)     else:         ckpt = torch.hub.load_sta...

[View in documentation](convert_dalle_to_flava_codebook.py_docs.md)

