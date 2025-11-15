# Keywords: convert_fsmt_original_pytorch_checkpoint_to_pytorch.py

**File**: `src/transformers/models/fsmt/convert_fsmt_original_pytorch_checkpoint_to_pytorch.py`
**Keywords extracted**: 112

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `Dictionary`

Occurrences: 3

Context: ...ort hub_utils from fairseq.data.dictionary import Dictionary  from transformers import FSMTConfig, FSMTForCond...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `FSMTConfig`

Occurrences: 2

Context: ...onary import Dictionary  from transformers import FSMTConfig, FSMTForConditionalGeneration from transformers.m...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2018 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ModelParallelTransformerModel`

Occurrences: 1

Context: ...  cls = fairseq.model_parallel.models.transformer.ModelParallelTransformerModel     models = cls.hub_models()     kwargs = {"bpe"...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `OrderedDict`

Occurrences: 2

Context: ... json import os import re from collections import OrderedDict from os.path import basename, dirname  import fai...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...         help=(             "Path to the official PyTorch checkpoint file which is expected to reside in th...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `TOKENIZER_CONFIG_FILE`

Occurrences: 2

Context: ... from transformers.tokenization_utils_base import TOKENIZER_CONFIG_FILE from transformers.utils import WEIGHTS_NAME, logg...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 2

Context: ...transformers.models.fsmt.tokenization_fsmt import VOCAB_FILES_NAMES from transformers.tokenization_utils_base import ...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `WEIGHTS_NAME`

Occurrences: 2

Context: ...ENIZER_CONFIG_FILE from transformers.utils import WEIGHTS_NAME, logging   logging.set_verbosity_warning()  json_...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `activation_dropout`

Occurrences: 2

Context: ...eration"],         "model_type": "fsmt",         "activation_dropout": args["activation_dropout"],         "activation...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `activation_function`

Occurrences: 1

Context: ...on_dropout": args["activation_dropout"],         "activation_function": "relu",         "attention_dropout": args["atte...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--fsmt_checkpoint_path",         defaul...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `archive_map`

Occurrences: 1

Context: ..._folder_path, checkpoint_file, data_name_or_path, archive_map=models, **kwargs     )      args = vars(chkpt["ar...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ... have multiple models from the same paper  import argparse import json import os import re from collections ...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `attention_dropout`

Occurrences: 2

Context: ...,         "activation_function": "relu",         "attention_dropout": args["attention_dropout"],         "d_model": a...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `basename`

Occurrences: 3

Context: ...ollections import OrderedDict from os.path import basename, dirname  import fairseq import torch from fairse...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `best_score_hparams`

Occurrences: 4

Context: ...o will assign the best one depending on the model best_score_hparams = {     # fairseq:     "wmt19-ru-en": {"length_pe...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ...decoder_layers": args["decoder_layers"],         "bos_token_id": 0,         "pad_token_id": 1,         "eos_toke...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `checkpoint_file`

Occurrences: 3

Context: ...ath}")      # handle various types of models      checkpoint_file = basename(fsmt_checkpoint_path)     fsmt_folder_...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `collections`

Occurrences: 1

Context: ...ort argparse import json import os import re from collections import OrderedDict from os.path import basename, ...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `convert_fsmt_checkpoint_to_pytorch`

Occurrences: 2

Context: ...      d2[k] = d[k]  # restore     return d2   def convert_fsmt_checkpoint_to_pytorch(fsmt_checkpoint_path, pytorch_dump_folder_path): ...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `d_model`

Occurrences: 1

Context: ...ion_dropout": args["attention_dropout"],         "d_model": args["decoder_embed_dim"],         "dropout": a...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `data_name_or_path`

Occurrences: 2

Context: ...gs = {"bpe": "fastbpe", "tokenizer": "moses"}     data_name_or_path = "."     # note: since the model dump is old, fa...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `data_root`

Occurrences: 2

Context: ...ce_lang"]     tgt_lang = args["target_lang"]      data_root = dirname(pytorch_dump_folder_path)     model_dir...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `decoder_attention_heads`

Occurrences: 2

Context: ...encoder_layers": args["encoder_layers"],         "decoder_attention_heads": args["decoder_attention_heads"],         "decod...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `decoder_embed_dim`

Occurrences: 1

Context: ...gs["attention_dropout"],         "d_model": args["decoder_embed_dim"],         "dropout": args["dropout"],         "i...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `decoder_embed_tokens`

Occurrences: 1

Context: ...odel.encoder_embed_tokens.weight",         "model.decoder_embed_tokens.weight",         "model.encoder.embed_positions._...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 1

Context: ...heads": args["decoder_attention_heads"],         "decoder_ffn_dim": args["decoder_ffn_embed_dim"],         "decoder...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `decoder_ffn_embed_dim`

Occurrences: 1

Context: ...tention_heads"],         "decoder_ffn_dim": args["decoder_ffn_embed_dim"],         "decoder_layerdrop": args["decoder_lay...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `decoder_layerdrop`

Occurrences: 2

Context: ...ffn_dim": args["decoder_ffn_embed_dim"],         "decoder_layerdrop": args["decoder_layerdrop"],         "decoder_lay...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `decoder_layers`

Occurrences: 2

Context: ...r_layerdrop": args["decoder_layerdrop"],         "decoder_layers": args["decoder_layers"],         "bos_token_id":...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `do_lower_case`

Occurrences: 5

Context: ...ent=json_indent))      # detect whether this is a do_lower_case situation, which can be derived by checking wheth...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `early_stopping`

Occurrences: 3

Context: ... on a range of `num_beams`, `length_penalty` and `early_stopping` # values against wmt19 test data to obtain the b...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `embed_positions`

Occurrences: 2

Context: ...oder_embed_tokens.weight",         "model.encoder.embed_positions._float_tensor",         "model.decoder.embed_posi...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_attention_heads`

Occurrences: 2

Context: ...,         "langs": [src_lang, tgt_lang],         "encoder_attention_heads": args["encoder_attention_heads"],         "encod...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_embed_tokens`

Occurrences: 1

Context: ...,         "model.decoder.version",         "model.encoder_embed_tokens.weight",         "model.decoder_embed_tokens.weig...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 1

Context: ...heads": args["encoder_attention_heads"],         "encoder_ffn_dim": args["encoder_ffn_embed_dim"],         "encoder...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_ffn_embed_dim`

Occurrences: 1

Context: ...tention_heads"],         "encoder_ffn_dim": args["encoder_ffn_embed_dim"],         "encoder_layerdrop": args["encoder_lay...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_layerdrop`

Occurrences: 2

Context: ...ffn_dim": args["encoder_ffn_embed_dim"],         "encoder_layerdrop": args["encoder_layerdrop"],         "encoder_lay...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_layers`

Occurrences: 3

Context: ...e_positions"],         "num_hidden_layers": args["encoder_layers"],         "src_vocab_size": src_vocab_size,     ...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ensure_ascii`

Occurrences: 4

Context: ...f-8") as f:         f.write(json.dumps(src_vocab, ensure_ascii=False, indent=json_indent))      # detect whether...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...token_id": 0,         "pad_token_id": 1,         "eos_token_id": 2,         "is_encoder_decoder": True,         ...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...t_path)     os.makedirs(pytorch_dump_folder_path, exist_ok=True)     print(f"Writing results to {pytorch_dum...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fairseq`

Occurrences: 7

Context: ...ict from os.path import basename, dirname  import fairseq import torch from fairseq import hub_utils from f...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fairseq.data.dictionary`

Occurrences: 1

Context: ...q import torch from fairseq import hub_utils from fairseq.data.dictionary import Dictionary  from transformers import FSMTC...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fairseq_model`

Occurrences: 1

Context: ...ile.     # see: upgrade_state_dict(state_dict) in fairseq_model.py     print(f"using checkpoint {checkpoint_file}...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...ckpoint {checkpoint_file}")     chkpt = hub_utils.from_pretrained(         fsmt_folder_path, checkpoint_file, data_...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fsmt_checkpoint_path`

Occurrences: 6

Context: ...eturn d2   def convert_fsmt_checkpoint_to_pytorch(fsmt_checkpoint_path, pytorch_dump_folder_path):     # prep     assert...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fsmt_folder_path`

Occurrences: 5

Context: ...ckpoint_file = basename(fsmt_checkpoint_path)     fsmt_folder_path = dirname(fsmt_checkpoint_path)      cls = fairse...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fsmt_merges_file`

Occurrences: 3

Context: ...der fairseq called the merges file "code"         fsmt_merges_file = os.path.join(fsmt_folder_path, fn)         if o...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fsmt_model_config_file`

Occurrences: 3

Context: ...       fout.write(merges)      # model config     fsmt_model_config_file = os.path.join(pytorch_dump_folder_path, "config....

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fsmt_tokenizer_config_file`

Occurrences: 3

Context: ... indent=json_indent))      # tokenizer config     fsmt_tokenizer_config_file = os.path.join(pytorch_dump_folder_path, TOKENIZE...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hub_models`

Occurrences: 1

Context: ...er.ModelParallelTransformerModel     models = cls.hub_models()     kwargs = {"bpe": "fastbpe", "tokenizer": "m...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hub_utils`

Occurrences: 2

Context: ...  import fairseq import torch from fairseq import hub_utils from fairseq.data.dictionary import Dictionary  f...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ignore_keys`

Occurrences: 2

Context: ...ate_dict.items())      # remove unneeded keys     ignore_keys = [         "model.model",         "model.encoder...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `init_std`

Occurrences: 1

Context: ...m"],         "dropout": args["dropout"],         "init_std": 0.02,         "max_position_embeddings": args["...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...token_id": 1,         "eos_token_id": 2,         "is_encoder_decoder": True,         "scale_embedding": not args["no_s...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `json`

Occurrences: 8

Context: ...odels from the same paper  import argparse import json import os import re from collections import Order...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `json_indent`

Occurrences: 5

Context: ..._NAME, logging   logging.set_verbosity_warning()  json_indent = 2  # based on the results of a search on a rang...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `keep_keys`

Occurrences: 2

Context: ...b(r"$", "</w>", k), v) for k, v in d.items())     keep_keys = ["<s>", "<pad>", "</s>", "<unk>"]     # restore...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `length_penalty`

Occurrences: 15

Context: ...e results of a search on a range of `num_beams`, `length_penalty` and `early_stopping` # values against wmt19 test...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...nfig)      # check that it loads ok     model_new.load_state_dict(model_state_dict, strict=False)      # save     p...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...gs["dropout"],         "init_std": 0.02,         "max_position_embeddings": args["max_source_positions"],         "num_hidd...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `max_source_positions`

Occurrences: 1

Context: ...": 0.02,         "max_position_embeddings": args["max_source_positions"],         "num_hidden_layers": args["encoder_lay...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `merges_file`

Occurrences: 5

Context: ..., ensure_ascii=False, indent=json_indent))      # merges_file (bpecodes)     merges_file = os.path.join(pytorch...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `model_cards`

Occurrences: 1

Context: ... get the best hparam into the config # - generate model_cards - useful if you have multiple models from the sam...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `model_conf`

Occurrences: 6

Context: ...okenizer to support bpe={args['tokenizer']}"      model_conf = {         "architectures": ["FSMTForConditional...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `model_dir`

Occurrences: 5

Context: ...data_root = dirname(pytorch_dump_folder_path)     model_dir = basename(pytorch_dump_folder_path)      # dicts...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `model_max_length`

Occurrences: 1

Context: ...{         "langs": [src_lang, tgt_lang],         "model_max_length": 1024,         "do_lower_case": do_lower_case,  ...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `model_new`

Occurrences: 2

Context: ...fig.from_pretrained(pytorch_dump_folder_path)     model_new = FSMTForConditionalGeneration(config)      # che...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `model_parallel`

Occurrences: 1

Context: ... dirname(fsmt_checkpoint_path)      cls = fairseq.model_parallel.models.transformer.ModelParallelTransformerModel ...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `model_state_dict`

Occurrences: 6

Context: ...)      # model     model = chkpt["models"][0]     model_state_dict = model.state_dict()      # rename keys to start ...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...ures": ["FSMTForConditionalGeneration"],         "model_type": "fsmt",         "activation_dropout": args["act...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `no_scale_embedding`

Occurrences: 1

Context: ...oder": True,         "scale_embedding": not args["no_scale_embedding"],         "tie_word_embeddings": args["share_all...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_beams`

Occurrences: 3

Context: ...# based on the results of a search on a range of `num_beams`, `length_penalty` and `early_stopping` # values ...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...beddings": args["max_source_positions"],         "num_hidden_layers": args["encoder_layers"],         "src_vocab_size...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `org_names`

Occurrences: 3

Context: ... the different models to their organization names org_names = {} for m in ["wmt19-ru-en", "wmt19-en-ru", "wmt...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `os.path`

Occurrences: 12

Context: ...mport re from collections import OrderedDict from os.path import basename, dirname  import fairseq import t...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...der_layers"],         "bos_token_id": 0,         "pad_token_id": 1,         "eos_token_id": 2,         "is_encod...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...he output PyTorch model."     )     args = parser.parse_args()     convert_fsmt_checkpoint_to_pytorch(args.fsm...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 14

Context: ..._fsmt_checkpoint_to_pytorch(fsmt_checkpoint_path, pytorch_dump_folder_path):     # prep     assert os.path.exists(fsmt_check...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pytorch_weights_dump_path`

Occurrences: 3

Context: ...t(model_state_dict, strict=False)      # save     pytorch_weights_dump_path = os.path.join(pytorch_dump_folder_path, WEIGHTS_...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `rewrite_dict_keys`

Occurrences: 3

Context: ...n-6-6-big", ]:     org_names[m] = "allenai"   def rewrite_dict_keys(d):     # (1) remove word breaking symbol, (2) ad...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `scale_embedding`

Occurrences: 1

Context: ...: 2,         "is_encoder_decoder": True,         "scale_embedding": not args["no_scale_embedding"],         "tie_wo...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_warning`

Occurrences: 1

Context: ...mers.utils import WEIGHTS_NAME, logging   logging.set_verbosity_warning()  json_indent = 2  # based on the results of a s...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `share_all_embeddings`

Occurrences: 1

Context: ...embedding"],         "tie_word_embeddings": args["share_all_embeddings"],     }      # good hparam defaults to start wit...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `source_lang`

Occurrences: 1

Context: ...ars(chkpt["args"]["model"])      src_lang = args["source_lang"]     tgt_lang = args["target_lang"]      data_ro...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `src_dict`

Occurrences: 2

Context: ...in(fsmt_folder_path, f"dict.{tgt_lang}.txt")      src_dict = Dictionary.load(src_dict_file)     src_vocab = ...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `src_dict_file`

Occurrences: 2

Context: ...sename(pytorch_dump_folder_path)      # dicts     src_dict_file = os.path.join(fsmt_folder_path, f"dict.{src_lang...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `src_lang`

Occurrences: 5

Context: ...  )      args = vars(chkpt["args"]["model"])      src_lang = args["source_lang"]     tgt_lang = args["target...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `src_vocab`

Occurrences: 4

Context: ...    src_dict = Dictionary.load(src_dict_file)     src_vocab = rewrite_dict_keys(src_dict.indices)     src_voc...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `src_vocab_file`

Occurrences: 3

Context: ....indices)     src_vocab_size = len(src_vocab)     src_vocab_file = os.path.join(pytorch_dump_folder_path, "vocab-s...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `src_vocab_size`

Occurrences: 4

Context: ...c_vocab = rewrite_dict_keys(src_dict.indices)     src_vocab_size = len(src_vocab)     src_vocab_file = os.path.joi...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 2

Context: ... on the model file.     # see: upgrade_state_dict(state_dict) in fairseq_model.py     print(f"using checkpoint...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `target_lang`

Occurrences: 1

Context: ...c_lang = args["source_lang"]     tgt_lang = args["target_lang"]      data_root = dirname(pytorch_dump_folder_pa...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `tgt_dict`

Occurrences: 2

Context: ...     do_lower_case = False             break      tgt_dict = Dictionary.load(tgt_dict_file)     tgt_vocab = ...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `tgt_dict_file`

Occurrences: 2

Context: ...oin(fsmt_folder_path, f"dict.{src_lang}.txt")     tgt_dict_file = os.path.join(fsmt_folder_path, f"dict.{tgt_lang...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `tgt_lang`

Occurrences: 5

Context: ..."model"])      src_lang = args["source_lang"]     tgt_lang = args["target_lang"]      data_root = dirname(py...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `tgt_vocab`

Occurrences: 3

Context: ...    tgt_dict = Dictionary.load(tgt_dict_file)     tgt_vocab = rewrite_dict_keys(tgt_dict.indices)     tgt_voc...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `tgt_vocab_file`

Occurrences: 3

Context: ....indices)     tgt_vocab_size = len(tgt_vocab)     tgt_vocab_file = os.path.join(pytorch_dump_folder_path, "vocab-t...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `tgt_vocab_size`

Occurrences: 4

Context: ...t_vocab = rewrite_dict_keys(tgt_dict.indices)     tgt_vocab_size = len(tgt_vocab)     tgt_vocab_file = os.path.joi...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...edding": not args["no_scale_embedding"],         "tie_word_embeddings": args["share_all_embeddings"],     }      # good...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `tokenization_fsmt`

Occurrences: 1

Context: ...nditionalGeneration from transformers.models.fsmt.tokenization_fsmt import VOCAB_FILES_NAMES from transformers.tokeni...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...n_fsmt import VOCAB_FILES_NAMES from transformers.tokenization_utils_base import TOKENIZER_CONFIG_FILE from transformers.ut...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `tokenizer_conf`

Occurrences: 2

Context: ...rch_dump_folder_path, TOKENIZER_CONFIG_FILE)      tokenizer_conf = {         "langs": [src_lang, tgt_lang],       ...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 3

Context: ...h import basename, dirname  import fairseq import torch from fairseq import hub_utils from fairseq.data.d...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...m fairseq.data.dictionary import Dictionary  from transformers import FSMTConfig, FSMTForConditionalGeneration f...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers.models.fsmt.tokenization_fsmt`

Occurrences: 1

Context: ...ort FSMTConfig, FSMTForConditionalGeneration from transformers.models.fsmt.tokenization_fsmt import VOCAB_FILES_NAMES from transformers.tokeni...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers.tokenization_utils_base`

Occurrences: 1

Context: ...t.tokenization_fsmt import VOCAB_FILES_NAMES from transformers.tokenization_utils_base import TOKENIZER_CONFIG_FILE from transformers.ut...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...tion_utils_base import TOKENIZER_CONFIG_FILE from transformers.utils import WEIGHTS_NAME, logging   logging.set_verbos...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `upgrade_state_dict`

Occurrences: 1

Context: ...rch.load() directly on the model file.     # see: upgrade_state_dict(state_dict) in fairseq_model.py     print(f"using...

[View in documentation](convert_fsmt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

