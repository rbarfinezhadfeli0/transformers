# Keywords: convert_chameleon_weights_to_hf.py

**File**: `src/transformers/models/chameleon/convert_chameleon_weights_to_hf.py`
**Keywords extracted**: 134

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...rated_text}")   def main():     parser = argparse.ArgumentParser()     parser.add_argument(         "--input_dir",...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `ChameleonConfig`

Occurrences: 2

Context: ... PIL import Image  from transformers import (     ChameleonConfig,     ChameleonForConditionalGeneration,     Chame...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `ChameleonForConditionalGeneration`

Occurrences: 5

Context: ...om transformers import (     ChameleonConfig,     ChameleonForConditionalGeneration,     ChameleonImageProcessor,     ChameleonProces...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `ChameleonImageProcessor`

Occurrences: 2

Context: ...onfig,     ChameleonForConditionalGeneration,     ChameleonImageProcessor,     ChameleonProcessor, )   try:     from transf...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `ChameleonProcessor`

Occurrences: 3

Context: ...ionalGeneration,     ChameleonImageProcessor,     ChameleonProcessor, )   try:     from transformers import LlamaToken...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `FastTokenizer`

Occurrences: 1

Context: ...rror(         "Chameleon conversion supports only FastTokenizer and LlamaTokenizerFast can't be imported! "      ...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 Meta Inc. and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `Image`

Occurrences: 4

Context: ...elerate import init_empty_weights from PIL import Image  from transformers import (     ChameleonConfig, ...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...rom transformers import LlamaTokenizerFast except ImportError:     raise ValueError(         "Chameleon convers...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `LlamaTokenizerFast`

Occurrences: 5

Context: ...nProcessor, )   try:     from transformers import LlamaTokenizerFast except ImportError:     raise ValueError(        ...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...embeddings = 4096         else:             raise NotImplementedError(                 f"Version {chameleon_version} of...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... LlamaTokenizerFast except ImportError:     raise ValueError(         "Chameleon conversion supports only Fast...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `accelerate`

Occurrences: 1

Context: ...os  import requests import torch import yaml from accelerate import init_empty_weights from PIL import Image  ...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--input_dir",         help="Location of...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `added_tokens`

Occurrences: 1

Context: ...d08707>"]          for token in tokenizer_config["added_tokens"]:             if token["content"] == "<reserved0...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...sions and # limitations under the License. import argparse import gc import json import os  import requests ...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `attention_norm`

Occurrences: 2

Context: ...oaded[                         f"layers.{layer_i}.attention_norm.weight"                     ],                   ...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...alGeneration.from_pretrained(         model_path, attn_implementation="eager", dtype=torch.bfloat16, device_map="auto" ...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `base_channels`

Occurrences: 1

Context: ...later      vq_keys_to_replace = [         ("ch", "base_channels"),         ("out_ch", "out_channels"),         ("...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ..., do_sample=False)     generated_text = processor.batch_decode(out[:, length:], skip_special_tokens=True)[0]    ...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `ch_mult`

Occurrences: 1

Context: ...         ("n_embed", "num_embeddings"),         ("ch_mult", "channel_multiplier"),         ("double_z", "do...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `chameleon_version`

Occurrences: 6

Context: ...te_model(model_path, input_base_path, model_size, chameleon_version=1):     os.makedirs(model_path, exist_ok=True)   ...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `channel_multiplier`

Occurrences: 1

Context: ...n_embed", "num_embeddings"),         ("ch_mult", "channel_multiplier"),         ("double_z", "double_latent"),        ...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `ckpt_path`

Occurrences: 1

Context: ... del vq_config["ddconfig"]         del vq_config["ckpt_path"]         del vq_config["lossconfig"]      config...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `compute_intermediate_size`

Occurrences: 2

Context: ...7B": 1,     "30B": 4, }  VOCAB_SIZE = 65536   def compute_intermediate_size(n, ffn_dim_multiplier=1, multiple_of=256):     re...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `consolidate_params`

Occurrences: 1

Context: ...ate_params_path = os.path.join(input_model_path, "consolidate_params.json")      params = read_json(params_path)     i...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `consolidate_params_path`

Occurrences: 3

Context: ...os.path.join(input_model_path, "params.json")     consolidate_params_path = os.path.join(input_model_path, "consolidate_par...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `convert_chameleon_weights_to_hf`

Occurrences: 1

Context: ...ge:  ``` python src/transformers/models/chameleon/convert_chameleon_weights_to_hf.py \     --input_dir /path/to/downloaded/chameleo...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...ttn_implementation="eager", dtype=torch.bfloat16, device_map="auto"     )     processor = ChameleonProcessor.f...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `dims_per_head`

Occurrences: 12

Context: ...n_heads // num_shards     dim = params["dim"]     dims_per_head = dim // n_heads     base = params.get("rope_thet...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `do_sample`

Occurrences: 2

Context: ...out = model.generate(**inputs, max_new_tokens=40, do_sample=False)     generated_text = processor.batch_decod...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `double_latent`

Occurrences: 1

Context: ...lt", "channel_multiplier"),         ("double_z", "double_latent"),         ("z_channels", "latent_channels"),    ...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `double_z`

Occurrences: 1

Context: ...     ("ch_mult", "channel_multiplier"),         ("double_z", "double_latent"),         ("z_channels", "laten...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `down_proj`

Occurrences: 2

Context: ...                     f"model.layers.{layer_i}.mlp.down_proj.weight": loaded[f"layers.{layer_i}.feed_forward.w...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...dict.update(             {                 "model.embed_tokens.weight": loaded["tok_embeddings.weight"],        ...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...chameleon_version=1):     os.makedirs(model_path, exist_ok=True)     input_model_path = os.path.join(input_b...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `feed_forward`

Occurrences: 6

Context: ....mlp.gate_proj.weight": loaded[f"layers.{layer_i}.feed_forward.w1.weight"],                     f"model.layers.{...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `ffn_dim_multiplier`

Occurrences: 5

Context: ...B_SIZE = 65536   def compute_intermediate_size(n, ffn_dim_multiplier=1, multiple_of=256):     return multiple_of * ((i...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `ffn_norm`

Occurrences: 2

Context: ...oaded[                         f"layers.{layer_i}.ffn_norm.weight"                     ],                 } ...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...erFast  model = ChameleonForConditionalGeneration.from_pretrained("/output/path") tokenizer = LlamaTokenizerFast.fr...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...                     f"model.layers.{layer_i}.mlp.gate_proj.weight": loaded[f"layers.{layer_i}.feed_forward.w...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `generated_text`

Occurrences: 4

Context: ...**inputs, max_new_tokens=40, do_sample=False)     generated_text = processor.batch_decode(out[:, length:], skip_sp...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...ssconfig"]      config = ChameleonConfig(         hidden_size=dim,         intermediate_size=compute_intermedia...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `https`

Occurrences: 7

Context: ...  }             )             # qk_layernorm (see https://github.com/huggingface/transformers/pull/31534#...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...n_id = 1  # assign <pad> to special pad_token     image_processor = ChameleonImageProcessor()     processor = Chame...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `init_empty_weights`

Occurrences: 2

Context: ...s import torch import yaml from accelerate import init_empty_weights from PIL import Image  from transformers import (...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `input_base_path`

Occurrences: 8

Context: ... json.dump(text, f)   def write_model(model_path, input_base_path, model_size, chameleon_version=1):     os.makedir...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `input_dir`

Occurrences: 3

Context: ...meleon/convert_chameleon_weights_to_hf.py \     --input_dir /path/to/downloaded/chameleon/weights --model_siz...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...model.device, torch.bfloat16)     length = inputs.input_ids.shape[1]      out = model.generate(**inputs, max_...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...t"],                     f"model.layers.{layer_i}.input_layernorm.weight": loaded[                         f"layers...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `input_model_path`

Occurrences: 6

Context: ...):     os.makedirs(model_path, exist_ok=True)     input_model_path = os.path.join(input_base_path, "models", model_s...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...ChameleonConfig(         hidden_size=dim,         intermediate_size=compute_intermediate_size(dim, ffn_dim_multiplier...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `json`

Occurrences: 10

Context: ...der the License. import argparse import gc import json import os  import requests import torch import ya...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `k_norm`

Occurrences: 4

Context: ...    state_dict[f"model.layers.{layer_i}.self_attn.k_norm.weight"] = (                 loaded[f"layers.{lay...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `k_normalization`

Occurrences: 4

Context: ...              loaded[f"layers.{layer_i}.attention.k_normalization.weight"]                 .view(dims_per_head // 2...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...               f"model.layers.{layer_i}.self_attn.k_proj.weight": permute(                         loaded[...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `key_value_dim`

Occurrences: 6

Context: ... n_heads_per_shard // num_key_value_heads         key_value_dim = dim // num_key_value_heads     else:  # compati...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `latent_channels`

Occurrences: 1

Context: ...ble_z", "double_latent"),         ("z_channels", "latent_channels"),     ]     with open(os.path.join(input_base_pa...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `layer_i`

Occurrences: 53

Context: ...hts to the state dict     state_dict = {}     for layer_i in range(n_layers):         if num_shards == 1:  ...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ....weight": loaded["norm.weight"],                 "lm_head.weight": loaded["output.weight"],             }  ...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...meleonForConditionalGeneration(config)      model.load_state_dict(state_dict, assign=True, strict=False)     model....

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `map_location`

Occurrences: 3

Context: ...               loaded = torch.load(possible_path, map_location="cpu", weights_only=True)                 break  ...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ..._ids.shape[1]      out = model.generate(**inputs, max_new_tokens=40, do_sample=False)     generated_text = process...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `max_position_embeddings`

Occurrences: 6

Context: ...arams["swin_norm"]     if base > 10000.0:         max_position_embeddings = 16384     else:         # Depending on the Cham...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `model_parallel_size`

Occurrences: 4

Context: ...ath)}     num_shards = NUM_SHARDS[model_size]     model_parallel_size = params["model_parallel_size"]     params = para...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `model_path`

Occurrences: 7

Context: ...s f:         json.dump(text, f)   def write_model(model_path, input_base_path, model_size, chameleon_version=1...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `model_size`

Occurrences: 7

Context: ...input_dir /path/to/downloaded/chameleon/weights --model_size 7B --output_dir /output/path ```  Thereafter, mod...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `multiple_of`

Occurrences: 7

Context: ...ompute_intermediate_size(n, ffn_dim_multiplier=1, multiple_of=256):     return multiple_of * ((int(ffn_dim_mult...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `n_embed`

Occurrences: 1

Context: ..."),         ("out_ch", "out_channels"),         ("n_embed", "num_embeddings"),         ("ch_mult", "channel...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `n_heads`

Occurrences: 19

Context: ...l", params)     n_layers = params["n_layers"]     n_heads = params["n_heads"]     n_heads_per_shard = n_hea...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `n_heads_per_shard`

Occurrences: 4

Context: ...s["n_layers"]     n_heads = params["n_heads"]     n_heads_per_shard = n_heads // num_shards     dim = params["dim"]  ...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `n_kv_heads`

Occurrences: 2

Context: ...eleon are [1]."             )      if params.get("n_kv_heads", None) is not None:         num_key_value_heads ...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `n_layers`

Occurrences: 4

Context: ...ze"]     params = params.get("model", params)     n_layers = params["n_layers"]     n_heads = params["n_head...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `norm_eps`

Occurrences: 1

Context: ...=params["n_layers"],         rms_norm_eps=params["norm_eps"],         num_key_value_heads=num_key_value_head...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...ze(dim, ffn_dim_multiplier, multiple_of),         num_attention_heads=params["n_heads"],         num_hidden_layers=para...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `num_embeddings`

Occurrences: 1

Context: ... ("out_ch", "out_channels"),         ("n_embed", "num_embeddings"),         ("ch_mult", "channel_multiplier"),    ...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...   num_attention_heads=params["n_heads"],         num_hidden_layers=params["n_layers"],         rms_norm_eps=params["...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `num_key_value_heads`

Occurrences: 12

Context: ...rams.get("n_kv_heads", None) is not None:         num_key_value_heads = params["n_kv_heads"]  # for GQA / MQA         n...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `num_local_key_value_heads`

Occurrences: 4

Context: ...s = params["n_kv_heads"]  # for GQA / MQA         num_local_key_value_heads = n_heads_per_shard // num_key_value_heads       ...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `num_shards`

Occurrences: 28

Context: ...params, **read_json(consolidate_params_path)}     num_shards = NUM_SHARDS[model_size]     model_parallel_size ...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...               f"model.layers.{layer_i}.self_attn.o_proj.weight": loaded[f"layers.{layer_i}.attention.wo.w...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `out_ch`

Occurrences: 1

Context: ...ce = [         ("ch", "base_channels"),         ("out_ch", "out_channels"),         ("n_embed", "num_embed...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...     ("ch", "base_channels"),         ("out_ch", "out_channels"),         ("n_embed", "num_embeddings"),        ...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `output_dir`

Occurrences: 3

Context: ...to/downloaded/chameleon/weights --model_size 7B --output_dir /output/path ```  Thereafter, models can be loade...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...nizer.pad_token_id = 1  # assign <pad> to special pad_token     image_processor = ChameleonImageProcessor()  ...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...t we can append it after input text     tokenizer.pad_token_id = 1  # assign <pad> to special pad_token     imag...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `params_path`

Occurrences: 2

Context: ...nput_base_path, "models", model_size.lower())     params_path = os.path.join(input_model_path, "params.json")  ...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...meleon model to convert",     )     args = parser.parse_args()     write_model(         model_path=args.output...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `permute`

Occurrences: 6

Context: ...      for i in range(num_shards)         ]      # permute for sliced rotary     def permute(w, n_heads, dim...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `possible_name`

Occurrences: 2

Context: ...is is simpler.)         loaded = None         for possible_name in ["consolidated.pth", "consolidated.00.pth"]:  ...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `possible_path`

Occurrences: 3

Context: ...lidated.pth", "consolidated.00.pth"]:             possible_path = os.path.join(input_model_path, possible_name)  ...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...  ],                     f"model.layers.{layer_i}.post_attention_layernorm.weight": loaded[                         f"layers...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `prompts_for_human_evaluations`

Occurrences: 1

Context: ...lob/7a72f40aa5f462965c8374f25257f55b65b25ff4/data/prompts_for_human_evaluations.jsonl     print("Loading the checkpoint in a Cham...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `q_norm`

Occurrences: 4

Context: ...    state_dict[f"model.layers.{layer_i}.self_attn.q_norm.weight"] = (                 loaded[f"layers.{lay...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `q_normalization`

Occurrences: 4

Context: ...              loaded[f"layers.{layer_i}.attention.q_normalization.weight"]                 .view(dims_per_head // 2...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...               f"model.layers.{layer_i}.self_attn.q_proj.weight": permute(                         loaded[...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `qk_layernorm`

Occurrences: 2

Context: ... ],                 }             )             # qk_layernorm (see https://github.com/huggingface/transformers/...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `read_json`

Occurrences: 3

Context: ... n / 3)) + multiple_of - 1) // multiple_of)   def read_json(path):     with open(path, "r") as f:         ret...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `repeat_interleave`

Occurrences: 8

Context: ...                 .reshape(1, -1)                 .repeat_interleave(n_heads, 0)             )             state_dict[...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `requests`

Occurrences: 4

Context: ... argparse import gc import json import os  import requests import torch import yaml from accelerate import i...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...   )     inputs = processor(prompt, images=image, return_tensors="pt").to(model.device, torch.bfloat16)     length...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `rms_norm_eps`

Occurrences: 1

Context: ...    num_hidden_layers=params["n_layers"],         rms_norm_eps=params["norm_eps"],         num_key_value_heads=n...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `rope_theta`

Occurrences: 2

Context: ..._per_head = dim // n_heads     base = params.get("rope_theta", 10000.0)     swin_norm = params["swin_norm"]   ...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `safe_load`

Occurrences: 1

Context: ...ml")) as vqgan_cfg_file:         vq_config = yaml.safe_load(vqgan_cfg_file)["model"]["params"]         vq_con...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `safe_serialization`

Occurrences: 1

Context: ...rict=False)     model.save_pretrained(model_path, safe_serialization=True)      # Load and save the processor     toke...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...(state_dict, assign=True, strict=False)     model.save_pretrained(model_path, safe_serialization=True)      # Load ...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `self_attn`

Occurrences: 16

Context: ...   {                     f"model.layers.{layer_i}.self_attn.q_proj.weight": permute(                         ...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `sep_token_id`

Occurrences: 1

Context: ...modified.json"), legacy=False     )     tokenizer.sep_token_id = 8710  # assign <reserved08706> to sep so that w...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...ed_text = processor.batch_decode(out[:, length:], skip_special_tokens=True)[0]      print(f"Generation for single-image...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `state_dict`

Occurrences: 24

Context: ..., dim2)      # Load weights to the state dict     state_dict = {}     for layer_i in range(n_layers):         ...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...ment(         "--test_inference",         action="store_true",         help="Whether to load the model for gen...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `swin_norm`

Occurrences: 4

Context: ...     base = params.get("rope_theta", 10000.0)     swin_norm = params["swin_norm"]     if base > 10000.0:     ...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `test_inference`

Occurrences: 1

Context: ...model",     )     parser.add_argument(         "--test_inference",         action="store_true",         help="Whet...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `text_tokenizer`

Occurrences: 1

Context: ...ith open(os.path.join(input_base_path, "tokenizer/text_tokenizer.json")) as tokenizer_file:         tokenizer_conf...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `text_tokenizer_modified`

Occurrences: 2

Context: ...ith open(os.path.join(input_base_path, "tokenizer/text_tokenizer_modified.json"), "w") as f:         json.dump(tokenizer_co...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `tok_embeddings`

Occurrences: 2

Context: ...             "model.embed_tokens.weight": loaded["tok_embeddings.weight"],                 "model.norm.weight": lo...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `tokenizer_config`

Occurrences: 4

Context: ...text_tokenizer.json")) as tokenizer_file:         tokenizer_config = json.load(tokenizer_file)         vocabulary_ma...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `tokenizer_file`

Occurrences: 3

Context: ...t_base_path, "tokenizer/text_tokenizer.json")) as tokenizer_file:         tokenizer_config = json.load(tokenizer_f...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `torch`

Occurrences: 23

Context: ... gc import json import os  import requests import torch import yaml from accelerate import init_empty_wei...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...rt init_empty_weights from PIL import Image  from transformers import (     ChameleonConfig,     ChameleonForCon...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ...                     f"model.layers.{layer_i}.mlp.up_proj.weight": loaded[f"layers.{layer_i}.feed_forward.w...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...               f"model.layers.{layer_i}.self_attn.v_proj.weight": loaded[f"layers.{layer_i}.attention.wv.w...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ... num_key_value_heads=num_key_value_heads,         vocab_size=VOCAB_SIZE,         rope_theta=base,         max_...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `vocabulary_map`

Occurrences: 6

Context: ...enizer_config = json.load(tokenizer_file)         vocabulary_map = tokenizer_config["model"]["vocab"]         voca...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `vq_config`

Occurrences: 10

Context: ...okenizer/vqgan.yaml")) as vqgan_cfg_file:         vq_config = yaml.safe_load(vqgan_cfg_file)["model"]["params...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `vq_keys_to_replace`

Occurrences: 2

Context: ... # save the new file to init tokenizer later      vq_keys_to_replace = [         ("ch", "base_channels"),         ("ou...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `vqgan_cfg_file`

Occurrences: 2

Context: ...join(input_base_path, "tokenizer/vqgan.yaml")) as vqgan_cfg_file:         vq_config = yaml.safe_load(vqgan_cfg_fil...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `vqgan_path`

Occurrences: 2

Context: ...        }         )      # Load VQGAN weights     vqgan_path = os.path.join(input_base_path, "tokenizer/vqgan....

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `vqgan_state_dict`

Occurrences: 3

Context: ...join(input_base_path, "tokenizer/vqgan.ckpt")     vqgan_state_dict = torch.load(vqgan_path, map_location="cpu", weig...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `weights_only`

Occurrences: 3

Context: ...d = torch.load(possible_path, map_location="cpu", weights_only=True)                 break         assert loaded...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `write_json`

Occurrences: 1

Context: ...ath, "r") as f:         return json.load(f)   def write_json(text, path):     with open(path, "w") as f:      ...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `write_model`

Occurrences: 2

Context: ...path, "w") as f:         json.dump(text, f)   def write_model(model_path, input_base_path, model_size, chameleo...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `yaml`

Occurrences: 3

Context: ...on import os  import requests import torch import yaml from accelerate import init_empty_weights from PI...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

### `z_channels`

Occurrences: 1

Context: ...         ("double_z", "double_latent"),         ("z_channels", "latent_channels"),     ]     with open(os.path...

[View in documentation](convert_chameleon_weights_to_hf.py_docs.md)

