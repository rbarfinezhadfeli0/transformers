# Keywords: convert_llama4_weights_to_hf.py

**File**: `src/transformers/models/llama4/convert_llama4_weights_to_hf.py`
**Keywords extracted**: 230

---

## Keyword Index

### `AddedToken`

Occurrences: 4

Context: ...ort Optional  import torch from tokenizers import AddedToken, processors from tqdm import tqdm  from transform...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument(         "--input_dir",...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...successfully.")          from transformers import AutoTokenizer          tokenizer = AutoTokenizer.from_pretraine...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `ByteLevel`

Occurrences: 1

Context: ...equence(             [                 processors.ByteLevel(trim_offsets=False),                 processors.T...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `GenerationConfig`

Occurrences: 2

Context: ... tqdm import tqdm  from transformers import (     GenerationConfig,     Llama4Config,     Llama4ForConditionalGenera...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `Llama4Converter`

Occurrences: 2

Context: ..."<|fim_middle|>",     "<|fim_suffix|>", ]   class Llama4Converter(TikTokenConverter):     def __init__(         sel...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...mport json import os import re from typing import Optional  import torch from tokenizers import AddedToken, ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 2

Context: ...    Llama4TextConfig,     Llama4VisionConfig,     PreTrainedTokenizerFast, ) from transformers.integrations.tiktoken import...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `TemplateProcessing`

Occurrences: 1

Context: ...l(trim_offsets=False),                 processors.TemplateProcessing(                     single="<|begin_of_text|> $A...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `TikTokenConverter`

Occurrences: 2

Context: ... ) from transformers.integrations.tiktoken import TikTokenConverter   _OFFLINE_QUANT_COMPATIBLE = os.environ.get("OFF...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...class Llama4Converter(TikTokenConverter):     def __init__(         self,         vocab_file,         specia...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `add_argument`

Occurrences: 7

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--input_dir",         type=str,        ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...t|>\" }}\n    {%- endif %}\n{%- endfor %}\n{%- if add_generation_prompt %}\n    {{- '<|header_start|>assistant<|header_en...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `add_safe_globals`

Occurrences: 1

Context: ...ANT_COMPATIBLE", "0") == "1"  torch.serialization.add_safe_globals([io.BytesIO]) # fmt: off # `None` means we drop t...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `additional_special_tokens`

Occurrences: 1

Context: ..._init__(vocab_file, pattern=pattern)         self.additional_special_tokens = special_tokens         tokenizer = self.convert...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `all_keys`

Occurrences: 3

Context: ...ig)          print("Converting model...")         all_keys = list(loaded[0].keys())         new_keys = conve...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `all_keys_raw`

Occurrences: 2

Context: ...d = [preprocess_keys(d) for d in loaded]          all_keys_raw = list(loaded[0].keys())         repeated_keys = ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...import argparse import gc import io import json import os import ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `attention_chunk_size`

Occurrences: 5

Context: ...ayer_interval = params["nope_layer_interval"]     attention_chunk_size = params["attention_chunk_size"]      config_kwar...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...zer,             model_input_names=["input_ids", "attention_mask"],             model_max_length=model_max_length,...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `attention_norm`

Occurrences: 1

Context: ...                         None,     r"layers.(\d+).attention_norm.weight":                   r"language_model.model...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...el_path, dtype=torch.bfloat16, device_map="auto", attn_implementation="eager"         )          model.generation_confi...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...inputs, max_new_tokens=4)         print(tokenizer.batch_decode(out))     # generation config     if instruct:   ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `begin_of_text`

Occurrences: 8

Context: ...odel_path)   BOS_ADDED_TOKEN = AddedToken(     "<|begin_of_text|>", single_word=False, lstrip=False, rstrip=False...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `bos_token`

Occurrences: 2

Context: ..._dir, "tokenizer.model")     chat_template = "{{- bos_token }}\n{%- if custom_tools is defined %}\n    {%- se...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `bos_token_id`

Occurrences: 5

Context: ...interval is None else no_rope_layer_interval      bos_token_id = 200000     eos_token_id = [200001, 200007, 2000...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `c_fc`

Occurrences: 2

Context: ...near",     r'vision_embeddings.vision_adapter.mlp.c_fc':                                                ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `c_proj`

Occurrences: 2

Context: ....fc1",     r'vision_embeddings.vision_adapter.mlp.c_proj':                                               r...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `cache_implementation`

Occurrences: 1

Context: ...hunk_size is None:         config_kwargs.update({"cache_implementation": "static"})      # compute additional params for...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `chat_template`

Occurrences: 10

Context: ...: str,         model_max_length: int = 0,         chat_template: Optional[str] = None,         **kwargs,     ):  ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `class_embedding`

Occurrences: 3

Context: ...norm_pre',     r'vision_embeddings.vision_encoder.class_embedding':                                          r'visi...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `compute_intermediate_size`

Occurrences: 2

Context: ...oncat_dim_1):         return 1     return 0   def compute_intermediate_size(hidden_dim, ffn_exp=4, multiple_of=1024, ffn_dim_...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `concat_dim`

Occurrences: 13

Context: ...op(new_key)                 continue              concat_dim = get_concat_dim(new_key)              # Post-pro...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `config`

Occurrences: 10

Context: ...---------------------     # Text model params and config     # -------------------------------------------...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `config_kwargs`

Occurrences: 5

Context: ..._chunk_size = params["attention_chunk_size"]      config_kwargs = {}     if params["use_scaled_rope"]:         # ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `consolidated_xx`

Occurrences: 1

Context: ...el. Does not have to be the same as the number of consolidated_xx.pth",     )     parser.add_argument(         "--i...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `convert_checkpoints`

Occurrences: 5

Context: ...el_path,     input_base_path,     num_shards,     convert_checkpoints,     safe_serialization=True,     instruct=False,...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `convert_old_keys_to_new_keys`

Occurrences: 2

Context: ...dal_projector.linear_1.weight", } # fmt: on   def convert_old_keys_to_new_keys(state_dict_keys: Optional[dict] = None):     """ ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ...                  ("<|begin_of_text|>", tokenizer.convert_tokens_to_ids("<|begin_of_text|>")),                     ],    ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `converted_tokenizer`

Occurrences: 5

Context: ...gs["chat_template"] = chat_template          self.converted_tokenizer = PreTrainedTokenizerFast(             tokenizer_...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `current_parameter`

Occurrences: 34

Context: ...aram_same_across_shards(new_key):                 current_parameter = [chunk.pop(key) for chunk in loaded if not isin...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `custom_tools`

Occurrences: 2

Context: ...l")     chat_template = "{{- bos_token }}\n{%- if custom_tools is defined %}\n    {%- set tools = custom_tools %...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `date_string`

Occurrences: 3

Context: ..._user_message = true %}\n{%- endif %}\n{%- if not date_string is defined %}\n    {%- if strftime_now is defined...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...ed(             model_path, dtype=torch.bfloat16, device_map="auto", attn_implementation="eager"         )    ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `dim_per_head`

Occurrences: 7

Context: ...num_heads_per_shard = num_heads // num_shards     dim_per_head = dim // num_heads     intermediate_size_mlp = co...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...generation_config = GenerationConfig(             do_sample=True,             temperature=0.6,             to...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `down_proj`

Occurrences: 7

Context: ...nguage_model.model.layers.\1.feed_forward.experts.down_proj" + weight_postfix,       # expert win     r"layer...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...                           r"language_model.model.embed_tokens.weight",     r"freq_cis":                        ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `end_of_text`

Occurrences: 3

Context: ...ecial=True ) EOS_ADDED_TOKEN = AddedToken(     "<|end_of_text|>", single_word=False, lstrip=False, rstrip=False...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...e,         bos_token="<|begin_of_text|>",         eos_token="<|end_of_text|>" if not args.instruct else "<|eo...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `eos_token_id`

Occurrences: 5

Context: ...ope_layer_interval      bos_token_id = 200000     eos_token_id = [200001, 200007, 200008] if instruct else 20000...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...   instruct=False, ):     os.makedirs(model_path, exist_ok=True)      with open(os.path.join(input_base_path...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `expert_key`

Occurrences: 4

Context: ...xpert_lists], dim=concat_dim)                     expert_key = new_key.replace("experts.", f"experts.{i}.")   ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `expert_list`

Occurrences: 2

Context: ...experts):                     expert = torch.cat([expert_list[i] for expert_list in expert_lists], dim=concat_d...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `expert_lists`

Occurrences: 3

Context: ...on purpose and don't need to fuse                 expert_lists = []                 for k in current_parameter: ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `feed_forward`

Occurrences: 34

Context: ...rs.\1.input_layernorm.weight",     r"layers.(\d+).feed_forward.norm.weight":                r"language_model.mod...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `ffn_dim_multiplier`

Occurrences: 4

Context: ...ate_size(hidden_dim, ffn_exp=4, multiple_of=1024, ffn_dim_multiplier=1.2):     hidden_dim = ffn_exp * int(2 * hidden_d...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `ffn_exp`

Occurrences: 4

Context: ...urn 0   def compute_intermediate_size(hidden_dim, ffn_exp=4, multiple_of=1024, ffn_dim_multiplier=1.2):    ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `fim_middle`

Occurrences: 1

Context: ...  "<|end_of_text|>",     "<|fim_prefix|>",     "<|fim_middle|>",     "<|fim_suffix|>", ]   class Llama4Convert...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `fim_prefix`

Occurrences: 1

Context: ...<|begin_of_text|>",     "<|end_of_text|>",     "<|fim_prefix|>",     "<|fim_middle|>",     "<|fim_suffix|>", ]...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `fim_suffix`

Occurrences: 1

Context: ...   "<|fim_prefix|>",     "<|fim_middle|>",     "<|fim_suffix|>", ]   class Llama4Converter(TikTokenConverter):...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `finetune_right_pad`

Occurrences: 1

Context: ... "<|python_start|>",     "<|python_end|>",     "<|finetune_right_pad|>", ] + get_reserved_special_tokens(     "text_po...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `finetune_right_pad_id`

Occurrences: 1

Context: ...rgs.instruct else "<|eot|>",         pad_token="<|finetune_right_pad_id|>",         model_max_length=max_context_length(a...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `first_user_message`

Occurrences: 2

Context: ...{%- if messages | length != 0 %}\n        {%- set first_user_message = messages[0]['content']|trim %}\n        {%- set...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `for_llm_compressor`

Occurrences: 1

Context: ...onstant set to False         dtype=dtype,         for_llm_compressor=_OFFLINE_QUANT_COMPATIBLE,         **config_kwarg...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `freq_cis`

Occurrences: 1

Context: ..."language_model.model.embed_tokens.weight",     r"freq_cis":                                             Non...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...``         model = Llama4ForConditionalGeneration.from_pretrained(             model_path, dtype=torch.bfloat16, de...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `gate_key`

Occurrences: 3

Context: ...        path = new_key.split(".")                 gate_key = re.sub(r"(gate|up)_proj", lambda m: "gate_proj"...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `gate_proj`

Occurrences: 12

Context: ...nguage_model.model.layers.\1.feed_forward.experts.gate_proj" + weight_postfix,       # will be fused with up ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `gate_up_proj`

Occurrences: 4

Context: ...    r"language_model.model.layers.\1.feed_forward.gate_up_proj.weight",     r"layers.(\d+).feed_forward.mlp.fc2_...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `generation_config`

Occurrences: 4

Context: ...n_implementation="eager"         )          model.generation_config.top_p = 0.9         model.generation_config.tempe...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `get_concat_dim`

Occurrences: 2

Context: ...arch(pattern, key) for pattern in patterns)   def get_concat_dim(key):     """     Return the dimension to concate...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `get_reserved_special_tokens`

Occurrences: 3

Context: ...trip=False, normalized=False, special=True)   def get_reserved_special_tokens(name, count, start_index=0):     return [f"<|{nam...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `global_gate_stats`

Occurrences: 2

Context: ...         r"router.weight",         r"feed_forward.global_gate_stats",         # not all vision weights are sharded, s...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `header_end`

Occurrences: 7

Context: ...SPECIAL_TOKENS = [     "<|header_start|>",     "<|header_end|>",     "<|eom|>",     "<|eot|>",     "<|step|>",...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `header_start`

Occurrences: 7

Context: ... LLAMA4_TEXT_POST_TRAIN_SPECIAL_TOKENS = [     "<|header_start|>",     "<|header_end|>",     "<|eom|>",     "<|e...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...      vision_config = Llama4VisionConfig(         hidden_act="gelu",         num_hidden_layers=vision_num_laye...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `hidden_dim`

Occurrences: 8

Context: ...rn 1     return 0   def compute_intermediate_size(hidden_dim, ffn_exp=4, multiple_of=1024, ffn_dim_multiplier=...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...num_heads,         vocab_size=vocab_size,         hidden_size=dim,         rms_norm_eps=rms_norm_eps,         r...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `high_freq_factor`

Occurrences: 1

Context: ...             "low_freq_factor": 1.0,             "high_freq_factor": params.get("rope_high_freq_factor", 4.0),      ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `image_end`

Occurrences: 1

Context: ..._SPECIAL_TOKENS = [     "<|image_start|>",     "<|image_end|>",     "<|vision_reserved_special_token_0|>",   ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...   tokenizer = converter.converted_tokenizer      image_processor = Llama4ImageProcessorFast()     processor = Llam...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...vision_num_layers = vision_params["n_layers"]     image_size = vision_params["image_size"]["height"]  # siglip...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `image_start`

Occurrences: 1

Context: ...., 201133 LLAMA4_VISION_SPECIAL_TOKENS = [     "<|image_start|>",     "<|image_end|>",     "<|vision_reserved_s...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `input_base_path`

Occurrences: 9

Context: ...se 1048576   def write_model(     model_path,     input_base_path,     num_shards,     convert_checkpoints,     saf...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `input_dir`

Occurrences: 4

Context: ...zer(args):     tokenizer_path = os.path.join(args.input_dir, "tokenizer.model")     chat_template = "{{- bos_...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...object=tokenizer,             model_input_names=["input_ids", "attention_mask"],             model_max_length...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `input_layernorm`

Occurrences: 4

Context: ...                 r"language_model.model.layers.\1.input_layernorm.weight",     r"layers.(\d+).attention.wqkv.layer_...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `input_tensor`

Occurrences: 6

Context: ...)))     return output_dict   def permute_for_rope(input_tensor, n_heads, dim1, dim2):     """     When you go fr...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `interleave_moe_layer_step`

Occurrences: 5

Context: ...perts = params["moe_args"]["num_experts"]         interleave_moe_layer_step = params["moe_args"].get("interleave_moe_layer_st...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...ta,         num_hidden_layers=num_layers,         intermediate_size=8192,         intermediate_size_mlp=intermediate_...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `intermediate_size_mlp`

Occurrences: 3

Context: ...um_shards     dim_per_head = dim // num_heads     intermediate_size_mlp = compute_intermediate_size(         dim,        ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `is_param_same_across_shards`

Occurrences: 4

Context: ...reshape(dim1, dim2)     return input_tensor   def is_param_same_across_shards(key):     """     Return `False` if the parameter...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `json`

Occurrences: 6

Context: ...import argparse import gc import io import json import os import re from typing import Optional  ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...:        r"vision_model.model.layers.\1.self_attn.k_proj.\2",     r"vision_embeddings.vision_encoder.trans...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `language_model`

Occurrences: 22

Context: ...weight":                                        r"language_model.lm_head.weight",     r"\nnorm.weight":           ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `layer_norm`

Occurrences: 1

Context: ...proj.weight",     r"layers.(\d+).feed_forward.mlp.layer_norm.weight":      r"language_model.model.layers.\1.po...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `layer_norm_weight`

Occurrences: 1

Context: ...ernorm.weight",     r"layers.(\d+).attention.wqkv.layer_norm_weight":        r"language_model.model.layers.\1.input_l...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `layernorm_post`

Occurrences: 2

Context: ...                                   r'vision_model.layernorm_post',     r'vision_embeddings.vision_encoder.ln_pre':...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `layernorm_pre`

Occurrences: 2

Context: ...                                   r'vision_model.layernorm_pre',     r'vision_embeddings.vision_encoder.class_em...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ...                                 r"language_model.lm_head.weight",     r"\nnorm.weight":                   ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `ln_post`

Occurrences: 1

Context: ...rm_\1.\2',     r'vision_embeddings.vision_encoder.ln_post':                                                ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `ln_pre`

Occurrences: 1

Context: ...orm_post',     r'vision_embeddings.vision_encoder.ln_pre':                                                ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...model.")         state_dict.pop("")         model.load_state_dict(state_dict, strict=True, assign=True)         pri...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `low_freq_factor`

Occurrences: 1

Context: ....get("rope_parameters_factor", 8.0),             "low_freq_factor": 1.0,             "high_freq_factor": params.get...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...  shard = torch.load(filename, weights_only=True, map_location="cpu", mmap=True)     shard = {k: v for k, v in s...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `max_context_length`

Occurrences: 3

Context: ...dict[key] = value     return new_state_dict   def max_context_length(model_path, instruct=False):     """256K for base...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...el.device)         out = model.generate(**inputs, max_new_tokens=4)         print(tokenizer.batch_decode(out))    ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...ermediate_size_mlp=intermediate_size_mlp,         max_position_embeddings=max_context_length(input_base_path, instruct),   ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `mean_embedding`

Occurrences: 3

Context: ...nt_parameter.shape[0]) > 0:                 #     mean_embedding = torch.mean(current_parameter, dim=0)[:, None].r...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...          tokenizer_object=tokenizer,             model_input_names=["input_ids", "attention_mask"],             mode...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `model_max_length`

Occurrences: 4

Context: ..._tokens: list[str],         pattern: str,         model_max_length: int = 0,         chat_template: Optional[str] = ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `model_path`

Occurrences: 10

Context: ...   return new_state_dict   def max_context_length(model_path, instruct=False):     """256K for base, 1M for 12...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `moe_args`

Occurrences: 5

Context: ... = params.get("model", params)     if params.get("moe_args") is None:         return 8192     num_experts = ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `moe_layers`

Occurrences: 1

Context: ...moe_layer_step = 0         config_kwargs.update({"moe_layers": []})      # Ensure all layers are rope if `nope...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `multi_modal_projector`

Occurrences: 1

Context: ...                                                r"multi_modal_projector.linear_1.weight", } # fmt: on   def convert_old_k...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `multiple_of`

Occurrences: 6

Context: ... compute_intermediate_size(hidden_dim, ffn_exp=4, multiple_of=1024, ffn_dim_multiplier=1.2):     hidden_dim = f...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `n_heads`

Occurrences: 5

Context: ... output_dict   def permute_for_rope(input_tensor, n_heads, dim1, dim2):     """     When you go from the co...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `n_kv_heads`

Occurrences: 1

Context: ...plier"],     )      num_key_value_heads = params["n_kv_heads"]  # for GQA / MQA      if params.get("moe_args",...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `n_layers`

Occurrences: 2

Context: ...padded instead of 202048     num_layers = params["n_layers"]     dim = params["dim"]     num_heads = params[...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `new_key`

Occurrences: 52

Context: ...nd processing all keys", unit="key"):             new_key = new_keys[key]             print(key, new_key)  ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `new_keys`

Occurrences: 3

Context: ...        all_keys = list(loaded[0].keys())         new_keys = convert_old_keys_to_new_keys(all_keys)         ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `new_state_dict`

Occurrences: 5

Context: ...ey are fused def preprocess_keys(state_dict):     new_state_dict = {}     for key, value in state_dict.items():   ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `new_text`

Occurrences: 6

Context: ...    old_text = "\n".join(state_dict_keys)         new_text = old_text         for pattern, replacement in OR...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `nlanguage_model`

Occurrences: 1

Context: ...eight":                                        r"\nlanguage_model.model.norm.weight",     # Model keys     r"tok_em...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...o check if it's saved correctly.")     with torch.no_grad():         # TODO test if we can do `tp_plan="aut...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `no_rope_layer_interval`

Occurrences: 7

Context: ...m_eps"]     rope_theta = params["rope_theta"]     no_rope_layer_interval = params["nope_layer_interval"]     attention_chu...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `nope_layer_interval`

Occurrences: 3

Context: ...rope_theta"]     no_rope_layer_interval = params["nope_layer_interval"]     attention_chunk_size = params["attention_ch...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `norm_eps`

Occurrences: 1

Context: ...ds = params["n_heads"]     rms_norm_eps = params["norm_eps"]     rope_theta = params["rope_theta"]     no_ro...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ...0018      text_config = Llama4TextConfig(         num_attention_heads=num_heads,         vocab_size=vocab_size,        ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `num_experts`

Occurrences: 14

Context: ....get("moe_args") is None:         return 8192     num_experts = params["moe_args"]["num_experts"]     return 10...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `num_heads`

Occurrences: 7

Context: ... = params["n_layers"]     dim = params["dim"]     num_heads = params["n_heads"]     rms_norm_eps = params["no...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `num_heads_per_shard`

Occurrences: 2

Context: ...mpute additional params for weight conversion     num_heads_per_shard = num_heads // num_shards     dim_per_head = dim ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ..._norm_eps,         rope_theta=rope_theta,         num_hidden_layers=num_layers,         intermediate_size=8192,      ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `num_key_value_heads`

Occurrences: 9

Context: ...ltiplier=params["ffn_dim_multiplier"],     )      num_key_value_heads = params["n_kv_heads"]  # for GQA / MQA      if p...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `num_layers`

Occurrences: 2

Context: ... lm head is 25256 so padded instead of 202048     num_layers = params["n_layers"]     dim = params["dim"]     ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `num_local_experts`

Occurrences: 1

Context: ...ontext_length(input_base_path, instruct),         num_local_experts=num_experts,         interleave_moe_layer_step=in...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `num_shards`

Occurrences: 14

Context: ...e_model(     model_path,     input_base_path,     num_shards,     convert_checkpoints,     safe_serialization=...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `o_proj`

Occurrences: 4

Context: ...       r"language_model.model.layers.\1.self_attn.o_proj.weight",     r"layers.(\d+).attention.wqkv.weight...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `old_text`

Occurrences: 3

Context: ... = {}     if state_dict_keys is not None:         old_text = "\n".join(state_dict_keys)         new_text = o...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `original`

Occurrences: 2

Context: ..."use_scaled_rope"]:         # some constants from original code         rope_parameters = {             "rop...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `original_max_position_embeddings`

Occurrences: 1

Context: ...s.get("rope_high_freq_factor", 4.0),             "original_max_position_embeddings": 8192,         }         config_kwargs.update({"...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `output_dict`

Occurrences: 3

Context: ...ly rename using     the key mappings.     """     output_dict = {}     if state_dict_keys is not None:         ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `output_dim`

Occurrences: 1

Context: ...n_heads"]      vision_output_dim = vision_params["output_dim"]      vision_config = Llama4VisionConfig(       ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `output_dir`

Occurrences: 3

Context: ...emplate,     )     processor.save_pretrained(args.output_dir)     del processor   if __name__ == "__main__":  ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...t|>" if not args.instruct else "<|eot|>",         pad_token="<|finetune_right_pad_id|>",         model_max_le...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `pad_token_id`

Occurrences: 5

Context: ...0001, 200007, 200008] if instruct else 200001     pad_token_id = 200018      text_config = Llama4TextConfig(    ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `params`

Occurrences: 37

Context: ...6 * 1024      with open(os.path.join(model_path, "params.json"), "r") as f:         params = json.load(f) ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... previously converted)",     )      args = parser.parse_args()     write_tokenizer(args)      write_model(    ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `patch_embedding`

Occurrences: 2

Context: ...                                   r"vision_model.patch_embedding.linear",     r'vision_embeddings.vision_adapter.m...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `permute_for_rope`

Occurrences: 3

Context: ...w_text.split("\n")))     return output_dict   def permute_for_rope(input_tensor, n_heads, dim1, dim2):     """     W...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `positional_embedding_vlm`

Occurrences: 4

Context: ...mbedding',     r"vision_embeddings.vision_encoder.positional_embedding_vlm":                                 r"vision_model....

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `post_attention_layernorm`

Occurrences: 4

Context: ...:                r"language_model.model.layers.\1.post_attention_layernorm.weight",     r"layers.(\d+).attention.wo.weight":...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `post_processor`

Occurrences: 1

Context: ...or(self, tokenizer):         tokenizer._tokenizer.post_processor = processors.Sequence(             [             ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `preprocess_keys`

Occurrences: 2

Context: ... - possibly to be removed when they are fused def preprocess_keys(state_dict):     new_state_dict = {}     for key,...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `python_end`

Occurrences: 2

Context: ...pecial_token_5|>",     "<|python_start|>",     "<|python_end|>",     "<|finetune_right_pad|>", ] + get_reserve...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `python_start`

Occurrences: 2

Context: ...xt_post_train_reserved_special_token_5|>",     "<|python_start|>",     "<|python_end|>",     "<|finetune_right_p...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...:        r"vision_model.model.layers.\1.self_attn.q_proj.\2",     r"vision_embeddings.vision_encoder.trans...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `qkv_proj`

Occurrences: 2

Context: ...       r"language_model.model.layers.\1.self_attn.qkv_proj.weight",      # MoE keys: no simple MLPmodel.    ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `raise_exception`

Occurrences: 1

Context: ...s = messages[1:] %}\n    {%- else %}\n        {{- raise_exception(\"Cannot put tools in the first user message when...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `repeated_keys`

Occurrences: 2

Context: ...    all_keys_raw = list(loaded[0].keys())         repeated_keys = []         sharded_keys = []         for _key i...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `replicated_params`

Occurrences: 2

Context: ...ew_keys(all_keys)         state_dict = {}         replicated_params = []  # To keep track of replicated weights.     ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...h)         inputs = tokenizer(["Roses are red,"], return_tensors="pt").to(model.device)         out = model.genera...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `rms_norm_eps`

Occurrences: 3

Context: ...rams["dim"]     num_heads = params["n_heads"]     rms_norm_eps = params["norm_eps"]     rope_theta = params["rop...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `rope_high_freq_factor`

Occurrences: 1

Context: ... 1.0,             "high_freq_factor": params.get("rope_high_freq_factor", 4.0),             "original_max_position_embedd...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `rope_parameters`

Occurrences: 3

Context: ...      # some constants from original code         rope_parameters = {             "rope_type": "llama3",           ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `rope_parameters_factor`

Occurrences: 1

Context: ...ype": "llama3",             "factor": params.get("rope_parameters_factor", 8.0),             "low_freq_factor": 1.0,      ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `rope_theta`

Occurrences: 4

Context: ...heads"]     rms_norm_eps = params["norm_eps"]     rope_theta = params["rope_theta"]     no_rope_layer_interval...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `rope_type`

Occurrences: 1

Context: ...nal code         rope_parameters = {             "rope_type": "llama3",             "factor": params.get("rop...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `safe_load`

Occurrences: 3

Context: ...hidden_dim   # Ignore extra info - h/t Aritra def safe_load(filename):     # Can use weights_only because io....

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `safe_serialization`

Occurrences: 6

Context: ...ath,     num_shards,     convert_checkpoints,     safe_serialization=True,     instruct=False, ):     os.makedirs(mode...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 4

Context: ...t_config, vision_config=vision_config)     config.save_pretrained(model_path)      print("Model config saved succes...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `self_attn`

Occurrences: 8

Context: ...                 r"language_model.model.layers.\1.self_attn.o_proj.weight",     r"layers.(\d+).attention.wqkv...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `sharded_keys`

Occurrences: 2

Context: ...ded[0].keys())         repeated_keys = []         sharded_keys = []         for _key in all_keys_raw:           ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `shared_expert`

Occurrences: 3

Context: ...    r"language_model.model.layers.\1.feed_forward.shared_expert.gate_proj", # might need to be fused for efficien...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `single_word`

Occurrences: 3

Context: ...DDED_TOKEN = AddedToken(     "<|begin_of_text|>", single_word=False, lstrip=False, rstrip=False, normalized=Fal...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `special_tokens`

Occurrences: 7

Context: ...init__(         self,         vocab_file,         special_tokens: list[str],         pattern: str,         model_m...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `special_tokens_map`

Occurrences: 1

Context: ...ocessor(self.converted_tokenizer)         # finer special_tokens_map.json         self.converted_tokenizer._bos_token ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `start_index`

Occurrences: 3

Context: ...e)   def get_reserved_special_tokens(name, count, start_index=0):     return [f"<|{name}_reserved_special_token...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `state_dict`

Occurrences: 28

Context: ...e removed when they are fused def preprocess_keys(state_dict):     new_state_dict = {}     for key, value in s...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `state_dict_keys`

Occurrences: 3

Context: ...", } # fmt: on   def convert_old_keys_to_new_keys(state_dict_keys: Optional[dict] = None):     """     This functio...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `store_true`

Occurrences: 2

Context: ...d_argument(         "--instruct",         action="store_true",         help="Whether the model is an instruct ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `strftime_now`

Occurrences: 2

Context: ...n{%- if not date_string is defined %}\n    {%- if strftime_now is defined %}\n        {%- set date_string = strf...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `system_message`

Occurrences: 4

Context: ...sages[0]['content'] is string %}\n        {%- set system_message = messages[0]['content']|trim %}\n    {%- else %}...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `text_config`

Occurrences: 3

Context: ...struct else 200001     pad_token_id = 200018      text_config = Llama4TextConfig(         num_attention_heads=n...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `text_post_train`

Occurrences: 1

Context: ...ght_pad|>", ] + get_reserved_special_tokens(     "text_post_train", 61, 8 )  # <|text_post_train_reserved_special_t...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...en_id,         pad_token_id=pad_token_id,         tie_word_embeddings=False,  # Constant set to False         dtype=dty...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `tile_x_separator`

Occurrences: 1

Context: ...    "<|vision_reserved_special_token_1|>",     "<|tile_x_separator|>",     "<|tile_y_separator|>",     "<|vision_res...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `tile_y_separator`

Occurrences: 1

Context: ...al_token_1|>",     "<|tile_x_separator|>",     "<|tile_y_separator|>",     "<|vision_reserved_special_token_2|>",   ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `tok_embeddings`

Occurrences: 1

Context: ..._model.model.norm.weight",     # Model keys     r"tok_embeddings.weight":                                r"languag...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `tokenizer_object`

Occurrences: 1

Context: ..._tokenizer = PreTrainedTokenizerFast(             tokenizer_object=tokenizer,             model_input_names=["input_...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `tokenizer_path`

Occurrences: 2

Context: ...\s+(?!\S)|\s+"""   def write_tokenizer(args):     tokenizer_path = os.path.join(args.input_dir, "tokenizer.model")...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `tokenizers`

Occurrences: 1

Context: ...re from typing import Optional  import torch from tokenizers import AddedToken, processors from tqdm import tq...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `tool_call`

Occurrences: 3

Context: ...\n       {{- '<|python_end|>' }}\n        {%- for tool_call in message.tool_calls %}\n           {{- '{\"name...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `tool_calls`

Occurrences: 4

Context: ...e.role == 'ipython' or message.role == 'tool' or 'tool_calls' in message) %}\n    {{- '<|header_start|>' + mes...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `tools_in_user_message`

Occurrences: 4

Context: ...tools = custom_tools %}\n{%- endif %}\n{%- if not tools_in_user_message is defined %}\n    {%- set tools_in_user_message ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `top_p`

Occurrences: 2

Context: ...eager"         )          model.generation_config.top_p = 0.9         model.generation_config.temperature...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `torch`

Occurrences: 23

Context: ... os import re from typing import Optional  import torch from tokenizers import AddedToken, processors fro...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `tp_plan`

Occurrences: 1

Context: ...orch.no_grad():         # TODO test if we can do `tp_plan="auto"``         model = Llama4ForConditionalGene...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `tqdm`

Occurrences: 14

Context: ...rom tokenizers import AddedToken, processors from tqdm import tqdm  from transformers import (     Gener...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...ddedToken, processors from tqdm import tqdm  from transformers import (     GenerationConfig,     Llama4Config, ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `transformers.integrations.tiktoken`

Occurrences: 1

Context: ...VisionConfig,     PreTrainedTokenizerFast, ) from transformers.integrations.tiktoken import TikTokenConverter   _OFFLINE_QUANT_COMPATI...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `trim_offsets`

Occurrences: 1

Context: ...           [                 processors.ByteLevel(trim_offsets=False),                 processors.TemplateProces...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `typing`

Occurrences: 1

Context: ...gc import io import json import os import re from typing import Optional  import torch from tokenizers imp...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `up_key`

Occurrences: 2

Context: ..., lambda m: "gate_proj", new_key)                 up_key = re.sub(r"(gate|up)_proj", lambda m: "up_proj", ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `up_proj`

Occurrences: 11

Context: ...nguage_model.model.layers.\1.feed_forward.experts.up_proj" + weight_postfix,         # fused with up     r"...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `update_post_processor`

Occurrences: 2

Context: ...instruct = chat_template is not None         self.update_post_processor(self.converted_tokenizer)         # finer special...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `use_qk_norm`

Occurrences: 2

Context: ...moe_layer_step=interleave_moe_layer_step,         use_qk_norm=params["use_qk_norm"],         no_rope_layer_inte...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `use_scaled_rope`

Occurrences: 1

Context: ...unk_size"]      config_kwargs = {}     if params["use_scaled_rope"]:         # some constants from original code   ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `user_supplied_system_message`

Occurrences: 3

Context: ...  {%- set messages = messages[1:] %}\n    {%- set user_supplied_system_message = true %}\n{%- else %}\n    {%- set system_messag...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...:        r"vision_model.model.layers.\1.self_attn.v_proj.\2",     r"vision_embeddings.vision_encoder.trans...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `vision_adapter`

Occurrences: 4

Context: ....patch_embedding.linear",     r'vision_embeddings.vision_adapter.mlp.c_fc':                                       ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `vision_args`

Occurrences: 1

Context: ...n config from params      vision_params = params["vision_args"]     vision_dim = vision_params["dim"]     visio...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `vision_config`

Occurrences: 3

Context: ...ion_output_dim = vision_params["output_dim"]      vision_config = Llama4VisionConfig(         hidden_act="gelu", ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `vision_dim`

Occurrences: 2

Context: ...ms      vision_params = params["vision_args"]     vision_dim = vision_params["dim"]     vision_num_layers = vi...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `vision_embeddings`

Occurrences: 18

Context: ...norm.weight",      # Vision encoder mapping     r"vision_embeddings.vision_encoder.conv1._linear":                   ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `vision_encoder`

Occurrences: 17

Context: ... # Vision encoder mapping     r"vision_embeddings.vision_encoder.conv1._linear":                                  ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `vision_model`

Occurrences: 26

Context: ...ar":                                            r"vision_model.patch_embedding.linear",     r'vision_embeddings....

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `vision_num_heads`

Occurrences: 2

Context: ...size"]["height"]  # siglip config is outdated     vision_num_heads = vision_params["n_heads"]      vision_output_dim...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `vision_num_layers`

Occurrences: 2

Context: ..._args"]     vision_dim = vision_params["dim"]     vision_num_layers = vision_params["n_layers"]     image_size = visi...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `vision_output_dim`

Occurrences: 3

Context: ... vision_num_heads = vision_params["n_heads"]      vision_output_dim = vision_params["output_dim"]      vision_config ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `vision_params`

Occurrences: 6

Context: ...   )     # default vision config from params      vision_params = params["vision_args"]     vision_dim = vision_p...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `vision_patch_size`

Occurrences: 2

Context: ...t[new_key] = current_parameter  # .reshape(-1, 3, vision_patch_size, vision_patch_size)             # generic concat ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `vision_projection`

Occurrences: 1

Context: ...                    r"vision_model.model.",     r"vision_projection.weight":                                         ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `vocab_file`

Occurrences: 3

Context: ...nverter):     def __init__(         self,         vocab_file,         special_tokens: list[str],         patte...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...-------------------      # params from config     vocab_size = 202048  # params["vocab_size"] # seems like the...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `weight_postfix`

Occurrences: 4

Context: ...sIO]) # fmt: off # `None` means we drop the key   weight_postfix = ".weight" if _OFFLINE_QUANT_COMPATIBLE else "" ...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `weights_only`

Occurrences: 2

Context: ...h/t Aritra def safe_load(filename):     # Can use weights_only because io.BytesIO was registered, but we still n...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `write_model`

Occurrences: 2

Context: ... 10485760 if num_experts == 16 else 1048576   def write_model(     model_path,     input_base_path,     num_sha...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

### `write_tokenizer`

Occurrences: 2

Context: ...\p{N}]+[\r\n/]*|\s*[\r\n]+|\s+(?!\S)|\s+"""   def write_tokenizer(args):     tokenizer_path = os.path.join(args.inp...

[View in documentation](convert_llama4_weights_to_hf.py_docs.md)

