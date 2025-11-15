# Keywords: convert_marian_to_pytorch.py

**File**: `src/transformers/models/marian/convert_marian_to_pytorch.py`
**Keywords extracted**: 236

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...s/tatoeba/README.md     """     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `BaseLoader`

Occurrences: 2

Context: ...   yaml_cfg = yaml.load(cfg_str[:-1], Loader=yaml.BaseLoader)     return cast_marian_config(yaml_cfg)   def fi...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `FloatTensor`

Occurrences: 5

Context: ...c"]:             wemb_tensor = nn.Parameter(torch.FloatTensor(self.wemb))             bias_tensor = nn.Paramete...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `ImportError`

Occurrences: 2

Context: ...est_dir):     try:         import wget     except ImportError:         raise ImportError("you must pip install ...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `MarianConfig`

Occurrences: 2

Context: ...n from tqdm import tqdm  from transformers import MarianConfig, MarianMTModel, MarianTokenizer   def remove_suff...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `MarianTokenizer`

Occurrences: 2

Context: ... transformers import MarianConfig, MarianMTModel, MarianTokenizer   def remove_suffix(text: str, suffix: str):     ...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...()     return sd   def load_layers_(layer_lst: nn.ModuleList, opus_state: dict, converter, is_decoder=False): ...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...re is not in state dictionary")             raise NotImplementedError("Need to convert layernorm_embedding")          i...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `OpusState`

Occurrences: 2

Context: ..._bias": "encoder_attn_layer_norm.bias", }   class OpusState:     def __init__(self, source_dir, eos_token_id=...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `Path`

Occurrences: 17

Context: ...t import time import warnings from pathlib import Path from typing import Union from zipfile import ZipF...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... type=str, default=None, help="Path to the output PyTorch model.")     args = parser.parse_args()      sour...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `SentencePiece`

Occurrences: 1

Context: ...ad, test_set_url in tqdm(model_list):         if "SentencePiece" not in prepro:  # dont convert BPE models.      ...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...dct[v]     try:         return int(v)     except (TypeError, ValueError):         return v   def cast_marian_...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `Union`

Occurrences: 2

Context: ...nings from pathlib import Path from typing import Union from zipfile import ZipFile  import numpy as np i...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 19

Context: ...try:         return int(v)     except (TypeError, ValueError):         return v   def cast_marian_config(raw_c...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `ZipFile`

Occurrences: 2

Context: ...Path from typing import Union from zipfile import ZipFile  import numpy as np import torch from huggingface...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...tn_layer_norm.bias", }   class OpusState:     def __init__(self, source_dir, eos_token_id=0):         npz_pa...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `_cast_yaml_str`

Occurrences: 2

Context: ...add), axis=1)     return new_embs, new_bias   def _cast_yaml_str(v):     bool_dct = {"true": True, "false": False}...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `_check_layer_entries`

Occurrences: 2

Context: ...ror("Wtype key in state dictionary")         self._check_layer_entries()         self.cfg = cfg         hidden_size, int...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `_parse_readme`

Occurrences: 2

Context: ...E.md").readlines())             results[p.name] = _parse_readme(lns)     return [(k, v["pre-processing"], v["down...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `activation_function`

Occurrences: 1

Context: ...,             d_model=cfg["dim-emb"],             activation_function=cfg["transformer-ffn-activation"],             pa...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--src",         type=str,         help=...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `add_emb_entries`

Occurrences: 4

Context: ...in a and tgt_lang in b]     return matching   def add_emb_entries(wemb, final_bias, n_special_tokens=1):     vsize,...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `add_final_layer_norm`

Occurrences: 1

Context: ...transformer-dropout param.             # default: add_final_layer_norm=False,             num_beams=decoder_yml["beam-si...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `add_special_tokens_to_vocab`

Occurrences: 2

Context: ...n list(model_dir.glob("*trg.vocab.yml"))[0]   def add_special_tokens_to_vocab(model_dir: Path, separate_vocab=False) -> None:  ...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `add_to_vocab_`

Occurrences: 4

Context: ...on(dct, dest_dir / "tokenizer_config.json")   def add_to_vocab_(vocab: dict[str, int], special_tokens: list[str])...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ions and # limitations under the License.  import argparse import json import os import socket import time i...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `assumed_settings`

Occurrences: 2

Context: ...def check_marian_cfg_assumptions(marian_cfg):     assumed_settings = {         "layer-normalization": False,        ...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `bad_words_ids`

Occurrences: 1

Context: ...der_start_token_id=self.pad_token_id,             bad_words_ids=[[self.pad_token_id]],             max_length=512...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `bias_tensor`

Occurrences: 3

Context: ...rameter(torch.FloatTensor(self.wemb))             bias_tensor = nn.Parameter(torch.FloatTensor(self.final_bias)...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `bias_to_add`

Occurrences: 2

Context: ...ew_embs = np.concatenate([wemb, embs_to_add])     bias_to_add = np.zeros((n_special_tokens, 1))     new_bias = ...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `bool_dct`

Occurrences: 3

Context: ...n new_embs, new_bias   def _cast_yaml_str(v):     bool_dct = {"true": True, "false": False}     if not isins...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ...    forced_eos_token_id=eos_token_id,             bos_token_id=0,             max_position_embeddings=cfg["dim-e...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `cast_marian_config`

Occurrences: 3

Context: ...t (TypeError, ValueError):         return v   def cast_marian_config(raw_cfg: dict[str, str]) -> dict:     return {k: ...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `cfg_str`

Occurrences: 2

Context: ..._from_state_dict(opus_dict):     import yaml      cfg_str = "".join([chr(x) for x in opus_dict[CONFIG_KEY]]...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `check_equal`

Occurrences: 1

Context: ...")         save_tokenizer_config(model_dir)   def check_equal(marian_cfg, k1, k2):     v1, v2 = marian_cfg[k1],...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `check_marian_cfg_assumptions`

Occurrences: 2

Context: ...(f"hparams {k1},{k2} differ: {v1} != {v2}")   def check_marian_cfg_assumptions(marian_cfg):     assumed_settings = {         "la...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `context_bk`

Occurrences: 1

Context: ... "context_Wv": "encoder_attn.v_proj.weight",     "context_bk": "encoder_attn.k_proj.bias",     "context_bo": "...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `context_bo`

Occurrences: 1

Context: ...   "context_bk": "encoder_attn.k_proj.bias",     "context_bo": "encoder_attn.out_proj.bias",     "context_bq":...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `context_bq`

Occurrences: 1

Context: ... "context_bo": "encoder_attn.out_proj.bias",     "context_bq": "encoder_attn.q_proj.bias",     "context_bv": "...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `context_bv`

Occurrences: 1

Context: ...   "context_bq": "encoder_attn.q_proj.bias",     "context_bv": "encoder_attn.v_proj.bias",     "context_Wo_ln_...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `convert`

Occurrences: 7

Context: ...        if "SentencePiece" not in prepro:  # dont convert BPE models.             continue         if not o...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `convert_all_sentencepiece_models`

Occurrences: 1

Context: ...+ ".test.txt") for k, v in results.items()]   def convert_all_sentencepiece_models(model_list=None, repo_path=None, dest_dir=Path("m...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `convert_encoder_layer`

Occurrences: 2

Context: ...n(prefix) :]     return text  # or whatever   def convert_encoder_layer(opus_dict, layer_prefix: str, converter: dict):  ...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `convert_hf_name_to_opus_name`

Occurrences: 2

Context: ...r, grp_name)     return x.replace("+", "_")   def convert_hf_name_to_opus_name(hf_model_name):     """     Relies on the assumpt...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `convert_opus_name_to_hf_name`

Occurrences: 2

Context: .../master/models/" ORG_NAME = "Helsinki-NLP/"   def convert_opus_name_to_hf_name(x):     """For OPUS-MT-Train/ DEPRECATED"""     f...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `convert_whole_dir`

Occurrences: 1

Context: ...move(fname)     return src, mar_model, gold   def convert_whole_dir(path=Path("marian_ckpt/")):     for subdir in tqd...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `d_model`

Occurrences: 3

Context: ...wemb, final_bias, n_special_tokens=1):     vsize, d_model = wemb.shape     embs_to_add = np.zeros((n_specia...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `dec_wemb`

Occurrences: 2

Context: ...], self.state_dict[BIAS_KEY], 1)             self.dec_wemb, self.final_bias = add_emb_entries(              ...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `decoder_attention_heads`

Occurrences: 1

Context: ...     encoder_layers=cfg["enc-depth"],             decoder_attention_heads=cfg["transformer-heads"],             encoder_att...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `decoder_ff_logit_out_b`

Occurrences: 2

Context: ...for {k} expected {v} got {actual}")   BIAS_KEY = "decoder_ff_logit_out_b" BART_CONVERTER = {  # for each encoder and decod...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 1

Context: ...ntion_heads=cfg["transformer-heads"],             decoder_ffn_dim=cfg["transformer-dim-ffn"],             encoder_f...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `decoder_l`

Occurrences: 2

Context: ...er in enumerate(layer_lst):         layer_tag = f"decoder_l{i + 1}_" if is_decoder else f"encoder_l{i + 1}_" ...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `decoder_layers`

Occurrences: 1

Context: ...mbeddings=cfg["tied-embeddings-src"],             decoder_layers=cfg["dec-depth"],             encoder_layers=cfg[...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `decoder_start_token_id`

Occurrences: 1

Context: ...  num_beams=decoder_yml["beam-size"],             decoder_start_token_id=self.pad_token_id,             bad_words_ids=[[se...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `decoder_vocab_size`

Occurrences: 3

Context: ...b_size"] = self.pad_token_id + 1             cfg["decoder_vocab_size"] = self.pad_token_id + 1          if cfg["vocab_...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `decoder_wemb_tensor`

Occurrences: 2

Context: ...er.embed_tokens.weight = wemb_tensor              decoder_wemb_tensor = nn.Parameter(torch.FloatTensor(self.dec_wemb)) ...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `decoder_yml`

Occurrences: 2

Context: ...smatched")          # Process decoder.yml         decoder_yml = cast_marian_config(load_yaml(source_dir / "deco...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `dest_dir`

Occurrences: 28

Context: ...ast_marian_config(yaml_cfg)   def find_model_file(dest_dir):  # this one better     model_files = list(Path(...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `dim_emb`

Occurrences: 1

Context: ...dden size {hidden_size} and configured size {cfg['dim_emb']} mismatched")          # Process decoder.yml   ...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `download_and_unzip`

Occurrences: 2

Context: ... if not os.path.exists(save_dir / k):             download_and_unzip(download, save_dir / k)         pair_name = conve...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `dry_run`

Occurrences: 3

Context: ..._REPO,     save_dir=Path("marian_converted"),     dry_run=False,     extra_metadata={}, ) -> str:     """  ...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `embed_positions`

Occurrences: 2

Context: ...ate_dict["Wpos"])             model.model.encoder.embed_positions.weight = wpos_tensor             model.model.deco...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `embed_tokens`

Occurrences: 5

Context: ...ght = wemb_tensor             model.model.encoder.embed_tokens = model.model.decoder.embed_tokens = model.model....

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `embs_to_add`

Occurrences: 2

Context: ...al_tokens=1):     vsize, d_model = wemb.shape     embs_to_add = np.zeros((n_special_tokens, d_model))     new_e...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `en_el_es_fi`

Occurrences: 2

Context: ...h_HK+zh_tw+zh_TW+zh_yue+zhs+zht+zh",     "opus-mt-en_el_es_fi-en_el_es_fi": "en+el+es+fi-en+el+es+fi",     "opu...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ...ntion_heads=cfg["transformer-heads"],             encoder_attention_heads=cfg["transformer-heads"],             decoder_ffn...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `encoder_attn`

Occurrences: 8

Context: ...     # Decoder Cross Attention     "context_Wk": "encoder_attn.k_proj.weight",     "context_Wo": "encoder_attn.o...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `encoder_attn_layer_norm`

Occurrences: 2

Context: ...er_attn.v_proj.bias",     "context_Wo_ln_scale": "encoder_attn_layer_norm.weight",     "context_Wo_ln_bias": "encoder_attn_...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `encoder_emb_ln_scale_pre`

Occurrences: 2

Context: ...      if cfg.normalize_embedding:             if "encoder_emb_ln_scale_pre" not in state_dict:                 raise ValueEr...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 1

Context: ...r_ffn_dim=cfg["transformer-dim-ffn"],             encoder_ffn_dim=cfg["transformer-dim-ffn"],             d_model=c...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `encoder_l`

Occurrences: 2

Context: ...r_tag = f"decoder_l{i + 1}_" if is_decoder else f"encoder_l{i + 1}_"         sd = convert_encoder_layer(opus_...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `encoder_layers`

Occurrences: 1

Context: ...     decoder_layers=cfg["dec-depth"],             encoder_layers=cfg["enc-depth"],             decoder_attention_h...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `eos_token_id`

Occurrences: 9

Context: ...ass OpusState:     def __init__(self, source_dir, eos_token_id=0):         npz_path = find_model_file(source_dir...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 3

Context: ...ir / f"opus-mt-{hf_model_name}"     sub_dir.mkdir(exist_ok=True)     dest = sub_dir / "README.md"     dest.o...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `extra_keys`

Occurrences: 3

Context: ...t {len(self.decoder_l1)}")      @property     def extra_keys(self):         extra = []         for k in self.s...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `extra_markdown`

Occurrences: 2

Context: ...epo_root))      # combine with opus markdown      extra_markdown = (         f"### {hf_model_name}\n\n* source gro...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `extra_metadata`

Occurrences: 2

Context: ...=Path("marian_converted"),     dry_run=False,     extra_metadata={}, ) -> str:     """     Copy the most recent mo...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `fetch_test_set`

Occurrences: 1

Context: ...p(f, x) -> list:     return list(map(f, x))   def fetch_test_set(test_set_url):     import wget      fname = wget....

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `ffn_ffn_ln_bias`

Occurrences: 1

Context: ...fn_ffn_ln_scale": "final_layer_norm.weight",     "ffn_ffn_ln_bias": "final_layer_norm.bias",     # Decoder Cross At...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `ffn_ffn_ln_scale`

Occurrences: 1

Context: ...W2": "fc2.weight",     "ffn_b2": "fc2.bias",     "ffn_ffn_ln_scale": "final_layer_norm.weight",     "ffn_ffn_ln_bias...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `fi_nb_no_nn_ru_sv_en`

Occurrences: 1

Context: ..."es-nb_NO+nb+nn_NO+nn+nog+no_nb+no",     "opus-mt-fi_nb_no_nn_ru_sv_en-SAMI": "fi+nb+no+nn+ru+sv+en-se+sma+smj+smn+sms",...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `final_bias`

Occurrences: 6

Context: ...]     return matching   def add_emb_entries(wemb, final_bias, n_special_tokens=1):     vsize, d_model = wemb.s...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...   "ffn_b2": "fc2.bias",     "ffn_ffn_ln_scale": "final_layer_norm.weight",     "ffn_ffn_ln_bias": "final_layer_norm...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `final_logits_bias`

Occurrences: 1

Context: ...r.embed_tokens.weight.data.clone()          model.final_logits_bias = bias_tensor          if "Wpos" in state_dict:  ...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `find_model_file`

Occurrences: 2

Context: ...er)     return cast_marian_config(yaml_cfg)   def find_model_file(dest_dir):  # this one better     model_files = l...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `find_pretrained_model`

Occurrences: 1

Context: ...    layer.load_state_dict(sd, strict=False)   def find_pretrained_model(src_lang: str, tgt_lang: str) -> list[str]:     "...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `find_src_vocab_file`

Occurrences: 2

Context: ...eturn list(model_dir.glob("*vocab.yml"))[0]   def find_src_vocab_file(model_dir):     return list(model_dir.glob("*src....

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `find_tgt_vocab_file`

Occurrences: 2

Context: ...n list(model_dir.glob("*src.vocab.yml"))[0]   def find_tgt_vocab_file(model_dir):     return list(model_dir.glob("*trg....

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `find_vocab_file`

Occurrences: 2

Context: ...+ added         added += 1     return added   def find_vocab_file(model_dir):     return list(model_dir.glob("*voca...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `forced_eos_token_id`

Occurrences: 1

Context: ...           eos_token_id=eos_token_id,             forced_eos_token_id=eos_token_id,             bos_token_id=0,        ...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...ecoder_embeddings)         return MarianTokenizer.from_pretrained(str(self.source_dir))      def load_marian_model(...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ... to convert {self.extra_keys}")          if model.get_input_embeddings().padding_idx != self.pad_token_id:             r...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `get_system_metadata`

Occurrences: 2

Context: ...rn remove_prefix(opus_w_prefix, "opus-mt-")   def get_system_metadata(repo_root):     import git      return {         ...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `grp_name`

Occurrences: 2

Context: ..."For OPUS-MT-Train/ DEPRECATED"""     for substr, grp_name in GROUPS:         x = x.replace(substr, grp_name...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `helsinki_git_sha`

Occurrences: 1

Context: ...repo_root):     import git      return {         "helsinki_git_sha": git.Repo(path=repo_root, search_parent_director...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `hf_api`

Occurrences: 1

Context: ...ort numpy as np import torch from huggingface_hub.hf_api import list_models from torch import nn from tqdm...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `hf_config`

Occurrences: 2

Context: ...   check_marian_cfg_assumptions(cfg)         self.hf_config = MarianConfig(             vocab_size=cfg["vocab...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `hf_model_name`

Occurrences: 13

Context: ...lace("+", "_")   def convert_hf_name_to_opus_name(hf_model_name):     """     Relies on the assumption that there...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `hf_name`

Occurrences: 1

Context: ...rc), ",".join(opus_tgt)     metadata = {         "hf_name": hf_model_name,         "source_languages": s,  ...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...ck_layer_entries()         self.cfg = cfg         hidden_size, intermediate_shape = self.state_dict["encoder_l1...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ort ZipFile  import numpy as np import torch from huggingface_hub.hf_api import list_models from torch import nn fr...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `huggingface_hub.hf_api`

Occurrences: 1

Context: ...ort ZipFile  import numpy as np import torch from huggingface_hub.hf_api import list_models from torch import nn from tqdm...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `intermediate_shape`

Occurrences: 1

Context: ...ies()         self.cfg = cfg         hidden_size, intermediate_shape = self.state_dict["encoder_l1_ffn_W1"].shape     ...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `is_decoder`

Occurrences: 3

Context: ..._lst: nn.ModuleList, opus_state: dict, converter, is_decoder=False):     for i, layer in enumerate(layer_lst):...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `json`

Occurrences: 8

Context: ...ations under the License.  import argparse import json import os import socket import time import warnin...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `k_proj`

Occurrences: 4

Context: ...lf_attn.q_proj.weight",     "self_Wk": "self_attn.k_proj.weight",     "self_Wv": "self_attn.v_proj.weight"...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `layer_lst`

Occurrences: 2

Context: ...sor(v).squeeze()     return sd   def load_layers_(layer_lst: nn.ModuleList, opus_state: dict, converter, is_d...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `layer_prefix`

Occurrences: 6

Context: ...r whatever   def convert_encoder_layer(opus_dict, layer_prefix: str, converter: dict):     sd = {}     for k in ...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `layer_tag`

Occurrences: 2

Context: ...    for i, layer in enumerate(layer_lst):         layer_tag = f"decoder_l{i + 1}_" if is_decoder else f"encod...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `layernorm_embedding`

Occurrences: 1

Context: ...       raise NotImplementedError("Need to convert layernorm_embedding")          if self.extra_keys:             raise ...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `list_models`

Occurrences: 2

Context: ...p import torch from huggingface_hub.hf_api import list_models from torch import nn from tqdm import tqdm  from ...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...if self.cfg["tied-embeddings"]:             model.lm_head.weight.data = model.model.decoder.embed_tokens.we...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `lmap`

Occurrences: 4

Context: ...opus-mt-{pair_name}")     return save_paths   def lmap(f, x) -> list:     return list(map(f, x))   def f...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `load_config_from_state_dict`

Occurrences: 2

Context: ...items()}   CONFIG_KEY = "special:model.yml"   def load_config_from_state_dict(opus_dict):     import yaml      cfg_str = "".joi...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `load_layers_`

Occurrences: 3

Context: ...] = torch.tensor(v).squeeze()     return sd   def load_layers_(layer_lst: nn.ModuleList, opus_state: dict, conve...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `load_marian_model`

Occurrences: 2

Context: ...er.from_pretrained(str(self.source_dir))      def load_marian_model(self) -> MarianMTModel:         state_dict, cfg =...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...r(opus_state, layer_tag, converter)         layer.load_state_dict(sd, strict=False)   def find_pretrained_model(src...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `load_tokenizer`

Occurrences: 2

Context: ...ce_dir = source_dir         self.tokenizer = self.load_tokenizer()         # retrieve EOS token and set correctly ...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `load_yaml`

Occurrences: 5

Context: ...) -> None:     if separate_vocab:         vocab = load_yaml(find_src_vocab_file(model_dir))         vocab = {...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `make_registry`

Occurrences: 2

Context: ... # if dry_run:     return content, metadata   def make_registry(repo_path="Opus-MT-train/models"):     if not (Pa...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `mar_model`

Occurrences: 4

Context: ...s[::4])     gold = lmap(str.strip, lns[1::4])     mar_model = lmap(str.strip, lns[2::4])     if not (len(gold...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `marian_cfg`

Occurrences: 5

Context: ...ave_tokenizer_config(model_dir)   def check_equal(marian_cfg, k1, k2):     v1, v2 = marian_cfg[k1], marian_cfg...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `marian_ckpt`

Occurrences: 2

Context: ...)):     """Requires 300GB"""     save_dir = Path("marian_ckpt")     dest_dir = Path(dest_dir)     dest_dir.mkdi...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `marian_converted`

Occurrences: 3

Context: ...r,     repo_root=DEFAULT_REPO,     save_dir=Path("marian_converted"),     dry_run=False,     extra_metadata={}, ) ->...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `marian_original_config`

Occurrences: 1

Context: ...dir)      # save_json(opus_state.cfg, dest_dir / "marian_original_config.json")     # ^^ Uncomment to save human readable ...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `max_length`

Occurrences: 1

Context: ... bad_words_ids=[[self.pad_token_id]],             max_length=512,         )      def _check_layer_entries(self...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...token_id,             bos_token_id=0,             max_position_embeddings=cfg["dim-emb"],             scale_embedding=True,...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `model_card_dir`

Occurrences: 1

Context: ...us, and add metadata. upload command: aws s3 sync model_card_dir     s3://models.huggingface.co/bert/Helsinki-NLP/...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `model_dir`

Occurrences: 15

Context: ...added += 1     return added   def find_vocab_file(model_dir):     return list(model_dir.glob("*vocab.yml"))[0...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `model_file`

Occurrences: 2

Context: ...und more than one model file: {model_files}")     model_file = model_files[0]     return model_file   # Group ...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `model_files`

Occurrences: 4

Context: ...find_model_file(dest_dir):  # this one better     model_files = list(Path(dest_dir).glob("*.npz"))     if len(m...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `model_ids`

Occurrences: 2

Context: ...-NLP/opus-mt-"     model_list = list_models()     model_ids = [x.id for x in model_list if x.id.startswith("H...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `model_list`

Occurrences: 6

Context: ...tput."""     prefix = "Helsinki-NLP/opus-mt-"     model_list = list_models()     model_ids = [x.id for x in mo...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `n_dash`

Occurrences: 2

Context: ...}     for p in Path(repo_path).iterdir():         n_dash = p.name.count("-")         if n_dash == 0:      ...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `n_special_tokens`

Occurrences: 3

Context: ... matching   def add_emb_entries(wemb, final_bias, n_special_tokens=1):     vsize, d_model = wemb.shape     embs_to_a...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `new_bias`

Occurrences: 2

Context: ...bias_to_add = np.zeros((n_special_tokens, 1))     new_bias = np.concatenate((final_bias, bias_to_add), axis=...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `new_embs`

Occurrences: 2

Context: ...o_add = np.zeros((n_special_tokens, d_model))     new_embs = np.concatenate([wemb, embs_to_add])     bias_to...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `no_nb`

Occurrences: 4

Context: ...mj+smn+sms", "SAMI"),     ("nb_NO+nb+nn_NO+nn+nog+no_nb+no", "NORWAY"),     ("ga+cy+br+gd+kw+gv", "CELTIC...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `normalize_embedding`

Occurrences: 2

Context: ..."],             scale_embedding=True,             normalize_embedding="n" in cfg["transformer-preprocess"],            ...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `npz_path`

Occurrences: 2

Context: ...init__(self, source_dir, eos_token_id=0):         npz_path = find_model_file(source_dir)         self.state_...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `num_added`

Occurrences: 4

Context: ...b = {k: int(v) for k, v in vocab.items()}         num_added = add_to_vocab_(vocab, ["<pad>"])         save_js...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `num_beams`

Occurrences: 1

Context: ... default: add_final_layer_norm=False,             num_beams=decoder_yml["beam-size"],             decoder_sta...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `numpy`

Occurrences: 1

Context: ... import Union from zipfile import ZipFile  import numpy as np import torch from huggingface_hub.hf_api im...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `opus`

Occurrences: 28

Context: ...tgt_lang as output."""     prefix = "Helsinki-NLP/opus-mt-"     model_list = list_models()     model_ids...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `opus_dict`

Occurrences: 5

Context: ...n text  # or whatever   def convert_encoder_layer(opus_dict, layer_prefix: str, converter: dict):     sd = {}...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `opus_name`

Occurrences: 5

Context: ...name = remove_prefix(hf_model_name, ORG_NAME)     opus_name: str = convert_hf_name_to_opus_name(hf_model_name...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `opus_readme_path`

Occurrences: 4

Context: ...d either OPUS-MT-train or Tatoeba-Challenge")     opus_readme_path = Path(repo_root).joinpath("models", opus_name, "...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `opus_readme_url`

Occurrences: 1

Context: ...ages": s,         "target_languages": t,         "opus_readme_url": readme_url,         "original_repo": repo_root,...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `opus_src`

Occurrences: 2

Context: ...f"Readme file {opus_readme_path} not found")      opus_src, opus_tgt = [x.split("+") for x in opus_name.spli...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `opus_state`

Occurrences: 6

Context: ...n sd   def load_layers_(layer_lst: nn.ModuleList, opus_state: dict, converter, is_decoder=False):     for i, l...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `opus_test`

Occurrences: 1

Context: ...rt wget      fname = wget.download(test_set_url, "opus_test.txt")     lns = Path(fname).open().readlines()   ...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `opus_tgt`

Occurrences: 2

Context: ...ile {opus_readme_path} not found")      opus_src, opus_tgt = [x.split("+") for x in opus_name.split("-")]   ...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `opus_w_prefix`

Occurrences: 3

Context: ...  if hf_model_name in GROUP_TO_OPUS_NAME:         opus_w_prefix = GROUP_TO_OPUS_NAME[hf_model_name]     else:    ...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `original_repo`

Occurrences: 1

Context: ...,         "opus_readme_url": readme_url,         "original_repo": repo_root,         "tags": ["translation"],    ...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `out_proj`

Occurrences: 4

Context: ...lf_attn.v_proj.weight",     "self_Wo": "self_attn.out_proj.weight",     "self_bq": "self_attn.q_proj.bias", ...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `pad_token_id`

Occurrences: 11

Context: ...], self.state_dict[BIAS_KEY], 1)             self.pad_token_id = self.wemb.shape[0] - 1             cfg["vocab_s...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ..._keys}")          if model.get_input_embeddings().padding_idx != self.pad_token_id:             raise ValueErro...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `pair_name`

Occurrences: 3

Context: ...ownload_and_unzip(download, save_dir / k)         pair_name = convert_opus_name_to_hf_name(k)         convert...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `pandas`

Occurrences: 1

Context: ...co/bert/Helsinki-NLP/ --dryrun     """     import pandas as pd      hf_model_name = remove_prefix(hf_model...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... to the output PyTorch model.")     args = parser.parse_args()      source_dir = Path(args.src)     if not sou...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...os import socket import time import warnings from pathlib import Path from typing import Union from zipfile...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `port_machine`

Occurrences: 1

Context: ...nt_directories=True).head.object.hexsha,         "port_machine": socket.gethostname(),         "port_time": time...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `port_time`

Occurrences: 1

Context: ...   "port_machine": socket.gethostname(),         "port_time": time.strftime("%Y-%m-%d-%H:%M"),     }   # docs...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `pt_br`

Occurrences: 4

Context: ...s_MX+es_NI+es_PA+es_PE+es_PR+es_SV+es_UY+es_VE+pt+pt_br+pt_BR+pt_PT+gl+lad+an+mwl+it+it_IT+co"     "+nap+...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `pytorch_model`

Occurrences: 1

Context: ..._converted/{subdir.name}"         if (dest_dir / "pytorch_model.bin").exists():             continue         conv...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `q_proj`

Occurrences: 4

Context: ...coder and decoder layer     "self_Wq": "self_attn.q_proj.weight",     "self_Wk": "self_attn.k_proj.weight"...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `raw_cfg`

Occurrences: 2

Context: ...Error):         return v   def cast_marian_config(raw_cfg: dict[str, str]) -> dict:     return {k: _cast_ya...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `readme_url`

Occurrences: 3

Context: ...[x.split("+") for x in opus_name.split("-")]      readme_url = f"https://github.com/Helsinki-NLP/{repo_root}/t...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `remove_prefix`

Occurrences: 7

Context: ...len(suffix)]     return text  # or whatever   def remove_prefix(text: str, prefix: str):     if text.startswith(p...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `remove_suffix`

Occurrences: 1

Context: ...arianConfig, MarianMTModel, MarianTokenizer   def remove_suffix(text: str, suffix: str):     if text.endswith(suf...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `repo_path`

Occurrences: 8

Context: ...     return content, metadata   def make_registry(repo_path="Opus-MT-train/models"):     if not (Path(repo_pa...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `repo_root`

Occurrences: 9

Context: ...s_w_prefix, "opus-mt-")   def get_system_metadata(repo_root):     import git      return {         "helsinki_...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `save_dir`

Occurrences: 6

Context: ..._model_name: str,     repo_root=DEFAULT_REPO,     save_dir=Path("marian_converted"),     dry_run=False,     ...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `save_json`

Occurrences: 6

Context: ...me[:-1]), "separate_vocabs": separate_vocabs}     save_json(dct, dest_dir / "tokenizer_config.json")   def ad...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `save_paths`

Occurrences: 3

Context: ...h(dest_dir)     dest_dir.mkdir(exist_ok=True)     save_paths = []     if model_list is None:         model_lis...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...r)      # save tokenizer     opus_state.tokenizer.save_pretrained(dest_dir)      # save_json(opus_state.cfg, dest_d...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `save_tokenizer_config`

Occurrences: 3

Context: ...            subres[k] = v     return subres   def save_tokenizer_config(dest_dir: Path, separate_vocabs=False):     dname...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `scale_embedding`

Occurrences: 1

Context: ...x_position_embeddings=cfg["dim-emb"],             scale_embedding=True,             normalize_embedding="n" in cfg[...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `search_parent_directories`

Occurrences: 2

Context: ...     "helsinki_git_sha": git.Repo(path=repo_root, search_parent_directories=True).head.object.hexsha,         "transformers_g...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `self_attn`

Occurrences: 8

Context: ...or each encoder and decoder layer     "self_Wq": "self_attn.q_proj.weight",     "self_Wk": "self_attn.k_proj....

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 2

Context: ...elf_attn.out_proj.bias",     "self_Wo_ln_scale": "self_attn_layer_norm.weight",     "self_Wo_ln_bias": "self_attn_layer_...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `self_bk`

Occurrences: 1

Context: ...ht",     "self_bq": "self_attn.q_proj.bias",     "self_bk": "self_attn.k_proj.bias",     "self_bv": "self_a...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `self_bo`

Occurrences: 1

Context: ...as",     "self_bv": "self_attn.v_proj.bias",     "self_bo": "self_attn.out_proj.bias",     "self_Wo_ln_scal...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `self_bq`

Occurrences: 1

Context: ...     "self_Wo": "self_attn.out_proj.weight",     "self_bq": "self_attn.q_proj.bias",     "self_bk": "self_a...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `self_bv`

Occurrences: 1

Context: ...as",     "self_bk": "self_attn.k_proj.bias",     "self_bv": "self_attn.v_proj.bias",     "self_bo": "self_a...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `separate_vocab`

Occurrences: 3

Context: ... def add_special_tokens_to_vocab(model_dir: Path, separate_vocab=False) -> None:     if separate_vocab:         vo...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `separate_vocabs`

Occurrences: 4

Context: ...ubres   def save_tokenizer_config(dest_dir: Path, separate_vocabs=False):     dname = dest_dir.name.split("-")     ...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `share_encoder_decoder_embeddings`

Occurrences: 3

Context: ...       cfg["tied-embeddings"] = True         self.share_encoder_decoder_embeddings = cfg["tied-embeddings-src"]          # create th...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `socket`

Occurrences: 2

Context: ...se.  import argparse import json import os import socket import time import warnings from pathlib import P...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `source_dir`

Occurrences: 15

Context: ...").exists():             continue         convert(source_dir, dest_dir)   def _parse_readme(lns):     """Get l...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `source_lang`

Occurrences: 1

Context: ....split("-")     dct = {"target_lang": dname[-1], "source_lang": "-".join(dname[:-1]), "separate_vocabs": separa...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `source_languages`

Occurrences: 1

Context: ...ta = {         "hf_name": hf_model_name,         "source_languages": s,         "target_languages": t,         "opus...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `special_tokens`

Occurrences: 2

Context: ...json")   def add_to_vocab_(vocab: dict[str, int], special_tokens: list[str]):     start = max(vocab.values()) + 1 ...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `src_and_targ`

Occurrences: 2

Context: ...odel_list if x.id.startswith("Helsinki-NLP")]     src_and_targ = [         remove_prefix(m, prefix).lower().spli...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `src_lang`

Occurrences: 3

Context: ...ict(sd, strict=False)   def find_pretrained_model(src_lang: str, tgt_lang: str) -> list[str]:     """Find mo...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `src_name`

Occurrences: 1

Context: ...### {hf_model_name}\n\n* source group: {metadata['src_name']} \n* target group: "         f"{metadata['tgt_n...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 23

Context: ...z_path = find_model_file(source_dir)         self.state_dict = np.load(npz_path)         cfg = load_config_fro...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `state_keys`

Occurrences: 2

Context: ...       # self.state_dict['Wemb'].sha         self.state_keys = list(self.state_dict.keys())         if "Wtype"...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `static_position_embeddings`

Occurrences: 3

Context: ..."n" in cfg["transformer-preprocess"],             static_position_embeddings=not cfg["transformer-train-position-embeddings"],...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `sub_dir`

Occurrences: 4

Context: ... if dry_run:         return content, metadata     sub_dir = save_dir / f"opus-mt-{hf_model_name}"     sub_d...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `sub_keys`

Occurrences: 4

Context: ...yer_entries(self):         self.encoder_l1 = self.sub_keys("encoder_l1")         self.decoder_l1 = self.sub_...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `target_lang`

Occurrences: 1

Context: ...     dname = dest_dir.name.split("-")     dct = {"target_lang": dname[-1], "source_lang": "-".join(dname[:-1]),...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `target_languages`

Occurrences: 1

Context: ...del_name,         "source_languages": s,         "target_languages": t,         "opus_readme_url": readme_url,      ...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `target_vocab`

Occurrences: 1

Context: ... ["<pad>"])         save_json(vocab, model_dir / "target_vocab.json")         save_tokenizer_config(model_dir, s...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `test_set_url`

Occurrences: 3

Context: ...repo_path=repo_path)     for k, prepro, download, test_set_url in tqdm(model_list):         if "SentencePiece" n...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `tgt_lang`

Occurrences: 3

Context: ...False)   def find_pretrained_model(src_lang: str, tgt_lang: str) -> list[str]:     """Find models that can a...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `tgt_name`

Occurrences: 1

Context: ..._name']} \n* target group: "         f"{metadata['tgt_name']} \n*  OPUS readme: [{opus_name}]({readme_url})\...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...nsformer-train-position-embeddings"],             tie_word_embeddings=cfg["tied-embeddings"],             dropout=0.1, ...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `time`

Occurrences: 2

Context: ...gparse import json import os import socket import time import warnings from pathlib import Path from typ...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ...rianMTModel(cfg)          if "hidden_size" in cfg.to_dict():             raise ValueError("hidden_size is i...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `to_json`

Occurrences: 1

Context: ....open("w").write(content)     pd.Series(metadata).to_json(sub_dir / "metadata.json")      # if dry_run:    ...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `tokenizer_config`

Occurrences: 1

Context: ...: separate_vocabs}     save_json(dct, dest_dir / "tokenizer_config.json")   def add_to_vocab_(vocab: dict[str, int],...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `tokenizer_has_eos_token_id`

Occurrences: 2

Context: ...   # retrieve EOS token and set correctly         tokenizer_has_eos_token_id = (             hasattr(self.tokenizer, "eos_toke...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `torch`

Occurrences: 9

Context: ...zipfile import ZipFile  import numpy as np import torch from huggingface_hub.hf_api import list_models fr...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `tqdm`

Occurrences: 4

Context: ..._api import list_models from torch import nn from tqdm import tqdm  from transformers import MarianConfi...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 1

Context: ... from torch import nn from tqdm import tqdm  from transformers import MarianConfig, MarianMTModel, MarianTokeniz...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `transformers_git_sha`

Occurrences: 1

Context: ...nt_directories=True).head.object.hexsha,         "transformers_git_sha": git.Repo(path=".", search_parent_directories=Tr...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ime import warnings from pathlib import Path from typing import Union from zipfile import ZipFile  import ...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `unzip`

Occurrences: 2

Context: ...all wget")      filename = wget.download(url)     unzip(filename, dest_dir)     os.remove(filename)   def...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `v_proj`

Occurrences: 4

Context: ...lf_attn.k_proj.weight",     "self_Wv": "self_attn.v_proj.weight",     "self_Wo": "self_attn.out_proj.weigh...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...oken_id = self.wemb.shape[0] - 1             cfg["vocab_size"] = self.pad_token_id + 1         else:          ...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `warnings`

Occurrences: 4

Context: ...t json import os import socket import time import warnings from pathlib import Path from typing import Union...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `wemb_tensor`

Occurrences: 4

Context: ...  if self.cfg["tied-embeddings-src"]:             wemb_tensor = nn.Parameter(torch.FloatTensor(self.wemb))     ...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `wget`

Occurrences: 5

Context: ...))   def fetch_test_set(test_set_url):     import wget      fname = wget.download(test_set_url, "opus_te...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `wpos_tensor`

Occurrences: 3

Context: ...        print("Unexpected: got Wpos")             wpos_tensor = torch.tensor(state_dict["Wpos"])             mo...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `write_model_card`

Occurrences: 1

Context: ..._DIR = os.path.join(DEFAULT_REPO, "models")   def write_model_card(     hf_model_name: str,     repo_root=DEFAULT_RE...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `yaml`

Occurrences: 7

Context: ...oad_config_from_state_dict(opus_dict):     import yaml      cfg_str = "".join([chr(x) for x in opus_dict...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `yaml_cfg`

Occurrences: 2

Context: ...join([chr(x) for x in opus_dict[CONFIG_KEY]])     yaml_cfg = yaml.load(cfg_str[:-1], Loader=yaml.BaseLoader)...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `ze_zh`

Occurrences: 7

Context: ...p+scn+vec+sc+ro+la" ) GROUPS = [     ("cmn+cn+yue+ze_zh+zh_cn+zh_CN+zh_HK+zh_tw+zh_TW+zh_yue+zhs+zht+zh",...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `zh_cn`

Occurrences: 7

Context: ...vec+sc+ro+la" ) GROUPS = [     ("cmn+cn+yue+ze_zh+zh_cn+zh_CN+zh_HK+zh_tw+zh_TW+zh_yue+zhs+zht+zh", "ZH")...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `zh_tw`

Occurrences: 7

Context: ...OUPS = [     ("cmn+cn+yue+ze_zh+zh_cn+zh_CN+zh_HK+zh_tw+zh_TW+zh_yue+zhs+zht+zh", "ZH"),     (ROM_GROUP, ...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `zh_yue`

Occurrences: 7

Context: ... ("cmn+cn+yue+ze_zh+zh_cn+zh_CN+zh_HK+zh_tw+zh_TW+zh_yue+zhs+zht+zh", "ZH"),     (ROM_GROUP, "ROMANCE"),  ...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `zip_path`

Occurrences: 2

Context: ...) as f:         json.dump(content, f)   def unzip(zip_path: str, dest_dir: str) -> None:     with ZipFile(zi...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

### `zipfile`

Occurrences: 1

Context: ...pathlib import Path from typing import Union from zipfile import ZipFile  import numpy as np import torch f...

[View in documentation](convert_marian_to_pytorch.py_docs.md)

