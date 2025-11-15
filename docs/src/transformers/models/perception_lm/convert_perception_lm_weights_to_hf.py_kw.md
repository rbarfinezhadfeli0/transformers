# Keywords: convert_perception_lm_weights_to_hf.py

**File**: `src/transformers/models/perception_lm/convert_perception_lm_weights_to_hf.py`
**Keywords extracted**: 218

---

## Keyword Index

### `AddedToken`

Occurrences: 4

Context: ...mport checkpoint_filter_fn from tokenizers import AddedToken, processors  from transformers import (     Gener...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ...urn tokenizer   def main():     parser = argparse.ArgumentParser()     parser.add_argument(         "--input_dir",...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `AutoModel`

Occurrences: 2

Context: ...rom transformers.models.auto.modeling_auto import AutoModel from transformers.models.perception_lm.configurat...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `ByteLevel`

Occurrences: 2

Context: ...r = processors.Sequence(     [         processors.ByteLevel(trim_offsets=False),         processors.TemplateP...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `GenerationConfig`

Occurrences: 2

Context: ...Token, processors  from transformers import (     GenerationConfig,     LlamaConfig,     LlamaTokenizer,     PreTrai...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...f-8 # Copyright 2025 Meta Platforms, Inc. and the HuggingFace Inc. team. All rights reserved. # Licensed under ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...rom transformers import LlamaTokenizerFast except ImportError as e:     warnings.warn(e)     warnings.warn(    ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `Llama3Converter`

Occurrences: 2

Context: ...h, safe_serialization=safe_serialization)   class Llama3Converter(TikTokenConverter):     def __init__(         sel...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `LlamaConfig`

Occurrences: 2

Context: ...m transformers import (     GenerationConfig,     LlamaConfig,     LlamaTokenizer,     PreTrainedTokenizerFast,...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `LlamaForCausalLM`

Occurrences: 2

Context: ...an be loaded via:  ```py from transformers import LlamaForCausalLM, LlamaTokenizer  model = LlamaForCausalLM.from_pr...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `LlamaTokenizer`

Occurrences: 4

Context: ...port (     GenerationConfig,     LlamaConfig,     LlamaTokenizer,     PreTrainedTokenizerFast, ) from transformers...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `LlamaTokenizerFast`

Occurrences: 4

Context: ...WrapperConfig   try:     from transformers import LlamaTokenizerFast except ImportError as e:     warnings.warn(e)    ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 2

Context: ...nConfig,     LlamaConfig,     LlamaTokenizer,     PreTrainedTokenizerFast, ) from transformers.convert_slow_tokenizer impor...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `TemplateProcessing`

Occurrences: 2

Context: ...ByteLevel(trim_offsets=False),         processors.TemplateProcessing(             single=f"{bos}:0 $A:0",             ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...pose(1, 2).reshape(dim1, dim2)      with tempfile.TemporaryDirectory() as tmp_model_path:         print(f"Fetching all...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `TikTokenConverter`

Occurrences: 2

Context: ...) from transformers.convert_slow_tokenizer import TikTokenConverter from transformers.models.auto.modeling_auto impor...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `TimmWrapperConfig`

Occurrences: 2

Context: ...ls.timm_wrapper.configuration_timm_wrapper import TimmWrapperConfig   try:     from transformers import LlamaTokenize...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...ntic_patch14_448"         else:             raise ValueError(                 f"Unsupported PE config: {vision...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...class Llama3Converter(TikTokenConverter):     def __init__(         self,         vocab_file,         specia...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `add_argument`

Occurrences: 6

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--input_dir",         help="Location of...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...{'<|eot_id|>' }}"     "{%- endfor %}"     "{%- if add_generation_prompt %}"     "{{- '<|start_header_id|>assistant<|end_h...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `add_special_tokens`

Occurrences: 3

Context: ...            self.converted_tokenizer.image_token, add_special_tokens=False         )[0]         self.converted_tokeniz...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `additional_special_tokens`

Occurrences: 1

Context: ...args,     ):         super().__init__(vocab_file, additional_special_tokens=special_tokens, **kwargs)         tokenizer = sel...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...sions and # limitations under the License. import argparse import gc import json import os import tempfile i...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...|>",             model_input_names=["input_ids", "attention_mask"],             model_max_length=context_length,  ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `attention_norm`

Occurrences: 1

Context: ...": loaded[                     f"layers.{layer_i}.attention_norm.weight"                 ],                 f"mode...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `begin_of_text`

Occurrences: 10

Context: ... ```py from tokenizers import processors bos = "<|begin_of_text|>" tokenizer._tokenizers.post_processor = process...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `bos_token`

Occurrences: 2

Context: ... range(5, 256 - 5)] }  CHAT_TEMPLATE = (     "{{- bos_token }}"     "{%- if messages[0]['role'] == 'system' -...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `bos_token_id`

Occurrences: 5

Context: ...f = model_params.get("multiple_of", 256)          bos_token_id = tokenizer.convert_tokens_to_ids("<|begin_of_tex...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `chat_template`

Occurrences: 1

Context: ...reprocessor,         tokenizer=tokenizer,         chat_template=CHAT_TEMPLATE,         **processor_config,     ) ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `checkpoint_filter_fn`

Occurrences: 2

Context: ...arnings  import torch from timm.models.eva import checkpoint_filter_fn from tokenizers import AddedToken, processors  fr...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `checkpoint_list`

Occurrences: 3

Context: ...)         else:             # Sharded             checkpoint_list = sorted([file for file in os.listdir(input_base_...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...     model_max_length=context_length,             clean_up_tokenization_spaces=True,             extra_special_tokens={         ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `compute_intermediate_size`

Occurrences: 2

Context: ...header_id|>\\n\\n' }}"     "{%- endif %}" )   def compute_intermediate_size(n, ffn_dim_multiplier=1, multiple_of=256):     re...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `configuration_perception_lm`

Occurrences: 1

Context: ... AutoModel from transformers.models.perception_lm.configuration_perception_lm import (     PerceptionLMConfig, ) from transform...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `configuration_timm_wrapper`

Occurrences: 1

Context: ...rocessor, ) from transformers.models.timm_wrapper.configuration_timm_wrapper import TimmWrapperConfig   try:     from transfor...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `consolidated_xx`

Occurrences: 1

Context: ...el. Does not have to be the same as the number of consolidated_xx.pth",     )     parser.add_argument(         "--s...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `context_length`

Occurrences: 6

Context: ..., dims_per_head, 2).float() / dims_per_head))     context_length = model_params["max_seqlen"]     max_position_emb...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `convert_perception_lm_weights_to_hf`

Occurrences: 1

Context: ... ``` python src/transformers/models/perception_lm/convert_perception_lm_weights_to_hf.py \     --input_dir /path/to/downloaded/percepti...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `convert_slow_tokenizer`

Occurrences: 1

Context: ...     PreTrainedTokenizerFast, ) from transformers.convert_slow_tokenizer import TikTokenConverter from transformers.models...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 3

Context: ...tiple_of", 256)          bos_token_id = tokenizer.convert_tokens_to_ids("<|begin_of_text|>")         eos_token_id = [toke...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `converted_tokenizer`

Occurrences: 11

Context: ...       tokenizer = self.converted()          self.converted_tokenizer = PreTrainedTokenizerFast(             tokenizer_...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `dims_per_head`

Occurrences: 4

Context: ...rams["n_heads"]     dim = model_params["dim"]     dims_per_head = dim // n_heads     base = model_params.get("rop...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `do_normalize`

Occurrences: 1

Context: ...size": True,         "do_rescale": True,         "do_normalize": True,         "image_mean": [0.5, 0.5, 0.5],   ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `do_rescale`

Occurrences: 1

Context: ...: tile_size},         "do_resize": True,         "do_rescale": True,         "do_normalize": True,         "im...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ...height": tile_size, "width": tile_size},         "do_resize": True,         "do_rescale": True,         "do_n...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...generation_config = GenerationConfig(             do_sample=False,             bos_token_id=bos_token_id,    ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ...      f"model.language_model.layers.{layer_i}.mlp.down_proj.weight": loaded[                     f"layers.{la...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...e}.fb",             model_args={                 "embed_dim": vision_params["width"],                 "depth"...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ... state_dict = {             "model.language_model.embed_tokens.weight": loaded["tok_embeddings.weight"],        ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `end_header_id`

Occurrences: 4

Context: ...n_3|>",         "<|start_header_id|>",         "<|end_header_id|>",         "<|reserved_special_token_4|>",      ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `end_of_text`

Occurrences: 4

Context: ...cial=True, ) EOS_ADDED_TOKEN = AddedToken(     "<|end_of_text|>",     single_word=False,     lstrip=False,     ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...       bos_token="<|begin_of_text|>",             eos_token="<|eot_id|>",             model_input_names=["inp...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `eos_token_id`

Occurrences: 5

Context: ...onvert_tokens_to_ids("<|begin_of_text|>")         eos_token_id = [tokenizer.convert_tokens_to_ids(t) for t in ["...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `eot_id`

Occurrences: 6

Context: ...cial=True, ) EOT_ADDED_TOKEN = AddedToken(     "<|eot_id|>",     single_word=False,     lstrip=False,     ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `extra_special_tokens`

Occurrences: 1

Context: ...   clean_up_tokenization_spaces=True,             extra_special_tokens={                 "image_token": "<|image|>",    ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `feed_forward`

Occurrences: 3

Context: ...": loaded[                     f"layers.{layer_i}.feed_forward.w1.weight"                 ],                 f"m...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `ffn_dim_multiplier`

Occurrences: 5

Context: ...%- endif %}" )   def compute_intermediate_size(n, ffn_dim_multiplier=1, multiple_of=256):     return multiple_of * ((i...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `ffn_norm`

Occurrences: 1

Context: ...": loaded[                     f"layers.{layer_i}.ffn_norm.weight"                 ],             }         ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `from_config`

Occurrences: 1

Context: ...        )          perception_encoder = AutoModel.from_config(vision_config)         state_dict = checkpoint_fi...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...ausalLM, LlamaTokenizer  model = LlamaForCausalLM.from_pretrained("/output/path") tokenizer = LlamaTokenizer.from_p...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...      f"model.language_model.layers.{layer_i}.mlp.gate_proj.weight": loaded[                     f"layers.{la...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `generation_config`

Occurrences: 2

Context: ...  config.save_pretrained(tmp_model_path)          generation_config = GenerationConfig(             do_sample=False, ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `global_pool`

Occurrences: 1

Context: ...], vision_params["image_size"]),                 "global_pool": "",                 "use_post_transformer_norm"...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...e          text_config = LlamaConfig(             hidden_size=dim,             intermediate_size=compute_interm...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `high_freq_factor`

Occurrences: 2

Context: ...t("low_freq_factor", 1.0) * 1.0,                 "high_freq_factor": model_params.get("high_freq_factor", 4.0) * 1.0...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...le": True,         "do_normalize": True,         "image_mean": [0.5, 0.5, 0.5],         "image_std": [0.5, 0.5...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `image_preprocessor`

Occurrences: 2

Context: ...,         "image_std": [0.5, 0.5, 0.5],     }     image_preprocessor = PerceptionLMImageProcessorFast(**image_preproce...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `image_preprocessor_config`

Occurrences: 2

Context: ...arams["model"]["vision_model"]["image_size"]      image_preprocessor_config = {         "image_processor_type": "PerceptionLM...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `image_processing_perception_lm_fast`

Occurrences: 1

Context: ...MConfig, ) from transformers.models.perception_lm.image_processing_perception_lm_fast import (     PerceptionLMImageProcessorFast, ) fr...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `image_processor`

Occurrences: 1

Context: ...g)     processor = PerceptionLMProcessor(         image_processor=image_preprocessor,         video_processor=video...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `image_processor_type`

Occurrences: 1

Context: ...ize"]      image_preprocessor_config = {         "image_processor_type": "PerceptionLMImageProcessorFast",         "visi...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `image_size`

Occurrences: 5

Context: ...rs"],                 "img_size": (vision_params["image_size"], vision_params["image_size"]),                 ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...,         "image_mean": [0.5, 0.5, 0.5],         "image_std": [0.5, 0.5, 0.5],     }     image_preprocessor =...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `image_token`

Occurrences: 3

Context: ...          extra_special_tokens={                 "image_token": "<|image|>",                 "video_token": "<|...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `image_token_id`

Occurrences: 7

Context: ... model_path,     input_base_path,     params,     image_token_id,     safe_serialization=True,     tokenizer=None,...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `img_size`

Occurrences: 1

Context: ...depth": vision_params["layers"],                 "img_size": (vision_params["image_size"], vision_params["im...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `index_dict`

Occurrences: 8

Context: ...son.dump(text, f)   def write_weights(state_dict, index_dict, param_count, filename):     for k, v in state_di...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `init_values`

Occurrences: 1

Context: ...": vision_params["use_ln_post"],                 "init_values": vision_params["ls_init_value"],                ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `input_base_path`

Occurrences: 6

Context: ...aram_count   def write_model(     model_path,     input_base_path,     params,     image_token_id,     safe_seriali...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `input_dir`

Occurrences: 5

Context: ...lm/convert_perception_lm_weights_to_hf.py \     --input_dir /path/to/downloaded/perception_lm/model_path  --o...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...ken="<|eot_id|>",             model_input_names=["input_ids", "attention_mask"],             model_max_length...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ...          f"model.language_model.layers.{layer_i}.input_layernorm.weight": loaded[                     f"layers.{la...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `input_tokenizer_path`

Occurrences: 2

Context: ... )   def write_tokenizer(     tokenizer_path,     input_tokenizer_path,     special_tokens=None,     params=None,     pu...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...aConfig(             hidden_size=dim,             intermediate_size=compute_intermediate_size(dim, ffn_dim_multiplier...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `inv_freq`

Occurrences: 3

Context: ...ase = model_params.get("rope_theta", 10000.0)     inv_freq = 1.0 / (base ** (torch.arange(0, dims_per_head, ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `json`

Occurrences: 6

Context: ...der the License. import argparse import gc import json import os import tempfile import warnings  import...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...f"model.language_model.layers.{layer_i}.self_attn.k_proj.weight": permute(                     loaded[f"la...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `key_value_dim`

Occurrences: 3

Context: ...del_params["n_kv_heads"]  # for GQA / MQA         key_value_dim = dims_per_head * num_key_value_heads     else:  ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `language_model`

Occurrences: 12

Context: ...           state_dict = {                 f"model.language_model.layers.{layer_i}.self_attn.q_proj.weight": permut...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `layer_i`

Occurrences: 21

Context: ...      index_dict = {"weight_map": {}}         for layer_i in range(n_layers):             filename = f"pyto...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ... not tie_word_embeddings:             state_dict["lm_head.weight"] = loaded["output.weight"]         for k,...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ... in the checkpoint.")         #     model.lm_head.load_state_dict({"weight": output_weight})          # Avoid savin...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `low_cpu_mem_usage`

Occurrences: 1

Context: ...            tmp_model_path, dtype=torch.bfloat16, low_cpu_mem_usage=True         )         # if not tie_word_embeddin...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `low_freq_factor`

Occurrences: 2

Context: ...rams["rope_scale_factor"] * 1.0,                 "low_freq_factor": model_params.get("low_freq_factor", 1.0) * 1.0,...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `ls_init_value`

Occurrences: 1

Context: ..."],                 "init_values": vision_params["ls_init_value"],                 "ref_feat_shape": (           ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `map_location`

Occurrences: 2

Context: ...t_base_path, "consolidated.pth"),                 map_location="cpu",                 weights_only=True,        ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `max_frame_tiles`

Occurrences: 1

Context: ...tiles": params["data"]["max_num_tiles"],         "max_frame_tiles": 1,         "size": {"height": tile_size, "width...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `max_num_tiles`

Occurrences: 2

Context: ..._type"],         "tile_size": tile_size,         "max_num_tiles": params["data"]["max_num_tiles"],         "max_f...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `max_position_embeddings`

Occurrences: 3

Context: ...  context_length = model_params["max_seqlen"]     max_position_embeddings = context_length     tie_word_embeddings = model_...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `max_seqlen`

Occurrences: 2

Context: ...ims_per_head))     context_length = model_params["max_seqlen"]     max_position_embeddings = context_length   ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `model_args`

Occurrences: 1

Context: ...           f"timm/{architecture}.fb",             model_args={                 "embed_dim": vision_params["wid...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...,             eos_token="<|eot_id|>",             model_input_names=["input_ids", "attention_mask"],             mode...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `model_max_length`

Occurrences: 1

Context: ...ames=["input_ids", "attention_mask"],             model_max_length=context_length,             clean_up_tokenization...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `model_params`

Occurrences: 20

Context: ...t("Converting the model.")     num_shards = 1     model_params = params.get("model", params)     n_layers = mode...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `model_path`

Occurrences: 5

Context: ...    --input_dir /path/to/downloaded/perception_lm/model_path  --output_dir /output/path ```  Thereafter, model...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...t TikTokenConverter from transformers.models.auto.modeling_auto import AutoModel from transformers.models.percept...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `modeling_perception_lm`

Occurrences: 1

Context: ...sorFast, ) from transformers.models.perception_lm.modeling_perception_lm import (     PerceptionLMForConditionalGeneration...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `multi_modal_projector`

Occurrences: 4

Context: ...eight": loaded["norm.weight"],             "model.multi_modal_projector.linear_1.weight": loaded["vision_projector.projec...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `multiple_of`

Occurrences: 7

Context: ...ompute_intermediate_size(n, ffn_dim_multiplier=1, multiple_of=256):     return multiple_of * ((int(ffn_dim_mult...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `n_heads`

Occurrences: 11

Context: ...rams)     n_layers = model_params["n_layers"]     n_heads = model_params["n_heads"]     dim = model_params[...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `n_kv_heads`

Occurrences: 2

Context: ...get("pooling_ratio", 1)      if model_params.get("n_kv_heads", None) is not None:         num_key_value_heads ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `n_layers`

Occurrences: 9

Context: ...   model_params = params.get("model", params)     n_layers = model_params["n_layers"]     n_heads = model_pa...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `norm_eps`

Occurrences: 1

Context: ..._layers"],             rms_norm_eps=model_params["norm_eps"],             num_key_value_heads=num_key_value_...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...im, ffn_dim_multiplier, multiple_of),             num_attention_heads=model_params["n_heads"],             num_hidden_l...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...ention_heads=model_params["n_heads"],             num_hidden_layers=model_params["n_layers"],             rms_norm_ep...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `num_key_value_heads`

Occurrences: 6

Context: ...rams.get("n_kv_heads", None) is not None:         num_key_value_heads = model_params["n_kv_heads"]  # for GQA / MQA    ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `num_shards`

Occurrences: 7

Context: ... safe_serialization=True,     tokenizer=None,     num_shards=None,     push_to_hub=False, ):     print("Conver...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...f"model.language_model.layers.{layer_i}.self_attn.o_proj.weight": loaded[                     f"layers.{la...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `original_max_position_embeddings`

Occurrences: 1

Context: ...("high_freq_factor", 4.0) * 1.0,                 "original_max_position_embeddings": 8192,                 "rope_type": "llama3",   ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `output_dir`

Occurrences: 5

Context: ...r /path/to/downloaded/perception_lm/model_path  --output_dir /output/path ```  Thereafter, models can be loade...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `output_weight`

Occurrences: 3

Context: ...el properly now.         del state_dict         # output_weight = loaded.get("output.weight", None)         del l...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...     "video_token": "<|video|>",                 "pad_token": "<|end_of_text|>",             },         )    ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `param_count`

Occurrences: 8

Context: ...t, f)   def write_weights(state_dict, index_dict, param_count, filename):     for k, v in state_dict.items():  ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... be added to the model.",     )     args = parser.parse_args()     if args.special_tokens is None:         # n...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...    vision_params["image_size"] // vision_params["patch_size"],                     vision_params["image_size"...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `perception_encoder`

Occurrences: 2

Context: ...             ),             },         )          perception_encoder = AutoModel.from_config(vision_config)         st...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `perception_lm`

Occurrences: 9

Context: ...ng_auto import AutoModel from transformers.models.perception_lm.configuration_perception_lm import (     Percepti...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `permute`

Occurrences: 4

Context: ...eads = n_heads         key_value_dim = dim      # permute for sliced rotary     def permute(w, n_heads, dim...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `pooling_ratio`

Occurrences: 3

Context: ...)     projector_pooling_ratio = model_params.get("pooling_ratio", 1)      if model_params.get("n_kv_heads", None)...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `post_attention_layernorm`

Occurrences: 1

Context: ...          f"model.language_model.layers.{layer_i}.post_attention_layernorm.weight": loaded[                     f"layers.{la...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `post_processor`

Occurrences: 3

Context: ...cally you should update the tokenizer._tokenizers.post_processor:  ```py from tokenizers import processors bos = "...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `processing_perception_lm`

Occurrences: 1

Context: ...eration, ) from transformers.models.perception_lm.processing_perception_lm import (     PerceptionLMProcessor, ) from transf...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `processor_class`

Occurrences: 1

Context: ...["model"]["vision_model"]["patch_size"],         "processor_class": "PerceptionLMProcessor",     }     tile_size = ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `processor_config`

Occurrences: 2

Context: ...zer.image_token, add_special_tokens=False)[0]     processor_config = {         "pooling_ratio": params["model"]["poo...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `processors`

Occurrences: 8

Context: ...oint_filter_fn from tokenizers import AddedToken, processors  from transformers import (     GenerationConfig,...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `projector_pooling_ratio`

Occurrences: 3

Context: ...ngs = model_params.get("weight_tying", False)     projector_pooling_ratio = model_params.get("pooling_ratio", 1)      if mo...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 11

Context: ...rue,     tokenizer=None,     num_shards=None,     push_to_hub=False, ):     print("Converting the model.")     ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `pytorch_model`

Occurrences: 4

Context: ...er_i in range(n_layers):             filename = f"pytorch_model-{layer_i + 1}-of-{n_layers + 2}.bin"             ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...f"model.language_model.layers.{layer_i}.self_attn.q_proj.weight": permute(                     loaded[f"la...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `read_json`

Occurrences: 2

Context: ... n / 3)) + multiple_of - 1) // multiple_of)   def read_json(path):     with open(path, "r") as f:         ret...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `ref_feat_shape`

Occurrences: 1

Context: ... vision_params["ls_init_value"],                 "ref_feat_shape": (                     vision_params["image_size...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `reserved_special_token_`

Occurrences: 1

Context: ...    "<|eot_id|>",  # End of turn     ]     + [f"<|reserved_special_token_{i}|>" for i in range(5, 256 - 5)] }  CHAT_TEMPLAT...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `rms_norm_eps`

Occurrences: 1

Context: ...dden_layers=model_params["n_layers"],             rms_norm_eps=model_params["norm_eps"],             num_key_val...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `rope_parameters`

Occurrences: 4

Context: ...ed_rope"]         if use_scaled_rope:             rope_parameters = {                 "factor": model_params["rope_...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `rope_scale_factor`

Occurrences: 1

Context: ...eters = {                 "factor": model_params["rope_scale_factor"] * 1.0,                 "low_freq_factor": model...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `rope_theta`

Occurrences: 2

Context: ...ead = dim // n_heads     base = model_params.get("rope_theta", 10000.0)     inv_freq = 1.0 / (base ** (torch.a...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `rope_type`

Occurrences: 1

Context: ..._max_position_embeddings": 8192,                 "rope_type": "llama3",             }         else:          ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `rotary_emb`

Occurrences: 1

Context: ...f"model.language_model.layers.{layer_i}.self_attn.rotary_emb.inv_freq"] = inv_freq             for k, v in sta...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `safe_serialization`

Occurrences: 8

Context: ...ut_base_path,     params,     image_token_id,     safe_serialization=True,     tokenizer=None,     num_shards=None,   ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 4

Context: ...kenizer.video_token_id,         )          config.save_pretrained(tmp_model_path)          generation_config = Gene...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `self_attn`

Occurrences: 5

Context: ...          f"model.language_model.layers.{layer_i}.self_attn.q_proj.weight": permute(                     load...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `single_word`

Occurrences: 3

Context: ..._TOKEN = AddedToken(     "<|begin_of_text|>",     single_word=False,     lstrip=False,     rstrip=False,     no...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `special_tokens`

Occurrences: 11

Context: ...   pair=f"{bos}:0 $A:0 {bos}:1 $B:1",             special_tokens=[                 (bos, tokenizer.encode(bos)),  ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `special_tokens_map`

Occurrences: 1

Context: ...ocessor(self.converted_tokenizer)         # finer special_tokens_map.json         self.converted_tokenizer._bos_token ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `spm_path`

Occurrences: 2

Context: ...os.path.join(args.input_dir, "params.json"))      spm_path = os.path.join(args.input_dir, "tokenizer.model")...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `start_header_id`

Occurrences: 4

Context: ...       "<|reserved_special_token_3|>",         "<|start_header_id|>",         "<|end_header_id|>",         "<|reser...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `state_dict`

Occurrences: 19

Context: ...f:         json.dump(text, f)   def write_weights(state_dict, index_dict, param_count, filename):     for k, v...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `store_true`

Occurrences: 2

Context: ...` instead of saving it locally.",         action="store_true",         default=False,     )     parser.add_arg...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `system_message`

Occurrences: 3

Context: ...ages[0]['role'] == 'system' -%}"     "    {%- set system_message = messages[0]['content']|trim %}\n"     "    {%- ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...t argparse import gc import json import os import tempfile import warnings  import torch from timm.models.ev...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `text_config`

Occurrences: 3

Context: ...else:             rope_parameters = None          text_config = LlamaConfig(             hidden_size=dim,      ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `tie_word_embeddings`

Occurrences: 5

Context: ...     max_position_embeddings = context_length     tie_word_embeddings = model_params.get("weight_tying", False)     pro...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `tile_size`

Occurrences: 7

Context: ...cessor_class": "PerceptionLMProcessor",     }     tile_size = params["model"]["vision_model"]["image_size"]  ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `timm.models.eva`

Occurrences: 1

Context: ...mport tempfile import warnings  import torch from timm.models.eva import checkpoint_filter_fn from tokenizers impor...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `timm_model`

Occurrences: 1

Context: ...ncoder)         state_dict = {"model.vision_tower.timm_model." + k: v for k, v in state_dict.items()}         ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `timm_wrapper`

Occurrences: 1

Context: ...ptionLMVideoProcessor, ) from transformers.models.timm_wrapper.configuration_timm_wrapper import TimmWrapperConf...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `tmp_model_path`

Occurrences: 8

Context: ... dim2)      with tempfile.TemporaryDirectory() as tmp_model_path:         print(f"Fetching all parameters from the...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...tionLMConfig(             text_config=text_config.to_dict(),             vision_config=vision_config.to_dic...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `tok_embeddings`

Occurrences: 1

Context: ...odel.language_model.embed_tokens.weight": loaded["tok_embeddings.weight"],             "model.language_model.norm....

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `tokenizer_class`

Occurrences: 3

Context: ...se, ):     print("Converting the tokenizer.")     tokenizer_class = LlamaTokenizer if LlamaTokenizerFast is None el...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `tokenizer_object`

Occurrences: 1

Context: ..._tokenizer = PreTrainedTokenizerFast(             tokenizer_object=tokenizer,             bos_token="<|begin_of_text...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `tokenizer_path`

Occurrences: 5

Context: ...           ]         )   def write_tokenizer(     tokenizer_path,     input_tokenizer_path,     special_tokens=Non...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `tokenizers`

Occurrences: 3

Context: ... timm.models.eva import checkpoint_filter_fn from tokenizers import AddedToken, processors  from transformers ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `torch`

Occurrences: 10

Context: ...import os import tempfile import warnings  import torch from timm.models.eva import checkpoint_filter_fn ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `total_size`

Occurrences: 1

Context: ... Write configs         index_dict["metadata"] = {"total_size": param_count * 2}         write_json(index_dict,...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `transformers`

Occurrences: 12

Context: ...om tokenizers import AddedToken, processors  from transformers import (     GenerationConfig,     LlamaConfig,  ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `transformers.convert_slow_tokenizer`

Occurrences: 1

Context: ...amaTokenizer,     PreTrainedTokenizerFast, ) from transformers.convert_slow_tokenizer import TikTokenConverter from transformers.models...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `transformers.models.auto.modeling_auto`

Occurrences: 1

Context: ...vert_slow_tokenizer import TikTokenConverter from transformers.models.auto.modeling_auto import AutoModel from transformers.models.percept...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `transformers.models.perception_lm.configuration_perception_lm`

Occurrences: 1

Context: ...s.models.auto.modeling_auto import AutoModel from transformers.models.perception_lm.configuration_perception_lm import (     PerceptionLMConfig, ) from transform...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `transformers.models.perception_lm.image_processing_perception_lm_fast`

Occurrences: 1

Context: ...eption_lm import (     PerceptionLMConfig, ) from transformers.models.perception_lm.image_processing_perception_lm_fast import (     PerceptionLMImageProcessorFast, ) fr...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `transformers.models.perception_lm.modeling_perception_lm`

Occurrences: 1

Context: ...port (     PerceptionLMImageProcessorFast, ) from transformers.models.perception_lm.modeling_perception_lm import (     PerceptionLMForConditionalGeneration...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `transformers.models.perception_lm.processing_perception_lm`

Occurrences: 1

Context: ...     PerceptionLMForConditionalGeneration, ) from transformers.models.perception_lm.processing_perception_lm import (     PerceptionLMProcessor, ) from transf...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `transformers.models.perception_lm.video_processing_perception_lm`

Occurrences: 1

Context: ...ion_lm import (     PerceptionLMProcessor, ) from transformers.models.perception_lm.video_processing_perception_lm import (     PerceptionLMVideoProcessor, ) from t...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `transformers.models.timm_wrapper.configuration_timm_wrapper`

Occurrences: 1

Context: ...m import (     PerceptionLMVideoProcessor, ) from transformers.models.timm_wrapper.configuration_timm_wrapper import TimmWrapperConfig   try:     from transfor...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `trim_offsets`

Occurrences: 2

Context: ...sors.Sequence(     [         processors.ByteLevel(trim_offsets=False),         processors.TemplateProcessing(   ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ...      f"model.language_model.layers.{layer_i}.mlp.up_proj.weight": loaded[                     f"layers.{la...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `update_post_processor`

Occurrences: 2

Context: ...dd_special_tokens=False         )[0]         self.update_post_processor(self.converted_tokenizer)         # finer special...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `use_cls_token`

Occurrences: 1

Context: ...,             vision_use_cls_token=vision_params["use_cls_token"],             image_token_id=tokenizer.image_tok...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `use_ln_post`

Occurrences: 1

Context: ...      "use_post_transformer_norm": vision_params["use_ln_post"],                 "init_values": vision_params["...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `use_post_transformer_norm`

Occurrences: 1

Context: ...              "global_pool": "",                 "use_post_transformer_norm": vision_params["use_ln_post"],                 "...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `use_scaled_rope`

Occurrences: 3

Context: ... t in ["<|end_of_text|>", "<|eot_id|>"]]          use_scaled_rope = model_params["use_scaled_rope"]         if use_...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `use_temp_dir`

Occurrences: 2

Context: ...on,                 private=True,                 use_temp_dir=True,             )         else:             pri...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...f"model.language_model.layers.{layer_i}.self_attn.v_proj.weight": loaded[                     f"layers.{la...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `video_preprocessor`

Occurrences: 2

Context: ...eight": tile_size, "width": tile_size},     }     video_preprocessor = PerceptionLMVideoProcessor(**video_preprocessor...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `video_preprocessor_config`

Occurrences: 2

Context: ...ageProcessorFast(**image_preprocessor_config)     video_preprocessor_config = {         "video_processor_type": "PerceptionLM...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `video_processing_perception_lm`

Occurrences: 1

Context: ...ocessor, ) from transformers.models.perception_lm.video_processing_perception_lm import (     PerceptionLMVideoProcessor, ) from t...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `video_processor`

Occurrences: 1

Context: ...      image_processor=image_preprocessor,         video_processor=video_preprocessor,         tokenizer=tokenizer, ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `video_processor_type`

Occurrences: 1

Context: ...onfig)     video_preprocessor_config = {         "video_processor_type": "PerceptionLMVideoProcessor",         "size": {...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `video_token`

Occurrences: 2

Context: ...     "image_token": "<|image|>",                 "video_token": "<|video|>",                 "pad_token": "<|en...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `video_token_id`

Occurrences: 3

Context: ...ge_token_id=tokenizer.image_token_id,             video_token_id=tokenizer.video_token_id,         )          conf...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `vision_config`

Occurrences: 4

Context: ...on_params['width']} width"             )          vision_config = TimmWrapperConfig.from_pretrained(             ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `vision_input_type`

Occurrences: 2

Context: ...type": "PerceptionLMImageProcessorFast",         "vision_input_type": params["data"]["vision_input_type"],         "t...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `vision_model`

Occurrences: 5

Context: ...layers + 2}.bin"         state_dict = {k.replace("vision_model.", ""): v for k, v in loaded.items() if "vision_m...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `vision_params`

Occurrences: 18

Context: ...in loaded.items() if "vision_model" in k}         vision_params = model_params["vision_model"]         if vision_...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `vision_projector`

Occurrences: 4

Context: ...l.multi_modal_projector.linear_1.weight": loaded["vision_projector.projector.0.weight"],             "model.multi_mo...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `vision_tower`

Occurrences: 1

Context: ... perception_encoder)         state_dict = {"model.vision_tower.timm_model." + k: v for k, v in state_dict.items(...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `vision_use_cls_token`

Occurrences: 1

Context: ...ooling_ratio=projector_pooling_ratio,             vision_use_cls_token=vision_params["use_cls_token"],             image...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `vocab_file`

Occurrences: 2

Context: ...nverter):     def __init__(         self,         vocab_file,         special_tokens=None,         context_len...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ..._key_value_heads=num_key_value_heads,             vocab_size=len(tokenizer),             rope_theta=base,     ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `warnings`

Occurrences: 3

Context: ...t gc import json import os import tempfile import warnings  import torch from timm.models.eva import checkpo...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `weight_map`

Occurrences: 5

Context: ...r k, v in state_dict.items():         index_dict["weight_map"][k] = filename         param_count += v.numel() ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `weight_tying`

Occurrences: 1

Context: ...ength     tie_word_embeddings = model_params.get("weight_tying", False)     projector_pooling_ratio = model_para...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `weights_only`

Occurrences: 2

Context: ...              map_location="cpu",                 weights_only=True,             )         else:             # S...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `write_json`

Occurrences: 2

Context: ...ath, "r") as f:         return json.load(f)   def write_json(text, path):     with open(path, "w") as f:      ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `write_model`

Occurrences: 2

Context: ...f"Saved {filename}")     return param_count   def write_model(     model_path,     input_base_path,     params,...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `write_tokenizer`

Occurrences: 2

Context: ...                 ),             ]         )   def write_tokenizer(     tokenizer_path,     input_tokenizer_path,   ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

### `write_weights`

Occurrences: 1

Context: ...path, "w") as f:         json.dump(text, f)   def write_weights(state_dict, index_dict, param_count, filename):  ...

[View in documentation](convert_perception_lm_weights_to_hf.py_docs.md)

