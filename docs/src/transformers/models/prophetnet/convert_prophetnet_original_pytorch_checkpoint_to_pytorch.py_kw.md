# Keywords: convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py

**File**: `src/transformers/models/prophetnet/convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py`
**Keywords extracted**: 63

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2020 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ProphetNet`

Occurrences: 1

Context: ...s and # limitations under the License. """Convert ProphetNet checkpoint."""  import argparse  from torch impor...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ProphetNetForConditionalGeneration`

Occurrences: 3

Context: ...transformers_old.modeling_prophetnet import (     ProphetNetForConditionalGeneration as ProphetNetForConditionalGenerationOld, ) from ...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ProphetNetForConditionalGenerationOld`

Occurrences: 2

Context: ...mport (     ProphetNetForConditionalGeneration as ProphetNetForConditionalGenerationOld, ) from transformers_old.modeling_xlm_prophetnet ...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ... type=str, required=True, help="Path the official PyTorch dump."     )     parser.add_argument(         "--...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...el, old_attribute):                         raise ValueError(f"{old_model} does not have {old_attribute}")    ...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--prophetnet_checkpoint_path", default=...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...nse. """Convert ProphetNet checkpoint."""  import argparse  from torch import nn  # transformers_old should ...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `convert_prophetnet_checkpoint_to_pytorch`

Occurrences: 2

Context: ...gger(__name__) logging.set_verbosity_info()   def convert_prophetnet_checkpoint_to_pytorch(prophetnet_checkpoint_path: str, pytorch_dump_fol...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `cross_attn`

Occurrences: 1

Context: ...         "self_attn": "ngram_self_attn",         "cross_attn": "encoder_attn",         "cross_attn_layer_norm"...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `cross_attn_layer_norm`

Occurrences: 1

Context: ...",         "cross_attn": "encoder_attn",         "cross_attn_layer_norm": "encoder_attn_layer_norm",         "feed_forwar...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `emb_layer_norm`

Occurrences: 1

Context: ..."embed_tokens",         "embeddings_layer_norm": "emb_layer_norm",         "relative_pos_embeddings": "relative_li...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `embed_dim`

Occurrences: 11

Context: ...ttr(old_model, "in_proj_weight"):                 embed_dim = old_model.in_proj_weight.shape[0] // 3         ...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `embed_positions`

Occurrences: 3

Context: ...ram_input_embed",         "position_embeddings": "embed_positions",     }      for key in loading_info["missing_key...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...alue_proj": "v_proj",         "word_embeddings": "embed_tokens",         "embeddings_layer_norm": "emb_layer_nor...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `embeddings_layer_norm`

Occurrences: 1

Context: ...      "word_embeddings": "embed_tokens",         "embeddings_layer_norm": "emb_layer_norm",         "relative_pos_embeddi...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_attn`

Occurrences: 1

Context: ..._attn": "ngram_self_attn",         "cross_attn": "encoder_attn",         "cross_attn_layer_norm": "encoder_attn_...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_attn_layer_norm`

Occurrences: 1

Context: ..."encoder_attn",         "cross_attn_layer_norm": "encoder_attn_layer_norm",         "feed_forward_layer_norm": "final_layer...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `feed_forward`

Occurrences: 1

Context: ...forward_layer_norm": "final_layer_norm",         "feed_forward": "",         "intermediate": "fc1",         "out...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `feed_forward_layer_norm`

Occurrences: 1

Context: ..._layer_norm": "encoder_attn_layer_norm",         "feed_forward_layer_norm": "final_layer_norm",         "feed_forward": "",...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `final_layer_norm`

Occurrences: 1

Context: ..._layer_norm",         "feed_forward_layer_norm": "final_layer_norm",         "feed_forward": "",         "intermedia...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...et_old = XLMProphetNetForConditionalGenerationOld.from_pretrained(prophetnet_checkpoint_path)         prophet, load...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ConditionalGeneration, logging   logger = logging.get_logger(__name__) logging.set_verbosity_info()   def conv...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `in_proj_bias`

Occurrences: 4

Context: ...ch"                 param.bias.shape == old_model.in_proj_bias[:embed_dim].shape, "Shapes have to match"        ...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `in_proj_weight`

Occurrences: 6

Context: ...attribute in special_keys and hasattr(old_model, "in_proj_weight"):                 embed_dim = old_model.in_proj_...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `is_key_init`

Occurrences: 6

Context: ...           old_model = prophet_old.model          is_key_init = False         for attribute in attributes:     ...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...1",         "output": "fc2",         "key_proj": "k_proj",         "query_proj": "q_proj",         "value_...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `key_proj`

Occurrences: 5

Context: ...loading_info=True         )      special_keys = ["key_proj", "value_proj", "query_proj"]      mapping = {   ...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...es = key.split(".")          if attributes[0] == "lm_head":             model = prophet             old_mod...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `loading_info`

Occurrences: 3

Context: ...ined(prophetnet_checkpoint_path)         prophet, loading_info = XLMProphetNetForConditionalGeneration.from_pret...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `missing_keys`

Occurrences: 1

Context: ...d_positions",     }      for key in loading_info["missing_keys"]:         attributes = key.split(".")          i...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `modeling_prophetnet`

Occurrences: 1

Context: ...laten/..._old` respectively from transformers_old.modeling_prophetnet import (     ProphetNetForConditionalGeneration a...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `modeling_xlm_prophetnet`

Occurrences: 1

Context: ...ConditionalGenerationOld, ) from transformers_old.modeling_xlm_prophetnet import (     XLMProphetNetForConditionalGeneratio...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ngram_embeddings`

Occurrences: 1

Context: ...tive_pos_embeddings": "relative_linear",         "ngram_embeddings": "ngram_input_embed",         "position_embeddin...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ngram_input_embed`

Occurrences: 1

Context: ...: "relative_linear",         "ngram_embeddings": "ngram_input_embed",         "position_embeddings": "embed_positions...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ngram_self_attn`

Occurrences: 1

Context: ...ery_proj"]      mapping = {         "self_attn": "ngram_self_attn",         "cross_attn": "encoder_attn",         "...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `old_attribute`

Occurrences: 10

Context: ...         if attribute in mapping:                 old_attribute = mapping[attribute]                 if not hasat...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `old_model`

Occurrences: 26

Context: ...lm_head":             model = prophet             old_model = prophet_old         else:             model = p...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `output_loading_info`

Occurrences: 2

Context: ...etrained(             prophetnet_checkpoint_path, output_loading_info=True         )     else:         prophet_old = Pr...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...he output PyTorch model."     )     args = parser.parse_args()     convert_prophetnet_checkpoint_to_pytorch(ar...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `position_embeddings`

Occurrences: 6

Context: ..."ngram_embeddings": "ngram_input_embed",         "position_embeddings": "embed_positions",     }      for key in loadin...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `prophet_old`

Occurrences: 4

Context: ...rophetnet" in prophetnet_checkpoint_path:         prophet_old = XLMProphetNetForConditionalGenerationOld.from_p...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `prophetnet_checkpoint_path`

Occurrences: 8

Context: ...()   def convert_prophetnet_checkpoint_to_pytorch(prophetnet_checkpoint_path: str, pytorch_dump_folder_path: str):     """    ...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `prophetnet_checkpoints`

Occurrences: 1

Context: ...e_old_prophetnet_model_structure` here # original prophetnet_checkpoints are saved under `patrickvonplaten/..._old` respec...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 5

Context: ...point_to_pytorch(prophetnet_checkpoint_path: str, pytorch_dump_folder_path: str):     """     Copy/paste/tweak prohpetnet's ...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...     "key_proj": "k_proj",         "query_proj": "q_proj",         "value_proj": "v_proj",         "word_e...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `query_proj`

Occurrences: 5

Context: ...)      special_keys = ["key_proj", "value_proj", "query_proj"]      mapping = {         "self_attn": "ngram_se...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `relative_linear`

Occurrences: 1

Context: ..._layer_norm",         "relative_pos_embeddings": "relative_linear",         "ngram_embeddings": "ngram_input_embed"...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `relative_pos_embeddings`

Occurrences: 1

Context: ...mbeddings_layer_norm": "emb_layer_norm",         "relative_pos_embeddings": "relative_linear",         "ngram_embeddings": ...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `save_old_prophetnet_model_structure`

Occurrences: 1

Context: ...  # transformers_old should correspond to branch `save_old_prophetnet_model_structure` here # original prophetnet_checkpoints are saved...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...model to {pytorch_dump_folder_path}")     prophet.save_pretrained(pytorch_dump_folder_path)   if __name__ == "__mai...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `self_attn`

Occurrences: 1

Context: ...ue_proj", "query_proj"]      mapping = {         "self_attn": "ngram_self_attn",         "cross_attn": "encod...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...g   logger = logging.get_logger(__name__) logging.set_verbosity_info()   def convert_prophetnet_checkpoint_to_pytorch(...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `special_keys`

Occurrences: 2

Context: ...int_path, output_loading_info=True         )      special_keys = ["key_proj", "value_proj", "query_proj"]      m...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 1

Context: ... ProphetNet checkpoint."""  import argparse  from torch import nn  # transformers_old should correspond t...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...XLMProphetNetForConditionalGenerationOld, )  from transformers import ProphetNetForConditionalGeneration, XLMPro...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers_old`

Occurrences: 3

Context: ...int."""  import argparse  from torch import nn  # transformers_old should correspond to branch `save_old_prophetnet_...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers_old.modeling_prophetnet`

Occurrences: 1

Context: ...nder `patrickvonplaten/..._old` respectively from transformers_old.modeling_prophetnet import (     ProphetNetForConditionalGeneration a...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers_old.modeling_xlm_prophetnet`

Occurrences: 1

Context: ... as ProphetNetForConditionalGenerationOld, ) from transformers_old.modeling_xlm_prophetnet import (     XLMProphetNetForConditionalGeneratio...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...   "query_proj": "q_proj",         "value_proj": "v_proj",         "word_embeddings": "embed_tokens",     ...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `value_proj`

Occurrences: 5

Context: ...=True         )      special_keys = ["key_proj", "value_proj", "query_proj"]      mapping = {         "self_at...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `word_embeddings`

Occurrences: 1

Context: ...q_proj",         "value_proj": "v_proj",         "word_embeddings": "embed_tokens",         "embeddings_layer_norm"...

[View in documentation](convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py_docs.md)

