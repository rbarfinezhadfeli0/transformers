# Keywords: convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py

**File**: `src/transformers/models/speech_encoder_decoder/convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py`
**Keywords extracted**: 105

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument("--pytorch_dump_folder_...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model.")     parser.add_argument("--checkpoint_pa...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `SpeechEncoderDecoderConfig`

Occurrences: 2

Context: ...nizer,     MBartConfig,     MBartForCausalLM,     SpeechEncoderDecoderConfig,     SpeechEncoderDecoderModel,     Wav2Vec2Confi...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `SpeechEncoderDecoderModel`

Occurrences: 2

Context: ...tForCausalLM,     SpeechEncoderDecoderConfig,     SpeechEncoderDecoderModel,     Wav2Vec2Config,     Wav2Vec2FeatureExtractor...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `adapter_kernel_size`

Occurrences: 6

Context: ...th,     decoder_config_path,     add_adapter,     adapter_kernel_size,     adapter_stride,     decoder_start_token_id, ...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `adapter_stride`

Occurrences: 6

Context: ...th,     add_adapter,     adapter_kernel_size,     adapter_stride,     decoder_start_token_id,     encoder_output_d...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `add_adapter`

Occurrences: 5

Context: ...encoder_config_path,     decoder_config_path,     add_adapter,     adapter_kernel_size,     adapter_stride,    ...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 11

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--pytorch_dump_folder_path", default=None, type=...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `arg_overrides`

Occurrences: 1

Context: ...mble_and_task(         [checkpoint_path],         arg_overrides={             "config_yaml": config_yaml_path,   ...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...cense. """Convert Wav2Vec2 checkpoint."""  import argparse  import fairseq import torch from torch import nn...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `bos_token_id`

Occurrences: 2

Context: ...d_token_id"] = tokenizer.pad_token_id     config["bos_token_id"] = tokenizer.bos_token_id     config["eos_token_...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `checkpoint_path`

Occurrences: 5

Context: ...ch.no_grad() def convert_wav2vec2_checkpoint(     checkpoint_path,     pytorch_dump_folder_path,     dict_path,    ...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `checkpoint_utils`

Occurrences: 1

Context: ...path)      # load model     model, _, _ = fairseq.checkpoint_utils.load_model_ensemble_and_task(         [checkpoint...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `config_yaml`

Occurrences: 1

Context: ...point_path],         arg_overrides={             "config_yaml": config_yaml_path,             "data": "/".join(...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `config_yaml_path`

Occurrences: 4

Context: ...     pytorch_dump_folder_path,     dict_path,     config_yaml_path,     encoder_config_path,     decoder_config_path...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `conv_layers`

Occurrences: 12

Context: ...dict.items():         is_used = False         if "conv_layers" in name:             load_conv_layer(           ...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `convert_wav2vec2_checkpoint`

Occurrences: 2

Context: ....data     return lin_layer   @torch.no_grad() def convert_wav2vec2_checkpoint(     checkpoint_path,     pytorch_dump_folder_pat...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `decoder_config`

Occurrences: 2

Context: ... output_hidden_size=encoder_output_dim,     )     decoder_config = MBartConfig.from_pretrained(decoder_config_path...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `decoder_config_path`

Occurrences: 5

Context: ...   config_yaml_path,     encoder_config_path,     decoder_config_path,     add_adapter,     adapter_kernel_size,     ad...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `decoder_start_token_id`

Occurrences: 4

Context: ...     adapter_kernel_size,     adapter_stride,     decoder_start_token_id,     encoder_output_dim, ):     """     Copy/past...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `dict_path`

Occurrences: 5

Context: ...heckpoint_path,     pytorch_dump_folder_path,     dict_path,     config_yaml_path,     encoder_config_path,  ...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `emb_size`

Occurrences: 2

Context: ...   def make_linear_from_emb(emb):     vocab_size, emb_size = emb.weight.shape     lin_layer = nn.Linear(voca...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `encoder_config`

Occurrences: 2

Context: ...ansformers design.     """     # load configs     encoder_config = Wav2Vec2Config.from_pretrained(         encoder...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `encoder_config_path`

Occurrences: 6

Context: ...er_path,     dict_path,     config_yaml_path,     encoder_config_path,     decoder_config_path,     add_adapter,     ad...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `encoder_output_dim`

Occurrences: 5

Context: ...  adapter_stride,     decoder_start_token_id,     encoder_output_dim, ):     """     Copy/paste/tweak model's weights ...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...s_token_id"] = tokenizer.bos_token_id     config["eos_token_id"] = tokenizer.eos_token_id     config["tokenizer_...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `fairseq`

Occurrences: 3

Context: ... Wav2Vec2 checkpoint."""  import argparse  import fairseq import torch from torch import nn  from transform...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `fairseq_dict`

Occurrences: 2

Context: ...seq_model, hf_model):     unused_weights = []     fairseq_dict = fairseq_model.state_dict()      feature_extract...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `fairseq_model`

Occurrences: 2

Context: ..._name}.")   def recursively_load_weights_wav2vec2(fairseq_model, hf_model):     unused_weights = []     fairseq_d...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `feat_extract_norm`

Occurrences: 1

Context: ...  unused_weights,                 hf_model.config.feat_extract_norm == "group",             )             is_used = T...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `feature_extractor`

Occurrences: 18

Context: ...   fairseq_dict = fairseq_model.state_dict()      feature_extractor = hf_model.feature_extractor     adapter = hf_mod...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `feature_extractor_type`

Occurrences: 1

Context: ...config["tokenizer_class"] = "mbart50"     config["feature_extractor_type"] = "wav2vec2"      config["decoder_start_token_i...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `feature_projection`

Occurrences: 2

Context: ...(__name__)  MAPPING = {     "post_extract_proj": "feature_projection.projection",     "encoder.pos_conv.0": "encoder.p...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `feed_forward`

Occurrences: 2

Context: ...ayers.*.layer_norm",     "fc1": "encoder.layers.*.feed_forward.intermediate_dense",     "fc2": "encoder.layers.*...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...encoder.layers.*.feed_forward.output_dense",     "final_layer_norm": "encoder.layers.*.final_layer_norm",     "encod...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `final_proj`

Occurrences: 1

Context: ....codevectors",     "project_q": "project_q",     "final_proj": "project_hid",     "w2v_encoder.proj": "lm_head...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `forced_bos_token_id`

Occurrences: 1

Context: ...t_token_id"] = tokenizer.eos_token_id     config["forced_bos_token_id"] = 250004     config["forced_eos_token_id"] = to...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `forced_eos_token_id`

Occurrences: 1

Context: ...onfig["forced_bos_token_id"] = 250004     config["forced_eos_token_id"] = tokenizer.eos_token_id      hf_wav2vec.config...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ...   hf_wav2vec.config = SpeechEncoderDecoderConfig.from_dict(config)      hf_wav2vec.save_pretrained(pytorch_d...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ... load configs     encoder_config = Wav2Vec2Config.from_pretrained(         encoder_config_path,         add_adapter...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `full_name`

Occurrences: 30

Context: ..., ]   def set_recursively(hf_pointer, key, value, full_name, weight_type):     for attribute in key.split("."...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...)   logging.set_verbosity_info() logger = logging.get_logger(__name__)  MAPPING = {     "post_extract_proj": "...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `hf_decoder`

Occurrences: 3

Context: ...oder, hf_encoder)      # load decoder weights     hf_decoder = MBartForCausalLM(decoder_config)     missing_ke...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `hf_encoder`

Occurrences: 3

Context: ...True)      # set weights for wav2vec2 encoder     hf_encoder = Wav2Vec2Model(encoder_config)      recursively_...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `hf_model`

Occurrences: 5

Context: ... recursively_load_weights_wav2vec2(fairseq_model, hf_model):     unused_weights = []     fairseq_dict = fair...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `hf_pointer`

Occurrences: 10

Context: ...ct_q",     "project_hid", ]   def set_recursively(hf_pointer, key, value, full_name, weight_type):     for att...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `hf_shape`

Occurrences: 4

Context: ...tribute)      if weight_type is not None:         hf_shape = getattr(hf_pointer, weight_type).shape     else...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `intermediate_dense`

Occurrences: 1

Context: ..._norm",     "fc1": "encoder.layers.*.feed_forward.intermediate_dense",     "fc2": "encoder.layers.*.feed_forward.outpu...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `is_used`

Occurrences: 5

Context: ... for name, value in fairseq_dict.items():         is_used = False         if "conv_layers" in name:        ...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...0": "encoder.pos_conv_embed.conv",     "self_attn.k_proj": "encoder.layers.*.attention.k_proj",     "self_...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `layer_id`

Occurrences: 29

Context: ...onv_layers.")[-1]     items = name.split(".")     layer_id = int(items[0])     type_id = int(items[1])      ...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `layer_index`

Occurrences: 2

Context: ...    if "*" in mapped_key:                         layer_index = name.split(key)[0].split(".")[-2]              ...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `layer_norm`

Occurrences: 11

Context: ...j",     "self_attn_layer_norm": "encoder.layers.*.layer_norm",     "fc1": "encoder.layers.*.feed_forward.inter...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `lin_layer`

Occurrences: 3

Context: ...:     vocab_size, emb_size = emb.weight.shape     lin_layer = nn.Linear(vocab_size, emb_size, bias=False)    ...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ...al_proj": "project_hid",     "w2v_encoder.proj": "lm_head",     "mask_emb": "masked_spec_embed", } TOP_LEVE...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `load_adapter`

Occurrences: 2

Context: ...w2v_encoder.proj.", "w2v_proj_ln."]):             load_adapter(name, value, adapter, unused_weights)            ...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `load_conv_layer`

Occurrences: 2

Context: ...lse         if "conv_layers" in name:             load_conv_layer(                 name,                 value,    ...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `load_model_ensemble_and_task`

Occurrences: 1

Context: ... model     model, _, _ = fairseq.checkpoint_utils.load_model_ensemble_and_task(         [checkpoint_path],         arg_overrides...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `load_pretrained_decoder_from`

Occurrences: 1

Context: ...        "w2v_path": checkpoint_path,             "load_pretrained_decoder_from": None,         },     )     model = model[0].eva...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ..._keys, unexpected_keys = hf_decoder.model.decoder.load_state_dict(model.decoder.state_dict(), strict=False)     log...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `make_linear_from_emb`

Occurrences: 1

Context: ...e:         unused_weights.append(full_name)   def make_linear_from_emb(emb):     vocab_size, emb_size = emb.weight.shape...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `mapped_key`

Occurrences: 5

Context: ...is_used = True         else:             for key, mapped_key in MAPPING.items():                 if key in nam...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `mask_emb`

Occurrences: 1

Context: ...ect_hid",     "w2v_encoder.proj": "lm_head",     "mask_emb": "masked_spec_embed", } TOP_LEVEL_KEYS = [     "...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `masked_spec_embed`

Occurrences: 1

Context: ...  "w2v_encoder.proj": "lm_head",     "mask_emb": "masked_spec_embed", } TOP_LEVEL_KEYS = [     "lm_head",     "quanti...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `missing_keys`

Occurrences: 2

Context: ...hf_decoder = MBartForCausalLM(decoder_config)     missing_keys, unexpected_keys = hf_decoder.model.decoder.load_...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...a = emb.weight.data     return lin_layer   @torch.no_grad() def convert_wav2vec2_checkpoint(     checkpoint...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...ncoder.layers.*.attention.q_proj",     "self_attn.out_proj": "encoder.layers.*.attention.out_proj",     "sel...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `output_dense`

Occurrences: 1

Context: ...dense",     "fc2": "encoder.layers.*.feed_forward.output_dense",     "final_layer_norm": "encoder.layers.*.final...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `output_hidden_size`

Occurrences: 1

Context: ...er_kernel_size,         token_token=True,         output_hidden_size=encoder_output_dim,     )     decoder_config = MB...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ... config = hf_wav2vec.config.to_dict()     config["pad_token_id"] = tokenizer.pad_token_id     config["bos_token_...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...rt_token_id` of model config")      args = parser.parse_args()     convert_wav2vec2_checkpoint(         args.c...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `pos_conv`

Occurrences: 1

Context: ...j": "feature_projection.projection",     "encoder.pos_conv.0": "encoder.pos_conv_embed.conv",     "self_attn...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `pos_conv_embed`

Occurrences: 1

Context: ...n.projection",     "encoder.pos_conv.0": "encoder.pos_conv_embed.conv",     "self_attn.k_proj": "encoder.layers.*....

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `post_extract_proj`

Occurrences: 1

Context: ... = logging.get_logger(__name__)  MAPPING = {     "post_extract_proj": "feature_projection.projection",     "encoder.p...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `proj_layer_norm`

Occurrences: 6

Context: ...me:                 assert value.shape == adapter.proj_layer_norm.bias.data.shape, (                     f"{full_na...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `proj_ln`

Occurrences: 1

Context: ...e      if "adaptor" not in full_name:         if "proj_ln" in full_name:             # has to be layer norm...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `project_hid`

Occurrences: 2

Context: ...     "project_q": "project_q",     "final_proj": "project_hid",     "w2v_encoder.proj": "lm_head",     "mask_em...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `project_q`

Occurrences: 3

Context: ...  "quantizer.vars": "quantizer.codevectors",     "project_q": "project_q",     "final_proj": "project_hid",  ...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 6

Context: ...ert_wav2vec2_checkpoint(     checkpoint_path,     pytorch_dump_folder_path,     dict_path,     config_yaml_path,     encoder...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ncoder.layers.*.attention.v_proj",     "self_attn.q_proj": "encoder.layers.*.attention.q_proj",     "self_...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `recursively_load_weights_wav2vec2`

Occurrences: 2

Context: ...lse ''} was initialized from {full_name}.")   def recursively_load_weights_wav2vec2(fairseq_model, hf_model):     unused_weights = []...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...nizer = MBart50Tokenizer(dict_path)     tokenizer.save_pretrained(pytorch_dump_folder_path)      config = hf_wav2ve...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ....pos_conv.0": "encoder.pos_conv_embed.conv",     "self_attn.k_proj": "encoder.layers.*.attention.k_proj",    ...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 1

Context: ...roj": "encoder.layers.*.attention.out_proj",     "self_attn_layer_norm": "encoder.layers.*.layer_norm",     "fc1": "enco...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `set_recursively`

Occurrences: 2

Context: ...ors",     "project_q",     "project_hid", ]   def set_recursively(hf_pointer, key, value, full_name, weight_type): ...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...ctor,     Wav2Vec2Model,     logging, )   logging.set_verbosity_info() logger = logging.get_logger(__name__)  MAPPING ...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `start_token_id`

Occurrences: 2

Context: ...="encoder output dim")     parser.add_argument("--start_token_id", default=250004, type=int, help="`decoder_start_...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 2

Context: ...sed_weights = []     fairseq_dict = fairseq_model.state_dict()      feature_extractor = hf_model.feature_extra...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...ncoder, decoder=hf_decoder)     hf_wav2vec.config.tie_word_embeddings = False      tokenizer = MBart50Tokenizer(dict_pa...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ...dump_folder_path)      config = hf_wav2vec.config.to_dict()     config["pad_token_id"] = tokenizer.pad_toke...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `token_token`

Occurrences: 2

Context: ... adapter_kernel_size=adapter_kernel_size,         token_token=True,         output_hidden_size=encoder_output_d...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ...s_token_id"] = tokenizer.eos_token_id     config["tokenizer_class"] = "mbart50"     config["feature_extractor_type"...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `torch`

Occurrences: 3

Context: ...point."""  import argparse  import fairseq import torch from torch import nn  from transformers import ( ...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...t fairseq import torch from torch import nn  from transformers import (     MBart50Tokenizer,     MBartConfig,  ...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `type_id`

Occurrences: 4

Context: ... name.split(".")     layer_id = int(items[0])     type_id = int(items[1])      if type_id == 0:         if ...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `unexpected_keys`

Occurrences: 2

Context: ...BartForCausalLM(decoder_config)     missing_keys, unexpected_keys = hf_decoder.model.decoder.load_state_dict(model....

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `unused_weights`

Occurrences: 9

Context: ...ad_weights_wav2vec2(fairseq_model, hf_model):     unused_weights = []     fairseq_dict = fairseq_model.state_dict(...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `use_group_norm`

Occurrences: 3

Context: ...l_name, value, feature_extractor, unused_weights, use_group_norm):     name = full_name.split("conv_layers.")[-1] ...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ncoder.layers.*.attention.k_proj",     "self_attn.v_proj": "encoder.layers.*.attention.v_proj",     "self_...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...d(full_name)   def make_linear_from_emb(emb):     vocab_size, emb_size = emb.weight.shape     lin_layer = nn.L...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `weight_g`

Occurrences: 4

Context: ...nter.weight.data = value     elif weight_type == "weight_g":         hf_pointer.weight_g.data = value     el...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `weight_proj`

Occurrences: 3

Context: ...: "feature_projection.layer_norm",     "quantizer.weight_proj": "quantizer.weight_proj",     "quantizer.vars": ...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `weight_type`

Occurrences: 17

Context: ...et_recursively(hf_pointer, key, value, full_name, weight_type):     for attribute in key.split("."):         hf...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

### `weight_v`

Occurrences: 4

Context: ...er.weight_g.data = value     elif weight_type == "weight_v":         hf_pointer.weight_v.data = value     el...

[View in documentation](convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py_docs.md)

