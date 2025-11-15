# Keywords: convert_ovis2_weights_to_hf.py

**File**: `src/transformers/models/ovis2/convert_ovis2_weights_to_hf.py`
**Keywords extracted**: 122

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...the conversion pipeline."""     parser = argparse.ArgumentParser(description="Convert Ovis2 model to HF format")  ...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `AutoModelForImageTextToText`

Occurrences: 2

Context: ...ansformers import (     AutoModelForCausalLM,     AutoModelForImageTextToText,     AutoProcessor,     AutoTokenizer, ) from tra...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...ForCausalLM,     AutoModelForImageTextToText,     AutoProcessor,     AutoTokenizer, ) from transformers.models.au...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...toModelForImageTextToText,     AutoProcessor,     AutoTokenizer, ) from transformers.models.auto.configuration_au...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `CONFIG_MAPPING_NAMES`

Occurrences: 3

Context: ...ransformers.models.auto.configuration_auto import CONFIG_MAPPING_NAMES from transformers.models.ovis2.configuration_ovis...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `Image`

Occurrences: 2

Context: ... re  import requests import torch from PIL import Image  from transformers import (     AutoModelForCausa...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `Ovis2Config`

Occurrences: 3

Context: ...nsformers.models.ovis2.configuration_ovis2 import Ovis2Config, Ovis2VisionConfig from transformers.models.ovis2...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `Ovis2ForConditionalGeneration`

Occurrences: 3

Context: ...m transformers.models.ovis2.modeling_ovis2 import Ovis2ForConditionalGeneration from transformers.models.ovis2.processing_ovis2 i...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `Ovis2ImageProcessor`

Occurrences: 2

Context: ...ormers.models.ovis2.image_processing_ovis2 import Ovis2ImageProcessor from transformers.models.ovis2.modeling_ovis2 imp...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `Ovis2Processor`

Occurrences: 2

Context: ...transformers.models.ovis2.processing_ovis2 import Ovis2Processor from transformers.models.qwen2.configuration_qwen...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `Qwen2Config`

Occurrences: 2

Context: ...nsformers.models.qwen2.configuration_qwen2 import Qwen2Config   # Constants CONTEXT_LENGTH = 32768  # multimoda...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...on="Convert Ovis2 model to HF format")     parser.add_argument(         "--model_name_or_path",         default=...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `add_generation_prompt`

Occurrences: 2

Context: ...{{'<|im_end|>\n'}}"     "{% endfor %}"     "{% if add_generation_prompt %}"     "{{'<|im_start|>assistant\n' }}"     "{% ...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...r.model_max_length = CONTEXT_LENGTH     tokenizer.add_special_tokens({"additional_special_tokens": SPECIAL_TOKENS})   ...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `additional_special_tokens`

Occurrences: 1

Context: ...CONTEXT_LENGTH     tokenizer.add_special_tokens({"additional_special_tokens": SPECIAL_TOKENS})     tokenizer.chat_template = ...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ...t(url, stream=True).raw)     messages = processor.apply_chat_template(messages, tokenize=False, add_generation_prompt=T...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ions and # limitations under the License.  import argparse import os import re  import requests import torch...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `auto_map`

Occurrences: 1

Context: ...r_path",     "_attn_implementation_autoset",     "auto_map",     "use_bfloat16",     "use_flash_attn",     "...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `backbone`

Occurrences: 2

Context: ...                     r"model.vision_tower",     r"backbone":                                    r"transforme...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `backbone_config`

Occurrences: 11

Context: ...ig_config.visual_tokenizer_config.to_dict()     # backbone_config = visual_tokenizer_config.pop("backbone_config") ...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...ids, output_ids)]         output_text = processor.batch_decode(generated_ids, skip_special_tokens=True)         ...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `chat_template`

Occurrences: 2

Context: ...l_special_tokens": SPECIAL_TOKENS})     tokenizer.chat_template = CHAT_TEMPLATE     setattr(tokenizer, "image_tok...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `configuration_auto`

Occurrences: 1

Context: ...   AutoTokenizer, ) from transformers.models.auto.configuration_auto import CONFIG_MAPPING_NAMES from transformers.mod...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `convert_model`

Occurrences: 2

Context: ..._dict[key] = val      return new_state_dict   def convert_model(model_name_or_path):     """     Convert and save...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `convert_orig2hf`

Occurrences: 2

Context: ...    ).eval()      return model.state_dict()   def convert_orig2hf(state_dict, dim):     """     Convert original st...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ...   setattr(tokenizer, "image_token_id", tokenizer.convert_tokens_to_ids(tokenizer.image_token))      return tokenizer   d...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `create_image_processor`

Occurrences: 2

Context: ...kenizer.image_token))      return tokenizer   def create_image_processor(save_dir):     """     Create and save an image p...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `create_tokenizer`

Occurrences: 2

Context: ...start|>assistant\n' }}"     "{% endif %}" )   def create_tokenizer(model_name_or_path, save_dir):     """     Create...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `crop_to_patches`

Occurrences: 1

Context: ...   image_processor = Ovis2ImageProcessor(         crop_to_patches=True,         size={"height": 448, "width": 448},...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...ds = model.generate(**inputs, max_new_tokens=128, do_sample=False)         generated_ids = [output_ids[len(in...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ...p.fc2":                                     r"ffn.down_proj",     r"mlp.fc3":                                ...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...s.save_dir,     )      os.makedirs(args.save_dir, exist_ok=True)      # Convert and save the model     model...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `extract_vision_config_from_original`

Occurrences: 2

Context: ...th": 448},     )     return image_processor   def extract_vision_config_from_original(orig_config):     """     Extract and format visi...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...d tokenizer     """     tokenizer = AutoTokenizer.from_pretrained(model_name_or_path, return_token_type_ids=False) ...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...p.fc1":                                     r"ffn.gate_proj",     r"mlp.fc2":                                ...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ...uts, max_new_tokens=128, do_sample=False)         generated_ids = [output_ids[len(input_ids) :] for input_ids, ou...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `get_ovis2_config`

Occurrences: 2

Context: ...tems() if k not in UNNECESSARY_CONFIG_KEYS}   def get_ovis2_config(model_name_or_path):     """     Create an Ovis2 ...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `head_linear`

Occurrences: 1

Context: ...r"head.0":                                      r"head_linear",     r"head.1":                                 ...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `head_norm`

Occurrences: 1

Context: ...r"head.1":                                      r"head_norm",     r"vte.weight":                             ...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...from backbone config     visual_tokenizer_config["hidden_size"] = orig_config.visual_tokenizer_config.backbone_...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `hub_dir`

Occurrences: 3

Context: ...model and processors")     parser.add_argument("--hub_dir", default="thisisiron/Ovis2-2B-hf", help="Hub rep...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `im_end`

Occurrences: 2

Context: ...<|im_start|>system\nYou are a helpful assistant.<|im_end|>\n"     "{% for message in messages %}"     "{{'...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `im_start`

Occurrences: 3

Context: ...mplate for the tokenizer CHAT_TEMPLATE = (     "<|im_start|>system\nYou are a helpful assistant.<|im_end|>\n...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `image_processor`

Occurrences: 5

Context: ...       The configured image processor     """     image_processor = Ovis2ImageProcessor(         crop_to_patches=Tr...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `image_size`

Occurrences: 2

Context: ..._config.rms_norm_eps     visual_tokenizer_config["image_size"] = orig_config.visual_tokenizer_config.backbone_...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `image_token`

Occurrences: 2

Context: ..._template = CHAT_TEMPLATE     setattr(tokenizer, "image_token", "<IMG_ATOM>")  # 151665     setattr(tokenizer, ...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `image_token_id`

Occurrences: 1

Context: ..., "<IMG_ATOM>")  # 151665     setattr(tokenizer, "image_token_id", tokenizer.convert_tokens_to_ids(tokenizer.image...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `inference_mode`

Occurrences: 1

Context: ...pixel_values"].to(torch.bfloat16)      with torch.inference_mode():         output_ids = model.generate(**inputs, ...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `initializer_range`

Occurrences: 2

Context: ...     vocab_size=llm_config["vocab_size"],         initializer_range=llm_config["initializer_range"],     )   def load...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...le=False)         generated_ids = [output_ids[len(input_ids) :] for input_ids, output_ids in zip(inputs.input...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...e_config.hidden_size     visual_tokenizer_config["intermediate_size"] = (         orig_config.visual_tokenizer_config...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ... new_key_key = key.replace("attn.qkv", "attention.k_proj")             new_state_dict[new_key_key] = state...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `language_model`

Occurrences: 1

Context: ...model":                                   r"model.language_model",     r"llm.lm_head":                            ...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `llm_config`

Occurrences: 8

Context: ... ).config      # Extract and clean LLM config     llm_config = orig_config.llm_config.to_dict()     llm_config...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ...               r"model.language_model",     r"llm.lm_head":                                 r"lm_head", } #...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `load_orig_state_dict`

Occurrences: 2

Context: ...ange=llm_config["initializer_range"],     )   def load_orig_state_dict(model_name_or_path):     """     Load the state d...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...config)     missing_keys, unexpected_keys = model.load_state_dict(new_state_dict, strict=False)      # Report any i...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...():         output_ids = model.generate(**inputs, max_new_tokens=128, do_sample=False)         generated_ids = [ou...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `missing_keys`

Occurrences: 3

Context: ...model = Ovis2ForConditionalGeneration(config)     missing_keys, unexpected_keys = model.load_state_dict(new_stat...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `model_max_length`

Occurrences: 1

Context: ..._path, return_token_type_ids=False)     tokenizer.model_max_length = CONTEXT_LENGTH     tokenizer.add_special_tokens...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `model_name_or_path`

Occurrences: 19

Context: ...n' }}"     "{% endif %}" )   def create_tokenizer(model_name_or_path, save_dir):     """     Create and configure a to...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `multimodal_max_length`

Occurrences: 1

Context: ...en2Config   # Constants CONTEXT_LENGTH = 32768  # multimodal_max_length   # fmt: off  # Mapping from original model key p...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `new_key`

Occurrences: 2

Context: ...m:]          elif "pos_embed" in key:             new_key = key.replace("pos_embed", "position_embedding.we...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `new_key_key`

Occurrences: 2

Context: ..._query] = state_dict[orig_key][:dim]              new_key_key = key.replace("attn.qkv", "attention.k_proj")    ...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `new_key_query`

Occurrences: 2

Context: ...it QKV into separate Q, K, V matrices             new_key_query = key.replace("attn.qkv", "attention.q_proj")    ...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `new_key_value`

Occurrences: 2

Context: ... state_dict[orig_key][dim : 2 * dim]              new_key_value = key.replace("attn.qkv", "attention.v_proj")    ...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `new_state_dict`

Occurrences: 9

Context: ...nverted state dictionary for HF model     """     new_state_dict = {}      for key, val in state_dict.items():    ...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `norm_type`

Occurrences: 1

Context: ...h_attn",     "qk_normalization",     "bias",     "norm_type", ]  # Chat template for the tokenizer CHAT_TEMPL...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ...ermediate_size     )     visual_tokenizer_config["num_attention_heads"] = (         orig_config.visual_tokenizer_config...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `num_channels`

Occurrences: 2

Context: ...ne_config.image_size     visual_tokenizer_config["num_channels"] = orig_config.visual_tokenizer_config.backbone_...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...ttention_heads     )     visual_tokenizer_config["num_hidden_layers"] = (         orig_config.visual_tokenizer_config...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `orig_config`

Occurrences: 15

Context: ...ocessor   def extract_vision_config_from_original(orig_config):     """     Extract and format vision configura...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `orig_key`

Occurrences: 5

Context: ...      for key, val in state_dict.items():         orig_key = key          # Apply regex pattern replacements...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `orig_state_dict`

Occurrences: 2

Context: ...lGeneration"]      # Load and convert weights     orig_state_dict = load_orig_state_dict(model_name_or_path)     ne...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `original`

Occurrences: 9

Context: ...ultimodal_max_length   # fmt: off  # Mapping from original model key patterns to HF key patterns ORIGINAL_TO...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `out_proj`

Occurrences: 1

Context: ...proj":              r"encoder.layers.\1.attention.out_proj",     r"visual_tokenizer":                       ...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `output_ids`

Occurrences: 4

Context: ...loat16)      with torch.inference_mode():         output_ids = model.generate(**inputs, max_new_tokens=128, do...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `output_text`

Occurrences: 2

Context: ...ids in zip(inputs.input_ids, output_ids)]         output_text = processor.batch_decode(generated_ids, skip_spec...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...to the Hugging Face hub"     )      args = parser.parse_args()      # Execute conversion pipeline     print(f"...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `patch_embedding`

Occurrences: 1

Context: ...r"patchifier.proj":                             r"patch_embedding",     r"patchifier.norm":                        ...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `patch_size`

Occurrences: 2

Context: ..._config.num_channels     visual_tokenizer_config["patch_size"] = orig_config.visual_tokenizer_config.backbone_...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...   )     inputs = inputs.to("cuda:0")     inputs["pixel_values"] = inputs["pixel_values"].to(torch.bfloat16)    ...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `pos_embed`

Occurrences: 2

Context: ...lue] = state_dict[orig_key][-dim:]          elif "pos_embed" in key:             new_key = key.replace("pos_e...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `position_embedding`

Occurrences: 1

Context: ...:             new_key = key.replace("pos_embed", "position_embedding.weight")             new_state_dict[new_key] = st...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `post_trunk_norm`

Occurrences: 1

Context: ...                         r"rms_norm",     r"trunk.post_trunk_norm":                       r"rms_norm",     r"trunk....

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 4

Context: ...hing to hub")     parser.add_argument(         "--push_to_hub", action="store_true", help="Whether to push the ...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...ew_key_query = key.replace("attn.qkv", "attention.q_proj")             new_state_dict[new_key_query] = sta...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `qk_normalization`

Occurrences: 1

Context: ...",     "use_bfloat16",     "use_flash_attn",     "qk_normalization",     "bias",     "norm_type", ]  # Chat template...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `qkv_bias`

Occurrences: 2

Context: ...ne_config.patch_size     visual_tokenizer_config["qkv_bias"] = orig_config.visual_tokenizer_config.backbone_...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `requests`

Occurrences: 2

Context: ...nse.  import argparse import os import re  import requests import torch from PIL import Image  from transfor...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...   images=[image],         text=messages,         return_tensors="pt",     )     inputs = inputs.to("cuda:0")     ...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `return_token_type_ids`

Occurrences: 1

Context: ...AutoTokenizer.from_pretrained(model_name_or_path, return_token_type_ids=False)     tokenizer.model_max_length = CONTEXT_L...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `rms_norm`

Occurrences: 2

Context: ...r"patchifier.norm":                             r"rms_norm",     r"trunk.post_trunk_norm":                  ...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `rms_norm_eps`

Occurrences: 2

Context: ..._hidden_layers     )     visual_tokenizer_config["rms_norm_eps"] = orig_config.visual_tokenizer_config.backbone_...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `save_dir`

Occurrences: 16

Context: ... %}" )   def create_tokenizer(model_name_or_path, save_dir):     """     Create and configure a tokenizer fo...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...l_name_or_path=args.model_name_or_path)     model.save_pretrained(args.save_dir)      # Save the processor     proc...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...tput_text = processor.batch_decode(generated_ids, skip_special_tokens=True)         print(output_text)   if __name__ ==...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `state_dict`

Occurrences: 8

Context: ..._remote_code=True,     ).eval()      return model.state_dict()   def convert_orig2hf(state_dict, dim):     """...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...er.add_argument(         "--push_to_hub", action="store_true", help="Whether to push the converted model to th...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `text_config`

Occurrences: 1

Context: ...nal(orig_config)      return Ovis2Config(         text_config=Qwen2Config(**llm_config),         vision_config=...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...izer_config = orig_config.visual_tokenizer_config.to_dict()     # backbone_config = visual_tokenizer_config...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `torch`

Occurrences: 5

Context: ...parse import os import re  import requests import torch from PIL import Image  from transformers import (...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `transformers`

Occurrences: 8

Context: ...requests import torch from PIL import Image  from transformers import (     AutoModelForCausalLM,     AutoModelF...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `transformers.models.auto.configuration_auto`

Occurrences: 1

Context: ...ext,     AutoProcessor,     AutoTokenizer, ) from transformers.models.auto.configuration_auto import CONFIG_MAPPING_NAMES from transformers.mod...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `transformers.models.ovis2.configuration_ovis2`

Occurrences: 1

Context: ...nfiguration_auto import CONFIG_MAPPING_NAMES from transformers.models.ovis2.configuration_ovis2 import Ovis2Config, Ovis2VisionConfig from transf...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `transformers.models.ovis2.image_processing_ovis2`

Occurrences: 1

Context: ..._ovis2 import Ovis2Config, Ovis2VisionConfig from transformers.models.ovis2.image_processing_ovis2 import Ovis2ImageProcessor from transformers.mode...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `transformers.models.ovis2.modeling_ovis2`

Occurrences: 1

Context: ..._processing_ovis2 import Ovis2ImageProcessor from transformers.models.ovis2.modeling_ovis2 import Ovis2ForConditionalGeneration from transfo...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `transformers.models.ovis2.processing_ovis2`

Occurrences: 1

Context: ...g_ovis2 import Ovis2ForConditionalGeneration from transformers.models.ovis2.processing_ovis2 import Ovis2Processor from transformers.models.qw...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `transformers.models.qwen2.configuration_qwen2`

Occurrences: 1

Context: ...ovis2.processing_ovis2 import Ovis2Processor from transformers.models.qwen2.configuration_qwen2 import Qwen2Config   # Constants CONTEXT_LENGTH =...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `trust_remote_code`

Occurrences: 2

Context: ...m_pretrained(         model_name_or_path,         trust_remote_code=True,     ).config      # Extract and clean LLM c...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `unexpected_keys`

Occurrences: 3

Context: ...orConditionalGeneration(config)     missing_keys, unexpected_keys = model.load_state_dict(new_state_dict, strict=Fa...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ...p.fc3":                                     r"ffn.up_proj",     r"head.0":                                 ...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `use_flash_attn`

Occurrences: 1

Context: ...utoset",     "auto_map",     "use_bfloat16",     "use_flash_attn",     "qk_normalization",     "bias",     "norm_t...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `use_temp_dir`

Occurrences: 2

Context: ..._hub:         processor.push_to_hub(args.hub_dir, use_temp_dir=True)         model.push_to_hub(args.hub_dir, use...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...ew_key_value = key.replace("attn.qkv", "attention.v_proj")             new_state_dict[new_key_value] = sta...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `vision_config`

Occurrences: 2

Context: ...   text_config=Qwen2Config(**llm_config),         vision_config=Ovis2VisionConfig(**visual_tokenizer_config),    ...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `vision_tower`

Occurrences: 1

Context: ...al_tokenizer":                            r"model.vision_tower",     r"backbone":                               ...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `visual_embeddings_table`

Occurrences: 1

Context: ...weight":                                  r"model.visual_embeddings_table.weight",     r"llm.model":                       ...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `visual_tokenizer`

Occurrences: 1

Context: ...   r"encoder.layers.\1.attention.out_proj",     r"visual_tokenizer":                            r"model.vision_tower...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `visual_tokenizer_config`

Occurrences: 24

Context: ...eaned vision configuration dictionary     """     visual_tokenizer_config = orig_config.visual_tokenizer_config.to_dict()  ...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...   hidden_size=llm_config["hidden_size"],         vocab_size=llm_config["vocab_size"],         initializer_ran...

[View in documentation](convert_ovis2_weights_to_hf.py_docs.md)

