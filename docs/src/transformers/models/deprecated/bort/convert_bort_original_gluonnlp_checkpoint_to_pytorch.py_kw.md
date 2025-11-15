# Keywords: convert_bort_original_gluonnlp_checkpoint_to_pytorch.py

**File**: `src/transformers/models/deprecated/bort/convert_bort_original_gluonnlp_checkpoint_to_pytorch.py`
**Keywords extracted**: 116

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `BERTEncoder`

Occurrences: 2

Context: ...port get_home_dir from gluonnlp.model.bert import BERTEncoder from gluonnlp.model.utils import _load_vocab from...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `BertConfig`

Occurrences: 2

Context: ...on from torch import nn  from transformers import BertConfig, BertForMaskedLM, BertModel, RobertaTokenizer fro...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `BertIntermediate`

Occurrences: 2

Context: ...ansformers.models.bert.modeling_bert import (     BertIntermediate,     BertLayer,     BertOutput,     BertSelfAtten...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `BertLayer`

Occurrences: 2

Context: ....modeling_bert import (     BertIntermediate,     BertLayer,     BertOutput,     BertSelfAttention,     BertS...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `BertModel`

Occurrences: 2

Context: ... transformers import BertConfig, BertForMaskedLM, BertModel, RobertaTokenizer from transformers.models.bert.m...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `BertOutput`

Occurrences: 2

Context: ...import (     BertIntermediate,     BertLayer,     BertOutput,     BertSelfAttention,     BertSelfOutput, ) fro...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `BertSelfAttention`

Occurrences: 2

Context: ...tIntermediate,     BertLayer,     BertOutput,     BertSelfAttention,     BertSelfOutput, ) from transformers.utils im...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `BertSelfOutput`

Occurrences: 2

Context: ...Layer,     BertOutput,     BertSelfAttention,     BertSelfOutput, ) from transformers.utils import logging   if ve...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `FloatTensor`

Occurrences: 1

Context: ...> nn.Parameter:         return nn.Parameter(torch.FloatTensor(mx_array.data().asnumpy()))      # Check param sh...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2020, The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `LayerNorm`

Occurrences: 18

Context: ...                               | `bert.embeddings.LayerNorm.bias`     # | `encoder.layer_norm.gamma`         ...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...     # Helper function to convert MXNET Arrays to PyTorch     def to_torch(mx_array) -> nn.Parameter:      ...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `RobertaTokenizer`

Occurrences: 3

Context: ...rs import BertConfig, BertForMaskedLM, BertModel, RobertaTokenizer from transformers.models.bert.modeling_bert impor...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `Vocab`

Occurrences: 3

Context: ...ils import _load_vocab from gluonnlp.vocab import Vocab from packaging import version from torch import n...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `_load_vocab`

Occurrences: 2

Context: ...port BERTEncoder from gluonnlp.model.utils import _load_vocab from gluonnlp.vocab import Vocab from packaging i...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--bort_checkpoint_path", default=None, ...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...e License. """Convert Bort checkpoint."""  import argparse import os  import gluonnlp as nlp import mxnet as...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `attention_cell`

Occurrences: 15

Context: ...ration     bort_4_8_768_1024_hparams = {         "attention_cell": "multi_head",         "num_layers": 4,         ...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...   "architectures": ["BertForMaskedLM"],         "attention_probs_dropout_prob": predefined_args["dropout"],         "hidden_act...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `bert_output`

Occurrences: 9

Context: ...ffn_1.weight"         )          # output         bert_output: BertOutput = layer.output          bert_output.d...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `bort_checkpoint_path`

Occurrences: 4

Context: ...Munich!"   def convert_bort_checkpoint_to_pytorch(bort_checkpoint_path: str, pytorch_dump_folder_path: str):     """    ...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `bort_vocab`

Occurrences: 3

Context: ..._dir = os.path.join(get_home_dir(), "models")     bort_vocab = _load_vocab(vocab_name, None, gluon_cache_dir, ...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `cast_dtype`

Occurrences: 1

Context: ...iginal_bort.load_parameters(bort_checkpoint_path, cast_dtype=True, ignore_extra=True)     params = original_bo...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `check_and_map_params`

Occurrences: 21

Context: ...ck param shapes and map new HF param back     def check_and_map_params(hf_param, gluon_param):         shape_hf = hf_par...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `convert_bort_checkpoint_to_pytorch`

Occurrences: 2

Context: ...rg Palace is a beautiful palace in Munich!"   def convert_bort_checkpoint_to_pytorch(bort_checkpoint_path: str, pytorch_dump_folder_pa...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `embed_dropout`

Occurrences: 3

Context: ...dual": True,         "embed_size": 1024,         "embed_dropout": 0.1,         "word_embed": None,         "layer...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `embed_size`

Occurrences: 4

Context: ...out": 0.1,         "use_residual": True,         "embed_size": 1024,         "embed_dropout": 0.1,         "wo...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `encode_plus`

Occurrences: 2

Context: ...ebookAI/roberta-base")      input_ids = tokenizer.encode_plus(SAMPLE_TEXT)["input_ids"]      # Get gluon output...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ...rt_vocab),     }      hf_bort_config = BertConfig.from_dict(hf_bort_config_json)     hf_bort_model = BertForM...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...t of both models     tokenizer = RobertaTokenizer.from_pretrained("FacebookAI/roberta-base")      input_ids = token...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `get_home_dir`

Occurrences: 2

Context: ...umpy as np import torch from gluonnlp.base import get_home_dir from gluonnlp.model.bert import BERTEncoder from ...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...")  logging.set_verbosity_info() logger = logging.get_logger(__name__)  SAMPLE_TEXT = "The Nymphenburg Palace ...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `gluon_cache_dir`

Occurrences: 2

Context: ...# Specify download folder to Gluonnlp's vocab     gluon_cache_dir = os.path.join(get_home_dir(), "models")     bort...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `gluon_input_ids`

Occurrences: 2

Context: ...LE_TEXT)["input_ids"]      # Get gluon output     gluon_input_ids = mx.nd.array([input_ids])     output_gluon = ori...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `gluon_layer`

Occurrences: 3

Context: ...   output_hf = hf_bort_model(**input_ids)[0]      gluon_layer = output_gluon[0].asnumpy()     hf_layer = output...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `gluon_param`

Occurrences: 6

Context: ...param back     def check_and_map_params(hf_param, gluon_param):         shape_hf = hf_param.shape          gluo...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `gluonnlp`

Occurrences: 6

Context: ...checkpoint."""  import argparse import os  import gluonnlp as nlp import mxnet as mx import numpy as np impo...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `gluonnlp.base`

Occurrences: 1

Context: ... mxnet as mx import numpy as np import torch from gluonnlp.base import get_home_dir from gluonnlp.model.bert impo...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `gluonnlp.model.bert`

Occurrences: 1

Context: ...torch from gluonnlp.base import get_home_dir from gluonnlp.model.bert import BERTEncoder from gluonnlp.model.utils impo...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `gluonnlp.model.utils`

Occurrences: 1

Context: ... from gluonnlp.model.bert import BERTEncoder from gluonnlp.model.utils import _load_vocab from gluonnlp.vocab import Voc...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `gluonnlp.vocab`

Occurrences: 1

Context: ...from gluonnlp.model.utils import _load_vocab from gluonnlp.vocab import Vocab from packaging import version from t...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `hf_bort_config`

Occurrences: 3

Context: ...        "vocab_size": len(bort_vocab),     }      hf_bort_config = BertConfig.from_dict(hf_bort_config_json)     h...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `hf_bort_config_json`

Occurrences: 2

Context: ...arams_with_prefix()      # Build our config 🤗     hf_bort_config_json = {         "architectures": ["BertForMaskedLM"],...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `hf_bort_model`

Occurrences: 18

Context: ...g = BertConfig.from_dict(hf_bort_config_json)     hf_bort_model = BertForMaskedLM(hf_bort_config)     hf_bort_mod...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `hf_layer`

Occurrences: 3

Context: ...      gluon_layer = output_gluon[0].asnumpy()     hf_layer = output_hf[0].detach().numpy()      max_absolute...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `hf_param`

Occurrences: 2

Context: ...ap new HF param back     def check_and_map_params(hf_param, gluon_param):         shape_hf = hf_param.shape ...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...opout_prob": predefined_args["dropout"],         "hidden_act": "gelu",         "hidden_dropout_prob": predefin...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 1

Context: ...dropout"],         "hidden_act": "gelu",         "hidden_dropout_prob": predefined_args["dropout"],         "hidden_siz...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ... "num_layers": 4,         "units": 1024,         "hidden_size": 768,         "max_length": 512,         "num_he...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `ignore_extra`

Occurrences: 1

Context: ...parameters(bort_checkpoint_path, cast_dtype=True, ignore_extra=True)     params = original_bort._collect_params_...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...en_size": predefined_args["embed_size"],         "initializer_range": 0.02,         "intermediate_size": predefined_a...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `input_ids`

Occurrences: 5

Context: ...r.from_pretrained("FacebookAI/roberta-base")      input_ids = tokenizer.encode_plus(SAMPLE_TEXT)["input_ids"]...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...ze"],         "initializer_range": 0.02,         "intermediate_size": predefined_args["hidden_size"],         "layer_...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `layer_norm`

Occurrences: 12

Context: ...------- | ----------------------     # | `encoder.layer_norm.beta`                                      | `ber...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `layer_norm_eps`

Occurrences: 5

Context: ...opout": 0.1,         "word_embed": None,         "layer_norm_eps": 1e-5,         "token_type_vocab_size": 2,     }...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `load_parameters`

Occurrences: 1

Context: ...      use_decoder=False,     )      original_bort.load_parameters(bort_checkpoint_path, cast_dtype=True, ignore_ext...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ... BertSelfOutput, ) from transformers.utils import logging   if version.parse(nlp.__version__) != version.pa...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `max_absolute_diff`

Occurrences: 2

Context: ...    hf_layer = output_hf[0].detach().numpy()      max_absolute_diff = np.max(np.abs(hf_layer - gluon_layer)).item()  ...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `max_length`

Occurrences: 4

Context: ...nits": 1024,         "hidden_size": 768,         "max_length": 512,         "num_heads": 8,         "scaled": ...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...eps": predefined_args["layer_norm_eps"],         "max_position_embeddings": predefined_args["max_length"],         "model_t...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...eddings": predefined_args["max_length"],         "model_type": "bort",         "num_attention_heads": predefin...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `modeling_bert`

Occurrences: 1

Context: ...l, RobertaTokenizer from transformers.models.bert.modeling_bert import (     BertIntermediate,     BertLayer,    ...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `multi_head`

Occurrences: 1

Context: ...8_768_1024_hparams = {         "attention_cell": "multi_head",         "num_layers": 4,         "units": 1024,...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `mx_array`

Occurrences: 2

Context: ... convert MXNET Arrays to PyTorch     def to_torch(mx_array) -> nn.Parameter:         return nn.Parameter(tor...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `mxnet`

Occurrences: 2

Context: ...argparse import os  import gluonnlp as nlp import mxnet as mx import numpy as np import torch from gluonn...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ..._length"],         "model_type": "bort",         "num_attention_heads": predefined_args["num_heads"],         "num_hidd...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `num_heads`

Occurrences: 4

Context: ...n_size": 768,         "max_length": 512,         "num_heads": 8,         "scaled": True,         "dropout": 0...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...on_heads": predefined_args["num_heads"],         "num_hidden_layers": predefined_args["num_layers"],         "pad_tok...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `num_layers`

Occurrences: 4

Context: ...         "attention_cell": "multi_head",         "num_layers": 4,         "units": 1024,         "hidden_size"...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `numpy`

Occurrences: 2

Context: ... import gluonnlp as nlp import mxnet as mx import numpy as np import torch from gluonnlp.base import get_...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `official`

Occurrences: 2

Context: ...uct the original Bort model here     # Taken from official BERT implementation, see:     # https://github.co...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `openwebtext_ccnews_stories_books_cased`

Occurrences: 1

Context: ...ertaTokenizer can be used later     vocab_name = "openwebtext_ccnews_stories_books_cased"      # Specify download folder to Gluonnlp's voc...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `original_bort`

Occurrences: 4

Context: ...ocab_name, None, gluon_cache_dir, cls=Vocab)      original_bort = nlp.model.BERTModel(         encoder,         l...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `output_all_encodings`

Occurrences: 1

Context: ...ropout"],         output_attention=False,         output_all_encodings=False,         use_residual=predefined_args["use_...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `output_attention`

Occurrences: 1

Context: ...      dropout=predefined_args["dropout"],         output_attention=False,         output_all_encodings=False,       ...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `output_gluon`

Occurrences: 2

Context: ...   gluon_input_ids = mx.nd.array([input_ids])     output_gluon = original_bort(inputs=gluon_input_ids, token_typ...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `output_hf`

Occurrences: 2

Context: ...encode_plus(SAMPLE_TEXT, return_tensors="pt")     output_hf = hf_bort_model(**input_ids)[0]      gluon_layer ...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `packaging`

Occurrences: 1

Context: ..._load_vocab from gluonnlp.vocab import Vocab from packaging import version from torch import nn  from transfo...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ..._layers": predefined_args["num_layers"],         "pad_token_id": 1,  # 2 = BERT, 1 = RoBERTa         "type_vocab...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...he output PyTorch model."     )     args = parser.parse_args()     convert_bort_checkpoint_to_pytorch(args.bor...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `position_embeddings`

Occurrences: 3

Context: ...                               | `bert.embeddings.position_embeddings.weight`     # | `word_embed.0.weight`            ...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `position_weight`

Occurrences: 2

Context: ...ert.embeddings.LayerNorm.weight`     # | `encoder.position_weight`                                      | `bert.emb...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `predefined_args`

Occurrences: 25

Context: ...5,         "token_type_vocab_size": 2,     }      predefined_args = bort_4_8_768_1024_hparams      # Let's construc...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `proj_key`

Occurrences: 4

Context: ...  # | `encoder.transformer_cells.*.attention_cell.proj_key.bias`     | `bert.encoder.layer.*.attention.self....

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `proj_query`

Occurrences: 4

Context: ...  # | `encoder.transformer_cells.*.attention_cell.proj_query.bias`   | `bert.encoder.layer.*.attention.self.qu...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `proj_value`

Occurrences: 4

Context: ...  # | `encoder.transformer_cells.*.attention_cell.proj_value.bias`   | `bert.encoder.layer.*.attention.self.va...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 5

Context: ..._checkpoint_to_pytorch(bort_checkpoint_path: str, pytorch_dump_folder_path: str):     """     Convert the original Bort chec...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...   input_ids = tokenizer.encode_plus(SAMPLE_TEXT, return_tensors="pt")     output_hf = hf_bort_model(**input_ids)[...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...t (save and reload model again)     hf_bort_model.save_pretrained(pytorch_dump_folder_path)     hf_bort_model = Ber...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `self_attn`

Occurrences: 13

Context: ...ncoder.layer[i]          # self attention         self_attn: BertSelfAttention = layer.attention.self        ...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `self_output`

Occurrences: 9

Context: ...       )          # self attention output         self_output: BertSelfOutput = layer.attention.output         ...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...ise Exception("requires mxnet == 1.5.0")  logging.set_verbosity_info() logger = logging.get_logger(__name__)  SAMPLE_T...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `shape_gluon`

Occurrences: 3

Context: ...uon_param = to_torch(params[gluon_param])         shape_gluon = gluon_param.shape          assert shape_hf == s...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `shape_hf`

Occurrences: 3

Context: ...ck_and_map_params(hf_param, gluon_param):         shape_hf = hf_param.shape          gluon_param = to_torch(...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `to_torch`

Occurrences: 2

Context: ...nction to convert MXNET Arrays to PyTorch     def to_torch(mx_array) -> nn.Parameter:         return nn.Para...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `token_type_embeddings`

Occurrences: 2

Context: ...s not use them)     hf_bort_model.bert.embeddings.token_type_embeddings.weight.data = torch.zeros_like(         hf_bort_m...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `token_type_vocab_size`

Occurrences: 3

Context: ...": None,         "layer_norm_eps": 1e-5,         "token_type_vocab_size": 2,     }      predefined_args = bort_4_8_768_10...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `token_types`

Occurrences: 1

Context: ...put_gluon = original_bort(inputs=gluon_input_ids, token_types=[])      # Get Transformer output (save and reloa...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 4

Context: ... nlp import mxnet as mx import numpy as np import torch from gluonnlp.base import get_home_dir from gluon...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `transformer_cells`

Occurrences: 32

Context: ...beddings.word_embeddings.weight`     # | `encoder.transformer_cells.*.attention_cell.proj_key.bias`     | `bert.encod...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...ckaging import version from torch import nn  from transformers import BertConfig, BertForMaskedLM, BertModel, Ro...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `transformers.models.bert.modeling_bert`

Occurrences: 1

Context: ...BertForMaskedLM, BertModel, RobertaTokenizer from transformers.models.bert.modeling_bert import (     BertIntermediate,     BertLayer,    ...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...    BertSelfAttention,     BertSelfOutput, ) from transformers.utils import logging   if version.parse(nlp.__version__...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ...d_token_id": 1,  # 2 = BERT, 1 = RoBERTa         "type_vocab_size": 1,  # 2 = BERT, 1 = RoBERTa         "vocab_size...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `use_classifier`

Occurrences: 1

Context: ...predefined_args["token_type_vocab_size"],         use_classifier=False,         use_decoder=False,     )      orig...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `use_decoder`

Occurrences: 1

Context: ...cab_size"],         use_classifier=False,         use_decoder=False,     )      original_bort.load_parameters(b...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `use_pooler`

Occurrences: 1

Context: ...word_embed=predefined_args["word_embed"],         use_pooler=False,         use_token_type_embed=False,       ...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `use_residual`

Occurrences: 3

Context: ... "scaled": True,         "dropout": 0.1,         "use_residual": True,         "embed_size": 1024,         "embe...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `use_token_type_embed`

Occurrences: 1

Context: ...["word_embed"],         use_pooler=False,         use_token_type_embed=False,         token_type_vocab_size=predefined_a...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `version`

Occurrences: 5

Context: ...gluonnlp.vocab import Vocab from packaging import version from torch import nn  from transformers import Be...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `vocab_name`

Occurrences: 2

Context: ...oBERTa, so RobertaTokenizer can be used later     vocab_name = "openwebtext_ccnews_stories_books_cased"      #...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...vocab_size": 1,  # 2 = BERT, 1 = RoBERTa         "vocab_size": len(bort_vocab),     }      hf_bort_config = Be...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `word_embed`

Occurrences: 5

Context: ...ze": 1024,         "embed_dropout": 0.1,         "word_embed": None,         "layer_norm_eps": 1e-5,         "...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `word_embeddings`

Occurrences: 3

Context: ...                               | `bert.embeddings.word_embeddings.weight`     # | `encoder.transformer_cells.*.atte...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...eddings.token_type_embeddings.weight.data = torch.zeros_like(         hf_bort_model.bert.embeddings.token_type...

[View in documentation](convert_bort_original_gluonnlp_checkpoint_to_pytorch.py_docs.md)

