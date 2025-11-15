# Keywords: convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py

**File**: `src/transformers/models/unispeech_sat/convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py`
**Keywords extracted**: 80

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument("--pytorch_dump_folder_...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model.")     parser.add_argument("--checkpoint_pa...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `UniSpeechSat`

Occurrences: 1

Context: ...s and # limitations under the License. """Convert UniSpeechSat checkpoint."""  import argparse  import fairseq i...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `UniSpeechSatConfig`

Occurrences: 3

Context: ...rt fairseq import torch  from transformers import UniSpeechSatConfig, UniSpeechSatForCTC, UniSpeechSatForPreTraining, ...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `UniSpeechSatForPreTraining`

Occurrences: 2

Context: ...rs import UniSpeechSatConfig, UniSpeechSatForCTC, UniSpeechSatForPreTraining, logging   logging.set_verbosity_info() logger = ...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...pe      if hf_shape != value.shape:         raise ValueError(             f"Shape of hf {key + '.' + weight_ty...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--pytorch_dump_folder_path", default=None, type=...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `arg_overrides`

Occurrences: 1

Context: ...del_ensemble_and_task(         [checkpoint_path], arg_overrides={"data": "/".join(dict_path.split("/")[:-1])}    ...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...e. """Convert UniSpeechSat checkpoint."""  import argparse  import fairseq import torch  from transformers i...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `checkpoint_path`

Occurrences: 4

Context: ..._grad() def convert_unispeech_sat_checkpoint(     checkpoint_path, pytorch_dump_folder_path, config_path=None, dict...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `checkpoint_utils`

Occurrences: 1

Context: ...ForPreTraining(config)      model, _, _ = fairseq.checkpoint_utils.load_model_ensemble_and_task(         [checkpoint...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `config_path`

Occurrences: 5

Context: ...t(     checkpoint_path, pytorch_dump_folder_path, config_path=None, dict_path=None, is_finetuned=True ):     ""...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `conv_layers`

Occurrences: 12

Context: ...dict.items():         is_used = False         if "conv_layers" in name:             load_conv_layer(           ...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `convert_unispeech_sat_checkpoint`

Occurrences: 2

Context: ..._weights.append(full_name)   @torch.no_grad() def convert_unispeech_sat_checkpoint(     checkpoint_path, pytorch_dump_folder_path, c...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `dict_path`

Occurrences: 5

Context: ...path, pytorch_dump_folder_path, config_path=None, dict_path=None, is_finetuned=True ):     """     Copy/paste...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fairseq`

Occurrences: 3

Context: ...SpeechSat checkpoint."""  import argparse  import fairseq import torch  from transformers import UniSpeechS...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fairseq_dict`

Occurrences: 2

Context: ...seq_model, hf_model):     unused_weights = []     fairseq_dict = fairseq_model.state_dict()      feature_extract...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fairseq_model`

Occurrences: 2

Context: ...rom {full_name}.")   def recursively_load_weights(fairseq_model, hf_model):     unused_weights = []     fairseq_d...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `feat_extract_norm`

Occurrences: 1

Context: ...  unused_weights,                 hf_model.config.feat_extract_norm == "group",             )             is_used = T...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `feature_extractor`

Occurrences: 16

Context: ...   fairseq_dict = fairseq_model.state_dict()      feature_extractor = hf_model.unispeech_sat.feature_extractor      f...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `feature_projection`

Occurrences: 2

Context: ...(__name__)  MAPPING = {     "post_extract_proj": "feature_projection.projection",     "encoder.pos_conv.0": "encoder.p...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `feed_forward`

Occurrences: 2

Context: ...ayers.*.layer_norm",     "fc1": "encoder.layers.*.feed_forward.intermediate_dense",     "fc2": "encoder.layers.*...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...encoder.layers.*.feed_forward.output_dense",     "final_layer_norm": "encoder.layers.*.final_layer_norm",     "encod...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `final_proj`

Occurrences: 1

Context: ....codevectors",     "project_q": "project_q",     "final_proj": "project_hid",     "w2v_encoder.proj": "lm_head...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ... is not None:         config = UniSpeechSatConfig.from_pretrained(config_path)     else:         config = UniSpeech...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `full_name`

Occurrences: 14

Context: ..., ]   def set_recursively(hf_pointer, key, value, full_name, weight_type):     for attribute in key.split("."...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)  MAPPING = {     "post_extract_proj": "...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_model`

Occurrences: 4

Context: ....")   def recursively_load_weights(fairseq_model, hf_model):     unused_weights = []     fairseq_dict = fair...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_pointer`

Occurrences: 10

Context: ..."layer_norm_for_extract", ]   def set_recursively(hf_pointer, key, value, full_name, weight_type):     for att...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_shape`

Occurrences: 4

Context: ...tribute)      if weight_type is not None:         hf_shape = getattr(hf_pointer, weight_type).shape     else...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `intermediate_dense`

Occurrences: 1

Context: ..._norm",     "fc1": "encoder.layers.*.feed_forward.intermediate_dense",     "fc2": "encoder.layers.*.feed_forward.outpu...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `is_finetuned`

Occurrences: 2

Context: ...mp_folder_path, config_path=None, dict_path=None, is_finetuned=True ):     """     Copy/paste/tweak model's weig...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `is_used`

Occurrences: 4

Context: ... for name, value in fairseq_dict.items():         is_used = False         if "conv_layers" in name:        ...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...0": "encoder.pos_conv_embed.conv",     "self_attn.k_proj": "encoder.layers.*.attention.k_proj",     "self_...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `label_embeddings_concat`

Occurrences: 2

Context: ...coder.proj": "lm_head",     "label_embs_concat": "label_embeddings_concat",     "mask_emb": "masked_spec_embed",     "spk_p...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `label_embs_concat`

Occurrences: 1

Context: ...ect_hid",     "w2v_encoder.proj": "lm_head",     "label_embs_concat": "label_embeddings_concat",     "mask_emb": "mas...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layer_id`

Occurrences: 18

Context: ...onv_layers.")[-1]     items = name.split(".")     layer_id = int(items[0])     type_id = int(items[1])      ...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layer_index`

Occurrences: 2

Context: ...    if "*" in mapped_key:                         layer_index = name.split(key)[0].split(".")[-2]              ...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layer_norm`

Occurrences: 11

Context: ...j",     "self_attn_layer_norm": "encoder.layers.*.layer_norm",     "fc1": "encoder.layers.*.feed_forward.inter...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layer_norm_for_extract`

Occurrences: 4

Context: ...r.layer_norm": "encoder.layer_norm",     "encoder.layer_norm_for_extract": "layer_norm_for_extract",     "w2v_model.layer_...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ...al_proj": "project_hid",     "w2v_encoder.proj": "lm_head",     "label_embs_concat": "label_embeddings_conc...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load_conv_layer`

Occurrences: 2

Context: ...lse         if "conv_layers" in name:             load_conv_layer(                 name,                 value,    ...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load_model_ensemble_and_task`

Occurrences: 1

Context: ...nfig)      model, _, _ = fairseq.checkpoint_utils.load_model_ensemble_and_task(         [checkpoint_path], arg_overrides={"data"...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mapped_key`

Occurrences: 9

Context: ...is_used = True         else:             for key, mapped_key in MAPPING.items():                 mapped_key = ...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mask_emb`

Occurrences: 1

Context: ...bel_embs_concat": "label_embeddings_concat",     "mask_emb": "masked_spec_embed",     "spk_proj": "speaker_p...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `masked_spec_embed`

Occurrences: 1

Context: ...cat": "label_embeddings_concat",     "mask_emb": "masked_spec_embed",     "spk_proj": "speaker_proj", } TOP_LEVEL_KEY...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...        unused_weights.append(full_name)   @torch.no_grad() def convert_unispeech_sat_checkpoint(     check...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `not_finetuned`

Occurrences: 2

Context: ... to convert")     parser.add_argument(         "--not_finetuned", action="store_true", help="Whether the model to...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...ncoder.layers.*.attention.q_proj",     "self_attn.out_proj": "encoder.layers.*.attention.out_proj",     "sel...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `output_dense`

Occurrences: 1

Context: ...dense",     "fc2": "encoder.layers.*.feed_forward.output_dense",     "final_layer_norm": "encoder.layers.*.final...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... fine-tuned model or not"     )     args = parser.parse_args()     convert_unispeech_sat_checkpoint(         a...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pos_conv`

Occurrences: 1

Context: ...j": "feature_projection.projection",     "encoder.pos_conv.0": "encoder.pos_conv_embed.conv",     "self_attn...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pos_conv_embed`

Occurrences: 1

Context: ...n.projection",     "encoder.pos_conv.0": "encoder.pos_conv_embed.conv",     "self_attn.k_proj": "encoder.layers.*....

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `post_extract_proj`

Occurrences: 1

Context: ... = logging.get_logger(__name__)  MAPPING = {     "post_extract_proj": "feature_projection.projection",     "encoder.p...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `project_hid`

Occurrences: 2

Context: ...     "project_q": "project_q",     "final_proj": "project_hid",     "w2v_encoder.proj": "lm_head",     "label_e...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `project_q`

Occurrences: 3

Context: ...  "quantizer.vars": "quantizer.codevectors",     "project_q": "project_q",     "final_proj": "project_hid",  ...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 4

Context: ...rt_unispeech_sat_checkpoint(     checkpoint_path, pytorch_dump_folder_path, config_path=None, dict_path=None, is_finetuned=T...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ncoder.layers.*.attention.v_proj",     "self_attn.q_proj": "encoder.layers.*.attention.q_proj",     "self_...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `recursively_load_weights`

Occurrences: 2

Context: ...lse ''} was initialized from {full_name}.")   def recursively_load_weights(fairseq_model, hf_model):     unused_weights = []...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...y_load_weights(model, hf_wav2vec)      hf_wav2vec.save_pretrained(pytorch_dump_folder_path)   if __name__ == "__mai...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ....pos_conv.0": "encoder.pos_conv_embed.conv",     "self_attn.k_proj": "encoder.layers.*.attention.k_proj",    ...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 1

Context: ...roj": "encoder.layers.*.attention.out_proj",     "self_attn_layer_norm": "encoder.layers.*.layer_norm",     "fc1": "enco...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `set_recursively`

Occurrences: 2

Context: ...aker_proj",     "layer_norm_for_extract", ]   def set_recursively(hf_pointer, key, value, full_name, weight_type): ...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...TC, UniSpeechSatForPreTraining, logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)  MAPPING ...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `speaker_proj`

Occurrences: 2

Context: ..."mask_emb": "masked_spec_embed",     "spk_proj": "speaker_proj", } TOP_LEVEL_KEYS = [     "lm_head",     "quanti...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `spk_proj`

Occurrences: 1

Context: ...oncat",     "mask_emb": "masked_spec_embed",     "spk_proj": "speaker_proj", } TOP_LEVEL_KEYS = [     "lm_he...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...sed_weights = []     fairseq_dict = fairseq_model.state_dict()      feature_extractor = hf_model.unispeech_sat...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 1

Context: ....add_argument(         "--not_finetuned", action="store_true", help="Whether the model to convert is a fine-tu...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 2

Context: ...point."""  import argparse  import fairseq import torch  from transformers import UniSpeechSatConfig, Uni...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...mport argparse  import fairseq import torch  from transformers import UniSpeechSatConfig, UniSpeechSatForCTC, Un...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `type_id`

Occurrences: 4

Context: ... name.split(".")     layer_id = int(items[0])     type_id = int(items[1])      if type_id == 0:         if ...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `unispeech_sat`

Occurrences: 2

Context: ...el.state_dict()      feature_extractor = hf_model.unispeech_sat.feature_extractor      for name, value in fairseq...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `unused_weights`

Occurrences: 6

Context: ...sively_load_weights(fairseq_model, hf_model):     unused_weights = []     fairseq_dict = fairseq_model.state_dict(...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `use_group_norm`

Occurrences: 3

Context: ...l_name, value, feature_extractor, unused_weights, use_group_norm):     name = full_name.split("conv_layers.")[-1] ...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ncoder.layers.*.attention.k_proj",     "self_attn.v_proj": "encoder.layers.*.attention.v_proj",     "self_...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weight_g`

Occurrences: 4

Context: ...nter.weight.data = value     elif weight_type == "weight_g":         hf_pointer.weight_g.data = value     el...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weight_proj`

Occurrences: 4

Context: ...: "feature_projection.layer_norm",     "quantizer.weight_proj": "quantizer.weight_proj",     "quantizer.vars": ...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weight_type`

Occurrences: 17

Context: ...et_recursively(hf_pointer, key, value, full_name, weight_type):     for attribute in key.split("."):         hf...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weight_v`

Occurrences: 4

Context: ...er.weight_g.data = value     elif weight_type == "weight_v":         hf_pointer.weight_v.data = value     el...

[View in documentation](convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py_docs.md)

