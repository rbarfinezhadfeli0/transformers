# Keywords: convert_wav2vec2_seamless_checkpoint.py

**File**: `src/transformers/models/wav2vec2_bert/convert_wav2vec2_seamless_checkpoint.py`
**Keywords extracted**: 107

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument(         "--pytorch_dum...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `Collater`

Occurrences: 2

Context: ...torch import torchaudio from fairseq2.data import Collater from fairseq2.data.audio import WaveformToFbankCo...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...       type=str,         help="Path to the output PyTorch model.",     )     parser.add_argument(         "...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...eys())     if len(extra_keys) != 0:         raise ValueError(f"extra keys found: {extra_keys}")     if len(mis...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `WaveformToFbankConverter`

Occurrences: 2

Context: ...a import Collater from fairseq2.data.audio import WaveformToFbankConverter from fairseq2.nn.padding import get_seqs_and_padd...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `_convert_model`

Occurrences: 2

Context: ...d_parameters() if "final_proj" not in p[0])   def _convert_model(     original_model,     hf_model,     convert_li...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `adaptor_layers`

Occurrences: 1

Context: ...layer_norm", "encoder.layer_norm"),     ("encoder.adaptor_layers", "adapter.layers"),     ("inner_proj", "intermed...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--pytorch_dump_folder_path",         de...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `add_key`

Occurrences: 3

Context: ...eplace("layer_norm", "final_layer_norm")          add_key = True         for key in keys_to_remove:        ...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `apply_spec_augment`

Occurrences: 1

Context: ...h")     else:         config = Wav2Vec2BertConfig(apply_spec_augment=False)      hf_wav2vec = Wav2Vec2BertModel(config...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `argparse`

Occurrences: 2

Context: ..."Convert Wav2Vec2Bert BERT checkpoint."""  import argparse  import torch import torchaudio from fairseq2.dat...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...uts = hf_wav2vec(**inputs)          torch.testing.assert_close(original_output, outputs.last_hidden_state, rtol=...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `audio_path`

Occurrences: 3

Context: ...push_to_hub(repo_id, create_pr=True)      if args.audio_path:         waveform, sample_rate = torchaudio.load(...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `channel_last`

Occurrences: 1

Context: ...80,             waveform_scale=2**15,             channel_last=True,             standardize=True,             d...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `checkpoint_path`

Occurrences: 4

Context: ..._grad() def convert_wav2vec2_bert_checkpoint(     checkpoint_path,     pytorch_dump_folder_path,     config_path=No...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `config_path`

Occurrences: 5

Context: ...heckpoint_path,     pytorch_dump_folder_path,     config_path=None,     repo_id=None, ):     """     Copy/paste...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `conformer_shaw`

Occurrences: 2

Context: ...d_padding_mask from seamless_communication.models.conformer_shaw import load_conformer_shaw_model  from transforme...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `conv_layer_norm`

Occurrences: 1

Context: ...norm", "conv_module.depthwise_layer_norm"),     ("conv_layer_norm", "conv_module.layer_norm"),     ("encoder.proj1"...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `conv_module`

Occurrences: 5

Context: ..._attn.linear_pos"),     ("conv.pointwise_conv1", "conv_module.pointwise_conv1"),     ("conv.pointwise_conv2", "...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `convert_list`

Occurrences: 2

Context: ...vert_model(     original_model,     hf_model,     convert_list, ):     state_dict = original_model.state_dict() ...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `convert_wav2vec2_bert_checkpoint`

Occurrences: 2

Context: ..._dict      return hf_model   @torch.no_grad() def convert_wav2vec2_bert_checkpoint(     checkpoint_path,     pytorch_dump_folder_pat...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `create_pr`

Occurrences: 2

Context: ... repo_id:         hf_wav2vec.push_to_hub(repo_id, create_pr=True)      # save feature extractor     fe = Seam...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `decoded_audio`

Occurrences: 2

Context: ...        collater = Collater(pad_value=1)          decoded_audio = {"waveform": waveform.T, "sample_rate": fe.samp...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `depthwise_conv`

Occurrences: 2

Context: ...onv2", "conv_module.pointwise_conv2"),     ("conv.depthwise_conv", "conv_module.depthwise_conv"),     ("conv.layer...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `depthwise_layer_norm`

Occurrences: 1

Context: ...wise_conv"),     ("conv.layer_norm", "conv_module.depthwise_layer_norm"),     ("conv_layer_norm", "conv_module.layer_nor...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `distance_embedding`

Occurrences: 1

Context: ..."),     ("self_attn.sdpa.rel_k_embed", "self_attn.distance_embedding"),     ("self_attn.sdpa.r_proj", "self_attn.linea...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `encoder_frontend`

Occurrences: 4

Context: ...logger(__name__)   wav2vec_convert_list = [     ("encoder_frontend.model_dim_proj", "feature_projection.projection")...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `entry_proj`

Occurrences: 1

Context: ...pec_embed"), ]  keys_to_remove = {     "quantizer.entry_proj",     "final_proj",     "final_target_proj",     ...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `extra_keys`

Occurrences: 5

Context: ...     state_dict[new_key] = state_dict.pop(k)      extra_keys = set(state_dict.keys()) - set(hf_model.state_dic...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `fairseq2.data`

Occurrences: 2

Context: ...ort argparse  import torch import torchaudio from fairseq2.data import Collater from fairseq2.data.audio import W...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `fairseq2.data.audio`

Occurrences: 1

Context: ...orchaudio from fairseq2.data import Collater from fairseq2.data.audio import WaveformToFbankConverter from fairseq2.nn....

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `fairseq2.nn.padding`

Occurrences: 1

Context: ...2.data.audio import WaveformToFbankConverter from fairseq2.nn.padding import get_seqs_and_padding_mask from seamless_co...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `fbank_converter`

Occurrences: 2

Context: ...waveform, sample_rate, fe.sampling_rate)          fbank_converter = WaveformToFbankConverter(             num_mel_b...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `feature_projection`

Occurrences: 2

Context: ...list = [     ("encoder_frontend.model_dim_proj", "feature_projection.projection"),     ("encoder_frontend.post_extract...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `final_layer_norm`

Occurrences: 1

Context: ...         new_key = new_key.replace("layer_norm", "final_layer_norm")          add_key = True         for key in keys...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `final_proj`

Occurrences: 2

Context: ...ys_to_remove = {     "quantizer.entry_proj",     "final_proj",     "final_target_proj",     "quantizer.entries...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `final_target_proj`

Occurrences: 1

Context: ...   "quantizer.entry_proj",     "final_proj",     "final_target_proj",     "quantizer.entries",     "quantizer.num_upd...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ... is not None:         config = Wav2Vec2BertConfig.from_pretrained(config_path, hidden_act="swish")     else:       ...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...)   logging.set_verbosity_info() logger = logging.get_logger(__name__)   wav2vec_convert_list = [     ("encode...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `get_seqs_and_padding_mask`

Occurrences: 2

Context: ...mToFbankConverter from fairseq2.nn.padding import get_seqs_and_padding_mask from seamless_communication.models.conformer_shaw...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `hf_model`

Occurrences: 7

Context: ...0])   def _convert_model(     original_model,     hf_model,     convert_list, ):     state_dict = original_m...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...= Wav2Vec2BertConfig.from_pretrained(config_path, hidden_act="swish")     else:         config = Wav2Vec2BertC...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `inference_mode`

Occurrences: 1

Context: ...et_seqs_and_padding_mask(src)          with torch.inference_mode():             seqs, padding_mask = model.encoder...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `inner_layer_norm`

Occurrences: 2

Context: ...r.inner.layers", "encoder.layers"),     ("encoder.inner_layer_norm", "encoder.layer_norm"),     ("encoder.adaptor_la...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `inner_proj`

Occurrences: 1

Context: ...encoder.adaptor_layers", "adapter.layers"),     ("inner_proj", "intermediate_dense"),     ("self_attn.output_p...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `intermediate_dense`

Occurrences: 2

Context: ...r_layers", "adapter.layers"),     ("inner_proj", "intermediate_dense"),     ("self_attn.output_proj", "self_attn.linea...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `intermediate_ffn`

Occurrences: 2

Context: ..."conv_module.layer_norm"),     ("encoder.proj1", "intermediate_ffn.intermediate_dense"),     ("encoder.proj2", "inte...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ... ("output_proj", "output_dense"),     ("self_attn.k_proj", "self_attn.linear_k"),     ("self_attn.v_proj",...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `keys_to_remove`

Occurrences: 2

Context: ...er.temporal_mask_embed", "masked_spec_embed"), ]  keys_to_remove = {     "quantizer.entry_proj",     "final_proj",...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...rch.testing.assert_close(original_output, outputs.last_hidden_state, rtol=5e-3, atol=5e-3)   if __name__ == "__main__...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `layer_norm`

Occurrences: 8

Context: ...end.post_extract_layer_norm", "feature_projection.layer_norm"),     ("encoder_frontend.pos_encoder.conv", "enc...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `linear_k`

Occurrences: 1

Context: ...tput_dense"),     ("self_attn.k_proj", "self_attn.linear_k"),     ("self_attn.v_proj", "self_attn.linear_v")...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `linear_out`

Occurrences: 1

Context: ...dense"),     ("self_attn.output_proj", "self_attn.linear_out"),     ("output_proj", "output_dense"),     ("sel...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `linear_pos`

Occurrences: 1

Context: ...dding"),     ("self_attn.sdpa.r_proj", "self_attn.linear_pos"),     ("conv.pointwise_conv1", "conv_module.poin...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `linear_q`

Occurrences: 1

Context: ...n.linear_v"),     ("self_attn.q_proj", "self_attn.linear_q"),     ("self_attn.sdpa.u_bias", "self_attn.pos_b...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `linear_v`

Occurrences: 1

Context: ...n.linear_k"),     ("self_attn.v_proj", "self_attn.linear_v"),     ("self_attn.q_proj", "self_attn.linear_q")...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `load_conformer_shaw_model`

Occurrences: 2

Context: ...amless_communication.models.conformer_shaw import load_conformer_shaw_model  from transformers import (     SeamlessM4TFeatur...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...ror(f"missing keys: {missing_keys}")     hf_model.load_state_dict(state_dict, strict=True)     n_params = param_cou...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `masked_spec_embed`

Occurrences: 1

Context: ...layer_norm"),     ("masker.temporal_mask_embed", "masked_spec_embed"), ]  keys_to_remove = {     "quantizer.entry_pro...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `missing_keys`

Occurrences: 3

Context: ...dates" not in k})  # filter unnecessary param     missing_keys = set(hf_model.state_dict().keys()) - set(state_d...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `model_dim_proj`

Occurrences: 1

Context: ...  wav2vec_convert_list = [     ("encoder_frontend.model_dim_proj", "feature_projection.projection"),     ("encoder...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `n_params`

Occurrences: 2

Context: ...odel.load_state_dict(state_dict, strict=True)     n_params = param_count(hf_model)      logger.info(f"model ...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `named_parameters`

Occurrences: 1

Context: ...odel):     return sum(p[1].numel() for p in model.named_parameters() if "final_proj" not in p[0])   def _convert_mod...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `new_key`

Occurrences: 10

Context: ...    for k, v in list(state_dict.items()):         new_key = k         for old_layer_name, new_layer_name in...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `new_layer_name`

Occurrences: 2

Context: ...:         new_key = k         for old_layer_name, new_layer_name in convert_list:             if old_layer_name in...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...     del state_dict      return hf_model   @torch.no_grad() def convert_wav2vec2_bert_checkpoint(     check...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `num_mel_bins`

Occurrences: 1

Context: ...converter = WaveformToFbankConverter(             num_mel_bins=80,             waveform_scale=2**15,            ...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `num_updates`

Occurrences: 2

Context: ...et_proj",     "quantizer.entries",     "quantizer.num_updates", }   def param_count(model):     return sum(p[1]...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `old_layer_name`

Occurrences: 3

Context: ...te_dict.items()):         new_key = k         for old_layer_name, new_layer_name in convert_list:             if o...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `original_model`

Occurrences: 2

Context: ...inal_proj" not in p[0])   def _convert_model(     original_model,     hf_model,     convert_list, ):     state_dic...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `original_output`

Occurrences: 2

Context: ....encoder_frontend(seqs, padding_mask)             original_output, padding_mask = model.encoder(seqs, padding_mask)...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `output_dense`

Occurrences: 2

Context: ...j", "self_attn.linear_out"),     ("output_proj", "output_dense"),     ("self_attn.k_proj", "self_attn.linear_k")...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `output_proj`

Occurrences: 2

Context: ...ner_proj", "intermediate_dense"),     ("self_attn.output_proj", "self_attn.linear_out"),     ("output_proj", "o...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `pad_value`

Occurrences: 1

Context: ...ch.float32,         )         collater = Collater(pad_value=1)          decoded_audio = {"waveform": waveform...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `padding_mask`

Occurrences: 5

Context: ..._converter(decoded_audio))["fbank"]         seqs, padding_mask = get_seqs_and_padding_mask(src)          with to...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `padding_value`

Occurrences: 1

Context: ...re extractor     fe = SeamlessM4TFeatureExtractor(padding_value=1)     fe._set_processor_class("Wav2Vec2BertProce...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `param_count`

Occurrences: 2

Context: ...er.entries",     "quantizer.num_updates", }   def param_count(model):     return sum(p[1].numel() for p in mode...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...duce the same outputs.",     )      args = parser.parse_args()     convert_wav2vec2_bert_checkpoint(         a...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `pos_bias_u`

Occurrences: 1

Context: ...ear_q"),     ("self_attn.sdpa.u_bias", "self_attn.pos_bias_u"),     ("self_attn.sdpa.v_bias", "self_attn.pos_b...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `pos_bias_v`

Occurrences: 1

Context: ...ias_u"),     ("self_attn.sdpa.v_bias", "self_attn.pos_bias_v"),     ("self_attn.sdpa.rel_k_embed", "self_attn....

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `pos_conv_embed`

Occurrences: 1

Context: ...   ("encoder_frontend.pos_encoder.conv", "encoder.pos_conv_embed.conv"),     ("encoder.inner.layers", "encoder.lay...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `pos_encoder`

Occurrences: 1

Context: ...e_projection.layer_norm"),     ("encoder_frontend.pos_encoder.conv", "encoder.pos_conv_embed.conv"),     ("enco...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `post_extract_layer_norm`

Occurrences: 1

Context: ...e_projection.projection"),     ("encoder_frontend.post_extract_layer_norm", "feature_projection.layer_norm"),     ("encoder...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `push_to_hub`

Occurrences: 2

Context: ..._folder_path)      if repo_id:         hf_wav2vec.push_to_hub(repo_id, create_pr=True)      # save feature extr...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 5

Context: ...av2vec2_bert_checkpoint(     checkpoint_path,     pytorch_dump_folder_path,     config_path=None,     repo_id=None, ):     "...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...n.v_proj", "self_attn.linear_v"),     ("self_attn.q_proj", "self_attn.linear_q"),     ("self_attn.sdpa.u_b...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `r_proj`

Occurrences: 1

Context: ...f_attn.distance_embedding"),     ("self_attn.sdpa.r_proj", "self_attn.linear_pos"),     ("conv.pointwise_c...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `rel_k_embed`

Occurrences: 1

Context: ...s", "self_attn.pos_bias_v"),     ("self_attn.sdpa.rel_k_embed", "self_attn.distance_embedding"),     ("self_att...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `repo_id`

Occurrences: 7

Context: ...torch_dump_folder_path,     config_path=None,     repo_id=None, ):     """     Copy/paste/tweak model's wei...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ... hf_wav2vec.eval()          inputs = fe(waveform, return_tensors="pt", padding=True)         with torch.no_grad():...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `sample_rate`

Occurrences: 3

Context: ...=True)      if args.audio_path:         waveform, sample_rate = torchaudio.load(args.audio_path)         wavefo...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `sampling_rate`

Occurrences: 2

Context: ...dio.functional.resample(waveform, sample_rate, fe.sampling_rate)          fbank_converter = WaveformToFbankConver...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...hf_wav2vec, wav2vec_convert_list)      hf_wav2vec.save_pretrained(pytorch_dump_folder_path)      if repo_id:       ...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `seamless_communication`

Occurrences: 1

Context: ....nn.padding import get_seqs_and_padding_mask from seamless_communication.models.conformer_shaw import load_conformer_shaw_...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `seamless_communication.models.conformer_shaw`

Occurrences: 1

Context: ....nn.padding import get_seqs_and_padding_mask from seamless_communication.models.conformer_shaw import load_conformer_shaw_model  from transforme...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `self_attn`

Occurrences: 16

Context: ...,     ("inner_proj", "intermediate_dense"),     ("self_attn.output_proj", "self_attn.linear_out"),     ("outp...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...,     Wav2Vec2BertModel,     logging, )   logging.set_verbosity_info() logger = logging.get_logger(__name__)   wav2vec...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `state_dict`

Occurrences: 12

Context: ...nal_model,     hf_model,     convert_list, ):     state_dict = original_model.state_dict()      for k, v in li...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `temporal_mask_embed`

Occurrences: 1

Context: ...er.layer_norm", "inner_layer_norm"),     ("masker.temporal_mask_embed", "masked_spec_embed"), ]  keys_to_remove = {    ...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `torch`

Occurrences: 7

Context: ...Bert BERT checkpoint."""  import argparse  import torch import torchaudio from fairseq2.data import Colla...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `torchaudio`

Occurrences: 3

Context: ...ckpoint."""  import argparse  import torch import torchaudio from fairseq2.data import Collater from fairseq2....

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...ormer_shaw import load_conformer_shaw_model  from transformers import (     SeamlessM4TFeatureExtractor,     Wav...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `u_bias`

Occurrences: 1

Context: ...roj", "self_attn.linear_q"),     ("self_attn.sdpa.u_bias", "self_attn.pos_bias_u"),     ("self_attn.sdpa.v...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `v_bias`

Occurrences: 1

Context: ...s", "self_attn.pos_bias_u"),     ("self_attn.sdpa.v_bias", "self_attn.pos_bias_v"),     ("self_attn.sdpa.r...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...n.k_proj", "self_attn.linear_k"),     ("self_attn.v_proj", "self_attn.linear_v"),     ("self_attn.q_proj",...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

### `waveform_scale`

Occurrences: 1

Context: ...nverter(             num_mel_bins=80,             waveform_scale=2**15,             channel_last=True,            ...

[View in documentation](convert_wav2vec2_seamless_checkpoint.py_docs.md)

