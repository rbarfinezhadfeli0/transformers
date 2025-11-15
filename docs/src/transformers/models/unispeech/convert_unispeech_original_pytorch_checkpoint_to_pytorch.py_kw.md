# Keywords: convert_unispeech_original_pytorch_checkpoint_to_pytorch.py

**File**: `src/transformers/models/unispeech/convert_unispeech_original_pytorch_checkpoint_to_pytorch.py`
**Keywords extracted**: 106

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument("--pytorch_dump_folder_...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `Dictionary`

Occurrences: 2

Context: ...ort fairseq import torch from fairseq.data import Dictionary  from transformers import (     UniSpeechConfig, ...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model.")     parser.add_argument("--checkpoint_pa...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `UniSpeech`

Occurrences: 1

Context: ...s and # limitations under the License. """Convert UniSpeech checkpoint."""  import argparse import json impor...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `UniSpeechConfig`

Occurrences: 3

Context: ...import Dictionary  from transformers import (     UniSpeechConfig,     UniSpeechForCTC,     UniSpeechForPreTraining...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `UniSpeechForPreTraining`

Occurrences: 2

Context: ...t (     UniSpeechConfig,     UniSpeechForCTC,     UniSpeechForPreTraining,     Wav2Vec2FeatureExtractor,     Wav2Vec2Phonem...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--pytorch_dump_folder_path", default=None, type=...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `arg_overrides`

Occurrences: 1

Context: ...ensemble_and_task(             [checkpoint_path], arg_overrides={"data": "/".join(dict_path.split("/")[:-1]), "w2...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ense. """Convert UniSpeech checkpoint."""  import argparse import json import os  import fairseq import torc...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `bos_index`

Occurrences: 1

Context: ...dex             config.pad_token_id = target_dict.bos_index             config.eos_token_id = target_dict.eos...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `bos_token`

Occurrences: 1

Context: ...  pad_token=target_dict.pad_word,                 bos_token=target_dict.bos_word,                 eos_token=t...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ...       # not <s> as in fairseq             config.bos_token_id = target_dict.pad_index             config.pad_to...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `bos_word`

Occurrences: 1

Context: ...t.pad_word,                 bos_token=target_dict.bos_word,                 eos_token=target_dict.eos_word, ...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `checkpoint_path`

Occurrences: 6

Context: ...h.no_grad() def convert_unispeech_checkpoint(     checkpoint_path, pytorch_dump_folder_path, config_path=None, dict...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `checkpoint_utils`

Occurrences: 2

Context: ...   if is_finetuned:         model, _, _ = fairseq.checkpoint_utils.load_model_ensemble_and_task(             [checkp...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `config_path`

Occurrences: 5

Context: ...t(     checkpoint_path, pytorch_dump_folder_path, config_path=None, dict_path=None, is_finetuned=True ):     ""...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `conv_layers`

Occurrences: 12

Context: ...dict.items():         is_used = False         if "conv_layers" in name:             load_conv_layer(           ...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `convert_unispeech_checkpoint`

Occurrences: 2

Context: ..._weights.append(full_name)   @torch.no_grad() def convert_unispeech_checkpoint(     checkpoint_path, pytorch_dump_folder_path, c...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ctc_proj`

Occurrences: 4

Context: ...al_proj": "project_hid",     "w2v_encoder.proj": "ctc_proj",     "mask_emb": "masked_spec_embed", } TOP_LEVE...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `dict_path`

Occurrences: 6

Context: ...path, pytorch_dump_folder_path, config_path=None, dict_path=None, is_finetuned=True ):     """     Copy/paste...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `do_lower_case`

Occurrences: 1

Context: ...        word_delimiter_token="|",                 do_lower_case=False,             )             return_attention...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `do_normalize`

Occurrences: 1

Context: ...                 padding_value=0,                 do_normalize=True,                 return_attention_mask=retur...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `eos_index`

Occurrences: 1

Context: ...dex             config.eos_token_id = target_dict.eos_index             config.vocab_size = len(target_dict.s...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...  bos_token=target_dict.bos_word,                 eos_token=target_dict.eos_word,                 word_delimi...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...ken_id = target_dict.bos_index             config.eos_token_id = target_dict.eos_index             config.vocab_...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `eos_word`

Occurrences: 1

Context: ...t.bos_word,                 eos_token=target_dict.eos_word,                 word_delimiter_token="|",       ...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...            os.makedirs(pytorch_dump_folder_path, exist_ok=True)             vocab_dict = target_dict.indice...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fairseq`

Occurrences: 7

Context: ...""  import argparse import json import os  import fairseq import torch from fairseq.data import Dictionary ...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fairseq.data`

Occurrences: 1

Context: ... json import os  import fairseq import torch from fairseq.data import Dictionary  from transformers import (    ...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fairseq_dict`

Occurrences: 2

Context: ...model, is_finetuned):     unused_weights = []     fairseq_dict = fairseq_model.state_dict()      feature_extract...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fairseq_model`

Occurrences: 2

Context: ...rom {full_name}.")   def recursively_load_weights(fairseq_model, hf_model, is_finetuned):     unused_weights = []...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `feat_extract_norm`

Occurrences: 2

Context: ...  unused_weights,                 hf_model.config.feat_extract_norm == "group",             )             is_used = T...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `feature_extractor`

Occurrences: 19

Context: ...   fairseq_dict = fairseq_model.state_dict()      feature_extractor = hf_model.unispeech.feature_extractor      for n...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `feature_projection`

Occurrences: 2

Context: ...(__name__)  MAPPING = {     "post_extract_proj": "feature_projection.projection",     "encoder.pos_conv.0": "encoder.p...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `feature_size`

Occurrences: 1

Context: ...actor = Wav2Vec2FeatureExtractor(                 feature_size=1,                 sampling_rate=16000,          ...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `feed_forward`

Occurrences: 2

Context: ...ayers.*.layer_norm",     "fc1": "encoder.layers.*.feed_forward.intermediate_dense",     "fc2": "encoder.layers.*...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...encoder.layers.*.feed_forward.output_dense",     "final_layer_norm": "encoder.layers.*.final_layer_norm",     "encod...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `final_proj`

Occurrences: 1

Context: ....codevectors",     "project_q": "project_q",     "final_proj": "project_hid",     "w2v_encoder.proj": "ctc_pro...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...ath is not None:         config = UniSpeechConfig.from_pretrained(config_path)     else:         config = UniSpeech...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `full_name`

Occurrences: 14

Context: ..., ]   def set_recursively(hf_pointer, key, value, full_name, weight_type, is_finetuned):     for attribute in...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...)   logging.set_verbosity_info() logger = logging.get_logger(__name__)  MAPPING = {     "post_extract_proj": "...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_model`

Occurrences: 4

Context: ....")   def recursively_load_weights(fairseq_model, hf_model, is_finetuned):     unused_weights = []     fairs...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_pointer`

Occurrences: 10

Context: ...ct_q",     "project_hid", ]   def set_recursively(hf_pointer, key, value, full_name, weight_type, is_finetuned...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_shape`

Occurrences: 4

Context: ...tribute)      if weight_type is not None:         hf_shape = getattr(hf_pointer, weight_type).shape     else...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_unispeech`

Occurrences: 4

Context: ...ave_pretrained(pytorch_dump_folder_path)          hf_unispeech = UniSpeechForCTC(config)     else:         hf_un...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `intermediate_dense`

Occurrences: 1

Context: ..._norm",     "fc1": "encoder.layers.*.feed_forward.intermediate_dense",     "fc2": "encoder.layers.*.feed_forward.outpu...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `is_finetuned`

Occurrences: 8

Context: ...y(hf_pointer, key, value, full_name, weight_type, is_finetuned):     for attribute in key.split("."):         if...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `is_used`

Occurrences: 4

Context: ... for name, value in fairseq_dict.items():         is_used = False         if "conv_layers" in name:        ...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `json`

Occurrences: 4

Context: ... UniSpeech checkpoint."""  import argparse import json import os  import fairseq import torch from fairs...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...0": "encoder.pos_conv_embed.conv",     "self_attn.k_proj": "encoder.layers.*.attention.k_proj",     "self_...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layer_id`

Occurrences: 18

Context: ...onv_layers.")[-1]     items = name.split(".")     layer_id = int(items[0])     type_id = int(items[1])      ...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layer_index`

Occurrences: 2

Context: ...    if "*" in mapped_key:                         layer_index = name.split(key)[0].split(".")[-2]              ...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layer_norm`

Occurrences: 11

Context: ...j",     "self_attn_layer_norm": "encoder.layers.*.layer_norm",     "fc1": "encoder.layers.*.feed_forward.inter...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ...                # we should rename `ctc_proj` to `lm_head` for fine-tuned phoneme models                 at...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load_conv_layer`

Occurrences: 2

Context: ...lse         if "conv_layers" in name:             load_conv_layer(                 name,                 value,    ...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load_from_json`

Occurrences: 1

Context: ...f dict_path:             target_dict = Dictionary.load_from_json(dict_path)              # important change bos & ...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load_model_ensemble_and_task`

Occurrences: 2

Context: ...d:         model, _, _ = fairseq.checkpoint_utils.load_model_ensemble_and_task(             [checkpoint_path], arg_overrides={"d...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mapped_key`

Occurrences: 9

Context: ...is_used = True         else:             for key, mapped_key in MAPPING.items():                 mapped_key = ...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mask_emb`

Occurrences: 1

Context: ...ct_hid",     "w2v_encoder.proj": "ctc_proj",     "mask_emb": "masked_spec_embed", } TOP_LEVEL_KEYS = [     "...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `masked_spec_embed`

Occurrences: 1

Context: ... "w2v_encoder.proj": "ctc_proj",     "mask_emb": "masked_spec_embed", } TOP_LEVEL_KEYS = [     "ctc_proj",     "quant...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...        unused_weights.append(full_name)   @torch.no_grad() def convert_unispeech_checkpoint(     checkpoin...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `not_finetuned`

Occurrences: 2

Context: ... to convert")     parser.add_argument(         "--not_finetuned", action="store_true", help="Whether the model to...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...ncoder.layers.*.attention.q_proj",     "self_attn.out_proj": "encoder.layers.*.attention.out_proj",     "sel...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `output_dense`

Occurrences: 1

Context: ...dense",     "fc2": "encoder.layers.*.feed_forward.output_dense",     "final_layer_norm": "encoder.layers.*.final...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pad_index`

Occurrences: 1

Context: ...seq             config.bos_token_id = target_dict.pad_index             config.pad_token_id = target_dict.bos...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...  unk_token=target_dict.unk_word,                 pad_token=target_dict.pad_word,                 bos_token=t...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...ken_id = target_dict.pad_index             config.pad_token_id = target_dict.bos_index             config.eos_to...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pad_word`

Occurrences: 1

Context: ...t.unk_word,                 pad_token=target_dict.pad_word,                 bos_token=target_dict.bos_word, ...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `padding_value`

Occurrences: 1

Context: ...             sampling_rate=16000,                 padding_value=0,                 do_normalize=True,            ...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... fine-tuned model or not"     )     args = parser.parse_args()     convert_unispeech_checkpoint(         args....

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pos_conv`

Occurrences: 1

Context: ...j": "feature_projection.projection",     "encoder.pos_conv.0": "encoder.pos_conv_embed.conv",     "self_attn...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pos_conv_embed`

Occurrences: 1

Context: ...n.projection",     "encoder.pos_conv.0": "encoder.pos_conv_embed.conv",     "self_attn.k_proj": "encoder.layers.*....

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `post_extract_proj`

Occurrences: 1

Context: ... = logging.get_logger(__name__)  MAPPING = {     "post_extract_proj": "feature_projection.projection",     "encoder.p...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `project_hid`

Occurrences: 3

Context: ...     "project_q": "project_q",     "final_proj": "project_hid",     "w2v_encoder.proj": "ctc_proj",     "mask_e...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `project_q`

Occurrences: 4

Context: ...  "quantizer.vars": "quantizer.codevectors",     "project_q": "project_q",     "final_proj": "project_hid",  ...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 10

Context: ...onvert_unispeech_checkpoint(     checkpoint_path, pytorch_dump_folder_path, config_path=None, dict_path=None, is_finetuned=T...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ncoder.layers.*.attention.v_proj",     "self_attn.q_proj": "encoder.layers.*.attention.q_proj",     "self_...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `recursively_load_weights`

Occurrences: 2

Context: ...lse ''} was initialized from {full_name}.")   def recursively_load_weights(fairseq_model, hf_model, is_finetuned):     unuse...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `return_attention_mask`

Occurrences: 3

Context: ...   do_lower_case=False,             )             return_attention_mask = config.feat_extract_norm == "layer"            ...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `sampling_rate`

Occurrences: 1

Context: ...(                 feature_size=1,                 sampling_rate=16000,                 padding_value=0,          ...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...actor, tokenizer=tokenizer)             processor.save_pretrained(pytorch_dump_folder_path)          hf_unispeech =...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ....pos_conv.0": "encoder.pos_conv_embed.conv",     "self_attn.k_proj": "encoder.layers.*.attention.k_proj",    ...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 1

Context: ...roj": "encoder.layers.*.attention.out_proj",     "self_attn_layer_norm": "encoder.layers.*.layer_norm",     "fc1": "enco...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `set_recursively`

Occurrences: 2

Context: ...ors",     "project_q",     "project_hid", ]   def set_recursively(hf_pointer, key, value, full_name, weight_type, i...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...,     Wav2Vec2Processor,     logging, )   logging.set_verbosity_info() logger = logging.get_logger(__name__)  MAPPING ...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...sed_weights = []     fairseq_dict = fairseq_model.state_dict()      feature_extractor = hf_model.unispeech.fea...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 1

Context: ....add_argument(         "--not_finetuned", action="store_true", help="Whether the model to convert is a fine-tu...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `target_dict`

Occurrences: 10

Context: ...f is_finetuned:         if dict_path:             target_dict = Dictionary.load_from_json(dict_path)           ...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 2

Context: ...arse import json import os  import fairseq import torch from fairseq.data import Dictionary  from transfo...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...t torch from fairseq.data import Dictionary  from transformers import (     UniSpeechConfig,     UniSpeechForCTC...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `type_id`

Occurrences: 4

Context: ... name.split(".")     layer_id = int(items[0])     type_id = int(items[1])      if type_id == 0:         if ...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `unk_token`

Occurrences: 1

Context: ...izer(                 vocab_path,                 unk_token=target_dict.unk_word,                 pad_token=t...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `unk_word`

Occurrences: 1

Context: ...vocab_path,                 unk_token=target_dict.unk_word,                 pad_token=target_dict.pad_word, ...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `unused_weights`

Occurrences: 6

Context: ...ights(fairseq_model, hf_model, is_finetuned):     unused_weights = []     fairseq_dict = fairseq_model.state_dict(...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `use_group_norm`

Occurrences: 3

Context: ...l_name, value, feature_extractor, unused_weights, use_group_norm):     name = full_name.split("conv_layers.")[-1] ...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ncoder.layers.*.attention.k_proj",     "self_attn.v_proj": "encoder.layers.*.attention.v_proj",     "self_...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `vocab_dict`

Occurrences: 4

Context: ...orch_dump_folder_path, exist_ok=True)             vocab_dict = target_dict.indices              # fairseq has ...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `vocab_handle`

Occurrences: 2

Context: ...  with open(vocab_path, "w", encoding="utf-8") as vocab_handle:                 json.dump(vocab_dict, vocab_hand...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `vocab_path`

Occurrences: 3

Context: ...vocab_size = len(target_dict.symbols)             vocab_path = os.path.join(pytorch_dump_folder_path, "vocab.j...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...ken_id = target_dict.eos_index             config.vocab_size = len(target_dict.symbols)             vocab_path...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weight_g`

Occurrences: 4

Context: ...nter.weight.data = value     elif weight_type == "weight_g":         hf_pointer.weight_g.data = value     el...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weight_proj`

Occurrences: 4

Context: ...: "feature_projection.layer_norm",     "quantizer.weight_proj": "quantizer.weight_proj",     "quantizer.vars": ...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weight_type`

Occurrences: 17

Context: ...et_recursively(hf_pointer, key, value, full_name, weight_type, is_finetuned):     for attribute in key.split("....

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weight_v`

Occurrences: 4

Context: ...er.weight_g.data = value     elif weight_type == "weight_v":         hf_pointer.weight_v.data = value     el...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `word_delimiter_token`

Occurrences: 1

Context: ...  eos_token=target_dict.eos_word,                 word_delimiter_token="|",                 do_lower_case=False,        ...

[View in documentation](convert_unispeech_original_pytorch_checkpoint_to_pytorch.py_docs.md)

