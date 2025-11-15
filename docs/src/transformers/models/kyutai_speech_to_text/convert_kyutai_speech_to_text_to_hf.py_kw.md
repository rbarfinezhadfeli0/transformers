# Keywords: convert_kyutai_speech_to_text_to_hf.py

**File**: `src/transformers/models/kyutai_speech_to_text/convert_kyutai_speech_to_text_to_hf.py`
**Keywords extracted**: 118

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...output_dir}")   def main():     parser = argparse.ArgumentParser(description="Convert Moshi ASR weights to Hugging...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `KyutaiSpeechToTextConfig`

Occurrences: 2

Context: ...iece import torch  from transformers import (     KyutaiSpeechToTextConfig,     KyutaiSpeechToTextFeatureExtractor,     Kyut...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `KyutaiSpeechToTextFeatureExtractor`

Occurrences: 2

Context: ...ormers import (     KyutaiSpeechToTextConfig,     KyutaiSpeechToTextFeatureExtractor,     KyutaiSpeechToTextForConditionalGeneration, ...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `KyutaiSpeechToTextForConditionalGeneration`

Occurrences: 3

Context: ...nfig,     KyutaiSpeechToTextFeatureExtractor,     KyutaiSpeechToTextForConditionalGeneration,     KyutaiSpeechToTextProcessor,     PreTrainedT...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `KyutaiSpeechToTextProcessor`

Occurrences: 2

Context: ...  KyutaiSpeechToTextForConditionalGeneration,     KyutaiSpeechToTextProcessor,     PreTrainedTokenizerFast, ) from transformers...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `MoshiConverter`

Occurrences: 2

Context: ...) from transformers.convert_slow_tokenizer import MoshiConverter from transformers.utils.hub import cached_file   ...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 2

Context: ...lGeneration,     KyutaiSpeechToTextProcessor,     PreTrainedTokenizerFast, ) from transformers.convert_slow_tokenizer impor...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `SentencePieceProcessor`

Occurrences: 1

Context: ...onverted()     original_tokenizer = sentencepiece.SentencePieceProcessor(tokenizer_path)      tokenizer = PreTrainedTokeni...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `acoustic_residual_vector_quantizer`

Occurrences: 2

Context: ...izer",     r"quantizer\.rvq_rest\.vq": "quantizer.acoustic_residual_vector_quantizer",     r"quantizer\.rvq_rest": "quantizer.acoustic...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `add_argument`

Occurrences: 10

Context: ...hi ASR weights to HuggingFace format")     parser.add_argument(         "--input_path_or_repo",         type=str...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ions and # limitations under the License.  import argparse import gc import os import re  import safetensors...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ..."<unk>",         model_input_names=["input_ids", "attention_mask"],         clean_up_tokenization_spaces=False,   ...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `audio_delay_seconds`

Occurrences: 5

Context: ...    codec_model_path_or_repo,     output_dir,     audio_delay_seconds,     audio_silence_prefix_seconds, ):     tokeniz...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `audio_silence_prefix_seconds`

Occurrences: 5

Context: ...epo,     output_dir,     audio_delay_seconds,     audio_silence_prefix_seconds, ):     tokenizer_path = cached_file(         inp...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `audio_window_size`

Occurrences: 1

Context: ..._model_config = False     model.generation_config.audio_window_size = 1     model.generation_config.cache_implementat...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `bos_id`

Occurrences: 1

Context: ...es=False,         bos_token_id=original_tokenizer.bos_id(),         eos_token_id=original_tokenizer.eos_id...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ...      clean_up_tokenization_spaces=False,         bos_token_id=original_tokenizer.bos_id(),         eos_token_id...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `cache_implementation`

Occurrences: 2

Context: ...audio_window_size = 1     model.generation_config.cache_implementation = "sliding_window"      model.codec_model.generat...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `cached_file`

Occurrences: 4

Context: ...MoshiConverter from transformers.utils.hub import cached_file   # fmt: off MOSHI_ORIGINAL_TO_CONVERTED_KEY_MAPP...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `chat_template`

Occurrences: 1

Context: ...Fast(         tokenizer_object=tokenizer,         chat_template=None,         unk_token="<unk>",         model_in...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ut_names=["input_ids", "attention_mask"],         clean_up_tokenization_spaces=False,         bos_token_id=original_tokenizer.bo...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `codec_config`

Occurrences: 3

Context: ...128,     )     config.use_cache = True     config.codec_config.sliding_window = 250      model_path = cached_fil...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `codec_model`

Occurrences: 4

Context: ...ear_weight}, strict=True, assign=True)      model.codec_model.load_state_dict(codec_state_dict, strict=True, as...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `codec_model_name`

Occurrences: 2

Context: ...    model_name,     codec_model_path_or_repo,     codec_model_name,     output_dir,     safe_serialization=True,    ...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `codec_model_path_or_repo`

Occurrences: 6

Context: ...odel(     input_path_or_repo,     model_name,     codec_model_path_or_repo,     codec_model_name,     output_dir,     safe_s...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `codec_path`

Occurrences: 3

Context: ...nput_path_or_repo,         model_name,     )      codec_path = cached_file(         codec_model_path_or_repo, ...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `codec_state_dict`

Occurrences: 4

Context: ...ters from the checkpoint at {codec_path}...")     codec_state_dict = safetensors.torch.load_file(codec_path)      pr...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `convert_key`

Occurrences: 3

Context: ..., dim2).transpose(1, 2).reshape(dim1, dim2)   def convert_key(key, mapping):     for pattern, replacement in ma...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `convert_kyutai_speech_to_text_state_dict`

Occurrences: 2

Context: ...b(pattern, replacement, key)     return key   def convert_kyutai_speech_to_text_state_dict(state_dict, config, unwanted_prefix="transformer....

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `convert_mimi_state_dict`

Occurrences: 2

Context: ... state_dict.pop(key)      return state_dict   def convert_mimi_state_dict(state_dict, config, unwanted_prefix=None):     hi...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `convert_slow_tokenizer`

Occurrences: 1

Context: ...     PreTrainedTokenizerFast, ) from transformers.convert_slow_tokenizer import MoshiConverter from transformers.utils.hub...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `current_parameter`

Occurrences: 1

Context: ...ONVERTED_KEY_MAPPING)          # Post-process the current_parameter.         if "alpha" in key:             state_dic...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `decoder_transformer`

Occurrences: 2

Context: ...ormer\.transformer": "encoder_transformer",     r"decoder_transformer\.transformer": "decoder_transformer",     r"linea...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...from_pretrained(output_dir, dtype=torch.bfloat16, device_map="auto")     print("Model reloaded successfully.")...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `embed_sum`

Occurrences: 1

Context: ...itialized": "initialized",     r"embedding_sum": "embed_sum",     r"encoder\.model": "encoder.layers",     r"...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...s(1, config.hidden_size)], dim=0)     state_dict["embed_tokens.embed_tokens.weight"] = embed_tokens_weight      ...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `embed_tokens_weight`

Occurrences: 9

Context: ...lue_heads * head_dim      # concat embeddings     embed_tokens_weight = []     for i in range(32):         embed_tokens...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `embedding_sum`

Occurrences: 1

Context: ...ebook",     r"_initialized": "initialized",     r"embedding_sum": "embed_sum",     r"encoder\.model": "encoder.la...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `encoder_transformer`

Occurrences: 2

Context: ...",     r"decoder\.model": "decoder.layers",     r"encoder_transformer\.transformer": "encoder_transformer",     r"decod...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `eos_id`

Occurrences: 1

Context: ...bos_id(),         eos_token_id=original_tokenizer.eos_id(),         pad_token_id=original_tokenizer.pad_id...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...bos_token_id=original_tokenizer.bos_id(),         eos_token_id=original_tokenizer.eos_id(),         pad_token_id...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...nverting the model.")     os.makedirs(output_dir, exist_ok=True)      config = KyutaiSpeechToTextConfig(    ...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `feature_extractor`

Occurrences: 2

Context: ..._token_id=original_tokenizer.pad_id(),     )      feature_extractor = KyutaiSpeechToTextFeatureExtractor(         aud...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...")     KyutaiSpeechToTextForConditionalGeneration.from_pretrained(output_dir, dtype=torch.bfloat16, device_map="aut...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `generation_config`

Occurrences: 6

Context: ...r_path      # default generation config     model.generation_config._from_model_config = False     model.generation_c...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `head_dim`

Occurrences: 9

Context: ...rmer."):     hidden_size = config.hidden_size     head_dim = config.head_dim     num_heads = int(config.hidd...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 14

Context: ...ict, config, unwanted_prefix="transformer."):     hidden_size = config.hidden_size     head_dim = config.head_d...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `in_proj_weight`

Occurrences: 8

Context: ...ict[key] = state_dict[key].squeeze()          if "in_proj_weight" in new_key:             # split qkv into query k...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...   unk_token="<unk>",         model_input_names=["input_ids", "attention_mask"],         clean_up_tokenizatio...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ... r"norm1":                                      r"input_layernorm",     r"norm2":                              r"po...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `input_path_or_repo`

Occurrences: 9

Context: ...ey)      return state_dict   def write_model(     input_path_or_repo,     model_name,     codec_model_path_or_repo,   ...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `input_tensor`

Occurrences: 2

Context: ..._layer_scale", } # fmt: on   def permute_for_rope(input_tensor, n_heads, dim1, dim2):     """     When you go fr...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...    state_dict[new_key.replace("in_proj_weight", "k_proj.linear.weight")] = permute_for_rope(             ...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `key_layer`

Occurrences: 4

Context: ...    query_layer = mixed_qkv[:qkv_dim]             key_layer = mixed_qkv[qkv_dim : qkv_dim * 2]             va...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `key_value_head_dim`

Occurrences: 4

Context: ..._key_value_heads = config.num_key_value_heads     key_value_head_dim = config.num_key_value_heads * head_dim      # co...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `linear_in`

Occurrences: 1

Context: ...                           r"norm",     r"gating\.linear_in":                              r"mlp.fc1",     r"...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `linear_out`

Occurrences: 1

Context: ...                        r"mlp.fc1",     r"gating\.linear_out":                             r"mlp.fc2",     r"s...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `linear_weight`

Occurrences: 4

Context: ...SpeechToTextForConditionalGeneration(config)      linear_weight = state_dict.pop("text_linear.weight")     model....

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...t, torch.zeros(1, config.hidden_size)])     model.lm_head.load_state_dict({"weight": linear_weight}, strict...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `load_file`

Occurrences: 2

Context: ...del_path}...")     state_dict = safetensors.torch.load_file(model_path)      print(f"Fetching all parameters ...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 3

Context: ...te_dict.pop("text_linear.weight")     model.model.load_state_dict(state_dict, strict=True, assign=True)      linear...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...echToTextConfig(         vocab_size=8001,         max_position_embeddings=375,         num_hidden_layers=16,         num_at...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `mimi_name`

Occurrences: 2

Context: ...ights",     )     parser.add_argument(         "--mimi_name",         type=str,         required=True,       ...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `mixed_qkv`

Occurrences: 10

Context: ... # split qkv into query key and value             mixed_qkv = state_dict.pop(key)             qkv_dim = mixed...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `mlp_layer_scale`

Occurrences: 2

Context: ...  r"layer_scale_2":                             r"mlp_layer_scale",     r"alpha":                                  ...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...template=None,         unk_token="<unk>",         model_input_names=["input_ids", "attention_mask"],         clean_up...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `model_name`

Occurrences: 4

Context: ...ct   def write_model(     input_path_or_repo,     model_name,     codec_model_path_or_repo,     codec_model_na...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `model_path`

Occurrences: 3

Context: ...    config.codec_config.sliding_window = 250      model_path = cached_file(         input_path_or_repo,       ...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `n_heads`

Occurrences: 3

Context: ... } # fmt: on   def permute_for_rope(input_tensor, n_heads, dim1, dim2):     """     When you go from the co...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `new_key`

Occurrences: 18

Context: ... not None and unwanted_prefix in key:             new_key = key[len(unwanted_prefix) :]         else:      ...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...ddings=375,         num_hidden_layers=16,         num_attention_heads=16,         num_key_value_heads=16,         head_...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `num_heads`

Occurrences: 4

Context: ...ig.hidden_size     head_dim = config.head_dim     num_heads = int(config.hidden_size // config.head_dim)     ...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...001,         max_position_embeddings=375,         num_hidden_layers=16,         num_attention_heads=16,         num_k...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `num_key_value_heads`

Occurrences: 9

Context: ... = int(config.hidden_size // config.head_dim)     num_key_value_heads = config.num_key_value_heads     key_value_head_d...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ..."self_attn\.out_proj":                r"self_attn.o_proj.linear",     r"norm1":                           ...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `original_tokenizer`

Occurrences: 4

Context: ... = MoshiConverter(tokenizer_path).converted()     original_tokenizer = sentencepiece.SentencePieceProcessor(tokenizer_...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `out_norm`

Occurrences: 1

Context: ...MOSHI_ORIGINAL_TO_CONVERTED_KEY_MAPPING = {     r"out_norm":                                                ...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...                     r"mlp.fc2",     r"self_attn\.out_proj":                r"self_attn.o_proj.linear",     ...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `output_dir`

Occurrences: 10

Context: ...dec_model_path_or_repo,     codec_model_name,     output_dir,     safe_serialization=True,     unwanted_prefix...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `pad_id`

Occurrences: 1

Context: ...eos_id(),         pad_token_id=original_tokenizer.pad_id(),     )      feature_extractor = KyutaiSpeechToT...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...eos_token_id=original_tokenizer.eos_id(),         pad_token_id=original_tokenizer.pad_id(),     )      feature_e...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...o the left of the input",     )     args = parser.parse_args()      write_model(         args.input_path_or_re...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `permute_for_rope`

Occurrences: 5

Context: ...er_scale_2": "mlp_layer_scale", } # fmt: on   def permute_for_rope(input_tensor, n_heads, dim1, dim2):     """     W...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...rm",     r"norm2":                              r"post_attention_layernorm",     r"layer_scale_1":                          ...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `preprocessor_model_path_or_repo`

Occurrences: 2

Context: ..._repo",     )     parser.add_argument(         "--preprocessor_model_path_or_repo",         type=str,         required=True,       ...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...    state_dict[new_key.replace("in_proj_weight", "q_proj.linear.weight")] = permute_for_rope(             ...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `qkv_dim`

Occurrences: 10

Context: ...      mixed_qkv = state_dict.pop(key)             qkv_dim = mixed_qkv.size(0) // 3              query_layer...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `query_layer`

Occurrences: 4

Context: ...    qkv_dim = mixed_qkv.size(0) // 3              query_layer = mixed_qkv[:qkv_dim]             key_layer = mix...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `rvq_first`

Occurrences: 2

Context: ...,     r"convtr\.convtr": "conv",     r"quantizer\.rvq_first\.vq": "quantizer.semantic_residual_vector_quantiz...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `rvq_rest`

Occurrences: 2

Context: ...ntic_residual_vector_quantizer",     r"quantizer\.rvq_rest\.vq": "quantizer.acoustic_residual_vector_quantiz...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `safe_serialization`

Occurrences: 6

Context: ...r_repo,     codec_model_name,     output_dir,     safe_serialization=True,     unwanted_prefix="transformer.", ):     ...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `safetensors.torch`

Occurrences: 3

Context: ...rt argparse import gc import os import re  import safetensors.torch import sentencepiece import torch  from transform...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ... = True      print("Saving the model.")     model.save_pretrained(output_dir, safe_serialization=safe_serialization...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...t":                             r"mlp.fc2",     r"self_attn\.out_proj":                r"self_attn.o_proj.lin...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `self_attn_layer_scale`

Occurrences: 2

Context: ...     r"layer_scale_1":                          r"self_attn_layer_scale",     r"layer_scale_2":                          ...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `semantic_residual_vector_quantizer`

Occurrences: 2

Context: ...onv",     r"quantizer\.rvq_first\.vq": "quantizer.semantic_residual_vector_quantizer",     r"quantizer\.rvq_first": "quantizer.semanti...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `sentencepiece`

Occurrences: 2

Context: ...ort os import re  import safetensors.torch import sentencepiece import torch  from transformers import (     Kyut...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `sliding_window`

Occurrences: 3

Context: ...  config.use_cache = True     config.codec_config.sliding_window = 250      model_path = cached_file(         inpu...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `state_dict`

Occurrences: 29

Context: ...ey   def convert_kyutai_speech_to_text_state_dict(state_dict, config, unwanted_prefix="transformer."):     hid...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...argument(         "--safe_serialization", action="store_true", default=True, help="Whether or not to save usin...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `text_emb`

Occurrences: 1

Context: ... embed_tokens_weight = torch.cat([state_dict.pop("text_emb.weight"), embed_tokens_weight])     embed_tokens_...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `text_linear`

Occurrences: 1

Context: ...tion(config)      linear_weight = state_dict.pop("text_linear.weight")     model.model.load_state_dict(state_di...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `tokenizer_model_name`

Occurrences: 4

Context: ... def write_processor(     input_path_or_repo,     tokenizer_model_name,     codec_model_path_or_repo,     output_dir,   ...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `tokenizer_object`

Occurrences: 1

Context: ...     tokenizer = PreTrainedTokenizerFast(         tokenizer_object=tokenizer,         chat_template=None,         un...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `tokenizer_path`

Occurrences: 3

Context: ...seconds,     audio_silence_prefix_seconds, ):     tokenizer_path = cached_file(         input_path_or_repo,       ...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `torch`

Occurrences: 12

Context: ...import gc import os import re  import safetensors.torch import sentencepiece import torch  from transform...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...ors.torch import sentencepiece import torch  from transformers import (     KyutaiSpeechToTextConfig,     Kyutai...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `transformers.convert_slow_tokenizer`

Occurrences: 1

Context: ...extProcessor,     PreTrainedTokenizerFast, ) from transformers.convert_slow_tokenizer import MoshiConverter from transformers.utils.hub...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `transformers.utils.hub`

Occurrences: 1

Context: ...convert_slow_tokenizer import MoshiConverter from transformers.utils.hub import cached_file   # fmt: off MOSHI_ORIGINAL_TO...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `unk_token`

Occurrences: 1

Context: ...ct=tokenizer,         chat_template=None,         unk_token="<unk>",         model_input_names=["input_ids", ...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `unwanted_prefix`

Occurrences: 12

Context: ...tai_speech_to_text_state_dict(state_dict, config, unwanted_prefix="transformer."):     hidden_size = config.hidden_...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `use_cache`

Occurrences: 2

Context: ..._heads=16,         head_dim=128,     )     config.use_cache = True     config.codec_config.sliding_window = 2...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...    state_dict[new_key.replace("in_proj_weight", "v_proj.linear.weight")] = value_layer         else:     ...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `value_layer`

Occurrences: 4

Context: ...er = mixed_qkv[qkv_dim : qkv_dim * 2]             value_layer = mixed_qkv[qkv_dim * 2 :]             state_dict...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...)      config = KyutaiSpeechToTextConfig(         vocab_size=8001,         max_position_embeddings=375,       ...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `write_model`

Occurrences: 2

Context: ... state_dict.pop(key)      return state_dict   def write_model(     input_path_or_repo,     model_name,     code...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

### `write_processor`

Occurrences: 2

Context: ...)     print("Model reloaded successfully.")   def write_processor(     input_path_or_repo,     tokenizer_model_name...

[View in documentation](convert_kyutai_speech_to_text_to_hf.py_docs.md)

