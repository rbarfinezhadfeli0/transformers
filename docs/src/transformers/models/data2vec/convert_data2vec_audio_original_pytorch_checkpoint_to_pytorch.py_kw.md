# Keywords: convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py

**File**: `src/transformers/models/data2vec/convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py`
**Keywords extracted**: 108

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument("--pytorch_dump_folder_...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `Data2VecAudioConfig`

Occurrences: 3

Context: ...dels.data2vec.configuration_data2vec_audio import Data2VecAudioConfig  # Copied from https://github.com/pytorch/fairseq...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `Data2VecAudioForCTC`

Occurrences: 2

Context: ...rs.models.data2vec.modeling_data2vec_audio import Data2VecAudioForCTC, Data2VecAudioModel   logging.set_verbosity_info(...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `Data2VecAudioModel`

Occurrences: 3

Context: ...ransformers.models.data2vec.data2vec_audio import Data2VecAudioModel as Dummy  # noqa: F401 from transformers.models.d...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model.")     parser.add_argument("--checkpoint_pa...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...pe      if hf_shape != value.shape:         raise ValueError(             f"Shape of hf {key + '.' + weight_ty...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `Wav2Vec2Processor`

Occurrences: 2

Context: ...ets import load_dataset  from transformers import Wav2Vec2Processor, logging from transformers.models.data2vec.config...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `access_by_string`

Occurrences: 2

Context: ...arning(f"Unused weights: {unused_weights}")   def access_by_string(module, path):     names = path.split(".")     re...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--pytorch_dump_folder_path", default=None, type=...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...cense. """Convert Wav2Vec2 checkpoint."""  import argparse import os from functools import reduce  import fa...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `attention_mask`

Occurrences: 10

Context: ...True)      input_values = inputs.input_values     attention_mask = inputs.attention_mask     #    input_values = i...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...output, dim=-1)         output_string = processor.batch_decode(pred_ids)          print(f"Expected Output: {ds[:...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `checkpoint_path`

Occurrences: 6

Context: ...ch.no_grad() def convert_wav2vec2_checkpoint(     checkpoint_path, pytorch_dump_folder_path, config_path=None, dict...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `checkpoint_utils`

Occurrences: 1

Context: ...oad_data2vec(path):         model, _, _ = fairseq.checkpoint_utils.load_model_ensemble_and_task([path])         retu...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `config_path`

Occurrences: 5

Context: ...t(     checkpoint_path, pytorch_dump_folder_path, config_path=None, dict_path=None, is_finetuned=True ):     ""...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `conv_layers`

Occurrences: 3

Context: ...dict.items():         is_used = False         if "conv_layers" in name:             load_conv_layer(           ...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `convert_wav2vec2_checkpoint`

Occurrences: 2

Context: ...ayer_type}.{weight_type}")   @torch.no_grad() def convert_wav2vec2_checkpoint(     checkpoint_path, pytorch_dump_folder_path, c...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `converted_ckpt`

Occurrences: 4

Context: ...te_dict["model"].pop("final_proj.0.bias")         converted_ckpt = os.path.join(data2vec_checkpoint_dir, "converte...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...s import reduce  import fairseq import torch from datasets import load_dataset  from transformers import Wav...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `dict_path`

Occurrences: 3

Context: ...path, pytorch_dump_folder_path, config_path=None, dict_path=None, is_finetuned=True ):     """     Copy/paste...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_out`

Occurrences: 1

Context: ...k), mask=False, features_only=True)[             "encoder_out"         ].transpose(0, 1)         our_output = h...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fairseq`

Occurrences: 4

Context: ...se import os from functools import reduce  import fairseq import torch from datasets import load_dataset  f...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fairseq_dict`

Occurrences: 2

Context: ..._model, is_headless):     unused_weights = []     fairseq_dict = fairseq_model.state_dict()      if not is_headl...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fairseq_model`

Occurrences: 2

Context: ...rom {full_name}.")   def recursively_load_weights(fairseq_model, hf_model, is_headless):     unused_weights = [] ...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `feature_extractor`

Occurrences: 8

Context: ...del.state_dict()      if not is_headless:         feature_extractor = hf_model.data2vec_audio.feature_extractor      ...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `feature_projection`

Occurrences: 3

Context: ...(__name__)  MAPPING = {     "post_extract_proj": "feature_projection.projection",     "models.0.layer_norm": "feature_...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `features_only`

Occurrences: 2

Context: ...s, padding_mask=(1 - attention_mask), mask=False, features_only=True)[             "encoder_out"         ].transp...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `feed_forward`

Occurrences: 2

Context: ...ayers.*.layer_norm",     "fc1": "encoder.layers.*.feed_forward.intermediate_dense",     "fc2": "encoder.layers.*...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...encoder.layers.*.feed_forward.output_dense",     "final_layer_norm": "encoder.layers.*.final_layer_norm",     "encod...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `final_proj`

Occurrences: 5

Context: ...nfig()      if not is_finetuned:         # Modify final_proj layer name         hf_wav2vec = Data2VecAudioMode...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...is not None:         config = Data2VecAudioConfig.from_pretrained(config_path)     else:         config = Data2VecA...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fsq_value`

Occurrences: 4

Context: ...mes, module)   def set_weights(full_name, module, fsq_value, hf_weight_path):     hf_weight = access_by_strin...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `full_name`

Occurrences: 14

Context: ..., ]   def set_recursively(hf_pointer, key, value, full_name, weight_type):     for attribute in key.split("."...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `functools`

Occurrences: 1

Context: ...c2 checkpoint."""  import argparse import os from functools import reduce  import fairseq import torch from d...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...l   logging.set_verbosity_info() logger = logging.get_logger(__name__)  MAPPING = {     "post_extract_proj": "...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_model`

Occurrences: 6

Context: ....")   def recursively_load_weights(fairseq_model, hf_model, is_headless):     unused_weights = []     fairse...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_pointer`

Occurrences: 10

Context: ...L_KEYS = [     "lm_head", ]   def set_recursively(hf_pointer, key, value, full_name, weight_type):     for att...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_shape`

Occurrences: 4

Context: ...tribute)      if weight_type is not None:         hf_shape = getattr(hf_pointer, weight_type).shape     else...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_value`

Occurrences: 3

Context: ...ht = access_by_string(module, hf_weight_path)     hf_value = hf_weight.data      if fsq_value.shape != hf_va...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_weight`

Occurrences: 3

Context: ...ull_name, module, fsq_value, hf_weight_path):     hf_weight = access_by_string(module, hf_weight_path)     hf...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_weight_path`

Occurrences: 3

Context: ...)   def set_weights(full_name, module, fsq_value, hf_weight_path):     hf_weight = access_by_string(module, hf_wei...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `https`

Occurrences: 1

Context: ...c_audio import Data2VecAudioConfig  # Copied from https://github.com/pytorch/fairseq/blob/main/examples/d...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `input_audio`

Occurrences: 2

Context: ...eech_asr_dummy", "clean", split="validation")     input_audio = [x["array"] for x in ds[:4]["audio"]]      inpu...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `input_values`

Occurrences: 8

Context: ...ut_audio, return_tensors="pt", padding=True)      input_values = inputs.input_values     attention_mask = inputs...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `intermediate_dense`

Occurrences: 1

Context: ..._norm",     "fc1": "encoder.layers.*.feed_forward.intermediate_dense",     "fc2": "encoder.layers.*.feed_forward.outpu...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `is_finetuned`

Occurrences: 5

Context: ...mp_folder_path, config_path=None, dict_path=None, is_finetuned=True ):     """     Copy/paste/tweak model's weig...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `is_headless`

Occurrences: 3

Context: ...recursively_load_weights(fairseq_model, hf_model, is_headless):     unused_weights = []     fairseq_dict = fair...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `is_used`

Occurrences: 5

Context: ... for name, value in fairseq_dict.items():         is_used = False         if "conv_layers" in name:        ...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...: "feature_projection.layer_norm",     "self_attn.k_proj": "encoder.layers.*.attention.k_proj",     "self_...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...vec(input_values, attention_mask=attention_mask)["last_hidden_state"]      print(our_output.shape, their_output.shape...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layer_id`

Occurrences: 4

Context: ...onv_layers.")[-1]     items = name.split(".")     layer_id = int(items[0])     type_id = int(items[1])      ...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layer_index`

Occurrences: 2

Context: ...    if "*" in mapped_key:                         layer_index = name.split(key)[0].split(".")[-2]              ...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layer_norm`

Occurrences: 8

Context: ...": "feature_projection.projection",     "models.0.layer_norm": "feature_projection.layer_norm",     "self_attn...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layer_results`

Occurrences: 1

Context: ...k), mask=False, features_only=True)[             "layer_results"         ][-1][0].transpose(0, 1)         our_out...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layer_type`

Occurrences: 5

Context: ... name.split(".")[-1]     if type_id == 0:         layer_type = "conv"     elif type_id == 2:         layer_typ...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 1

Context: ...v60")      ds = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")     input_audio = ...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ..._projection.layer_norm",     "w2v_encoder.proj": "lm_head",     "mask_emb": "masked_spec_embed", } TOP_LEVE...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load_conv_layer`

Occurrences: 2

Context: ...lse         if "conv_layers" in name:             load_conv_layer(                 name,                 value,    ...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load_data2vec`

Occurrences: 2

Context: ...        converted_ckpt = checkpoint_path      def load_data2vec(path):         model, _, _ = fairseq.checkpoint_u...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ... import fairseq import torch from datasets import load_dataset  from transformers import Wav2Vec2Processor, logg...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load_model_ensemble_and_task`

Occurrences: 1

Context: ...):         model, _, _ = fairseq.checkpoint_utils.load_model_ensemble_and_task([path])         return model[0].eval()      model...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load_pos_conv_layer`

Occurrences: 2

Context: ...True         elif "pos_conv" in name:             load_pos_conv_layer(                 name,                 value,    ...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mapped_key`

Occurrences: 9

Context: ...is_used = True         else:             for key, mapped_key in MAPPING.items():                 if not is_hea...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mask_emb`

Occurrences: 1

Context: ...er_norm",     "w2v_encoder.proj": "lm_head",     "mask_emb": "masked_spec_embed", } TOP_LEVEL_KEYS = [     "...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `masked_spec_embed`

Occurrences: 1

Context: ...  "w2v_encoder.proj": "lm_head",     "mask_emb": "masked_spec_embed", } TOP_LEVEL_KEYS = [     "lm_head", ]   def set...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `max_absolute_diff`

Occurrences: 3

Context: ...  print(our_output.shape, their_output.shape)     max_absolute_diff = torch.max(torch.abs(our_output - their_output))...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ....{layer_id}.{layer_type}.{weight_type}")   @torch.no_grad() def convert_wav2vec2_checkpoint(     checkpoint...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `not_finetuned`

Occurrences: 2

Context: ... to convert")     parser.add_argument(         "--not_finetuned", action="store_true", help="Whether the model to...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `our_output`

Occurrences: 6

Context: ...  "encoder_out"         ].transpose(0, 1)         our_output = hf_wav2vec(input_values, attention_mask=attenti...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...ncoder.layers.*.attention.q_proj",     "self_attn.out_proj": "encoder.layers.*.attention.out_proj",     "sel...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `output_dense`

Occurrences: 1

Context: ...dense",     "fc2": "encoder.layers.*.feed_forward.output_dense",     "final_layer_norm": "encoder.layers.*.final...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `output_string`

Occurrences: 2

Context: ...ed_ids = torch.argmax(our_output, dim=-1)         output_string = processor.batch_decode(pred_ids)          print...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `padding_mask`

Occurrences: 2

Context: ...        their_output = model(source=input_values, padding_mask=(1 - attention_mask), mask=False, features_only=T...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... fine-tuned model or not"     )     args = parser.parse_args()     convert_wav2vec2_checkpoint(         args.c...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pos_conv`

Occurrences: 2

Context: ...       )             is_used = True         elif "pos_conv" in name:             load_pos_conv_layer(       ...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pos_conv_embed`

Occurrences: 2

Context: ..._conv_embedding = hf_model.data2vec_audio.encoder.pos_conv_embed      else:         feature_extractor = hf_model.f...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pos_conv_embedding`

Occurrences: 3

Context: ...hf_model.data2vec_audio.feature_extractor         pos_conv_embedding = hf_model.data2vec_audio.encoder.pos_conv_embed ...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pos_conv_embeddings`

Occurrences: 2

Context: ...pe}")   def load_pos_conv_layer(full_name, value, pos_conv_embeddings, unused_weights):     name = full_name.split("pos...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `post_extract_proj`

Occurrences: 1

Context: ... = logging.get_logger(__name__)  MAPPING = {     "post_extract_proj": "feature_projection.projection",     "models.0....

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pred_ids`

Occurrences: 2

Context: ...attention_mask=attention_mask)["logits"]          pred_ids = torch.argmax(our_output, dim=-1)         output...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 6

Context: ...convert_wav2vec2_checkpoint(     checkpoint_path, pytorch_dump_folder_path, config_path=None, dict_path=None, is_finetuned=T...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ncoder.layers.*.attention.v_proj",     "self_attn.q_proj": "encoder.layers.*.attention.q_proj",     "self_...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `recursively_load_weights`

Occurrences: 2

Context: ...lse ''} was initialized from {full_name}.")   def recursively_load_weights(fairseq_model, hf_model, is_headless):     unused...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `reduce`

Occurrences: 2

Context: ...  import argparse import os from functools import reduce  import fairseq import torch from datasets import...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...4]["audio"]]      inputs = processor(input_audio, return_tensors="pt", padding=True)      input_values = inputs.in...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...Exception("Something went wRoNg")      hf_wav2vec.save_pretrained(pytorch_dump_folder_path)      if is_finetuned:  ...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...ayer_norm": "feature_projection.layer_norm",     "self_attn.k_proj": "encoder.layers.*.attention.k_proj",    ...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 1

Context: ...roj": "encoder.layers.*.attention.out_proj",     "self_attn_layer_norm": "encoder.layers.*.layer_norm",     "fc1": "enco...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `set_recursively`

Occurrences: 2

Context: ...bed", } TOP_LEVEL_KEYS = [     "lm_head", ]   def set_recursively(hf_pointer, key, value, full_name, weight_type): ...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...Data2VecAudioForCTC, Data2VecAudioModel   logging.set_verbosity_info() logger = logging.get_logger(__name__)  MAPPING ...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `set_weights`

Occurrences: 3

Context: ...)     return reduce(getattr, names, module)   def set_weights(full_name, module, fsq_value, hf_weight_path):   ...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 7

Context: ...sed_weights = []     fairseq_dict = fairseq_model.state_dict()      if not is_headless:         feature_extrac...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 1

Context: ....add_argument(         "--not_finetuned", action="store_true", help="Whether the model to convert is a fine-tu...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `their_output`

Occurrences: 5

Context: ...l()     model.eval()     if is_finetuned:         their_output = model(source=input_values, padding_mask=(1 - at...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 8

Context: ...om functools import reduce  import fairseq import torch from datasets import load_dataset  from transform...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...ort torch from datasets import load_dataset  from transformers import Wav2Vec2Processor, logging from transforme...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers.models.data2vec.configuration_data2vec_audio`

Occurrences: 1

Context: ...ansformers import Wav2Vec2Processor, logging from transformers.models.data2vec.configuration_data2vec_audio import Data2VecAudioConfig  # Copied from https:/...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers.models.data2vec.data2vec_audio`

Occurrences: 1

Context: ...n/examples/data2vec/models/data2vec_audio.py from transformers.models.data2vec.data2vec_audio import Data2VecAudioModel as Dummy  # noqa: F401 ...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers.models.data2vec.modeling_data2vec_audio`

Occurrences: 1

Context: ...rt Data2VecAudioModel as Dummy  # noqa: F401 from transformers.models.data2vec.modeling_data2vec_audio import Data2VecAudioForCTC, Data2VecAudioModel   ...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `type_id`

Occurrences: 5

Context: ... name.split(".")     layer_id = int(items[0])     type_id = int(items[1])      weight_type = name.split("."...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `unused_weights`

Occurrences: 9

Context: ...eights(fairseq_model, hf_model, is_headless):     unused_weights = []     fairseq_dict = fairseq_model.state_dict(...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ncoder.layers.*.attention.k_proj",     "self_attn.v_proj": "encoder.layers.*.attention.v_proj",     "self_...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weight_g`

Occurrences: 4

Context: ...nter.weight.data = value     elif weight_type == "weight_g":         hf_pointer.weight_g.data = value     el...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weight_proj`

Occurrences: 1

Context: ...                    # TODO: don't match quantizer.weight_proj                         weight_type = "weight"   ...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weight_type`

Occurrences: 21

Context: ...et_recursively(hf_pointer, key, value, full_name, weight_type):     for attribute in key.split("."):         hf...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weight_v`

Occurrences: 4

Context: ...er.weight_g.data = value     elif weight_type == "weight_v":         hf_pointer.weight_v.data = value     el...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...         state_dict = torch.load(checkpoint_path, weights_only=True)         state_dict["model"]["final_proj.wei...

[View in documentation](convert_data2vec_audio_original_pytorch_checkpoint_to_pytorch.py_docs.md)

