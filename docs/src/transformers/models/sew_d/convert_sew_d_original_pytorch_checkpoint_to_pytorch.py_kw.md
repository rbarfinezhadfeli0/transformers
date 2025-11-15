# Keywords: convert_sew_d_original_pytorch_checkpoint_to_pytorch.py

**File**: `src/transformers/models/sew_d/convert_sew_d_original_pytorch_checkpoint_to_pytorch.py`
**Keywords extracted**: 144

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument("--pytorch_dump_folder_...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `Dictionary`

Occurrences: 2

Context: ...ort fairseq import torch from fairseq.data import Dictionary  # Register SEW's fairseq modules from sew_asapp ...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `LayerNorm`

Occurrences: 6

Context: ....*.attention.output.dense",     "attention.output.LayerNorm": "encoder.encoder.layer.*.attention.output.Layer...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model.")     parser.add_argument("--checkpoint_pa...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `activation_dropout`

Occurrences: 2

Context: ...config.layerdrop = fs_config.layerdrop     config.activation_dropout = fs_config.activation_dropout     config.apply_s...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `activation_fn`

Occurrences: 1

Context: ...l_dropout = 0.0     config.hidden_act = fs_config.activation_fn.name     config.hidden_size = fs_config.encoder_e...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--pytorch_dump_folder_path", default=None, type=...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `apply_spec_augment`

Occurrences: 1

Context: ...dropout = fs_config.activation_dropout     config.apply_spec_augment = fs_config.mask_prob > 0 or fs_config.mask_chann...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `arg_overrides`

Occurrences: 1

Context: ...ensemble_and_task(             [checkpoint_path], arg_overrides={"data": "/".join(dict_path.split("/")[:-1])}    ...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...he License. """Convert SEW checkpoint."""  import argparse import json import os  import fairseq import torc...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `attention_dropout`

Occurrences: 2

Context: ...> 0 or fs_config.mask_channel_prob > 0     config.attention_dropout = fs_config.attention_dropout     config.feat_pro...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `bos_index`

Occurrences: 2

Context: ..._dict.indices[target_dict.pad_word] = target_dict.bos_index             config.bos_token_id = target_dict.pad...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `bos_token`

Occurrences: 1

Context: ...  pad_token=target_dict.pad_word,                 bos_token=target_dict.bos_word,                 eos_token=t...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ..._word] = target_dict.bos_index             config.bos_token_id = target_dict.pad_index             config.pad_to...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `bos_word`

Occurrences: 2

Context: ...irseq             target_dict.indices[target_dict.bos_word] = target_dict.pad_index             target_dict....

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `checkpoint_path`

Occurrences: 5

Context: ... @torch.no_grad() def convert_sew_checkpoint(     checkpoint_path, pytorch_dump_folder_path, config_path=None, dict...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `checkpoint_utils`

Occurrences: 2

Context: ...   if is_finetuned:         model, _, _ = fairseq.checkpoint_utils.load_model_ensemble_and_task(             [checkp...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `config_path`

Occurrences: 5

Context: ...t(     checkpoint_path, pytorch_dump_folder_path, config_path=None, dict_path=None, is_finetuned=True ):     ""...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `conv_bias`

Occurrences: 2

Context: ...  else:         fs_config = model.cfg      config.conv_bias = fs_config.conv_bias     conv_layers = eval(fs_c...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `conv_dim`

Occurrences: 1

Context: ... = eval(fs_config.conv_feature_layers)     config.conv_dim = [x[0] for x in conv_layers]     config.conv_ker...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `conv_feature_layers`

Occurrences: 1

Context: ...config.conv_bias     conv_layers = eval(fs_config.conv_feature_layers)     config.conv_dim = [x[0] for x in conv_layers...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `conv_kernel`

Occurrences: 1

Context: ...conv_dim = [x[0] for x in conv_layers]     config.conv_kernel = [x[1] for x in conv_layers]     config.conv_str...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `conv_layers`

Occurrences: 17

Context: ...dict.items():         is_used = False         if "conv_layers" in name:             load_conv_layer(           ...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `conv_pos`

Occurrences: 1

Context: ...ps     config.num_conv_pos_embeddings = fs_config.conv_pos     config.num_feat_extract_layers = len(conv_lay...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `conv_pos_groups`

Occurrences: 1

Context: ... config.num_conv_pos_embedding_groups = fs_config.conv_pos_groups     config.num_conv_pos_embeddings = fs_config.co...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `conv_stride`

Occurrences: 1

Context: ...v_kernel = [x[1] for x in conv_layers]     config.conv_stride = [x[2] for x in conv_layers]     config.feat_ext...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `convert_config`

Occurrences: 2

Context: ...e:         unused_weights.append(full_name)   def convert_config(model, is_finetuned):     config = SEWDConfig()  ...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `convert_sew_checkpoint`

Occurrences: 2

Context: ...enizer"      return config   @torch.no_grad() def convert_sew_checkpoint(     checkpoint_path, pytorch_dump_folder_path, c...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `dict_path`

Occurrences: 6

Context: ...path, pytorch_dump_folder_path, config_path=None, dict_path=None, is_finetuned=True ):     """     Copy/paste...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `do_lower_case`

Occurrences: 1

Context: ...        word_delimiter_token="|",                 do_lower_case=False,             )             processor = Wav2...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `do_normalize`

Occurrences: 1

Context: ...ling_rate=16000,         padding_value=0,         do_normalize=True,         return_attention_mask=return_attent...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `dropout_input`

Occurrences: 1

Context: ..._dropout     config.feat_proj_dropout = fs_config.dropout_input     config.hidden_dropout = fs_config.dropout    ...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ...erdrop     config.num_attention_heads = fs_config.encoder_attention_heads     config.num_conv_pos_embedding_groups = fs_con...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_embed_dim`

Occurrences: 1

Context: ...vation_fn.name     config.hidden_size = fs_config.encoder_embed_dim     config.initializer_range = 0.02     config.in...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_ffn_embed_dim`

Occurrences: 1

Context: ...e = 0.02     config.intermediate_size = fs_config.encoder_ffn_embed_dim     config.layer_norm_eps = 1e-5     config.layer...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_layerdrop`

Occurrences: 1

Context: ..._norm_eps = 1e-5     config.layerdrop = fs_config.encoder_layerdrop     config.num_attention_heads = fs_config.encode...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_layers`

Occurrences: 1

Context: ..._layers)     config.num_hidden_layers = fs_config.encoder_layers     config.squeeze_factor = fs_config.squeeze_fac...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `eos_index`

Occurrences: 1

Context: ...dex             config.eos_token_id = target_dict.eos_index             config.vocab_size = len(target_dict.s...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...  bos_token=target_dict.bos_word,                 eos_token=target_dict.eos_word,                 word_delimi...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...ken_id = target_dict.bos_index             config.eos_token_id = target_dict.eos_index             config.vocab_...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `eos_word`

Occurrences: 1

Context: ...t.bos_word,                 eos_token=target_dict.eos_word,                 word_delimiter_token="|",       ...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...            os.makedirs(pytorch_dump_folder_path, exist_ok=True)             with open(vocab_path, "w", enco...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `extractor_mode`

Occurrences: 1

Context: ...  config.feat_extract_norm = "layer" if fs_config.extractor_mode == "layer_norm" else "group"     config.final_dro...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fairseq`

Occurrences: 7

Context: ...""  import argparse import json import os  import fairseq import torch from fairseq.data import Dictionary ...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fairseq.data`

Occurrences: 1

Context: ... json import os  import fairseq import torch from fairseq.data import Dictionary  # Register SEW's fairseq modul...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fairseq_dict`

Occurrences: 2

Context: ...model, is_finetuned):     unused_weights = []     fairseq_dict = fairseq_model.state_dict()      feature_extract...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fairseq_model`

Occurrences: 2

Context: ...rom {full_name}.")   def recursively_load_weights(fairseq_model, hf_model, is_finetuned):     unused_weights = []...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `feat_extract_activation`

Occurrences: 1

Context: ...v_stride = [x[2] for x in conv_layers]     config.feat_extract_activation = "gelu"     config.feat_extract_norm = "layer" i...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `feat_extract_norm`

Occurrences: 3

Context: ...  unused_weights,                 hf_model.config.feat_extract_norm == "group",             )             is_used = T...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `feat_proj_dropout`

Occurrences: 1

Context: ..._dropout = fs_config.attention_dropout     config.feat_proj_dropout = fs_config.dropout_input     config.hidden_dropo...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `feature_extractor`

Occurrences: 21

Context: ...   fairseq_dict = fairseq_model.state_dict()      feature_extractor = hf_model.sew_d.feature_extractor if is_finetune...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `feature_extractor_type`

Occurrences: 1

Context: ....mask_time_prob = fs_config.mask_prob      config.feature_extractor_type = "Wav2Vec2FeatureExtractor"     config.tokenizer...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `feature_projection`

Occurrences: 1

Context: ...(__name__)  MAPPING = {     "post_extract_proj": "feature_projection",     "encoder.pos_conv.0": "encoder.pos_conv_emb...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `feature_size`

Occurrences: 1

Context: ...ure_extractor = Wav2Vec2FeatureExtractor(         feature_size=1,         sampling_rate=16000,         padding_v...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `final_dropout`

Occurrences: 3

Context: ...ctor_mode == "layer_norm" else "group"     config.final_dropout = 0.0     config.hidden_act = fs_config.activatio...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...fig_path is not None:         config = SEWDConfig.from_pretrained(config_path)     else:         config = convert_c...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fs_config`

Occurrences: 34

Context: ...onfig = SEWDConfig()     if is_finetuned:         fs_config = model.w2v_encoder.w2v_model.cfg     else:      ...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `full_name`

Occurrences: 14

Context: ..., }   def set_recursively(hf_pointer, key, value, full_name, weight_type):     for attribute in key.split("."...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...)   logging.set_verbosity_info() logger = logging.get_logger(__name__)  MAPPING = {     "post_extract_proj": "...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_model`

Occurrences: 9

Context: ....")   def recursively_load_weights(fairseq_model, hf_model, is_finetuned):     unused_weights = []     fairs...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_pointer`

Occurrences: 10

Context: ...mb": "masked_spec_embed", }   def set_recursively(hf_pointer, key, value, full_name, weight_type):     for att...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_shape`

Occurrences: 4

Context: ...tribute)      if weight_type is not None:         hf_shape = getattr(hf_pointer, weight_type).shape     else...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ..."group"     config.final_dropout = 0.0     config.hidden_act = fs_config.activation_fn.name     config.hidden_...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hidden_dropout`

Occurrences: 1

Context: ...proj_dropout = fs_config.dropout_input     config.hidden_dropout = fs_config.dropout     config.mask_feature_lengt...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...den_act = fs_config.activation_fn.name     config.hidden_size = fs_config.encoder_embed_dim     config.initiali...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...den_size = fs_config.encoder_embed_dim     config.initializer_range = 0.02     config.intermediate_size = fs_config.e...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...im     config.initializer_range = 0.02     config.intermediate_size = fs_config.encoder_ffn_embed_dim     config.laye...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `is_finetuned`

Occurrences: 13

Context: ...recursively_load_weights(fairseq_model, hf_model, is_finetuned):     unused_weights = []     fairseq_dict = fair...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `is_used`

Occurrences: 4

Context: ... for name, value in fairseq_dict.items():         is_used = False         if "conv_layers" in name:        ...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `json`

Occurrences: 4

Context: ...onvert SEW checkpoint."""  import argparse import json import os  import fairseq import torch from fairs...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `key_proj`

Occurrences: 2

Context: ...*.attention.self.query_proj",     "attention.self.key_proj": "encoder.encoder.layer.*.attention.self.key_pro...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layer_id`

Occurrences: 18

Context: ...onv_layers.")[-1]     items = name.split(".")     layer_id = int(items[0])     type_id = int(items[1])      ...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layer_index`

Occurrences: 3

Context: ...    if "*" in mapped_key:                         layer_index = name.split(key)[0].split(".")[-2]              ...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layer_norm`

Occurrences: 11

Context: ...e.0": "encoder.upsample.projection",     "encoder.layer_norm": "encoder.layer_norm",     "w2v_model.layer_norm...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layer_norm_eps`

Occurrences: 1

Context: ...size = fs_config.encoder_ffn_embed_dim     config.layer_norm_eps = 1e-5     config.layerdrop = fs_config.encoder_l...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ...yer_norm": "layer_norm",     "w2v_encoder.proj": "lm_head",     "mask_emb": "masked_spec_embed", }   def se...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load_conv_layer`

Occurrences: 2

Context: ...lse         if "conv_layers" in name:             load_conv_layer(                 name,                 value,    ...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load_model_ensemble_and_task`

Occurrences: 2

Context: ...d:         model, _, _ = fairseq.checkpoint_utils.load_model_ensemble_and_task(             [checkpoint_path], arg_overrides={"d...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mapped_key`

Occurrences: 9

Context: ...is_used = True         else:             for key, mapped_key in MAPPING.items():                 mapped_key = ...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mask_channel_length`

Occurrences: 1

Context: ...ropout     config.mask_feature_length = fs_config.mask_channel_length     config.mask_feature_prob = fs_config.mask_cha...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mask_channel_prob`

Occurrences: 2

Context: ...ec_augment = fs_config.mask_prob > 0 or fs_config.mask_channel_prob > 0     config.attention_dropout = fs_config.atte...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mask_emb`

Occurrences: 1

Context: ...er_norm",     "w2v_encoder.proj": "lm_head",     "mask_emb": "masked_spec_embed", }   def set_recursively(hf...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mask_feature_length`

Occurrences: 1

Context: ...fig.hidden_dropout = fs_config.dropout     config.mask_feature_length = fs_config.mask_channel_length     config.mask_f...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mask_feature_prob`

Occurrences: 1

Context: ...length = fs_config.mask_channel_length     config.mask_feature_prob = fs_config.mask_channel_prob     config.mask_tim...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mask_length`

Occurrences: 1

Context: ...nnel_prob     config.mask_time_length = fs_config.mask_length     config.mask_time_prob = fs_config.mask_prob  ...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mask_prob`

Occurrences: 2

Context: ...dropout     config.apply_spec_augment = fs_config.mask_prob > 0 or fs_config.mask_channel_prob > 0     config...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mask_time_length`

Occurrences: 1

Context: ...ure_prob = fs_config.mask_channel_prob     config.mask_time_length = fs_config.mask_length     config.mask_time_prob...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mask_time_prob`

Occurrences: 1

Context: ...sk_time_length = fs_config.mask_length     config.mask_time_prob = fs_config.mask_prob      config.feature_extract...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `masked_spec_embed`

Occurrences: 1

Context: ...  "w2v_encoder.proj": "lm_head",     "mask_emb": "masked_spec_embed", }   def set_recursively(hf_pointer, key, value,...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...tor     # DeBERTa-specific parameters:     config.max_position_embeddings = fs_config.max_position_embeddings     config.po...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...Wav2Vec2CTCTokenizer"      return config   @torch.no_grad() def convert_sew_checkpoint(     checkpoint_path...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `norm_rel_ebd`

Occurrences: 2

Context: ...ple(fs_config.pos_att_type.split("|"))     config.norm_rel_ebd = fs_config.norm_rel_ebd      # take care of any ...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...ayerdrop = fs_config.encoder_layerdrop     config.num_attention_heads = fs_config.encoder_attention_heads     config.nu...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_conv_pos_embedding_groups`

Occurrences: 1

Context: ...ds = fs_config.encoder_attention_heads     config.num_conv_pos_embedding_groups = fs_config.conv_pos_groups     config.num_conv_p...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_conv_pos_embeddings`

Occurrences: 1

Context: ...ing_groups = fs_config.conv_pos_groups     config.num_conv_pos_embeddings = fs_config.conv_pos     config.num_feat_extract_...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_feat_extract_layers`

Occurrences: 1

Context: ...nv_pos_embeddings = fs_config.conv_pos     config.num_feat_extract_layers = len(conv_layers)     config.num_hidden_layers =...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...feat_extract_layers = len(conv_layers)     config.num_hidden_layers = fs_config.encoder_layers     config.squeeze_fac...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pad_index`

Occurrences: 2

Context: ..._dict.indices[target_dict.bos_word] = target_dict.pad_index             target_dict.indices[target_dict.pad_w...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...  unk_token=target_dict.unk_word,                 pad_token=target_dict.pad_word,                 bos_token=t...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...ken_id = target_dict.pad_index             config.pad_token_id = target_dict.bos_index             config.eos_to...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pad_word`

Occurrences: 2

Context: ...index             target_dict.indices[target_dict.pad_word] = target_dict.bos_index             config.bos_t...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `padding_value`

Occurrences: 1

Context: ...ture_size=1,         sampling_rate=16000,         padding_value=0,         do_normalize=True,         return_atte...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... fine-tuned model or not"     )     args = parser.parse_args()     convert_sew_checkpoint(         args.checkp...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pos_att_type`

Occurrences: 2

Context: ...nput = fs_config.position_biased_input     config.pos_att_type = tuple(fs_config.pos_att_type.split("|"))     co...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pos_conv`

Occurrences: 1

Context: ...extract_proj": "feature_projection",     "encoder.pos_conv.0": "encoder.pos_conv_embed.conv",     "attention...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pos_conv_embed`

Occurrences: 1

Context: ...e_projection",     "encoder.pos_conv.0": "encoder.pos_conv_embed.conv",     "attention.self.query_proj": "encoder....

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `position_biased_input`

Occurrences: 2

Context: ...tention = fs_config.relative_attention     config.position_biased_input = fs_config.position_biased_input     config.pos_...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `position_buckets`

Occurrences: 2

Context: ...gs = fs_config.max_position_embeddings     config.position_buckets = fs_config.position_buckets     config.share_att...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `post_extract_proj`

Occurrences: 1

Context: ... = logging.get_logger(__name__)  MAPPING = {     "post_extract_proj": "feature_projection",     "encoder.pos_conv.0":...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 11

Context: ... def convert_sew_checkpoint(     checkpoint_path, pytorch_dump_folder_path, config_path=None, dict_path=None, is_finetuned=T...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `query_proj`

Occurrences: 2

Context: ...encoder.pos_conv_embed.conv",     "attention.self.query_proj": "encoder.encoder.layer.*.attention.self.query_p...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `recursively_load_weights`

Occurrences: 2

Context: ...lse ''} was initialized from {full_name}.")   def recursively_load_weights(fairseq_model, hf_model, is_finetuned):     unuse...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `rel_embeddings`

Occurrences: 2

Context: ...r.layer.*.output.LayerNorm",     "encoder.encoder.rel_embeddings": "encoder.encoder.rel_embeddings",     "encoder....

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `relative_attention`

Occurrences: 2

Context: ...hare_att_key = fs_config.share_att_key     config.relative_attention = fs_config.relative_attention     config.positio...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `return_attention_mask`

Occurrences: 3

Context: ...], is_finetuned)     model = model[0].eval()      return_attention_mask = config.feat_extract_norm == "layer"     feature...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `sampling_rate`

Occurrences: 1

Context: ...FeatureExtractor(         feature_size=1,         sampling_rate=16000,         padding_value=0,         do_normal...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...actor, tokenizer=tokenizer)             processor.save_pretrained(pytorch_dump_folder_path)          hf_model = SEW...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `set_recursively`

Occurrences: 2

Context: ...ad",     "mask_emb": "masked_spec_embed", }   def set_recursively(hf_pointer, key, value, full_name, weight_type): ...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...,     Wav2Vec2Processor,     logging, )   logging.set_verbosity_info() logger = logging.get_logger(__name__)  MAPPING ...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `sew_asapp`

Occurrences: 1

Context: ...Dictionary  # Register SEW's fairseq modules from sew_asapp import tasks  # noqa: F401  from transformers imp...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `sew_d`

Occurrences: 2

Context: ...el.state_dict()      feature_extractor = hf_model.sew_d.feature_extractor if is_finetuned else hf_model.f...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `share_att_key`

Occurrences: 2

Context: ...n_buckets = fs_config.position_buckets     config.share_att_key = fs_config.share_att_key     config.relative_att...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `squeeze_factor`

Occurrences: 2

Context: ...dden_layers = fs_config.encoder_layers     config.squeeze_factor = fs_config.squeeze_factor     # DeBERTa-specific...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...sed_weights = []     fairseq_dict = fairseq_model.state_dict()      feature_extractor = hf_model.sew_d.feature...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...r.add_argument(         "--is_finetuned", action="store_true", help="Whether the model to convert is a fine-tu...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `target_dict`

Occurrences: 16

Context: ...f is_finetuned:         if dict_path:             target_dict = Dictionary.load(dict_path)              # impor...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `tasks`

Occurrences: 1

Context: ...ister SEW's fairseq modules from sew_asapp import tasks  # noqa: F401  from transformers import (     SEW...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ...ctor_type = "Wav2Vec2FeatureExtractor"     config.tokenizer_class = "Wav2Vec2CTCTokenizer"      return config   @to...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 2

Context: ...arse import json import os  import fairseq import torch from fairseq.data import Dictionary  # Register S...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...s from sew_asapp import tasks  # noqa: F401  from transformers import (     SEWDConfig,     SEWDForCTC,     SEWD...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `type_id`

Occurrences: 4

Context: ... name.split(".")     layer_id = int(items[0])     type_id = int(items[1])      if type_id == 0:         if ...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `unk_token`

Occurrences: 1

Context: ...izer(                 vocab_path,                 unk_token=target_dict.unk_word,                 pad_token=t...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `unk_word`

Occurrences: 1

Context: ...vocab_path,                 unk_token=target_dict.unk_word,                 pad_token=target_dict.pad_word, ...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `unused_weights`

Occurrences: 6

Context: ...ights(fairseq_model, hf_model, is_finetuned):     unused_weights = []     fairseq_dict = fairseq_model.state_dict(...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `use_group_norm`

Occurrences: 3

Context: ...l_name, value, feature_extractor, unused_weights, use_group_norm):     name = full_name.split("conv_layers.")[-1] ...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `value_proj`

Occurrences: 2

Context: ...r.*.attention.self.key_proj",     "attention.self.value_proj": "encoder.encoder.layer.*.attention.self.value_p...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `vocab_handle`

Occurrences: 2

Context: ...  with open(vocab_path, "w", encoding="utf-8") as vocab_handle:                 json.dump(target_dict.indices, v...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `vocab_path`

Occurrences: 3

Context: ...vocab_size = len(target_dict.symbols)             vocab_path = os.path.join(pytorch_dump_folder_path, "vocab.j...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...ken_id = target_dict.eos_index             config.vocab_size = len(target_dict.symbols)             vocab_path...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weight_g`

Occurrences: 4

Context: ...nter.weight.data = value     elif weight_type == "weight_g":         hf_pointer.weight_g.data = value     el...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weight_type`

Occurrences: 17

Context: ...et_recursively(hf_pointer, key, value, full_name, weight_type):     for attribute in key.split("."):         hf...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weight_v`

Occurrences: 4

Context: ...er.weight_g.data = value     elif weight_type == "weight_v":         hf_pointer.weight_v.data = value     el...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `word_delimiter_token`

Occurrences: 1

Context: ...  eos_token=target_dict.eos_word,                 word_delimiter_token="|",                 do_lower_case=False,        ...

[View in documentation](convert_sew_d_original_pytorch_checkpoint_to_pytorch.py_docs.md)

