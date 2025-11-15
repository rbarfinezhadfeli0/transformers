# Keywords: convert_internvl_weights_to_hf.py

**File**: `src/transformers/models/internvl/convert_internvl_weights_to_hf.py`
**Keywords extracted**: 164

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...emp_dir=True)   def main():     parser = argparse.ArgumentParser()     parser.add_argument(         "--input_dir",...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `AutoModel`

Occurrences: 4

Context: ... import rearrange  from transformers import (     AutoModel,     AutoTokenizer,     GenerationConfig,     Got...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `AutoTokenizer`

Occurrences: 4

Context: ...ge  from transformers import (     AutoModel,     AutoTokenizer,     GenerationConfig,     GotOcr2ImageProcessorF...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `GenerationConfig`

Occurrences: 2

Context: ...rs import (     AutoModel,     AutoTokenizer,     GenerationConfig,     GotOcr2ImageProcessorFast,     InternVLConfi...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 HuggingFace Inc. team. All rights reserved. # Licensed under ...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `Literal`

Occurrences: 3

Context: ... import gc import os import re from typing import Literal, Optional  import torch from einops import rearra...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `LlamaConfig`

Occurrences: 2

Context: ...rnVLVideoProcessor,     InternVLVisionConfig,     LlamaConfig,     Qwen2Config, )   LM_TYPE_CORRESPONDENCE = { ...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `LlamaTokenizerFast`

Occurrences: 1

Context: ...# Obtained with:         # tokenizer_llama_fast = LlamaTokenizerFast.from_pretrained(         #     "OpenGVLab/InternV...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...lm_type = "qwen2"         else:             raise ValueError(                 f"Architecture '{lm_arch}' is no...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--input_dir",         default="OpenGVLa...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...{{'<|im_end|>\n'}}"     "{% endfor %}"     "{% if add_generation_prompt %}"         "{{'<|im_start|>assistant\n' }}"     ...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...del_max_length = CONTEXT_LENGTH         tokenizer.add_special_tokens(             {                 "additional_specia...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `added_tokens_decoder`

Occurrences: 1

Context: ...heme = "never"         # Then manually modifying `added_tokens_decoder` indices to match the original tokenizer         ...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `additional_special_tokens`

Occurrences: 1

Context: ...dd_special_tokens(             {                 "additional_special_tokens": [                     "<img>",                 ...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `all_keys`

Occurrences: 3

Context: ...t_base_path)     print("Converting model...")     all_keys = list(state_dict_old.keys())     new_keys = conv...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...sions and # limitations under the License. import argparse import gc import os import re from typing import ...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `attention_bias`

Occurrences: 3

Context: ..._norm     if "qkv_bias" in vision_config:         attention_bias = vision_config.pop("qkv_bias")         vision_co...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...ion_probs_dropout_prob" in vision_config:         attention_dropout = vision_config.pop("attention_probs_dropout_prob...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `attention_norm`

Occurrences: 1

Context: ...                            r"mlp.up_proj",     r"attention_norm":                              r"input_layernorm"...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 2

Context: ...ms() if k not in UNNECESSARY_CONFIG_KEYS}     if "attention_probs_dropout_prob" in vision_config:         attention_dropout = vi...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `auto_map`

Occurrences: 1

Context: ..."_name_or_path", "_attn_implementation_autoset", "auto_map", "use_bfloat16", "use_flash_attn", "bias", "laux...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `base_config`

Occurrences: 5

Context: ...   if path not in LM_TYPE_CORRESPONDENCE:         base_config = AutoModel.from_pretrained(path, trust_remote_co...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `capacity_factor`

Occurrences: 1

Context: ...ts", "num_routed_experts", "num_shared_experts", "capacity_factor", "eval_capacity_factor", "drop_path_rate"]  # fm...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `chat_template`

Occurrences: 5

Context: ...     r"model.multi_modal_projector.linear_2", }   chat_template = (     "{% for message in messages %}"         "...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `class_embedding`

Occurrences: 1

Context: ...                                  r"layer",     r"class_embedding":                             r"cls_token",     r...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `cls_token`

Occurrences: 1

Context: ...r"class_embedding":                             r"cls_token",     r"position_embedding":                     ...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `context_image_token`

Occurrences: 2

Context: ...    "end_image_token": "</img>",                 "context_image_token": "<IMG_CONTEXT>",                 "video_token":...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `convert_old_keys_to_new_keys`

Occurrences: 2

Context: ...PE_CORRESPONDENCE[path]      return lm_type   def convert_old_keys_to_new_keys(state_dict_keys: Optional[dict] = None, path: Opt...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...ConditionalGeneration.from_pretrained(model_path, device_map="auto", dtype=torch.bfloat16)     print("Model re...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `do_convert_rgb`

Occurrences: 1

Context: ...         image_std=[0.229, 0.224, 0.225],         do_convert_rgb=True,     )      image_processor.save_pretrained(...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `do_normalize`

Occurrences: 1

Context: ...ale=True,         rescale_factor=1 / 255,         do_normalize=True,         image_mean=[0.485, 0.456, 0.406],  ...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `do_rescale`

Occurrences: 1

Context: ...      size={"height": 448, "width": 448},         do_rescale=True,         rescale_factor=1 / 255,         do_...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ...ge_processor = GotOcr2ImageProcessorFast(         do_resize=True,         size={"height": 448, "width": 448},...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ...ed_forward.w2":                             r"mlp.down_proj",     r"feed_forward.w3":                        ...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `drop_path_rate`

Occurrences: 1

Context: ...rts", "capacity_factor", "eval_capacity_factor", "drop_path_rate"]  # fmt: skip  # fmt: off ORIGINAL_TO_CONVERTED_...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `einops`

Occurrences: 1

Context: ...yping import Literal, Optional  import torch from einops import rearrange  from transformers import (     ...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...r"tok_embeddings":                              r"embed_tokens",     r"attention.wo":                           ...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `end_image_token`

Occurrences: 2

Context: ...   "start_image_token": "<img>",                 "end_image_token": "</img>",                 "context_image_token"...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...tion config...")         # in the original model, eos_token is not the same in the text_config and the genera...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...lm_config["use_cache"] = True     # Force correct eos_token_id for InternVL3     if "InternVL3" in input_base_pa...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `eval_capacity_factor`

Occurrences: 1

Context: ...perts", "num_shared_experts", "capacity_factor", "eval_capacity_factor", "drop_path_rate"]  # fmt: skip  # fmt: off ORIG...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...     hub_dir=None, ):     os.makedirs(model_path, exist_ok=True)      config = get_internvl_config(input_bas...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `extra_special_tokens`

Occurrences: 2

Context: ...         return_token_type_ids=False,             extra_special_tokens={                 "start_image_token": "<img>",  ...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `feed_forward`

Occurrences: 3

Context: ...                       r"self_attn.o_proj",     r"feed_forward.w1":                             r"mlp.gate_proj"...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `ffn_norm`

Occurrences: 1

Context: ...                        r"input_layernorm",     r"ffn_norm":                                    r"post_atten...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 10

Context: ...E_CORRESPONDENCE:         base_config = AutoModel.from_pretrained(path, trust_remote_code=True).config          lm_...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `from_slow`

Occurrences: 1

Context: ...ernVL2_5-2B-MPO", pad_token="</s>", legacy=False, from_slow=True         # )         # tokenizer_llama_fast._...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...ed_forward.w1":                             r"mlp.gate_proj",     r"feed_forward.w2":                        ...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `generation_config`

Occurrences: 5

Context: ..._token is not the same in the text_config and the generation_config         # ("</s>" - 2 in the text_config and "<|i...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `get_internvl_config`

Occurrences: 2

Context: ...    ).eval()      return model.state_dict()   def get_internvl_config(input_base_path):     base_config = AutoModel.fro...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `get_lm_type`

Occurrences: 6

Context: ...ndif %}" ) # fmt: on  CONTEXT_LENGTH = 8192   def get_lm_type(path: str) -> Literal["qwen2", "llama"]:     """ ...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `head_dim`

Occurrences: 3

Context: ...onfig.text_config.num_key_value_heads             head_dim = config.text_config.head_dim             wqkv_we...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...=input_base_path)     lm_dim = config.text_config.hidden_size     dim = config.vision_config.hidden_size     st...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `hub_dir`

Occurrences: 16

Context: ...,     input_base_path,     push_to_hub=False,     hub_dir=None, ):     os.makedirs(model_path, exist_ok=Tru...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `im_end`

Occurrences: 2

Context: ...{% endfor %}"         "{% endif %}"         "{{'<|im_end|>\n'}}"     "{% endfor %}"     "{% if add_generat...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `im_start`

Occurrences: 2

Context: ...    "{% for message in messages %}"         "{{'<|im_start|>' + message['role'] + '\n'}}"         "{% if mes...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...actor=1 / 255,         do_normalize=True,         image_mean=[0.485, 0.456, 0.406],         image_std=[0.229, ...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `image_processor`

Occurrences: 6

Context: ...odel.push_to_hub(hub_dir, use_temp_dir=True)      image_processor = GotOcr2ImageProcessorFast.from_pretrained(model...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...        image_mean=[0.485, 0.456, 0.406],         image_std=[0.229, 0.224, 0.225],         do_convert_rgb=Tru...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `image_token_id`

Occurrences: 4

Context: ... get_lm_type(input_base_path) == "qwen2":         image_token_id = 151667         language_config_class = Qwen2Con...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `input_base_path`

Occurrences: 14

Context: ...return output_dict   def load_original_state_dict(input_base_path):     model = AutoModel.from_pretrained(         ...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `input_dir`

Occurrences: 3

Context: ...umentParser()     parser.add_argument(         "--input_dir",         default="OpenGVLab/InternVL3-1B",      ...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ...r"attention_norm":                              r"input_layernorm",     r"ffn_norm":                               ...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `intern_vl_hf_implem`

Occurrences: 1

Context: ...r = AutoTokenizer.from_pretrained(             "./intern_vl_hf_implem/tokenizer_internvl_llama_fast",             retur...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `k_proj`

Occurrences: 4

Context: ...key = new_key.replace("attention.qkv", "attention.k_proj")             state_dict[new_key_key] = state_dic...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `language_config_class`

Occurrences: 3

Context: ... "qwen2":         image_token_id = 151667         language_config_class = Qwen2Config     else:         image_token_id = ...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `language_model`

Occurrences: 8

Context: ...NAL_TO_CONVERTED_KEY_MAPPING_TEXT_LLAMA = {     r"language_model.model.":                       r"model.language_m...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `laux_allreduce`

Occurrences: 1

Context: ..._map", "use_bfloat16", "use_flash_attn", "bias", "laux_allreduce", "moe_coeff_ratio", "moe_intermediate_size", "mo...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `layer_norm`

Occurrences: 1

Context: ...                    r"model.multi_modal_projector.layer_norm",     r"mlp1.1":                                 ...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `layernorm_after`

Occurrences: 1

Context: ...r"norm2":                                       r"layernorm_after",  }  ORIGINAL_TO_CONVERTED_KEY_MAPPING_TEXT_LLAM...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `layernorm_before`

Occurrences: 1

Context: ...r"norm1":                                       r"layernorm_before",     r"norm2":                                  ...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `llm_config`

Occurrences: 8

Context: ..._code=True).config          lm_arch = base_config.llm_config.architectures[0]          if lm_arch == "InternLM...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `lm_arch`

Occurrences: 4

Context: ...ned(path, trust_remote_code=True).config          lm_arch = base_config.llm_config.architectures[0]        ...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `lm_dim`

Occurrences: 4

Context: ...s_to_new_keys(all_keys, path=input_base_path)     lm_dim = config.text_config.hidden_size     dim = config...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...r"language_model.output":                       r"lm_head", }  ORIGINAL_TO_CONVERTED_KEY_MAPPING_TEXT_QWEN2...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `lm_type`

Occurrences: 4

Context: ...if lm_arch == "InternLM2ForCausalLM":             lm_type = "llama"         elif lm_arch == "Qwen2ForCausal...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `load_original_state_dict`

Occurrences: 2

Context: ...text.split("\n"))))      return output_dict   def load_original_state_dict(input_base_path):     model = AutoModel.from_pret...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...config)     missing_keys, unexpected_keys = model.load_state_dict(state_dict, strict=False)     model = model.to(to...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `missing_keys`

Occurrences: 2

Context: ...el = InternVLForConditionalGeneration(config)     missing_keys, unexpected_keys = model.load_state_dict(state_di...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `model_max_length`

Occurrences: 1

Context: ...deo>",             },         )         tokenizer.model_max_length = CONTEXT_LENGTH         tokenizer.add_special_to...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `model_path`

Occurrences: 11

Context: ...n_id=image_token_id,     )   def write_model(     model_path,     input_base_path,     push_to_hub=False,     ...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `moe_coeff_ratio`

Occurrences: 1

Context: ...16", "use_flash_attn", "bias", "laux_allreduce", "moe_coeff_ratio", "moe_intermediate_size", "moe_output_scale", "n...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `moe_config`

Occurrences: 1

Context: ..., "use_moe", "use_rts", "use_weighted_residual", "moe_config", "num_experts", "num_routed_experts", "num_share...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `moe_intermediate_size`

Occurrences: 1

Context: ...n", "bias", "laux_allreduce", "moe_coeff_ratio", "moe_intermediate_size", "moe_output_scale", "noisy_gate_policy", "share...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `moe_output_scale`

Occurrences: 1

Context: ...ce", "moe_coeff_ratio", "moe_intermediate_size", "moe_output_scale", "noisy_gate_policy", "shared_expert_intermediat...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `multi_modal_projector`

Occurrences: 3

Context: ..."mlp1.0":                                 r"model.multi_modal_projector.layer_norm",     r"mlp1.1":                      ...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `new_key`

Occurrences: 8

Context: ... state_dict = {}     for key in all_keys:         new_key = new_keys[key]         if "attn.qkv" in key:    ...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `new_key_key`

Occurrences: 4

Context: ...y_query] = state_dict_old[key][:dim]              new_key_key = new_key.replace("attention.qkv", "attention.k_p...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `new_key_query`

Occurrences: 4

Context: ...ys[key]         if "attn.qkv" in key:             new_key_query = new_key.replace("attention.qkv", "attention.q_p...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `new_key_value`

Occurrences: 4

Context: ...= state_dict_old[key][dim : 2 * dim]              new_key_value = new_key.replace("attention.qkv", "attention.v_p...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `new_keys`

Occurrences: 2

Context: ...")     all_keys = list(state_dict_old.keys())     new_keys = convert_old_keys_to_new_keys(all_keys, path=inp...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `new_text`

Occurrences: 14

Context: ..._keys if key.startswith("vision_model")])         new_text = old_text_vision         for pattern, replacemen...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `noisy_gate_policy`

Occurrences: 1

Context: ...o", "moe_intermediate_size", "moe_output_scale", "noisy_gate_policy", "shared_expert_intermediate_size", "use_residua...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...        num_key_value_groups = config.text_config.num_attention_heads // config.text_config.num_key_value_heads        ...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `num_experts`

Occurrences: 1

Context: ...use_rts", "use_weighted_residual", "moe_config", "num_experts", "num_routed_experts", "num_shared_experts", "ca...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `num_key_value_groups`

Occurrences: 3

Context: ...        elif "attention.wqkv" in key:             num_key_value_groups = config.text_config.num_attention_heads // confi...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ..._config.num_attention_heads // config.text_config.num_key_value_heads             head_dim = config.text_config.head_di...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `num_routed_experts`

Occurrences: 1

Context: ...weighted_residual", "moe_config", "num_experts", "num_routed_experts", "num_shared_experts", "capacity_factor", "eval_...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `num_shared_experts`

Occurrences: 1

Context: ...oe_config", "num_experts", "num_routed_experts", "num_shared_experts", "capacity_factor", "eval_capacity_factor", "dro...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...n.wo":                                r"self_attn.o_proj",     r"feed_forward.w1":                        ...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `old_text_language`

Occurrences: 3

Context: ...ision.split("\n"), new_text.split("\n")))         old_text_language = "\n".join([key for key in state_dict_keys if ke...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `old_text_multi`

Occurrences: 3

Context: ...uage.split("\n"), new_text.split("\n"))))         old_text_multi = "\n".join(             [                 key   ...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `old_text_vision`

Occurrences: 3

Context: ... = {}     if state_dict_keys is not None:         old_text_vision = "\n".join([key for key in state_dict_keys if ke...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `output_dict`

Occurrences: 5

Context: ...ly rename using     the key mappings.     """     output_dict = {}     if state_dict_keys is not None:         ...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `output_dir`

Occurrences: 4

Context: ...model",     )     parser.add_argument(         "--output_dir",         default="InternVL3-1B-hf",         help...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...ed(         #     "OpenGVLab/InternVL2_5-2B-MPO", pad_token="</s>", legacy=False, from_slow=True         # ) ...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...o the Hugging Face hub.",     )     args = parser.parse_args()     write_tokenizer(         save_dir=args.outp...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `patch_embedding`

Occurrences: 1

Context: ...                    r"position_embeddings",     r"patch_embedding":                             r"patch_embeddings....

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `patch_embeddings`

Occurrences: 1

Context: ...r"patch_embedding":                             r"patch_embeddings.projection",     r"ls(\d+)":                     ...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `position_embedding`

Occurrences: 1

Context: ...:                             r"cls_token",     r"position_embedding":                          r"position_embeddings"...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `position_embeddings`

Occurrences: 1

Context: ...r"position_embedding":                          r"position_embeddings",     r"patch_embedding":                        ...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `post_attention_layernorm`

Occurrences: 1

Context: ...r"ffn_norm":                                    r"post_attention_layernorm",     r"language_model.output":                  ...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `pre_tokenizer`

Occurrences: 1

Context: ...    # )         # tokenizer_llama_fast._tokenizer.pre_tokenizer.prepend_scheme = "never"         # Then manually ...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `prepend_scheme`

Occurrences: 1

Context: ...  # tokenizer_llama_fast._tokenizer.pre_tokenizer.prepend_scheme = "never"         # Then manually modifying `adde...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `projection_dropout`

Occurrences: 2

Context: ...pout":                                r"attention.projection_dropout",     r"attn":                                   ...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `projection_layer`

Occurrences: 1

Context: ...j":                                   r"attention.projection_layer",     r"attn.dropout":                           ...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 22

Context: ...e_model(     model_path,     input_base_path,     push_to_hub=False,     hub_dir=None, ):     os.makedirs(model...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `q_proj`

Occurrences: 4

Context: ...ery = new_key.replace("attention.qkv", "attention.q_proj")             state_dict[new_key_query] = state_d...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `qk_normalization`

Occurrences: 2

Context: ..."projection_dropout"] = attention_dropout     if "qk_normalization" in vision_config:         use_qk_norm = vision_c...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `qkv_bias`

Occurrences: 2

Context: ...ision_config["use_qk_norm"] = use_qk_norm     if "qkv_bias" in vision_config:         attention_bias = visio...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `qkv_vecs`

Occurrences: 4

Context: ...  wqkv_weights = state_dict_old[key]              qkv_vecs = rearrange(wqkv_weights, "(h gs d) z -> h gs d z...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `rearrange`

Occurrences: 2

Context: ...iteral, Optional  import torch from einops import rearrange  from transformers import (     AutoModel,     Au...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `replace_additional_special_tokens`

Occurrences: 1

Context: ...x>",                 ]             },             replace_additional_special_tokens=False,         )     else:         # Obtained wit...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `rescale_factor`

Occurrences: 1

Context: ..., "width": 448},         do_rescale=True,         rescale_factor=1 / 255,         do_normalize=True,         image...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `return_token_type_ids`

Occurrences: 2

Context: ...       "Qwen/Qwen2.5-VL-7B-Instruct",             return_token_type_ids=False,             extra_special_tokens={        ...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `save_dir`

Occurrences: 6

Context: ...fully.")     del model   def write_tokenizer(     save_dir: str, push_to_hub: bool = False, path: Optional[s...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 6

Context: ...= ["InternVLForConditionalGeneration"]     config.save_pretrained(model_path)     if push_to_hub:         config.pu...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...r"attention.wo":                                r"self_attn.o_proj",     r"feed_forward.w1":                 ...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `shared_expert_intermediate_size`

Occurrences: 1

Context: ..._size", "moe_output_scale", "noisy_gate_policy", "shared_expert_intermediate_size", "use_residual", "use_moe", "use_rts", "use_weig...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `start_image_token`

Occurrences: 2

Context: ...          extra_special_tokens={                 "start_image_token": "<img>",                 "end_image_token": "</...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `state_dict`

Occurrences: 11

Context: ..._remote_code=True,     ).eval()      return model.state_dict()   def get_internvl_config(input_base_path):    ...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `state_dict_keys`

Occurrences: 5

Context: ...return lm_type   def convert_old_keys_to_new_keys(state_dict_keys: Optional[dict] = None, path: Optional[str] = Non...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `state_dict_old`

Occurrences: 8

Context: ...from the checkpoint at {input_base_path}...")     state_dict_old = load_original_state_dict(input_base_path)     p...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Whether or not to push the conver...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `text_config`

Occurrences: 7

Context: ...ttention_bias      return InternVLConfig(         text_config=language_config_class(**llm_config),         visi...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...e).config     llm_config = base_config.llm_config.to_dict()     vision_config = base_config.vision_config.t...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `tok_embeddings`

Occurrences: 1

Context: ...                  r"model.language_model.",     r"tok_embeddings":                              r"embed_tokens",  ...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `tokenizer_internvl_llama_fast`

Occurrences: 1

Context: ...om_pretrained(             "./intern_vl_hf_implem/tokenizer_internvl_llama_fast",             return_token_type_ids=False,       ...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `tokenizer_llama_fast`

Occurrences: 2

Context: ...   )     else:         # Obtained with:         # tokenizer_llama_fast = LlamaTokenizerFast.from_pretrained(         #  ...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `torch`

Occurrences: 4

Context: ...t re from typing import Literal, Optional  import torch from einops import rearrange  from transformers i...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...  import torch from einops import rearrange  from transformers import (     AutoModel,     AutoTokenizer,     Ge...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `trust_remote_code`

Occurrences: 3

Context: ...    base_config = AutoModel.from_pretrained(path, trust_remote_code=True).config          lm_arch = base_config.llm_c...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport argparse import gc import os import re from typing import Literal, Optional  import torch from einop...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `unexpected_keys`

Occurrences: 2

Context: ...orConditionalGeneration(config)     missing_keys, unexpected_keys = model.load_state_dict(state_dict, strict=False)...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ...ed_forward.w3":                             r"mlp.up_proj",     r"attention_norm":                         ...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `use_absolute_position_embeddings`

Occurrences: 1

Context: ...config.vision_config.to_dict()     vision_config["use_absolute_position_embeddings"] = True     if get_lm_type(input_base_path) == "...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `use_cache`

Occurrences: 2

Context: ... if k not in UNNECESSARY_CONFIG_KEYS}     # Force use_cache to True     llm_config["use_cache"] = True     # ...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `use_flash_attn`

Occurrences: 2

Context: ...ementation_autoset", "auto_map", "use_bfloat16", "use_flash_attn", "bias", "laux_allreduce", "moe_coeff_ratio", "m...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `use_moe`

Occurrences: 1

Context: ...hared_expert_intermediate_size", "use_residual", "use_moe", "use_rts", "use_weighted_residual", "moe_config...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `use_qk_norm`

Occurrences: 3

Context: ...  if "qk_normalization" in vision_config:         use_qk_norm = vision_config.pop("qk_normalization")         v...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `use_residual`

Occurrences: 1

Context: ...gate_policy", "shared_expert_intermediate_size", "use_residual", "use_moe", "use_rts", "use_weighted_residual", ...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `use_rts`

Occurrences: 1

Context: ...t_intermediate_size", "use_residual", "use_moe", "use_rts", "use_weighted_residual", "moe_config", "num_exp...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `use_temp_dir`

Occurrences: 6

Context: ... push_to_hub:         config.push_to_hub(hub_dir, use_temp_dir=True)     print("Model config saved successfully....

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `use_weighted_residual`

Occurrences: 1

Context: ...ate_size", "use_residual", "use_moe", "use_rts", "use_weighted_residual", "moe_config", "num_experts", "num_routed_expert...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `v_proj`

Occurrences: 4

Context: ...lue = new_key.replace("attention.qkv", "attention.v_proj")             state_dict[new_key_value] = state_d...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `video_processor`

Occurrences: 3

Context: ...mageProcessorFast.from_pretrained(model_path)     video_processor = InternVLVideoProcessor.from_pretrained(model_pa...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `video_token`

Occurrences: 2

Context: ...t_image_token": "<IMG_CONTEXT>",                 "video_token": "<video>",             },         )         tok...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `vision_config`

Occurrences: 18

Context: ...llm_config = base_config.llm_config.to_dict()     vision_config = base_config.vision_config.to_dict()     vision_...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `vision_model`

Occurrences: 3

Context: ...ING_VISION = {     # Vision encoder mapping     r"vision_model":                                r"model.vision_t...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `vision_tower`

Occurrences: 1

Context: ...on_model":                                r"model.vision_tower",     r"layers":                                 ...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `wqkv_weights`

Occurrences: 2

Context: ...ead_dim = config.text_config.head_dim             wqkv_weights = state_dict_old[key]              qkv_vecs = rea...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `write_image_processor`

Occurrences: 2

Context: ...zer.push_to_hub(hub_dir, use_temp_dir=True)   def write_image_processor(save_dir: str, push_to_hub: bool = False, hub_dir...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `write_model`

Occurrences: 2

Context: ...       image_token_id=image_token_id,     )   def write_model(     model_path,     input_base_path,     push_to...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

### `write_tokenizer`

Occurrences: 2

Context: ...odel reloaded successfully.")     del model   def write_tokenizer(     save_dir: str, push_to_hub: bool = False, pa...

[View in documentation](convert_internvl_weights_to_hf.py_docs.md)

