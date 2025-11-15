# Keywords: convert_fairseq2_to_hf.py

**File**: `src/transformers/models/seamless_m4t/convert_fairseq2_to_hf.py`
**Keywords extracted**: 136

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters      parser.add_argum...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `Path`

Occurrences: 3

Context: ...""  import argparse import os from pathlib import Path  import torch from accelerate.utils.modeling impo...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...       type=str,         help="Path to the output PyTorch model.",     )      parser.add_argument(         ...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `Translator`

Occurrences: 2

Context: ..._communication.models.inference.translator import Translator  from transformers import (     SeamlessM4TConfig...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...in k})     if len(extra_keys) != 0:         raise ValueError(f"extra keys found: {extra_keys}")     if len(mis...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `_convert_model`

Occurrences: 7

Context: ...   else:         return SeamlessM4TConfig()   def _convert_model(     original_model,     hf_model,     convert_li...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `_grab_best_device`

Occurrences: 2

Context: ...d_parameters() if "final_proj" not in p[0])   def _grab_best_device(use_gpu=True):     if torch.cuda.device_count() >...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `_load_hf_config`

Occurrences: 2

Context: ..., default_cache_dir), "huggingface", "hub")   def _load_hf_config(model_type="medium"):     if model_type == "mediu...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `accelerate.utils.modeling`

Occurrences: 1

Context: ...rt os from pathlib import Path  import torch from accelerate.utils.modeling import find_tied_parameters from seamless_communi...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `adaptor_layers`

Occurrences: 1

Context: ...orm", "encoder.layer_norm"),     ("speech_encoder.adaptor_layers", "adapter.layers"),     ("inner_proj", "intermed...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...entParser()     # Required parameters      parser.add_argument(         "--model_type",         default="medium"...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `additional_special_tokens`

Occurrences: 1

Context: ...     tokenizer = SeamlessM4TTokenizer(vocab_file, additional_special_tokens=langs)      sanity_check_lang_id = tokenizer.conv...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `apply_weight_norm`

Occurrences: 1

Context: ...apply and remove weight norm     hf_model.vocoder.apply_weight_norm()     hf_model.vocoder = _convert_model(         ...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...nts from seamless_communication to HF."""  import argparse import os from pathlib import Path  import torch ...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `assert_param_count`

Occurrences: 1

Context: ...vie","yor","yue","zlm","zul",]  # fmt: skip   def assert_param_count(model_1, model_2):     count_1 = sum(p[1].numel()...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `batch_norm`

Occurrences: 2

Context: ..._conv", "conv_module.depthwise_conv"),     ("conv.batch_norm", "conv_module.batch_norm"),     ("conv_layer_nor...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `code_generator`

Occurrences: 1

Context: ...         device,         unwanted_prefix="vocoder.code_generator.",         filter_state_dict="vocoder",     )    ...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `conv_layer_norm`

Occurrences: 1

Context: ...onv.batch_norm", "conv_module.batch_norm"),     ("conv_layer_norm", "conv_module.layer_norm"),     ("speech_encoder...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `conv_module`

Occurrences: 5

Context: ..._attn.linear_pos"),     ("conv.pointwise_conv1", "conv_module.pointwise_conv1"),     ("conv.pointwise_conv2", "...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `conv_post`

Occurrences: 2

Context: ...),     ("resblocks", "hifi_gan.resblocks"),     ("conv_post", "hifi_gan.conv_post"),     ("lang", "language_e...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `conv_pre`

Occurrences: 2

Context: ...list = [     ("ups", "hifi_gan.upsampler"),     ("conv_pre", "hifi_gan.conv_pre"),     ("resblocks", "hifi_g...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `convert_list`

Occurrences: 2

Context: ...vert_model(     original_model,     hf_model,     convert_list,     device,     unwanted_prefix="model.",     fi...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 4

Context: ...kens=langs)      sanity_check_lang_id = tokenizer.convert_tokens_to_ids("__fra__")      tokenizer.save_pretrained(save_di...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `create_pr`

Occurrences: 2

Context: ...e_dir)     processor.push_to_hub(repo_id=repo_id, create_pr=True)      processor = SeamlessM4TProcessor.from_...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `cross_attention`

Occurrences: 2

Context: ...ntion_layer_norm"),     ("encoder_decoder_attn", "cross_attention"),     ("linear_k", "k_proj"),     ("linear_v", "...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `cross_attention_layer_norm`

Occurrences: 2

Context: ...odel."),     ("encoder_decoder_attn_layer_norm", "cross_attention_layer_norm"),     ("encoder_decoder_attn", "cross_attention"...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 1

Context: ...            "encoder_ffn_dim": 4096,             "decoder_ffn_dim": 4096,             "t2u_encoder_layers": 4,     ...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `decoder_frontend`

Occurrences: 1

Context: ...ffn.fc2"),     ("output_proj", "out_proj"),     ("decoder_frontend.embed", "decoder.embed_tokens"), ]  text_convert_...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `decoder_layers`

Occurrences: 1

Context: ...6,             "encoder_layers": 12,             "decoder_layers": 12,             "encoder_ffn_dim": 4096,       ...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `default_cache_dir`

Occurrences: 2

Context: ...PATH = os.path.dirname(os.path.abspath(__file__)) default_cache_dir = os.path.join(os.path.expanduser("~"), ".cache")...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `depthwise_conv`

Occurrences: 2

Context: ...onv2", "conv_module.pointwise_conv2"),     ("conv.depthwise_conv", "conv_module.depthwise_conv"),     ("conv.batch...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `device_count`

Occurrences: 1

Context: ...grab_best_device(use_gpu=True):     if torch.cuda.device_count() > 0 and use_gpu:         device = "cuda"     el...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `dur_predictor`

Occurrences: 4

Context: ...edding"),     ("dict.", "unit_embedding."),     ("dur_predictor.conv1.0", "dur_predictor.conv1"),     ("dur_predi...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...t_proj"),     ("decoder_frontend.embed", "decoder.embed_tokens"), ]  text_convert_list = [     ("text_encoder.",...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `encoder_decoder_attn`

Occurrences: 2

Context: ...layer_norm", "cross_attention_layer_norm"),     ("encoder_decoder_attn", "cross_attention"),     ("linear_k", "k_proj"),...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `encoder_decoder_attn_layer_norm`

Occurrences: 2

Context: ..., "lm_head"),     ("t2u_model.", "model."),     ("encoder_decoder_attn_layer_norm", "cross_attention_layer_norm"),     ("encoder_de...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 1

Context: ...2,             "decoder_layers": 12,             "encoder_ffn_dim": 4096,             "decoder_ffn_dim": 4096,     ...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `encoder_layers`

Occurrences: 1

Context: ...    "max_position_embeddings": 4096,             "encoder_layers": 12,             "decoder_layers": 12,          ...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `exclude_embeddings`

Occurrences: 1

Context: ...DEL excluding embeddings:{hf_model.num_parameters(exclude_embeddings=True)}")      del original_model      hf_model.ge...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `exclude_state_dict`

Occurrences: 6

Context: ...fix="model.",     filter_state_dict="speech",     exclude_state_dict=None, ):     state_dict = original_model.state_di...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...ath.join(save_dir, name)     Path(save_dir).mkdir(exist_ok=True)      tokenizer = SeamlessM4TTokenizer(vocab...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `extra_keys`

Occurrences: 5

Context: ...       state_dict[new_k] = state_dict.pop(k)      extra_keys = set(state_dict.keys()) - set(hf_model.state_dic...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `feature_extractor`

Occurrences: 1

Context: ...d(save_dir)      processor = SeamlessM4TProcessor(feature_extractor=fe, tokenizer=tokenizer)     processor.save_pretr...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `feature_projection`

Occurrences: 2

Context: ...[     ("speech_encoder_frontend.model_dim_proj", "feature_projection.projection"),     ("speech_encoder_frontend.post_...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `filter_el`

Occurrences: 2

Context: ...[0]:                 return False             for filter_el in filter_state_dict:                 if filter_e...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `filter_func`

Occurrences: 3

Context: ... isinstance(filter_state_dict, str):          def filter_func(x):             return filter_state_dict in x[0] ...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `filter_state_dict`

Occurrences: 10

Context: ...st,     device,     unwanted_prefix="model.",     filter_state_dict="speech",     exclude_state_dict=None, ):     sta...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `final_layer_norm`

Occurrences: 1

Context: ...             new_k = new_k.replace("layer_norm", "final_layer_norm")          state_dict[new_k] = state_dict.pop(k) ...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `final_logits_bias`

Occurrences: 1

Context: ...  missing_keys = set({k for k in missing_keys if "final_logits_bias" not in k})     if len(extra_keys) != 0:         ...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `final_proj`

Occurrences: 8

Context: ...].numel() for p in model_1.named_parameters() if "final_proj" not in p[0])     count_2 = sum(p[1].numel() for ...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `find_tied_parameters`

Occurrences: 2

Context: ...mport torch from accelerate.utils.modeling import find_tied_parameters from seamless_communication.models.inference.tran...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...ed(save_dir)     tokenizer = SeamlessM4TTokenizer.from_pretrained(save_dir)      if sanity_check_lang_id != tokeniz...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `generation_config`

Occurrences: 4

Context: ...model = SeamlessM4TModel(hf_config)      hf_model.generation_config.__setattr__("text_decoder_lang_to_code_id", text_...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...)   logging.set_verbosity_info() logger = logging.get_logger(__name__)  vocoder_convert_list = [     ("ups", "...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `hf_config`

Occurrences: 2

Context: ...ve_dir)      ######## Model      # init model     hf_config = _load_hf_config(model_type)     hf_model = Seam...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `hf_model`

Occurrences: 33

Context: ...g()   def _convert_model(     original_model,     hf_model,     convert_list,     device,     unwanted_prefi...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...            "t2u_vocab_size": 10082,             "hidden_size": 1024,             "max_position_embeddings": 40...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `hifi_gan`

Occurrences: 4

Context: ...(__name__)  vocoder_convert_list = [     ("ups", "hifi_gan.upsampler"),     ("conv_pre", "hifi_gan.conv_pre"...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `inner_layer_norm`

Occurrences: 2

Context: ....layers", "encoder.layers"),     ("speech_encoder.inner_layer_norm", "encoder.layer_norm"),     ("speech_encoder.ada...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `inner_proj`

Occurrences: 3

Context: ...encoder.adaptor_layers", "adapter.layers"),     ("inner_proj", "intermediate_dense"),     ("self_attn.output_p...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `intermediate_dense`

Occurrences: 2

Context: ...r_layers", "adapter.layers"),     ("inner_proj", "intermediate_dense"),     ("self_attn.output_proj", "self_attn.linea...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `intermediate_ffn`

Occurrences: 2

Context: ...odule.layer_norm"),     ("speech_encoder.proj1", "intermediate_ffn.intermediate_dense"),     ("speech_encoder.proj2"...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `k_proj`

Occurrences: 3

Context: ... ("output_proj", "output_dense"),     ("self_attn.k_proj", "self_attn.linear_k"),     ("self_attn.v_proj",...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `language_code`

Occurrences: 1

Context: ...######## FE      fe = SeamlessM4TFeatureExtractor(language_code=langs)      fe.save_pretrained(save_dir)     fe =...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `language_embedding`

Occurrences: 1

Context: ..."conv_post", "hifi_gan.conv_post"),     ("lang", "language_embedding"),     ("spkr", "speaker_embedding"),     ("dict....

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `layer_norm`

Occurrences: 7

Context: ...end.post_extract_layer_norm", "feature_projection.layer_norm"),     ("speech_encoder_frontend.pos_encoder.conv...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `linear_k`

Occurrences: 3

Context: ...tput_dense"),     ("self_attn.k_proj", "self_attn.linear_k"),     ("self_attn.v_proj", "self_attn.linear_v")...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `linear_out`

Occurrences: 1

Context: ...dense"),     ("self_attn.output_proj", "self_attn.linear_out"),     ("output_proj", "output_dense"),     ("sel...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `linear_pos`

Occurrences: 1

Context: ...ias_v"),     ("self_attn.sdpa.r_proj", "self_attn.linear_pos"),     ("conv.pointwise_conv1", "conv_module.poin...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `linear_q`

Occurrences: 3

Context: ...n.linear_v"),     ("self_attn.q_proj", "self_attn.linear_q"),     ("self_attn.sdpa.u_bias", "self_attn.pos_b...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `linear_v`

Occurrences: 3

Context: ...n.linear_k"),     ("self_attn.v_proj", "self_attn.linear_v"),     ("self_attn.q_proj", "self_attn.linear_q")...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `lm_head`

Occurrences: 4

Context: ...2u_convert_list = [     ("t2u_model.final_proj", "lm_head"),     ("t2u_model.", "model."),     ("encoder_de...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `load_model`

Occurrences: 2

Context: ...ce)     del state_dict      return hf_model   def load_model(save_dir, model_type, repo_id):     """     Meta ...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...ror(f"missing keys: {missing_keys}")     hf_model.load_state_dict(state_dict, strict=False)     n_params = param_co...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `logging`

Occurrences: 3

Context: ...essM4TTokenizer, ) from transformers.utils import logging   UNIT_SUPPORTED_LANGUAGES = ["__arb__", "__ben__...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...82,             "hidden_size": 1024,             "max_position_embeddings": 4096,             "encoder_layers": 12,        ...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `missing_keys`

Occurrences: 5

Context: ...ct().keys())     extra_keys = set(extra_keys)     missing_keys = set(hf_model.state_dict().keys()) - set(state_d...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `model_dim_proj`

Occurrences: 1

Context: ...ec_convert_list = [     ("speech_encoder_frontend.model_dim_proj", "feature_projection.projection"),     ("speech_...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `model_type`

Occurrences: 9

Context: ...dir), "huggingface", "hub")   def _load_hf_config(model_type="medium"):     if model_type == "medium":        ...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `n_params`

Occurrences: 2

Context: ...del.load_state_dict(state_dict, strict=False)     n_params = param_count(hf_model)      logger.info(f"model ...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `named_parameters`

Occurrences: 3

Context: ...:     count_1 = sum(p[1].numel() for p in model_1.named_parameters() if "final_proj" not in p[0])     count_2 = sum(...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `new_k`

Occurrences: 9

Context: ...    for k, v in list(state_dict.items()):         new_k = k[len(unwanted_prefix) :]         for old_layer...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `new_layer_name`

Occurrences: 2

Context: ...n(unwanted_prefix) :]         for old_layer_name, new_layer_name in convert_list:             if old_layer_name in...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `num_parameters`

Occurrences: 1

Context: ...  print(f"HF MODEL excluding embeddings:{hf_model.num_parameters(exclude_embeddings=True)}")      del original_mod...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `old_layer_name`

Occurrences: 3

Context: ...    new_k = k[len(unwanted_prefix) :]         for old_layer_name, new_layer_name in convert_list:             if o...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `original_model`

Occurrences: 11

Context: ...urn SeamlessM4TConfig()   def _convert_model(     original_model,     hf_model,     convert_list,     device,     ...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...fn.output_proj", "ffn.fc2"),     ("output_proj", "out_proj"),     ("decoder_frontend.embed", "decoder.embed_...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `output_dense`

Occurrences: 2

Context: ...j", "self_attn.linear_out"),     ("output_proj", "output_dense"),     ("self_attn.k_proj", "self_attn.linear_k")...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `output_proj`

Occurrences: 6

Context: ...ner_proj", "intermediate_dense"),     ("self_attn.output_proj", "self_attn.linear_out"),     ("output_proj", "o...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `param_count`

Occurrences: 4

Context: ...count_1} != {model_2.__class__}: {count_2}"   def param_count(model):     return sum(p[1].numel() for p in mode...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...        help="Repo ID.",     )      args = parser.parse_args()      load_model(args.save_dir, args.model_type,...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...ication to HF."""  import argparse import os from pathlib import Path  import torch from accelerate.utils.m...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `pos_bias_u`

Occurrences: 1

Context: ...ear_q"),     ("self_attn.sdpa.u_bias", "self_attn.pos_bias_u"),     ("self_attn.sdpa.v_bias", "self_attn.pos_b...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `pos_bias_v`

Occurrences: 1

Context: ...ias_u"),     ("self_attn.sdpa.v_bias", "self_attn.pos_bias_v"),     ("self_attn.sdpa.r_proj", "self_attn.linea...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `pos_conv_embed`

Occurrences: 1

Context: ...eech_encoder_frontend.pos_encoder.conv", "encoder.pos_conv_embed.conv"),     ("speech_encoder.inner.layers", "enco...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `pos_encoder`

Occurrences: 1

Context: ...ction.layer_norm"),     ("speech_encoder_frontend.pos_encoder.conv", "encoder.pos_conv_embed.conv"),     ("spee...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `post_extract_layer_norm`

Occurrences: 1

Context: ...ction.projection"),     ("speech_encoder_frontend.post_extract_layer_norm", "feature_projection.layer_norm"),     ("speech_...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 2

Context: ...processor.save_pretrained(save_dir)     processor.push_to_hub(repo_id=repo_id, create_pr=True)      processor =...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `q_proj`

Occurrences: 3

Context: ...n.v_proj", "self_attn.linear_v"),     ("self_attn.q_proj", "self_attn.linear_q"),     ("self_attn.sdpa.u_b...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `r_proj`

Occurrences: 1

Context: ...s", "self_attn.pos_bias_v"),     ("self_attn.sdpa.r_proj", "self_attn.linear_pos"),     ("conv.pointwise_c...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `remove_weight_norm`

Occurrences: 1

Context: ..._state_dict="vocoder",     )     hf_model.vocoder.remove_weight_norm()      # 1. take care of speech encoder     wav2v...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `repo_id`

Occurrences: 7

Context: ...n hf_model   def load_model(save_dir, model_type, repo_id):     """     Meta SeamlessM4T is made of 8 main ...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `sanity_check_lang_id`

Occurrences: 3

Context: ...vocab_file, additional_special_tokens=langs)      sanity_check_lang_id = tokenizer.convert_tokens_to_ids("__fra__")     ...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `save_dir`

Occurrences: 14

Context: ... state_dict      return hf_model   def load_model(save_dir, model_type, repo_id):     """     Meta SeamlessM...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 4

Context: ...r.convert_tokens_to_ids("__fra__")      tokenizer.save_pretrained(save_dir)     tokenizer = SeamlessM4TTokenizer.fr...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `seamless_communication`

Occurrences: 2

Context: .... """Converting Meta SeamlessM4T checkpoints from seamless_communication to HF."""  import argparse import os from pathlib...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `seamless_communication.models.inference.translator`

Occurrences: 1

Context: ...e.utils.modeling import find_tied_parameters from seamless_communication.models.inference.translator import Translator  from transformers import (    ...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `self_attn`

Occurrences: 14

Context: ...,     ("inner_proj", "intermediate_dense"),     ("self_attn.output_proj", "self_attn.linear_out"),     ("outp...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...= "cpu"     return torch.device(device)   logging.set_verbosity_info() logger = logging.get_logger(__name__)  vocoder_...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `speaker_embedding`

Occurrences: 1

Context: ...    ("lang", "language_embedding"),     ("spkr", "speaker_embedding"),     ("dict.", "unit_embedding."),     ("dur_pr...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `speech_encoder`

Occurrences: 9

Context: ...oder.conv", "encoder.pos_conv_embed.conv"),     ("speech_encoder.inner.layers", "encoder.layers"),     ("speech_en...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `speech_encoder_frontend`

Occurrences: 4

Context: ...order is important wav2vec_convert_list = [     ("speech_encoder_frontend.model_dim_proj", "feature_projection.projection")...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `speech_encoder_layers`

Occurrences: 1

Context: ...            "t2u_decoder_layers": 4,             "speech_encoder_layers": 12,         }         return SeamlessM4TConfig(...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `state_dict`

Occurrences: 13

Context: ...ict="speech",     exclude_state_dict=None, ):     state_dict = original_model.state_dict()      # filter func ...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `supported_languages`

Occurrences: 1

Context: ...it vocab size + 5 (for EOS/PAD/BOS/UNK/MSK) + len(supported_languages)     t2u_lang_code_to_id = {         code.replace...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `text_convert_list`

Occurrences: 3

Context: ...oder_frontend.embed", "decoder.embed_tokens"), ]  text_convert_list = [     ("text_encoder.", ""),     ("text_decoder...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `text_decoder`

Occurrences: 5

Context: ...convert_list = [     ("text_encoder.", ""),     ("text_decoder.", ""),     ("text_encoder_frontend.embed", "embe...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `text_decoder_frontend`

Occurrences: 2

Context: ...t_encoder_frontend.embed", "embed_tokens"),     ("text_decoder_frontend.embed", "embed_tokens"),     ("encoder_decoder_at...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `text_decoder_lang_code_to_id`

Occurrences: 2

Context: ...      )      ####### get language to ids dict     text_decoder_lang_code_to_id = {lang.replace("__", ""): tokenizer.convert_toke...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `text_decoder_lang_to_code_id`

Occurrences: 1

Context: ...fig)      hf_model.generation_config.__setattr__("text_decoder_lang_to_code_id", text_decoder_lang_code_to_id)     hf_model.gene...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `text_encoder`

Occurrences: 5

Context: ...er.embed_tokens"), ]  text_convert_list = [     ("text_encoder.", ""),     ("text_decoder.", ""),     ("text_enc...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `text_encoder_frontend`

Occurrences: 3

Context: ..._encoder.", ""),     ("text_decoder.", ""),     ("text_encoder_frontend.embed", "embed_tokens"),     ("text_decoder_front...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `torch`

Occurrences: 4

Context: ...gparse import os from pathlib import Path  import torch from accelerate.utils.modeling import find_tied_p...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...dels.inference.translator import Translator  from transformers import (     SeamlessM4TConfig,     SeamlessM4TFe...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...essM4TProcessor,     SeamlessM4TTokenizer, ) from transformers.utils import logging   UNIT_SUPPORTED_LANGUAGES = ["__a...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `u_bias`

Occurrences: 1

Context: ...roj", "self_attn.linear_q"),     ("self_attn.sdpa.u_bias", "self_attn.pos_bias_u"),     ("self_attn.sdpa.v...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `unit_embedding`

Occurrences: 1

Context: ...    ("spkr", "speaker_embedding"),     ("dict.", "unit_embedding."),     ("dur_predictor.conv1.0", "dur_predictor....

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `unwanted_prefix`

Occurrences: 8

Context: ...,     hf_model,     convert_list,     device,     unwanted_prefix="model.",     filter_state_dict="speech",     exc...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `use_gpu`

Occurrences: 2

Context: ..."final_proj" not in p[0])   def _grab_best_device(use_gpu=True):     if torch.cuda.device_count() > 0 and u...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `v_bias`

Occurrences: 1

Context: ...s", "self_attn.pos_bias_u"),     ("self_attn.sdpa.v_bias", "self_attn.pos_bias_v"),     ("self_attn.sdpa.r...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `v_proj`

Occurrences: 3

Context: ...n.k_proj", "self_attn.linear_k"),     ("self_attn.v_proj", "self_attn.linear_v"),     ("self_attn.q_proj",...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `vocab_file`

Occurrences: 2

Context: ...    langs = [f"__{lang}__" for lang in langs]     vocab_file = os.path.join(os.path.expanduser("~"), "tokenize...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...type == "medium":         kwargs = {             "vocab_size": 256206,             "t2u_vocab_size": 10082,   ...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `vocoder_convert_list`

Occurrences: 2

Context: ...ity_info() logger = logging.get_logger(__name__)  vocoder_convert_list = [     ("ups", "hifi_gan.upsampler"),     ("conv...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

### `vocoder_lang_code_to_id`

Occurrences: 3

Context: ... in enumerate(UNIT_SUPPORTED_LANGUAGES)     }     vocoder_lang_code_to_id = {code.replace("__", ""): i for i, code in enume...

[View in documentation](convert_fairseq2_to_hf.py_docs.md)

