# Keywords: convert_clvp_to_hf.py

**File**: `src/transformers/models/clvp/convert_clvp_to_hf.py`
**Keywords extracted**: 91

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # # Required parameters     parser.add_argu...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `ClvpConfig`

Occurrences: 2

Context: ... import hf_hub_download  from transformers import ClvpConfig, ClvpModelForConditionalGeneration   _MODELS = { ...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `ClvpModelForConditionalGeneration`

Occurrences: 2

Context: ...ub_download  from transformers import ClvpConfig, ClvpModelForConditionalGeneration   _MODELS = {     "clvp": "https://huggingface.co...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...       type=str,         help="Path to the output PyTorch model. (Please enter full path)",     )     args ...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `_download`

Occurrences: 2

Context: ...original_key)      return converted_weights   def _download(url: str, root: str):     repo_id = f"{url.split(...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...ntParser()     # # Required parameters     parser.add_argument(         "--checkpoint_path", type=str, help="Pat...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ..."" Weights conversion script for CLVP """  import argparse import os  import torch from huggingface_hub impo...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `attn_layers`

Occurrences: 5

Context: ...ERS_MAPPING = {     "text_transformer.transformer.attn_layers": "text_encoder_model",     "speech_transformer.t...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `c_attn`

Occurrences: 1

Context: ...         # for decoder attention         if "attn.c_attn" in updated_key:             if attr == "weight":...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `c_proj`

Occurrences: 1

Context: ...] = slice3             continue          if "attn.c_proj" in updated_key:             converted_weights[f"...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `checkpoint_path`

Occurrences: 4

Context: ..._symlinks=False,     )   def convert_clvp_weights(checkpoint_path, pytorch_dump_folder_path):     converted_checkpo...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `clvp_checkpoint`

Occurrences: 2

Context: ...        if each_model_name == "clvp":             clvp_checkpoint = torch.load(each_model_path, map_location="cpu",...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `clvp_dev`

Occurrences: 1

Context: ...     config = ClvpConfig.from_pretrained("susnato/clvp_dev")     model = ClvpModelForConditionalGeneration(c...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `conditioning_encoder`

Occurrences: 10

Context: ...: "logit_scale", }  CLVP_DECODER_MAPPING = {     "conditioning_encoder.init": "conditioning_encoder.mel_conv",     "cond...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `convert_clvp_weights`

Occurrences: 2

Context: ...        local_dir_use_symlinks=False,     )   def convert_clvp_weights(checkpoint_path, pytorch_dump_folder_path):     c...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `convert_decoder_weights`

Occurrences: 2

Context: ...original_key)      return converted_weights   def convert_decoder_weights(original_weights):     converted_weights = {}    ...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `convert_encoder_weights`

Occurrences: 2

Context: ...        return int((present_index - 1) / 2)   def convert_encoder_weights(original_weights):     converted_weights = {}    ...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `converted_checkpoint`

Occurrences: 4

Context: ...s(checkpoint_path, pytorch_dump_folder_path):     converted_checkpoint = {}      for each_model_name, each_model_url in ...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `converted_weights`

Occurrences: 14

Context: ...ef convert_encoder_weights(original_weights):     converted_weights = {}     original_weights_keys = sorted(original_...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `decoder_checkpoint`

Occurrences: 2

Context: ...pu", weights_only=True)         else:             decoder_checkpoint = torch.load(each_model_path, map_location="cpu",...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `each_model_name`

Occurrences: 3

Context: ...der_path):     converted_checkpoint = {}      for each_model_name, each_model_url in _MODELS.items():         each_...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `each_model_path`

Occurrences: 6

Context: ..._name, each_model_url in _MODELS.items():         each_model_path = os.path.join(checkpoint_path, each_model_url.sp...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `each_model_url`

Occurrences: 3

Context: ...nverted_checkpoint = {}      for each_model_name, each_model_url in _MODELS.items():         each_model_path = os....

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...ransformer.transformer.norm": "text_encoder_model.final_layer_norm",     "speech_transformer.transformer.norm": "spe...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `final_norm`

Occurrences: 2

Context: ...nditioning_encoder.text_position_embedding",     "final_norm": "speech_decoder_model.final_norm",     "mel_hea...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `force_filename`

Occurrences: 1

Context: ...po_id=repo_id,         filename=filename,         force_filename=root,         local_dir_use_symlinks=False,     )...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...hts(decoder_checkpoint))      config = ClvpConfig.from_pretrained("susnato/clvp_dev")     model = ClvpModelForCondi...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `group_norms`

Occurrences: 1

Context: ...encoder.mel_attn_blocks",     "mel_attn_blocks": "group_norms",     ".norm.weight": ".weight",     ".norm.bias"...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...port os  import torch from huggingface_hub import hf_hub_download  from transformers import ClvpConfig, ClvpModelFo...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ..."""  import argparse import os  import torch from huggingface_hub import hf_hub_download  from transformers import ...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `input_embeds_layer`

Occurrences: 1

Context: ...l_embedding": "speech_decoder_model.model.decoder.input_embeds_layer",     "mel_pos_embedding.emb": "speech_decoder_mo...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ...decoder_model.model.decoder.layers",     "ln_1": "input_layernorm",     "ln_2": "post_attention_layernorm", }   def...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `input_rmsnorm`

Occurrences: 2

Context: ...         updated_key = original_key         # for input_rmsnorm.weight and post_attention_rmsnorm.weight         ...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `k_proj`

Occurrences: 3

Context: ...": "out_proj",     "to_q": "q_proj",     "to_k": "k_proj",     "to_v": "v_proj",     "temperature": "logit...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `layer_norm`

Occurrences: 1

Context: ...  "gpt.ln_f": "speech_decoder_model.model.decoder.layer_norm",     "mel_embedding": "speech_decoder_model.mode...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...inal_norm",     "mel_head": "speech_decoder_model.lm_head",     "gpt.ln_f": "speech_decoder_model.model.dec...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `ln_f`

Occurrences: 1

Context: ...l_head": "speech_decoder_model.lm_head",     "gpt.ln_f": "speech_decoder_model.model.decoder.layer_norm"...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...pModelForConditionalGeneration(config)      model.load_state_dict(converted_checkpoint, strict=True)     model.save...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `local_dir_use_symlinks`

Occurrences: 1

Context: ...me=filename,         force_filename=root,         local_dir_use_symlinks=False,     )   def convert_clvp_weights(checkpoin...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `logit_scale`

Occurrences: 1

Context: ..._proj",     "to_v": "v_proj",     "temperature": "logit_scale", }  CLVP_DECODER_MAPPING = {     "conditioning_e...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `map_location`

Occurrences: 2

Context: ...    clvp_checkpoint = torch.load(each_model_path, map_location="cpu", weights_only=True)         else:          ...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `masked_bias`

Occurrences: 1

Context: ...e          if "attn.bias" in updated_key or "attn.masked_bias" in updated_key or "text_head" in updated_key:   ...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `mel_attn_blocks`

Occurrences: 6

Context: ...conditioning_encoder.attn": "conditioning_encoder.mel_attn_blocks",     "mel_attn_blocks": "group_norms",     ".nor...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `mel_conv`

Occurrences: 1

Context: ...conditioning_encoder.init": "conditioning_encoder.mel_conv",     "conditioning_encoder.attn": "conditioning_...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `mel_embedding`

Occurrences: 1

Context: ...ech_decoder_model.model.decoder.layer_norm",     "mel_embedding": "speech_decoder_model.model.decoder.input_embed...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `mel_head`

Occurrences: 1

Context: ...al_norm": "speech_decoder_model.final_norm",     "mel_head": "speech_decoder_model.lm_head",     "gpt.ln_f":...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `mel_pos_embedding`

Occurrences: 1

Context: ...der_model.model.decoder.input_embeds_layer",     "mel_pos_embedding.emb": "speech_decoder_model.model.decoder.positio...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `original_key`

Occurrences: 6

Context: ...ts_keys = sorted(original_weights.keys())     for original_key in original_weights_keys:         updated_key = o...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `original_weights`

Occurrences: 13

Context: ...ent_index - 1) / 2)   def convert_encoder_weights(original_weights):     converted_weights = {}     original_weights...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `original_weights_keys`

Occurrences: 4

Context: ...original_weights):     converted_weights = {}     original_weights_keys = sorted(original_weights.keys())     for origina...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `out_proj`

Occurrences: 3

Context: ...p.fc2",     "1.wrap": "self_attn",     "to_out": "out_proj",     "to_q": "q_proj",     "to_k": "k_proj",    ...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...Please enter full path)",     )     args = parser.parse_args()      convert_clvp_weights(args.checkpoint_path,...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `position_embeds_layer`

Occurrences: 1

Context: ...bedding.emb": "speech_decoder_model.model.decoder.position_embeds_layer",     "gpt.h": "speech_decoder_model.model.decode...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `post_attention_layernorm`

Occurrences: 1

Context: ...ers",     "ln_1": "input_layernorm",     "ln_2": "post_attention_layernorm", }   def update_index(present_index):     if pre...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `post_attention_rmsnorm`

Occurrences: 2

Context: ...iginal_key         # for input_rmsnorm.weight and post_attention_rmsnorm.weight         if "0.0.g" in updated_key:        ...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `present_index`

Occurrences: 9

Context: ... "post_attention_layernorm", }   def update_index(present_index):     if present_index % 2 == 0:         return i...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `proj_out`

Occurrences: 1

Context: ...,             )             continue          if "proj_out" in updated_key:             converted_weights[f"...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 5

Context: ...    )   def convert_clvp_weights(checkpoint_path, pytorch_dump_folder_path):     converted_checkpoint = {}      for each_mod...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `q_proj`

Occurrences: 3

Context: ...elf_attn",     "to_out": "out_proj",     "to_q": "q_proj",     "to_k": "k_proj",     "to_v": "v_proj",    ...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `repo_id`

Occurrences: 3

Context: ...weights   def _download(url: str, root: str):     repo_id = f"{url.split('/')[3]}/{url.split('/')[4]}"     ...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...dict(converted_checkpoint, strict=True)     model.save_pretrained(pytorch_dump_folder_path)     print(f"Model saved...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `self_attn`

Occurrences: 1

Context: ...1",     "1.wrap.net.3": "mlp.fc2",     "1.wrap": "self_attn",     "to_out": "out_proj",     "to_q": "q_proj",...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `speech_decoder_model`

Occurrences: 10

Context: ...oder.text_position_embedding",     "final_norm": "speech_decoder_model.final_norm",     "mel_head": "speech_decoder_mode...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `speech_emb`

Occurrences: 1

Context: ..._emb": "text_encoder_model.token_embedding",     "speech_emb": "speech_encoder_model.token_embedding",     "1....

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `speech_encoder_model`

Occurrences: 4

Context: ...   "speech_transformer.transformer.attn_layers": "speech_encoder_model",     "text_transformer.transformer.norm": "text_...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `speech_transformer`

Occurrences: 2

Context: ...nsformer.attn_layers": "text_encoder_model",     "speech_transformer.transformer.attn_layers": "speech_encoder_model",...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `split_size`

Occurrences: 4

Context: ...original_weights[updated_key].squeeze(-1).T.split(split_size=dim, dim=0)             else:                 sli...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `sub_dim`

Occurrences: 9

Context: ...b/main/.models/autoregressive.pth", }  dim = 1024 sub_dim = dim // 16  CLVP_ENCODERS_MAPPING = {     "text_...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `text_emb`

Occurrences: 1

Context: ..._latent": "speech_encoder_model.projection",     "text_emb": "text_encoder_model.token_embedding",     "spee...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `text_embedding`

Occurrences: 1

Context: ...ight": ".weight",     ".norm.bias": ".bias",     "text_embedding": "conditioning_encoder.text_token_embedding",   ...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `text_encoder_model`

Occurrences: 4

Context: ...     "text_transformer.transformer.attn_layers": "text_encoder_model",     "speech_transformer.transformer.attn_layers...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `text_head`

Occurrences: 1

Context: ...ated_key or "attn.masked_bias" in updated_key or "text_head" in updated_key:             original_weights.pop...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `text_pos_embedding`

Occurrences: 1

Context: ..."conditioning_encoder.text_token_embedding",     "text_pos_embedding.emb": "conditioning_encoder.text_position_embeddi...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `text_position_embedding`

Occurrences: 1

Context: ...  "text_pos_embedding.emb": "conditioning_encoder.text_position_embedding",     "final_norm": "speech_decoder_model.final_n...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `text_token_embedding`

Occurrences: 1

Context: ...ias",     "text_embedding": "conditioning_encoder.text_token_embedding",     "text_pos_embedding.emb": "conditioning_enc...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `text_transformer`

Occurrences: 2

Context: ...b_dim = dim // 16  CLVP_ENCODERS_MAPPING = {     "text_transformer.transformer.attn_layers": "text_encoder_model",  ...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `to_k`

Occurrences: 1

Context: ... "to_out": "out_proj",     "to_q": "q_proj",     "to_k": "k_proj",     "to_v": "v_proj",     "temperatur...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `to_out`

Occurrences: 1

Context: ...et.3": "mlp.fc2",     "1.wrap": "self_attn",     "to_out": "out_proj",     "to_q": "q_proj",     "to_k": "...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `to_q`

Occurrences: 1

Context: ...rap": "self_attn",     "to_out": "out_proj",     "to_q": "q_proj",     "to_k": "k_proj",     "to_v": "v_...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `to_speech_latent`

Occurrences: 1

Context: ...xt_latent": "text_encoder_model.projection",     "to_speech_latent": "speech_encoder_model.projection",     "text_em...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `to_text_latent`

Occurrences: 1

Context: ...m": "speech_encoder_model.final_layer_norm",     "to_text_latent": "text_encoder_model.projection",     "to_speech...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `to_v`

Occurrences: 1

Context: ...     "to_q": "q_proj",     "to_k": "k_proj",     "to_v": "v_proj",     "temperature": "logit_scale", }  ...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `token_embedding`

Occurrences: 2

Context: ....projection",     "text_emb": "text_encoder_model.token_embedding",     "speech_emb": "speech_encoder_model.token_e...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `torch`

Occurrences: 7

Context: ...t for CLVP """  import argparse import os  import torch from huggingface_hub import hf_hub_download  from...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...from huggingface_hub import hf_hub_download  from transformers import ClvpConfig, ClvpModelForConditionalGenerat...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `update_index`

Occurrences: 2

Context: ...,     "ln_2": "post_attention_layernorm", }   def update_index(present_index):     if present_index % 2 == 0:   ...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `updated_index`

Occurrences: 2

Context: ...ent_index = updated_key.split(".")[4]             updated_index = update_index(int(present_index))             up...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `updated_key`

Occurrences: 37

Context: ...or original_key in original_weights_keys:         updated_key = original_key         # for input_rmsnorm.weight...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `v_proj`

Occurrences: 3

Context: ..._q": "q_proj",     "to_k": "k_proj",     "to_v": "v_proj",     "temperature": "logit_scale", }  CLVP_DECOD...

[View in documentation](convert_clvp_to_hf.py_docs.md)

### `weights_only`

Occurrences: 2

Context: ...= torch.load(each_model_path, map_location="cpu", weights_only=True)         else:             decoder_checkpoin...

[View in documentation](convert_clvp_to_hf.py_docs.md)

