# Keywords: convert_nemo_to_hf.py

**File**: `src/transformers/models/parakeet/convert_nemo_to_hf.py`
**Keywords extracted**: 139

---

## Keyword Index

### `AddedToken`

Occurrences: 5

Context: ...  import torch import yaml from tokenizers import AddedToken  from transformers import (     ParakeetCTCConfig...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument("--hf_repo_id", require...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `FileNotFoundError`

Occurrences: 2

Context: ..."model_weights" not in model_files:         raise FileNotFoundError(             f"Could not find model weights file ...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `FullLoader`

Occurrences: 1

Context: ...en(model_files["model_config"], "r"), Loader=yaml.FullLoader)      write_processor(nemo_config, model_files, o...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `NeMo`

Occurrences: 4

Context: ..._config.yaml, etc.     """     print(f"Extracting NeMo archive: {nemo_file_path}")      with tarfile.ope...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `ParakeetConverter`

Occurrences: 2

Context: ...) from transformers.convert_slow_tokenizer import ParakeetConverter from transformers.utils.hub import cached_file   ...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `ParakeetEncoder`

Occurrences: 3

Context: ... transformers import (     ParakeetCTCConfig,     ParakeetEncoder,     ParakeetEncoderConfig,     ParakeetFeatureEx...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `ParakeetEncoderConfig`

Occurrences: 2

Context: ...(     ParakeetCTCConfig,     ParakeetEncoder,     ParakeetEncoderConfig,     ParakeetFeatureExtractor,     ParakeetForCTC...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `ParakeetFeatureExtractor`

Occurrences: 2

Context: ...  ParakeetEncoder,     ParakeetEncoderConfig,     ParakeetFeatureExtractor,     ParakeetForCTC,     ParakeetProcessor,     P...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `ParakeetProcessor`

Occurrences: 2

Context: ...ParakeetFeatureExtractor,     ParakeetForCTC,     ParakeetProcessor,     ParakeetTokenizerFast, ) from transformers.c...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `ParakeetTokenizerFast`

Occurrences: 2

Context: ...r,     ParakeetForCTC,     ParakeetProcessor,     ParakeetTokenizerFast, ) from transformers.convert_slow_tokenizer impor...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...ing[key]] = value         else:             raise ValueError(f"Key {key} not found in feature_extractor_keys_m...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--hf_repo_id", required=True, help="Model repo o...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...special=True)]     )     tokenizer_converted_fast.add_special_tokens(         {             "pad_token": AddedToken("<...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `add_tokens`

Occurrences: 1

Context: ..._spaces=False,     )     tokenizer_converted_fast.add_tokens(         [AddedToken("<unk>", normalized=False, s...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `all_files`

Occurrences: 5

Context: ...      # Log all extracted files for debugging     all_files = []     for root, dirs, files in os.walk(extract...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ions and # limitations under the License.  import argparse import gc import os import re import tarfile  imp...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `att_context_size`

Occurrences: 1

Context: ...onfig."""     encoder_keys_to_ignore = [         "att_context_size",         "causal_downsampling",         "stochas...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `att_context_style`

Occurrences: 1

Context: ...pansion_factor",         "untie_biases",         "att_context_style",         "self_attention_model",         "conv_n...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `attention_bias`

Occurrences: 1

Context: ...  "xscaling": "scale_input",         "use_bias": "attention_bias",     }     converted_encoder_config = {}      fo...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...mb": "dropout_positions",         "dropout_att": "attention_dropout",         "xscaling": "scale_input",         "use...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `batch_norm`

Occurrences: 1

Context: ..._positions.",     r"encoder\.layers\.(\d+)\.conv\.batch_norm\.": r"encoder.layers.\1.conv.norm.",     r"decode...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `cached_file`

Occurrences: 2

Context: ...akeetConverter from transformers.utils.hub import cached_file   NEMO_TO_HF_WEIGHT_MAPPING = {     r"encoder\.pr...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `causal_downsampling`

Occurrences: 1

Context: ...o_ignore = [         "att_context_size",         "causal_downsampling",         "stochastic_depth_start_layer",        ...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...    tokenizer_object=tokenizer_converted,         clean_up_tokenization_spaces=False,     )     tokenizer_converted_fast.add_tok...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `conv_context_size`

Occurrences: 1

Context: ...pling",         "stochastic_depth_mode",         "conv_context_size",         "dropout_pre_encoder",         "reducti...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `conv_kernel_size`

Occurrences: 2

Context: ...ers",         "feat_in": "num_mel_bins",         "conv_kernel_size": "conv_kernel_size",         "subsampling_factor...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `conv_norm_type`

Occurrences: 1

Context: ..._style",         "self_attention_model",         "conv_norm_type",         "subsampling",         "stochastic_dept...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `convert_encoder_config`

Occurrences: 2

Context: ...     processor.push_to_hub(push_to_repo_id)   def convert_encoder_config(nemo_config):     """Convert NeMo encoder config ...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `convert_key`

Occurrences: 2

Context: ...",     r"linear_pos": r"relative_k_proj", }   def convert_key(key, mapping):     for pattern, replacement in ma...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `convert_slow_tokenizer`

Occurrences: 1

Context: ...r,     ParakeetTokenizerFast, ) from transformers.convert_slow_tokenizer import ParakeetConverter from transformers.utils....

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `converted_encoder_config`

Occurrences: 4

Context: ...,         "use_bias": "attention_bias",     }     converted_encoder_config = {}      for key, value in nemo_config["encoder"...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `converted_feature_extractor_config`

Occurrences: 3

Context: ...s",         "hop_length": "hop_length",     }     converted_feature_extractor_config = {}      for key, value in nemo_config["preproce...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `converted_key`

Occurrences: 2

Context: ...sing weight: {key}")             continue         converted_key = convert_key(key, NEMO_TO_HF_WEIGHT_MAPPING)    ...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `converted_state_dict`

Occurrences: 10

Context: ...hts"], map_location="cpu", weights_only=True)     converted_state_dict = {}     for key, value in state_dict.items():   ...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `convolution_bias`

Occurrences: 1

Context: ..._bias":                 converted_encoder_config["convolution_bias"] = value         else:             raise ValueEr...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `ctc_head`

Occurrences: 1

Context: ...  r"decoder\.decoder_layers\.0\.(weight|bias)": r"ctc_head.\1",     r"linear_([kv])": r"\1_proj",     r"line...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `d_model`

Occurrences: 1

Context: ...   ]     encoder_config_keys_mapping = {         "d_model": "hidden_size",         "n_heads": "num_attentio...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `decoder_layers`

Occurrences: 1

Context: ...: r"encoder.layers.\1.conv.norm.",     r"decoder\.decoder_layers\.0\.(weight|bias)": r"ctc_head.\1",     r"linear_...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `device_map`

Occurrences: 2

Context: ...from_pretrained(output_dir, dtype=torch.bfloat16, device_map="auto")     print("Model reloaded successfully.")...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `dropout_att`

Occurrences: 1

Context: ...     "dropout_emb": "dropout_positions",         "dropout_att": "attention_dropout",         "xscaling": "scale...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `dropout_emb`

Occurrences: 1

Context: ...beddings",         "dropout": "dropout",         "dropout_emb": "dropout_positions",         "dropout_att": "at...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `dropout_positions`

Occurrences: 1

Context: ...    "dropout": "dropout",         "dropout_emb": "dropout_positions",         "dropout_att": "attention_dropout",    ...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `dropout_pre_encoder`

Occurrences: 1

Context: ...epth_mode",         "conv_context_size",         "dropout_pre_encoder",         "reduction",         "reduction_factor"...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `encode_positions`

Occurrences: 1

Context: ...ng.linear.",     r"encoder\.pos_enc\.": r"encoder.encode_positions.",     r"encoder\.layers\.(\d+)\.conv\.batch_norm...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `encoder_config`

Occurrences: 8

Context: ...return converted_state_dict   def write_ctc_model(encoder_config, converted_state_dict, output_dir, push_to_repo_i...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `encoder_config_keys_mapping`

Occurrences: 4

Context: ..._factor",         "reduction_position",     ]     encoder_config_keys_mapping = {         "d_model": "hidden_size",         "n_...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `encoder_keys_to_ignore`

Occurrences: 2

Context: ... NeMo encoder config to HF encoder config."""     encoder_keys_to_ignore = [         "att_context_size",         "causal_d...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `encoder_state_dict`

Occurrences: 2

Context: ...encoder weights (exclude CTC head if present)     encoder_state_dict = {         k.replace("encoder.", "", 1) if k.sta...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `extract_dir`

Occurrences: 5

Context: ...y   def extract_nemo_archive(nemo_file_path: str, extract_dir: str) -> dict[str, str]:     """     Extract .nem...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `extract_nemo_archive`

Occurrences: 2

Context: ...b(pattern, replacement, key)     return key   def extract_nemo_archive(nemo_file_path: str, extract_dir: str) -> dict[st...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `feat_in`

Occurrences: 1

Context: ...        "n_layers": "num_hidden_layers",         "feat_in": "num_mel_bins",         "conv_kernel_size": "co...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `feat_out`

Occurrences: 1

Context: ...         "stochastic_depth_start_layer",         "feat_out",         "stochastic_depth_drop_prob",         "...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: ...ot found in feature_extractor_keys_mapping")      feature_extractor = ParakeetFeatureExtractor(**converted_feature_ex...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `feature_extractor_config_keys_mapping`

Occurrences: 3

Context: ...ing", "dither", "normalize", "window", "log"]     feature_extractor_config_keys_mapping = {         "sample_rate": "sampling_rate",      ...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `feature_extractor_keys_mapping`

Occurrences: 1

Context: ...        raise ValueError(f"Key {key} not found in feature_extractor_keys_mapping")      feature_extractor = ParakeetFeatureExtract...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `feature_extractor_keys_to_ignore`

Occurrences: 2

Context: ...alized=False, special=True),         }     )      feature_extractor_keys_to_ignore = ["_target_", "pad_to", "frame_splicing", "dithe...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `feature_size`

Occurrences: 1

Context: ..._fft",         "log": "log",         "features": "feature_size",         "dither": "dither",         "pad_to": "...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `ff_expansion_factor`

Occurrences: 1

Context: ...ic_depth_drop_prob",         "_target_",         "ff_expansion_factor",         "untie_biases",         "att_context_st...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `file_lower`

Occurrences: 9

Context: ... file_path = os.path.join(root, file)             file_lower = file.lower()              # Look for model weig...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `file_path`

Occurrences: 7

Context: ...ract_dir):         for file in files:             file_path = os.path.join(root, file)             all_files....

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `frame_splicing`

Occurrences: 3

Context: ...xtractor_keys_to_ignore = ["_target_", "pad_to", "frame_splicing", "dither", "normalize", "window", "log"]     fea...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `from_encoder_config`

Occurrences: 1

Context: ...ate dict."""     model_config = ParakeetCTCConfig.from_encoder_config(encoder_config)      print("Loading the checkpoin...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...eck if it's saved correctly.")     ParakeetForCTC.from_pretrained(output_dir, dtype=torch.bfloat16, device_map="aut...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `hf_repo_id`

Occurrences: 5

Context: ...ype {model_type} not supported.")   def main(     hf_repo_id,     output_dir,     model_type,     push_to_repo...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...coder_config_keys_mapping = {         "d_model": "hidden_size",         "n_heads": "num_attention_heads",      ...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `hop_length`

Occurrences: 3

Context: ...ow_size": "win_length",         "window_stride": "hop_length",         "window": "window",         "n_fft": "n...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `linear_out`

Occurrences: 1

Context: ...head.\1",     r"linear_([kv])": r"\1_proj",     r"linear_out": r"o_proj",     r"linear_q": r"q_proj",     r"po...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `linear_pos`

Occurrences: 1

Context: ..._proj",     r"pos_bias_([uv])": r"bias_\1",     r"linear_pos": r"relative_k_proj", }   def convert_key(key, ma...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `linear_q`

Occurrences: 1

Context: ...: r"\1_proj",     r"linear_out": r"o_proj",     r"linear_q": r"q_proj",     r"pos_bias_([uv])": r"bias_\1", ...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `load_and_convert_state_dict`

Occurrences: 2

Context: ...etEncoderConfig(**converted_encoder_config)   def load_and_convert_state_dict(model_files):     """Load NeMo state dict and con...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 2

Context: ...   model = ParakeetForCTC(model_config)     model.load_state_dict(converted_state_dict, strict=True, assign=True)  ...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...e_dict = torch.load(model_files["model_weights"], map_location="cpu", weights_only=True)     converted_state_dic...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...pling_conv_channels",         "pos_emb_max_len": "max_position_embeddings",         "dropout": "dropout",         "dropout_...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `model_config`

Occurrences: 12

Context: ...turns:         Dictionary with paths to model.pt, model_config.yaml, etc.     """     print(f"Extracting NeMo ar...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `model_files`

Occurrences: 21

Context: ...nd important files with more robust detection     model_files = {}     for root, dirs, files in os.walk(extract...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `model_type`

Occurrences: 8

Context: ...ly.")   def write_model(nemo_config, model_files, model_type, output_dir, push_to_repo_id=None):     """Main m...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `model_weights`

Occurrences: 4

Context: ...orch_model.bin"                 or file_lower == "model_weights.ckpt"             ):                 model_files[...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `n_fft`

Occurrences: 2

Context: ...hop_length",         "window": "window",         "n_fft": "n_fft",         "log": "log",         "feature...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `n_heads`

Occurrences: 1

Context: ...ng = {         "d_model": "hidden_size",         "n_heads": "num_attention_heads",         "n_layers": "num...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `n_layers`

Occurrences: 1

Context: ...       "n_heads": "num_attention_heads",         "n_layers": "num_hidden_layers",         "feat_in": "num_me...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `nemo_config`

Occurrences: 10

Context: ...  )      return model_files   def write_processor(nemo_config: dict, model_files, output_dir, push_to_repo_id=N...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `nemo_file_path`

Occurrences: 6

Context: ...t, key)     return key   def extract_nemo_archive(nemo_file_path: str, extract_dir: str) -> dict[str, str]:     ""...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `nemo_filename`

Occurrences: 2

Context: ...     model_type,     push_to_repo_id=None, ):     nemo_filename = f"{hf_repo_id.split('/')[-1]}.nemo"     filepat...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...    "d_model": "hidden_size",         "n_heads": "num_attention_heads",         "n_layers": "num_hidden_layers",       ...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...ads": "num_attention_heads",         "n_layers": "num_hidden_layers",         "feat_in": "num_mel_bins",         "con...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `num_mel_bins`

Occurrences: 1

Context: ...layers": "num_hidden_layers",         "feat_in": "num_mel_bins",         "conv_kernel_size": "conv_kernel_size",...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ..."linear_([kv])": r"\1_proj",     r"linear_out": r"o_proj",     r"linear_q": r"q_proj",     r"pos_bias_([uv...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `output_dir`

Occurrences: 16

Context: ...f write_processor(nemo_config: dict, model_files, output_dir, push_to_repo_id=None):     tokenizer_converted =...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `pad_to`

Occurrences: 3

Context: ... feature_extractor_keys_to_ignore = ["_target_", "pad_to", "frame_splicing", "dither", "normalize", "windo...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...d_fast.add_special_tokens(         {             "pad_token": AddedToken("<pad>", normalized=False, special=T...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `pad_value`

Occurrences: 1

Context: ...": "dither",         "pad_to": "pad_to",         "pad_value": "padding_value",         "frame_splicing": "fra...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `padding_value`

Occurrences: 1

Context: ...        "pad_to": "pad_to",         "pad_value": "padding_value",         "frame_splicing": "frame_splicing",    ...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... push the model to on the Hub")     args = parser.parse_args()     main(         args.hf_repo_id,         args...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `pos_bias_`

Occurrences: 1

Context: ...ut": r"o_proj",     r"linear_q": r"q_proj",     r"pos_bias_([uv])": r"bias_\1",     r"linear_pos": r"relative...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `pos_emb_max_len`

Occurrences: 1

Context: ..._channels": "subsampling_conv_channels",         "pos_emb_max_len": "max_position_embeddings",         "dropout": "...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `pos_enc`

Occurrences: 1

Context: ...": r"encoder.subsampling.linear.",     r"encoder\.pos_enc\.": r"encoder.encode_positions.",     r"encoder\....

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `pre_encode`

Occurrences: 2

Context: ...le   NEMO_TO_HF_WEIGHT_MAPPING = {     r"encoder\.pre_encode\.conv\.": r"encoder.subsampling.layers.",     r"e...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 3

Context: ...t_dir)      if push_to_repo_id:         processor.push_to_hub(push_to_repo_id)   def convert_encoder_config(nem...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `push_to_repo_id`

Occurrences: 17

Context: ...essor(nemo_config: dict, model_files, output_dir, push_to_repo_id=None):     tokenizer_converted = ParakeetConverte...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `pytorch_model`

Occurrences: 1

Context: ...r == "model.pt"                 or file_lower == "pytorch_model.bin"                 or file_lower == "model_weig...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...     r"linear_out": r"o_proj",     r"linear_q": r"q_proj",     r"pos_bias_([uv])": r"bias_\1",     r"linea...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `reduction_factor`

Occurrences: 1

Context: ...opout_pre_encoder",         "reduction",         "reduction_factor",         "reduction_position",     ]     encoder...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `reduction_position`

Occurrences: 1

Context: ..."reduction",         "reduction_factor",         "reduction_position",     ]     encoder_config_keys_mapping = {      ...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `relative_k_proj`

Occurrences: 1

Context: ...os_bias_([uv])": r"bias_\1",     r"linear_pos": r"relative_k_proj", }   def convert_key(key, mapping):     for patt...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `sample_rate`

Occurrences: 2

Context: ...eature_extractor_config_keys_mapping = {         "sample_rate": "sampling_rate",         "window_size": "win_le...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `sampling_rate`

Occurrences: 1

Context: ...r_config_keys_mapping = {         "sample_rate": "sampling_rate",         "window_size": "win_length",         "w...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...zer=tokenizer_converted_fast,     )     processor.save_pretrained(output_dir)      if push_to_repo_id:         proc...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `scale_input`

Occurrences: 1

Context: ...t_att": "attention_dropout",         "xscaling": "scale_input",         "use_bias": "attention_bias",     }    ...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `self_attention_model`

Occurrences: 1

Context: ...ie_biases",         "att_context_style",         "self_attention_model",         "conv_norm_type",         "subsampling"...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `state_dict`

Occurrences: 2

Context: ... state dict and convert keys to HF format."""     state_dict = torch.load(model_files["model_weights"], map_lo...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `stochastic_depth_drop_prob`

Occurrences: 1

Context: ..._depth_start_layer",         "feat_out",         "stochastic_depth_drop_prob",         "_target_",         "ff_expansion_facto...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `stochastic_depth_mode`

Occurrences: 1

Context: ..."conv_norm_type",         "subsampling",         "stochastic_depth_mode",         "conv_context_size",         "dropout_p...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `stochastic_depth_start_layer`

Occurrences: 1

Context: ...xt_size",         "causal_downsampling",         "stochastic_depth_start_layer",         "feat_out",         "stochastic_depth_d...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `subsampling_conv_channels`

Occurrences: 2

Context: ...bsampling_factor": "subsampling_factor",         "subsampling_conv_channels": "subsampling_conv_channels",         "pos_emb_m...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `subsampling_factor`

Occurrences: 2

Context: ... "conv_kernel_size": "conv_kernel_size",         "subsampling_factor": "subsampling_factor",         "subsampling_conv...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `tarfile`

Occurrences: 2

Context: ...ort argparse import gc import os import re import tarfile  import torch import yaml from tokenizers import ...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `tokenizer_converted`

Occurrences: 2

Context: ...del_files, output_dir, push_to_repo_id=None):     tokenizer_converted = ParakeetConverter(model_files["tokenizer_model_...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `tokenizer_converted_fast`

Occurrences: 4

Context: ...el_files["tokenizer_model_file"]).converted()     tokenizer_converted_fast = ParakeetTokenizerFast(         tokenizer_object...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `tokenizer_model_file`

Occurrences: 3

Context: ...efer .vocab files over others                 if "tokenizer_model_file" not in model_files or file.endswith(".model"):  ...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `tokenizer_object`

Occurrences: 1

Context: ...r_converted_fast = ParakeetTokenizerFast(         tokenizer_object=tokenizer_converted,         clean_up_tokenizatio...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `tokenizers`

Occurrences: 1

Context: ... re import tarfile  import torch import yaml from tokenizers import AddedToken  from transformers import (    ...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `torch`

Occurrences: 6

Context: ...ort gc import os import re import tarfile  import torch import yaml from tokenizers import AddedToken  fr...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...port yaml from tokenizers import AddedToken  from transformers import (     ParakeetCTCConfig,     ParakeetEncod...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `transformers.convert_slow_tokenizer`

Occurrences: 1

Context: ...akeetProcessor,     ParakeetTokenizerFast, ) from transformers.convert_slow_tokenizer import ParakeetConverter from transformers.utils....

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `transformers.utils.hub`

Occurrences: 1

Context: ...vert_slow_tokenizer import ParakeetConverter from transformers.utils.hub import cached_file   NEMO_TO_HF_WEIGHT_MAPPING = ...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `unk_token`

Occurrences: 1

Context: ...>", normalized=False, special=True),             "unk_token": AddedToken("<unk>", normalized=False, special=T...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `untie_biases`

Occurrences: 1

Context: ...target_",         "ff_expansion_factor",         "untie_biases",         "att_context_style",         "self_atte...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `use_bias`

Occurrences: 3

Context: ...out",         "xscaling": "scale_input",         "use_bias": "attention_bias",     }     converted_encoder_c...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...model_files["model_weights"], map_location="cpu", weights_only=True)     converted_state_dict = {}     for key, ...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `win_length`

Occurrences: 1

Context: ...e_rate": "sampling_rate",         "window_size": "win_length",         "window_stride": "hop_length",         ...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `window_size`

Occurrences: 2

Context: ...         "sample_rate": "sampling_rate",         "window_size": "win_length",         "window_stride": "hop_len...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `window_stride`

Occurrences: 2

Context: ...e",         "window_size": "win_length",         "window_stride": "hop_length",         "window": "window",      ...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `write_ctc_model`

Occurrences: 2

Context: ...y] = value      return converted_state_dict   def write_ctc_model(encoder_config, converted_state_dict, output_dir,...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `write_encoder_model`

Occurrences: 2

Context: ...)     print("Model reloaded successfully.")   def write_encoder_model(encoder_config, converted_state_dict, output_dir,...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `write_model`

Occurrences: 2

Context: ...)     print("Model reloaded successfully.")   def write_model(nemo_config, model_files, model_type, output_dir,...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `write_processor`

Occurrences: 2

Context: ..._files]}"         )      return model_files   def write_processor(nemo_config: dict, model_files, output_dir, push_...

[View in documentation](convert_nemo_to_hf.py_docs.md)

### `yaml`

Occurrences: 11

Context: ... os import re import tarfile  import torch import yaml from tokenizers import AddedToken  from transform...

[View in documentation](convert_nemo_to_hf.py_docs.md)

