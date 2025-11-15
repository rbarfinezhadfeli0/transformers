# Keywords: convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py

**File**: `src/transformers/models/blenderbot/convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py`
**Keywords extracted**: 55

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `BlenderbotConfig`

Occurrences: 2

Context: ... argparse  import torch  from transformers import BlenderbotConfig, BlenderbotForConditionalGeneration from transfor...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `BlenderbotForConditionalGeneration`

Occurrences: 2

Context: ...torch  from transformers import BlenderbotConfig, BlenderbotForConditionalGeneration from transformers.utils import logging   logging....

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2020 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument("--src_path", type=str, help="like blenderbot-mod...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...nse. """Convert Blenderbot checkpoint."""  import argparse  import torch  from transformers import Blenderbo...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `checkpoint_path`

Occurrences: 2

Context: ...   @torch.no_grad() def convert_parlai_checkpoint(checkpoint_path, pytorch_dump_folder_path, config_json_path):    ...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `config_json_path`

Occurrences: 2

Context: ...kpoint(checkpoint_path, pytorch_dump_folder_path, config_json_path):     """     Copy/paste/tweak model's weights to...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `convert_parlai_checkpoint`

Occurrences: 2

Context: ...   IGNORE_KEYS = ["START"]   @torch.no_grad() def convert_parlai_checkpoint(checkpoint_path, pytorch_dump_folder_path, config...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `embed_positions`

Occurrences: 1

Context: ...yernorm_embedding"],     ["position_embeddings", "embed_positions"],     ["embeddings", "embed_tokens"],     ["ffn....

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...eddings", "embed_positions"],     ["embeddings", "embed_tokens"],     ["ffn.lin", "fc"], ]   def rename_state_di...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_attention`

Occurrences: 1

Context: ..._)  PATTERNS = [     ["attention", "attn"],     ["encoder_attention", "encoder_attn"],     ["q_lin", "q_proj"],     [...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_attn`

Occurrences: 1

Context: ...["attention", "attn"],     ["encoder_attention", "encoder_attn"],     ["q_lin", "q_proj"],     ["k_lin", "k_proj...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_attn_layer_norm`

Occurrences: 1

Context: ...attn_layer_norm")         k = k.replace("norm2", "encoder_attn_layer_norm")         k = k.replace("norm3", "final_layer_nor...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...attn_layer_norm")         k = k.replace("norm2", "final_layer_norm")     elif k.startswith("decoder"):         k = k...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ...   sd = model["model"]     cfg = BlenderbotConfig.from_json_file(config_json_path)     m = BlenderbotForConditiona...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)  PATTERNS = [     ["attention", "attn"]...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_blenderbot`

Occurrences: 1

Context: ...")     parser.add_argument("--save_dir", default="hf_blenderbot", type=str, help="Where to save converted model."...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_config_json`

Occurrences: 2

Context: ...rted model.")     parser.add_argument(         "--hf_config_json", default="blenderbot-3b-config.json", type=str, ...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_name`

Occurrences: 2

Context: ...     return "shared.weight"      for parlai_name, hf_name in PATTERNS:         k = k.replace(parlai_name, h...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `k_lin`

Occurrences: 1

Context: ..., "encoder_attn"],     ["q_lin", "q_proj"],     ["k_lin", "k_proj"],     ["v_lin", "v_proj"],     ["out_l...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...r_attn"],     ["q_lin", "q_proj"],     ["k_lin", "k_proj"],     ["v_lin", "v_proj"],     ["out_lin", "out_...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ...        new_k = k.replace("layernorm_embedding", "layer_norm")         assert new_k not in sd         sd[new_k...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layernorm_embedding`

Occurrences: 7

Context: ...["out_lin", "out_proj"],     ["norm_embeddings", "layernorm_embedding"],     ["position_embeddings", "embed_positions"]...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...orm         rename_layernorm_keys(sd)     m.model.load_state_dict(mapping, strict=True)     m.half()     m.save_pre...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...ditionalGeneration from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 1

Context: ....     """     model = torch.load(checkpoint_path, map_location="cpu", weights_only=True)     sd = model["model"]...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `new_k`

Occurrences: 7

Context: ...     for k in keys:         v = sd.pop(k)         new_k = k.replace("layernorm_embedding", "layer_norm") ...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ... sd[new_k] = v   IGNORE_KEYS = ["START"]   @torch.no_grad() def convert_parlai_checkpoint(checkpoint_path, ...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `norm_embeddings`

Occurrences: 1

Context: ...n", "v_proj"],     ["out_lin", "out_proj"],     ["norm_embeddings", "layernorm_embedding"],     ["position_embeddin...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `normalize_before`

Occurrences: 1

Context: ...  else:             mapping[new_k] = v     if cfg.normalize_before:  # Blenderbot-3B checkpoints. Rename layernorm_e...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `out_lin`

Occurrences: 1

Context: ...k_lin", "k_proj"],     ["v_lin", "v_proj"],     ["out_lin", "out_proj"],     ["norm_embeddings", "layernorm...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `out_proj`

Occurrences: 1

Context: ...proj"],     ["v_lin", "v_proj"],     ["out_lin", "out_proj"],     ["norm_embeddings", "layernorm_embedding"]...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `parlai_name`

Occurrences: 2

Context: ....weight":         return "shared.weight"      for parlai_name, hf_name in PATTERNS:         k = k.replace(parla...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...p="Path to config to use"     )     args = parser.parse_args()     convert_parlai_checkpoint(args.src_path, ar...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `position_embeddings`

Occurrences: 1

Context: ...["norm_embeddings", "layernorm_embedding"],     ["position_embeddings", "embed_positions"],     ["embeddings", "embed_t...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 2

Context: ...() def convert_parlai_checkpoint(checkpoint_path, pytorch_dump_folder_path, config_json_path):     """     Copy/paste/tweak ...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `q_lin`

Occurrences: 1

Context: ...     ["encoder_attention", "encoder_attn"],     ["q_lin", "q_proj"],     ["k_lin", "k_proj"],     ["v_lin...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...coder_attention", "encoder_attn"],     ["q_lin", "q_proj"],     ["k_lin", "k_proj"],     ["v_lin", "v_proj...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `rename_layernorm_keys`

Occurrences: 2

Context: ...e("norm3", "final_layer_norm")     return k   def rename_layernorm_keys(sd):     keys = [         "model.encoder.layernor...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `rename_state_dict_key`

Occurrences: 2

Context: ..., "embed_tokens"],     ["ffn.lin", "fc"], ]   def rename_state_dict_key(k):     if k == "embeddings.weight":         retu...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `save_dir`

Occurrences: 2

Context: ...blenderbot-model.bin")     parser.add_argument("--save_dir", default="hf_blenderbot", type=str, help="Where ...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...ate_dict(mapping, strict=True)     m.half()     m.save_pretrained(pytorch_dump_folder_path)   if __name__ == "__mai...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `self_attn`

Occurrences: 1

Context: ...with("encoder"):         k = k.replace(".attn", ".self_attn")         k = k.replace("norm1", "self_attn_layer...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 2

Context: ...n", ".self_attn")         k = k.replace("norm1", "self_attn_layer_norm")         k = k.replace("norm2", "final_layer_nor...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)  PATTERNS...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `src_path`

Occurrences: 2

Context: ... # Required parameters     parser.add_argument("--src_path", type=str, help="like blenderbot-model.bin")    ...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...nditionalGeneration(cfg)     valid_keys = m.model.state_dict().keys()     failures = []     mapping = {}     f...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 3

Context: ...lenderbot checkpoint."""  import argparse  import torch  from transformers import BlenderbotConfig, Blend...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...eckpoint."""  import argparse  import torch  from transformers import BlenderbotConfig, BlenderbotForConditional...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...otConfig, BlenderbotForConditionalGeneration from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `v_lin`

Occurrences: 1

Context: ...q_lin", "q_proj"],     ["k_lin", "k_proj"],     ["v_lin", "v_proj"],     ["out_lin", "out_proj"],     ["n...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...q_proj"],     ["k_lin", "k_proj"],     ["v_lin", "v_proj"],     ["out_lin", "out_proj"],     ["norm_embedd...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `valid_keys`

Occurrences: 2

Context: ...  m = BlenderbotForConditionalGeneration(cfg)     valid_keys = m.model.state_dict().keys()     failures = []  ...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...= torch.load(checkpoint_path, map_location="cpu", weights_only=True)     sd = model["model"]     cfg = Blenderbo...

[View in documentation](convert_blenderbot_original_pytorch_checkpoint_to_pytorch.py_docs.md)

