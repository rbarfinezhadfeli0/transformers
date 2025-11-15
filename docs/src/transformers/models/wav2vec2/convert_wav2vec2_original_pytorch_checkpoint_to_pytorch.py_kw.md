# Keywords: convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py

**File**: `src/transformers/models/wav2vec2/convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py`
**Keywords extracted**: 121

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument("--pytorch_dump_folder_...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `Dictionary`

Occurrences: 2

Context: ...ort fairseq import torch from fairseq.data import Dictionary  from transformers import (     Wav2Vec2Config,  ...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model.")     parser.add_argument("--checkpoint_pa...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...pe      if hf_shape != value.shape:         raise ValueError(             f"Shape of hf {key + '.' + weight_ty...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `Wav2Vec2ForSequenceClassification`

Occurrences: 2

Context: ...sformers.models.wav2vec2.modeling_wav2vec2 import Wav2Vec2ForSequenceClassification   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `adapter_layer`

Occurrences: 2

Context: ... "encoder.layer_norm": "encoder.layer_norm",     "adapter_layer": "encoder.layers.*.adapter_layer",     "w2v_mode...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 6

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--pytorch_dump_folder_path", default=None, type=...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `arg_overrides`

Occurrences: 1

Context: ...ensemble_and_task(             [checkpoint_path], arg_overrides={"data": "/".join(dict_path.split("/")[:-1])}    ...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 3

Context: ...cense. """Convert Wav2Vec2 checkpoint."""  import argparse import json import os  import fairseq import torc...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `audio_pretraining`

Occurrences: 1

Context: ...else:         task_arg = argparse.Namespace(task="audio_pretraining")         task = fairseq.tasks.setup_task(task_ar...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `bos_index`

Occurrences: 1

Context: ...dex             config.pad_token_id = target_dict.bos_index             config.eos_token_id = target_dict.eos...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `bos_token`

Occurrences: 1

Context: ...  pad_token=target_dict.pad_word,                 bos_token=target_dict.bos_word,                 eos_token=t...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ...       # not <s> as in fairseq             config.bos_token_id = target_dict.pad_index             config.pad_to...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `bos_word`

Occurrences: 1

Context: ...t.pad_word,                 bos_token=target_dict.bos_word,                 eos_token=target_dict.eos_word, ...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `checkpoint_path`

Occurrences: 5

Context: ...ch.no_grad() def convert_wav2vec2_checkpoint(     checkpoint_path, pytorch_dump_folder_path, config_path=None, dict...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `checkpoint_utils`

Occurrences: 2

Context: ...ed or is_seq_class:         model, _, _ = fairseq.checkpoint_utils.load_model_ensemble_and_task(             [checkp...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `config_path`

Occurrences: 5

Context: ...t(     checkpoint_path, pytorch_dump_folder_path, config_path=None, dict_path=None, is_finetuned=True, is_seq_c...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `conv_layers`

Occurrences: 14

Context: ...dict.items():         is_used = False         if "conv_layers" in name:             load_conv_layer(           ...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `convert_wav2vec2_checkpoint`

Occurrences: 2

Context: ..._weights.append(full_name)   @torch.no_grad() def convert_wav2vec2_checkpoint(     checkpoint_path, pytorch_dump_folder_path, c...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `dict_path`

Occurrences: 7

Context: ...path, pytorch_dump_folder_path, config_path=None, dict_path=None, is_finetuned=True, is_seq_class=False ):   ...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `do_lower_case`

Occurrences: 1

Context: ...        word_delimiter_token="|",                 do_lower_case=False,             )             return_attention...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `do_normalize`

Occurrences: 2

Context: ...e=16000,             padding_value=0,             do_normalize=True,             return_attention_mask=True,    ...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `eos_index`

Occurrences: 1

Context: ...dex             config.eos_token_id = target_dict.eos_index             config.vocab_size = len(target_dict.s...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...  bos_token=target_dict.bos_word,                 eos_token=target_dict.eos_word,                 word_delimi...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...ken_id = target_dict.bos_index             config.eos_token_id = target_dict.eos_index             config.vocab_...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `eos_word`

Occurrences: 1

Context: ...t.bos_word,                 eos_token=target_dict.eos_word,                 word_delimiter_token="|",       ...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...            os.makedirs(pytorch_dump_folder_path, exist_ok=True)             vocab_dict = target_dict.indice...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fairseq`

Occurrences: 9

Context: ...""  import argparse import json import os  import fairseq import torch from fairseq.data import Dictionary ...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fairseq.data`

Occurrences: 1

Context: ... json import os  import fairseq import torch from fairseq.data import Dictionary  from transformers import (    ...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fairseq_dict`

Occurrences: 2

Context: ..._model, is_headless):     unused_weights = []     fairseq_dict = fairseq_model.state_dict()      feature_extract...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fairseq_model`

Occurrences: 2

Context: ...    return is_used   def recursively_load_weights(fairseq_model, hf_model, is_headless):     unused_weights = [] ...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `feat_extract_norm`

Occurrences: 2

Context: ...  unused_weights,                 hf_model.config.feat_extract_norm == "group",             )             is_used = T...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `feature_extractor`

Occurrences: 21

Context: ...   fairseq_dict = fairseq_model.state_dict()      feature_extractor = hf_model.wav2vec2.feature_extractor      for na...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `feature_projection`

Occurrences: 2

Context: ...(__name__)  MAPPING = {     "post_extract_proj": "feature_projection.projection",     "encoder.pos_conv.0": "encoder.p...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `feature_size`

Occurrences: 2

Context: ...extractor = Wav2Vec2FeatureExtractor(             feature_size=1,             sampling_rate=16000,             p...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `feed_forward`

Occurrences: 2

Context: ...ayers.*.layer_norm",     "fc1": "encoder.layers.*.feed_forward.intermediate_dense",     "fc2": "encoder.layers.*...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...encoder.layers.*.feed_forward.output_dense",     "final_layer_norm": "encoder.layers.*.final_layer_norm",     "encod...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `final_proj`

Occurrences: 1

Context: ....codevectors",     "project_q": "project_q",     "final_proj": "project_hid",     "w2v_encoder.proj": "lm_head...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...path is not None:         config = Wav2Vec2Config.from_pretrained(config_path)     else:         config = Wav2Vec2C...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `full_key`

Occurrences: 5

Context: ...e is not None and weight_type != "param":         full_key = ".".join([key, weight_type])     elif weight_ty...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `full_name`

Occurrences: 19

Context: ...  return result   def set_recursively(key, value, full_name, weight_type, hf_pointer):     for attribute in k...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...n   logging.set_verbosity_info() logger = logging.get_logger(__name__)  MAPPING = {     "post_extract_proj": "...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_dict`

Occurrences: 5

Context: ...f rename_dict(key, value, full_name, weight_type, hf_dict):     hf_param_name = None     for param_key in P...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_model`

Occurrences: 6

Context: ...m.bias", }   def load_wav2vec2_layer(name, value, hf_model=None, hf_dict=None):     is_used = False     for ...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_param_name`

Occurrences: 7

Context: ... hf_pointer = getattr(hf_pointer, attribute)      hf_param_name = None     for param_key in PARAM_MAPPING:       ...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_pointer`

Occurrences: 22

Context: ...t_recursively(key, value, full_name, weight_type, hf_pointer):     for attribute in key.split("."):         hf...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_shape`

Occurrences: 7

Context: ... not hasattr(hf_pointer, "weight_g"):             hf_shape = hf_pointer.parametrizations.weight.original0.sh...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `intermediate_dense`

Occurrences: 1

Context: ..._norm",     "fc1": "encoder.layers.*.feed_forward.intermediate_dense",     "fc2": "encoder.layers.*.feed_forward.outpu...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `is_finetuned`

Occurrences: 6

Context: ...mp_folder_path, config_path=None, dict_path=None, is_finetuned=True, is_seq_class=False ):     """     Copy/past...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `is_headless`

Occurrences: 1

Context: ...recursively_load_weights(fairseq_model, hf_model, is_headless):     unused_weights = []     fairseq_dict = fair...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `is_seq_class`

Occurrences: 6

Context: ...fig_path=None, dict_path=None, is_finetuned=True, is_seq_class=False ):     """     Copy/paste/tweak model's wei...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `is_used`

Occurrences: 8

Context: ...er(name, value, hf_model=None, hf_dict=None):     is_used = False     for key, mapped_key in MAPPING.items(...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `json`

Occurrences: 4

Context: ...t Wav2Vec2 checkpoint."""  import argparse import json import os  import fairseq import torch from fairs...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...0": "encoder.pos_conv_embed.conv",     "self_attn.k_proj": "encoder.layers.*.attention.k_proj",     "self_...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layer_id`

Occurrences: 18

Context: ...onv_layers.")[-1]     items = name.split(".")     layer_id = int(items[0])     type_id = int(items[1])      ...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layer_index`

Occurrences: 2

Context: ...            if "*" in mapped_key:                 layer_index = name.split(key)[0].split(".")[-2]              ...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layer_norm`

Occurrences: 11

Context: ...j",     "self_attn_layer_norm": "encoder.layers.*.layer_norm",     "fc1": "encoder.layers.*.feed_forward.inter...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `line_number`

Occurrences: 2

Context: ...    with open(filename, "r") as file:         for line_number, line in enumerate(file):             line = line...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...al_proj": "project_hid",     "w2v_encoder.proj": "lm_head",     "mask_emb": "masked_spec_embed",     "pooli...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ln_b`

Occurrences: 1

Context: ... "linear_2.bias",     "ln_W": "norm.weight",     "ln_b": "norm.bias", }   def load_wav2vec2_layer(name, ...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load_conv_layer`

Occurrences: 2

Context: ...lse         if "conv_layers" in name:             load_conv_layer(                 name,                 value,    ...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load_model_ensemble_and_task`

Occurrences: 2

Context: ...s:         model, _, _ = fairseq.checkpoint_utils.load_model_ensemble_and_task(             [checkpoint_path], arg_overrides={"d...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load_wav2vec2_layer`

Occurrences: 2

Context: ...: "norm.weight",     "ln_b": "norm.bias", }   def load_wav2vec2_layer(name, value, hf_model=None, hf_dict=None):     is...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mapped_key`

Occurrences: 10

Context: ..., hf_dict=None):     is_used = False     for key, mapped_key in MAPPING.items():         mapped_key = "wav2vec...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mask_emb`

Occurrences: 1

Context: ...ect_hid",     "w2v_encoder.proj": "lm_head",     "mask_emb": "masked_spec_embed",     "pooling_layer.linear"...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `masked_spec_embed`

Occurrences: 1

Context: ...  "w2v_encoder.proj": "lm_head",     "mask_emb": "masked_spec_embed",     "pooling_layer.linear": "projector",     "p...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...        unused_weights.append(full_name)   @torch.no_grad() def convert_wav2vec2_checkpoint(     checkpoint...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `not_finetuned`

Occurrences: 2

Context: ... to convert")     parser.add_argument(         "--not_finetuned", action="store_true", help="Whether the model to...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...ncoder.layers.*.attention.q_proj",     "self_attn.out_proj": "encoder.layers.*.attention.out_proj",     "sel...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `output_dense`

Occurrences: 1

Context: ...dense",     "fc2": "encoder.layers.*.feed_forward.output_dense",     "final_layer_norm": "encoder.layers.*.final...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pad_index`

Occurrences: 1

Context: ...seq             config.bos_token_id = target_dict.pad_index             config.pad_token_id = target_dict.bos...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...  unk_token=target_dict.unk_word,                 pad_token=target_dict.pad_word,                 bos_token=t...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...ken_id = target_dict.pad_index             config.pad_token_id = target_dict.bos_index             config.eos_to...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pad_word`

Occurrences: 1

Context: ...t.unk_word,                 pad_token=target_dict.pad_word,                 bos_token=target_dict.bos_word, ...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `padding_value`

Occurrences: 2

Context: ...e=1,             sampling_rate=16000,             padding_value=0,             do_normalize=True,             ret...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `param_key`

Occurrences: 4

Context: ...ter, attribute)      hf_param_name = None     for param_key in PARAM_MAPPING:         if full_name.endswith(p...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...sification model or not",     )     args = parser.parse_args()      is_finetuned = not args.not_finetuned and ...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pooling_layer`

Occurrences: 2

Context: ..._head",     "mask_emb": "masked_spec_embed",     "pooling_layer.linear": "projector",     "pooling_layer.projecti...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pos_conv`

Occurrences: 1

Context: ...j": "feature_projection.projection",     "encoder.pos_conv.0": "encoder.pos_conv_embed.conv",     "self_attn...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pos_conv_embed`

Occurrences: 1

Context: ...n.projection",     "encoder.pos_conv.0": "encoder.pos_conv_embed.conv",     "self_attn.k_proj": "encoder.layers.*....

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `post_extract_proj`

Occurrences: 1

Context: ... = logging.get_logger(__name__)  MAPPING = {     "post_extract_proj": "feature_projection.projection",     "encoder.p...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `project_hid`

Occurrences: 2

Context: ...     "project_q": "project_q",     "final_proj": "project_hid",     "w2v_encoder.proj": "lm_head",     "mask_em...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `project_q`

Occurrences: 3

Context: ...  "quantizer.vars": "quantizer.codevectors",     "project_q": "project_q",     "final_proj": "project_hid",  ...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 11

Context: ...convert_wav2vec2_checkpoint(     checkpoint_path, pytorch_dump_folder_path, config_path=None, dict_path=None, is_finetuned=T...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ncoder.layers.*.attention.v_proj",     "self_attn.q_proj": "encoder.layers.*.attention.q_proj",     "self_...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `read_txt_into_dict`

Occurrences: 2

Context: ..._hid",     "projector",     "classifier", ]   def read_txt_into_dict(filename):     result = {}     with open(filename...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `recursively_load_weights`

Occurrences: 2

Context: ...          return is_used     return is_used   def recursively_load_weights(fairseq_model, hf_model, is_headless):     unused...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `rename_dict`

Occurrences: 2

Context: ...lse ''} was initialized from {full_name}.")   def rename_dict(key, value, full_name, weight_type, hf_dict):    ...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `return_attention_mask`

Occurrences: 4

Context: ...lue=0,             do_normalize=True,             return_attention_mask=True,         )         feature_extractor.save_pr...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `sampling_rate`

Occurrences: 2

Context: ...xtractor(             feature_size=1,             sampling_rate=16000,             padding_value=0,             d...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...on_mask=True,         )         feature_extractor.save_pretrained(pytorch_dump_folder_path)      elif is_finetuned:...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ....pos_conv.0": "encoder.pos_conv_embed.conv",     "self_attn.k_proj": "encoder.layers.*.attention.k_proj",    ...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 1

Context: ...roj": "encoder.layers.*.attention.out_proj",     "self_attn_layer_norm": "encoder.layers.*.layer_norm",     "fc1": "enco...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `set_recursively`

Occurrences: 2

Context: ...      result[key] = value     return result   def set_recursively(key, value, full_name, weight_type, hf_pointer): ...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...mport Wav2Vec2ForSequenceClassification   logging.set_verbosity_info() logger = logging.get_logger(__name__)  MAPPING ...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `setup_task`

Occurrences: 1

Context: ..."audio_pretraining")         task = fairseq.tasks.setup_task(task_arg)          model, _, _ = fairseq.checkpoi...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `shape_pointer`

Occurrences: 4

Context: ...e is not None and weight_type == "param":         shape_pointer = hf_pointer         for attribute in hf_param_na...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...sed_weights = []     fairseq_dict = fairseq_model.state_dict()      feature_extractor = hf_model.wav2vec2.feat...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 2

Context: ....add_argument(         "--not_finetuned", action="store_true", help="Whether the model to convert is a fine-tu...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `target_dict`

Occurrences: 10

Context: ...f is_finetuned:         if dict_path:             target_dict = Dictionary.load(dict_path)              # impor...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `task_arg`

Occurrences: 2

Context: ...ath.split("/")[:-1])}         )     else:         task_arg = argparse.Namespace(task="audio_pretraining")   ...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 3

Context: ...arse import json import os  import fairseq import torch from fairseq.data import Dictionary  from transfo...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...t torch from fairseq.data import Dictionary  from transformers import (     Wav2Vec2Config,     Wav2Vec2CTCToken...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers.models.wav2vec2.modeling_wav2vec2`

Occurrences: 1

Context: ...ining,     Wav2Vec2Processor,     logging, ) from transformers.models.wav2vec2.modeling_wav2vec2 import Wav2Vec2ForSequenceClassification   loggin...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `type_id`

Occurrences: 4

Context: ... name.split(".")     layer_id = int(items[0])     type_id = int(items[1])      if type_id == 0:         if ...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `unk_token`

Occurrences: 1

Context: ...izer(                 vocab_path,                 unk_token=target_dict.unk_word,                 pad_token=t...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `unk_word`

Occurrences: 1

Context: ...vocab_path,                 unk_token=target_dict.unk_word,                 pad_token=target_dict.pad_word, ...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `unused_weights`

Occurrences: 6

Context: ...eights(fairseq_model, hf_model, is_headless):     unused_weights = []     fairseq_dict = fairseq_model.state_dict(...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `use_group_norm`

Occurrences: 3

Context: ...l_name, value, feature_extractor, unused_weights, use_group_norm):     name = full_name.split("conv_layers.")[-1] ...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ncoder.layers.*.attention.k_proj",     "self_attn.v_proj": "encoder.layers.*.attention.v_proj",     "self_...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `vocab_dict`

Occurrences: 4

Context: ...orch_dump_folder_path, exist_ok=True)             vocab_dict = target_dict.indices              # fairseq has ...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `vocab_handle`

Occurrences: 2

Context: ...  with open(vocab_path, "w", encoding="utf-8") as vocab_handle:                 json.dump(vocab_dict, vocab_hand...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `vocab_path`

Occurrences: 3

Context: ...vocab_size = len(target_dict.symbols)             vocab_path = os.path.join(pytorch_dump_folder_path, "vocab.j...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...ken_id = target_dict.eos_index             config.vocab_size = len(target_dict.symbols)             vocab_path...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weight_g`

Occurrences: 7

Context: ...eight_type != "param":         if weight_type == "weight_g" and not hasattr(hf_pointer, "weight_g"):        ...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weight_norm`

Occurrences: 2

Context: ...eight_type = "param"      # fairseq uses nn.utils.weight_norm() while transformers switches to nn.utils.paramet...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weight_proj`

Occurrences: 4

Context: ...: "feature_projection.layer_norm",     "quantizer.weight_proj": "quantizer.weight_proj",     "quantizer.vars": ...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weight_type`

Occurrences: 32

Context: ...sult   def set_recursively(key, value, full_name, weight_type, hf_pointer):     for attribute in key.split(".")...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weight_v`

Occurrences: 7

Context: ...ight.original0.shape         elif weight_type == "weight_v" and not hasattr(hf_pointer, "weight_v"):        ...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `word_delimiter_token`

Occurrences: 1

Context: ...  eos_token=target_dict.eos_word,                 word_delimiter_token="|",                 do_lower_case=False,        ...

[View in documentation](convert_wav2vec2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

