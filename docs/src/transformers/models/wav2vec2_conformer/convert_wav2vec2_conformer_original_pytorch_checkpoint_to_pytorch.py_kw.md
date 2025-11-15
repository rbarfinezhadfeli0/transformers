# Keywords: convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py

**File**: `src/transformers/models/wav2vec2_conformer/convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py`
**Keywords extracted**: 119

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument("--pytorch_dump_folder_...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `Dictionary`

Occurrences: 2

Context: ...ort fairseq import torch from fairseq.data import Dictionary  from transformers import (     Wav2Vec2Conformer...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model.")     parser.add_argument("--checkpoint_pa...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...pe      if hf_shape != value.shape:         raise ValueError(             f"Shape of hf {key + '.' + weight_ty...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--pytorch_dump_folder_path", default=None, type=...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `arg_overrides`

Occurrences: 1

Context: ...ensemble_and_task(             [checkpoint_path], arg_overrides={"data": "/".join(dict_path.split("/")[:-1])}    ...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 3

Context: ..."Convert Wav2Vec2Conformer checkpoint."""  import argparse import json import os  import fairseq import torc...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `audio_pretraining`

Occurrences: 1

Context: ...else:         task_arg = argparse.Namespace(task="audio_pretraining")         task = fairseq.tasks.setup_task(task_ar...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `batch_norm`

Occurrences: 2

Context: ...s.*.conv_module.depthwise_conv",     "conv_module.batch_norm": "encoder.layers.*.conv_module.batch_norm",     ...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `bos_index`

Occurrences: 1

Context: ...dex             config.pad_token_id = target_dict.bos_index             config.eos_token_id = target_dict.eos...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `bos_token`

Occurrences: 1

Context: ...  pad_token=target_dict.pad_word,                 bos_token=target_dict.bos_word,                 eos_token=t...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ...       # not <s> as in fairseq             config.bos_token_id = target_dict.pad_index             config.pad_to...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `bos_word`

Occurrences: 1

Context: ...t.pad_word,                 bos_token=target_dict.bos_word,                 eos_token=target_dict.eos_word, ...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `checkpoint_path`

Occurrences: 6

Context: ...() def convert_wav2vec2_conformer_checkpoint(     checkpoint_path, pytorch_dump_folder_path, config_path=None, dict...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `checkpoint_utils`

Occurrences: 2

Context: ...   if is_finetuned:         model, _, _ = fairseq.checkpoint_utils.load_model_ensemble_and_task(             [checkp...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `config_path`

Occurrences: 5

Context: ...t(     checkpoint_path, pytorch_dump_folder_path, config_path=None, dict_path=None, is_finetuned=True ):     ""...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `conv_layers`

Occurrences: 14

Context: ...dict.items():         is_used = False         if "conv_layers" in name:             load_conv_layer(           ...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `conv_module`

Occurrences: 10

Context: ...m": "encoder.layers.*.self_attn_layer_norm",     "conv_module.pointwise_conv1": "encoder.layers.*.conv_module.p...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `convert_wav2vec2_conformer_checkpoint`

Occurrences: 2

Context: ..._weights.append(full_name)   @torch.no_grad() def convert_wav2vec2_conformer_checkpoint(     checkpoint_path, pytorch_dump_folder_path, c...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `depthwise_conv`

Occurrences: 2

Context: ....*.conv_module.pointwise_conv2",     "conv_module.depthwise_conv": "encoder.layers.*.conv_module.depthwise_conv", ...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `dict_path`

Occurrences: 6

Context: ...path, pytorch_dump_folder_path, config_path=None, dict_path=None, is_finetuned=True ):     """     Copy/paste...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `do_lower_case`

Occurrences: 1

Context: ...        word_delimiter_token="|",                 do_lower_case=False,             )             return_attention...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `do_normalize`

Occurrences: 1

Context: ...                 padding_value=0,                 do_normalize=True,                 return_attention_mask=retur...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `embed_positions`

Occurrences: 1

Context: ...linear_pos",     "self_attn.rotary_emb": "encoder.embed_positions",     "self_attn_layer_norm": "encoder.layers.*.s...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `eos_index`

Occurrences: 1

Context: ...dex             config.eos_token_id = target_dict.eos_index             config.vocab_size = len(target_dict.s...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...  bos_token=target_dict.bos_word,                 eos_token=target_dict.eos_word,                 word_delimi...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...ken_id = target_dict.bos_index             config.eos_token_id = target_dict.eos_index             config.vocab_...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `eos_word`

Occurrences: 1

Context: ...t.bos_word,                 eos_token=target_dict.eos_word,                 word_delimiter_token="|",       ...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...            os.makedirs(pytorch_dump_folder_path, exist_ok=True)             vocab_dict = target_dict.indice...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fairseq`

Occurrences: 8

Context: ...""  import argparse import json import os  import fairseq import torch from fairseq.data import Dictionary ...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fairseq.data`

Occurrences: 1

Context: ... json import os  import fairseq import torch from fairseq.data import Dictionary  from transformers import (    ...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fairseq_dict`

Occurrences: 2

Context: ..._model, is_headless):     unused_weights = []     fairseq_dict = fairseq_model.state_dict()      feature_extract...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fairseq_model`

Occurrences: 2

Context: ...rom {full_name}.")   def recursively_load_weights(fairseq_model, hf_model, is_headless):     unused_weights = [] ...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `feat_extract_norm`

Occurrences: 2

Context: ...  unused_weights,                 hf_model.config.feat_extract_norm == "group",             )             is_used = T...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `feature_extractor`

Occurrences: 19

Context: ...   fairseq_dict = fairseq_model.state_dict()      feature_extractor = hf_model.wav2vec2_conformer.feature_extractor  ...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `feature_projection`

Occurrences: 2

Context: ...(__name__)  MAPPING = {     "post_extract_proj": "feature_projection.projection",     "encoder.pos_conv.0": "encoder.p...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `feature_size`

Occurrences: 1

Context: ...actor = Wav2Vec2FeatureExtractor(                 feature_size=1,                 sampling_rate=16000,          ...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...r_norm": "encoder.layers.*.ffn2_layer_norm",     "final_layer_norm": "encoder.layers.*.final_layer_norm",     "encod...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `final_proj`

Occurrences: 1

Context: ....codevectors",     "project_q": "project_q",     "final_proj": "project_hid",     "w2v_encoder.proj": "lm_head...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...ot None:         config = Wav2Vec2ConformerConfig.from_pretrained(config_path, hidden_act="swish")     else:       ...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `full_name`

Occurrences: 14

Context: ..., ]   def set_recursively(hf_pointer, key, value, full_name, weight_type):     for attribute in key.split("."...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...)   logging.set_verbosity_info() logger = logging.get_logger(__name__)  MAPPING = {     "post_extract_proj": "...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_model`

Occurrences: 4

Context: ....")   def recursively_load_weights(fairseq_model, hf_model, is_headless):     unused_weights = []     fairse...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_pointer`

Occurrences: 14

Context: ...ct_q",     "project_hid", ]   def set_recursively(hf_pointer, key, value, full_name, weight_type):     for att...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_shape`

Occurrences: 4

Context: ...tribute)      if weight_type is not None:         hf_shape = getattr(hf_pointer, weight_type).shape     else...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...2Vec2ConformerConfig.from_pretrained(config_path, hidden_act="swish")     else:         config = Wav2Vec2Confo...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `intermediate_dense`

Occurrences: 2

Context: ...yer_norm",     "ffn1.w_1": "encoder.layers.*.ffn1.intermediate_dense",     "ffn1.w_2": "encoder.layers.*.ffn1.output_d...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `inv_freq`

Occurrences: 4

Context: ...hes_tracked.data = value     elif weight_type == "inv_freq":         hf_pointer.inv_freq.data = value     el...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `is_finetuned`

Occurrences: 4

Context: ...mp_folder_path, config_path=None, dict_path=None, is_finetuned=True ):     """     Copy/paste/tweak model's weig...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `is_headless`

Occurrences: 1

Context: ...recursively_load_weights(fairseq_model, hf_model, is_headless):     unused_weights = []     fairseq_dict = fair...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `is_used`

Occurrences: 4

Context: ... for name, value in fairseq_dict.items():         is_used = False         if "conv_layers" in name:        ...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `json`

Occurrences: 4

Context: ...2Conformer checkpoint."""  import argparse import json import os  import fairseq import torch from fairs...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layer_id`

Occurrences: 18

Context: ...onv_layers.")[-1]     items = name.split(".")     layer_id = int(items[0])     type_id = int(items[1])      ...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layer_index`

Occurrences: 2

Context: ...    if "*" in mapped_key:                         layer_index = name.split(key)[0].split(".")[-2]              ...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layer_norm`

Occurrences: 14

Context: ...ayers.*.conv_module.batch_norm",     "conv_module.layer_norm": "encoder.layers.*.conv_module.layer_norm",     ...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `linear_k`

Occurrences: 2

Context: ...0": "encoder.pos_conv_embed.conv",     "self_attn.linear_k": "encoder.layers.*.self_attn.linear_k",     "sel...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `linear_out`

Occurrences: 2

Context: ...er.layers.*.self_attn.pos_bias_v",     "self_attn.linear_out": "encoder.layers.*.self_attn.linear_out",     "s...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `linear_pos`

Occurrences: 2

Context: ...er.layers.*.self_attn.linear_out",     "self_attn.linear_pos": "encoder.layers.*.self_attn.linear_pos",     "s...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `linear_q`

Occurrences: 2

Context: ...oder.layers.*.self_attn.linear_v",     "self_attn.linear_q": "encoder.layers.*.self_attn.linear_q",     "sel...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `linear_v`

Occurrences: 2

Context: ...oder.layers.*.self_attn.linear_k",     "self_attn.linear_v": "encoder.layers.*.self_attn.linear_v",     "sel...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ...al_proj": "project_hid",     "w2v_encoder.proj": "lm_head",     "mask_emb": "masked_spec_embed", } TOP_LEVE...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load_conv_layer`

Occurrences: 3

Context: ...lse         if "conv_layers" in name:             load_conv_layer(                 name,                 value,    ...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load_model_ensemble_and_task`

Occurrences: 2

Context: ...d:         model, _, _ = fairseq.checkpoint_utils.load_model_ensemble_and_task(             [checkpoint_path], arg_overrides={"d...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mapped_key`

Occurrences: 9

Context: ...is_used = True         else:             for key, mapped_key in MAPPING.items():                 mapped_key = ...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mask_emb`

Occurrences: 1

Context: ...ect_hid",     "w2v_encoder.proj": "lm_head",     "mask_emb": "masked_spec_embed", } TOP_LEVEL_KEYS = [     "...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `masked_spec_embed`

Occurrences: 1

Context: ...  "w2v_encoder.proj": "lm_head",     "mask_emb": "masked_spec_embed", } TOP_LEVEL_KEYS = [     "lm_head",     "quanti...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...        unused_weights.append(full_name)   @torch.no_grad() def convert_wav2vec2_conformer_checkpoint(     ...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `not_finetuned`

Occurrences: 2

Context: ... to convert")     parser.add_argument(         "--not_finetuned", action="store_true", help="Whether the model to...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_batches_tracked`

Occurrences: 4

Context: ...running_var.data = value     elif weight_type == "num_batches_tracked":         hf_pointer.num_batches_tracked.data = v...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `output_dense`

Occurrences: 2

Context: ...te_dense",     "ffn1.w_2": "encoder.layers.*.ffn1.output_dense",     "ffn1.layer_norm": "encoder.layers.*.ffn1_l...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pad_index`

Occurrences: 1

Context: ...seq             config.bos_token_id = target_dict.pad_index             config.pad_token_id = target_dict.bos...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...  unk_token=target_dict.unk_word,                 pad_token=target_dict.pad_word,                 bos_token=t...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...ken_id = target_dict.pad_index             config.pad_token_id = target_dict.bos_index             config.eos_to...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pad_word`

Occurrences: 1

Context: ...t.unk_word,                 pad_token=target_dict.pad_word,                 bos_token=target_dict.bos_word, ...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `padding_value`

Occurrences: 1

Context: ...             sampling_rate=16000,                 padding_value=0,                 do_normalize=True,            ...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... fine-tuned model or not"     )     args = parser.parse_args()     convert_wav2vec2_conformer_checkpoint(     ...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pos_bias_u`

Occurrences: 3

Context: ...oder.layers.*.self_attn.linear_q",     "self_attn.pos_bias_u": "encoder.layers.*.self_attn.pos_bias_u",     "s...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pos_bias_v`

Occurrences: 3

Context: ...er.layers.*.self_attn.pos_bias_u",     "self_attn.pos_bias_v": "encoder.layers.*.self_attn.pos_bias_v",     "s...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pos_conv`

Occurrences: 1

Context: ...j": "feature_projection.projection",     "encoder.pos_conv.0": "encoder.pos_conv_embed.conv",     "self_attn...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pos_conv_embed`

Occurrences: 1

Context: ...n.projection",     "encoder.pos_conv.0": "encoder.pos_conv_embed.conv",     "self_attn.linear_k": "encoder.layers....

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `position_embeddings_type`

Occurrences: 1

Context: ...     if "rope" in checkpoint_path:         config.position_embeddings_type = "rotary"      if is_finetuned:         if dict_...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `post_extract_proj`

Occurrences: 1

Context: ... = logging.get_logger(__name__)  MAPPING = {     "post_extract_proj": "feature_projection.projection",     "encoder.p...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `project_hid`

Occurrences: 2

Context: ...     "project_q": "project_q",     "final_proj": "project_hid",     "w2v_encoder.proj": "lm_head",     "mask_em...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `project_q`

Occurrences: 3

Context: ...  "quantizer.vars": "quantizer.codevectors",     "project_q": "project_q",     "final_proj": "project_hid",  ...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 10

Context: ...v2vec2_conformer_checkpoint(     checkpoint_path, pytorch_dump_folder_path, config_path=None, dict_path=None, is_finetuned=T...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `recursively_load_weights`

Occurrences: 2

Context: ...lse ''} was initialized from {full_name}.")   def recursively_load_weights(fairseq_model, hf_model, is_headless):     unused...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `return_attention_mask`

Occurrences: 3

Context: ...   do_lower_case=False,             )             return_attention_mask = config.feat_extract_norm == "layer"            ...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `rotary_emb`

Occurrences: 1

Context: ...er.layers.*.self_attn.linear_pos",     "self_attn.rotary_emb": "encoder.embed_positions",     "self_attn_layer...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `running_mean`

Occurrences: 4

Context: ...ointer.bias.data = value     elif weight_type == "running_mean":         hf_pointer.running_mean.data = value   ...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `running_var`

Occurrences: 4

Context: ...unning_mean.data = value     elif weight_type == "running_var":         hf_pointer.running_var.data = value    ...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `sampling_rate`

Occurrences: 1

Context: ...(                 feature_size=1,                 sampling_rate=16000,                 padding_value=0,          ...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...actor, tokenizer=tokenizer)             processor.save_pretrained(pytorch_dump_folder_path)          hf_wav2vec = W...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `self_attn`

Occurrences: 15

Context: ....pos_conv.0": "encoder.pos_conv_embed.conv",     "self_attn.linear_k": "encoder.layers.*.self_attn.linear_k",...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 2

Context: ...attn.rotary_emb": "encoder.embed_positions",     "self_attn_layer_norm": "encoder.layers.*.self_attn_layer_norm",     "c...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `set_recursively`

Occurrences: 2

Context: ...ors",     "project_q",     "project_hid", ]   def set_recursively(hf_pointer, key, value, full_name, weight_type): ...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...,     Wav2Vec2Processor,     logging, )   logging.set_verbosity_info() logger = logging.get_logger(__name__)  MAPPING ...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `setup_task`

Occurrences: 1

Context: ..."audio_pretraining")         task = fairseq.tasks.setup_task(task_arg)          model, _, _ = fairseq.checkpoi...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...sed_weights = []     fairseq_dict = fairseq_model.state_dict()      feature_extractor = hf_model.wav2vec2_conf...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 1

Context: ....add_argument(         "--not_finetuned", action="store_true", help="Whether the model to convert is a fine-tu...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `target_dict`

Occurrences: 10

Context: ...f is_finetuned:         if dict_path:             target_dict = Dictionary.load(dict_path)              # impor...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `task_arg`

Occurrences: 2

Context: ...ath.split("/")[:-1])}         )     else:         task_arg = argparse.Namespace(task="audio_pretraining")   ...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 2

Context: ...arse import json import os  import fairseq import torch from fairseq.data import Dictionary  from transfo...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...t torch from fairseq.data import Dictionary  from transformers import (     Wav2Vec2ConformerConfig,     Wav2Vec...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers.models.wav2vec2.convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.load_conv_layer`

Occurrences: 1

Context: ...nused weights: {unused_weights}")   # Copied from transformers.models.wav2vec2.convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.load_conv_layer def load_conv_layer(full_name, value, feature_ext...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `type_id`

Occurrences: 4

Context: ... name.split(".")     layer_id = int(items[0])     type_id = int(items[1])      if type_id == 0:         if ...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `unk_token`

Occurrences: 1

Context: ...izer(                 vocab_path,                 unk_token=target_dict.unk_word,                 pad_token=t...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `unk_word`

Occurrences: 1

Context: ...vocab_path,                 unk_token=target_dict.unk_word,                 pad_token=target_dict.pad_word, ...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `unused_weights`

Occurrences: 6

Context: ...eights(fairseq_model, hf_model, is_headless):     unused_weights = []     fairseq_dict = fairseq_model.state_dict(...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `use_group_norm`

Occurrences: 3

Context: ...l_name, value, feature_extractor, unused_weights, use_group_norm):     name = full_name.split("conv_layers.")[-1] ...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `vocab_dict`

Occurrences: 4

Context: ...orch_dump_folder_path, exist_ok=True)             vocab_dict = target_dict.indices              # fairseq has ...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `vocab_handle`

Occurrences: 2

Context: ...  with open(vocab_path, "w", encoding="utf-8") as vocab_handle:                 json.dump(vocab_dict, vocab_hand...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `vocab_path`

Occurrences: 3

Context: ...vocab_size = len(target_dict.symbols)             vocab_path = os.path.join(pytorch_dump_folder_path, "vocab.j...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...ken_id = target_dict.eos_index             config.vocab_size = len(target_dict.symbols)             vocab_path...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weight_g`

Occurrences: 4

Context: ...nter.weight.data = value     elif weight_type == "weight_g":         hf_pointer.weight_g.data = value     el...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weight_proj`

Occurrences: 4

Context: ...: "feature_projection.layer_norm",     "quantizer.weight_proj": "quantizer.weight_proj",     "quantizer.vars": ...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weight_type`

Occurrences: 27

Context: ...et_recursively(hf_pointer, key, value, full_name, weight_type):     for attribute in key.split("."):         hf...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weight_v`

Occurrences: 4

Context: ...er.weight_g.data = value     elif weight_type == "weight_v":         hf_pointer.weight_v.data = value     el...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `word_delimiter_token`

Occurrences: 1

Context: ...  eos_token=target_dict.eos_word,                 word_delimiter_token="|",                 do_lower_case=False,        ...

[View in documentation](convert_wav2vec2_conformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

