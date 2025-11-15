# Keywords: convert_llama_weights_to_hf.py

**File**: `src/transformers/models/llama/convert_llama_weights_to_hf.py`
**Keywords extracted**: 150

---

## Keyword Index

### `AddedToken`

Occurrences: 4

Context: ...ort warnings  import torch from tokenizers import AddedToken, processors  from transformers import GenerationC...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ...urn tokenizer   def main():     parser = argparse.ArgumentParser()     parser.add_argument(         "--input_dir",...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...ot None:                 from transformers import AutoTokenizer                  t = AutoTokenizer.from_pretraine...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `ByteLevel`

Occurrences: 2

Context: ...r = processors.Sequence(     [         processors.ByteLevel(trim_offsets=False),         processors.TemplateP...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `GenerationConfig`

Occurrences: 2

Context: ... AddedToken, processors  from transformers import GenerationConfig, LlamaConfig, LlamaForCausalLM, LlamaTokenizer, P...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 EleutherAI and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...rom transformers import LlamaTokenizerFast except ImportError as e:     warnings.warn(e)     warnings.warn(    ...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `Llama3Converter`

Occurrences: 2

Context: ...h, safe_serialization=safe_serialization)   class Llama3Converter(TikTokenConverter):     def __init__(self, vocab_...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `LlamaConfig`

Occurrences: 2

Context: ...ssors  from transformers import GenerationConfig, LlamaConfig, LlamaForCausalLM, LlamaTokenizer, PreTrainedToke...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `LlamaForCausalLM`

Occurrences: 4

Context: ...ransformers import GenerationConfig, LlamaConfig, LlamaForCausalLM, LlamaTokenizer, PreTrainedTokenizerFast from tra...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `LlamaTokenizer`

Occurrences: 4

Context: ... GenerationConfig, LlamaConfig, LlamaForCausalLM, LlamaTokenizer, PreTrainedTokenizerFast from transformers.conver...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `LlamaTokenizerFast`

Occurrences: 4

Context: ...okenConverter   try:     from transformers import LlamaTokenizerFast except ImportError as e:     warnings.warn(e)    ...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 2

Context: ...g, LlamaConfig, LlamaForCausalLM, LlamaTokenizer, PreTrainedTokenizerFast from transformers.convert_slow_tokenizer import T...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `TemplateProcessing`

Occurrences: 2

Context: ...ByteLevel(trim_offsets=False),         processors.TemplateProcessing(             single=f"{bos}:0 $A:0",             ...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...pose(1, 2).reshape(dim1, dim2)      with tempfile.TemporaryDirectory() as tmp_model_path:         print(f"Fetching all...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `TikTokenConverter`

Occurrences: 2

Context: ...t from transformers.convert_slow_tokenizer import TikTokenConverter   try:     from transformers import LlamaTokenize...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...path)         except Exception:             raise ValueError(                 "Failed to instantiate tokenizer...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...class Llama3Converter(TikTokenConverter):     def __init__(self, vocab_file, special_tokens=None, instruct=F...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `add_argument`

Occurrences: 9

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--input_dir",         help="Location of...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `additional_kwargs`

Occurrences: 3

Context: ...s         # a parsing warning in the Hub.         additional_kwargs = {}         if instruct or llama_version == "Gua...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `additional_special_tokens`

Occurrences: 1

Context: ..., **kwargs):         super().__init__(vocab_file, additional_special_tokens=special_tokens, **kwargs)         tokenizer = sel...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...sions and # limitations under the License. import argparse import gc import json import os import tempfile i...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...|>",             model_input_names=["input_ids", "attention_mask"],             model_max_length=CONTEXT_LENGTH_FO...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `attention_norm`

Occurrences: 4

Context: ...oaded[                         f"layers.{layer_i}.attention_norm.weight"                     ],                   ...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `begin_of_text`

Occurrences: 12

Context: ... ```py from tokenizers import processors bos = "<|begin_of_text|>" tokenizer._tokenizers.post_processor = process...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `bos_token`

Occurrences: 1

Context: ...          tokenizer_object=tokenizer,             bos_token="<|begin_of_text|>",             eos_token="<|end...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `bos_token_id`

Occurrences: 6

Context: ...        if is_llama_3(llama_version):             bos_token_id = 128000              if instruct:               ...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `chat_template`

Occurrences: 4

Context: ...2b1fa35e077d705892029"),         }          # Add chat_template only if instruct is True.         # Prevents a nu...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `checkpoint_list`

Occurrences: 3

Context: ...)         else:             # Sharded             checkpoint_list = sorted([file for file in os.listdir(input_base_...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...XT_LENGTH_FOR_VERSION[llama_version],             clean_up_tokenization_spaces=True,             **additional_kwargs,         ) ...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `compute_intermediate_size`

Occurrences: 2

Context: ...n version in ["3", "3.1", "3.2", "Guard-3"]   def compute_intermediate_size(n, ffn_dim_multiplier=1, multiple_of=256):     re...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `concat_dim`

Occurrences: 2

Context: ...weight"],             }         else:             concat_dim = 0 if is_llama_3(llama_version) else 1          ...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `consolidated_xx`

Occurrences: 1

Context: ...el. Does not have to be the same as the number of consolidated_xx.pth",     )     parser.add_argument(         "--s...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `convert_llama_weights_to_hf`

Occurrences: 1

Context: ... usage:  ``` python src/transformers/models/llama/convert_llama_weights_to_hf.py \     --input_dir /path/to/downloaded/llama/we...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `convert_slow_tokenizer`

Occurrences: 1

Context: ...enizer, PreTrainedTokenizerFast from transformers.convert_slow_tokenizer import TikTokenConverter   try:     from transfor...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ...                  ("<|begin_of_text|>", tokenizer.convert_tokens_to_ids("<|begin_of_text|>")),                     ],    ...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `converted_tokenizer`

Occurrences: 5

Context: ...["chat_template"] = t.chat_template          self.converted_tokenizer = PreTrainedTokenizerFast(             tokenizer_...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `dims_per_head`

Occurrences: 7

Context: ...n_heads // num_shards     dim = params["dim"]     dims_per_head = dim // n_heads     base = params.get("rope_thet...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...generation_config = GenerationConfig(             do_sample=True,             temperature=0.6,             to...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `down_proj`

Occurrences: 2

Context: ...                     f"model.layers.{layer_i}.mlp.down_proj.weight": loaded[f"layers.{layer_i}.feed_forward.w...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...            state_dict = {                 "model.embed_tokens.weight": loaded["tok_embeddings.weight"],        ...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `end_header_id`

Occurrences: 4

Context: ...n_3|>",         "<|start_header_id|>",         "<|end_header_id|>",         "<|reserved_special_token_4|>",      ...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `end_of_text`

Occurrences: 6

Context: ...ecial=True ) EOS_ADDED_TOKEN = AddedToken(     "<|end_of_text|>", single_word=False, lstrip=False, rstrip=False...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `eom_id`

Occurrences: 3

Context: ...er_id|>",         "<|end_header_id|>",         "<|eom_id|>",  # end of message         "<|eot_id|>",  # en...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...       bos_token="<|begin_of_text|>",             eos_token="<|end_of_text|>" if not instruct else "<|eot_id|...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `eos_token_id`

Occurrences: 7

Context: ... 128000              if instruct:                 eos_token_id = [128001, 128008, 128009]             else:     ...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `eot_id`

Occurrences: 6

Context: ...ecial=True ) EOT_ADDED_TOKEN = AddedToken(     "<|eot_id|>", single_word=False, lstrip=False, rstrip=False...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `feed_fordward`

Occurrences: 1

Context: ...                # Note that attention.w{q,k,v,o}, feed_fordward.w[1,2,3], attention_norm.weight and ffn_norm.weig...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `feed_forward`

Occurrences: 6

Context: ....mlp.gate_proj.weight": loaded[f"layers.{layer_i}.feed_forward.w1.weight"],                     f"model.layers.{...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `ffn_dim_multiplier`

Occurrences: 5

Context: ...2", "Guard-3"]   def compute_intermediate_size(n, ffn_dim_multiplier=1, multiple_of=256):     return multiple_of * ((i...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `ffn_norm`

Occurrences: 4

Context: ...oaded[                         f"layers.{layer_i}.ffn_norm.weight"                     ],                 } ...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `finetune_right_pad_id`

Occurrences: 3

Context: ...       "<|reserved_special_token_1|>",         "<|finetune_right_pad_id|>",         "<|reserved_special_token_2|>",      ...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...ausalLM, LlamaTokenizer  model = LlamaForCausalLM.from_pretrained("/output/path") tokenizer = LlamaTokenizer.from_p...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...                     f"model.layers.{layer_i}.mlp.gate_proj.weight": loaded[f"layers.{layer_i}.feed_forward.w...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `generation_config`

Occurrences: 2

Context: ...  config.save_pretrained(tmp_model_path)          generation_config = GenerationConfig(             do_sample=True,  ...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...= None          config = LlamaConfig(             hidden_size=dim,             intermediate_size=compute_interm...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `high_freq_factor`

Occurrences: 1

Context: ...         "low_freq_factor": 1.0,                 "high_freq_factor": 4.0,                 "original_max_position_emb...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `index_dict`

Occurrences: 5

Context: ...ist             ]         param_count = 0         index_dict = {"weight_map": {}}         for layer_i in range...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `input_base_path`

Occurrences: 7

Context: ...p(text, f)   def write_model(     model_path,     input_base_path,     model_size=None,     safe_serialization=True...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `input_dir`

Occurrences: 4

Context: ...dels/llama/convert_llama_weights_to_hf.py \     --input_dir /path/to/downloaded/llama/weights --model_size 1B...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...lse "<|eot_id|>",             model_input_names=["input_ids", "attention_mask"],             model_max_length...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...t"],                     f"model.layers.{layer_i}.input_layernorm.weight": loaded[                         f"layers...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `input_tokenizer_path`

Occurrences: 3

Context: ...     )   def write_tokenizer(     tokenizer_path, input_tokenizer_path, llama_version="2", special_tokens=None, instruct...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...aConfig(             hidden_size=dim,             intermediate_size=compute_intermediate_size(dim, ffn_dim_multiplier...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `inv_freq`

Occurrences: 3

Context: ...     base = params.get("rope_theta", 10000.0)     inv_freq = 1.0 / (base ** (torch.arange(0, dims_per_head, ...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `is_llama_3`

Occurrences: 5

Context: ...token_{i}|>" for i in range(3, 256 - 8)], }   def is_llama_3(version):     return version in ["3", "3.1", "3.2...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `json`

Occurrences: 6

Context: ...der the License. import argparse import gc import json import os import tempfile import warnings  import...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...               f"model.layers.{layer_i}.self_attn.k_proj.weight": permute(                         loaded[...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `key_value_dim`

Occurrences: 6

Context: ...shard = num_key_value_heads // num_shards         key_value_dim = dims_per_head * num_key_value_heads     else:  ...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `layer_i`

Occurrences: 39

Context: ...      index_dict = {"weight_map": {}}         for layer_i in range(n_layers):             filename = f"pyto...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `llama_version`

Occurrences: 22

Context: ...ath/to/downloaded/llama/weights --model_size 1B --llama_version 3.2 --output_dir /output/path ```  Thereafter, mo...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ....weight": loaded["norm.weight"],                 "lm_head.weight": loaded["output.weight"],             }  ...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `low_freq_factor`

Occurrences: 1

Context: ...llama_version == "3.2" else 8.0,                 "low_freq_factor": 1.0,                 "high_freq_factor": 4.0,  ...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `map_location`

Occurrences: 2

Context: ...ath.join(input_base_path, "consolidated.00.pth"), map_location="cpu", weights_only=True             )         el...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...0000.0 and not is_llama_3(llama_version):         max_position_embeddings = 16384     else:         max_position_embeddings...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `model_id`

Occurrences: 3

Context: ...struct or llama_version == "Guard-3":             model_id, revision = templates_for_version.get(llama_versi...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...>" if not instruct else "<|eot_id|>",             model_input_names=["input_ids", "attention_mask"],             mode...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `model_max_length`

Occurrences: 1

Context: ...ames=["input_ids", "attention_mask"],             model_max_length=CONTEXT_LENGTH_FOR_VERSION[llama_version],       ...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `model_path`

Occurrences: 4

Context: ...        json.dump(text, f)   def write_model(     model_path,     input_base_path,     model_size=None,     sa...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `model_size`

Occurrences: 9

Context: ...  --input_dir /path/to/downloaded/llama/weights --model_size 1B --llama_version 3.2 --output_dir /output/path ...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `multiple`

Occurrences: 1

Context: ... redundant as other weights will be stitched from multiple shards. To avoid that, they are cloned.          ...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `multiple_of`

Occurrences: 7

Context: ...ompute_intermediate_size(n, ffn_dim_multiplier=1, multiple_of=256):     return multiple_of * ((int(ffn_dim_mult...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `n_heads`

Occurrences: 14

Context: ...l", params)     n_layers = params["n_layers"]     n_heads = params["n_heads"]     n_heads_per_shard = n_hea...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `n_heads_per_shard`

Occurrences: 3

Context: ...s["n_layers"]     n_heads = params["n_heads"]     n_heads_per_shard = n_heads // num_shards     dim = params["dim"]  ...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `n_kv_heads`

Occurrences: 2

Context: ...TH_FOR_VERSION[llama_version]      if params.get("n_kv_heads", None) is not None:         num_key_value_heads ...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `n_layers`

Occurrences: 7

Context: ...ards     params = params.get("model", params)     n_layers = params["n_layers"]     n_heads = params["n_head...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `norm_eps`

Occurrences: 1

Context: ...ams["n_layers"],             rms_norm_eps=params["norm_eps"],             num_key_value_heads=num_key_value_...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...im, ffn_dim_multiplier, multiple_of),             num_attention_heads=params["n_heads"],             num_hidden_layers=...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...um_attention_heads=params["n_heads"],             num_hidden_layers=params["n_layers"],             rms_norm_eps=para...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `num_key_value_heads`

Occurrences: 8

Context: ...rams.get("n_kv_heads", None) is not None:         num_key_value_heads = params["n_kv_heads"]  # for GQA / MQA         n...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `num_key_value_heads_per_shard`

Occurrences: 4

Context: ...s = params["n_kv_heads"]  # for GQA / MQA         num_key_value_heads_per_shard = num_key_value_heads // num_shards         key_v...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `num_shards`

Occurrences: 15

Context: ...,     llama_version="1",     vocab_size=None,     num_shards=None,     instruct=False,     push_to_hub=False, ...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...               f"model.layers.{layer_i}.self_attn.o_proj.weight": loaded[f"layers.{layer_i}.attention.wo.w...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `original_max_position_embeddings`

Occurrences: 1

Context: ...        "high_freq_factor": 4.0,                 "original_max_position_embeddings": 8192,                 "rope_type": "llama3",   ...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `output_dir`

Occurrences: 5

Context: ...ama/weights --model_size 1B --llama_version 3.2 --output_dir /output/path ```  Thereafter, models can be loade...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `param_count`

Occurrences: 4

Context: ...for file in checkpoint_list             ]         param_count = 0         index_dict = {"weight_map": {}}      ...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...kens and chat template.",     )     args = parser.parse_args()     if args.model_size is None and args.num_sha...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `permute`

Occurrences: 6

Context: ...eads_per_shard         key_value_dim = dim      # permute for sliced rotary     def permute(w, n_heads, dim...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...  ],                     f"model.layers.{layer_i}.post_attention_layernorm.weight": loaded[                         f"layers...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `post_processor`

Occurrences: 3

Context: ...cally you should update the tokenizer._tokenizers.post_processor:  ```py from tokenizers import processors bos = "...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `processors`

Occurrences: 8

Context: ...  import torch from tokenizers import AddedToken, processors  from transformers import GenerationConfig, Llama...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 11

Context: ...one,     num_shards=None,     instruct=False,     push_to_hub=False, ):     print("Converting the model.")     ...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `python_tag`

Occurrences: 3

Context: ...e         "<|eot_id|>",  # end of turn         "<|python_tag|>",     ]     + [f"<|reserved_special_token_{i}|>...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `pytorch_model`

Occurrences: 3

Context: ...er_i in range(n_layers):             filename = f"pytorch_model-{layer_i + 1}-of-{n_layers + 1}.bin"             ...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...               f"model.layers.{layer_i}.self_attn.q_proj.weight": permute(                         loaded[...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `read_json`

Occurrences: 2

Context: ... n / 3)) + multiple_of - 1) // multiple_of)   def read_json(path):     with open(path, "r") as f:         ret...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `reserved_special_token_`

Occurrences: 4

Context: ...    "<|eot_id|>",  # end of turn     ]     + [f"<|reserved_special_token_{i}|>" for i in range(5, 256 - 5)],     "3.1": [  ...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `rms_norm_eps`

Occurrences: 1

Context: ...num_hidden_layers=params["n_layers"],             rms_norm_eps=params["norm_eps"],             num_key_value_hea...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `rope_parameters`

Occurrences: 4

Context: ...version in ["3.1", "3.2", "Guard-3"]:             rope_parameters = {                 "factor": 32.0 if llama_versi...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `rope_theta`

Occurrences: 2

Context: ..._per_head = dim // n_heads     base = params.get("rope_theta", 10000.0)     inv_freq = 1.0 / (base ** (torch.a...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `rope_type`

Occurrences: 1

Context: ..._max_position_embeddings": 8192,                 "rope_type": "llama3",             }         else:          ...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `rotary_emb`

Occurrences: 1

Context: ...    state_dict[f"model.layers.{layer_i}.self_attn.rotary_emb.inv_freq"] = inv_freq             for k, v in sta...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `safe_serialization`

Occurrences: 8

Context: ...th,     input_base_path,     model_size=None,     safe_serialization=True,     llama_version="1",     vocab_size=None,...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 4

Context: ...llama_version == "3.2",         )          config.save_pretrained(tmp_model_path)          generation_config = Gene...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `self_attn`

Occurrences: 9

Context: ... = {                     f"model.layers.{layer_i}.self_attn.q_proj.weight": permute(                         ...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `single_word`

Occurrences: 3

Context: ...DDED_TOKEN = AddedToken(     "<|begin_of_text|>", single_word=False, lstrip=False, rstrip=False, normalized=Fal...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `special_tokens`

Occurrences: 11

Context: ...   pair=f"{bos}:0 $A:0 {bos}:1 $B:1",             special_tokens=[                 (bos, tokenizer.encode(bos)),  ...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `special_tokens_map`

Occurrences: 1

Context: ...ocessor(self.converted_tokenizer)         # finer special_tokens_map.json         self.converted_tokenizer._bos_token ...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `spm_path`

Occurrences: 2

Context: ...CIAL_TOKENS.get(str(args.llama_version), [])      spm_path = os.path.join(args.input_dir, "tokenizer.model")...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `start_header_id`

Occurrences: 4

Context: ...       "<|reserved_special_token_3|>",         "<|start_header_id|>",         "<|end_header_id|>",         "<|reser...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `state_dict`

Occurrences: 17

Context: ...== 1:                 # Unsharded                 state_dict = {                     f"model.layers.{layer_i}....

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `store_true`

Occurrences: 3

Context: ...` instead of saving it locally.",         action="store_true",         default=False,     )     parser.add_arg...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...t argparse import gc import json import os import tempfile import warnings  import torch from tokenizers imp...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `templates_for_version`

Occurrences: 2

Context: ...ces for chat templates in instruct models         templates_for_version = {             "2": ("meta-llama/Llama-2-7b-chat...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...           eos_token_id=eos_token_id,             tie_word_embeddings=llama_version == "3.2",         )          config...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `tmp_model_path`

Occurrences: 7

Context: ... dim2)      with tempfile.TemporaryDirectory() as tmp_model_path:         print(f"Fetching all parameters from the...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `tok_embeddings`

Occurrences: 2

Context: ...             "model.embed_tokens.weight": loaded["tok_embeddings.weight"],                 "model.norm.weight": lo...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `tokenizer_class`

Occurrences: 4

Context: ...lse ):     print("Converting the tokenizer.")     tokenizer_class = LlamaTokenizer if LlamaTokenizerFast is None el...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `tokenizer_object`

Occurrences: 1

Context: ..._tokenizer = PreTrainedTokenizerFast(             tokenizer_object=tokenizer,             bos_token="<|begin_of_text...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `tokenizer_only`

Occurrences: 1

Context: ..._hub,         )     )      if args.model_size != "tokenizer_only":         write_model(             model_path=arg...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `tokenizer_path`

Occurrences: 5

Context: ...           ]         )   def write_tokenizer(     tokenizer_path, input_tokenizer_path, llama_version="2", special...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `tokenizers`

Occurrences: 3

Context: ...mport tempfile import warnings  import torch from tokenizers import AddedToken, processors  from transformers ...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `top_p`

Occurrences: 1

Context: ...le=True,             temperature=0.6,             top_p=0.9,             bos_token_id=bos_token_id,      ...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `torch`

Occurrences: 17

Context: ...import os import tempfile import warnings  import torch from tokenizers import AddedToken, processors  fr...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `total_size`

Occurrences: 1

Context: ... Write configs         index_dict["metadata"] = {"total_size": param_count * 2}         write_json(index_dict,...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...om tokenizers import AddedToken, processors  from transformers import GenerationConfig, LlamaConfig, LlamaForCau...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `transformers.convert_slow_tokenizer`

Occurrences: 1

Context: ...lLM, LlamaTokenizer, PreTrainedTokenizerFast from transformers.convert_slow_tokenizer import TikTokenConverter   try:     from transfor...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `trim_offsets`

Occurrences: 2

Context: ...sors.Sequence(     [         processors.ByteLevel(trim_offsets=False),         processors.TemplateProcessing(   ...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ...                     f"model.layers.{layer_i}.mlp.up_proj.weight": loaded[f"layers.{layer_i}.feed_forward.w...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `update_post_processor`

Occurrences: 2

Context: ...      **additional_kwargs,         )         self.update_post_processor(self.converted_tokenizer)         # finer special...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `use_temp_dir`

Occurrences: 2

Context: ...e_serialization=safe_serialization, private=True, use_temp_dir=True)         else:             print("Saving to ...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...               f"model.layers.{layer_i}.self_attn.v_proj.weight": loaded[f"layers.{layer_i}.attention.wv.w...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `vocab_file`

Occurrences: 2

Context: ...verter(TikTokenConverter):     def __init__(self, vocab_file, special_tokens=None, instruct=False, llama_versi...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...fe_serialization=True,     llama_version="1",     vocab_size=None,     num_shards=None,     instruct=False,   ...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `warnings`

Occurrences: 3

Context: ...t gc import json import os import tempfile import warnings  import torch from tokenizers import AddedToken, ...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `weight_map`

Occurrences: 3

Context: ... ]         param_count = 0         index_dict = {"weight_map": {}}         for layer_i in range(n_layers):    ...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `weights_only`

Occurrences: 2

Context: ...path, "consolidated.00.pth"), map_location="cpu", weights_only=True             )         else:             # Sh...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `write_json`

Occurrences: 2

Context: ...ath, "r") as f:         return json.load(f)   def write_json(text, path):     with open(path, "w") as f:      ...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `write_model`

Occurrences: 2

Context: ...path, "w") as f:         json.dump(text, f)   def write_model(     model_path,     input_base_path,     model_s...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

### `write_tokenizer`

Occurrences: 2

Context: ...                 ),             ]         )   def write_tokenizer(     tokenizer_path, input_tokenizer_path, llama_...

[View in documentation](convert_llama_weights_to_hf.py_docs.md)

