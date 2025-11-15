# Keywords: convert_xcodec_weights_to_hf.py

**File**: `src/transformers/models/xcodec/convert_xcodec_weights_to_hf.py`
**Keywords extracted**: 98

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument("--checkpoint_path", re...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `AutoConfig`

Occurrences: 4

Context: ...torch import yaml  from transformers import (     AutoConfig,     DacFeatureExtractor,     XcodecConfig,     X...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `DacFeatureExtractor`

Occurrences: 2

Context: ...l  from transformers import (     AutoConfig,     DacFeatureExtractor,     XcodecConfig,     XcodecModel,     logging, ...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model.")     parser.add_argument(         "--push...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...bert_base_general_audio")     else:         raise ValueError(f"Unknown semantic model: {semantic_model}")     ...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `XcodecConfig`

Occurrences: 2

Context: ...rt (     AutoConfig,     DacFeatureExtractor,     XcodecConfig,     XcodecModel,     logging, )   logging.set_ve...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `XcodecModel`

Occurrences: 2

Context: ...g,     DacFeatureExtractor,     XcodecConfig,     XcodecModel,     logging, )   logging.set_verbosity_info() lo...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `_rewrite_weight_norm`

Occurrences: 3

Context: ...d.items() if not isinstance(v, io.BytesIO)}   def _rewrite_weight_norm(key: str) -> str:     if key.endswith("weight_g")...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `acoustic_decoder`

Occurrences: 1

Context: ...                    )                 new_key = f"acoustic_decoder.{_rewrite_weight_norm(mapped_subkey)}"           ...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `acoustic_encoder`

Occurrences: 1

Context: ...                   )                  new_key = f"acoustic_encoder.{_rewrite_weight_norm(mapped_subkey)}"           ...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `acoustic_model_config`

Occurrences: 4

Context: ..._config["generator"]["config"]["sample_rate"]     acoustic_model_config = {         "encoder_hidden_size": 64,         "d...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--checkpoint_path", required=True, default=None,...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `add_safe_globals`

Occurrences: 1

Context: ...ogging.get_logger(__name__)   torch.serialization.add_safe_globals([io.BytesIO])  MAPPING_ACOUSTIC_ENCODER = {     r...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `apply_weight_norm`

Occurrences: 1

Context: ...inal checkpoint has weight norm applied     model.apply_weight_norm()      logger.info("Converting model ...")      n...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...sions and # limitations under the License. import argparse import io import re  import torch import yaml  fr...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `checkpoint_path`

Occurrences: 9

Context: ...ic.py#L24 @torch.no_grad() def convert_checkpoint(checkpoint_path, config_path, pytorch_dump_folder_path=None, push...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `codebook_size`

Occurrences: 1

Context: ..._config,         sample_rate=sample_rate,         codebook_size=model_config["generator"]["config"]["bins"],     ...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `config_hubert`

Occurrences: 2

Context: ...ps://huggingface.co/ZhenYe234/xcodec/resolve/main/config_hubert.yaml -P /raid/eric/xcodec_original wget https://h...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `config_hubert_general`

Occurrences: 4

Context: ...ps://huggingface.co/ZhenYe234/xcodec/resolve/main/config_hubert_general.yaml -P /raid/eric/xcodec_original wget https://h...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `config_path`

Occurrences: 9

Context: ...no_grad() def convert_checkpoint(checkpoint_path, config_path, pytorch_dump_folder_path=None, push_to_hub=None)...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `config_wavlm`

Occurrences: 4

Context: ...ps://huggingface.co/ZhenYe234/xcodec/resolve/main/config_wavlm.yaml -P /raid/eric/xcodec_original wget https://h...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `convert_checkpoint`

Occurrences: 2

Context: .../soundstream_semantic.py#L24 @torch.no_grad() def convert_checkpoint(checkpoint_path, config_path, pytorch_dump_folder...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `convert_old_keys_to_new_keys`

Occurrences: 2

Context: ...trizations.weight.original1"     return key   def convert_old_keys_to_new_keys(original_state_dict: dict[str, torch.Tensor]) -> ...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `convert_xcodec_weights_to_hf`

Occurrences: 5

Context: ...conversion: python src/transformers/models/xcodec/convert_xcodec_weights_to_hf.py \     --checkpoint_path /raid/eric/xcodec_orig...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `converted_checkpoint`

Occurrences: 11

Context: ...r, torch.Tensor]) -> dict[str, torch.Tensor]:     converted_checkpoint: dict[str, torch.Tensor] = {}      for old_key, v...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `decoder_hidden_size`

Occurrences: 1

Context: ...g = {         "encoder_hidden_size": 64,         "decoder_hidden_size": 1024,         # NOTE: original DAC uses [2, 4, ...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `decoder_layer`

Occurrences: 4

Context: ...   elif len(path_parts) == 2:                     decoder_layer = digit_indices[0] - 1                     mapped...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `decoder_semantic`

Occurrences: 3

Context: ..._key}"] = value          elif old_key.startswith("decoder_semantic."):             semantic_key = old_key[len("decod...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `digit_indices`

Occurrences: 6

Context: ..._match.groups() if g is not None]                 digit_indices = [int(ds) for ds in digit_strings]              ...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `digit_strings`

Occurrences: 4

Context: ...ne:                     continue                  digit_strings = [g for g in pattern_match.groups() if g is not ...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `downsampling_ratios`

Occurrences: 1

Context: ...if intentional by Xcodec but we keep it)         "downsampling_ratios": ratios,         "upsampling_ratios": ratios,   ...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `encoder_hidden_size`

Occurrences: 1

Context: ...ple_rate"]     acoustic_model_config = {         "encoder_hidden_size": 64,         "decoder_hidden_size": 1024,       ...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `encoder_layer`

Occurrences: 4

Context: ...   elif len(path_parts) == 2:                     encoder_layer = digit_indices[0] - 1                     mapped...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `encoder_semantic`

Occurrences: 3

Context: ...          break          elif old_key.startswith("encoder_semantic."):             semantic_key = old_key[len("encod...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `fc_prior`

Occurrences: 2

Context: ...ld_key] = value          elif old_key.startswith("fc_prior."):             converted_checkpoint[f"fc.{old_ke...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: ...el.save_pretrained(pytorch_dump_folder_path)      feature_extractor = DacFeatureExtractor(         sampling_rate=conf...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...base":         semantic_model_config = AutoConfig.from_pretrained("facebook/hubert-base-ls960")     elif semantic_m...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...)   logging.set_verbosity_info() logger = logging.get_logger(__name__)   torch.serialization.add_safe_globals(...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `here`

Occurrences: 1

Context: ...)   """ Models checkpoints can be downloaded from here: https://github.com/zhenye234/xcodec?tab=readme-o...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...s,         "sampling_rate": sample_rate,         "hidden_size": model_config["generator"]["config"]["D"],     }...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `hop_length`

Occurrences: 2

Context: ...        sampling_rate=config.sample_rate,         hop_length=config.acoustic_model_config.hop_length,     )   ...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `hubert_base`

Occurrences: 1

Context: ...ig"]["semantic_techer"]     if semantic_model == "hubert_base":         semantic_model_config = AutoConfig.from...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `hubert_base_general`

Occurrences: 1

Context: ...oft/wavlm-base-plus")     elif semantic_model == "hubert_base_general":         semantic_model_config = AutoConfig.from...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `hubert_base_general_audio`

Occurrences: 1

Context: ...el_config = AutoConfig.from_pretrained("ZhenYe234/hubert_base_general_audio")     else:         raise ValueError(f"Unknown se...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `is_available`

Occurrences: 1

Context: ...,     )      # create model     if not torch.cuda.is_available():         raise ValueError("Run this script on a...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `layer_key`

Occurrences: 6

Context: ...   if old_key.startswith("encoder."):             layer_key = old_key[len("encoder.") :]             for patt...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ..._dict)      missing_keys, unexpected_keys = model.load_state_dict(new_state_dict, strict=True, assign=True)  # stri...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ... any BytesIO     """     shard = torch.load(path, map_location="cpu", weights_only=True)     return {k: v for k,...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `mapped_subkey`

Occurrences: 8

Context: ...     if len(path_parts) == 1:                     mapped_subkey = f"{path_parts[0]}{remainder}"                 e...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `missing_keys`

Occurrences: 3

Context: ...t = convert_old_keys_to_new_keys(state_dict)      missing_keys, unexpected_keys = model.load_state_dict(new_stat...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `model_config`

Occurrences: 7

Context: ...ile     with open(config_path, "r") as f:         model_config = yaml.safe_load(f)      # extra relevant paramet...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `new_key`

Occurrences: 8

Context: ...emainder}"                     )                  new_key = f"acoustic_encoder.{_rewrite_weight_norm(mapped...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `new_state_dict`

Occurrences: 2

Context: ...m()      logger.info("Converting model ...")      new_state_dict = convert_old_keys_to_new_keys(state_dict)      m...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `new_sub`

Occurrences: 2

Context: ...       new_key = old_key             for old_sub, new_sub in MAPPING_QUANTIZER.items():                 new...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...ob/main/models/soundstream_semantic.py#L24 @torch.no_grad() def convert_checkpoint(checkpoint_path, config_...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `old_key`

Occurrences: 19

Context: ...checkpoint: dict[str, torch.Tensor] = {}      for old_key, value in original_state_dict.items():         if...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `old_sub`

Occurrences: 2

Context: ..."):             new_key = old_key             for old_sub, new_sub in MAPPING_QUANTIZER.items():           ...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `original_state_dict`

Occurrences: 2

Context: ...    return key   def convert_old_keys_to_new_keys(original_state_dict: dict[str, torch.Tensor]) -> dict[str, torch.Tens...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...n the Hugging Face hub."     )      args = parser.parse_args()     convert_checkpoint(         args.checkpoint...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `path_parts`

Occurrences: 18

Context: ...d_key[len("encoder.") :]             for pattern, path_parts in MAPPING_ACOUSTIC_ENCODER.items():             ...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `pattern_match`

Occurrences: 8

Context: ...MAPPING_ACOUSTIC_ENCODER.items():                 pattern_match = re.match(pattern, layer_key)                 if...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 13

Context: ...path, config_path, pytorch_dump_folder_path=None, push_to_hub=None):     # load config yaml file     with open(...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 7

Context: ... convert_checkpoint(checkpoint_path, config_path, pytorch_dump_folder_path=None, push_to_hub=None):     # load config yaml f...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `remove_weight_norm`

Occurrences: 1

Context: ...f"missing keys found: {missing_keys}")      model.remove_weight_norm()     if pytorch_dump_folder_path is not None:   ...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `res_unit`

Occurrences: 8

Context: ...block\.(\d+)\.block\.(\d+)\.block\.0": ["block", "res_unit", "snake1"],     r"^block\.(\d+)\.block\.(\d+)\.b...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `safe_load`

Occurrences: 3

Context: ...tizers",     "._codebook.": ".codebook.", }   def safe_load(path: str) -> dict[str, torch.Tensor]:     """   ...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `sample_rate`

Occurrences: 6

Context: ...g["generator"]["config"]["target_bandwidths"]     sample_rate = model_config["generator"]["config"]["sample_rat...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `sampling_rate`

Occurrences: 2

Context: ...os,         "upsampling_ratios": ratios,         "sampling_rate": sample_rate,         "hidden_size": model_confi...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...torch_dump_folder_path is not None:         model.save_pretrained(pytorch_dump_folder_path)      feature_extractor ...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `semantic_key`

Occurrences: 8

Context: ..._key.startswith("encoder_semantic."):             semantic_key = old_key[len("encoder_semantic.") :]            ...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `semantic_model`

Occurrences: 6

Context: ..._key}"] = value          elif old_key.startswith("semantic_model."):             converted_checkpoint[old_key] = v...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `semantic_model_config`

Occurrences: 5

Context: ...]     if semantic_model == "hubert_base":         semantic_model_config = AutoConfig.from_pretrained("facebook/hubert-bas...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `semantic_techer`

Occurrences: 1

Context: ...ntic_model = model_config["generator"]["config"]["semantic_techer"]     if semantic_model == "hubert_base":        ...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...Config,     XcodecModel,     logging, )   logging.set_verbosity_info() logger = logging.get_logger(__name__)   torch.s...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `soundstream_semantic`

Occurrences: 1

Context: ...ps://github.com/zhenye234/xcodec/blob/main/models/soundstream_semantic.py#L24 @torch.no_grad() def convert_checkpoint(ch...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `state_dict`

Occurrences: 2

Context: ...gger.info("Loading original checkpoint ...")      state_dict = safe_load(checkpoint_path)      # the original ...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `target_bandwidths`

Occurrences: 4

Context: ...model_config["generator"]["config"]["ratios"]     target_bandwidths = model_config["generator"]["config"]["target_ban...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `torch`

Occurrences: 9

Context: ...ense. import argparse import io import re  import torch import yaml  from transformers import (     AutoC...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `torch_device`

Occurrences: 2

Context: ... weight norm layers to be correctly copied.")     torch_device = "cuda"     model = XcodecModel(config).to(torch...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...port io import re  import torch import yaml  from transformers import (     AutoConfig,     DacFeatureExtractor,...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `unexpected_keys`

Occurrences: 3

Context: ...d_keys_to_new_keys(state_dict)      missing_keys, unexpected_keys = model.load_state_dict(new_state_dict, strict=Tr...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `unit_idx`

Occurrences: 4

Context: ...         else:                     encoder_layer, unit_idx = digit_indices                     mapped_subkey...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `upsampling_ratios`

Occurrences: 2

Context: ..., 8, 8] `downsampling ratios`, namely reverse of `upsampling_ratios`         # (not sure if intentional by Xcodec but...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `wavlm_base_plus`

Occurrences: 1

Context: ...k/hubert-base-ls960")     elif semantic_model == "wavlm_base_plus":         semantic_model_config = AutoConfig.from...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `weight_g`

Occurrences: 2

Context: ...eight_norm(key: str) -> str:     if key.endswith("weight_g"):         return key[: -len("weight_g")] + "para...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `weight_v`

Occurrences: 2

Context: ...trizations.weight.original0"     if key.endswith("weight_v"):         return key[: -len("weight_v")] + "para...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...     shard = torch.load(path, map_location="cpu", weights_only=True)     return {k: v for k, v in shard.items() ...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `xcodec_hubert_general_audio`

Occurrences: 3

Context: ...o_hub hf-audio/xcodec-hubert-librispeech ```  2) `xcodec_hubert_general_audio`: ``` # Download config and checkpoint files wget...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `xcodec_hubert_general_audio_more_data`

Occurrences: 1

Context: ...sh_to_hub hf-audio/xcodec-hubert-general ```  3) `xcodec_hubert_general_audio_more_data` (more balanced dataset): ``` # Download config a...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `xcodec_hubert_librispeech`

Occurrences: 1

Context: ...4/xcodec?tab=readme-ov-file#available-models  1) `xcodec_hubert_librispeech`: ``` # Download config and checkpoint files wget...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `xcodec_original`

Occurrences: 20

Context: ...dec/resolve/main/config_hubert.yaml -P /raid/eric/xcodec_original wget https://huggingface.co/ZhenYe234/xcodec/reso...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `xcodec_speech_hubert_librispeech`

Occurrences: 2

Context: ...ps://huggingface.co/ZhenYe234/xcodec/resolve/main/xcodec_speech_hubert_librispeech.pth -P /raid/eric/xcodec_original # Run conversio...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `xcodec_speech_wavlm_mls`

Occurrences: 2

Context: ...ps://huggingface.co/ZhenYe234/xcodec/resolve/main/xcodec_speech_wavlm_mls.pth -P /raid/eric/xcodec_original # Run conversio...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `xcodec_speech_wavlm_more_data`

Occurrences: 2

Context: ...ps://huggingface.co/ZhenYe234/xcodec/resolve/main/xcodec_speech_wavlm_more_data.pth -P /raid/eric/xcodec_original # Run conversio...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `xcodec_wavlm_mls`

Occurrences: 1

Context: ... hf-audio/xcodec-hubert-general-balanced ```  4) `xcodec_wavlm_mls`: ``` # Download config and checkpoint files wget...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `xcodec_wavlm_more_data`

Occurrences: 1

Context: ... --push_to_hub hf-audio/xcodec-wavlm-mls ```  5) `xcodec_wavlm_more_data`: ``` # Download config and checkpoint files wget...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

### `yaml`

Occurrences: 14

Context: ...argparse import io import re  import torch import yaml  from transformers import (     AutoConfig,     D...

[View in documentation](convert_xcodec_weights_to_hf.py_docs.md)

