# Keywords: convert_mllama_weights_to_hf.py

**File**: `src/transformers/models/mllama/convert_mllama_weights_to_hf.py`
**Keywords extracted**: 233

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...ned(save_dir)   def main():     parser = argparse.ArgumentParser()     parser.add_argument(         "--input_dir",...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `GenerationConfig`

Occurrences: 2

Context: ...n.functional as F  from transformers import (     GenerationConfig,     MllamaConfig,     MllamaForConditionalGenera...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `MllamaConfig`

Occurrences: 2

Context: ...m transformers import (     GenerationConfig,     MllamaConfig,     MllamaForConditionalGeneration,     MllamaIm...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `MllamaConverter`

Occurrences: 2

Context: ...ration_config.save_pretrained(model_path)   class MllamaConverter(TikTokenConverter):     def __init__(         sel...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `MllamaForConditionalGeneration`

Occurrences: 4

Context: ...ort (     GenerationConfig,     MllamaConfig,     MllamaForConditionalGeneration,     MllamaImageProcessor,     PreTrainedTokenize...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `MllamaImageProcessor`

Occurrences: 2

Context: ...maConfig,     MllamaForConditionalGeneration,     MllamaImageProcessor,     PreTrainedTokenizerFast, ) from transformers...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `MllamaTextConfig`

Occurrences: 2

Context: ...formers.models.mllama.configuration_mllama import MllamaTextConfig, MllamaVisionConfig from transformers.models.mlla...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `MllamaVisionConfig`

Occurrences: 2

Context: ...ama.configuration_mllama import MllamaTextConfig, MllamaVisionConfig from transformers.models.mllama.image_processing_...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...ort json import math import os from typing import Optional  import regex as re import torch import torch.nn....

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 2

Context: ...ditionalGeneration,     MllamaImageProcessor,     PreTrainedTokenizerFast, ) from transformers.convert_slow_tokenizer impor...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `TikTokenConverter`

Occurrences: 2

Context: ...) from transformers.convert_slow_tokenizer import TikTokenConverter from transformers.models.mllama.configuration_mll...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...class MllamaConverter(TikTokenConverter):     def __init__(         self,         vocab_file,         specia...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `add_argument`

Occurrences: 6

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--input_dir",         default="Llama-3....

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...t_id|>' }}"         "{% endfor %}"         "{% if add_generation_prompt %}"         "{{ '<|start_header_id|>assistant<|en...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `additional_special_tokens`

Occurrences: 1

Context: ..._init__(vocab_file, pattern=pattern)         self.additional_special_tokens = special_tokens         tokenizer = self.convert...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...new_num_patches),         mode="bicubic",         align_corners=False,     )     positional_embedding = positiona...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `all_keys`

Occurrences: 3

Context: ...)         ]      print("Converting model...")     all_keys = list(loaded[0].keys())     new_keys = convert_o...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ions and # limitations under the License.  import argparse import gc import json import math import os from ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `aspect_ratio_id`

Occurrences: 2

Context: ...h) in enumerate(supported_aspect_ratios):         aspect_ratio_id = i + 1  # we keep 0 index for padding         cu...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...zer,             model_input_names=["input_ids", "attention_mask"],             model_max_length=model_max_length,...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `attention_norm`

Occurrences: 2

Context: ...m",     r"text_model.cross_attention_layers.(\d+).attention_norm.weight":                           r"language_mod...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `begin_of_text`

Occurrences: 2

Context: ...al_tokens = 256     special_tokens = [         "<|begin_of_text|>",         "<|end_of_text|>",         "<|reserve...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `bos_token`

Occurrences: 2

Context: ..."         "{% if loop.index0 == 0 %}"         "{{ bos_token }}"         "{% endif %}"         "{{ '<|start_he...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `bos_token_id`

Occurrences: 5

Context: ...s) if k not in cross_attention_layers_shift]      bos_token_id = 128000     eos_token_id = [128001, 128008, 1280...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `c_fc`

Occurrences: 1

Context: ...obal_transformer|transformer).resblocks.(\d+).mlp.c_fc":   r"vision_model.\1.layers.\2.mlp.fc1",     r"v...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `c_proj`

Occurrences: 1

Context: ...obal_transformer|transformer).resblocks.(\d+).mlp.c_proj": r"vision_model.\1.layers.\2.mlp.fc2",     r"vis...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `chat_template`

Occurrences: 10

Context: ...tern: str,         model_max_length: int,         chat_template: Optional[str] = None,         **kwargs,     ):  ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `chat_template_path`

Occurrences: 2

Context: ...         print("Saving chat template...")         chat_template_path = os.path.join(save_dir, "chat_template.json")   ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `cls_embedding`

Occurrences: 2

Context: ...odel on higher resolution     images.     """     cls_embedding, positional_embedding = embeddings[:1], embedding...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `compute_intermediate_size`

Occurrences: 2

Context: ...oncat_dim_1):         return 1     return 0   def compute_intermediate_size(hidden_dim, multiple_of=1024, ffn_dim_multiplier=...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `concat_dim`

Occurrences: 5

Context: ...current_parameter = current_parameter[0]          concat_dim = get_concat_dim(new_key)          # Post-process...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `config`

Occurrences: 13

Context: ...---------------------     # Text model params and config     # -------------------------------------------...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `config_path`

Occurrences: 3

Context: ...mplate}, f, indent=2)   def write_image_processor(config_path: str, save_dir: str):     with open(config_path, ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `configuration_mllama`

Occurrences: 1

Context: ...TikTokenConverter from transformers.models.mllama.configuration_mllama import MllamaTextConfig, MllamaVisionConfig from ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `consolidated_xx`

Occurrences: 1

Context: ...el. Does not have to be the same as the number of consolidated_xx.pth",     )     parser.add_argument(         "--i...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `convert_old_keys_to_new_keys`

Occurrences: 2

Context: ...del.", } # fmt: on  CONTEXT_LENGTH = 131072   def convert_old_keys_to_new_keys(state_dict_keys: Optional[dict] = None):     """ ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `convert_slow_tokenizer`

Occurrences: 1

Context: ...     PreTrainedTokenizerFast, ) from transformers.convert_slow_tokenizer import TikTokenConverter from transformers.models...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `cross_attention`

Occurrences: 2

Context: ...g index shift to preserve the order.         if ("cross_attention" in key or "text_model.layers" in key) and "langu...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `cross_attention_frequency`

Occurrences: 3

Context: ...cross-attention layers: 20 for 90B, 8 for 11B     cross_attention_frequency = math.ceil(text_num_layers / cross_attention_num...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `cross_attention_layers`

Occurrences: 11

Context: ...r, the layer needs to be updated     r"text_model.cross_attention_layers.(\d+).gate_attn":                                ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `cross_attention_layers_shift`

Occurrences: 4

Context: ... text_num_layers + cross_attention_num_layers     cross_attention_layers_shift = list(         range(cross_attention_frequency -...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `cross_attention_num_layers`

Occurrences: 3

Context: ..."]     text_rope_theta = params["rope_theta"]     cross_attention_num_layers = params["vision_num_cross_attention_layers"]    ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `cross_attn`

Occurrences: 5

Context: ...                 r"language_model.model.layers.\1.cross_attn.\2_proj",     r"text_model.cross_attention_layers...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `cross_attn_attn_gate`

Occurrences: 1

Context: ...                 r"language_model.model.layers.\1.cross_attn_attn_gate",     r"text_model.cross_attention_layers.(\d+).g...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `cross_attn_mlp_gate`

Occurrences: 1

Context: ...                 r"language_model.model.layers.\1.cross_attn_mlp_gate",     # special key, wqkv needs to be split after...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `current_embedding`

Occurrences: 2

Context: ...id = i + 1  # we keep 0 index for padding         current_embedding = embedding[:height, :width].reshape(height * wid...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `current_parameter`

Occurrences: 29

Context: ...ft[int(_match.groups()[0])]}.", new_key)          current_parameter = [chunk.pop(key).contiguous().clone() for chunk ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...from_pretrained(model_path, dtype=torch.bfloat16, device_map="auto")     print("Model reloaded successfully.")...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `do_normalize`

Occurrences: 1

Context: ...ale=True,         rescale_factor=1 / 255,         do_normalize=True,         image_mean=[0.48145466, 0.4578275, ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `do_pad`

Occurrences: 1

Context: ...std=[0.26862954, 0.26130258, 0.27577711],         do_pad=True,         max_image_tiles=max_image_tiles,   ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `do_rescale`

Occurrences: 1

Context: ..."height": tile_size, "width": tile_size},         do_rescale=True,         rescale_factor=1 / 255,         do_...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ...  image_processor = MllamaImageProcessor(         do_resize=True,         size={"height": tile_size, "width":...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...generation_config = GenerationConfig(             do_sample=True,             temperature=0.6,             to...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `down_proj`

Occurrences: 3

Context: ...             r"language_model.model.layers.\1.mlp.down_proj.weight",     r"text_model.cross_attention_layers....

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `embed_tokens`

Occurrences: 4

Context: ...                           r"language_model.model.embed_tokens",     r"text_model.learnable_embedding":         ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `end_header_id`

Occurrences: 3

Context: ..._id|>",         "<|start_header_id|>",         "<|end_header_id|>",         "<|eom_id|>",  # end of message      ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `end_of_text`

Occurrences: 2

Context: ...okens = [         "<|begin_of_text|>",         "<|end_of_text|>",         "<|reserved_special_token_0|>",      ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `eom_id`

Occurrences: 1

Context: ...er_id|>",         "<|end_header_id|>",         "<|eom_id|>",  # end of message         "<|eot_id|>",  # en...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...e,         bos_token="<|begin_of_text|>",         eos_token="<|end_of_text|>" if not instruct else "<|eot_id|...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `eos_token_id`

Occurrences: 5

Context: ...tion_layers_shift]      bos_token_id = 128000     eos_token_id = [128001, 128008, 128009] if instruct else 12800...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `eot_id`

Occurrences: 3

Context: ...       "<|eom_id|>",  # end of message         "<|eot_id|>",  # end of turn         "<|python_tag|>",     ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...   instruct=False, ):     os.makedirs(model_path, exist_ok=True)      with open(os.path.join(input_base_path...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `feed_forward`

Occurrences: 6

Context: ...t",     r"text_model.cross_attention_layers.(\d+).feed_forward.w1.weight":                          r"language_m...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `ffn_dim_multiplier`

Occurrences: 2

Context: ...e_intermediate_size(hidden_dim, multiple_of=1024, ffn_dim_multiplier=1.3):     hidden_dim = 4 * int(2 * hidden_dim / 3...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `ffn_norm`

Occurrences: 2

Context: ...t",     r"text_model.cross_attention_layers.(\d+).ffn_norm.weight":                                 r"langua...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `finetune_right_pad_id`

Occurrences: 2

Context: ...       "<|reserved_special_token_1|>",         "<|finetune_right_pad_id|>",         "<|step_id|>",         "<|start_heade...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...d correctly.")     MllamaForConditionalGeneration.from_pretrained(model_path, dtype=torch.bfloat16, device_map="aut...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `gate_attn`

Occurrences: 2

Context: ...ted     r"text_model.cross_attention_layers.(\d+).gate_attn":                                       r"languag...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `gate_ffn`

Occurrences: 1

Context: ...ision_encoder.global_transformer.resblocks.(\d+).(gate_ffn|gate_attn)":     r"vision_model.global_transforme...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `gate_ffwd`

Occurrences: 1

Context: ...e",     r"text_model.cross_attention_layers.(\d+).gate_ffwd":                                       r"languag...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...             r"language_model.model.layers.\1.mlp.gate_proj.weight",     r"text_model.cross_attention_layers....

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `gated_positional_embedding`

Occurrences: 6

Context: ...                                   r'vision_model.gated_positional_embedding.embedding',     r'vision_model.vision_encoder.gat...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `gated_positional_embedding_gate`

Occurrences: 1

Context: ...edding.weight',     r'vision_model.vision_encoder.gated_positional_embedding_gate':                             r'vision_model.gate...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `generation_config`

Occurrences: 2

Context: ...     print("Saving generation config...")         generation_config = GenerationConfig(             do_sample=True,  ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `get_all_supported_aspect_ratios`

Occurrences: 3

Context: ...mers.models.mllama.image_processing_mllama import get_all_supported_aspect_ratios   # fmt: off # If a weight needs to be split in t...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `get_concat_dim`

Occurrences: 2

Context: ...arch(pattern, key) for pattern in patterns)   def get_concat_dim(key):     """     Return the dimension to concate...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `global_transformer`

Occurrences: 15

Context: ...l_projector.",     r"vision_model.vision_encoder.(global_transformer|transformer).resblocks.(\d+).attn.wq":    r"visio...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `hidden_dim`

Occurrences: 8

Context: ...rn 1     return 0   def compute_intermediate_size(hidden_dim, multiple_of=1024, ffn_dim_multiplier=1.3):     h...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...     max_num_tiles, *shapes = embedding.shape     hidden_size = shapes[-1]     supported_aspect_ratios = get_al...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `high_freq_factor`

Occurrences: 1

Context: ...r": 8.0,         "low_freq_factor": 1.0,         "high_freq_factor": 4.0,         "original_max_position_embeddings"...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...actor=1 / 255,         do_normalize=True,         image_mean=[0.48145466, 0.4578275, 0.40821073],         imag...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `image_processing_mllama`

Occurrences: 1

Context: ...llamaVisionConfig from transformers.models.mllama.image_processing_mllama import get_all_supported_aspect_ratios   # fmt: o...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...mage_tiles = params["vision_max_num_chunks"]      image_processor = MllamaImageProcessor(         do_resize=True,  ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...dices=vision_intermediate_layers_indices,         image_size=vision_tile_size,         max_num_tiles=vision_ma...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...mean=[0.48145466, 0.4578275, 0.40821073],         image_std=[0.26862954, 0.26130258, 0.27577711],         do_...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `input_base_path`

Occurrences: 8

Context: ...embeddings   def write_model(     model_path,     input_base_path,     num_shards,     safe_serialization=True,    ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `input_dir`

Occurrences: 4

Context: ...umentParser()     parser.add_argument(         "--input_dir",         default="Llama-3.2-11B-Vision/original"...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...object=tokenizer,             model_input_names=["input_ids", "attention_mask"],             model_max_length...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `input_layernorm`

Occurrences: 3

Context: ...                 r"language_model.model.layers.\1.input_layernorm.weight",     r"text_model.cross_attention_layers....

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `input_tensor`

Occurrences: 8

Context: ...)))     return output_dict   def permute_for_rope(input_tensor, n_heads, dim1, dim2):     """     When you go fr...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `intermediate_layers_indices`

Occurrences: 1

Context: ...m_global_layers=vision_num_layers_global,         intermediate_layers_indices=vision_intermediate_layers_indices,         image...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...tion_layers=cross_attention_layers_shift,         intermediate_size=text_intermediate_size,         max_position_embe...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `interpolate_positional_embedding`

Occurrences: 3

Context: ... - 1) // multiple_of)     return hidden_dim   def interpolate_positional_embedding(     embeddings: torch.Tensor, vision_tile_size: ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `is_param_different_across_shards`

Occurrences: 2

Context: ...latten(1)     return precomputed_embeddings   def is_param_different_across_shards(key):     """     Return `True` if the parameter ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `json`

Occurrences: 7

Context: ...er the License.  import argparse import gc import json import math import os from typing import Optional...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...ttn.wk":    r"vision_model.\1.layers.\2.self_attn.k_proj",     r"vision_model.vision_encoder.(global_trans...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `language_model`

Occurrences: 35

Context: ...text_model.layers.(\d+).attention.wqkv.weight": r"language_model.model.layers.\1.self_attn.q|k|v|_proj.weight" ORI...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `layer_norm_weight`

Occurrences: 1

Context: ...t_model.cross_attention_layers.(\d+).attention.wk.layer_norm_weight":                  r"language_model.model.layers....

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `learnable_embedding`

Occurrences: 4

Context: ...guage_model.model.embed_tokens",     r"text_model.learnable_embedding":                                                ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ...                                 r"language_model.lm_head.weight",     r"text_model.tok_embeddings":       ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ... MllamaForConditionalGeneration(config)     model.load_state_dict(state_dict, strict=True, assign=True)     print("...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `low_freq_factor`

Occurrences: 1

Context: ..._type": "llama3",         "factor": 8.0,         "low_freq_factor": 1.0,         "high_freq_factor": 4.0,         "...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `map_location`

Occurrences: 2

Context: ...olidated.pth")         loaded = [torch.load(path, map_location="cpu", mmap=True, weights_only=True)]     else:  ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `math`

Occurrences: 2

Context: ...se.  import argparse import gc import json import math import os from typing import Optional  import reg...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `max_aspect_ratio_id`

Occurrences: 2

Context: ...et_all_supported_aspect_ratios(max_num_tiles)     max_aspect_ratio_id = len(supported_aspect_ratios)  # we keep 0 index...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `max_image_tiles`

Occurrences: 3

Context: ...      tile_size = params["vision_chunk_size"]     max_image_tiles = params["vision_max_num_chunks"]      image_proc...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `max_num_tiles`

Occurrences: 4

Context: ...raining with different aspect ratios.     """     max_num_tiles, *shapes = embedding.shape     hidden_size = shap...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `max_position_embeddings`

Occurrences: 3

Context: ...riginal_max_position_embeddings": 8192,     }     max_position_embeddings = CONTEXT_LENGTH      # compute additional params...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...          tokenizer_object=tokenizer,             model_input_names=["input_ids", "attention_mask"],             mode...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `model_max_length`

Occurrences: 6

Context: ..._tokens: list[str],         pattern: str,         model_max_length: int,         chat_template: Optional[str] = None...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `model_path`

Occurrences: 7

Context: ...m=0)     return embeddings   def write_model(     model_path,     input_base_path,     num_shards,     safe_se...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `multi_modal_projector`

Occurrences: 2

Context: ...                                                r"multi_modal_projector.",     r"vision_model.vision_encoder.(global_tran...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `multiple_of`

Occurrences: 6

Context: ...urn 0   def compute_intermediate_size(hidden_dim, multiple_of=1024, ffn_dim_multiplier=1.3):     hidden_dim = 4...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `n_heads`

Occurrences: 4

Context: ... output_dict   def permute_for_rope(input_tensor, n_heads, dim1, dim2):     """     When you go from the co...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `n_kv_heads`

Occurrences: 2

Context: ...ple_of=params["multiple_of"])      if params.get("n_kv_heads", None) is not None:         text_num_key_value_h...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `n_layers`

Occurrences: 1

Context: ...arams["vocab_size"]     text_num_layers = params["n_layers"]     text_dim = params["dim"]     text_num_heads...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `new_key`

Occurrences: 27

Context: ... state_dict = {}     for key in all_keys:         new_key = new_keys[key]          # In the original model,...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `new_keys`

Occurrences: 2

Context: ...el...")     all_keys = list(loaded[0].keys())     new_keys = convert_old_keys_to_new_keys(all_keys)      sta...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `new_num_patches`

Occurrences: 4

Context: ..._patches = int(round(total_num_patches**0.5))     new_num_patches = vision_tile_size // vision_patch_size      # Ch...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `new_text`

Occurrences: 6

Context: ...    old_text = "\n".join(state_dict_keys)         new_text = old_text         for pattern, replacement in OR...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `norm_eps`

Occurrences: 1

Context: ...params["n_heads"]     text_rms_norm_eps = params["norm_eps"]     text_rope_theta = params["rope_theta"]     ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ...8004      text_config = MllamaTextConfig(         num_attention_heads=text_num_heads,         vocab_size=text_vocab_siz...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...im,         patch_size=vision_patch_size,         num_channels=vision_num_channels,         intermediate_size=vi...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `num_global_layers`

Occurrences: 1

Context: ...    num_attention_heads=vision_num_heads,         num_global_layers=vision_num_layers_global,         intermediate_la...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ..._eps,         rope_theta=text_rope_theta,         num_hidden_layers=text_num_total_layers,         cross_attention_la...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `num_patches`

Occurrences: 7

Context: ...ng     # tile embedding does not have patches     num_patches = 1 if len(shapes) == 2 else shapes[1]     precom...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `num_reserved_special_tokens`

Occurrences: 2

Context: ...*[\r\n]+|\s+(?!\S)|\s+"      # Special tokens     num_reserved_special_tokens = 256     special_tokens = [         "<|begin_of_...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `num_shards`

Occurrences: 9

Context: ...e_model(     model_path,     input_base_path,     num_shards,     safe_serialization=True,     instruct=False,...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `o_proj`

Occurrences: 4

Context: ...ttn.wo":    r"vision_model.\1.layers.\2.self_attn.o_proj",     r"vision_model.vision_encoder.(global_trans...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `old_text`

Occurrences: 3

Context: ... = {}     if state_dict_keys is not None:         old_text = "\n".join(state_dict_keys)         new_text = o...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `original`

Occurrences: 5

Context: ...oss_attention_layers"]      # some constants from original code     rope_parameters = {         "rope_type":...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `original_max_position_embeddings`

Occurrences: 1

Context: ...": 1.0,         "high_freq_factor": 4.0,         "original_max_position_embeddings": 8192,     }     max_position_embeddings = CONTE...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `output_dict`

Occurrences: 3

Context: ...ly rename using     the key mappings.     """     output_dict = {}     if state_dict_keys is not None:         ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `output_dir`

Occurrences: 4

Context: ...lders",     )     parser.add_argument(         "--output_dir",         default="Llama-3.2-11B-Vision",        ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...ext|>" if not instruct else "<|eot_id|>",         pad_token="<|finetune_right_pad_id|>",     )     tokenizer ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `pad_token_id`

Occurrences: 5

Context: ...8001, 128008, 128009] if instruct else 128001     pad_token_id = 128004      text_config = MllamaTextConfig(    ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `param_dim`

Occurrences: 3

Context: ..._shard = text_num_heads_per_shard                 param_dim = text_dim             else:                 para...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `param_num_head_per_shard`

Occurrences: 3

Context: ... param_num_heads = text_num_heads                 param_num_head_per_shard = text_num_heads_per_shard                 param_...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `param_num_heads`

Occurrences: 4

Context: ...          if "q_proj" in new_key:                 param_num_heads = text_num_heads                 param_num_head_p...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...el is an instruct model",     )     args = parser.parse_args()     write_model(         model_path=args.output...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `patch_embedding`

Occurrences: 3

Context: ...                                   r"vision_model.patch_embedding",     r'vision_model.vision_projection.':        ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...onConfig(         hidden_size=vision_dim,         patch_size=vision_patch_size,         num_channels=vision_nu...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `permute_for_rope`

Occurrences: 2

Context: ...w_text.split("\n")))     return output_dict   def permute_for_rope(input_tensor, n_heads, dim1, dim2):     """     W...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `positional_embedding`

Occurrences: 12

Context: ...yernorm_\1.\2',     r'vision_model.vision_encoder.positional_embedding\b':                                      r'vision...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `post_attention_layernorm`

Occurrences: 4

Context: ...                 r"language_model.model.layers.\1.post_attention_layernorm.weight",     r"text_model.cross_attention_layers....

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `post_tile_pos_embed`

Occurrences: 2

Context: ...edding.weight",     r"vision_model.vision_encoder.post_tile_pos_embed.embedding":                               r"visio...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `post_tile_positional_embedding`

Occurrences: 2

Context: ...ng":                               r"vision_model.post_tile_positional_embedding.embedding.weight",     r"vision_model.vision_enco...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `pre_compute_positional_embedding`

Occurrences: 3

Context: ...reshape(dim1, dim2)     return input_tensor   def pre_compute_positional_embedding(embedding):     """     Instead of iterating of t...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `pre_tile_pos_embed`

Occurrences: 2

Context: ...mbedding.gate',     r"vision_model.vision_encoder.pre_tile_pos_embed.embedding":                                r"visi...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `pre_tile_positional_embedding`

Occurrences: 2

Context: ...g":                                r"vision_model.pre_tile_positional_embedding.embedding.weight",     r"vision_model.vision_enco...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `precomputed_embeddings`

Occurrences: 5

Context: ...atches = 1 if len(shapes) == 2 else shapes[1]     precomputed_embeddings = torch.zeros(         max_aspect_ratio_id + 1,  ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `python_tag`

Occurrences: 1

Context: ...e         "<|eot_id|>",  # end of turn         "<|python_tag|>",     ]     special_tokens += [         f"<|res...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ttn.wq":    r"vision_model.\1.layers.\2.self_attn.q_proj",     r"vision_model.vision_encoder.(global_trans...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `regex`

Occurrences: 1

Context: ...ath import os from typing import Optional  import regex as re import torch import torch.nn.functional as ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `rescale_factor`

Occurrences: 1

Context: ...th": tile_size},         do_rescale=True,         rescale_factor=1 / 255,         do_normalize=True,         image...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `reserved_special_token_`

Occurrences: 1

Context: ...tag|>",     ]     special_tokens += [         f"<|reserved_special_token_{i + 2}|>" for i in range(num_reserved_special_tok...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `rms_norm_eps`

Occurrences: 1

Context: ...vocab_size,         hidden_size=text_dim,         rms_norm_eps=text_rms_norm_eps,         rope_theta=text_rope_t...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `rope_parameters`

Occurrences: 3

Context: ...rs"]      # some constants from original code     rope_parameters = {         "rope_type": "llama3",         "facto...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `rope_theta`

Occurrences: 2

Context: ... params["norm_eps"]     text_rope_theta = params["rope_theta"]     cross_attention_num_layers = params["vision...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `rope_type`

Occurrences: 1

Context: ...om original code     rope_parameters = {         "rope_type": "llama3",         "factor": 8.0,         "low_f...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `safe_serialization`

Occurrences: 6

Context: ...el_path,     input_base_path,     num_shards,     safe_serialization=True,     instruct=False, ):     os.makedirs(mode...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `save_dir`

Occurrences: 7

Context: ...     )   def write_tokenizer(tokenizer_path: str, save_dir: str, instruct: bool = False):     model_max_leng...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 5

Context: ...s = ["MllamaForConditionalGeneration"]     config.save_pretrained(model_path)     print("Model config saved success...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `self_attention_layers_shift`

Occurrences: 2

Context: ..._layers, cross_attention_frequency + 1)     )     self_attention_layers_shift = [k for k in range(text_num_total_layers) if k n...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `self_attn`

Occurrences: 10

Context: ...on.wqkv.weight": r"language_model.model.layers.\1.self_attn.q|k|v|_proj.weight" ORIGINAL_TO_CONVERTED_KEY_MAP...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `special_tokens`

Occurrences: 9

Context: ...init__(         self,         vocab_file,         special_tokens: list[str],         pattern: str,         model_m...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `start_header_id`

Occurrences: 3

Context: ...ight_pad_id|>",         "<|step_id|>",         "<|start_header_id|>",         "<|end_header_id|>",         "<|eom_i...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `state_dict`

Occurrences: 14

Context: ...eys = convert_old_keys_to_new_keys(all_keys)      state_dict = {}     for key in all_keys:         new_key = n...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `state_dict_keys`

Occurrences: 3

Context: ...ENGTH = 131072   def convert_old_keys_to_new_keys(state_dict_keys: Optional[dict] = None):     """     This functio...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `step_id`

Occurrences: 1

Context: ...,         "<|finetune_right_pad_id|>",         "<|step_id|>",         "<|start_header_id|>",         "<|end...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...d_argument(         "--instruct",         action="store_true",         help="Whether the model is an instruct ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `supported_aspect_ratios`

Occurrences: 4

Context: ... embedding.shape     hidden_size = shapes[-1]     supported_aspect_ratios = get_all_supported_aspect_ratios(max_num_tiles) ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `text_config`

Occurrences: 3

Context: ...struct else 128001     pad_token_id = 128004      text_config = MllamaTextConfig(         num_attention_heads=t...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `text_dim`

Occurrences: 9

Context: ...ze"]     text_num_layers = params["n_layers"]     text_dim = params["dim"]     text_num_heads = params["n_he...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `text_dim_per_head`

Occurrences: 4

Context: ...eads_per_shard = text_num_heads // num_shards     text_dim_per_head = text_dim // text_num_heads     text_intermediat...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `text_intermediate_size`

Occurrences: 2

Context: ...ext_dim_per_head = text_dim // text_num_heads     text_intermediate_size = compute_intermediate_size(text_dim, multiple_of...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `text_key_value_dim`

Occurrences: 3

Context: ... = text_num_key_value_heads // num_shards         text_key_value_dim = text_dim_per_head * text_num_key_value_heads   ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `text_model`

Occurrences: 23

Context: ...two or more keys, use `|` to indicate it. ex: # r"text_model.layers.(\d+).attention.wqkv.weight": r"language_m...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `text_num_heads`

Occurrences: 6

Context: ...rams["n_layers"]     text_dim = params["dim"]     text_num_heads = params["n_heads"]     text_rms_norm_eps = param...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `text_num_heads_per_shard`

Occurrences: 3

Context: ...mpute additional params for weight conversion     text_num_heads_per_shard = text_num_heads // num_shards     text_dim_per_h...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `text_num_key_value_heads`

Occurrences: 5

Context: ...rams.get("n_kv_heads", None) is not None:         text_num_key_value_heads = params["n_kv_heads"]  # for GQA / MQA         t...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `text_num_key_value_heads_per_shard`

Occurrences: 3

Context: ...s = params["n_kv_heads"]  # for GQA / MQA         text_num_key_value_heads_per_shard = text_num_key_value_heads // num_shards         ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `text_num_layers`

Occurrences: 3

Context: ...ig     text_vocab_size = params["vocab_size"]     text_num_layers = params["n_layers"]     text_dim = params["dim"]...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `text_num_total_layers`

Occurrences: 4

Context: ...text_num_layers / cross_attention_num_layers)     text_num_total_layers = text_num_layers + cross_attention_num_layers   ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `text_rms_norm_eps`

Occurrences: 2

Context: ..."dim"]     text_num_heads = params["n_heads"]     text_rms_norm_eps = params["norm_eps"]     text_rope_theta = params...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `text_rope_theta`

Occurrences: 2

Context: ..."]     text_rms_norm_eps = params["norm_eps"]     text_rope_theta = params["rope_theta"]     cross_attention_num_la...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `text_vocab_size`

Occurrences: 2

Context: ...-------------------      # params from config     text_vocab_size = params["vocab_size"]     text_num_layers = para...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...en_id,         pad_token_id=pad_token_id,         tie_word_embeddings=False,  # Constant set to False         dtype=dty...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `tile_embedding`

Occurrences: 2

Context: ...        r'vision_model.gated_positional_embedding.tile_embedding.weight',     r'vision_model.vision_encoder.gated_...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `tile_positional_embedding`

Occurrences: 1

Context: ...ional_embedding(current_parameter)          elif "tile_positional_embedding.embedding" in new_key:             state_dict[new...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `tile_size`

Occurrences: 3

Context: ...th, "r") as f:         params = json.load(f)      tile_size = params["vision_chunk_size"]     max_image_tiles...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `tok_embeddings`

Occurrences: 1

Context: ..."language_model.lm_head.weight",     r"text_model.tok_embeddings":                                                ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `token_id`

Occurrences: 2

Context: ...   # original tokenizer has <|image|> with 128011 token_id,     # however, later in the code it is replaced ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `tokenizer_object`

Occurrences: 1

Context: ....tokenizer = PreTrainedTokenizerFast(             tokenizer_object=tokenizer,             model_input_names=["input_...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `tokenizer_path`

Occurrences: 3

Context: ...        **kwargs,         )   def write_tokenizer(tokenizer_path: str, save_dir: str, instruct: bool = False):    ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `top_p`

Occurrences: 1

Context: ...le=True,             temperature=0.6,             top_p=0.9,             bos_token_id=bos_token_id,      ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `torch`

Occurrences: 16

Context: ...typing import Optional  import regex as re import torch import torch.nn.functional as F  from transformer...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ... Optional  import regex as re import torch import torch.nn.functional as F  from transformers import (     GenerationCo...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `total_num_patches`

Occurrences: 2

Context: ...al_embedding = embeddings[:1], embeddings[1:]     total_num_patches, dim = positional_embedding.shape      # compute ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...mport torch import torch.nn.functional as F  from transformers import (     GenerationConfig,     MllamaConfig, ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `transformers.convert_slow_tokenizer`

Occurrences: 1

Context: ...ageProcessor,     PreTrainedTokenizerFast, ) from transformers.convert_slow_tokenizer import TikTokenConverter from transformers.models...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `transformers.models.mllama.configuration_mllama`

Occurrences: 1

Context: ...vert_slow_tokenizer import TikTokenConverter from transformers.models.mllama.configuration_mllama import MllamaTextConfig, MllamaVisionConfig from ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `transformers.models.mllama.image_processing_mllama`

Occurrences: 1

Context: ... import MllamaTextConfig, MllamaVisionConfig from transformers.models.mllama.image_processing_mllama import get_all_supported_aspect_ratios   # fmt: o...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `typing`

Occurrences: 1

Context: ... import gc import json import math import os from typing import Optional  import regex as re import torch ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ...             r"language_model.model.layers.\1.mlp.up_proj.weight",     r"text_model.cross_attention_layers....

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ttn.wv":    r"vision_model.\1.layers.\2.self_attn.v_proj",     r"vision_model.vision_encoder.(global_trans...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `vision_chunk_size`

Occurrences: 2

Context: ...params from config     vision_tile_size = params["vision_chunk_size"]     vision_max_num_tiles = params["vision_max_n...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `vision_config`

Occurrences: 3

Context: ...upported_aspect_ratios(vision_max_num_tiles)      vision_config = MllamaVisionConfig(         hidden_size=vision_...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `vision_dim`

Occurrences: 7

Context: ..._layers = 32     vision_num_layers_global = 8     vision_dim = 1280     vision_num_heads = 16     vision_inter...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `vision_dim_per_head`

Occurrences: 3

Context: ...mpute additional params for weight conversion     vision_dim_per_head = vision_dim // vision_num_heads     vision_num_h...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `vision_encoder`

Occurrences: 20

Context: ...,     # Vision encoder mapping     r"vision_model.vision_encoder.conv1._linear":                                  ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `vision_intermediate_layers_indices`

Occurrences: 2

Context: ...  vision_dim = 1280     vision_num_heads = 16     vision_intermediate_layers_indices = [3, 7, 15, 23, 30]      # compute additional pa...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `vision_intermediate_size`

Occurrences: 2

Context: ...ds_per_shard = vision_num_heads // num_shards     vision_intermediate_size = vision_dim * 4     vision_supported_aspect_rati...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `vision_max_num_chunks`

Occurrences: 2

Context: ...n_chunk_size"]     vision_max_num_tiles = params["vision_max_num_chunks"]      # some constants from original code     vi...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `vision_max_num_tiles`

Occurrences: 5

Context: ...ision_tile_size = params["vision_chunk_size"]     vision_max_num_tiles = params["vision_max_num_chunks"]      # some con...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `vision_model`

Occurrences: 49

Context: ...rnorm.weight",     # Vision encoder mapping     r"vision_model.vision_encoder.conv1._linear":                   ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `vision_num_channels`

Occurrences: 3

Context: ...from original code     vision_patch_size = 14     vision_num_channels = 3     vision_num_layers = 32     vision_num_lay...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `vision_num_cross_attention_layers`

Occurrences: 1

Context: ..._theta"]     cross_attention_num_layers = params["vision_num_cross_attention_layers"]      # some constants from original code     ro...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `vision_num_heads`

Occurrences: 5

Context: ...n_num_layers_global = 8     vision_dim = 1280     vision_num_heads = 16     vision_intermediate_layers_indices = [3,...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `vision_num_heads_per_shard`

Occurrences: 2

Context: ...dim_per_head = vision_dim // vision_num_heads     vision_num_heads_per_shard = vision_num_heads // num_shards     vision_inter...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `vision_num_layers`

Occurrences: 2

Context: ...n_patch_size = 14     vision_num_channels = 3     vision_num_layers = 32     vision_num_layers_global = 8     vision_...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `vision_num_layers_global`

Occurrences: 2

Context: ...n_num_channels = 3     vision_num_layers = 32     vision_num_layers_global = 8     vision_dim = 1280     vision_num_heads = ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `vision_patch_size`

Occurrences: 8

Context: ... embeddings: torch.Tensor, vision_tile_size: int, vision_patch_size: int ) -> torch.Tensor:     """     This method a...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `vision_projection`

Occurrences: 1

Context: ...vision_model.patch_embedding",     r'vision_model.vision_projection.':                                               ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `vision_supported_aspect_ratios`

Occurrences: 2

Context: ...    vision_intermediate_size = vision_dim * 4     vision_supported_aspect_ratios = get_all_supported_aspect_ratios(vision_max_num_...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `vision_tile_size`

Occurrences: 6

Context: ...sitional_embedding(     embeddings: torch.Tensor, vision_tile_size: int, vision_patch_size: int ) -> torch.Tensor:  ...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `vocab_file`

Occurrences: 3

Context: ...nverter):     def __init__(         self,         vocab_file,         special_tokens: list[str],         patte...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ... params from config     text_vocab_size = params["vocab_size"]     text_num_layers = params["n_layers"]     te...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `weights_only`

Occurrences: 2

Context: ... [torch.load(path, map_location="cpu", mmap=True, weights_only=True)]     else:         loaded = [             t...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `write_image_processor`

Occurrences: 2

Context: ...hat_template": chat_template}, f, indent=2)   def write_image_processor(config_path: str, save_dir: str):     with open(c...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `write_model`

Occurrences: 2

Context: ...al_embedding], dim=0)     return embeddings   def write_model(     model_path,     input_base_path,     num_sha...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

### `write_tokenizer`

Occurrences: 2

Context: ...max_length,             **kwargs,         )   def write_tokenizer(tokenizer_path: str, save_dir: str, instruct: boo...

[View in documentation](convert_mllama_weights_to_hf.py_docs.md)

