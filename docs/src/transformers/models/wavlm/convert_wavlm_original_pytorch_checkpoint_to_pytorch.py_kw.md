# Keywords: convert_wavlm_original_pytorch_checkpoint_to_pytorch.py

**File**: `src/transformers/models/wavlm/convert_wavlm_original_pytorch_checkpoint_to_pytorch.py`
**Keywords extracted**: 75

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument("--pytorch_dump_folder_...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model.")     parser.add_argument("--checkpoint_pa...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `WavLM`

Occurrences: 4

Context: ...s and # limitations under the License. """Convert WavLM checkpoint."""  import argparse  import torch  # ...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `WavLMConfig`

Occurrences: 4

Context: ... WavLM as WavLMOrig from unilm.wavlm.WavLM import WavLMConfig as WavLMConfigOrig  from transformers import WavL...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--pytorch_dump_folder_path", default=None, type=...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ... License. """Convert WavLM checkpoint."""  import argparse  import torch  # Step 1. clone https://github.com...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `checkpoint_path`

Occurrences: 4

Context: ...)   @torch.no_grad() def convert_wavlm_checkpoint(checkpoint_path, pytorch_dump_folder_path, config_path=None):    ...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `classes`

Occurrences: 1

Context: ...h wavlm/modules.py) ./  # create simlink # import classes from unilm.wavlm.WavLM import WavLM as WavLMOrig ...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `config_path`

Occurrences: 5

Context: ...kpoint(checkpoint_path, pytorch_dump_folder_path, config_path=None):     # load the pre-trained checkpoints    ...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `conv_layers`

Occurrences: 12

Context: ...dict.items():         is_used = False         if "conv_layers" in name:             load_conv_layer(           ...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `convert_wavlm_checkpoint`

Occurrences: 2

Context: ..._weights.append(full_name)   @torch.no_grad() def convert_wavlm_checkpoint(checkpoint_path, pytorch_dump_folder_path, config...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ctc_proj`

Occurrences: 2

Context: ...al_proj": "project_hid",     "w2v_encoder.proj": "ctc_proj",     "mask_emb": "masked_spec_embed", } TOP_LEVE...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fairseq_dict`

Occurrences: 2

Context: ...seq_model, hf_model):     unused_weights = []     fairseq_dict = fairseq_model.state_dict()      feature_extract...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fairseq_model`

Occurrences: 2

Context: ...rom {full_name}.")   def recursively_load_weights(fairseq_model, hf_model):     unused_weights = []     fairseq_d...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `feat_extract_norm`

Occurrences: 1

Context: ...  unused_weights,                 hf_model.config.feat_extract_norm == "group",             )             is_used = T...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `feature_extractor`

Occurrences: 16

Context: ...   fairseq_dict = fairseq_model.state_dict()      feature_extractor = hf_model.feature_extractor      for name, value...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `feature_projection`

Occurrences: 2

Context: ...(__name__)  MAPPING = {     "post_extract_proj": "feature_projection.projection",     "encoder.pos_conv.0": "encoder.p...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `feed_forward`

Occurrences: 2

Context: ...ayers.*.layer_norm",     "fc1": "encoder.layers.*.feed_forward.intermediate_dense",     "fc2": "encoder.layers.*...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...encoder.layers.*.feed_forward.output_dense",     "final_layer_norm": "encoder.layers.*.final_layer_norm",     "encod...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `final_proj`

Occurrences: 1

Context: ....codevectors",     "project_q": "project_q",     "final_proj": "project_hid",     "w2v_encoder.proj": "ctc_pro...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...ig_path is not None:         config = WavLMConfig.from_pretrained(config_path)     else:         config = WavLMConf...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `full_name`

Occurrences: 14

Context: ..., ]   def set_recursively(hf_pointer, key, value, full_name, weight_type):     for attribute in key.split("."...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)  MAPPING = {     "post_extract_proj": "...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `grep_a`

Occurrences: 1

Context: ...ayers.*.attention.rel_attn_embed",     "self_attn.grep_a": "encoder.layers.*.attention.gru_rel_pos_const",...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `grep_linear`

Occurrences: 1

Context: ...oder.layers.*.attention.out_proj",     "self_attn.grep_linear": "encoder.layers.*.attention.gru_rel_pos_linear"...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `gru_rel_pos_const`

Occurrences: 1

Context: ...  "self_attn.grep_a": "encoder.layers.*.attention.gru_rel_pos_const",     "self_attn_layer_norm": "encoder.layers.*.l...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `gru_rel_pos_linear`

Occurrences: 1

Context: ...lf_attn.grep_linear": "encoder.layers.*.attention.gru_rel_pos_linear",     "self_attn.relative_attention_bias": "encod...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_model`

Occurrences: 4

Context: ....")   def recursively_load_weights(fairseq_model, hf_model):     unused_weights = []     fairseq_dict = fair...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_pointer`

Occurrences: 10

Context: ...ct_q",     "project_hid", ]   def set_recursively(hf_pointer, key, value, full_name, weight_type):     for att...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_shape`

Occurrences: 4

Context: ...tribute)      if weight_type is not None:         hf_shape = getattr(hf_pointer, weight_type).shape     else...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_wavlm`

Occurrences: 3

Context: ...th)     else:         config = WavLMConfig()      hf_wavlm = WavLMModel(config)      recursively_load_weight...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `intermediate_dense`

Occurrences: 1

Context: ..._norm",     "fc1": "encoder.layers.*.feed_forward.intermediate_dense",     "fc2": "encoder.layers.*.feed_forward.outpu...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `is_used`

Occurrences: 4

Context: ... for name, value in fairseq_dict.items():         is_used = False         if "conv_layers" in name:        ...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...0": "encoder.pos_conv_embed.conv",     "self_attn.k_proj": "encoder.layers.*.attention.k_proj",     "self_...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layer_id`

Occurrences: 18

Context: ...onv_layers.")[-1]     items = name.split(".")     layer_id = int(items[0])     type_id = int(items[1])      ...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layer_index`

Occurrences: 2

Context: ...    if "*" in mapped_key:                         layer_index = name.split(key)[0].split(".")[-2]              ...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layer_norm`

Occurrences: 11

Context: ...t",     "self_attn_layer_norm": "encoder.layers.*.layer_norm",     "fc1": "encoder.layers.*.feed_forward.inter...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load_conv_layer`

Occurrences: 2

Context: ...lse         if "conv_layers" in name:             load_conv_layer(                 name,                 value,    ...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...oint["cfg"])     model = WavLMOrig(cfg)     model.load_state_dict(checkpoint["model"])     model.eval()      if con...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mapped_key`

Occurrences: 5

Context: ...is_used = True         else:             for key, mapped_key in MAPPING.items():                 if key in nam...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mask_emb`

Occurrences: 1

Context: ...ct_hid",     "w2v_encoder.proj": "ctc_proj",     "mask_emb": "masked_spec_embed", } TOP_LEVEL_KEYS = [     "...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `masked_spec_embed`

Occurrences: 1

Context: ... "w2v_encoder.proj": "ctc_proj",     "mask_emb": "masked_spec_embed", } TOP_LEVEL_KEYS = [     "ctc_proj",     "quant...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...        unused_weights.append(full_name)   @torch.no_grad() def convert_wavlm_checkpoint(checkpoint_path, p...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...ncoder.layers.*.attention.q_proj",     "self_attn.out_proj": "encoder.layers.*.attention.out_proj",     "sel...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `output_dense`

Occurrences: 1

Context: ...dense",     "fc2": "encoder.layers.*.feed_forward.output_dense",     "final_layer_norm": "encoder.layers.*.final...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...nfig.json of model to convert")     args = parser.parse_args()     convert_wavlm_checkpoint(args.checkpoint_pa...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pos_conv`

Occurrences: 1

Context: ...j": "feature_projection.projection",     "encoder.pos_conv.0": "encoder.pos_conv_embed.conv",     "self_attn...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pos_conv_embed`

Occurrences: 1

Context: ...n.projection",     "encoder.pos_conv.0": "encoder.pos_conv_embed.conv",     "self_attn.k_proj": "encoder.layers.*....

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `post_extract_proj`

Occurrences: 1

Context: ... = logging.get_logger(__name__)  MAPPING = {     "post_extract_proj": "feature_projection.projection",     "encoder.p...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `project_hid`

Occurrences: 2

Context: ...     "project_q": "project_q",     "final_proj": "project_hid",     "w2v_encoder.proj": "ctc_proj",     "mask_e...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `project_q`

Occurrences: 3

Context: ...  "quantizer.vars": "quantizer.codevectors",     "project_q": "project_q",     "final_proj": "project_hid",  ...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 4

Context: ...d() def convert_wavlm_checkpoint(checkpoint_path, pytorch_dump_folder_path, config_path=None):     # load the pre-trained ch...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ncoder.layers.*.attention.v_proj",     "self_attn.q_proj": "encoder.layers.*.attention.q_proj",     "self_...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `recursively_load_weights`

Occurrences: 2

Context: ...lse ''} was initialized from {full_name}.")   def recursively_load_weights(fairseq_model, hf_model):     unused_weights = []...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `rel_attn_embed`

Occurrences: 1

Context: ...tive_attention_bias": "encoder.layers.*.attention.rel_attn_embed",     "self_attn.grep_a": "encoder.layers.*.atten...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `relative_attention_bias`

Occurrences: 2

Context: ...s.*.attention.gru_rel_pos_linear",     "self_attn.relative_attention_bias": "encoder.layers.*.attention.rel_attn_embed",   ...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...ively_load_weights(model, hf_wavlm)      hf_wavlm.save_pretrained(pytorch_dump_folder_path)   if __name__ == "__mai...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `self_attn`

Occurrences: 7

Context: ....pos_conv.0": "encoder.pos_conv_embed.conv",     "self_attn.k_proj": "encoder.layers.*.attention.k_proj",    ...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 1

Context: ...coder.layers.*.attention.gru_rel_pos_const",     "self_attn_layer_norm": "encoder.layers.*.layer_norm",     "fc1": "enco...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `set_recursively`

Occurrences: 2

Context: ...ors",     "project_q",     "project_hid", ]   def set_recursively(hf_pointer, key, value, full_name, weight_type): ...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...import WavLMConfig, WavLMModel, logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)  MAPPING ...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...sed_weights = []     fairseq_dict = fairseq_model.state_dict()      feature_extractor = hf_model.feature_extra...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 3

Context: ...ert WavLM checkpoint."""  import argparse  import torch  # Step 1. clone https://github.com/microsoft/uni...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...WavLM import WavLMConfig as WavLMConfigOrig  from transformers import WavLMConfig, WavLMModel, logging   logging...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `type_id`

Occurrences: 4

Context: ... name.split(".")     layer_id = int(items[0])     type_id = int(items[1])      if type_id == 0:         if ...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `unilm.wavlm.WavLM`

Occurrences: 2

Context: ...es.py) ./  # create simlink # import classes from unilm.wavlm.WavLM import WavLM as WavLMOrig from unilm.wavlm.WavLM ...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `unused_weights`

Occurrences: 6

Context: ...sively_load_weights(fairseq_model, hf_model):     unused_weights = []     fairseq_dict = fairseq_model.state_dict(...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `use_group_norm`

Occurrences: 3

Context: ...l_name, value, feature_extractor, unused_weights, use_group_norm):     name = full_name.split("conv_layers.")[-1] ...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ncoder.layers.*.attention.k_proj",     "self_attn.v_proj": "encoder.layers.*.attention.v_proj",     "self_...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weight_g`

Occurrences: 4

Context: ...nter.weight.data = value     elif weight_type == "weight_g":         hf_pointer.weight_g.data = value     el...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weight_proj`

Occurrences: 4

Context: ...: "feature_projection.layer_norm",     "quantizer.weight_proj": "quantizer.weight_proj",     "quantizer.vars": ...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weight_type`

Occurrences: 17

Context: ...et_recursively(hf_pointer, key, value, full_name, weight_type):     for attribute in key.split("."):         hf...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weight_v`

Occurrences: 4

Context: ...er.weight_g.data = value     elif weight_type == "weight_v":         hf_pointer.weight_v.data = value     el...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...ints     checkpoint = torch.load(checkpoint_path, weights_only=True)     cfg = WavLMConfigOrig(checkpoint["cfg"]...

[View in documentation](convert_wavlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

