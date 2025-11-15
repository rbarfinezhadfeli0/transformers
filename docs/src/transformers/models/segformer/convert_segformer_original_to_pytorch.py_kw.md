# Keywords: convert_segformer_original_to_pytorch.py

**File**: `src/transformers/models/segformer/convert_segformer_original_to_pytorch.py`
**Keywords extracted**: 70

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()      parser.add_argument(         "--model_name...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ngface_hub import hf_hub_download from PIL import Image  from transformers import (     SegformerConfig, ...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `OrderedDict`

Occurrences: 2

Context: ...port argparse import json from collections import OrderedDict from pathlib import Path  import requests import ...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `Path`

Occurrences: 4

Context: ...ollections import OrderedDict from pathlib import Path  import requests import torch from huggingface_hu...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ...odel and image processor     logger.info(f"Saving PyTorch model and image processor to {pytorch_dump_folder...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `SegFormer`

Occurrences: 3

Context: ...s and # limitations under the License. """Convert SegFormer checkpoints."""  import argparse import json from...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `SegformerConfig`

Occurrences: 2

Context: ... PIL import Image  from transformers import (     SegformerConfig,     SegformerForImageClassification,     Segform...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `SegformerForImageClassification`

Occurrences: 2

Context: ...om transformers import (     SegformerConfig,     SegformerForImageClassification,     SegformerForSemanticSegmentation,     Segfor...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `SegformerForSemanticSegmentation`

Occurrences: 2

Context: ...rConfig,     SegformerForImageClassification,     SegformerForSemanticSegmentation,     SegformerImageProcessor, ) from transformers...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `SegformerImageProcessor`

Occurrences: 2

Context: ...cation,     SegformerForSemanticSegmentation,     SegformerImageProcessor, ) from transformers.utils import logging   loggi...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...(1, 19, 128, 128)         else:             raise ValueError(f"Model {model_name} not supported")     elif "mi...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...   parser = argparse.ArgumentParser()      parser.add_argument(         "--model_name",         default="segform...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...nse. """Convert SegFormer checkpoints."""  import argparse import json from collections import OrderedDict f...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `batch_norm`

Occurrences: 1

Context: ...             key = key.replace("linear_fuse.bn", "batch_norm")         if "linear_c" in key:             # rep...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `checkpoint_path`

Occurrences: 5

Context: ...ad() def convert_segformer_checkpoint(model_name, checkpoint_path, pytorch_dump_folder_path):     """     Copy/past...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `collections`

Occurrences: 1

Context: ...checkpoints."""  import argparse import json from collections import OrderedDict from pathlib import Path  impo...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `conv_seg`

Occurrences: 2

Context: ...encoder_only:         del state_dict["decode_head.conv_seg.weight"]         del state_dict["decode_head.conv...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `convert_segformer_checkpoint`

Occurrences: 2

Context: ...ue).raw)      return image   @torch.no_grad() def convert_segformer_checkpoint(model_name, checkpoint_path, pytorch_dump_folder_...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `decode_head`

Occurrences: 2

Context: ...     if not encoder_only:         del state_dict["decode_head.conv_seg.weight"]         del state_dict["decode_...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `decoder_hidden_size`

Occurrences: 5

Context: ...hidden_sizes = [64, 128, 320, 512]         config.decoder_hidden_size = 256     elif size == "b2":         config.hidde...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `do_random_crop`

Occurrences: 1

Context: ..._scale=(512, 512), keep_ratio=False, align=False, do_random_crop=False     )      # prepare image     image = prep...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `encoder_only`

Occurrences: 10

Context: ...et_logger(__name__)   def rename_keys(state_dict, encoder_only=False):     new_state_dict = OrderedDict()     fo...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...th}...")     Path(pytorch_dump_folder_path).mkdir(exist_ok=True)     model.save_pretrained(pytorch_dump_fold...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `expected_shape`

Occurrences: 4

Context: ...    filename = "ade20k-id2label.json"             expected_shape = (1, 150, 128, 128)         elif "city" in model...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `expected_slice`

Occurrences: 17

Context: ...el_values)     logits = outputs.logits      # set expected_slice based on model name     # ADE20k checkpoints     ...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def rename_keys(state_dict, encoder_o...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...requests import torch from huggingface_hub import hf_hub_download from PIL import Image  from transformers import (...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `hidden_sizes`

Occurrences: 9

Context: ...ey.weight"] = kv_weight[                 : config.hidden_sizes[i], :             ]             state_dict[f"segf...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ib import Path  import requests import torch from huggingface_hub import hf_hub_download from PIL import Image  fro...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...oad image processor (only resize + normalize)     image_processor = SegformerImageProcessor(         image_scale=(5...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `image_scale`

Occurrences: 1

Context: ...mage_processor = SegformerImageProcessor(         image_scale=(512, 512), keep_ratio=False, align=False, do_ran...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `json`

Occurrences: 5

Context: ...SegFormer checkpoints."""  import argparse import json from collections import OrderedDict from pathlib ...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `keep_ratio`

Occurrences: 1

Context: ...erImageProcessor(         image_scale=(512, 512), keep_ratio=False, align=False, do_random_crop=False     )   ...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `kv_bias`

Occurrences: 3

Context: ...ck.{i}.{j}.attention.self.kv.weight")             kv_bias = state_dict.pop(f"segformer.encoder.block.{i}.{j...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `kv_weight`

Occurrences: 3

Context: ...atrix in the original implementation)             kv_weight = state_dict.pop(f"segformer.encoder.block.{i}.{j...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `layer_norm`

Occurrences: 7

Context: ...m" in key:             key = key.replace("norm", "layer_norm")         if "segformer.encoder.layer_norm" in ke...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `linear_c`

Occurrences: 6

Context: ...place("linear_fuse.bn", "batch_norm")         if "linear_c" in key:             # replace for example linear...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `linear_fuse`

Occurrences: 4

Context: ....replace("linear_pred", "classifier")         if "linear_fuse" in key:             key = key.replace("linear_fu...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `linear_pred`

Occurrences: 2

Context: ...   key = key.replace("fc2", "dense2")         if "linear_pred" in key:             key = key.replace("linear_pr...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...egformerForSemanticSegmentation(config)     model.load_state_dict(state_dict)     model.eval()      # forward pass ...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...rImageProcessor, ) from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 2

Context: ...         state_dict = torch.load(checkpoint_path, map_location=torch.device("cpu"), weights_only=True)     else:...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `model_name`

Occurrences: 28

Context: ...@torch.no_grad() def convert_segformer_checkpoint(model_name, checkpoint_path, pytorch_dump_folder_path):     ...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `new_state_dict`

Occurrences: 3

Context: ... rename_keys(state_dict, encoder_only=False):     new_state_dict = OrderedDict()     for key, value in state_dict....

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...url, stream=True).raw)      return image   @torch.no_grad() def convert_segformer_checkpoint(model_name, ch...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `num_encoder_blocks`

Occurrences: 1

Context: ... of the encoder blocks:     for i in range(config.num_encoder_blocks):         for j in range(config.depths[i]):      ...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 3

Context: ...       if "ade" in model_name:             config.num_labels = 150             filename = "ade20k-id2label.jso...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...to output PyTorch model."     )     args = parser.parse_args()     convert_segformer_checkpoint(args.model_nam...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `patch_embed`

Occurrences: 4

Context: ...lace("backbone", "segformer.encoder")         if "patch_embed" in key:             # replace for example patch_...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `patch_embeddings`

Occurrences: 2

Context: ...            # replace for example patch_embed1 by patch_embeddings.0             idx = key[key.find("patch_embed") +...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...ort json from collections import OrderedDict from pathlib import Path  import requests import torch from hu...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `pixel_values`

Occurrences: 3

Context: ...    # prepare image     image = prepare_img()     pixel_values = image_processor(images=image, return_tensors="p...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `predicted_class_idx`

Occurrences: 2

Context: ...9316]],             ]         )     else:         predicted_class_idx = logits.argmax(-1).item()         print("Predict...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ... # We will verify our results on a COCO image def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 7

Context: ...segformer_checkpoint(model_name, checkpoint_path, pytorch_dump_folder_path):     """     Copy/paste/tweak model's weights to...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `read_in_k_v`

Occurrences: 2

Context: ...ict[key] = value      return new_state_dict   def read_in_k_v(state_dict, config):     # for each of the encode...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `rename_keys`

Occurrences: 2

Context: ...nfo() logger = logging.get_logger(__name__)   def rename_keys(state_dict, encoder_only=False):     new_state_di...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...lse      # set attributes based on model_name     repo_id = "huggingface/label-files"     if "segformer" in...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...json.load(open(hf_hub_download(repo_id, filename, repo_type="dataset"), "r"))     id2label = {int(k): v for k...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `requests`

Occurrences: 2

Context: ...port OrderedDict from pathlib import Path  import requests import torch from huggingface_hub import hf_hub_d...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `reshape_last_stage`

Occurrences: 1

Context: ...ad state dict     if encoder_only:         config.reshape_last_stage = False         model = SegformerForImageClassifi...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...     pixel_values = image_processor(images=image, return_tensors="pt").pixel_values      logger.info(f"Converting ...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ..._dump_folder_path).mkdir(exist_ok=True)     model.save_pretrained(pytorch_dump_folder_path)     image_processor.sav...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def ren...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 18

Context: ... = logging.get_logger(__name__)   def rename_keys(state_dict, encoder_only=False):     new_state_dict = Ordere...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `torch`

Occurrences: 22

Context: ... from pathlib import Path  import requests import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...mport hf_hub_download from PIL import Image  from transformers import (     SegformerConfig,     SegformerForIma...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...Segmentation,     SegformerImageProcessor, ) from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 2

Context: ...heckpoint_path, map_location=torch.device("cpu"), weights_only=True)     else:         state_dict = torch.load(c...

[View in documentation](convert_segformer_original_to_pytorch.py_docs.md)

