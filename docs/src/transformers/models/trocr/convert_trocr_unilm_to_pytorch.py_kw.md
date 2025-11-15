# Keywords: convert_trocr_unilm_to_pytorch.py

**File**: `src/transformers/models/trocr/convert_trocr_unilm_to_pytorch.py`
**Keywords extracted**: 69

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()      parser.add_argument(         "--checkpoint...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ath  import requests import torch from PIL import Image  from transformers import (     RobertaTokenizer,...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `Path`

Occurrences: 3

Context: ...pository."""  import argparse from pathlib import Path  import requests import torch from PIL import Ima...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...      type=str,         help="URL to the original PyTorch checkpoint (.pth file).",     )     parser.add_ar...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `RobertaTokenizer`

Occurrences: 2

Context: ... PIL import Image  from transformers import (     RobertaTokenizer,     TrOCRConfig,     TrOCRForCausalLM,     TrOCR...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...ncoder_hidden_size = 1024     else:         raise ValueError("Should either find 'base' or 'large' in checkpoi...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `VisionEncoderDecoderModel`

Occurrences: 3

Context: ...ig,     TrOCRForCausalLM,     TrOCRProcessor,     VisionEncoderDecoderModel,     ViTConfig,     ViTImageProcessor,     ViTMod...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `activation_function`

Occurrences: 1

Context: ...ie_word_embeddings = False         decoder_config.activation_function = "relu"         decoder_config.max_position_embe...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...   parser = argparse.ArgumentParser()      parser.add_argument(         "--checkpoint_url",         default="htt...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `add_pooling_layer`

Occurrences: 1

Context: ...Face model     encoder = ViTModel(encoder_config, add_pooling_layer=False)     decoder = TrOCRForCausalLM(decoder_con...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...checkpoints from the unilm repository."""  import argparse from pathlib import Path  import requests import ...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `check_hash`

Occurrences: 1

Context: ...dict_from_url(checkpoint_url, map_location="cpu", check_hash=True)["model"]      rename_keys = create_rename_k...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `checkpoint_url`

Occurrences: 19

Context: ...e of the IAM Handwriting Database def prepare_img(checkpoint_url):     if "handwritten" in checkpoint_url:        ...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `cls_token`

Occurrences: 2

Context: ...keys.extend(         [             ("encoder.deit.cls_token", "encoder.embeddings.cls_token"),             ("...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `convert_tr_ocr_checkpoint`

Occurrences: 2

Context: ...nvert("RGB")     return im   @torch.no_grad() def convert_tr_ocr_checkpoint(checkpoint_url, pytorch_dump_folder_path):     ""...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `create_rename_keys`

Occurrences: 2

Context: ...inal name on the left, our name on the right) def create_rename_keys(encoder_config, decoder_config):     rename_keys ...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `decoder_config`

Occurrences: 12

Context: ...the right) def create_rename_keys(encoder_config, decoder_config):     rename_keys = []     for i in range(encoder...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `decoder_input_ids`

Occurrences: 3

Context: ...nsors="pt").pixel_values      # verify logits     decoder_input_ids = torch.tensor([[model.config.decoder.decoder_sta...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `decoder_start_token_id`

Occurrences: 1

Context: ...r_input_ids = torch.tensor([[model.config.decoder.decoder_start_token_id]])     outputs = model(pixel_values=pixel_values,...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `encoder_config`

Occurrences: 17

Context: ...ft, our name on the right) def create_rename_keys(encoder_config, decoder_config):     rename_keys = []     for i ...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `encoder_hidden_size`

Occurrences: 2

Context: ... "base" in checkpoint_url:         decoder_config.encoder_hidden_size = 768     elif "large" in checkpoint_url:        ...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...pected"      Path(pytorch_dump_folder_path).mkdir(exist_ok=True)     print(f"Saving model to {pytorch_dump_f...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...coder_input_ids)     logits = outputs.logits      expected_shape = torch.Size([1, 1, 50265])     if "trocr-base-ha...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `expected_slice`

Occurrences: 5

Context: ...rocr-base-handwritten" in checkpoint_url:         expected_slice = torch.tensor(             [-1.4502, -4.6683, -0...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...nfig.image_size)     tokenizer = RobertaTokenizer.from_pretrained("FacebookAI/roberta-large")     processor = TrOCR...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   # here we list all keys to be renamed...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ..."] = in_proj_weight[             : encoder_config.hidden_size, :         ]         state_dict[f"encoder.encoder...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...(state_dict)      # Check outputs on an image     image_processor = ViTImageProcessor(size=encoder_config.image_siz...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `image_size`

Occurrences: 2

Context: ... on checkpoint_url     encoder_config = ViTConfig(image_size=384, qkv_bias=False)     decoder_config = TrOCRCo...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `in_proj_weight`

Occurrences: 4

Context: ...keys and values (only weights, no biases)         in_proj_weight = state_dict.pop(f"encoder.deit.blocks.{i}.attn.q...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ..._config.hidden_size = 1024         encoder_config.intermediate_size = 4096         encoder_config.num_hidden_layers =...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ...ks.{i}.norm2.weight", f"encoder.encoder.layer.{i}.layernorm_after.weight")         )         rename_keys.append((f"...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ...ks.{i}.norm1.weight", f"encoder.encoder.layer.{i}.layernorm_before.weight")         )         rename_keys.append((f"...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `layernorm_embedding`

Occurrences: 1

Context: ...osition_embeddings = False         decoder_config.layernorm_embedding = False      # load HuggingFace model     encoder...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ..._dict[key] = val      # load state dict     model.load_state_dict(state_dict)      # Check outputs on an image     ...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `load_state_dict_from_url`

Occurrences: 1

Context: ...odel, rename some keys     state_dict = torch.hub.load_state_dict_from_url(checkpoint_url, map_location="cpu", check_hash=Tr...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...r,     ViTModel, ) from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...orch.hub.load_state_dict_from_url(checkpoint_url, map_location="cpu", check_hash=True)["model"]      rename_keys...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...tivation_function = "relu"         decoder_config.max_position_embeddings = 1024         decoder_config.scale_embedding = T...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `model_zoo`

Occurrences: 1

Context: ...ult="https://layoutlm.blob.core.windows.net/trocr/model_zoo/fairseq/trocr-base-handwritten.pt",         type=...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...=True).raw).convert("RGB")     return im   @torch.no_grad() def convert_tr_ocr_checkpoint(checkpoint_url, p...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...fig.num_hidden_layers = 24         encoder_config.num_attention_heads = 16         decoder_config.encoder_hidden_size =...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `num_hidden_layers`

Occurrences: 3

Context: ...ename_keys = []     for i in range(encoder_config.num_hidden_layers):         # encoder layers: output projection, 2 ...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `output_projection`

Occurrences: 1

Context: ...op(key)         if key.startswith("decoder") and "output_projection" not in key:             state_dict["decoder.mode...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...to output PyTorch model."     )     args = parser.parse_args()     convert_tr_ocr_checkpoint(args.checkpoint_u...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `patch_embed`

Occurrences: 2

Context: ...position_embeddings"),             ("encoder.deit.patch_embed.proj.weight", "encoder.embeddings.patch_embedding...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `patch_embeddings`

Occurrences: 2

Context: ...eit.patch_embed.proj.weight", "encoder.embeddings.patch_embeddings.projection.weight"),             ("encoder.deit.p...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...om the unilm repository."""  import argparse from pathlib import Path  import requests import torch from PI...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `pixel_values`

Occurrences: 4

Context: ...= TrOCRProcessor(image_processor, tokenizer)      pixel_values = processor(images=prepare_img(checkpoint_url), r...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `pos_embed`

Occurrences: 1

Context: ...mbeddings.cls_token"),             ("encoder.deit.pos_embed", "encoder.embeddings.position_embeddings"),     ...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `position_embeddings`

Occurrences: 1

Context: ...   ("encoder.deit.pos_embed", "encoder.embeddings.position_embeddings"),             ("encoder.deit.patch_embed.proj.we...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...s on an image of the IAM Handwriting Database def prepare_img(checkpoint_url):     if "handwritten" in checkpoi...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 8

Context: ...d() def convert_tr_ocr_checkpoint(checkpoint_url, pytorch_dump_folder_path):     """     Copy/paste/tweak model's weights to...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `qkv_bias`

Occurrences: 1

Context: ...rl     encoder_config = ViTConfig(image_size=384, qkv_bias=False)     decoder_config = TrOCRConfig()      # ...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `read_in_q_k_v`

Occurrences: 2

Context: ...h encoder layer into queries, keys and values def read_in_q_k_v(state_dict, encoder_config):     for i in range(e...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ... -encoder_config.hidden_size :, :         ]   def rename_key(dct, old, new):     val = dct.pop(old)     dct[ne...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `rename_keys`

Occurrences: 15

Context: ..._rename_keys(encoder_config, decoder_config):     rename_keys = []     for i in range(encoder_config.num_hidden...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `requests`

Occurrences: 2

Context: ... import argparse from pathlib import Path  import requests import torch from PIL import Image  from transfor...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...s = processor(images=prepare_img(checkpoint_url), return_tensors="pt").pixel_values      # verify logits     decod...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...g model to {pytorch_dump_folder_path}")     model.save_pretrained(pytorch_dump_folder_path)     print(f"Saving proc...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `scale_embedding`

Occurrences: 1

Context: ...position_embeddings = 1024         decoder_config.scale_embedding = True         decoder_config.use_learned_positio...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   # here ...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 17

Context: ...r into queries, keys and values def read_in_q_k_v(state_dict, encoder_config):     for i in range(encoder_conf...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...stage1" in checkpoint_url:         decoder_config.tie_word_embeddings = False         decoder_config.activation_functio...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `torch`

Occurrences: 10

Context: ... from pathlib import Path  import requests import torch from PIL import Image  from transformers import (...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...requests import torch from PIL import Image  from transformers import (     RobertaTokenizer,     TrOCRConfig,  ...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...nfig,     ViTImageProcessor,     ViTModel, ) from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

### `use_learned_position_embeddings`

Occurrences: 1

Context: ...fig.scale_embedding = True         decoder_config.use_learned_position_embeddings = False         decoder_config.layernorm_embeddin...

[View in documentation](convert_trocr_unilm_to_pytorch.py_docs.md)

