# Keywords: convert_vilt_original_to_pytorch.py

**File**: `src/transformers/models/vilt/convert_vilt_original_to_pytorch.py`
**Keywords extracted**: 85

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `BertTokenizer`

Occurrences: 2

Context: ... PIL import Image  from transformers import (     BertTokenizer,     ViltConfig,     ViltForImageAndTextRetrieval...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 3

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `Image`

Occurrences: 4

Context: ...ngface_hub import hf_hub_download from PIL import Image  from transformers import (     BertTokenizer,   ...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `LayerNorm`

Occurrences: 4

Context: ...ht",             ),             ("text_embeddings.LayerNorm.weight", "vilt.embeddings.text_embeddings.LayerNo...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `Path`

Occurrences: 3

Context: ...  import argparse import json from pathlib import Path  import requests import torch from huggingface_hu...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model directory."     )      args = parser.parse_...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...= ViltForMaskedLM(config)     else:         raise ValueError("Unknown model type")      # load state_dict of o...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `ViltConfig`

Occurrences: 2

Context: ...from transformers import (     BertTokenizer,     ViltConfig,     ViltForImageAndTextRetrieval,     ViltForIma...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `ViltForImageAndTextRetrieval`

Occurrences: 2

Context: ...s import (     BertTokenizer,     ViltConfig,     ViltForImageAndTextRetrieval,     ViltForImagesAndTextClassification,     Vilt...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `ViltForImagesAndTextClassification`

Occurrences: 2

Context: ...ViltConfig,     ViltForImageAndTextRetrieval,     ViltForImagesAndTextClassification,     ViltForMaskedLM,     ViltForQuestionAnswerin...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `ViltForQuestionAnswering`

Occurrences: 2

Context: ...esAndTextClassification,     ViltForMaskedLM,     ViltForQuestionAnswering,     ViltImageProcessor,     ViltProcessor, ) fro...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `ViltImageProcessor`

Occurrences: 2

Context: ...iltForMaskedLM,     ViltForQuestionAnswering,     ViltImageProcessor,     ViltProcessor, ) from transformers.utils imp...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `ViltProcessor`

Occurrences: 2

Context: ...ForQuestionAnswering,     ViltImageProcessor,     ViltProcessor, ) from transformers.utils import logging   loggi...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--checkpoint_url",         default="htt...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...s from the original Github repository."""  import argparse import json from pathlib import Path  import requ...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `checkpoint_url`

Occurrences: 8

Context: ...al   @torch.no_grad() def convert_vilt_checkpoint(checkpoint_url, pytorch_dump_folder_path):     """     Copy/past...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `cls_token`

Occurrences: 2

Context: ...     # patch embeddings             ("transformer.cls_token", "vilt.embeddings.cls_token"),             ("tra...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `convert_vilt_checkpoint`

Occurrences: 2

Context: ...op(old)     dct[new] = val   @torch.no_grad() def convert_vilt_checkpoint(checkpoint_url, pytorch_dump_folder_path):     ""...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `create_rename_keys`

Occurrences: 2

Context: ...inal name on the left, our name on the right) def create_rename_keys(config, vqa_model=False, nlvr_model=False, irtr_m...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...d_shape      Path(pytorch_dump_folder_path).mkdir(exist_ok=True)     print(f"Saving model and processor to {...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `expected_shape`

Occurrences: 6

Context: ...)      # Verify outputs     if mlm_model:         expected_shape = torch.Size([1, 11, 30522])         expected_sli...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `expected_slice`

Occurrences: 7

Context: ...pected_shape = torch.Size([1, 11, 30522])         expected_slice = torch.tensor([-12.5061, -12.5123, -12.5174])   ...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...Processor(size=384)     tokenizer = BertTokenizer.from_pretrained("google-bert/bert-base-uncased")     processor = ...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   # here we list all keys to be renamed...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...requests import torch from huggingface_hub import hf_hub_download from PIL import Image  from transformers import (...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...y.weight"] = in_proj_weight[             : config.hidden_size, :         ]         state_dict[f"{prefix}encoder...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ib import Path  import requests import torch from huggingface_hub import hf_hub_download from PIL import Image  fro...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `ignore_keys`

Occurrences: 4

Context: ... def remove_classification_head_(state_dict):     ignore_keys = ["head.weight", "head.bias"]     for k in ignor...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...tate_dict(state_dict)      # Define processor     image_processor = ViltImageProcessor(size=384)     tokenizer = Be...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...tialize HuggingFace model     config = ViltConfig(image_size=384, patch_size=32, tie_word_embeddings=False)   ...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `in_proj_bias`

Occurrences: 4

Context: ..."transformer.blocks.{i}.attn.qkv.weight")         in_proj_bias = state_dict.pop(f"transformer.blocks.{i}.attn.qk...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `in_proj_weight`

Occurrences: 4

Context: ...(in timm, this is a single matrix + bias)         in_proj_weight = state_dict.pop(f"transformer.blocks.{i}.attn.qk...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...ensors="pt")         outputs = model(             input_ids=encoding_1.input_ids,             pixel_values=en...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `irtr_model`

Occurrences: 5

Context: ...e_keys(config, vqa_model=False, nlvr_model=False, irtr_model=False):     rename_keys = []     for i in range(c...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `itm_score`

Occurrences: 2

Context: ... mlm_model or irtr_model:         ignore_keys = ["itm_score.fc.weight", "itm_score.fc.bias"]         for k in...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `json`

Occurrences: 3

Context: ...nal Github repository."""  import argparse import json from pathlib import Path  import requests import ...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ...locks.{i}.norm2.weight", f"vilt.encoder.layer.{i}.layernorm_after.weight"))         rename_keys.append((f"transform...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ...locks.{i}.norm1.weight", f"vilt.encoder.layer.{i}.layernorm_before.weight"))         rename_keys.append((f"transform...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 2

Context: ...el:         missing_keys, unexpected_keys = model.load_state_dict(state_dict, strict=False)         assert missing_...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `load_state_dict_from_url`

Occurrences: 1

Context: ...e and rename some keys     state_dict = torch.hub.load_state_dict_from_url(checkpoint_url, map_location="cpu")["state_dict"]...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...  ViltProcessor, ) from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...orch.hub.load_state_dict_from_url(checkpoint_url, map_location="cpu")["state_dict"]     rename_keys = create_ren...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `missing_keys`

Occurrences: 2

Context: ... model     model.eval()     if mlm_model:         missing_keys, unexpected_keys = model.load_state_dict(state_di...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `mlm_itm`

Occurrences: 1

Context: ... = ViltForImageAndTextRetrieval(config)     elif "mlm_itm" in checkpoint_url:         mlm_model = True     ...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `mlm_model`

Occurrences: 6

Context: ...84, patch_size=32, tie_word_embeddings=False)     mlm_model = False     vqa_model = False     nlvr_model = Fa...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `mlm_score`

Occurrences: 1

Context: ...t, strict=False)         assert missing_keys == ["mlm_score.decoder.bias"]     else:         model.load_state...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `modality_type_vocab_size`

Occurrences: 1

Context: ...r k, v in config.id2label.items()}         config.modality_type_vocab_size = 3         model = ViltForImagesAndTextClassific...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `nlvr_model`

Occurrences: 7

Context: ...) def create_rename_keys(config, vqa_model=False, nlvr_model=False, irtr_model=False):     rename_keys = []   ...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...   val = dct.pop(old)     dct[new] = val   @torch.no_grad() def convert_vilt_checkpoint(checkpoint_url, pyt...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...):     rename_keys = []     for i in range(config.num_hidden_layers):         # encoder layers: output projection, 2 ...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 2

Context: ...oint_url:         vqa_model = True         config.num_labels = 3129         repo_id = "huggingface/label-files...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...yTorch model directory."     )      args = parser.parse_args()     convert_vilt_checkpoint(args.checkpoint_url...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `patch_embed`

Occurrences: 2

Context: ...embeddings.cls_token"),             ("transformer.patch_embed.proj.weight", "vilt.embeddings.patch_embeddings.p...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `patch_embeddings`

Occurrences: 2

Context: ...former.patch_embed.proj.weight", "vilt.embeddings.patch_embeddings.projection.weight"),             ("transformer.pa...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...ace model     config = ViltConfig(image_size=384, patch_size=32, tie_word_embeddings=False)     mlm_model = Fa...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ... repository."""  import argparse import json from pathlib import Path  import requests import torch from hu...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `pixel_values`

Occurrences: 3

Context: ...      input_ids=encoding_1.input_ids,             pixel_values=encoding_1.pixel_values,             pixel_values...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `pos_embed`

Occurrences: 1

Context: ...ings.projection.bias"),             ("transformer.pos_embed", "vilt.embeddings.position_embeddings"),        ...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `position_embeddings`

Occurrences: 3

Context: ...),             (                 "text_embeddings.position_embeddings.weight",                 "vilt.embeddings.text_em...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `position_ids`

Occurrences: 2

Context: ...ht",             ),             ("text_embeddings.position_ids", "vilt.embeddings.text_embeddings.position_ids")...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `predicted_id`

Occurrences: 2

Context: ...ify masked token prediction equals "cats"         predicted_id = outputs.logits[0, 4, :].argmax(-1).item()      ...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `predicted_idx`

Occurrences: 2

Context: ...       # verify vqa prediction equals "2"         predicted_idx = outputs.logits.argmax(-1).item()         assert...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 7

Context: ...rad() def convert_vilt_checkpoint(checkpoint_url, pytorch_dump_folder_path):     """     Copy/paste/tweak model's weights to...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `read_in_q_k_v`

Occurrences: 2

Context: ...h encoder layer into queries, keys and values def read_in_q_k_v(state_dict, config):     for i in range(config.nu...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `remove_classification_head_`

Occurrences: 1

Context: ...ias"] = in_proj_bias[-config.hidden_size :]   def remove_classification_head_(state_dict):     ignore_keys = ["head.weight", "h...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...gnore_keys:         state_dict.pop(k, None)   def rename_key(dct, old, new):     val = dct.pop(old)     dct[ne...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `rename_keys`

Occurrences: 18

Context: ...l=False, nlvr_model=False, irtr_model=False):     rename_keys = []     for i in range(config.num_hidden_layers)...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...l = True         config.num_labels = 3129         repo_id = "huggingface/label-files"         filename = "v...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...json.load(open(hf_hub_download(repo_id, filename, repo_type="dataset"), "r"))         id2label = {int(k): v f...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `requests`

Occurrences: 4

Context: ...arse import json from pathlib import Path  import requests import torch from huggingface_hub import hf_hub_d...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...   )         encoding_1 = processor(image1, text, return_tensors="pt")         encoding_2 = processor(image2, text...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...ocessor to {pytorch_dump_folder_path}")     model.save_pretrained(pytorch_dump_folder_path)     processor.save_pret...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   # here ...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 19

Context: ...r into queries, keys and values def read_in_q_k_v(state_dict, config):     for i in range(config.num_hidden_la...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `text_embeddings`

Occurrences: 12

Context: ...    [             # text embeddings             ("text_embeddings.word_embeddings.weight", "vilt.embeddings.text_em...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...onfig = ViltConfig(image_size=384, patch_size=32, tie_word_embeddings=False)     mlm_model = False     vqa_model = Fals...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `token_type_embeddings`

Occurrences: 4

Context: ...),             (                 "text_embeddings.token_type_embeddings.weight",                 "vilt.embeddings.text_em...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `torch`

Occurrences: 13

Context: ... from pathlib import Path  import requests import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...mport hf_hub_download from PIL import Image  from transformers import (     BertTokenizer,     ViltConfig,     V...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...    ViltImageProcessor,     ViltProcessor, ) from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `unexpected_keys`

Occurrences: 1

Context: ...el.eval()     if mlm_model:         missing_keys, unexpected_keys = model.load_state_dict(state_dict, strict=False)...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `vqa_classifier`

Occurrences: 6

Context: ...name_keys.extend(             [                 ("vqa_classifier.0.weight", "classifier.0.weight"),               ...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `vqa_model`

Occurrences: 6

Context: ...name on the right) def create_rename_keys(config, vqa_model=False, nlvr_model=False, irtr_model=False):     r...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

### `word_embeddings`

Occurrences: 2

Context: ...  # text embeddings             ("text_embeddings.word_embeddings.weight", "vilt.embeddings.text_embeddings.word_em...

[View in documentation](convert_vilt_original_to_pytorch.py_docs.md)

