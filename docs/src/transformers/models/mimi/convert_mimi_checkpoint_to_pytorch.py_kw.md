# Keywords: convert_mimi_checkpoint_to_pytorch.py

**File**: `src/transformers/models/mimi/convert_mimi_checkpoint_to_pytorch.py`
**Keywords extracted**: 81

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument("--checkpoint_path", re...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `EncodecFeatureExtractor`

Occurrences: 2

Context: ...sors import torch  from transformers import (     EncodecFeatureExtractor,     MimiConfig,     MimiModel,     logging, )   ...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `MimiConfig`

Occurrences: 3

Context: ...formers import (     EncodecFeatureExtractor,     MimiConfig,     MimiModel,     logging, )   logging.set_verb...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `MimiModel`

Occurrences: 2

Context: ...     EncodecFeatureExtractor,     MimiConfig,     MimiModel,     logging, )   logging.set_verbosity_info() lo...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model."     )     parser.add_argument(         "-...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...eys())     if len(extra_keys) != 0:         raise ValueError(f"extra keys found: {extra_keys}")     if len(mis...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `_convert_model`

Occurrences: 2

Context: ...    ("layer_scale_2", "mlp_layer_scale"), ]   def _convert_model(     state_dict,     hf_model,     convert_list, ...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `_grab_best_device`

Occurrences: 2

Context: ...d_parameters() if "final_proj" not in p[0])   def _grab_best_device(use_gpu=True):     if torch.cuda.device_count() >...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `acoustic_residual_vector_quantizer`

Occurrences: 2

Context: ...tizer"),     ("quantizer.rvq_rest.vq", "quantizer.acoustic_residual_vector_quantizer"),     ("quantizer.rvq_rest", "quantizer.acoustic...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--checkpoint_path", required=True, default=None,...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ... License. """Convert Mimi checkpoints."""  import argparse  import safetensors import torch  from transforme...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `assert_param_count`

Occurrences: 1

Context: ...ging.get_logger("transformers.models.mimi")   def assert_param_count(model_1, model_2):     count_1 = sum(p[1].numel()...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `audio_channels`

Occurrences: 1

Context: ...odecFeatureExtractor(         feature_size=config.audio_channels,         sampling_rate=config.sampling_rate,     ...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `best_state`

Occurrences: 2

Context: ...etensors.torch.load_file(checkpoint_path)     if "best_state" in original_checkpoint:         # we might have ...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `checkpoint_path`

Occurrences: 4

Context: ...el   @torch.no_grad() def convert_checkpoint(     checkpoint_path,     pytorch_dump_folder_path,     config_path=No...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `config_path`

Occurrences: 5

Context: ...heckpoint_path,     pytorch_dump_folder_path,     config_path=None,     repo_id=None, ):     """     Copy/paste...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `convert_checkpoint`

Occurrences: 2

Context: ..._dict      return hf_model   @torch.no_grad() def convert_checkpoint(     checkpoint_path,     pytorch_dump_folder_pat...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `convert_list`

Occurrences: 4

Context: ... device = "cpu"     return torch.device(device)   convert_list = [     # GENERAL     ("conv.conv.conv", "conv"),...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `decoder_transformer`

Occurrences: 2

Context: ...ormer.transformer", "encoder_transformer"),     ("decoder_transformer.transformer", "decoder_transformer"),     ("linea...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `device_count`

Occurrences: 1

Context: ...grab_best_device(use_gpu=True):     if torch.cuda.device_count() > 0 and use_gpu:         device = "cuda"     el...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `embed_sum`

Occurrences: 1

Context: ...tialized", "initialized"),     ("embedding_sum", "embed_sum"),     # ENCODER PART     ("encoder.model", "enco...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `embedding_sum`

Occurrences: 1

Context: ...ook"),     ("_initialized", "initialized"),     ("embedding_sum", "embed_sum"),     # ENCODER PART     ("encoder....

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `encoder_transformer`

Occurrences: 2

Context: ... "decoder.layers"),     # TRANSFORMERS PART     ("encoder_transformer.transformer", "encoder_transformer"),     ("decod...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `extra_keys`

Occurrences: 3

Context: ...       state_dict[new_k] = state_dict.pop(k)      extra_keys = set(state_dict.keys()) - set(hf_model.state_dic...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: ... MimiConfig()      model = MimiModel(config)      feature_extractor = EncodecFeatureExtractor(         feature_size=c...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `feature_size`

Occurrences: 1

Context: ...ture_extractor = EncodecFeatureExtractor(         feature_size=config.audio_channels,         sampling_rate=conf...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `final_proj`

Occurrences: 3

Context: ...].numel() for p in model_1.named_parameters() if "final_proj" not in p[0])     count_2 = sum(p[1].numel() for ...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...fig_path is not None:         config = MimiConfig.from_pretrained(config_path)     else:         config = MimiConfi...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...)   logging.set_verbosity_info() logger = logging.get_logger("transformers.models.mimi")   def assert_param_co...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...None, ):     hidden_size = config.hidden_size     head_dim = config.head_dim     num_heads = int(config.hidd...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `hf_model`

Occurrences: 8

Context: ...le"), ]   def _convert_model(     state_dict,     hf_model,     convert_list,     device,     config,     un...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...ice,     config,     unwanted_prefix=None, ):     hidden_size = config.hidden_size     head_dim = config.head_d...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `in_proj_weight`

Occurrences: 4

Context: ...lace(old_layer_name, new_layer_name)          if "in_proj_weight" in new_k:             # split qkv into query key...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ...tn.out_proj", "self_attn.o_proj"),     ("norm1", "input_layernorm"),     ("norm2", "post_attention_layernorm"),    ...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...      state_dict[new_k.replace("in_proj_weight", "k_proj.weight")] = permute(                 key_layer, n...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `key_layer`

Occurrences: 2

Context: ...    query_layer = mixed_qkv[:qkv_dim]             key_layer = mixed_qkv[qkv_dim : qkv_dim * 2]             va...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `key_value_head_dim`

Occurrences: 2

Context: ..._key_value_heads = config.num_key_value_heads     key_value_head_dim = config.num_key_value_heads * head_dim      # pe...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `load_file`

Occurrences: 1

Context: ...ath)      original_checkpoint = safetensors.torch.load_file(checkpoint_path)     if "best_state" in original_...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...ror(f"missing keys: {missing_keys}")     hf_model.load_state_dict(state_dict, strict=True)     n_params = param_cou...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `missing_keys`

Occurrences: 3

Context: ...t.keys()) - set(hf_model.state_dict().keys())     missing_keys = set(hf_model.state_dict().keys()) - set(state_d...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `mixed_qkv`

Occurrences: 5

Context: ... # split qkv into query key and value             mixed_qkv = state_dict.pop(k)             qkv_dim = mixed_q...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `mlp_layer_scale`

Occurrences: 1

Context: ... "self_attn_layer_scale"),     ("layer_scale_2", "mlp_layer_scale"), ]   def _convert_model(     state_dict,     hf...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `n_heads`

Occurrences: 3

Context: ...   # permute for sliced rotary     def permute(w, n_heads, dim1=hidden_size, dim2=hidden_size):         ret...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `n_params`

Occurrences: 2

Context: ...odel.load_state_dict(state_dict, strict=True)     n_params = param_count(hf_model)      logger.info(f"model ...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `named_parameters`

Occurrences: 3

Context: ...:     count_1 = sum(p[1].numel() for p in model_1.named_parameters() if "final_proj" not in p[0])     count_2 = sum(...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `new_k`

Occurrences: 9

Context: ...    for k, v in list(state_dict.items()):         new_k = k if unwanted_prefix is None else k[len(unwante...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `new_layer_name`

Occurrences: 2

Context: ...n(unwanted_prefix) :]         for old_layer_name, new_layer_name in convert_list:             if old_layer_name in...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...     del state_dict      return hf_model   @torch.no_grad() def convert_checkpoint(     checkpoint_path,   ...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `num_heads`

Occurrences: 2

Context: ...ig.hidden_size     head_dim = config.head_dim     num_heads = int(config.hidden_size // config.head_dim)     ...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `num_key_value_heads`

Occurrences: 4

Context: ... = int(config.hidden_size // config.head_dim)     num_key_value_heads = config.num_key_value_heads     key_value_head_d...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ..."mlp.fc2"),     ("self_attn.out_proj", "self_attn.o_proj"),     ("norm1", "input_layernorm"),     ("norm2"...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `old_layer_name`

Occurrences: 3

Context: ...s None else k[len(unwanted_prefix) :]         for old_layer_name, new_layer_name in convert_list:             if o...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `original_checkpoint`

Occurrences: 5

Context: ...or.save_pretrained(pytorch_dump_folder_path)      original_checkpoint = safetensors.torch.load_file(checkpoint_path)   ...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `out_proj`

Occurrences: 1

Context: ...c1"),     ("linear2", "mlp.fc2"),     ("self_attn.out_proj", "self_attn.o_proj"),     ("norm1", "input_layer...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `param_count`

Occurrences: 2

Context: ...count_1} != {model_2.__class__}: {count_2}"   def param_count(model):     return sum(p[1].numel() for p in mode...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...n the Hugging Face hub."     )      args = parser.parse_args()     convert_checkpoint(         args.checkpoint...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `permute`

Occurrences: 4

Context: ...im = config.num_key_value_heads * head_dim      # permute for sliced rotary     def permute(w, n_heads, dim...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `post_attention_layernorm`

Occurrences: 1

Context: ...     ("norm1", "input_layernorm"),     ("norm2", "post_attention_layernorm"),     ("layer_scale_1", "self_attn_layer_scale")...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `push_to_hub`

Occurrences: 4

Context: ...Pushing to the hub...")         feature_extractor.push_to_hub(repo_id)         model.push_to_hub(repo_id)   if ...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 5

Context: ... def convert_checkpoint(     checkpoint_path,     pytorch_dump_folder_path,     config_path=None,     repo_id=None, ):     "...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...      state_dict[new_k.replace("in_proj_weight", "q_proj.weight")] = permute(query_layer, num_heads)      ...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `qkv_dim`

Occurrences: 5

Context: ...        mixed_qkv = state_dict.pop(k)             qkv_dim = mixed_qkv.size(0) // 3              query_layer...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `query_layer`

Occurrences: 2

Context: ...    qkv_dim = mixed_qkv.size(0) // 3              query_layer = mixed_qkv[:qkv_dim]             key_layer = mix...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 4

Context: ...torch_dump_folder_path,     config_path=None,     repo_id=None, ):     """     Copy/paste/tweak model's wei...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `rvq_first`

Occurrences: 2

Context: ...convtr", "conv"),     # QUANTIZER     ("quantizer.rvq_first.vq", "quantizer.semantic_residual_vector_quantize...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `rvq_rest`

Occurrences: 2

Context: ...ntic_residual_vector_quantizer"),     ("quantizer.rvq_rest.vq", "quantizer.acoustic_residual_vector_quantize...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `safetensors`

Occurrences: 2

Context: ...ert Mimi checkpoints."""  import argparse  import safetensors import torch  from transformers import (     Enco...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `sampling_rate`

Occurrences: 2

Context: ...      feature_size=config.audio_channels,         sampling_rate=config.sampling_rate,     )     feature_extractor...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...config.sampling_rate,     )     feature_extractor.save_pretrained(pytorch_dump_folder_path)      original_checkpoin...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...1", "mlp.fc1"),     ("linear2", "mlp.fc2"),     ("self_attn.out_proj", "self_attn.o_proj"),     ("norm1", "in...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `self_attn_layer_scale`

Occurrences: 1

Context: ...ost_attention_layernorm"),     ("layer_scale_1", "self_attn_layer_scale"),     ("layer_scale_2", "mlp_layer_scale"), ]   ...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `semantic_residual_vector_quantizer`

Occurrences: 2

Context: ...ANTIZER     ("quantizer.rvq_first.vq", "quantizer.semantic_residual_vector_quantizer"),     ("quantizer.rvq_first", "quantizer.semanti...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...miConfig,     MimiModel,     logging, )   logging.set_verbosity_info() logger = logging.get_logger("transformers.model...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 14

Context: ..., "mlp_layer_scale"), ]   def _convert_model(     state_dict,     hf_model,     convert_list,     device,     ...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 5

Context: ...s."""  import argparse  import safetensors import torch  from transformers import (     EncodecFeatureExt...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...t argparse  import safetensors import torch  from transformers import (     EncodecFeatureExtractor,     MimiCon...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `unwanted_prefix`

Occurrences: 3

Context: ...el,     convert_list,     device,     config,     unwanted_prefix=None, ):     hidden_size = config.hidden_size    ...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `use_gpu`

Occurrences: 2

Context: ..."final_proj" not in p[0])   def _grab_best_device(use_gpu=True):     if torch.cuda.device_count() > 0 and u...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...      state_dict[new_k.replace("in_proj_weight", "v_proj.weight")] = value_layer         else:            ...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ...er = mixed_qkv[qkv_dim : qkv_dim * 2]             value_layer = mixed_qkv[qkv_dim * 2 :]              state_dic...

[View in documentation](convert_mimi_checkpoint_to_pytorch.py_docs.md)

