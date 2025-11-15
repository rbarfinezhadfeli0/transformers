# Keywords: convert_janus_weights_to_hf.py

**File**: `src/transformers/models/janus/convert_janus_weights_to_hf.py`
**Keywords extracted**: 173

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...ccessfully.")   def main():     parser = argparse.ArgumentParser()     parser.add_argument(         "--repo_id",  ...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...snapshot_download  from transformers import (     AutoTokenizer,     JanusConfig,     JanusForConditionalGenerati...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...coding=utf-8 # Copyright 2025 Deepseek AI and The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `JanusConfig`

Occurrences: 2

Context: ...from transformers import (     AutoTokenizer,     JanusConfig,     JanusForConditionalGeneration,     JanusVisi...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `JanusForConditionalGeneration`

Occurrences: 3

Context: ... import (     AutoTokenizer,     JanusConfig,     JanusForConditionalGeneration,     JanusVisionConfig,     JanusVQVAEConfig,    ...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `JanusImageProcessor`

Occurrences: 2

Context: ...ormers.models.janus.image_processing_janus import JanusImageProcessor from transformers.models.janus.processing_janus i...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `JanusProcessor`

Occurrences: 2

Context: ...transformers.models.janus.processing_janus import JanusProcessor   # Mappings MAPPINGS = {     # Vision model     ...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `JanusVisionConfig`

Occurrences: 2

Context: ...nusConfig,     JanusForConditionalGeneration,     JanusVisionConfig,     JanusVQVAEConfig,     LlamaConfig, ) from tr...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `LlamaConfig`

Occurrences: 2

Context: ...     JanusVisionConfig,     JanusVQVAEConfig,     LlamaConfig, ) from transformers.models.janus.image_processin...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `Optional`

Occurrences: 7

Context: ...mport json import os import re from typing import Optional  import torch from accelerate import init_empty_w...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `ValueError`

Occurrences: 8

Context: ...ys = ["k_proj", "v_proj"]     else:         raise ValueError(f"Unrecognized tensor type in key: {key}")      s...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `accelerate`

Occurrences: 1

Context: ...re from typing import Optional  import torch from accelerate import init_empty_weights from huggingface_hub im...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `add_argument`

Occurrences: 7

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--repo_id",         help="HuggingFace H...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `add_generation_prompt`

Occurrences: 3

Context: ...}"     "<|Assistant|>:{%if not (loop.last and not add_generation_prompt and message['content'][0]['type']=='text' and mes...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `additional_special_tokens`

Occurrences: 2

Context: ...oken=special_tokens_map["pad_token"],             additional_special_tokens=special_tokens_map["additional_special_tokens"], ...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `aligner_config`

Occurrences: 6

Context: ...ze"]      # Add aligner params if present     if "aligner_config" in config_data and "params" in config_data["alig...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ided local directory: tmp/hub_code_in """  import argparse import gc import json import os import re from ty...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `attn_pool`

Occurrences: 1

Context: ...layer_norm2",     r"\bvision_model\.vision_tower\.attn_pool\.[^\s$]*": None,     # VQ Model     r"gen_vision_...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `begin_of_image`

Occurrences: 2

Context: ...n": "<image_placeholder>",         "boi_token": "<begin_of_image>",         "eoi_token": "<end_of_image>",     }  ...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `boi_token`

Occurrences: 1

Context: ...   "image_token": "<image_placeholder>",         "boi_token": "<begin_of_image>",         "eoi_token": "<end_...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `boi_token_id`

Occurrences: 1

Context: ...{}     model.generation_config.generation_kwargs["boi_token_id"] = tokenizer.vocab.get("<begin_of_image>")      ...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `bos_token`

Occurrences: 2

Context: ...retrained(             text_model_id,             bos_token=special_tokens_map["bos_token"],             eos_...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `bos_token_id`

Occurrences: 2

Context: ...d_token_id": tokenizer.pad_token_id,             "bos_token_id": tokenizer.bos_token_id,             "eos_token_...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `bvision_model`

Occurrences: 1

Context: ...)norm2(?=\.|\s|$)": r"\g<pre>layer_norm2",     r"\bvision_model\.vision_tower\.attn_pool\.[^\s$]*": None,     # V...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `chat_template`

Occurrences: 1

Context: ...e_processor,         tokenizer=tokenizer,         chat_template=CHAT_TEMPLATE,         use_default_system_prompt=...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `codebook_used`

Occurrences: 1

Context: ... r"\b(gen_vision_model|model\.vqmodel)\.quantize\.codebook_used": None,     # Language model     r"(\s|^)language...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `config`

Occurrences: 10

Context: ...# Load configuration files     required_files = ["config.json", "preprocessor_config.json", "special_token...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `config_data`

Occurrences: 16

Context: ...in(input_path, "config.json"), "r") as f:         config_data = json.load(f)     with open(os.path.join(input_p...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `conv_blocks`

Occurrences: 2

Context: ...b(gen_vision_model|model\.vqmodel)\b.*\.)decoder\.conv_blocks(?=\.|\s|$)": r"\g<pre>decoder.up",     r"(?P<pre>...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `conversion_dict`

Occurrences: 2

Context: ...  """Convert state dict keys to HF format."""     conversion_dict = convert_old_keys_to_new_keys(state_dict)     co...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `convert_janus_weights_to_hf`

Occurrences: 1

Context: ...from root):  python src/transformers/models/janus/convert_janus_weights_to_hf.py --repo_id deepseek-ai/Janus-Pro-1B --local_dir...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `convert_model`

Occurrences: 2

Context: ...or(f"No model files found in {input_path}")   def convert_model(     repo_id=None,     local_dir=None,     text_m...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `convert_old_keys_to_new_keys`

Occurrences: 2

Context: ...neration_prompt%}<|Assistant|>:{%endif%}" )   def convert_old_keys_to_new_keys(state_dict):     keys_as_text = "\n".join(state_d...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `convert_state_dict_to_hf`

Occurrences: 2

Context: ...i]): tensors[i] for i in range(num_splits)}   def convert_state_dict_to_hf(state_dict):     """Convert state dict keys to HF...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `converted_state_dict`

Occurrences: 6

Context: ...ct = convert_old_keys_to_new_keys(state_dict)     converted_state_dict = {}      for old_key, new_key in conversion_dict...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...ConditionalGeneration.from_pretrained(output_dir, device_map="auto")         print("Local model reloaded succe...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `do_normalize`

Occurrences: 1

Context: ...     image_processor_kwargs = {}     for key in ["do_normalize", "image_mean", "image_std", "min_size", "rescale...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `download_dir`

Occurrences: 6

Context: ...        # First try to find files locally         download_dir = snapshot_download(repo_id, revision=revision, l...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...wargs)      vq_config = JanusVQVAEConfig(         embed_dim=config_data["gen_vision_config"]["params"]["n_emb...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `end_of_image`

Occurrences: 1

Context: ...oken": "<begin_of_image>",         "eoi_token": "<end_of_image>",     }      if os.path.exists(tokenizer_json_pa...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `ensure_model_downloaded`

Occurrences: 2

Context: ...squeeze(0)      return converted_state_dict   def ensure_model_downloaded(     repo_id: Optional[str] = None, revision: Opt...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `eoi_token`

Occurrences: 1

Context: ...        "boi_token": "<begin_of_image>",         "eoi_token": "<end_of_image>",     }      if os.path.exists(...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `eos_token`

Occurrences: 2

Context: ...oken=special_tokens_map["bos_token"],             eos_token=special_tokens_map["eos_token"],             pad_...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `eos_token_id`

Occurrences: 2

Context: ...s_token_id": tokenizer.bos_token_id,             "eos_token_id": tokenizer.eos_token_id,         }     )      te...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 2

Context: ... doesn't exist             os.makedirs(local_dir, exist_ok=True)             print(f"Created local directory...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `extra_special_tokens`

Occurrences: 2

Context: ...tokenizer_config["model_max_length"],             extra_special_tokens=special_image_tokens,         )     else:        ...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ... text_model_id:         tokenizer = AutoTokenizer.from_pretrained(             input_path,  # This will load tokeni...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `gen_aligner`

Occurrences: 2

Context: ...\g<pre>mid.block_2",     # Aligner Modules     r"(gen_aligner)\.layers\.0": r"model.generation_aligner.fc1",   ...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `gen_aligner_config`

Occurrences: 2

Context: ...token_size"],         projection_dim=config_data["gen_aligner_config"]["params"]["n_embed"],         depth=config_data...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `gen_embed`

Occurrences: 1

Context: ...r": "model.generation_head.proj_out",     r"(\s|^)gen_embed": r"\1model.generation_embeddings",     r"(\s|^)g...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `gen_head`

Occurrences: 2

Context: ...ayers\.2": r"model.aligner.hidden_layers.0",     "gen_head.output_mlp_projector": "model.generation_head.pro...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `gen_head_config`

Occurrences: 1

Context: ...pth"],         image_token_embed_dim=config_data["gen_head_config"]["params"]["image_token_embed"],     )      # Cr...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `gen_vision_config`

Occurrences: 2

Context: ... JanusVQVAEConfig(         embed_dim=config_data["gen_vision_config"]["params"]["n_embed"],         num_embeddings=co...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `gen_vision_model`

Occurrences: 8

Context: ...\.attn_pool\.[^\s$]*": None,     # VQ Model     r"gen_vision_model": "model.vqmodel",     r"(?P<pre>\b(gen_vision_mo...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `generation_aligner`

Occurrences: 2

Context: ... Modules     r"(gen_aligner)\.layers\.0": r"model.generation_aligner.fc1",     r"(gen_aligner)\.layers\.2": r"model.ge...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `generation_config`

Occurrences: 7

Context: ... JanusForConditionalGeneration(config)      model.generation_config._from_model_config = False     model.generation_c...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `generation_embeddings`

Occurrences: 1

Context: ...head.proj_out",     r"(\s|^)gen_embed": r"\1model.generation_embeddings",     r"(\s|^)gen_head": r"\1model.generation_hea...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `generation_head`

Occurrences: 2

Context: ...s.0",     "gen_head.output_mlp_projector": "model.generation_head.proj_out",     r"(\s|^)gen_embed": r"\1model.gene...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `generation_kwargs`

Occurrences: 3

Context: ...c>")     if not hasattr(model.generation_config, "generation_kwargs"):         model.generation_config.generation_kwa...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `guidance_scale`

Occurrences: 1

Context: ...onfig.temperature = 1     model.generation_config.guidance_scale = 5     model.generation_config.pad_token_id = to...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...n_heads",         "num_key_value_heads",         "hidden_act",         "max_position_embeddings",         "dty...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `hidden_layers`

Occurrences: 2

Context: ..._aligner)\.layers\.2": r"model.generation_aligner.hidden_layers.0",     r"(?<!gen_)(aligner)\.layers\.0": r"model...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...}     for key in [         "vocab_size",         "hidden_size",         "intermediate_size",         "num_hidde...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `hub_code_in`

Occurrences: 2

Context: ...-repo_id deepseek-ai/Janus-Pro-1B --local_dir tmp/hub_code_in --output_dir tmp/hub_code_out --safe_serializatio...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `hub_code_out`

Occurrences: 1

Context: ...o-1B --local_dir tmp/hub_code_in --output_dir tmp/hub_code_out --safe_serialization Using provided local directo...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ch from accelerate import init_empty_weights from huggingface_hub import snapshot_download  from transformers impor...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...ssor_kwargs = {}     for key in ["do_normalize", "image_mean", "image_std", "min_size", "rescale_factor"]:    ...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `image_placeholder`

Occurrences: 3

Context: ...   "{%if not loop.first%}{{'\n'}}{%endif%}"     "<image_placeholder>"     "{%if not loop.last%}{{'\n'}}{%endif%}"    ...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `image_processing_janus`

Occurrences: 1

Context: ...    LlamaConfig, ) from transformers.models.janus.image_processing_janus import JanusImageProcessor from transformers.mode...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...preprocessor_config["image_size"],         }      image_processor = JanusImageProcessor(**image_processor_kwargs)  ...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `image_processor_kwargs`

Occurrences: 4

Context: ...  )      # Create image processor from config     image_processor_kwargs = {}     for key in ["do_normalize", "image_mean"...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `image_size`

Occurrences: 6

Context: ...r_kwargs[key] = preprocessor_config[key]      if "image_size" in preprocessor_config:         image_processor_...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...{}     for key in ["do_normalize", "image_mean", "image_std", "min_size", "rescale_factor"]:         if key i...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `image_token`

Occurrences: 1

Context: ...izer.json")     special_image_tokens = {         "image_token": "<image_placeholder>",         "boi_token": "<b...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `image_token_embed`

Occurrences: 1

Context: ...bed_dim=config_data["gen_head_config"]["params"]["image_token_embed"],     )      # Create the main config     config...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `image_token_embed_dim`

Occurrences: 1

Context: ..."gen_aligner_config"]["params"]["depth"],         image_token_embed_dim=config_data["gen_head_config"]["params"]["image_t...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `image_token_id`

Occurrences: 1

Context: ...sion_config,         vq_config=vq_config,         image_token_id=tokenizer.vocab.get("<image_placeholder>"),     )...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `image_token_size`

Occurrences: 1

Context: ...dings=config_data["gen_vision_config"]["params"]["image_token_size"],         projection_dim=config_data["gen_aligne...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `index_path`

Occurrences: 3

Context: ...ndling both single and sharded files.     """     index_path = os.path.join(input_path, "pytorch_model.bin.ind...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `init_empty_weights`

Occurrences: 2

Context: ...ort Optional  import torch from accelerate import init_empty_weights from huggingface_hub import snapshot_download  fr...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `input_path`

Occurrences: 15

Context: ...  return download_dir   def load_model_state_dict(input_path: str) -> dict:     """     Load model state dict,...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...    "vocab_size",         "hidden_size",         "intermediate_size",         "num_hidden_layers",         "num_atten...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `json`

Occurrences: 19

Context: ...hub_code_in """  import argparse import gc import json import os import re from typing import Optional  ...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...    num_splits = 3         new_keys = ["q_proj", "k_proj", "v_proj"]     elif "kv" in key:         prefix_...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `keys_as_text`

Occurrences: 3

Context: ...def convert_old_keys_to_new_keys(state_dict):     keys_as_text = "\n".join(state_dict.keys())     new_keys_as_te...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `language_config`

Occurrences: 2

Context: ...   "dtype",     ]:         if key in config_data["language_config"]:             text_config_kwargs[key] = config_d...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `language_model`

Occurrences: 4

Context: ...ook_used": None,     # Language model     r"(\s|^)language_model\.model": r"\1model.language_model",     r"\b(mode...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `layer_norm`

Occurrences: 1

Context: ...l\.vision_model)\b.*\.)norm(?=\.|\s|$)": r"\g<pre>layer_norm",     r"(?P<pre>\b(vision_model|model\.vision_mod...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ...odel\.language_model|(?<!model\.)language_model)\.lm_head\.weight": "lm_head.weight", }  CHAT_TEMPLATE = ( ...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `load_model_state_dict`

Occurrences: 2

Context: ...download_dir}")         return download_dir   def load_model_state_dict(input_path: str) -> dict:     """     Load model ...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...ading converted weights into model...")     model.load_state_dict(state_dict, strict=True, assign=True)      # Tie ...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `local_dir`

Occurrences: 24

Context: ...hts_to_hf.py --repo_id deepseek-ai/Janus-Pro-1B --local_dir tmp/hub_code_in --output_dir tmp/hub_code_out --s...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `local_files_only`

Occurrences: 2

Context: ...r = snapshot_download(repo_id, revision=revision, local_files_only=True, local_dir=local_dir)         print(f"Found ...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `map_location`

Occurrences: 2

Context: ...)             shard_dict = torch.load(shard_path, map_location="cpu")             state_dict.update(shard_dict) ...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ..._key_value_heads",         "hidden_act",         "max_position_embeddings",         "dtype",     ]:         if key in confi...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `min_size`

Occurrences: 1

Context: ...y in ["do_normalize", "image_mean", "image_std", "min_size", "rescale_factor"]:         if key in preprocess...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `missing_files`

Occurrences: 3

Context: ...l_tokens_map.json", "tokenizer_config.json"]      missing_files = [f for f in required_files if not os.path.exist...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `model_max_length`

Occurrences: 4

Context: ...his will load tokenizer.json directly             model_max_length=tokenizer_config["model_max_length"],            ...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `n_embed`

Occurrences: 4

Context: ...ms" in config_data["aligner_config"]:         if "n_embed" in config_data["aligner_config"]["params"]:     ...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `new_key`

Occurrences: 6

Context: ...)     converted_state_dict = {}      for old_key, new_key in conversion_dict.items():         if new_key:  ...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `new_keys`

Occurrences: 3

Context: ...to_replace = "qkv"         num_splits = 3         new_keys = ["q_proj", "k_proj", "v_proj"]     elif "kv" in...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `new_keys_as_text`

Occurrences: 6

Context: ...  keys_as_text = "\n".join(state_dict.keys())     new_keys_as_text = keys_as_text     for old, repl in MAPPINGS.item...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...iate_size",         "num_hidden_layers",         "num_attention_heads",         "num_key_value_heads",         "hidden_...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `num_embeddings`

Occurrences: 1

Context: ...gen_vision_config"]["params"]["n_embed"],         num_embeddings=config_data["gen_vision_config"]["params"]["image...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...dden_size",         "intermediate_size",         "num_hidden_layers",         "num_attention_heads",         "num_key...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ..._layers",         "num_attention_heads",         "num_key_value_heads",         "hidden_act",         "max_position_emb...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `num_splits`

Occurrences: 4

Context: ...in key:         prefix_to_replace = "qkv"         num_splits = 3         new_keys = ["q_proj", "k_proj", "v_pr...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `old_key`

Occurrences: 3

Context: ...tate_dict)     converted_state_dict = {}      for old_key, new_key in conversion_dict.items():         if n...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `output_dict`

Occurrences: 2

Context: ...as_text = re.sub(old, repl, new_keys_as_text)     output_dict = dict(zip(keys_as_text.split("\n"), new_keys_as_...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `output_dir`

Occurrences: 22

Context: ...eek-ai/Janus-Pro-1B --local_dir tmp/hub_code_in --output_dir tmp/hub_code_out --safe_serialization Using provi...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `output_hub_path`

Occurrences: 16

Context: ...     text_model_id=None,     output_dir=None,     output_hub_path=None,     safe_serialization=True,     revision=N...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `output_mlp_projector`

Occurrences: 1

Context: ...: r"model.aligner.hidden_layers.0",     "gen_head.output_mlp_projector": "model.generation_head.proj_out",     r"(\s|^)g...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `pad_token`

Occurrences: 2

Context: ...oken=special_tokens_map["eos_token"],             pad_token=special_tokens_map["pad_token"],             addi...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...text_config_kwargs.update(         {             "pad_token_id": tokenizer.pad_token_id,             "bos_token_...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... save using safetensors",     )     args = parser.parse_args()      if args.output_dir is None and args.output...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `patch_embed`

Occurrences: 1

Context: ...weight",     r"(?<!gen_)vision_model.vision_tower.patch_embed.proj": "model.vision_model.embeddings.patch_embed...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `patch_embedding`

Occurrences: 1

Context: ...patch_embed.proj": "model.vision_model.embeddings.patch_embedding",     r"(?<!gen_)vision_model.vision_tower.norm":...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `pos_embed`

Occurrences: 1

Context: ...layers",     r"(?<!gen_)vision_model.vision_tower.pos_embed": "model.vision_model.embeddings.position_embeddi...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `pos_embed_key`

Occurrences: 3

Context: ... # Embeddings will not have initial dimension     pos_embed_key = "model.vision_model.embeddings.position_embeddi...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `position_embedding`

Occurrences: 2

Context: ..._tower.pos_embed": "model.vision_model.embeddings.position_embedding.weight",     r"(?<!gen_)vision_model.vision_tower...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `post_layernorm`

Occurrences: 1

Context: ...ion_model.vision_tower.norm": "model.vision_model.post_layernorm",     r"(?P<pre>\b(vision_model|model\.vision_mod...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `prefix_to_replace`

Occurrences: 3

Context: ...s for each part."""      if "qkv" in key:         prefix_to_replace = "qkv"         num_splits = 3         new_keys =...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `preprocessor_config`

Occurrences: 8

Context: ...ation files     required_files = ["config.json", "preprocessor_config.json", "special_tokens_map.json", "tokenizer_conf...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `processing_janus`

Occurrences: 1

Context: ...anusImageProcessor from transformers.models.janus.processing_janus import JanusProcessor   # Mappings MAPPINGS = {  ...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `proj_out`

Occurrences: 1

Context: ...ead.output_mlp_projector": "model.generation_head.proj_out",     r"(\s|^)gen_embed": r"\1model.generation_em...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `projection_dim`

Occurrences: 2

Context: ...ig"]["params"]:             vision_config_kwargs["projection_dim"] = config_data["aligner_config"]["params"]["n_em...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `projection_layer`

Occurrences: 1

Context: ...l\.vision_model)\b.*\.)proj(?=\.|\s|$)": r"\g<pre>projection_layer",     r"(?P<pre>\b(vision_model|model\.vision_mod...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 3

Context: ...o hub at {output_hub_path}...")         processor.push_to_hub(output_hub_path)      # Create model configuratio...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `pytorch_model`

Occurrences: 2

Context: ...   """     index_path = os.path.join(input_path, "pytorch_model.bin.index.json")     single_file_path = os.path.j...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ..."qkv"         num_splits = 3         new_keys = ["q_proj", "k_proj", "v_proj"]     elif "kv" in key:      ...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `qkv_split_dict`

Occurrences: 2

Context: ...ed attention keys and split them.                 qkv_split_dict = split_tensor(state_dict[old_key], new_key)     ...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `repo_id`

Occurrences: 19

Context: ...ers/models/janus/convert_janus_weights_to_hf.py --repo_id deepseek-ai/Janus-Pro-1B --local_dir tmp/hub_code...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `required_files`

Occurrences: 2

Context: ...ir=local_dir)      # Load configuration files     required_files = ["config.json", "preprocessor_config.json", "sp...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `rescale_factor`

Occurrences: 1

Context: ...rmalize", "image_mean", "image_std", "min_size", "rescale_factor"]:         if key in preprocessor_config:        ...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `root`

Occurrences: 1

Context: ...he License.  """ Example of run command (run from root):  python src/transformers/models/janus/convert_j...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `safe_serialization`

Occurrences: 9

Context: ...r tmp/hub_code_in --output_dir tmp/hub_code_out --safe_serialization Using provided local directory: tmp/hub_code_in "...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ... processor to {output_dir}...")         processor.save_pretrained(output_dir)     if output_hub_path:         print...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `self_attn`

Occurrences: 1

Context: ...+)\.attn": r"model.vision_model.encoder.layers.\1.self_attn",     r"(?<!gen_)vision_model.vision_tower.blocks...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `set_default_dtype`

Occurrences: 1

Context: ...ified output directory: {output_dir}")      torch.set_default_dtype(torch.float16)      # Download or locate model fi...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `shard_dict`

Occurrences: 2

Context: ... os.path.join(input_path, shard_file)             shard_dict = torch.load(shard_path, map_location="cpu")     ...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `shard_file`

Occurrences: 3

Context: ...ed(set(index["weight_map"].values()))         for shard_file in unique_shard_files:             print(f"Loadin...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `shard_path`

Occurrences: 2

Context: ...int(f"Loading shard {shard_file}...")             shard_path = os.path.join(input_path, shard_file)           ...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `single_file_path`

Occurrences: 3

Context: ...n(input_path, "pytorch_model.bin.index.json")     single_file_path = os.path.join(input_path, "pytorch_model.bin")  ...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `snapshot_download`

Occurrences: 3

Context: ...rt init_empty_weights from huggingface_hub import snapshot_download  from transformers import (     AutoTokenizer,   ...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `special_image_tokens`

Occurrences: 3

Context: ... = os.path.join(input_path, "tokenizer.json")     special_image_tokens = {         "image_token": "<image_placeholder>",...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `special_tokens_map`

Occurrences: 7

Context: ...es = ["config.json", "preprocessor_config.json", "special_tokens_map.json", "tokenizer_config.json"]      missing_file...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `split_size`

Occurrences: 2

Context: ...r(f"Unrecognized tensor type in key: {key}")      split_size = tensor.shape[0] // num_splits     tensors = tor...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `split_tensor`

Occurrences: 2

Context: ...s_text.split("\n")))     return output_dict   def split_tensor(tensor, key):     """Splits a merged tensor (qkv ...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `state_dict`

Occurrences: 14

Context: ...>:{%endif%}" )   def convert_old_keys_to_new_keys(state_dict):     keys_as_text = "\n".join(state_dict.keys())...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...(         "--safe_serialization",         action="store_true",         help="Whether to save using safetensors...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `text_config`

Occurrences: 3

Context: ...id": tokenizer.eos_token_id,         }     )      text_config = LlamaConfig(**text_config_kwargs)      # Create...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `text_config_kwargs`

Occurrences: 4

Context: ..._hub_path)      # Create model configurations     text_config_kwargs = {}     for key in [         "vocab_size",      ...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `text_model_id`

Occurrences: 7

Context: ..._model(     repo_id=None,     local_dir=None,     text_model_id=None,     output_dir=None,     output_hub_path=No...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `tie_weights`

Occurrences: 2

Context: ...e mapping     print("Tying weights...")     model.tie_weights()      # Save the model     if output_dir:       ...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `tokenizer`

Occurrences: 17

Context: ...    tokenizer_config = json.load(f)      # Create tokenizer directly from tokenizer.json if it exists     tok...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `tokenizer.json`

Occurrences: 4

Context: ...son.load(f)      # Create tokenizer directly from tokenizer.json if it exists     tokenizer_json_path = os.path.jo...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `tokenizer_config`

Occurrences: 5

Context: ...ocessor_config.json", "special_tokens_map.json", "tokenizer_config.json"]      missing_files = [f for f in required_...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `tokenizer_json_path`

Occurrences: 2

Context: ...zer directly from tokenizer.json if it exists     tokenizer_json_path = os.path.join(input_path, "tokenizer.json")     ...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `torch`

Occurrences: 6

Context: ... os import re from typing import Optional  import torch from accelerate import init_empty_weights from hu...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ample of run command (run from root):  python src/transformers/models/janus/convert_janus_weights_to_hf.py --rep...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `transformers.models.janus.image_processing_janus`

Occurrences: 1

Context: ...ig,     JanusVQVAEConfig,     LlamaConfig, ) from transformers.models.janus.image_processing_janus import JanusImageProcessor from transformers.mode...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `transformers.models.janus.processing_janus`

Occurrences: 1

Context: ..._processing_janus import JanusImageProcessor from transformers.models.janus.processing_janus import JanusProcessor   # Mappings MAPPINGS = {  ...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `typing`

Occurrences: 1

Context: ...se import gc import json import os import re from typing import Optional  import torch from accelerate imp...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `unique_shard_files`

Occurrences: 2

Context: ...e shard files and load each one only once         unique_shard_files = sorted(set(index["weight_map"].values()))      ...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `use_default_system_prompt`

Occurrences: 1

Context: ...zer,         chat_template=CHAT_TEMPLATE,         use_default_system_prompt=True,     )      if output_dir:         print(f"S...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...lits = 3         new_keys = ["q_proj", "k_proj", "v_proj"]     elif "kv" in key:         prefix_to_replace...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `vision_config`

Occurrences: 5

Context: ...g_kwargs = {}     if "image_size" in config_data["vision_config"]["params"]:         vision_config_kwargs["image_...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `vision_config_kwargs`

Occurrences: 5

Context: ...xt_config_kwargs)      # Create vision config     vision_config_kwargs = {}     if "image_size" in config_data["vision_c...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `vision_model`

Occurrences: 19

Context: ...gs MAPPINGS = {     # Vision model     r"(?<!gen_)vision_model\.vision_tower\.blocks\.(\d+)\.attn": r"model.visi...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `vision_tower`

Occurrences: 6

Context: ...{     # Vision model     r"(?<!gen_)vision_model\.vision_tower\.blocks\.(\d+)\.attn": r"model.vision_model.encod...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...text_config_kwargs = {}     for key in [         "vocab_size",         "hidden_size",         "intermediate_si...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `vq_config`

Occurrences: 3

Context: ... = JanusVisionConfig(**vision_config_kwargs)      vq_config = JanusVQVAEConfig(         embed_dim=config_data...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

### `weight_map`

Occurrences: 1

Context: ...ce         unique_shard_files = sorted(set(index["weight_map"].values()))         for shard_file in unique_sha...

[View in documentation](convert_janus_weights_to_hf.py_docs.md)

