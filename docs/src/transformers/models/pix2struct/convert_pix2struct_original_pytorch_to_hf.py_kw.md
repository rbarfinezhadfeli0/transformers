# Keywords: convert_pix2struct_original_pytorch_to_hf.py

**File**: `src/transformers/models/pix2struct/convert_pix2struct_original_pytorch_to_hf.py`
**Keywords extracted**: 64

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument("--t5x_checkpoint_path"...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...mport checkpoints  from transformers import (     AutoTokenizer,     Pix2StructConfig,     Pix2StructForCondition...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `DenseReluDense`

Occurrences: 1

Context: ...coder_attention.layer_norm",         "mlp.": "mlp.DenseReluDense.",         "pre_mlp_layer_norm": "mlp.layer_norm"...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model.")     parser.add_argument("--use_large", a...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--t5x_checkpoint_path", default=None, type=str, ...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...sions and # limitations under the License. import argparse import os import re  import torch from flax.trave...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `checkpoints`

Occurrences: 2

Context: ...traverse_util import flatten_dict from t5x import checkpoints  from transformers import (     AutoTokenizer,   ...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `column_embedder`

Occurrences: 1

Context: ...er.weight",         "embedders_1.pos_embedding": "column_embedder.weight",     }      DECODER_CONVERSION_MAPPING = ...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `convert_pix2struct_original_pytorch_checkpoint_to_hf`

Occurrences: 2

Context: ...mpy(value)      return converted_torch_dict   def convert_pix2struct_original_pytorch_checkpoint_to_hf(     t5x_checkpoint_path, pytorch_dump_folder_pat...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `converted_dict`

Occurrences: 4

Context: ...ef rename_and_convert_flax_params(flax_dict):     converted_dict = {}      CONVERSION_MAPPING = {         "token_e...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `converted_torch_dict`

Occurrences: 4

Context: ...    converted_dict[new_key] = flax_dict[key]      converted_torch_dict = {}     # convert converted_dict into torch form...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `d_ff`

Occurrences: 2

Context: ...StructVisionConfig(             hidden_size=1536, d_ff=3968, num_attention_heads=24, num_hidden_layers=1...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `decoder_config`

Occurrences: 3

Context: ...encoder_config = Pix2StructVisionConfig()         decoder_config = Pix2StructTextConfig()     else:         encode...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `decoder_norm`

Occurrences: 1

Context: ...relative_attention_bias.weight",         "decoder.decoder_norm.weight": "decoder.final_layer_norm.weight",      ...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...         "decoder.embeddings.embedding": "decoder.embed_tokens.weight",         "decoder.relpos_bias.rel_embeddi...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `encoder_config`

Occurrences: 3

Context: ...x_checkpoint_path)      if not use_large:         encoder_config = Pix2StructVisionConfig()         decoder_config...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `encoder_decoder_attention`

Occurrences: 3

Context: ...alue",         "output.dense": "output",         "encoder_decoder_attention.o": "encoder_decoder_attention.attention.o",     ...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `encoder_norm`

Occurrences: 1

Context: ...         "token_embedder": "embeddings",         "encoder_norm": "layernorm",         "kernel": "weight",       ...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ... needed     os.makedirs(pytorch_dump_folder_path, exist_ok=True)      model.save_pretrained(pytorch_dump_fol...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `final_layer_norm`

Occurrences: 1

Context: ...,         "decoder.decoder_norm.weight": "decoder.final_layer_norm.weight",         "decoder.logits_dense.weight": "...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `flatten_dict`

Occurrences: 2

Context: ...t re  import torch from flax.traverse_util import flatten_dict from t5x import checkpoints  from transformers im...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `flax.traverse_util`

Occurrences: 1

Context: ...t argparse import os import re  import torch from flax.traverse_util import flatten_dict from t5x import checkpoints  ...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `flax_dict`

Occurrences: 3

Context: ... flax_params   def rename_and_convert_flax_params(flax_dict):     converted_dict = {}      CONVERSION_MAPPING...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `flax_params`

Occurrences: 6

Context: ... )   def get_flax_param(t5x_checkpoint_path):     flax_params = checkpoints.load_t5x_checkpoint(t5x_checkpoint_...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `from_numpy`

Occurrences: 2

Context: ...y):             converted_torch_dict[key] = torch.from_numpy(value.T)         else:             converted_torc...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...state_dict(torch_params)      tok = AutoTokenizer.from_pretrained("ybelkada/test-pix2struct-tokenizer")     image_p...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `get_flax_param`

Occurrences: 2

Context: ...ctTextConfig,     Pix2StructVisionConfig, )   def get_flax_param(t5x_checkpoint_path):     flax_params = checkpoin...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...oder_config = Pix2StructVisionConfig(             hidden_size=1536, d_ff=3968, num_attention_heads=24, num_hidd...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `image_processor`

Occurrences: 5

Context: ...trained("ybelkada/test-pix2struct-tokenizer")     image_processor = Pix2StructImageProcessor()     processor = Pix2...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `is_vqa`

Occurrences: 5

Context: ..._path, pytorch_dump_folder_path, use_large=False, is_vqa=False ):     flax_params = get_flax_param(t5x_che...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `layer_norm`

Occurrences: 3

Context: ... "pre_self_attention_layer_norm": "self_attention.layer_norm",         "pre_cross_attention_layer_norm": "enco...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...,         "decoder.logits_dense.weight": "decoder.lm_head.weight",     }      for key in flax_dict:        ...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...me_and_convert_flax_params(flax_params)     model.load_state_dict(torch_params)      tok = AutoTokenizer.from_pretr...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `logits_dense`

Occurrences: 1

Context: ...ecoder.final_layer_norm.weight",         "decoder.logits_dense.weight": "decoder.lm_head.weight",     }      for...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `max_patches`

Occurrences: 1

Context: ...  if use_large:         processor.image_processor.max_patches = 4096      processor.image_processor.is_vqa = Tr...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `new_key`

Occurrences: 17

Context: ... remove the first prefix from the key             new_key = ".".join(key[1:])              # rename the key...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...nConfig(             hidden_size=1536, d_ff=3968, num_attention_heads=24, num_hidden_layers=18         )         decode...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...Pix2StructTextConfig(hidden_size=1536, d_ff=3968, num_heads=24, num_layers=18)     config = Pix2StructConfig(...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...den_size=1536, d_ff=3968, num_attention_heads=24, num_hidden_layers=18         )         decoder_config = Pix2StructT...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `num_layers`

Occurrences: 1

Context: ...Config(hidden_size=1536, d_ff=3968, num_heads=24, num_layers=18)     config = Pix2StructConfig(         vision...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...true", help="Use large model.")     args = parser.parse_args()      convert_pix2struct_original_pytorch_checkp...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `pos_embedding`

Occurrences: 2

Context: ...,         "scale": "weight",         "embedders_0.pos_embedding": "row_embedder.weight",         "embedders_1.pos...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `pre_cross_attention_layer_norm`

Occurrences: 1

Context: ...ayer_norm": "self_attention.layer_norm",         "pre_cross_attention_layer_norm": "encoder_decoder_attention.layer_norm",        ...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `pre_mlp_layer_norm`

Occurrences: 1

Context: ...,         "mlp.": "mlp.DenseReluDense.",         "pre_mlp_layer_norm": "mlp.layer_norm",         "self_attention.o": "...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `pre_self_attention_layer_norm`

Occurrences: 1

Context: ..."encoder_decoder_attention.attention.o",         "pre_self_attention_layer_norm": "self_attention.layer_norm",         "pre_cross...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 7

Context: ...ytorch_checkpoint_to_hf(     t5x_checkpoint_path, pytorch_dump_folder_path, use_large=False, is_vqa=False ):     flax_params...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `rel_embedding`

Occurrences: 1

Context: ...mbed_tokens.weight",         "decoder.relpos_bias.rel_embedding": "decoder.layer.0.self_attention.attention.relat...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `relative_attention_bias`

Occurrences: 1

Context: ...dding": "decoder.layer.0.self_attention.attention.relative_attention_bias.weight",         "decoder.decoder_norm.weight": "...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `relpos_bias`

Occurrences: 1

Context: ...: "decoder.embed_tokens.weight",         "decoder.relpos_bias.rel_embedding": "decoder.layer.0.self_attention.a...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `rename_and_convert_flax_params`

Occurrences: 2

Context: ...en_dict(flax_params)     return flax_params   def rename_and_convert_flax_params(flax_dict):     converted_dict = {}      CONVERSI...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `row_embedder`

Occurrences: 1

Context: ...: "weight",         "embedders_0.pos_embedding": "row_embedder.weight",         "embedders_1.pos_embedding": "co...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...torch_dump_folder_path, exist_ok=True)      model.save_pretrained(pytorch_dump_folder_path)     processor.save_pret...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `self_attention`

Occurrences: 4

Context: ...ion.o",         "pre_self_attention_layer_norm": "self_attention.layer_norm",         "pre_cross_attention_layer_n...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `store_true`

Occurrences: 2

Context: ...")     parser.add_argument("--use_large", action="store_true", help="Use large model.")     parser.add_argumen...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `text_config`

Occurrences: 1

Context: ...(         vision_config=encoder_config.to_dict(), text_config=decoder_config.to_dict(), is_vqa=is_vqa     )    ...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...tructConfig(         vision_config=encoder_config.to_dict(), text_config=decoder_config.to_dict(), is_vqa=i...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `token_embedder`

Occurrences: 1

Context: ...ed_dict = {}      CONVERSION_MAPPING = {         "token_embedder": "embeddings",         "encoder_norm": "layernor...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `torch`

Occurrences: 4

Context: ...ense. import argparse import os import re  import torch from flax.traverse_util import flatten_dict from ...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `torch_params`

Occurrences: 2

Context: ...= Pix2StructForConditionalGeneration(config)      torch_params = rename_and_convert_flax_params(flax_params)    ...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...rt flatten_dict from t5x import checkpoints  from transformers import (     AutoTokenizer,     Pix2StructConfig,...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `traverse_util`

Occurrences: 1

Context: ...parse import os import re  import torch from flax.traverse_util import flatten_dict from t5x import checkpoints  ...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `use_large`

Occurrences: 5

Context: ...   t5x_checkpoint_path, pytorch_dump_folder_path, use_large=False, is_vqa=False ):     flax_params = get_flax...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

### `vision_config`

Occurrences: 1

Context: ...layers=18)     config = Pix2StructConfig(         vision_config=encoder_config.to_dict(), text_config=decoder_con...

[View in documentation](convert_pix2struct_original_pytorch_to_hf.py_docs.md)

