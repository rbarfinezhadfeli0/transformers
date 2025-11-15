# Keywords: convert_biogpt_original_pytorch_checkpoint_to_pytorch.py

**File**: `src/transformers/models/biogpt/convert_biogpt_original_pytorch_checkpoint_to_pytorch.py`
**Keywords extracted**: 114

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `BioGptConfig`

Occurrences: 2

Context: ...rt shutil  import torch  from transformers import BioGptConfig, BioGptForCausalLM from transformers.models.biogp...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `BioGptTokenizer`

Occurrences: 1

Context: ...kens_map_file": None,         "tokenizer_class": "BioGptTokenizer",         "unk_token": "<unk>",     }      print(...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `Dictionary`

Occurrences: 3

Context: ...26bcea80fb06/fairseq/data/dictionary.py#L18 class Dictionary:     """A mapping from symbols to consecutive int...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `FileNotFoundError`

Occurrences: 1

Context: ...        self.add_from_file(fd)             except FileNotFoundError as fnfe:                 raise fnfe             e...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...         help=(             "Path to the official PyTorch checkpoint file which is expected to reside in th...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ...self and not overwrite:                     raise RuntimeError(                         f"Duplicate word found w...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `TOKENIZER_CONFIG_FILE`

Occurrences: 2

Context: ... from transformers.tokenization_utils_base import TOKENIZER_CONFIG_FILE from transformers.utils import WEIGHTS_NAME, logg...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `UnicodeError`

Occurrences: 1

Context: ...fe:                 raise fnfe             except UnicodeError:                 raise Exception(f"Incorrect enco...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 3

Context: ...sformers.models.biogpt.tokenization_biogpt import VOCAB_FILES_NAMES from transformers.tokenization_utils_base import ...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ... n=count, overwrite=overwrite)             except ValueError:                 raise ValueError("Incorrect dict...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `WEIGHTS_NAME`

Occurrences: 2

Context: ...ENIZER_CONFIG_FILE from transformers.utils import WEIGHTS_NAME, logging   logging.set_verbosity_warning()  json_...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `__contains__`

Occurrences: 1

Context: ...nary"""         return len(self.symbols)      def __contains__(self, sym):         return sym in self.indices   ...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `__eq__`

Occurrences: 1

Context: ...       self.nspecial = len(self.symbols)      def __eq__(self, other):         return self.indices == othe...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `__getitem__`

Occurrences: 1

Context: ...    return self.indices == other.indices      def __getitem__(self, idx):         if idx < len(self.symbols):  ...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `__init__`

Occurrences: 1

Context: ... from symbols to consecutive integers"""      def __init__(         self,         *,  # begin keyword-only a...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `__len__`

Occurrences: 1

Context: ...ymbols[idx]         return self.unk_word      def __len__(self):         """Returns the number of symbols i...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `_load_meta`

Occurrences: 2

Context: ...f.count.append(n)             return idx      def _load_meta(self, lines):         return 0      def add_from_...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `activation_dropout`

Occurrences: 2

Context: ...path, "config.json")      model_conf = {         "activation_dropout": args["activation_dropout"],         "architectu...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `activation_fn`

Occurrences: 1

Context: ...   "eos_token_id": 2,         "hidden_act": args["activation_fn"],         "hidden_dropout_prob": args["dropout"]...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--biogpt_checkpoint_path",         defa...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `add_from_file`

Occurrences: 3

Context: ...      ```         """         d = cls()         d.add_from_file(f)         return d      def add_symbol(self, wor...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `add_symbol`

Occurrences: 7

Context: ...  self.indices = {}         self.bos_index = self.add_symbol(bos)         self.pad_index = self.add_symbol(pad...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ons and # limitations under the License.   import argparse import json import os import re import shutil  im...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ..."],         "attention_probs_dropout_prob": args["attention_dropout"],         "bos_token_id": 0,         "eos_token_...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ... "architectures": ["BioGptForCausalLM"],         "attention_probs_dropout_prob": args["attention_dropout"],         "bos_token_i...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `biogpt_checkpoint_path`

Occurrences: 8

Context: ...urn d2   def convert_biogpt_checkpoint_to_pytorch(biogpt_checkpoint_path, pytorch_dump_folder_path):     # prep     if not...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `biogpt_model_config_file`

Occurrences: 3

Context: ...ecodes_file, merges_file)      # model config     biogpt_model_config_file = os.path.join(pytorch_dump_folder_path, "config....

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `biogpt_tokenizer_config_file`

Occurrences: 3

Context: ... indent=json_indent))      # tokenizer config     biogpt_tokenizer_config_file = os.path.join(pytorch_dump_folder_path, TOKENIZE...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `bos_index`

Occurrences: 1

Context: ...count = []         self.indices = {}         self.bos_index = self.add_symbol(bos)         self.pad_index = s...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `bos_token`

Occurrences: 1

Context: ...ZER_CONFIG_FILE)      tokenizer_conf = {         "bos_token": "<s>",         "eos_token": "</s>",         "mo...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ...ropout_prob": args["attention_dropout"],         "bos_token_id": 0,         "eos_token_id": 2,         "hidden_a...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `bos_word`

Occurrences: 1

Context: ...  extra_special_symbols=None,     ):         self.bos_word, self.unk_word, self.pad_word, self.eos_word = bo...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `bpecodes_file`

Occurrences: 4

Context: ...t=json_indent))      # merges_file (bpecodes)     bpecodes_file = os.path.join(biogpt_checkpoint_path, "bpecodes"...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `checkpoint_file`

Occurrences: 4

Context: ...ath}")      # handle various types of models      checkpoint_file = os.path.join(biogpt_checkpoint_path, "checkpoin...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `convert_biogpt_checkpoint_to_pytorch`

Occurrences: 2

Context: ...      d2[k] = d[k]  # restore     return d2   def convert_biogpt_checkpoint_to_pytorch(biogpt_checkpoint_path, pytorch_dump_folder_path)...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `decoder_attention_heads`

Occurrences: 1

Context: ...": "biogpt",         "num_attention_heads": args["decoder_attention_heads"],         "num_hidden_layers": args["decoder_lay...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `decoder_embed_dim`

Occurrences: 1

Context: ...b": args["dropout"],         "hidden_size": args["decoder_embed_dim"],         "initializer_range": 0.02,         "in...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `decoder_ffn_embed_dim`

Occurrences: 1

Context: ..._range": 0.02,         "intermediate_size": args["decoder_ffn_embed_dim"],         "layer_norm_eps": 1e-12,         "laye...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `decoder_layerdrop`

Occurrences: 1

Context: ...ayer_norm_eps": 1e-12,         "layerdrop": args["decoder_layerdrop"],         "max_position_embeddings": args["max_t...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `decoder_layers`

Occurrences: 1

Context: ...ntion_heads"],         "num_hidden_layers": args["decoder_layers"],         "pad_token_id": 1,         "scale_embe...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `dict_file`

Occurrences: 4

Context: ...    args = chkpt["cfg"]["model"]      # dicts     dict_file = os.path.join(biogpt_checkpoint_path, "dict.txt"...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ensure_ascii`

Occurrences: 3

Context: ...f-8") as f:         f.write(json.dumps(src_vocab, ensure_ascii=False, indent=json_indent))      # merges_file (b...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `eos_index`

Occurrences: 1

Context: ...elf.pad_index = self.add_symbol(pad)         self.eos_index = self.add_symbol(eos)         self.unk_index = s...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...zer_conf = {         "bos_token": "<s>",         "eos_token": "</s>",         "model_max_length": 1024,      ...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...on_dropout"],         "bos_token_id": 0,         "eos_token_id": 2,         "hidden_act": args["activation_fn"],...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `eos_word`

Occurrences: 1

Context: ...self.bos_word, self.unk_word, self.pad_word, self.eos_word = bos, unk, pad, eos         self.symbols = []   ...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...xist!")     os.makedirs(pytorch_dump_folder_path, exist_ok=True)     print(f"Writing results to {pytorch_dum...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `extra_special_symbols`

Occurrences: 3

Context: ...         eos="</s>",         unk="<unk>",         extra_special_symbols=None,     ):         self.bos_word, self.unk_word...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...e_dict.pop(layer_name)      config = BioGptConfig.from_pretrained(pytorch_dump_folder_path)     model_new = BioGptF...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...token_id": 0,         "eos_token_id": 2,         "hidden_act": args["activation_fn"],         "hidden_dropout_...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 1

Context: ...    "hidden_act": args["activation_fn"],         "hidden_dropout_prob": args["dropout"],         "hidden_size": args["d...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ... "hidden_dropout_prob": args["dropout"],         "hidden_size": args["decoder_embed_dim"],         "initializer...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `https`

Occurrences: 1

Context: ...sity_warning()  json_indent = 2   # modified from https://github.com/facebookresearch/fairseq/blob/dd7499...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ignore_keys`

Occurrences: 2

Context: ... = chkpt["model"]      # remove unneeded keys     ignore_keys = [         "decoder.version",     ]     for k in...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `indices_start_line`

Occurrences: 2

Context: ...    return          lines = f.readlines()         indices_start_line = self._load_meta(lines)          for line in lin...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...hidden_size": args["decoder_embed_dim"],         "initializer_range": 0.02,         "intermediate_size": args["decode...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...im"],         "initializer_range": 0.02,         "intermediate_size": args["decoder_ffn_embed_dim"],         "layer_n...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `json`

Occurrences: 5

Context: ...tions under the License.   import argparse import json import os import re import shutil  import torch  ...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `json_indent`

Occurrences: 4

Context: ..._NAME, logging   logging.set_verbosity_warning()  json_indent = 2   # modified from https://github.com/facebook...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `keep_keys`

Occurrences: 2

Context: ...b(r"$", "</w>", k), v) for k, v in d.items())     keep_keys = ["<s>", "<pad>", "</s>", "<unk>"]     # restore...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layer_name`

Occurrences: 6

Context: ...yer_names = list(model_state_dict.keys())     for layer_name in layer_names:         if layer_name.endswith("o...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layer_names`

Occurrences: 2

Context: ..._keys:         model_state_dict.pop(k, None)      layer_names = list(model_state_dict.keys())     for layer_nam...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layer_norm_eps`

Occurrences: 1

Context: ...te_size": args["decoder_ffn_embed_dim"],         "layer_norm_eps": 1e-12,         "layerdrop": args["decoder_layer...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load`

Occurrences: 3

Context: ...urn sym in self.indices      @classmethod     def load(cls, f):         """Loads the dictionary from a t...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...nfig)      # check that it loads ok     model_new.load_state_dict(model_state_dict)      # save     pytorch_weights...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 1

Context: ... exist!")     chkpt = torch.load(checkpoint_file, map_location="cpu", weights_only=True)      args = chkpt["cfg"...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ... "layerdrop": args["decoder_layerdrop"],         "max_position_embeddings": args["max_target_positions"],         "model_ty...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `max_target_positions`

Occurrences: 1

Context: ...rdrop"],         "max_position_embeddings": args["max_target_positions"],         "model_type": "biogpt",         "num_a...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `merges_file`

Occurrences: 4

Context: ..., ensure_ascii=False, indent=json_indent))      # merges_file (bpecodes)     bpecodes_file = os.path.join(biogp...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `model_conf`

Occurrences: 2

Context: ...oin(pytorch_dump_folder_path, "config.json")      model_conf = {         "activation_dropout": args["activatio...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `model_max_length`

Occurrences: 1

Context: ...en": "<s>",         "eos_token": "</s>",         "model_max_length": 1024,         "pad_token": "<pad>",         "sp...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `model_new`

Occurrences: 2

Context: ...fig.from_pretrained(pytorch_dump_folder_path)     model_new = BioGptForCausalLM(config)      # check that it ...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `model_state_dict`

Occurrences: 9

Context: ...scii=False, indent=json_indent))      # model     model_state_dict = chkpt["model"]      # remove unneeded keys     ...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...beddings": args["max_target_positions"],         "model_type": "biogpt",         "num_attention_heads": args["...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `no_scale_embedding`

Occurrences: 1

Context: ...oken_id": 1,         "scale_embedding": not args["no_scale_embedding"],         "tie_word_embeddings": args["share_dec...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...tions"],         "model_type": "biogpt",         "num_attention_heads": args["decoder_attention_heads"],         "num_h...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...heads": args["decoder_attention_heads"],         "num_hidden_layers": args["decoder_layers"],         "pad_token_id":...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `output_projection`

Occurrences: 1

Context: ...e in layer_names:         if layer_name.endswith("output_projection.weight"):             model_state_dict[layer_name...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pad_index`

Occurrences: 1

Context: ...elf.bos_index = self.add_symbol(bos)         self.pad_index = self.add_symbol(pad)         self.eos_index = s...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...</s>",         "model_max_length": 1024,         "pad_token": "<pad>",         "special_tokens_map_file": Non...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ..._hidden_layers": args["decoder_layers"],         "pad_token_id": 1,         "scale_embedding": not args["no_scal...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pad_word`

Occurrences: 1

Context: ...    ):         self.bos_word, self.unk_word, self.pad_word, self.eos_word = bos, unk, pad, eos         self....

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...he output PyTorch model."     )     args = parser.parse_args()     convert_biogpt_checkpoint_to_pytorch(args.b...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 11

Context: ...gpt_checkpoint_to_pytorch(biogpt_checkpoint_path, pytorch_dump_folder_path):     # prep     if not os.path.exists(biogpt_che...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pytorch_weights_dump_path`

Occurrences: 3

Context: ...load_state_dict(model_state_dict)      # save     pytorch_weights_dump_path = os.path.join(pytorch_dump_folder_path, WEIGHTS_...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `rewrite_dict_keys`

Occurrences: 2

Context: ... format, expected '<token> <cnt> [flags]'")   def rewrite_dict_keys(d):     # (1) remove word breaking symbol, (2) ad...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `scale_embedding`

Occurrences: 1

Context: ...der_layers"],         "pad_token_id": 1,         "scale_embedding": not args["no_scale_embedding"],         "tie_wo...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_warning`

Occurrences: 1

Context: ...mers.utils import WEIGHTS_NAME, logging   logging.set_verbosity_warning()  json_indent = 2   # modified from https://gith...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `share_decoder_input_output_embed`

Occurrences: 1

Context: ...embedding"],         "tie_word_embeddings": args["share_decoder_input_output_embed"],         "vocab_size": src_vocab_size,     }   ...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...t argparse import json import os import re import shutil  import torch  from transformers import BioGptCon...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `special_tokens_map_file`

Occurrences: 1

Context: ...th": 1024,         "pad_token": "<pad>",         "special_tokens_map_file": None,         "tokenizer_class": "BioGptTokeniz...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `src_dict`

Occurrences: 2

Context: ...ath to the file {dict_file} does not exist!")     src_dict = Dictionary.load(dict_file)     src_vocab = rewr...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `src_vocab`

Occurrences: 3

Context: ...!")     src_dict = Dictionary.load(dict_file)     src_vocab = rewrite_dict_keys(src_dict.indices)     src_voc...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `src_vocab_file`

Occurrences: 3

Context: ....indices)     src_vocab_size = len(src_vocab)     src_vocab_file = os.path.join(pytorch_dump_folder_path, VOCAB_FI...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `src_vocab_size`

Occurrences: 3

Context: ...c_vocab = rewrite_dict_keys(src_dict.indices)     src_vocab_size = len(src_vocab)     src_vocab_file = os.path.joi...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `symbols`

Occurrences: 10

Context: ...ry.py#L18 class Dictionary:     """A mapping from symbols to consecutive integers"""      def __init__(    ...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...edding": not args["no_scale_embedding"],         "tie_word_embeddings": args["share_decoder_input_output_embed"],      ...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `tokenization_biogpt`

Occurrences: 1

Context: ...BioGptForCausalLM from transformers.models.biogpt.tokenization_biogpt import VOCAB_FILES_NAMES from transformers.tokeni...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...biogpt import VOCAB_FILES_NAMES from transformers.tokenization_utils_base import TOKENIZER_CONFIG_FILE from transformers.ut...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ...        "special_tokens_map_file": None,         "tokenizer_class": "BioGptTokenizer",         "unk_token": "<unk>"...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `tokenizer_conf`

Occurrences: 2

Context: ...rch_dump_folder_path, TOKENIZER_CONFIG_FILE)      tokenizer_conf = {         "bos_token": "<s>",         "eos_toke...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 3

Context: ...rt json import os import re import shutil  import torch  from transformers import BioGptConfig, BioGptFor...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...rt os import re import shutil  import torch  from transformers import BioGptConfig, BioGptForCausalLM from trans...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers.models.biogpt.tokenization_biogpt`

Occurrences: 1

Context: ...rmers import BioGptConfig, BioGptForCausalLM from transformers.models.biogpt.tokenization_biogpt import VOCAB_FILES_NAMES from transformers.tokeni...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers.tokenization_utils_base`

Occurrences: 1

Context: ...tokenization_biogpt import VOCAB_FILES_NAMES from transformers.tokenization_utils_base import TOKENIZER_CONFIG_FILE from transformers.ut...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...tion_utils_base import TOKENIZER_CONFIG_FILE from transformers.utils import WEIGHTS_NAME, logging   logging.set_verbos...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `unk_index`

Occurrences: 1

Context: ...elf.eos_index = self.add_symbol(eos)         self.unk_index = self.add_symbol(unk)         if extra_special_s...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `unk_token`

Occurrences: 1

Context: ...   "tokenizer_class": "BioGptTokenizer",         "unk_token": "<unk>",     }      print(f"Generating {biogpt_...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `unk_word`

Occurrences: 2

Context: ..._symbols=None,     ):         self.bos_word, self.unk_word, self.pad_word, self.eos_word = bos, unk, pad, eo...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `vocab_file`

Occurrences: 1

Context: ...join(pytorch_dump_folder_path, VOCAB_FILES_NAMES["vocab_file"])     print(f"Generating {src_vocab_file} of {sr...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...rgs["share_decoder_input_output_embed"],         "vocab_size": src_vocab_size,     }      # good hparam defaul...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...= torch.load(checkpoint_file, map_location="cpu", weights_only=True)      args = chkpt["cfg"]["model"]      # di...

[View in documentation](convert_biogpt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

