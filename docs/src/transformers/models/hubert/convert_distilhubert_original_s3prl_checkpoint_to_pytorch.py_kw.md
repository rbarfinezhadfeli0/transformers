# Keywords: convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py

**File**: `src/transformers/models/hubert/convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py`
**Keywords extracted**: 98

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument("--pytorch_dump_folder_...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `HubertConfig`

Occurrences: 3

Context: ...hub import distilhubert  from transformers import HubertConfig, HubertModel, Wav2Vec2FeatureExtractor, logging  ...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `HubertModel`

Occurrences: 2

Context: ...tilhubert  from transformers import HubertConfig, HubertModel, Wav2Vec2FeatureExtractor, logging   logging.set_...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model.")     parser.add_argument("--config_path",...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `activation_dropout`

Occurrences: 2

Context: ...Config()     fs_config = model.config      config.activation_dropout = fs_config.activation_dropout     config.apply_s...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `activation_fn`

Occurrences: 1

Context: ...l_dropout = 0.0     config.hidden_act = fs_config.activation_fn     config.hidden_dropout = fs_config.dropout    ...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--pytorch_dump_folder_path", default=None, type=...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `apply_spec_augment`

Occurrences: 1

Context: ...dropout = fs_config.activation_dropout     config.apply_spec_augment = False     config.attention_dropout = fs_config....

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...License. """Convert Hubert checkpoint."""  import argparse  import torch from s3prl.hub import distilhubert ...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `attention_dropout`

Occurrences: 2

Context: ...     config.apply_spec_augment = False     config.attention_dropout = fs_config.attention_dropout     config.conv_bia...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `config_path`

Occurrences: 5

Context: ...nvert_hubert_checkpoint(pytorch_dump_folder_path, config_path=None):     """     Copy/paste/tweak model's weigh...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `conv_bias`

Occurrences: 1

Context: ..._dropout = fs_config.attention_dropout     config.conv_bias = False     conv_layers = eval(fs_config.extracto...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `conv_dim`

Occurrences: 1

Context: ..._config.extractor_conv_feature_layers)     config.conv_dim = [x[0] for x in conv_layers]     config.conv_ker...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `conv_kernel`

Occurrences: 1

Context: ...conv_dim = [x[0] for x in conv_layers]     config.conv_kernel = [x[1] for x in conv_layers]     config.conv_str...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `conv_layers`

Occurrences: 17

Context: ...dict.items():         is_used = False         if "conv_layers" in name:             load_conv_layer(           ...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `conv_pos`

Occurrences: 1

Context: ...ps     config.num_conv_pos_embeddings = fs_config.conv_pos     config.num_feat_extract_layers = len(conv_lay...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `conv_pos_groups`

Occurrences: 1

Context: ... config.num_conv_pos_embedding_groups = fs_config.conv_pos_groups     config.num_conv_pos_embeddings = fs_config.co...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `conv_stride`

Occurrences: 1

Context: ...v_kernel = [x[1] for x in conv_layers]     config.conv_stride = [x[2] for x in conv_layers]     config.feat_ext...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `convert_config`

Occurrences: 2

Context: ...e:         unused_weights.append(full_name)   def convert_config(model):     config = HubertConfig()     fs_config...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `convert_hubert_checkpoint`

Occurrences: 2

Context: ..._layers      return config   @torch.no_grad() def convert_hubert_checkpoint(pytorch_dump_folder_path, config_path=None):     ...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `distilhubert`

Occurrences: 2

Context: ...port argparse  import torch from s3prl.hub import distilhubert  from transformers import HubertConfig, HubertMod...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `do_normalize`

Occurrences: 1

Context: ...ling_rate=16000,         padding_value=0,         do_normalize=False,         return_attention_mask=False,     )...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ... = 0.0     config.num_attention_heads = fs_config.encoder_attention_heads     config.num_conv_pos_embedding_groups = fs_con...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `encoder_embed_dim`

Occurrences: 1

Context: ...config.dropout     config.hidden_size = fs_config.encoder_embed_dim     config.initializer_range = 0.02     config.in...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `encoder_ffn_embed_dim`

Occurrences: 1

Context: ...e = 0.02     config.intermediate_size = fs_config.encoder_ffn_embed_dim     config.layer_norm_eps = 1e-5     config.layer...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `encoder_layers`

Occurrences: 1

Context: ..._layers)     config.num_hidden_layers = fs_config.encoder_layers      return config   @torch.no_grad() def convert...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `extractor_conv_feature_layers`

Occurrences: 1

Context: ...onv_bias = False     conv_layers = eval(fs_config.extractor_conv_feature_layers)     config.conv_dim = [x[0] for x in conv_layers...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `extractor_mode`

Occurrences: 1

Context: ...  config.feat_extract_norm = "layer" if fs_config.extractor_mode == "layer_norm" else "group"     config.feat_proj...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `fairseq_dict`

Occurrences: 2

Context: ...seq_model, hf_model):     unused_weights = []     fairseq_dict = fairseq_model.state_dict()      feature_extract...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `fairseq_model`

Occurrences: 2

Context: ...rom {full_name}.")   def recursively_load_weights(fairseq_model, hf_model):     unused_weights = []     fairseq_d...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `feat_extract_activation`

Occurrences: 1

Context: ...v_stride = [x[2] for x in conv_layers]     config.feat_extract_activation = "gelu"     config.feat_extract_norm = "layer" i...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `feat_extract_norm`

Occurrences: 2

Context: ...  unused_weights,                 hf_model.config.feat_extract_norm == "group",             )             is_used = T...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `feat_proj_dropout`

Occurrences: 1

Context: ...   config.feat_proj_layer_norm = False     config.feat_proj_dropout = 0.0     config.final_dropout = 0.0     config.h...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `feat_proj_layer_norm`

Occurrences: 1

Context: ...ctor_mode == "layer_norm" else "group"     config.feat_proj_layer_norm = False     config.feat_proj_dropout = 0.0     co...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `feature_extractor`

Occurrences: 18

Context: ...   fairseq_dict = fairseq_model.state_dict()      feature_extractor = hf_model.feature_extractor      for name, value...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `feature_projection`

Occurrences: 1

Context: ...(__name__)  MAPPING = {     "post_extract_proj": "feature_projection.projection",     "encoder.pos_conv.0": "encoder.p...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `feature_size`

Occurrences: 1

Context: ...ure_extractor = Wav2Vec2FeatureExtractor(         feature_size=1,         sampling_rate=16000,         padding_v...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `feed_forward`

Occurrences: 2

Context: ...ayers.*.layer_norm",     "fc1": "encoder.layers.*.feed_forward.intermediate_dense",     "fc2": "encoder.layers.*...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `final_dropout`

Occurrences: 1

Context: ...lse     config.feat_proj_dropout = 0.0     config.final_dropout = 0.0     config.hidden_act = fs_config.activatio...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...encoder.layers.*.feed_forward.output_dense",     "final_layer_norm": "encoder.layers.*.final_layer_norm",     "encod...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...g_path is not None:         config = HubertConfig.from_pretrained(config_path)     else:         config = convert_c...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `fs_config`

Occurrences: 13

Context: ...rt_config(model):     config = HubertConfig()     fs_config = model.config      config.activation_dropout = f...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `full_name`

Occurrences: 14

Context: ..., }   def set_recursively(hf_pointer, key, value, full_name, weight_type):     for attribute in key.split("."...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)  MAPPING = {     "post_extract_proj": "...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `hf_model`

Occurrences: 7

Context: ....")   def recursively_load_weights(fairseq_model, hf_model):     unused_weights = []     fairseq_dict = fair...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `hf_pointer`

Occurrences: 10

Context: ...mb": "masked_spec_embed", }   def set_recursively(hf_pointer, key, value, full_name, weight_type):     for att...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `hf_shape`

Occurrences: 4

Context: ...tribute)      if weight_type is not None:         hf_shape = getattr(hf_pointer, weight_type).shape     else...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...t = 0.0     config.final_dropout = 0.0     config.hidden_act = fs_config.activation_fn     config.hidden_dropo...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `hidden_dropout`

Occurrences: 1

Context: ...g.hidden_act = fs_config.activation_fn     config.hidden_dropout = fs_config.dropout     config.hidden_size = fs_c...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...fig.hidden_dropout = fs_config.dropout     config.hidden_size = fs_config.encoder_embed_dim     config.initiali...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...den_size = fs_config.encoder_embed_dim     config.initializer_range = 0.02     config.intermediate_size = fs_config.e...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `intermediate_dense`

Occurrences: 1

Context: ..._norm",     "fc1": "encoder.layers.*.feed_forward.intermediate_dense",     "fc2": "encoder.layers.*.feed_forward.outpu...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...im     config.initializer_range = 0.02     config.intermediate_size = fs_config.encoder_ffn_embed_dim     config.laye...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `is_used`

Occurrences: 4

Context: ... for name, value in fairseq_dict.items():         is_used = False         if "conv_layers" in name:        ...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...0": "encoder.pos_conv_embed.conv",     "self_attn.k_proj": "encoder.layers.*.attention.k_proj",     "self_...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `layer_id`

Occurrences: 18

Context: ...onv_layers.")[-1]     items = name.split(".")     layer_id = int(items[0])     type_id = int(items[1])      ...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `layer_index`

Occurrences: 2

Context: ...    if "*" in mapped_key:                         layer_index = name.split(key)[0].split(".")[-2]              ...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `layer_norm`

Occurrences: 10

Context: ...j",     "self_attn_layer_norm": "encoder.layers.*.layer_norm",     "fc1": "encoder.layers.*.feed_forward.inter...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `layer_norm_eps`

Occurrences: 1

Context: ...size = fs_config.encoder_ffn_embed_dim     config.layer_norm_eps = 1e-5     config.layerdrop = 0.0     config.num_...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `load_conv_layer`

Occurrences: 2

Context: ...lse         if "conv_layers" in name:             load_conv_layer(                 name,                 value,    ...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `mapped_key`

Occurrences: 5

Context: ...is_used = True         else:             for key, mapped_key in MAPPING.items():                 if key in nam...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `mask_emb`

Occurrences: 1

Context: ... "encoder.layer_norm": "encoder.layer_norm",     "mask_emb": "masked_spec_embed", }   def set_recursively(hf...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `masked_spec_embed`

Occurrences: 1

Context: ...yer_norm": "encoder.layer_norm",     "mask_emb": "masked_spec_embed", }   def set_recursively(hf_pointer, key, value,...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...config.encoder_layers      return config   @torch.no_grad() def convert_hubert_checkpoint(pytorch_dump_fold...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ..._eps = 1e-5     config.layerdrop = 0.0     config.num_attention_heads = fs_config.encoder_attention_heads     config.nu...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `num_conv_pos_embedding_groups`

Occurrences: 1

Context: ...ds = fs_config.encoder_attention_heads     config.num_conv_pos_embedding_groups = fs_config.conv_pos_groups     config.num_conv_p...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `num_conv_pos_embeddings`

Occurrences: 1

Context: ...ing_groups = fs_config.conv_pos_groups     config.num_conv_pos_embeddings = fs_config.conv_pos     config.num_feat_extract_...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `num_feat_extract_layers`

Occurrences: 1

Context: ...nv_pos_embeddings = fs_config.conv_pos     config.num_feat_extract_layers = len(conv_layers)     config.num_hidden_layers =...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...feat_extract_layers = len(conv_layers)     config.num_hidden_layers = fs_config.encoder_layers      return config   @...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...ncoder.layers.*.attention.q_proj",     "self_attn.out_proj": "encoder.layers.*.attention.out_proj",     "sel...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `output_dense`

Occurrences: 1

Context: ...dense",     "fc2": "encoder.layers.*.feed_forward.output_dense",     "final_layer_norm": "encoder.layers.*.final...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `padding_value`

Occurrences: 1

Context: ...ture_size=1,         sampling_rate=16000,         padding_value=0,         do_normalize=False,         return_att...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...nfig.json of model to convert")     args = parser.parse_args()     convert_hubert_checkpoint(args.pytorch_dump...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `pos_conv`

Occurrences: 1

Context: ...j": "feature_projection.projection",     "encoder.pos_conv.0": "encoder.pos_conv_embed.conv",     "self_attn...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `pos_conv_embed`

Occurrences: 1

Context: ...n.projection",     "encoder.pos_conv.0": "encoder.pos_conv_embed.conv",     "self_attn.k_proj": "encoder.layers.*....

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `post_extract_proj`

Occurrences: 1

Context: ... = logging.get_logger(__name__)  MAPPING = {     "post_extract_proj": "feature_projection.projection",     "encoder.p...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 5

Context: ...   @torch.no_grad() def convert_hubert_checkpoint(pytorch_dump_folder_path, config_path=None):     """     Copy/paste/tweak ...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ncoder.layers.*.attention.v_proj",     "self_attn.q_proj": "encoder.layers.*.attention.q_proj",     "self_...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `recursively_load_weights`

Occurrences: 2

Context: ...lse ''} was initialized from {full_name}.")   def recursively_load_weights(fairseq_model, hf_model):     unused_weights = []...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ...ding_value=0,         do_normalize=False,         return_attention_mask=False,     )     hf_model = HubertModel(config)  ...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `s3prl.hub`

Occurrences: 1

Context: ...heckpoint."""  import argparse  import torch from s3prl.hub import distilhubert  from transformers import Hub...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `sampling_rate`

Occurrences: 1

Context: ...FeatureExtractor(         feature_size=1,         sampling_rate=16000,         padding_value=0,         do_normal...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...d_weights(model, hf_model)      feature_extractor.save_pretrained(pytorch_dump_folder_path)     hf_model.save_pretr...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ....pos_conv.0": "encoder.pos_conv_embed.conv",     "self_attn.k_proj": "encoder.layers.*.attention.k_proj",    ...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 1

Context: ...roj": "encoder.layers.*.attention.out_proj",     "self_attn_layer_norm": "encoder.layers.*.layer_norm",     "fc1": "enco...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `set_recursively`

Occurrences: 2

Context: ...rm",     "mask_emb": "masked_spec_embed", }   def set_recursively(hf_pointer, key, value, full_name, weight_type): ...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...odel, Wav2Vec2FeatureExtractor, logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)  MAPPING ...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...sed_weights = []     fairseq_dict = fairseq_model.state_dict()      feature_extractor = hf_model.feature_extra...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 2

Context: ...rt Hubert checkpoint."""  import argparse  import torch from s3prl.hub import distilhubert  from transfor...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...rt torch from s3prl.hub import distilhubert  from transformers import HubertConfig, HubertModel, Wav2Vec2Feature...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `type_id`

Occurrences: 4

Context: ... name.split(".")     layer_id = int(items[0])     type_id = int(items[1])      if type_id == 0:         if ...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `unused_weights`

Occurrences: 6

Context: ...sively_load_weights(fairseq_model, hf_model):     unused_weights = []     fairseq_dict = fairseq_model.state_dict(...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `use_group_norm`

Occurrences: 3

Context: ...l_name, value, feature_extractor, unused_weights, use_group_norm):     name = full_name.split("conv_layers.")[-1] ...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ncoder.layers.*.attention.k_proj",     "self_attn.v_proj": "encoder.layers.*.attention.v_proj",     "self_...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `weight_g`

Occurrences: 4

Context: ...nter.weight.data = value     elif weight_type == "weight_g":         hf_pointer.weight_g.data = value     el...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `weight_type`

Occurrences: 17

Context: ...et_recursively(hf_pointer, key, value, full_name, weight_type):     for attribute in key.split("."):         hf...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

### `weight_v`

Occurrences: 4

Context: ...er.weight_g.data = value     elif weight_type == "weight_v":         hf_pointer.weight_v.data = value     el...

[View in documentation](convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py_docs.md)

