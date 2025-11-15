# Keywords: convert_voxtral_weights_to_hf.py

**File**: `src/transformers/models/voxtral/convert_voxtral_weights_to_hf.py`
**Keywords extracted**: 116

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...ccessfully.")   def main():     parser = argparse.ArgumentParser(description="Convert Voxtral weights to Hugging F...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `MistralCommonTokenizer`

Occurrences: 2

Context: ... import load_file  from transformers import (     MistralCommonTokenizer,     VoxtralConfig,     VoxtralForConditionalGene...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...eplace > 0:             return new_key      raise ValueError(f"Key: {old_key} could not be mapped (check the m...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `VoxtralConfig`

Occurrences: 2

Context: ...sformers import (     MistralCommonTokenizer,     VoxtralConfig,     VoxtralForConditionalGeneration,     Voxtral...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `VoxtralForConditionalGeneration`

Occurrences: 4

Context: ...   MistralCommonTokenizer,     VoxtralConfig,     VoxtralForConditionalGeneration,     VoxtralProcessor,     WhisperFeatureExtracto...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `VoxtralProcessor`

Occurrences: 2

Context: ...lConfig,     VoxtralForConditionalGeneration,     VoxtralProcessor,     WhisperFeatureExtractor, ) from transformers...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `WhisperFeatureExtractor`

Occurrences: 2

Context: ...rConditionalGeneration,     VoxtralProcessor,     WhisperFeatureExtractor, ) from transformers.models.whisper.modeling_whis...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `add_argument`

Occurrences: 6

Context: ...xtral weights to Hugging Face format")     parser.add_argument(         "--input_path_or_repo",         type=str...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...sions and # limitations under the License. import argparse import gc import json import os import re  import...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `attention_norm`

Occurrences: 2

Context: ...l.model.embed_tokens.weight",     r"^layers.(\d+).attention_norm.weight":                                         ...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `audio_config`

Occurrences: 3

Context: ...o_keep})      new_config = VoxtralConfig(         audio_config=new_audio_config_kwargs,         text_config=new_...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `audio_key_mapping`

Occurrences: 2

Context: ...kwargs["sliding_window"])      # Audio config     audio_key_mapping = {         "hidden_size": "dim",         "num_hi...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `audio_language_projection`

Occurrences: 2

Context: ...inal_layer_norm.\2",      r"mm_whisper_embeddings.audio_language_projection\.0\.weight":               r"multi_modal_projecto...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `audio_token_id`

Occurrences: 1

Context: ...      text_config=new_text_config_kwargs,         audio_token_id=24,         projector_hidden_act="gelu",     )   ...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `audio_tower`

Occurrences: 11

Context: ...hisper_encoder\.conv_layers\.0\.(weight|bias)": r"audio_tower.conv1.\1",     r"mm_whisper_embeddings.whisper_en...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `cached_file`

Occurrences: 3

Context: ...port sinusoids from transformers.utils.hub import cached_file   # fmt: off STATE_DICT_MAPPING = {     # Text mo...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `config_name`

Occurrences: 4

Context: ...odel(     input_path_or_repo,     model_name,     config_name,     output_dir,     safe_serialization=True, ): ...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `config_path`

Occurrences: 2

Context: ...--     # convert config     # --------------      config_path = cached_file(input_path_or_repo, config_name)   ...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `conv_layers`

Occurrences: 2

Context: ...keys     r"mm_whisper_embeddings.whisper_encoder\.conv_layers\.0\.(weight|bias)": r"audio_tower.conv1.\1",     ...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `convert_config`

Occurrences: 2

Context: ...dal_projector.linear_2.weight", } # fmt: on   def convert_config(original_config: dict, max_position_embeddings: i...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `convert_state_dict`

Occurrences: 2

Context: ...ensor.reshape(dim1, dim2)     return tensor   def convert_state_dict(original_state_dict, config):     """Convert a st...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `converted_state_dict`

Occurrences: 3

Context: ...(model_path)     print("Converting model...")     converted_state_dict = convert_state_dict(state_dict, config.text_conf...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...from_pretrained(output_dir, dtype=torch.bfloat16, device_map="auto")     print("Model reloaded successfully.")...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ...             r"language_model.model.layers.\1.mlp.down_proj.weight",     r"^layers.(\d+).feed_forward.w3.weig...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `embed_positions`

Occurrences: 1

Context: ...idden_size)     converted_state_dict["audio_tower.embed_positions.weight"] = embed_positions_weight.cpu()      # --...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `embed_positions_weight`

Occurrences: 2

Context: ...es on device, while we save in state dict         embed_positions_weight = sinusoids(config.audio_config.max_source_positi...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...                           r"language_model.model.embed_tokens.weight",     r"^layers.(\d+).attention_norm.weigh...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `encoder_args`

Occurrences: 1

Context: ...ig = original_audio_config["whisper_model_args"]["encoder_args"]     original_text_config = original_config     ...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...nverting the model.")     os.makedirs(output_dir, exist_ok=True)      # --------------     # convert config ...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: ...Tokenizer.from_pretrained(input_path_or_repo)     feature_extractor = WhisperFeatureExtractor.from_pretrained(feature...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `feature_extractor_path_or_repo`

Occurrences: 4

Context: ...")   def write_processor(input_path_or_repo: str, feature_extractor_path_or_repo: str, output_dir: str):     tokenizer = MistralCo...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `feed_forward`

Occurrences: 5

Context: ...\1.self_attn.\2_proj.weight",     r"^layers.(\d+).feed_forward.w1.weight":                                      ...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `ffn_norm`

Occurrences: 2

Context: ...s.\1.input_layernorm.weight",     r"^layers.(\d+).ffn_norm.weight":                                         ...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `final_layer_norm`

Occurrences: 1

Context: ...ffn_norm\.(weight|bias)": r"audio_tower.layers.\1.final_layer_norm.\2",      r"mm_whisper_embeddings.audio_language_...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ... correctly.")     VoxtralForConditionalGeneration.from_pretrained(output_dir, dtype=torch.bfloat16, device_map="aut...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...             r"language_model.model.layers.\1.mlp.gate_proj.weight",     r"^layers.(\d+).feed_forward.w2.weig...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `generation_config`

Occurrences: 2

Context: ...    del model.config._name_or_path      del model.generation_config._from_model_config     model.generation_config.pa...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `head_dim`

Occurrences: 9

Context: ...     }     similar_text_keys_to_keep = [         "head_dim",         "vocab_size",         "rope_theta",    ...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `hidden_dim`

Occurrences: 2

Context: ...ayers": "n_layers",         "intermediate_size": "hidden_dim",         "num_attention_heads": "n_heads",      ...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 13

Context: ...  # Text config     text_key_mapping = {         "hidden_size": "dim",         "num_hidden_layers": "n_layers",...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ...                 r"language_model.model.layers.\1.input_layernorm.weight",     r"^layers.(\d+).ffn_norm.weight":   ...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `input_path_or_repo`

Occurrences: 10

Context: ...tensor     return new_dict   def write_model(     input_path_or_repo,     model_name,     config_name,     output_dir,...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...        "num_hidden_layers": "n_layers",         "intermediate_size": "hidden_dim",         "num_attention_heads": "n...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `json`

Occurrences: 4

Context: ...der the License. import argparse import gc import json import os import re  import torch from safetensor...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ..._heads, query_dim, hidden_size)             elif "k_proj" in new_key:                 tensor = tensor.view...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `key_value_dim`

Occurrences: 4

Context: ..._key_value_heads = config.num_key_value_heads     key_value_dim = head_dim * num_key_value_heads     query_dim = ...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `language_model`

Occurrences: 10

Context: ...                                                r"language_model.lm_head.weight",     r"^norm.weight":            ...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `layer_norm`

Occurrences: 1

Context: ....transformer\.norm\.(weight|bias)": r"audio_tower.layer_norm.\1",      r"mm_whisper_embeddings.whisper_encoder...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...                                 r"language_model.lm_head.weight",     r"^norm.weight":                    ...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `load_file`

Occurrences: 2

Context: ...rt re  import torch from safetensors.torch import load_file  from transformers import (     MistralCommonToke...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...VoxtralForConditionalGeneration(config)     model.load_state_dict(converted_state_dict, strict=True, assign=True)  ...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `map_old_key_to_new`

Occurrences: 2

Context: ...en_act="gelu",     )      return new_config   def map_old_key_to_new(old_key):     """Map of a key of the original sta...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `max_position_embeddings`

Occurrences: 3

Context: ...t: on   def convert_config(original_config: dict, max_position_embeddings: int = 131072):     original_audio_config = origi...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `max_seq_len`

Occurrences: 1

Context: ...embeddings"] = original_text_config.get(         "max_seq_len", max_position_embeddings     )     # This may so...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `max_source_positions`

Occurrences: 1

Context: ..._positions_weight = sinusoids(config.audio_config.max_source_positions, config.audio_config.hidden_size)     converted_s...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `mm_whisper_embeddings`

Occurrences: 12

Context: ...model.model.layers.\1.mlp.up_proj.weight",      r"mm_whisper_embeddings.tok_embeddings.weight":                          ...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `model_name`

Occurrences: 4

Context: ...ct   def write_model(     input_path_or_repo,     model_name,     config_name,     output_dir,     safe_serial...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `model_path`

Occurrences: 3

Context: ...     # convert weights     # ---------------      model_path = cached_file(input_path_or_repo, model_name)    ...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `modeling_whisper`

Occurrences: 1

Context: ...tureExtractor, ) from transformers.models.whisper.modeling_whisper import sinusoids from transformers.utils.hub impo...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `multi_modal_projector`

Occurrences: 2

Context: ..._language_projection\.0\.weight":               r"multi_modal_projector.linear_1.weight",     r"mm_whisper_embeddings.aud...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `n_heads`

Occurrences: 6

Context: ...e": "hidden_dim",         "num_attention_heads": "n_heads",         "num_key_value_heads": "n_kv_heads",   ...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `n_kv_heads`

Occurrences: 1

Context: ...eads": "n_heads",         "num_key_value_heads": "n_kv_heads",         "rms_norm_eps": "norm_eps",     }     s...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `n_layers`

Occurrences: 2

Context: ...idden_size": "dim",         "num_hidden_layers": "n_layers",         "intermediate_size": "hidden_dim",     ...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `n_replace`

Occurrences: 2

Context: ...t in STATE_DICT_MAPPING.items():         new_key, n_replace = re.subn(pattern, replacement, old_key)         ...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `new_audio_config_kwargs`

Occurrences: 3

Context: ...      "head_dim",         "vocab_size",     ]     new_audio_config_kwargs = {k: original_audio_config[v] for k, v in audio_...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `new_config`

Occurrences: 2

Context: ...items() if k in similar_audio_keys_to_keep})      new_config = VoxtralConfig(         audio_config=new_audio_c...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `new_dict`

Occurrences: 3

Context: ...r sharded in different files (usual case)."""     new_dict = {}      num_attention_heads = config.num_attent...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `new_key`

Occurrences: 8

Context: ...eplacement in STATE_DICT_MAPPING.items():         new_key, n_replace = re.subn(pattern, replacement, old_ke...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `new_text_config_kwargs`

Occurrences: 8

Context: ...    "vocab_size",         "rope_theta",     ]     new_text_config_kwargs = {k: original_text_config[v] for k, v in text_ke...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ... as they are not in the state dict     with torch.no_grad(), torch.device("cuda"):         # TODO: @eustlb,...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `norm_eps`

Occurrences: 1

Context: ...ue_heads": "n_kv_heads",         "rms_norm_eps": "norm_eps",     }     similar_text_keys_to_keep = [        ...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...      "intermediate_size": "hidden_dim",         "num_attention_heads": "n_heads",         "num_key_value_heads": "n_kv...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...apping = {         "hidden_size": "dim",         "num_hidden_layers": "n_layers",         "intermediate_size": "hidde...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `num_key_value_heads`

Occurrences: 8

Context: ...       "num_attention_heads": "n_heads",         "num_key_value_heads": "n_kv_heads",         "rms_norm_eps": "norm_eps...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `old_key`

Occurrences: 5

Context: ...)      return new_config   def map_old_key_to_new(old_key):     """Map of a key of the original state dict ...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `original_audio_config`

Occurrences: 5

Context: ...dict, max_position_embeddings: int = 131072):     original_audio_config = original_config.pop("multimodal")     original_...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `original_config`

Occurrences: 5

Context: ...inear_2.weight", } # fmt: on   def convert_config(original_config: dict, max_position_embeddings: int = 131072):   ...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `original_state_dict`

Occurrences: 2

Context: ... dim2)     return tensor   def convert_state_dict(original_state_dict, config):     """Convert a state dict file, when ...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `original_text_config`

Occurrences: 5

Context: ..._config["whisper_model_args"]["encoder_args"]     original_text_config = original_config      # Text config     text_key...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `out_proj`

Occurrences: 1

Context: ...(weight|bias)": r"audio_tower.layers.\1.self_attn.out_proj.\2",     r"mm_whisper_embeddings.whisper_encoder\...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `output_dir`

Occurrences: 9

Context: ...ath_or_repo,     model_name,     config_name,     output_dir,     safe_serialization=True, ):     print("Conve...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...ig._from_model_config     model.generation_config.pad_token_id = 11      print("Saving the model.")     model.sa...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...ave using `safetensors`."     )     args = parser.parse_args()      write_model(         args.input_path_or_re...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `permute_for_rope`

Occurrences: 3

Context: ... could not be mapped (check the mapping).")   def permute_for_rope(tensor, n_heads, dim1, dim2):     """Permute the ...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `post_attention_layernorm`

Occurrences: 1

Context: ...                 r"language_model.model.layers.\1.post_attention_layernorm.weight",     r"^layers.(\d+).attention.w(q|k|v|o)...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `projector_hidden_act`

Occurrences: 1

Context: ...config_kwargs,         audio_token_id=24,         projector_hidden_act="gelu",     )      return new_config   def map_ol...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ... if "audio_tower" not in new_key:             if "q_proj" in new_key:                 tensor = tensor.view...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `query_dim`

Occurrences: 3

Context: ...ey_value_dim = head_dim * num_key_value_heads     query_dim = head_dim * num_attention_heads      for old_key...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `rms_norm_eps`

Occurrences: 1

Context: ...    "num_key_value_heads": "n_kv_heads",         "rms_norm_eps": "norm_eps",     }     similar_text_keys_to_keep...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       "head_dim",         "vocab_size",         "rope_theta",     ]     new_text_config_kwargs = {k: original...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `safe_serialization`

Occurrences: 6

Context: ... model_name,     config_name,     output_dir,     safe_serialization=True, ):     print("Converting the model.")     o...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `safetensors.torch`

Occurrences: 1

Context: ...mport json import os import re  import torch from safetensors.torch import load_file  from transformers import (     ...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...id = 11      print("Saving the model.")     model.save_pretrained(output_dir, safe_serialization=safe_serialization...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `self_attn`

Occurrences: 3

Context: ...                 r"language_model.model.layers.\1.self_attn.\2_proj.weight",     r"^layers.(\d+).feed_forward...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 1

Context: ...ion_norm\.(weight|bias)": r"audio_tower.layers.\1.self_attn_layer_norm.\2",      r"mm_whisper_embeddings.whisper_encoder...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `similar_audio_keys_to_keep`

Occurrences: 2

Context: ...      "num_key_value_heads": "n_heads",     }     similar_audio_keys_to_keep = [         "head_dim",         "vocab_size",    ...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `similar_text_keys_to_keep`

Occurrences: 2

Context: ...s",         "rms_norm_eps": "norm_eps",     }     similar_text_keys_to_keep = [         "head_dim",         "vocab_size",    ...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `sinusoids`

Occurrences: 2

Context: ...ansformers.models.whisper.modeling_whisper import sinusoids from transformers.utils.hub import cached_file   ...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `sliding_window`

Occurrences: 5

Context: ...ding on `params.json`     new_text_config_kwargs["sliding_window"] = original_text_config.get("sliding_window", No...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `state_dict`

Occurrences: 3

Context: ...ters from the checkpoint at {model_path}...")     state_dict = load_file(model_path)     print("Converting mod...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...argument(         "--safe_serialization", action="store_true", default=True, help="Whether or not to save usin...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `text_config`

Occurrences: 2

Context: ...    audio_config=new_audio_config_kwargs,         text_config=new_text_config_kwargs,         audio_token_id=24...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `text_key_mapping`

Occurrences: 2

Context: ...t_config = original_config      # Text config     text_key_mapping = {         "hidden_size": "dim",         "num_hi...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `tok_embeddings`

Occurrences: 2

Context: ...      r"language_model.model.norm.weight",     r"^tok_embeddings.weight":                                         ...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `torch`

Occurrences: 6

Context: ...import gc import json import os import re  import torch from safetensors.torch import load_file  from tra...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...rch from safetensors.torch import load_file  from transformers import (     MistralCommonTokenizer,     VoxtralC...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `transformers.models.whisper.modeling_whisper`

Occurrences: 1

Context: ...ralProcessor,     WhisperFeatureExtractor, ) from transformers.models.whisper.modeling_whisper import sinusoids from transformers.utils.hub impo...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `transformers.utils.hub`

Occurrences: 1

Context: ...ls.whisper.modeling_whisper import sinusoids from transformers.utils.hub import cached_file   # fmt: off STATE_DICT_MAPPIN...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ...             r"language_model.model.layers.\1.mlp.up_proj.weight",      r"mm_whisper_embeddings.tok_embeddi...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...ds, key_value_dim, hidden_size)             elif "v_proj" in new_key:                 tensor = tensor.view...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...ext_keys_to_keep = [         "head_dim",         "vocab_size",         "rope_theta",     ]     new_text_config...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `whisper_encoder`

Occurrences: 9

Context: ...   # audio model keys     r"mm_whisper_embeddings.whisper_encoder\.conv_layers\.0\.(weight|bias)": r"audio_tower.co...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `whisper_model_args`

Occurrences: 1

Context: ...   original_audio_config = original_audio_config["whisper_model_args"]["encoder_args"]     original_text_config = orig...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `write_model`

Occurrences: 2

Context: ..._dict[new_key] = tensor     return new_dict   def write_model(     input_path_or_repo,     model_name,     conf...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

### `write_processor`

Occurrences: 2

Context: ...)     print("Model reloaded successfully.")   def write_processor(input_path_or_repo: str, feature_extractor_path_o...

[View in documentation](convert_voxtral_weights_to_hf.py_docs.md)

