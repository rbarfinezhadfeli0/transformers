# Keywords: convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py

**File**: `src/transformers/models/speech_encoder_decoder/convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py`
**Keywords extracted**: 105

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument("--pytorch_dump_folder_...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model.")     parser.add_argument("--checkpoint_pa...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `SpeechEncoderDecoderConfig`

Occurrences: 2

Context: ...2Text2ForCausalLM,     Speech2Text2Tokenizer,     SpeechEncoderDecoderConfig,     SpeechEncoderDecoderModel,     Wav2Vec2Confi...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `SpeechEncoderDecoderModel`

Occurrences: 2

Context: ...xt2Tokenizer,     SpeechEncoderDecoderConfig,     SpeechEncoderDecoderModel,     Wav2Vec2Config,     Wav2Vec2FeatureExtractor...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 7

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--pytorch_dump_folder_path", default=None, type=...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `arg_overrides`

Occurrences: 1

Context: ...del_ensemble_and_task(         [checkpoint_path], arg_overrides={"data": "/".join(dict_path.split("/")[:-1])}    ...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...cense. """Convert Wav2Vec2 checkpoint."""  import argparse import json import os  import fairseq import torc...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `bos_token_id`

Occurrences: 2

Context: ...d_token_id"] = tokenizer.pad_token_id     config["bos_token_id"] = tokenizer.bos_token_id     config["eos_token_...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `checkpoint_path`

Occurrences: 4

Context: ...ch.no_grad() def convert_wav2vec2_checkpoint(     checkpoint_path,     pytorch_dump_folder_path,     dict_path,    ...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `checkpoint_utils`

Occurrences: 1

Context: ...ntion_mask=True,     )      model, _, _ = fairseq.checkpoint_utils.load_model_ensemble_and_task(         [checkpoint...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `conv_layers`

Occurrences: 12

Context: ...dict.items():         is_used = False         if "conv_layers" in name:             load_conv_layer(           ...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `convert_wav2vec2_checkpoint`

Occurrences: 2

Context: ...))))     return vocab_dict   @torch.no_grad() def convert_wav2vec2_checkpoint(     checkpoint_path,     pytorch_dump_folder_pat...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `create_vocab_dict`

Occurrences: 2

Context: ...data = emb.weight.data     return lin_layer   def create_vocab_dict(dict_path):     with open(dict_path, "r", encodin...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `decoder_config`

Occurrences: 2

Context: ...c2Config.from_pretrained(encoder_config_path)     decoder_config = Speech2Text2Config.from_pretrained(         dec...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `decoder_config_path`

Occurrences: 5

Context: ...path,     dict_path,     encoder_config_path,     decoder_config_path,     vocab_size,     num_decoder_layers, ):     "...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `decoder_layers`

Occurrences: 1

Context: ...      decoder_config_path, vocab_size=vocab_size, decoder_layers=num_decoder_layers, do_stable_layer_norm=True    ...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `dict_path`

Occurrences: 7

Context: ...data     return lin_layer   def create_vocab_dict(dict_path):     with open(dict_path, "r", encoding="utf-8")...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `do_normalize`

Occurrences: 1

Context: ...ling_rate=16000,         padding_value=0,         do_normalize=True,         return_attention_mask=True,     )  ...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `do_stable_layer_norm`

Occurrences: 1

Context: ...ze=vocab_size, decoder_layers=num_decoder_layers, do_stable_layer_norm=True     )      feature_extractor = Wav2Vec2Featu...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `emb_size`

Occurrences: 2

Context: ...   def make_linear_from_emb(emb):     vocab_size, emb_size = emb.weight.shape     lin_layer = nn.Linear(voca...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `embed_out`

Occurrences: 2

Context: ...t output linear layer     unexpected_keys.remove("embed_out")     hf_decoder.lm_head.weight = nn.Parameter(mo...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `enc_to_dec_proj`

Occurrences: 2

Context: ... False      # add projection layer     hf_wav2vec.enc_to_dec_proj.weight = nn.Parameter(projection_layer.weight)   ...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `encoder_config`

Occurrences: 2

Context: ...del's weights to transformers design.     """     encoder_config = Wav2Vec2Config.from_pretrained(encoder_config_p...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `encoder_config_path`

Occurrences: 5

Context: ...     pytorch_dump_folder_path,     dict_path,     encoder_config_path,     decoder_config_path,     vocab_size,     num...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `eos_token_id`

Occurrences: 2

Context: ...s_token_id"] = tokenizer.bos_token_id     config["eos_token_id"] = tokenizer.eos_token_id     config["tokenizer_...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `fairseq`

Occurrences: 3

Context: ...""  import argparse import json import os  import fairseq import torch from torch import nn  from transform...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `fairseq_dict`

Occurrences: 2

Context: ...seq_model, hf_model):     unused_weights = []     fairseq_dict = fairseq_model.state_dict()      feature_extract...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `fairseq_model`

Occurrences: 3

Context: ..._name}.")   def recursively_load_weights_wav2vec2(fairseq_model, hf_model):     unused_weights = []     fairseq_d...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `feat_extract_norm`

Occurrences: 1

Context: ...  unused_weights,                 hf_model.config.feat_extract_norm == "group",             )             is_used = T...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `feature_extractor`

Occurrences: 18

Context: ...   fairseq_dict = fairseq_model.state_dict()      feature_extractor = hf_model.feature_extractor      # if encoder ha...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `feature_extractor_type`

Occurrences: 1

Context: ...okenizer_class"] = "speech_to_text_2"     config["feature_extractor_type"] = "wav2vec2"      hf_wav2vec.config = SpeechEnc...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `feature_projection`

Occurrences: 2

Context: ...(__name__)  MAPPING = {     "post_extract_proj": "feature_projection.projection",     "encoder.pos_conv.0": "encoder.p...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `feature_size`

Occurrences: 1

Context: ...ure_extractor = Wav2Vec2FeatureExtractor(         feature_size=1,         sampling_rate=16000,         padding_v...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `feed_forward`

Occurrences: 2

Context: ...ayers.*.layer_norm",     "fc1": "encoder.layers.*.feed_forward.intermediate_dense",     "fc2": "encoder.layers.*...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...encoder.layers.*.feed_forward.output_dense",     "final_layer_norm": "encoder.layers.*.final_layer_norm",     "encod...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `final_proj`

Occurrences: 1

Context: ....codevectors",     "project_q": "project_q",     "final_proj": "project_hid",     "w2v_encoder.proj": "lm_head...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ...   hf_wav2vec.config = SpeechEncoderDecoderConfig.from_dict(config)      hf_wav2vec.save_pretrained(pytorch_d...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...sign.     """     encoder_config = Wav2Vec2Config.from_pretrained(encoder_config_path)     decoder_config = Speech2...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `full_name`

Occurrences: 14

Context: ..., ]   def set_recursively(hf_pointer, key, value, full_name, weight_type):     for attribute in key.split("."...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...)   logging.set_verbosity_info() logger = logging.get_logger(__name__)  MAPPING = {     "post_extract_proj": "...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `hf_decoder`

Occurrences: 4

Context: ..._weights_wav2vec2(model.encoder, hf_encoder)      hf_decoder = Speech2Text2ForCausalLM(decoder_config)     mis...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `hf_encoder`

Occurrences: 3

Context: ...val()      # set weights for wav2vec2 encoder     hf_encoder = Wav2Vec2Model(encoder_config)     projection_la...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `hf_model`

Occurrences: 4

Context: ... recursively_load_weights_wav2vec2(fairseq_model, hf_model):     unused_weights = []     fairseq_dict = fair...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `hf_pointer`

Occurrences: 10

Context: ...ct_q",     "project_hid", ]   def set_recursively(hf_pointer, key, value, full_name, weight_type):     for att...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `hf_shape`

Occurrences: 4

Context: ...tribute)      if weight_type is not None:         hf_shape = getattr(hf_pointer, weight_type).shape     else...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `intermediate_dense`

Occurrences: 1

Context: ..._norm",     "fc1": "encoder.layers.*.feed_forward.intermediate_dense",     "fc2": "encoder.layers.*.feed_forward.outpu...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `is_used`

Occurrences: 5

Context: ... for name, value in fairseq_dict.items():         is_used = False         if "conv_layers" in name:        ...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `json`

Occurrences: 4

Context: ...t Wav2Vec2 checkpoint."""  import argparse import json import os  import fairseq import torch from torch...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...0": "encoder.pos_conv_embed.conv",     "self_attn.k_proj": "encoder.layers.*.attention.k_proj",     "self_...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `layer_id`

Occurrences: 18

Context: ...onv_layers.")[-1]     items = name.split(".")     layer_id = int(items[0])     type_id = int(items[1])      ...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `layer_index`

Occurrences: 2

Context: ...    if "*" in mapped_key:                         layer_index = name.split(key)[0].split(".")[-2]              ...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `layer_norm`

Occurrences: 11

Context: ...j",     "self_attn_layer_norm": "encoder.layers.*.layer_norm",     "fc1": "encoder.layers.*.feed_forward.inter...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `lin_layer`

Occurrences: 3

Context: ...:     vocab_size, emb_size = emb.weight.shape     lin_layer = nn.Linear(vocab_size, emb_size, bias=False)    ...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...al_proj": "project_hid",     "w2v_encoder.proj": "lm_head",     "mask_emb": "masked_spec_embed", } TOP_LEVE...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `load_conv_layer`

Occurrences: 2

Context: ...lse         if "conv_layers" in name:             load_conv_layer(                 name,                 value,    ...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `load_model_ensemble_and_task`

Occurrences: 1

Context: ...    )      model, _, _ = fairseq.checkpoint_utils.load_model_ensemble_and_task(         [checkpoint_path], arg_overrides={"data"...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ..._keys, unexpected_keys = hf_decoder.model.decoder.load_state_dict(model.decoder.state_dict(), strict=False)      # ...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `make_linear_from_emb`

Occurrences: 1

Context: ...e:         unused_weights.append(full_name)   def make_linear_from_emb(emb):     vocab_size, emb_size = emb.weight.shape...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `mapped_key`

Occurrences: 5

Context: ...is_used = True         else:             for key, mapped_key in MAPPING.items():                 if key in nam...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `mask_emb`

Occurrences: 1

Context: ...ect_hid",     "w2v_encoder.proj": "lm_head",     "mask_emb": "masked_spec_embed", } TOP_LEVEL_KEYS = [     "...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `masked_spec_embed`

Occurrences: 1

Context: ...  "w2v_encoder.proj": "lm_head",     "mask_emb": "masked_spec_embed", } TOP_LEVEL_KEYS = [     "lm_head",     "quanti...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `missing_keys`

Occurrences: 2

Context: ...der = Speech2Text2ForCausalLM(decoder_config)     missing_keys, unexpected_keys = hf_decoder.model.decoder.load_...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ... num_words + 4))))     return vocab_dict   @torch.no_grad() def convert_wav2vec2_checkpoint(     checkpoint...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `num_decoder_layers`

Occurrences: 5

Context: ...ath,     decoder_config_path,     vocab_size,     num_decoder_layers, ):     """     Copy/paste/tweak model's weights ...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `num_words`

Occurrences: 2

Context: ...rds = [line.split(" ")[0] for line in lines]      num_words = len(words)      vocab_dict = {         "<s>": 0...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...ncoder.layers.*.attention.q_proj",     "self_attn.out_proj": "encoder.layers.*.attention.out_proj",     "sel...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `output_dense`

Occurrences: 1

Context: ...dense",     "fc2": "encoder.layers.*.feed_forward.output_dense",     "final_layer_norm": "encoder.layers.*.final...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ... config = hf_wav2vec.config.to_dict()     config["pad_token_id"] = tokenizer.pad_token_id     config["bos_token_...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `padding_value`

Occurrences: 1

Context: ...ture_size=1,         sampling_rate=16000,         padding_value=0,         do_normalize=True,         return_atte...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...lp="Number of decoder layers")      args = parser.parse_args()     convert_wav2vec2_checkpoint(         args.c...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `pos_conv`

Occurrences: 1

Context: ...j": "feature_projection.projection",     "encoder.pos_conv.0": "encoder.pos_conv_embed.conv",     "self_attn...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `pos_conv_embed`

Occurrences: 1

Context: ...n.projection",     "encoder.pos_conv.0": "encoder.pos_conv_embed.conv",     "self_attn.k_proj": "encoder.layers.*....

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `post_extract_proj`

Occurrences: 1

Context: ... = logging.get_logger(__name__)  MAPPING = {     "post_extract_proj": "feature_projection.projection",     "encoder.p...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `proj_weight`

Occurrences: 4

Context: ... # if encoder has different dim to decoder -> use proj_weight     proj_weight = None      for name, value in fa...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `project_hid`

Occurrences: 2

Context: ...     "project_q": "project_q",     "final_proj": "project_hid",     "w2v_encoder.proj": "lm_head",     "mask_em...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `project_q`

Occurrences: 3

Context: ...  "quantizer.vars": "quantizer.codevectors",     "project_q": "project_q",     "final_proj": "project_hid",  ...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `projection_layer`

Occurrences: 3

Context: ...   hf_encoder = Wav2Vec2Model(encoder_config)     projection_layer = recursively_load_weights_wav2vec2(model.encoder...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 8

Context: ...ert_wav2vec2_checkpoint(     checkpoint_path,     pytorch_dump_folder_path,     dict_path,     encoder_config_path,     deco...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ncoder.layers.*.attention.v_proj",     "self_attn.q_proj": "encoder.layers.*.attention.q_proj",     "self_...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `recursively_load_weights_wav2vec2`

Occurrences: 2

Context: ...lse ''} was initialized from {full_name}.")   def recursively_load_weights_wav2vec2(fairseq_model, hf_model):     unused_weights = []...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ...dding_value=0,         do_normalize=True,         return_attention_mask=True,     )      model, _, _ = fairseq.checkpoint...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `sampling_rate`

Occurrences: 1

Context: ...FeatureExtractor(         feature_size=1,         sampling_rate=16000,         padding_value=0,         do_normal...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...ch_dump_folder_path, "vocab.json"))     tokenizer.save_pretrained(pytorch_dump_folder_path)      config = hf_wav2ve...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ....pos_conv.0": "encoder.pos_conv_embed.conv",     "self_attn.k_proj": "encoder.layers.*.attention.k_proj",    ...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 1

Context: ...roj": "encoder.layers.*.attention.out_proj",     "self_attn_layer_norm": "encoder.layers.*.layer_norm",     "fc1": "enco...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `set_recursively`

Occurrences: 2

Context: ...ors",     "project_q",     "project_hid", ]   def set_recursively(hf_pointer, key, value, full_name, weight_type): ...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...ctor,     Wav2Vec2Model,     logging, )   logging.set_verbosity_info() logger = logging.get_logger(__name__)  MAPPING ...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 2

Context: ...sed_weights = []     fairseq_dict = fairseq_model.state_dict()      feature_extractor = hf_model.feature_extra...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...ncoder, decoder=hf_decoder)     hf_wav2vec.config.tie_word_embeddings = False      # add projection layer     hf_wav2ve...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ...dump_folder_path)      config = hf_wav2vec.config.to_dict()     config["pad_token_id"] = tokenizer.pad_toke...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ...s_token_id"] = tokenizer.eos_token_id     config["tokenizer_class"] = "speech_to_text_2"     config["feature_extrac...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `torch`

Occurrences: 3

Context: ...arse import json import os  import fairseq import torch from torch import nn  from transformers import ( ...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...t fairseq import torch from torch import nn  from transformers import (     Speech2Text2Config,     Speech2Text2...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `type_id`

Occurrences: 4

Context: ... name.split(".")     layer_id = int(items[0])     type_id = int(items[1])      if type_id == 0:         if ...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `unexpected_keys`

Occurrences: 3

Context: ...ext2ForCausalLM(decoder_config)     missing_keys, unexpected_keys = hf_decoder.model.decoder.load_state_dict(model....

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `unused_weights`

Occurrences: 6

Context: ...ad_weights_wav2vec2(fairseq_model, hf_model):     unused_weights = []     fairseq_dict = fairseq_model.state_dict(...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `use_group_norm`

Occurrences: 3

Context: ...l_name, value, feature_extractor, unused_weights, use_group_norm):     name = full_name.split("conv_layers.")[-1] ...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ncoder.layers.*.attention.k_proj",     "self_attn.v_proj": "encoder.layers.*.attention.v_proj",     "self_...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `vocab_dict`

Occurrences: 5

Context: ...r line in lines]      num_words = len(words)      vocab_dict = {         "<s>": 0,         "<pad>": 1,        ...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...d(full_name)   def make_linear_from_emb(emb):     vocab_size, emb_size = emb.weight.shape     lin_layer = nn.L...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `weight_g`

Occurrences: 4

Context: ...nter.weight.data = value     elif weight_type == "weight_g":         hf_pointer.weight_g.data = value     el...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `weight_proj`

Occurrences: 3

Context: ...: "feature_projection.layer_norm",     "quantizer.weight_proj": "quantizer.weight_proj",     "quantizer.vars": ...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `weight_type`

Occurrences: 17

Context: ...et_recursively(hf_pointer, key, value, full_name, weight_type):     for attribute in key.split("."):         hf...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `weight_v`

Occurrences: 4

Context: ...er.weight_g.data = value     elif weight_type == "weight_v":         hf_pointer.weight_v.data = value     el...

[View in documentation](convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

