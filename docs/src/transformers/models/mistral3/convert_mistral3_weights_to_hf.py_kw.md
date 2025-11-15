# Keywords: convert_mistral3_weights_to_hf.py

**File**: `src/transformers/models/mistral3/convert_mistral3_weights_to_hf.py`
**Keywords extracted**: 114

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...d(output_dir)   def main():     parser = argparse.ArgumentParser()     parser.add_argument(         "input_dir",  ...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 Mistral AI and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `MistralConfig`

Occurrences: 3

Context: ...Config,     Mistral3ForConditionalGeneration,     MistralConfig,     PixtralImageProcessorFast,     PixtralProces...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `PixtralImageProcessorFast`

Occurrences: 2

Context: ...3ForConditionalGeneration,     MistralConfig,     PixtralImageProcessorFast,     PixtralProcessor,     PixtralVisionConfig, )...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `PixtralProcessor`

Occurrences: 2

Context: ...MistralConfig,     PixtralImageProcessorFast,     PixtralProcessor,     PixtralVisionConfig, ) from transformers.int...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `PixtralVisionConfig`

Occurrences: 2

Context: ...tralImageProcessorFast,     PixtralProcessor,     PixtralVisionConfig, ) from transformers.integrations.mistral import ...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...eplace > 0:             return new_key      raise ValueError(f"Key: {old_key} could not be mapped (check the m...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `adapter_bias`

Occurrences: 3

Context: ...   new_vision_config = original_vision_config     adapter_bias = new_vision_config.pop("adapter_bias", False)   ...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "input_dir",         help="Location of M...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `add_pre_mm_projector_layer_norm`

Occurrences: 1

Context: ...ojector_id", None)     _ = new_vision_config.pop("add_pre_mm_projector_layer_norm", None)     spatial_merge_size = new_vision_confi...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...rt_tekken_tokenizer(tokenizer_file)     tokenizer.add_special_tokens({"pad_token": "<pad>"})     chat_template = '{%- ...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...sions and # limitations under the License. import argparse import json import os import re  import torch fro...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `attention_norm`

Occurrences: 3

Context: ...l.model.embed_tokens.weight",     r"^layers.(\d+).attention_norm.weight":       r"language_model.model.layers.\1.i...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `bos_token`

Occurrences: 1

Context: ...%- set loop_messages = messages %}{%- endif %}{{- bos_token }}{%- for message in loop_messages %}{%- if (mess...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `chat_template`

Occurrences: 3

Context: ...er.add_special_tokens({"pad_token": "<pad>"})     chat_template = '{%- if messages[0]["role"] == "system" %}{%- s...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `convert_and_write_model`

Occurrences: 2

Context: ...ature_layer=-1,     )     return new_config   def convert_and_write_model(input_dir: str, output_dir: str, max_position_emb...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `convert_and_write_processor`

Occurrences: 2

Context: ...True)     model.save_pretrained(output_dir)   def convert_and_write_processor(input_dir: str, output_dir: str):     """Convert ...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `convert_config`

Occurrences: 2

Context: ..._dict[new_key] = tensor     return new_dict   def convert_config(original_config: dict, max_position_embeddings: i...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `convert_state_dict`

Occurrences: 2

Context: ...ensor.reshape(dim1, dim2)     return tensor   def convert_state_dict(original_state_dict: dict, config: MistralConfig)...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `convert_tekken_tokenizer`

Occurrences: 2

Context: ..., ) from transformers.integrations.mistral import convert_tekken_tokenizer   # fmt: off STATE_DICT_MAPPING = {     # Text mo...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `down_proj`

Occurrences: 2

Context: ...eight":      r"language_model.model.layers.\1.mlp.down_proj.weight",     r"^layers.(\d+).feed_forward.w3.weig...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...eight":                    r"language_model.model.embed_tokens.weight",     r"^layers.(\d+).attention_norm.weigh...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ..." }}{%- elif message["role"] == "assistant" %}{{- eos_token}}{%- else %}{{- raise_exception("Only user and as...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `feed_forward`

Occurrences: 9

Context: ...\1.self_attn.\2_proj.weight",     r"^layers.(\d+).feed_forward.w1.weight":      r"language_model.model.layers.\1...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `ffn_norm`

Occurrences: 3

Context: ...s.\1.input_layernorm.weight",     r"^layers.(\d+).ffn_norm.weight":             r"language_model.model.layer...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `full_state_dict`

Occurrences: 3

Context: ...vert_config(params, max_position_embeddings)      full_state_dict = {}     # The model may be split between differe...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...eight":      r"language_model.model.layers.\1.mlp.gate_proj.weight",     r"^layers.(\d+).feed_forward.w2.weig...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `head_dim`

Occurrences: 9

Context: ...ze = config.vision_config.hidden_size             head_dim = config.vision_config.head_dim             key_v...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `hidden_dim`

Occurrences: 1

Context: ...ayers": "n_layers",         "intermediate_size": "hidden_dim",         "num_attention_heads": "n_heads",      ...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...key_value_heads = num_attention_heads             hidden_size = config.vision_config.hidden_size             he...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `image_break_token_id`

Occurrences: 1

Context: ...age_token_id", 10)     _ = new_vision_config.pop("image_break_token_id", 12)     _ = new_vision_config.pop("image_end_to...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `image_end_token_id`

Occurrences: 1

Context: ...eak_token_id", 12)     _ = new_vision_config.pop("image_end_token_id", 13)     _ = new_vision_config.pop("max_image_si...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ... = config["vision_encoder"]["max_image_size"]     image_processor = PixtralImageProcessorFast(patch_size=patch_size...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `image_token`

Occurrences: 1

Context: ...         image_processor=image_processor,         image_token="[IMG]",         patch_size=patch_size,         c...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `image_token_id`

Occurrences: 4

Context: ...= new_vision_config.pop("spatial_merge_size")     image_token_id = new_vision_config.pop("image_token_id", 10)    ...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `input_dir`

Occurrences: 10

Context: ...  return new_config   def convert_and_write_model(input_dir: str, output_dir: str, max_position_embeddings: i...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ...m.weight":       r"language_model.model.layers.\1.input_layernorm.weight",     r"^layers.(\d+).ffn_norm.weight":   ...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...        "num_hidden_layers": "n_layers",         "intermediate_size": "hidden_dim",         "num_attention_heads": "n...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `json`

Occurrences: 7

Context: ...tations under the License. import argparse import json import os import re  import torch from safetensor...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...tion_heads, query_dim, hidden_size)         elif "k_proj" in new_key:             tensor = permute_for_rop...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `key_value_dim`

Occurrences: 3

Context: ...d_dim = config.vision_config.head_dim             key_value_dim = head_dim * num_attention_heads             quer...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `language_model`

Occurrences: 9

Context: ...  r"^output.weight":                            r"language_model.lm_head.weight",     r"^norm.weight":            ...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...ght":                            r"language_model.lm_head.weight",     r"^norm.weight":                    ...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `ln_pre`

Occurrences: 2

Context: ..._modal_projector.linear_2",     r"^vision_encoder.ln_pre.weight": r"vision_tower.ln_pre.weight",     r"^vi...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `load_file`

Occurrences: 2

Context: ...rt re  import torch from safetensors.torch import load_file  from transformers import (     Mistral3Config,  ...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...istral3ForConditionalGeneration(config)     model.load_state_dict(full_state_dict, strict=True, assign=True)     mo...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `longest_edge`

Occurrences: 1

Context: ...lImageProcessorFast(patch_size=patch_size, size={"longest_edge": max_image_size})      processor = PixtralProces...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `loop_messages`

Occurrences: 3

Context: ...system_message = messages[0]["content"] %}{%- set loop_messages = messages[1:] %}\n{%- else %}{%- set loop_messag...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `map_old_key_to_new`

Occurrences: 2

Context: ...i_modal_projector.norm.weight", } # fmt: on   def map_old_key_to_new(old_key):     """Map of a key of the original sta...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `max_image_size`

Occurrences: 4

Context: ...end_token_id", 13)     _ = new_vision_config.pop("max_image_size")     new_vision_config = PixtralVisionConfig(**n...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `max_position_embeddings`

Occurrences: 8

Context: ..._dict   def convert_config(original_config: dict, max_position_embeddings: int = 131072):     original_vision_config = orig...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `max_seq_len`

Occurrences: 1

Context: ...embeddings"] = original_text_config.get(         "max_seq_len", max_position_embeddings     )     # This may so...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `merging_layer`

Occurrences: 2

Context: ...ion_tower.patch_conv.weight",     r"^patch_merger.merging_layer.weight": r"multi_modal_projector.patch_merger.mer...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `mm_projector_id`

Occurrences: 1

Context: ...pter_bias", False)     _ = new_vision_config.pop("mm_projector_id", None)     _ = new_vision_config.pop("add_pre_mm...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `multi_modal_projector`

Occurrences: 4

Context: ....weight",     r"^vision_language_adapter.w_in": r"multi_modal_projector.linear_1",     r"^vision_language_adapter.w_out":...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `multimodal_projector_bias`

Occurrences: 1

Context: ...fig,         text_config=new_text_config,         multimodal_projector_bias=adapter_bias,         image_token_id=image_token_...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `n_heads`

Occurrences: 4

Context: ...eturn json.load(f)   def permute_for_rope(tensor, n_heads, dim1, dim2):     """Permute the weights for the ...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `n_kv_heads`

Occurrences: 1

Context: ...eads": "n_heads",         "num_key_value_heads": "n_kv_heads",         "rms_norm_eps": "norm_eps",     }     s...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `n_layers`

Occurrences: 1

Context: ...idden_size": "dim",         "num_hidden_layers": "n_layers",         "intermediate_size": "hidden_dim",     ...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `n_replace`

Occurrences: 2

Context: ...t in STATE_DICT_MAPPING.items():         new_key, n_replace = re.subn(pattern, replacement, old_key)         ...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `new_config`

Occurrences: 2

Context: ...g = PixtralVisionConfig(**new_vision_config)      new_config = Mistral3Config(         vision_config=new_visio...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `new_dict`

Occurrences: 5

Context: ...r sharded in different files (usual case)."""     new_dict = {}      for old_key, tensor in original_state_d...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `new_key`

Occurrences: 6

Context: ...eplacement in STATE_DICT_MAPPING.items():         new_key, n_replace = re.subn(pattern, replacement, old_ke...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `new_text_config`

Occurrences: 2

Context: ...int(new_text_config_kwargs["sliding_window"])     new_text_config = MistralConfig(**new_text_config_kwargs)      # ...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `new_text_config_kwargs`

Occurrences: 8

Context: ...    "vocab_size",         "rope_theta",     ]     new_text_config_kwargs = {k: original_text_config[v] for k, v in text_ke...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `new_vision_config`

Occurrences: 12

Context: ...*new_text_config_kwargs)      # Vision config     new_vision_config = original_vision_config     adapter_bias = new_v...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `norm_eps`

Occurrences: 1

Context: ...ue_heads": "n_kv_heads",         "rms_norm_eps": "norm_eps",     }     similar_text_keys_to_keep = [        ...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 10

Context: ...key)          if "vision" in old_key:             num_attention_heads = config.vision_config.num_attention_heads       ...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...apping = {         "hidden_size": "dim",         "num_hidden_layers": "n_layers",         "intermediate_size": "hidde...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `num_key_value_heads`

Occurrences: 6

Context: ...fig.vision_config.num_attention_heads             num_key_value_heads = num_attention_heads             hidden_size = c...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `old_key`

Occurrences: 6

Context: ...orm.weight", } # fmt: on   def map_old_key_to_new(old_key):     """Map of a key of the original state dict ...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `original_config`

Occurrences: 3

Context: ...= tensor     return new_dict   def convert_config(original_config: dict, max_position_embeddings: int = 131072):   ...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `original_state_dict`

Occurrences: 4

Context: ... dim2)     return tensor   def convert_state_dict(original_state_dict: dict, config: MistralConfig):     """Convert a s...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `original_text_config`

Occurrences: 5

Context: ...onfig = original_config.pop("vision_encoder")     original_text_config = original_config      # Text config     text_key...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `original_vision_config`

Occurrences: 2

Context: ...dict, max_position_embeddings: int = 131072):     original_vision_config = original_config.pop("vision_encoder")     origi...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `output_dir`

Occurrences: 7

Context: ...fig   def convert_and_write_model(input_dir: str, output_dir: str, max_position_embeddings: int):     """Conve...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...okenizer_file)     tokenizer.add_special_tokens({"pad_token": "<pad>"})     chat_template = '{%- if messages[...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...t anywhere otherwise).",     )      args = parser.parse_args()      convert_and_write_model(args.input_dir, ar...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `patch_conv`

Occurrences: 2

Context: ...ision_tower.ln_pre.weight",     r"^vision_encoder.patch_conv.weight": r"vision_tower.patch_conv.weight",     r...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `patch_merger`

Occurrences: 2

Context: ...eight": r"vision_tower.patch_conv.weight",     r"^patch_merger.merging_layer.weight": r"multi_modal_projector.pa...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `patch_size`

Occurrences: 6

Context: ..._json(os.path.join(input_dir, "params.json"))     patch_size = config["vision_encoder"]["patch_size"]     spat...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `permute_for_rope`

Occurrences: 3

Context: ...ath, "r") as f:         return json.load(f)   def permute_for_rope(tensor, n_heads, dim1, dim2):     """Permute the ...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `post_attention_layernorm`

Occurrences: 1

Context: ...ht":             r"language_model.model.layers.\1.post_attention_layernorm.weight",     r"^layers.(\d+).attention.w(q|k|v|o)...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `pre_mm_projector_norm`

Occurrences: 1

Context: ...jector.patch_merger.merging_layer.weight",     r"^pre_mm_projector_norm.weight": r"multi_modal_projector.norm.weight", } ...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...dim = head_dim * num_attention_heads          if "q_proj" in new_key:             tensor = permute_for_rop...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `query_dim`

Occurrences: 3

Context: ..._dim = head_dim * num_attention_heads             query_dim = head_dim * num_attention_heads         else:   ...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `raise_exception`

Occurrences: 3

Context: ...e\'] == \'user\') != (loop.index0 % 2 == 0) %}{{- raise_exception(\'After the optional system message, conversation...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `read_json`

Occurrences: 3

Context: ... could not be mapped (check the mapping).")   def read_json(path):     with open(path, "r") as f:         ret...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `rms_norm_eps`

Occurrences: 1

Context: ...    "num_key_value_heads": "n_kv_heads",         "rms_norm_eps": "norm_eps",     }     similar_text_keys_to_keep...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       "head_dim",         "vocab_size",         "rope_theta",     ]     new_text_config_kwargs = {k: original...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `safetensors.torch`

Occurrences: 1

Context: ...mport json import os import re  import torch from safetensors.torch import load_file  from transformers import (     ...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...l_state_dict, strict=True, assign=True)     model.save_pretrained(output_dir)   def convert_and_write_processor(inp...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `self_attn`

Occurrences: 1

Context: ...|k|v|o).weight": r"language_model.model.layers.\1.self_attn.\2_proj.weight",     r"^layers.(\d+).feed_forward...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `shard_file`

Occurrences: 2

Context: ...ut_dir) if file.endswith(".safetensors")]     for shard_file in shards:         original_state_dict = load_fil...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `similar_text_keys_to_keep`

Occurrences: 2

Context: ...s",         "rms_norm_eps": "norm_eps",     }     similar_text_keys_to_keep = [         "head_dim",         "vocab_size",    ...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `sliding_window`

Occurrences: 5

Context: ...ding on `params.json`     new_text_config_kwargs["sliding_window"] = original_text_config.get("sliding_window", No...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `spatial_merge_size`

Occurrences: 8

Context: ....pop("add_pre_mm_projector_layer_norm", None)     spatial_merge_size = new_vision_config.pop("spatial_merge_size")    ...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `system_message`

Occurrences: 3

Context: ...'{%- if messages[0]["role"] == "system" %}{%- set system_message = messages[0]["content"] %}{%- set loop_messages ...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `text_config`

Occurrences: 5

Context: ...   else:             num_attention_heads = config.text_config.num_attention_heads             hidden_size = con...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `text_key_mapping`

Occurrences: 2

Context: ...t_config = original_config      # Text config     text_key_mapping = {         "hidden_size": "dim",         "num_hi...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `tok_embeddings`

Occurrences: 1

Context: ...      r"language_model.model.norm.weight",     r"^tok_embeddings.weight":                    r"language_model.mode...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `tokenizer_file`

Occurrences: 2

Context: ...     """Convert the tokenizer and save it."""     tokenizer_file = os.path.join(input_dir, "tekken.json")     toke...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `torch`

Occurrences: 3

Context: ... argparse import json import os import re  import torch from safetensors.torch import load_file  from tra...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...rch from safetensors.torch import load_file  from transformers import (     Mistral3Config,     Mistral3ForCondi...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `transformers.integrations.mistral`

Occurrences: 1

Context: ...PixtralProcessor,     PixtralVisionConfig, ) from transformers.integrations.mistral import convert_tekken_tokenizer   # fmt: off STAT...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ...eight":      r"language_model.model.layers.\1.mlp.up_proj.weight",      # Vision model keys     r"vision_en...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `vision_config`

Occurrences: 4

Context: ...old_key:             num_attention_heads = config.vision_config.num_attention_heads             num_key_value_hea...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `vision_encoder`

Occurrences: 12

Context: ...p.up_proj.weight",      # Vision model keys     r"vision_encoder.transformer.layers.(\d+).attention_norm.weight": ...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `vision_feature_layer`

Occurrences: 1

Context: ...   spatial_merge_size=spatial_merge_size,         vision_feature_layer=-1,     )     return new_config   def convert_and...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `vision_language_adapter`

Occurrences: 2

Context: ...er.layers.\1.feed_forward.up_proj.weight",     r"^vision_language_adapter.w_in": r"multi_modal_projector.linear_1",     r"^...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `vision_tower`

Occurrences: 8

Context: ...ransformer.layers.(\d+).attention_norm.weight": r"vision_tower.transformer.layers.\1.attention_norm.weight",    ...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...ext_keys_to_keep = [         "head_dim",         "vocab_size",         "rope_theta",     ]     new_text_config...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `w_in`

Occurrences: 1

Context: ...d.up_proj.weight",     r"^vision_language_adapter.w_in": r"multi_modal_projector.linear_1",     r"^visio...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

### `w_out`

Occurrences: 1

Context: ...ojector.linear_1",     r"^vision_language_adapter.w_out": r"multi_modal_projector.linear_2",     r"^visio...

[View in documentation](convert_mistral3_weights_to_hf.py_docs.md)

