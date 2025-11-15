# Keywords: convert_csm.py

**File**: `src/transformers/models/csm/convert_csm.py`
**Keywords extracted**: 107

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...ccessfully.")   def main():     parser = argparse.ArgumentParser(description="Convert Csm weights to HuggingFace f...

[View in documentation](convert_csm.py_docs.md)

### `AutoFeatureExtractor`

Occurrences: 2

Context: ...emplateProcessing  from transformers import (     AutoFeatureExtractor,     AutoTokenizer,     CsmConfig,     CsmDepthDe...

[View in documentation](convert_csm.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...ansformers import (     AutoFeatureExtractor,     AutoTokenizer,     CsmConfig,     CsmDepthDecoderConfig,     Cs...

[View in documentation](convert_csm.py_docs.md)

### `CsmConfig`

Occurrences: 2

Context: ...     AutoFeatureExtractor,     AutoTokenizer,     CsmConfig,     CsmDepthDecoderConfig,     CsmForConditional...

[View in documentation](convert_csm.py_docs.md)

### `CsmDepthDecoderConfig`

Occurrences: 2

Context: ...eExtractor,     AutoTokenizer,     CsmConfig,     CsmDepthDecoderConfig,     CsmForConditionalGeneration,     CsmProcesso...

[View in documentation](convert_csm.py_docs.md)

### `CsmForConditionalGeneration`

Occurrences: 3

Context: ...er,     CsmConfig,     CsmDepthDecoderConfig,     CsmForConditionalGeneration,     CsmProcessor,     MimiModel, ) from transfor...

[View in documentation](convert_csm.py_docs.md)

### `CsmProcessor`

Occurrences: 2

Context: ...coderConfig,     CsmForConditionalGeneration,     CsmProcessor,     MimiModel, ) from transformers.utils.hub imp...

[View in documentation](convert_csm.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_csm.py_docs.md)

### `MimiModel`

Occurrences: 2

Context: ...smForConditionalGeneration,     CsmProcessor,     MimiModel, ) from transformers.utils.hub import cached_file...

[View in documentation](convert_csm.py_docs.md)

### `TemplateProcessing`

Occurrences: 2

Context: ...e  import torch from tokenizers.processors import TemplateProcessing  from transformers import (     AutoFeatureExtrac...

[View in documentation](convert_csm.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...rt Csm weights to HuggingFace format")     parser.add_argument(         "--input_path_or_repo",         type=str...

[View in documentation](convert_csm.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ions and # limitations under the License.  import argparse import gc import os import re  import torch from ...

[View in documentation](convert_csm.py_docs.md)

### `audio_embeddings`

Occurrences: 1

Context: ...r"text_embeddings":   r"embed_text_tokens",     r"audio_embeddings": r"backbone_model.embed_tokens.embed_audio_token...

[View in documentation](convert_csm.py_docs.md)

### `audio_eos`

Occurrences: 3

Context: ...    # }     # "128003": {     #     "content": "<|audio_eos|>",     #     ...     # }     print(         "Tok...

[View in documentation](convert_csm.py_docs.md)

### `audio_head`

Occurrences: 1

Context: ...                                r"lm_head",     r"audio_head":                  r"depth_decoder.codebooks_head...

[View in documentation](convert_csm.py_docs.md)

### `backbone_model`

Occurrences: 4

Context: ...     r"backbone\.layers\.(\d+)":                r"backbone_model.layers.\1",     r"decoder\.layers\.(\d+)":       ...

[View in documentation](convert_csm.py_docs.md)

### `bos_token`

Occurrences: 2

Context: ...retrained(tokenizer_name)         bos = tokenizer.bos_token         eos = tokenizer.eos_token         tokeniz...

[View in documentation](convert_csm.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ...             special_tokens=[(f"{bos}", tokenizer.bos_token_id), (f"{eos}", tokenizer.eos_token_id)],         ) ...

[View in documentation](convert_csm.py_docs.md)

### `cached_file`

Occurrences: 2

Context: ...  MimiModel, ) from transformers.utils.hub import cached_file   # fmt: off ORIGINAL_TO_CONVERTED_KEY_MAPPING = ...

[View in documentation](convert_csm.py_docs.md)

### `chat_template`

Occurrences: 3

Context: ...cessor(output_dir, codec_model_path_or_repo):     chat_template = "\n{%- for message in messages %}\n    {#-- Val...

[View in documentation](convert_csm.py_docs.md)

### `codebooks_head`

Occurrences: 1

Context: ...  r"audio_head":                  r"depth_decoder.codebooks_head.weight",     r"projection":          r"depth_deco...

[View in documentation](convert_csm.py_docs.md)

### `codec_config`

Occurrences: 1

Context: ...        },     )      config = CsmConfig(         codec_config=codec_model.config,         depth_decoder_config=...

[View in documentation](convert_csm.py_docs.md)

### `codec_model`

Occurrences: 6

Context: ...)     os.makedirs(output_dir, exist_ok=True)      codec_model = MimiModel.from_pretrained(codec_model_path_or_r...

[View in documentation](convert_csm.py_docs.md)

### `codec_model_path_or_repo`

Occurrences: 7

Context: ...odel(     input_path_or_repo,     model_name,     codec_model_path_or_repo,     output_dir,     safe_serialization=True, ): ...

[View in documentation](convert_csm.py_docs.md)

### `codec_state_dict`

Occurrences: 2

Context: ...ix to every key in the codec model state dict     codec_state_dict = {f"codec_model.{k}": v for k, v in codec_model....

[View in documentation](convert_csm.py_docs.md)

### `content_types`

Occurrences: 7

Context: ...n    {#-- Collect content types --#}\n    {%- set content_types = content | map(attribute='type') | list %}\n    ...

[View in documentation](convert_csm.py_docs.md)

### `convert_key`

Occurrences: 2

Context: ...reshape(dim1, dim2)     return input_tensor   def convert_key(key, mapping):     for pattern, replacement in ma...

[View in documentation](convert_csm.py_docs.md)

### `current_parameter`

Occurrences: 5

Context: ...y(key, ORIGINAL_TO_CONVERTED_KEY_MAPPING)         current_parameter = value          # Post-process the current_param...

[View in documentation](convert_csm.py_docs.md)

### `depth_decoder`

Occurrences: 7

Context: ....\1",     r"decoder\.layers\.(\d+)":            r"depth_decoder.model.layers.\1",      r"attn":                  ...

[View in documentation](convert_csm.py_docs.md)

### `depth_decoder_config`

Occurrences: 9

Context: ...refore, we convert values to equivalent ones      depth_decoder_config = CsmDepthDecoderConfig(         rope_parameters=...

[View in documentation](convert_csm.py_docs.md)

### `depth_decoder_do_sample`

Occurrences: 1

Context: ...fig.temperature = 0.9     model.generation_config.depth_decoder_do_sample = True     model.generation_config.depth_decoder_...

[View in documentation](convert_csm.py_docs.md)

### `depth_decoder_temperature`

Occurrences: 1

Context: ...th_decoder_top_k = 50     model.generation_config.depth_decoder_temperature = 0.9      print("Saving the model.")     model.s...

[View in documentation](convert_csm.py_docs.md)

### `depth_decoder_top_k`

Occurrences: 1

Context: ...oder_do_sample = True     model.generation_config.depth_decoder_top_k = 50     model.generation_config.depth_decoder_te...

[View in documentation](convert_csm.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...from_pretrained(output_dir, dtype=torch.bfloat16, device_map="auto")     print("Model reloaded successfully.")...

[View in documentation](convert_csm.py_docs.md)

### `dim_per_head`

Occurrences: 7

Context: ..._heads": config.num_key_value_heads,             "dim_per_head": config.head_dim,             "key_value_dim": c...

[View in documentation](convert_csm.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ....max_new_tokens = 125     model.generation_config.do_sample = True     model.generation_config.top_k = 50    ...

[View in documentation](convert_csm.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ...                                                r"down_proj",     r"w3":                                     ...

[View in documentation](convert_csm.py_docs.md)

### `embed_audio_tokens`

Occurrences: 2

Context: ..."audio_embeddings": r"backbone_model.embed_tokens.embed_audio_tokens",      r"codebook0_head":                        ...

[View in documentation](convert_csm.py_docs.md)

### `embed_text_tokens`

Occurrences: 1

Context: ...         r"up_proj",      r"text_embeddings":   r"embed_text_tokens",     r"audio_embeddings": r"backbone_model.embed...

[View in documentation](convert_csm.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...okens",     r"audio_embeddings": r"backbone_model.embed_tokens.embed_audio_tokens",      r"codebook0_head":     ...

[View in documentation](convert_csm.py_docs.md)

### `eos_token`

Occurrences: 3

Context: ...bos = tokenizer.bos_token         eos = tokenizer.eos_token         tokenizer._tokenizer.post_processor = Tem...

[View in documentation](convert_csm.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...}", tokenizer.bos_token_id), (f"{eos}", tokenizer.eos_token_id)],         )          return tokenizer      token...

[View in documentation](convert_csm.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...nverting the model.")     os.makedirs(output_dir, exist_ok=True)      codec_model = MimiModel.from_pretraine...

[View in documentation](convert_csm.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: ...r = AutoTokenizer.from_pretrained(output_dir)     feature_extractor = AutoFeatureExtractor.from_pretrained(codec_mode...

[View in documentation](convert_csm.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ..._dir, exist_ok=True)      codec_model = MimiModel.from_pretrained(codec_model_path_or_repo)     codec_model.config....

[View in documentation](convert_csm.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...                                                r"gate_proj",     r"w2":                                     ...

[View in documentation](convert_csm.py_docs.md)

### `generation_config`

Occurrences: 8

Context: ...r_path      # default generation config     model.generation_config._from_model_config = False     model.generation_c...

[View in documentation](convert_csm.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...y_value_heads,             "dim_per_head": config.head_dim,             "key_value_dim": config.head_dim * c...

[View in documentation](convert_csm.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...ig.num_key_value_heads,             "dim": config.hidden_size,         },         "depth_decoder": {           ...

[View in documentation](convert_csm.py_docs.md)

### `high_freq_factor`

Occurrences: 4

Context: ... rope_parameters={     # 	"factor": 32.0,     # 	"high_freq_factor": 4.0,     # 	"low_freq_factor": 1.0,     # 	"ori...

[View in documentation](convert_csm.py_docs.md)

### `https`

Occurrences: 2

Context: ....")   def write_tokenizer(output_dir):     # from https://github.com/SesameAILabs/csm/blob/2d720827843b65...

[View in documentation](convert_csm.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ...   r"sa_norm.scale":                            r"input_layernorm.weight",     r"mlp_norm.scale":                  ...

[View in documentation](convert_csm.py_docs.md)

### `input_path_or_repo`

Occurrences: 5

Context: ...ement, key)     return key   def write_model(     input_path_or_repo,     model_name,     codec_model_path_or_repo,   ...

[View in documentation](convert_csm.py_docs.md)

### `input_tensor`

Occurrences: 8

Context: ....norm.weight", } # fmt: on   def permute_for_rope(input_tensor, n_heads, dim1, dim2):     """     When you go fr...

[View in documentation](convert_csm.py_docs.md)

### `inputs_embeds_projector`

Occurrences: 1

Context: ...    r"projection":          r"depth_decoder.model.inputs_embeds_projector",      r"sa_norm.scale":                         ...

[View in documentation](convert_csm.py_docs.md)

### `is_last`

Occurrences: 2

Context: ...nt | map(attribute='type') | list %}\n    {%- set is_last = loop.last %}\n\n    {#-- Last message validatio...

[View in documentation](convert_csm.py_docs.md)

### `key_value_dim`

Occurrences: 3

Context: ...    "dim_per_head": config.head_dim,             "key_value_dim": config.head_dim * config.num_key_value_heads,  ...

[View in documentation](convert_csm.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...head":                                          r"lm_head",     r"audio_head":                  r"depth_dec...

[View in documentation](convert_csm.py_docs.md)

### `load_llama3_tokenizer`

Occurrences: 2

Context: ...bb4445b1c0a4f59e646f/generator.py#L22-L36     def load_llama3_tokenizer():         """         https://github.com/hugging...

[View in documentation](convert_csm.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...l = CsmForConditionalGeneration(config)     model.load_state_dict(state_dict, strict=True, assign=True)     print("...

[View in documentation](convert_csm.py_docs.md)

### `low_freq_factor`

Occurrences: 4

Context: ...r": 32.0,     # 	"high_freq_factor": 4.0,     # 	"low_freq_factor": 1.0,     # 	"original_max_position_embeddings":...

[View in documentation](convert_csm.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...el_path}...")     loaded = torch.load(model_path, map_location="cpu")      print("Converting model...")     stat...

[View in documentation](convert_csm.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ..._model_config = False     model.generation_config.max_new_tokens = 125     model.generation_config.do_sample = Tru...

[View in documentation](convert_csm.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ..."llama3",     # },     #     # Yet we want to use max_position_embeddings=32, resp. 2048     # This will throw warning as w...

[View in documentation](convert_csm.py_docs.md)

### `mlp_norm`

Occurrences: 1

Context: ...                 r"input_layernorm.weight",     r"mlp_norm.scale":                  r"post_attention_layerno...

[View in documentation](convert_csm.py_docs.md)

### `model_name`

Occurrences: 4

Context: ...ey   def write_model(     input_path_or_repo,     model_name,     codec_model_path_or_repo,     output_dir,   ...

[View in documentation](convert_csm.py_docs.md)

### `model_path`

Occurrences: 3

Context: ...decoder_config.hidden_size,         },     }      model_path = cached_file(         input_path_or_repo,       ...

[View in documentation](convert_csm.py_docs.md)

### `n_heads`

Occurrences: 3

Context: ... } # fmt: on   def permute_for_rope(input_tensor, n_heads, dim1, dim2):     """     When you go from the co...

[View in documentation](convert_csm.py_docs.md)

### `new_key`

Occurrences: 6

Context: ...t)      for key, value in loaded.items():         new_key = convert_key(key, ORIGINAL_TO_CONVERTED_KEY_MAPP...

[View in documentation](convert_csm.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...    params = {         "backbone": {             "num_attention_heads": config.num_attention_heads,             "num_ke...

[View in documentation](convert_csm.py_docs.md)

### `num_heads`

Occurrences: 4

Context: ...          if "q_proj" in new_key:                 num_heads = params[params_keys]["num_attention_heads"]     ...

[View in documentation](convert_csm.py_docs.md)

### `num_key_value_heads`

Occurrences: 7

Context: ..._heads": config.num_attention_heads,             "num_key_value_heads": config.num_key_value_heads,             "dim_pe...

[View in documentation](convert_csm.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...":                                              r"o_proj",     r"w1":                                     ...

[View in documentation](convert_csm.py_docs.md)

### `original_max_position_embeddings`

Occurrences: 5

Context: ...tor": 4.0,     # 	"low_freq_factor": 1.0,     # 	"original_max_position_embeddings": 8192,     # 	"rope_type": "llama3",     # },   ...

[View in documentation](convert_csm.py_docs.md)

### `output_dir`

Occurrences: 14

Context: ...    model_name,     codec_model_path_or_repo,     output_dir,     safe_serialization=True, ):     print("Conve...

[View in documentation](convert_csm.py_docs.md)

### `output_proj`

Occurrences: 1

Context: ...                              r"self_attn",     r"output_proj":                                              r"...

[View in documentation](convert_csm.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...tokenizer = load_llama3_tokenizer()     tokenizer.pad_token = tokenizer.eos_token     tokenizer.save_pretrain...

[View in documentation](convert_csm.py_docs.md)

### `param_dim`

Occurrences: 3

Context: ...rams[params_keys]["dim_per_head"]                 param_dim = params[params_keys]["dim"]                 dim ...

[View in documentation](convert_csm.py_docs.md)

### `params_keys`

Occurrences: 9

Context: ...search("(k|q)_proj.weight", new_key):             params_keys = "backbone" if "backbone" in new_key else "depth...

[View in documentation](convert_csm.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...ave using `safetensors`."     )     args = parser.parse_args()      write_model(         args.input_path_or_re...

[View in documentation](convert_csm.py_docs.md)

### `permute_for_rope`

Occurrences: 2

Context: ... r"backbone_model.norm.weight", } # fmt: on   def permute_for_rope(input_tensor, n_heads, dim1, dim2):     """     W...

[View in documentation](convert_csm.py_docs.md)

### `post_attention_layernorm`

Occurrences: 1

Context: ...eight",     r"mlp_norm.scale":                  r"post_attention_layernorm.weight",     r"decoder.norm.scale":              ...

[View in documentation](convert_csm.py_docs.md)

### `post_processor`

Occurrences: 1

Context: ... tokenizer.eos_token         tokenizer._tokenizer.post_processor = TemplateProcessing(             single=f"{bos}:...

[View in documentation](convert_csm.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ..." in new_key else "depth_decoder"             if "q_proj" in new_key:                 num_heads = params[p...

[View in documentation](convert_csm.py_docs.md)

### `raise_exception`

Occurrences: 6

Context: ... or not message['role'].isdigit() %}\n        {{- raise_exception(\"The role must be an integer or a stringified in...

[View in documentation](convert_csm.py_docs.md)

### `rope_parameters`

Occurrences: 4

Context: ... the depth decoder     # rope_theta=500000,     # rope_parameters={     # 	"factor": 32.0,     # 	"high_freq_factor...

[View in documentation](convert_csm.py_docs.md)

### `rope_theta`

Occurrences: 2

Context: ... originally     # 1 - for the depth decoder     # rope_theta=500000,     # rope_parameters={     # 	"factor": ...

[View in documentation](convert_csm.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ..."original_max_position_embeddings": 8192,     # 	"rope_type": "llama3",     # },     # 2 - for the backbone  ...

[View in documentation](convert_csm.py_docs.md)

### `sa_norm`

Occurrences: 1

Context: ...th_decoder.model.inputs_embeds_projector",      r"sa_norm.scale":                            r"input_layern...

[View in documentation](convert_csm.py_docs.md)

### `safe_serialization`

Occurrences: 6

Context: ...    codec_model_path_or_repo,     output_dir,     safe_serialization=True, ):     print("Converting the model.")     o...

[View in documentation](convert_csm.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...e = 0.9      print("Saving the model.")     model.save_pretrained(output_dir, safe_serialization=safe_serialization...

[View in documentation](convert_csm.py_docs.md)

### `self_attn`

Occurrences: 1

Context: ...                                                r"self_attn",     r"output_proj":                            ...

[View in documentation](convert_csm.py_docs.md)

### `special_tokens`

Occurrences: 1

Context: ...0 $A:0 {eos}:0 {bos}:1 $B:1 {eos}:1",             special_tokens=[(f"{bos}", tokenizer.bos_token_id), (f"{eos}", t...

[View in documentation](convert_csm.py_docs.md)

### `state_dict`

Occurrences: 9

Context: ...tion="cpu")      print("Converting model...")     state_dict = {}      # -----------------------     # convert...

[View in documentation](convert_csm.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...argument(         "--safe_serialization", action="store_true", default=True, help="Whether or not to save usin...

[View in documentation](convert_csm.py_docs.md)

### `text_embeddings`

Occurrences: 1

Context: ...                               r"up_proj",      r"text_embeddings":   r"embed_text_tokens",     r"audio_embeddings"...

[View in documentation](convert_csm.py_docs.md)

### `tokenizer_config`

Occurrences: 2

Context: ..._pretrained(output_dir)      # manually modify in tokenizer_config.json     # "128002": {     #     "content": "<|AU...

[View in documentation](convert_csm.py_docs.md)

### `tokenizer_name`

Occurrences: 2

Context: ...22794#issuecomment-2092623992         """         tokenizer_name = "meta-llama/Llama-3.2-1B"         tokenizer = A...

[View in documentation](convert_csm.py_docs.md)

### `tokenizers.processors`

Occurrences: 1

Context: ... import gc import os import re  import torch from tokenizers.processors import TemplateProcessing  from transformers impo...

[View in documentation](convert_csm.py_docs.md)

### `top_k`

Occurrences: 1

Context: ...nfig.do_sample = True     model.generation_config.top_k = 50     model.generation_config.temperature = 0....

[View in documentation](convert_csm.py_docs.md)

### `torch`

Occurrences: 4

Context: ...rt argparse import gc import os import re  import torch from tokenizers.processors import TemplateProcess...

[View in documentation](convert_csm.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...nizers.processors import TemplateProcessing  from transformers import (     AutoFeatureExtractor,     AutoTokeni...

[View in documentation](convert_csm.py_docs.md)

### `transformers.utils.hub`

Occurrences: 1

Context: ...neration,     CsmProcessor,     MimiModel, ) from transformers.utils.hub import cached_file   # fmt: off ORIGINAL_TO_CONVE...

[View in documentation](convert_csm.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ...                                                r"up_proj",      r"text_embeddings":   r"embed_text_tokens"...

[View in documentation](convert_csm.py_docs.md)

### `write_model`

Occurrences: 2

Context: ...b(pattern, replacement, key)     return key   def write_model(     input_path_or_repo,     model_name,     code...

[View in documentation](convert_csm.py_docs.md)

### `write_processor`

Occurrences: 2

Context: ...udio_eos|>",     #     ...     # }     """)   def write_processor(output_dir, codec_model_path_or_repo):     chat_t...

[View in documentation](convert_csm.py_docs.md)

### `write_tokenizer`

Occurrences: 2

Context: ...)     print("Model reloaded successfully.")   def write_tokenizer(output_dir):     # from https://github.com/Sesame...

[View in documentation](convert_csm.py_docs.md)

