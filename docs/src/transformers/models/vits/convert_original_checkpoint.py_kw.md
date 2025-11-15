# Keywords: convert_original_checkpoint.py

**File**: `src/transformers/models/vits/convert_original_checkpoint.py`
**Keywords extracted**: 105

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument("--checkpoint_path", de...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `NamedTemporaryFile`

Occurrences: 1

Context: ...s[0]         phonemize = False      with tempfile.NamedTemporaryFile() as tf:         with open(tf.name, "w", encoding...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model."     )     parser.add_argument(         "-...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...1)      if hf_shape != value.shape:         raise ValueError(             f"Shape of hf {key + '.' + weight_ty...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `VitsConfig`

Occurrences: 3

Context: ... import hf_hub_download  from transformers import VitsConfig, VitsModel, VitsTokenizer, logging   logging.set_...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `VitsModel`

Occurrences: 2

Context: ...ub_download  from transformers import VitsConfig, VitsModel, VitsTokenizer, logging   logging.set_verbosity_i...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `VitsTokenizer`

Occurrences: 2

Context: ...  from transformers import VitsConfig, VitsModel, VitsTokenizer, logging   logging.set_verbosity_info() logger = ...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `add_argument`

Occurrences: 8

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--checkpoint_path", default=None, type=str, help...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `apply_weight_norm`

Occurrences: 1

Context: ...     model = VitsModel(config)      model.decoder.apply_weight_norm()      orig_checkpoint = torch.load(checkpoint_pa...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...e License. """Convert VITS checkpoint."""  import argparse import json import tempfile  import torch from hu...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `attn_layers`

Occurrences: 6

Context: ...: "text_encoder.embed_tokens",     "enc_p.encoder.attn_layers.*.conv_k": "text_encoder.encoder.layers.*.attenti...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `checkpoint_path`

Occurrences: 7

Context: ...ert_checkpoint(     pytorch_dump_folder_path,     checkpoint_path=None,     config_path=None,     vocab_path=None, ...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `cond_layer`

Occurrences: 4

Context: ...wavenet.res_skip_layers.3",     "flow.flows.*.enc.cond_layer": "flow.flows.*.wavenet.cond_layer",  # num_speak...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `config_file`

Occurrences: 2

Context: ...subfolder=f"models/{language}",         )         config_file = hf_hub_download(             repo_id="facebook/...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `config_path`

Occurrences: 5

Context: ...h_dump_folder_path,     checkpoint_path=None,     config_path=None,     vocab_path=None,     language=None,    ...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `conv_dds`

Occurrences: 42

Context: ...,     "dp.convs.convs_sep.*": "duration_predictor.conv_dds.convs_dilated.*",     "dp.convs.convs_1x1.*": "du...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `conv_k`

Occurrences: 1

Context: ...r.embed_tokens",     "enc_p.encoder.attn_layers.*.conv_k": "text_encoder.encoder.layers.*.attention.k_proj...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `conv_o`

Occurrences: 1

Context: ...tention.q_proj",     "enc_p.encoder.attn_layers.*.conv_o": "text_encoder.encoder.layers.*.attention.out_pr...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `conv_post`

Occurrences: 3

Context: ...eakers > 1     "flow.flows.*.post": "flow.flows.*.conv_post", } MAPPING_GENERATOR = {     "dec.conv_pre": "de...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `conv_pre`

Occurrences: 7

Context: ...N_PREDICTOR = {     "dp.pre": "duration_predictor.conv_pre",     "dp.proj": "duration_predictor.conv_proj", ...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `conv_proj`

Occurrences: 4

Context: ...tor.conv_pre",     "dp.proj": "duration_predictor.conv_proj",     "dp.convs.convs_sep.*": "duration_predictor...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `conv_q`

Occurrences: 1

Context: ...tention.v_proj",     "enc_p.encoder.attn_layers.*.conv_q": "text_encoder.encoder.layers.*.attention.q_proj...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `conv_v`

Occurrences: 1

Context: ...tention.k_proj",     "enc_p.encoder.attn_layers.*.conv_v": "text_encoder.encoder.layers.*.attention.v_proj...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `convert_checkpoint`

Occurrences: 2

Context: ...eights: {unused_weights}")   @torch.no_grad() def convert_checkpoint(     pytorch_dump_folder_path,     checkpoint_pat...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `convs_dilated`

Occurrences: 8

Context: ....convs.convs_sep.*": "duration_predictor.conv_dds.convs_dilated.*",     "dp.convs.convs_1x1.*": "duration_predict...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `convs_pointwise`

Occurrences: 8

Context: ....convs.convs_1x1.*": "duration_predictor.conv_dds.convs_pointwise.*",     "dp.convs.norms_1.*.gamma": "duration_pre...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `convs_sep`

Occurrences: 8

Context: ...j": "duration_predictor.conv_proj",     "dp.convs.convs_sep.*": "duration_predictor.conv_dds.convs_dilated.*"...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `duration_predictor`

Occurrences: 63

Context: ..._STOCHASTIC_DURATION_PREDICTOR = {     "dp.pre": "duration_predictor.conv_pre",     "dp.proj": "duration_predictor.con...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `emb_g`

Occurrences: 1

Context: ..._GENERATOR,     **MAPPING_POSTERIOR_ENCODER,     "emb_g": "embed_speaker",  # num_speakers > 1 } TOP_LEVE...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `emb_rel_k`

Occurrences: 2

Context: ...ntion.out_proj",     "enc_p.encoder.attn_layers.*.emb_rel_k": "text_encoder.encoder.layers.*.attention.emb_re...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `emb_rel_v`

Occurrences: 2

Context: ...tion.emb_rel_k",     "enc_p.encoder.attn_layers.*.emb_rel_v": "text_encoder.encoder.layers.*.attention.emb_re...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `embed_speaker`

Occurrences: 1

Context: ...R,     **MAPPING_POSTERIOR_ENCODER,     "emb_g": "embed_speaker",  # num_speakers > 1 } TOP_LEVEL_KEYS = [] IGNOR...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...G_TEXT_ENCODER = {     "enc_p.emb": "text_encoder.embed_tokens",     "enc_p.encoder.attn_layers.*.conv_k": "text...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `enc_p`

Occurrences: 14

Context: ...mers.models.vits")  MAPPING_TEXT_ENCODER = {     "enc_p.emb": "text_encoder.embed_tokens",     "enc_p.enc...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `enc_q`

Occurrences: 5

Context: ...speakers > 1 } MAPPING_POSTERIOR_ENCODER = {     "enc_q.pre": "posterior_encoder.conv_pre",     "enc_q.en...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `ensure_ascii`

Occurrences: 1

Context: ...son.dumps(symbol_to_id, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          tokenizer = VitsTokenizer...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `fairseq_dict`

Occurrences: 2

Context: ...e     return False   def recursively_load_weights(fairseq_dict, hf_model):     unused_weights = []      for name...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `feed_forward`

Occurrences: 2

Context: ..._layers.*.conv_1": "text_encoder.encoder.layers.*.feed_forward.conv_1",     "enc_p.encoder.ffn_layers.*.conv_2":...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `ffn_layers`

Occurrences: 2

Context: ...der.layers.*.layer_norm.bias",     "enc_p.encoder.ffn_layers.*.conv_1": "text_encoder.encoder.layers.*.feed_fo...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...layers_2.*.gamma": "text_encoder.encoder.layers.*.final_layer_norm.weight",     "enc_p.encoder.norm_layers_2.*.beta"...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...fig_path is not None:         config = VitsConfig.from_pretrained(config_path)     else:         config = VitsConfi...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `full_name`

Occurrences: 3

Context: ... []   def set_recursively(hf_pointer, key, value, full_name, weight_type):     for attribute in key.split("."...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger("transformers.models.vits")  MAPPING_TEXT_ENCODER...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `hf_hub_download`

Occurrences: 4

Context: ...empfile  import torch from huggingface_hub import hf_hub_download  from transformers import VitsConfig, VitsModel, ...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `hf_model`

Occurrences: 2

Context: ...alse   def recursively_load_weights(fairseq_dict, hf_model):     unused_weights = []      for name, value in...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `hf_pointer`

Occurrences: 13

Context: ..._KEYS = [] IGNORE_KEYS = []   def set_recursively(hf_pointer, key, value, full_name, weight_type):     for att...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `hf_shape`

Occurrences: 4

Context: ...tribute)      if weight_type is not None:         hf_shape = getattr(hf_pointer, weight_type).shape     else...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...se import json import tempfile  import torch from huggingface_hub import hf_hub_download  from transformers import ...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `ignore_keys`

Occurrences: 2

Context: ...zed from {full_name}.")   def should_ignore(name, ignore_keys):     for key in ignore_keys:         if key.ends...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `in_layers`

Occurrences: 10

Context: ...": "flow.flows.*.conv_pre",     "flow.flows.*.enc.in_layers.0": "flow.flows.*.wavenet.in_layers.0",     "flow...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `is_uroman`

Occurrences: 5

Context: ...ead()             hps = json.loads(data)          is_uroman = hps["data"]["training_files"].split(".")[-1] ==...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `is_used`

Occurrences: 3

Context: ...name} was ignored")             continue          is_used = False         for key, mapped_key in MAPPING.it...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `json`

Occurrences: 6

Context: ...nvert VITS checkpoint."""  import argparse import json import tempfile  import torch from huggingface_hu...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...conv_k": "text_encoder.encoder.layers.*.attention.k_proj",     "enc_p.encoder.attn_layers.*.conv_v": "text...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `layer_index`

Occurrences: 8

Context: ...if mapped_key.endswith(".*"):                     layer_index = name.split(key)[-1].split(".")[0]              ...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ...layers_1.*.gamma": "text_encoder.encoder.layers.*.layer_norm.weight",     "enc_p.encoder.norm_layers_1.*.beta"...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `log_scale`

Occurrences: 2

Context: ...   "dp.flows.0.logs": "duration_predictor.flows.0.log_scale",     "dp.flows.0.m": "duration_predictor.flows.0...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...    orig_checkpoint = torch.load(checkpoint_path, map_location=torch.device("cpu"), weights_only=True)     recur...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `mapped_key`

Occurrences: 11

Context: ...ontinue          is_used = False         for key, mapped_key in MAPPING.items():             if key.endswith("...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...ing(f"Unused weights: {unused_weights}")   @torch.no_grad() def convert_checkpoint(     pytorch_dump_folder...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `num_batches_tracked`

Occurrences: 4

Context: ...running_var.data = value     elif weight_type == "num_batches_tracked":         hf_pointer.num_batches_tracked.data = v...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `num_speakers`

Occurrences: 11

Context: ...as",     "dp.cond": "duration_predictor.cond",  # num_speakers > 1 } MAPPING_FLOW = {     "flow.flows.*.pre": "f...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `orig_checkpoint`

Occurrences: 2

Context: ...nfig)      model.decoder.apply_weight_norm()      orig_checkpoint = torch.load(checkpoint_path, map_location=torch....

[View in documentation](convert_original_checkpoint.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...conv_o": "text_encoder.encoder.layers.*.attention.out_proj",     "enc_p.encoder.attn_layers.*.emb_rel_k": "t...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...nguage, phonemize=phonemize, is_uroman=is_uroman, pad_token=_pad)      config.vocab_size = len(symbols)     m...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...n the Hugging Face hub."     )      args = parser.parse_args()     convert_checkpoint(         args.pytorch_du...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `post_conv_dds`

Occurrences: 6

Context: ... "dp.post_convs.convs_sep.*": "duration_predictor.post_conv_dds.convs_dilated.*",     "dp.post_convs.convs_1x1.*"...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `post_conv_pre`

Occurrences: 1

Context: ...2.2.bias",     "dp.post_pre": "duration_predictor.post_conv_pre",     "dp.post_proj": "duration_predictor.post_co...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `post_conv_proj`

Occurrences: 1

Context: ...onv_pre",     "dp.post_proj": "duration_predictor.post_conv_proj",     "dp.post_convs.convs_sep.*": "duration_pred...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `post_convs`

Occurrences: 6

Context: ...oj": "duration_predictor.post_conv_proj",     "dp.post_convs.convs_sep.*": "duration_predictor.post_conv_dds.c...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `post_flows`

Occurrences: 45

Context: ..._predictor.post_conv_dds.norms_2.*.bias",     "dp.post_flows.0.logs": "duration_predictor.post_flows.0.log_sca...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `post_pre`

Occurrences: 1

Context: ...edictor.flows.*.conv_dds.norms_2.2.bias",     "dp.post_pre": "duration_predictor.post_conv_pre",     "dp.pos...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `post_proj`

Occurrences: 1

Context: ...pre": "duration_predictor.post_conv_pre",     "dp.post_proj": "duration_predictor.post_conv_proj",     "dp.po...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `posterior_encoder`

Occurrences: 5

Context: ...} MAPPING_POSTERIOR_ENCODER = {     "enc_q.pre": "posterior_encoder.conv_pre",     "enc_q.enc.in_layers.*": "posterio...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `push_to_hub`

Occurrences: 4

Context: ... print("Pushing to the hub...")         tokenizer.push_to_hub(repo_id)         model.push_to_hub(repo_id)   if ...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 5

Context: ...")   @torch.no_grad() def convert_checkpoint(     pytorch_dump_folder_path,     checkpoint_path=None,     config_path=None, ...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...conv_q": "text_encoder.encoder.layers.*.attention.q_proj",     "enc_p.encoder.attn_layers.*.conv_o": "text...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `recursively_load_weights`

Occurrences: 2

Context: ...e:             return True     return False   def recursively_load_weights(fairseq_dict, hf_model):     unused_weights = [] ...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `remove_weight_norm`

Occurrences: 1

Context: ...ig_checkpoint["model"], model)      model.decoder.remove_weight_norm()      model.save_pretrained(pytorch_dump_folder_...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `repo_id`

Occurrences: 7

Context: ...   num_speakers=None,     sampling_rate=None,     repo_id=None, ):     """     Copy/paste/tweak model's wei...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `res_skip_layers`

Occurrences: 10

Context: ...ows.*.wavenet.in_layers.3",     "flow.flows.*.enc.res_skip_layers.0": "flow.flows.*.wavenet.res_skip_layers.0",    ...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `running_mean`

Occurrences: 4

Context: ...ointer.bias.data = value     elif weight_type == "running_mean":         hf_pointer.running_mean.data = value   ...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `running_var`

Occurrences: 4

Context: ...unning_mean.data = value     elif weight_type == "running_var":         hf_pointer.running_var.data = value    ...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `sampling_rate`

Occurrences: 6

Context: ...ne,     language=None,     num_speakers=None,     sampling_rate=None,     repo_id=None, ):     """     Copy/paste...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...    model.decoder.remove_weight_norm()      model.save_pretrained(pytorch_dump_folder_path)     tokenizer.save_pret...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `set_recursively`

Occurrences: 2

Context: ... > 1 } TOP_LEVEL_KEYS = [] IGNORE_KEYS = []   def set_recursively(hf_pointer, key, value, full_name, weight_type): ...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...nfig, VitsModel, VitsTokenizer, logging   logging.set_verbosity_info() logger = logging.get_logger("transformers.model...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `should_ignore`

Occurrences: 2

Context: ...se '')} was initialized from {full_name}.")   def should_ignore(name, ignore_keys):     for key in ignore_keys:  ...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `sort_keys`

Occurrences: 1

Context: ...       f.write(json.dumps(symbol_to_id, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          tokeni...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `speaker_embedding_size`

Occurrences: 1

Context: ...config.num_speakers = num_speakers         config.speaker_embedding_size = 256      if sampling_rate:         config.sampl...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `symbol_to_id`

Occurrences: 3

Context: ... + _punctuation + _letters + _letters_ipa         symbol_to_id = {s: i for i, s in enumerate(symbols)}         p...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...heckpoint."""  import argparse import json import tempfile  import torch from huggingface_hub import hf_hub_...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `text_encoder`

Occurrences: 14

Context: ...its")  MAPPING_TEXT_ENCODER = {     "enc_p.emb": "text_encoder.embed_tokens",     "enc_p.encoder.attn_layers.*.c...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `torch`

Occurrences: 4

Context: ...port argparse import json import tempfile  import torch from huggingface_hub import hf_hub_download  from...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `training_files`

Occurrences: 1

Context: ...son.loads(data)          is_uroman = hps["data"]["training_files"].split(".")[-1] == "uroman"         if is_uroman...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...from huggingface_hub import hf_hub_download  from transformers import VitsConfig, VitsModel, VitsTokenizer, logg...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `unused_weights`

Occurrences: 3

Context: ...rsively_load_weights(fairseq_dict, hf_model):     unused_weights = []      for name, value in fairseq_dict.items()...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...conv_v": "text_encoder.encoder.layers.*.attention.v_proj",     "enc_p.encoder.attn_layers.*.conv_q": "text...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `vocab_path`

Occurrences: 6

Context: ...  checkpoint_path=None,     config_path=None,     vocab_path=None,     language=None,     num_speakers=None,  ...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ... is_uroman=is_uroman, pad_token=_pad)      config.vocab_size = len(symbols)     model = VitsModel(config)     ...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `weight_g`

Occurrences: 4

Context: ...nter.weight.data = value     elif weight_type == "weight_g":         hf_pointer.weight_g.data = value     el...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `weight_type`

Occurrences: 23

Context: ...et_recursively(hf_pointer, key, value, full_name, weight_type):     for attribute in key.split("."):         hf...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `weight_v`

Occurrences: 4

Context: ...er.weight_g.data = value     elif weight_type == "weight_v":         hf_pointer.weight_v.data = value     el...

[View in documentation](convert_original_checkpoint.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...heckpoint_path, map_location=torch.device("cpu"), weights_only=True)     recursively_load_weights(orig_checkpoin...

[View in documentation](convert_original_checkpoint.py_docs.md)

