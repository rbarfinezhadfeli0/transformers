# Keywords: convert_moshi_transformers.py

**File**: `src/transformers/models/moshi/convert_moshi_transformers.py`
**Keywords extracted**: 132

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument("--checkpoint_path", re...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `AutoFeatureExtractor`

Occurrences: 2

Context: ...iece import torch  from transformers import (     AutoFeatureExtractor,     GenerationConfig,     MimiModel,  # initial ...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `GenerationConfig`

Occurrences: 3

Context: ...ansformers import (     AutoFeatureExtractor,     GenerationConfig,     MimiModel,  # initial audio encoder     Mosh...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `MimiModel`

Occurrences: 2

Context: ...  AutoFeatureExtractor,     GenerationConfig,     MimiModel,  # initial audio encoder     MoshiConfig,     Mo...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `MoshiConfig`

Occurrences: 3

Context: ...nfig,     MimiModel,  # initial audio encoder     MoshiConfig,     MoshiForConditionalGeneration,     PreTraine...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `MoshiConverter`

Occurrences: 2

Context: ...) from transformers.convert_slow_tokenizer import MoshiConverter   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `MoshiForConditionalGeneration`

Occurrences: 2

Context: ...el,  # initial audio encoder     MoshiConfig,     MoshiForConditionalGeneration,     PreTrainedTokenizerFast,     logging, ) from...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 2

Context: ...shiConfig,     MoshiForConditionalGeneration,     PreTrainedTokenizerFast,     logging, ) from transformers.convert_slow_to...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model."     )     parser.add_argument(         "-...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `SentencePieceProcessor`

Occurrences: 1

Context: ..._path:         original_tokenizer = sentencepiece.SentencePieceProcessor(args.tokenizer_vocab_path)         tokenizer = Mo...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...eys())     if len(extra_keys) != 0:         raise ValueError(f"extra keys found: {extra_keys}")     if len(mis...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `_convert_model`

Occurrences: 2

Context: ...ack(lm_heads, dim=0)      return state_dict   def _convert_model(     state_dict,     hf_model,     convert_list, ...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `_grab_best_device`

Occurrences: 2

Context: ...d_parameters() if "final_proj" not in p[0])   def _grab_best_device(use_gpu=True):     if torch.cuda.device_count() >...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `_preprocess_state_dict`

Occurrences: 2

Context: ...p_layer_scale"),     ("alpha", "weight"), ]   def _preprocess_state_dict(state_dict, config):     # Moshi original weights...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `add_argument`

Occurrences: 6

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--checkpoint_path", required=True, default=None,...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...License. """Convert Moshi checkpoints."""  import argparse  import safetensors import sentencepiece import t...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `assert_param_count`

Occurrences: 1

Context: ...ging.get_logger("transformers.models.mimi")   def assert_param_count(model_1, model_2):     count_1 = sum(p[1].numel()...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...k>",             model_input_names=["input_ids", "attention_mask"],             clean_up_tokenization_spaces=False...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `audio_checkpoint`

Occurrences: 2

Context: ...eckpoint = original_checkpoint["best_state"]      audio_checkpoint = mimi_model.state_dict()     original_checkpoint...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `audio_encoder`

Occurrences: 2

Context: ...for k, v in list(state_dict.items()):         if "audio_encoder" not in k:             new_k = k if unwanted_pref...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `audio_encoder_config`

Occurrences: 2

Context: ...ig.from_pretrained(config_path)     else:         audio_encoder_config = mimi_model.config         config = MoshiConfig....

[View in documentation](convert_moshi_transformers.py_docs.md)

### `best_state`

Occurrences: 2

Context: ...etensors.torch.load_file(checkpoint_path)     if "best_state" in original_checkpoint:         # we might have ...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `bos_id`

Occurrences: 1

Context: ...alse,             bos_token_id=original_tokenizer.bos_id(),             eos_token_id=original_tokenizer.eo...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `bos_token_id`

Occurrences: 2

Context: ...,         pad_token_id=config.vocab_size,         bos_token_id=config.vocab_size,     )     generation_config.de...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `cache_implementation`

Occurrences: 2

Context: ...     max_length=config.num_codebooks + 1,         cache_implementation="sliding_window",     )      generation_config = ...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `chat_template`

Occurrences: 1

Context: ...          tokenizer_object=tokenizer,             chat_template=None,             unk_token="<unk>",             ...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `checkpoint_path`

Occurrences: 4

Context: ...el   @torch.no_grad() def convert_checkpoint(     checkpoint_path,     pytorch_dump_folder_path,     mimi_repo_id, ...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ames=["input_ids", "attention_mask"],             clean_up_tokenization_spaces=False,             bos_token_id=original_tokenize...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `codebook_idx`

Occurrences: 3

Context: ... input_projections = []     lm_heads = []     for codebook_idx in range(config.num_codebooks):         input_pro...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `config_path`

Occurrences: 5

Context: ...  pytorch_dump_folder_path,     mimi_repo_id,     config_path=None,     repo_id=None, ):     """     Copy/paste...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `convert_checkpoint`

Occurrences: 2

Context: ..._dict      return hf_model   @torch.no_grad() def convert_checkpoint(     checkpoint_path,     pytorch_dump_folder_pat...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `convert_list`

Occurrences: 4

Context: ... device = "cpu"     return torch.device(device)   convert_list = [     # GENERAL     ("out_norm", "decoder.model...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `convert_slow_tokenizer`

Occurrences: 1

Context: ...edTokenizerFast,     logging, ) from transformers.convert_slow_tokenizer import MoshiConverter   logging.set_verbosity_inf...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `depformer_emb`

Occurrences: 1

Context: ...RAL     ("out_norm", "decoder.model.norm"),     ("depformer_emb", "depth_decoder.emb"),     ("depformer_text_emb"...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `depformer_in`

Occurrences: 1

Context: ...        input_projections.append(state_dict.pop(f"depformer_in.{codebook_idx}.weight"))         lm_heads.append(...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `depformer_text_emb`

Occurrences: 1

Context: ...    ("depformer_emb", "depth_decoder.emb"),     ("depformer_text_emb", "depth_decoder.text_emb"),     ("text_emb", "de...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `depth_decoder`

Occurrences: 11

Context: ...m", "decoder.model.norm"),     ("depformer_emb", "depth_decoder.emb"),     ("depformer_text_emb", "depth_decoder....

[View in documentation](convert_moshi_transformers.py_docs.md)

### `depth_decoder_config`

Occurrences: 2

Context: ..._out)->mlp.fc2      for layer_idx in range(config.depth_decoder_config.num_hidden_layers):         linear_layers_in = [ ...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `depth_decoder_generation_config`

Occurrences: 2

Context: ...itionalGeneration(config).to(torch.bfloat16)      depth_decoder_generation_config = GenerationConfig(         do_sample=True,      ...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `device_count`

Occurrences: 1

Context: ...grab_best_device(use_gpu=True):     if torch.cuda.device_count() > 0 and use_gpu:         device = "cuda"     el...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `do_sample`

Occurrences: 2

Context: ...der_generation_config = GenerationConfig(         do_sample=True,         temperature=0.8,         top_k=250,...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...  ("text_emb", "decoder.model.emb"),     ("emb", "embed_tokens"),     ("text_linear", "decoder.lm_head"),     ("...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `eos_id`

Occurrences: 1

Context: ...id(),             eos_token_id=original_tokenizer.eos_id(),             pad_token_id=original_tokenizer.pa...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...token_id=original_tokenizer.bos_id(),             eos_token_id=original_tokenizer.eos_id(),             pad_toke...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `extra_keys`

Occurrences: 3

Context: ...der.decoder.model.embed_tokens.weight"     )      extra_keys = set(state_dict.keys()) - set(hf_model.state_dic...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: ....push_to_hub)      # upload feature extractor     feature_extractor = AutoFeatureExtractor.from_pretrained(args.mimi_...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `final_proj`

Occurrences: 3

Context: ...].numel() for p in model_1.named_parameters() if "final_proj" not in p[0])     count_2 = sum(p[1].numel() for ...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `from_audio_encoder_config`

Occurrences: 1

Context: ... = mimi_model.config         config = MoshiConfig.from_audio_encoder_config(audio_encoder_config)      model = MoshiForCondit...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...= _grab_best_device()      mimi_model = MimiModel.from_pretrained(mimi_repo_id, dtype=torch.bfloat16)      if confi...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `generation_config`

Occurrences: 4

Context: ...cache_implementation="sliding_window",     )      generation_config = GenerationConfig(         do_sample=True,      ...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...r   logging.set_verbosity_info() logger = logging.get_logger("transformers.models.mimi")   def assert_param_co...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...None, ):     hidden_size = config.hidden_size     head_dim = config.head_dim     num_heads = int(config.hidd...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `hf_model`

Occurrences: 8

Context: ...te_dict   def _convert_model(     state_dict,     hf_model,     convert_list,     device,     config,     un...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...ice,     config,     unwanted_prefix=None, ):     hidden_size = config.hidden_size     head_dim = config.head_d...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `in_proj_weight`

Occurrences: 6

Context: ...ict[k] = state_dict[k].squeeze()              if "in_proj_weight" in new_k:                 # split qkv into query...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...nk_token="<unk>",             model_input_names=["input_ids", "attention_mask"],             clean_up_tokeniz...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ...proj", "self_attn.o_proj.linear"),     ("norm1", "input_layernorm"),     ("norm2", "post_attention_layernorm"),    ...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `input_projections`

Occurrences: 4

Context: ...c2.weight"] = torch.stack(linear_layers_out)      input_projections = []     lm_heads = []     for codebook_idx in ra...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...      state_dict[new_k.replace("in_proj_weight", "k_proj.linear.weight")] = key_layer                  els...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `key_layer`

Occurrences: 4

Context: ...ayer = mixed_qkv[:, :qkv_dim]                     key_layer = mixed_qkv[:, qkv_dim : qkv_dim * 2]            ...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `key_value_head_dim`

Occurrences: 2

Context: ..._key_value_heads = config.num_key_value_heads     key_value_head_dim = config.num_key_value_heads * head_dim      stat...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `layer_idx`

Occurrences: 5

Context: ... # stack(gating.{i}.linear_out)->mlp.fc2      for layer_idx in range(config.depth_decoder_config.num_hidden_l...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `linear_in`

Occurrences: 3

Context: ...der.model"),     # TRANSFORMERS PART     ("gating.linear_in", "mlp.fc1"),     ("gating.linear_out", "mlp.fc2"...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `linear_layers_in`

Occurrences: 2

Context: ....depth_decoder_config.num_hidden_layers):         linear_layers_in = [             state_dict.pop(f"depformer.layers...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `linear_layers_out`

Occurrences: 2

Context: ... in range(config.num_codebooks)         ]         linear_layers_out = [             state_dict.pop(f"depformer.layers...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `linear_out`

Occurrences: 3

Context: ...    ("gating.linear_in", "mlp.fc1"),     ("gating.linear_out", "mlp.fc2"),     ("self_attn.out_proj", "self_at...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...b", "embed_tokens"),     ("text_linear", "decoder.lm_head"),     ("depformer", "depth_decoder"),     ("tran...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `lm_heads`

Occurrences: 4

Context: ...inear_layers_out)      input_projections = []     lm_heads = []     for codebook_idx in range(config.num_cod...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `load_file`

Occurrences: 1

Context: ...nfig      original_checkpoint = safetensors.torch.load_file(checkpoint_path)     if "best_state" in original_...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...ror(f"missing keys: {missing_keys}")     hf_model.load_state_dict(state_dict, strict=True)     n_params = param_cou...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...     min_length=config.num_codebooks + 1,         max_length=config.num_codebooks + 1,         cache_implement...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `mimi_model`

Occurrences: 3

Context: ...gn.     """     device = _grab_best_device()      mimi_model = MimiModel.from_pretrained(mimi_repo_id, dtype=t...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `mimi_repo_id`

Occurrences: 5

Context: ...heckpoint_path,     pytorch_dump_folder_path,     mimi_repo_id,     config_path=None,     repo_id=None, ):     "...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `min_length`

Occurrences: 1

Context: ...      temperature=0.8,         top_k=250,         min_length=config.num_codebooks + 1,         max_length=conf...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `missing_keys`

Occurrences: 3

Context: ...t.keys()) - set(hf_model.state_dict().keys())     missing_keys = set(hf_model.state_dict().keys()) - set(state_d...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `mixed_qkv`

Occurrences: 12

Context: ...plit qkv into query key and value                 mixed_qkv = state_dict.pop(k)                 if "depth_dec...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `mlp_layer_scale`

Occurrences: 1

Context: ... "self_attn_layer_scale"),     ("layer_scale_2", "mlp_layer_scale"),     ("alpha", "weight"), ]   def _preprocess_s...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...=None,             unk_token="<unk>",             model_input_names=["input_ids", "attention_mask"],             clea...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `n_heads`

Occurrences: 3

Context: ...   # permute for sliced rotary     def permute(w, n_heads, dim1=hidden_size, dim2=hidden_size):         ret...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `n_params`

Occurrences: 2

Context: ...odel.load_state_dict(state_dict, strict=True)     n_params = param_count(hf_model)      logger.info(f"model ...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `named_parameters`

Occurrences: 3

Context: ...:     count_1 = sum(p[1].numel() for p in model_1.named_parameters() if "final_proj" not in p[0])     count_2 = sum(...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `new_k`

Occurrences: 15

Context: ...         if "audio_encoder" not in k:             new_k = k if unwanted_prefix is None else k[len(unwante...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `new_layer_name`

Occurrences: 2

Context: ...wanted_prefix) :]             for old_layer_name, new_layer_name in convert_list:                 if old_layer_nam...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...     del state_dict      return hf_model   @torch.no_grad() def convert_checkpoint(     checkpoint_path,   ...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `num_codebooks`

Occurrences: 7

Context: ...ear_in.weight")             for i in range(config.num_codebooks)         ]         linear_layers_out = [         ...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `num_heads`

Occurrences: 2

Context: ...ig.hidden_size     head_dim = config.head_dim     num_heads = int(config.hidden_size // config.head_dim)     ...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...or layer_idx in range(config.depth_decoder_config.num_hidden_layers):         linear_layers_in = [             state_...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `num_key_value_heads`

Occurrences: 4

Context: ... = int(config.hidden_size // config.head_dim)     num_key_value_heads = config.num_key_value_heads     key_value_head_d...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ..."mlp.fc2"),     ("self_attn.out_proj", "self_attn.o_proj.linear"),     ("norm1", "input_layernorm"),     (...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `old_layer_name`

Occurrences: 3

Context: ...ne else k[len(unwanted_prefix) :]             for old_layer_name, new_layer_name in convert_list:                 ...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `original_checkpoint`

Occurrences: 6

Context: ... model.generation_config = generation_config      original_checkpoint = safetensors.torch.load_file(checkpoint_path)   ...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `original_tokenizer`

Occurrences: 4

Context: ...kenizer     if args.tokenizer_vocab_path:         original_tokenizer = sentencepiece.SentencePieceProcessor(args.token...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `out_norm`

Occurrences: 1

Context: ...ce(device)   convert_list = [     # GENERAL     ("out_norm", "decoder.model.norm"),     ("depformer_emb", "d...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `out_proj`

Occurrences: 1

Context: ...("gating.linear_out", "mlp.fc2"),     ("self_attn.out_proj", "self_attn.o_proj.linear"),     ("norm1", "inpu...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `output_layer`

Occurrences: 3

Context: ...w_k and "depth_decoder" in new_k:                 output_layer = state_dict.pop(k)                 state_dict[ne...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `pad_id`

Occurrences: 1

Context: ...id(),             pad_token_id=original_tokenizer.pad_id(),         )          tokenizer.save_pretrained(a...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ...   cache_implementation="sliding_window",         pad_token_id=config.vocab_size,         bos_token_id=config.vo...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `param_count`

Occurrences: 2

Context: ...count_1} != {model_2.__class__}: {count_2}"   def param_count(model):     return sum(p[1].numel() for p in mode...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...n the Hugging Face hub."     )      args = parser.parse_args()      # convert tokenizer     if args.tokenizer_...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `permute`

Occurrences: 4

Context: ..._preprocess_state_dict(state_dict, config)      # permute for sliced rotary     def permute(w, n_heads, dim...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `post_attention_layernorm`

Occurrences: 1

Context: ...     ("norm1", "input_layernorm"),     ("norm2", "post_attention_layernorm"),     ("layer_scale_1", "self_attn_layer_scale")...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `push_to_hub`

Occurrences: 9

Context: ...     print("Pushing to the hub...")         model.push_to_hub(repo_id)   if __name__ == "__main__":     parser ...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 6

Context: ... def convert_checkpoint(     checkpoint_path,     pytorch_dump_folder_path,     mimi_repo_id,     config_path=None,     repo...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...      state_dict[new_k.replace("in_proj_weight", "q_proj.linear.weight")] = query_layer                   ...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `qkv_dim`

Occurrences: 10

Context: ...ks, -1, mixed_qkv.shape[-1])                      qkv_dim = mixed_qkv.size(1) // 3                      que...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `query_layer`

Occurrences: 4

Context: ...dim = mixed_qkv.size(1) // 3                      query_layer = mixed_qkv[:, :qkv_dim]                     key_...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `repo_id`

Occurrences: 3

Context: ...path,     mimi_repo_id,     config_path=None,     repo_id=None, ):     """     Copy/paste/tweak model's wei...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `safetensors`

Occurrences: 2

Context: ...rt Moshi checkpoints."""  import argparse  import safetensors import sentencepiece import torch  from transform...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ..., model, convert_list, device, config)      model.save_pretrained(pytorch_dump_folder_path)      if repo_id:       ...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...c1"),     ("gating.linear_out", "mlp.fc2"),     ("self_attn.out_proj", "self_attn.o_proj.linear"),     ("norm...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `self_attn_layer_scale`

Occurrences: 1

Context: ...ost_attention_layernorm"),     ("layer_scale_1", "self_attn_layer_scale"),     ("layer_scale_2", "mlp_layer_scale"),     ...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `sentencepiece`

Occurrences: 2

Context: ...s."""  import argparse  import safetensors import sentencepiece import torch  from transformers import (     Auto...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...rt_slow_tokenizer import MoshiConverter   logging.set_verbosity_info() logger = logging.get_logger("transformers.model...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `sliding_window`

Occurrences: 2

Context: ....num_codebooks + 1,         cache_implementation="sliding_window",     )      generation_config = GenerationConfig...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `state_dict`

Occurrences: 35

Context: ...alpha", "weight"), ]   def _preprocess_state_dict(state_dict, config):     # Moshi original weights are using ...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `text_emb`

Occurrences: 2

Context: ....emb"),     ("depformer_text_emb", "depth_decoder.text_emb"),     ("text_emb", "decoder.model.emb"),     ("e...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `text_embed_tokens`

Occurrences: 1

Context: ...he last one by hand     state_dict["depth_decoder.text_embed_tokens.weight"] = state_dict.pop(         "depth_decoder...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `text_linear`

Occurrences: 1

Context: ...r.model.emb"),     ("emb", "embed_tokens"),     ("text_linear", "decoder.lm_head"),     ("depformer", "depth_de...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `to_diff_dict`

Occurrences: 1

Context: ..._decoder_config = depth_decoder_generation_config.to_diff_dict()      model.generation_config = generation_confi...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `tokenizer_object`

Occurrences: 1

Context: ... tokenizer = PreTrainedTokenizerFast(             tokenizer_object=tokenizer,             chat_template=None,       ...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `tokenizer_vocab_path`

Occurrences: 4

Context: ... checkpoint")     parser.add_argument(         "--tokenizer_vocab_path", required=False, default=None, type=str, help="P...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `top_k`

Occurrences: 2

Context: ... do_sample=True,         temperature=0.8,         top_k=250,         min_length=config.num_codebooks + 1,...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `torch`

Occurrences: 11

Context: ...e  import safetensors import sentencepiece import torch  from transformers import (     AutoFeatureExtrac...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...fetensors import sentencepiece import torch  from transformers import (     AutoFeatureExtractor,     Generation...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `transformers.convert_slow_tokenizer`

Occurrences: 1

Context: ...     PreTrainedTokenizerFast,     logging, ) from transformers.convert_slow_tokenizer import MoshiConverter   logging.set_verbosity_inf...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `unk_token`

Occurrences: 1

Context: ...izer,             chat_template=None,             unk_token="<unk>",             model_input_names=["input_id...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `unwanted_prefix`

Occurrences: 3

Context: ...el,     convert_list,     device,     config,     unwanted_prefix=None, ):     hidden_size = config.hidden_size    ...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `use_gpu`

Occurrences: 2

Context: ..."final_proj" not in p[0])   def _grab_best_device(use_gpu=True):     if torch.cuda.device_count() > 0 and u...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...      state_dict[new_k.replace("in_proj_weight", "v_proj.linear.weight")] = value_layer             elif "...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `value_layer`

Occurrences: 3

Context: ...qkv[:, qkv_dim : qkv_dim * 2]                     value_layer = mixed_qkv[:, qkv_dim * 2 :]                    ...

[View in documentation](convert_moshi_transformers.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...ion="sliding_window",         pad_token_id=config.vocab_size,         bos_token_id=config.vocab_size,     )   ...

[View in documentation](convert_moshi_transformers.py_docs.md)

