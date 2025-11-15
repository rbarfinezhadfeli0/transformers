# Keywords: convert_vivit_flax_to_pytorch.py

**File**: `src/transformers/models/vivit/convert_vivit_flax_to_pytorch.py`
**Keywords extracted**: 76

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()      parser.add_argument("--output_model_name",...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `OrderedDict`

Occurrences: 2

Context: ...mport json import os.path from collections import OrderedDict  import numpy as np import requests import torch ...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `PILImageResampling`

Occurrences: 2

Context: ...ageProcessor from transformers.image_utils import PILImageResampling   def download_checkpoint(path):     url = "https...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ViViT checkpoints from the original repository to PyTorch. URL: https://github.com/google-research/scenic/t...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `VivitConfig`

Occurrences: 3

Context: ... import hf_hub_download  from transformers import VivitConfig, VivitForVideoClassification, VivitImageProcessor...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `VivitForVideoClassification`

Occurrences: 2

Context: ...b_download  from transformers import VivitConfig, VivitForVideoClassification, VivitImageProcessor from transformers.image_util...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `VivitImageProcessor`

Occurrences: 3

Context: ... import VivitConfig, VivitForVideoClassification, VivitImageProcessor from transformers.image_utils import PILImageResa...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 1

Context: ...   parser = argparse.ArgumentParser()      parser.add_argument("--output_model_name", "-o", type=str, help="Outp...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `add_image`

Occurrences: 1

Context: ...master/dmvr/modalities.py     # one can seen that add_image has default values for normalization_mean and nor...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...cenic/tree/main/scenic/projects/vivit """  import argparse import json import os.path from collections impor...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `chunk_size`

Occurrences: 1

Context: ...as req:             f.writelines(req.iter_content(chunk_size=2048))   def get_vivit_config() -> VivitConfig:  ...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `classification_head`

Occurrences: 3

Context: ..."Transformer"])   def transform_state(state_dict, classification_head=False):     transformer_layers = get_n_layers(sta...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `cls_token`

Occurrences: 1

Context: ...]["embedding"]["bias"]      new_state["embeddings.cls_token"] = state_dict["optimizer"]["target"]["cls"]     ...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `collections`

Occurrences: 1

Context: ...  import argparse import json import os.path from collections import OrderedDict  import numpy as np import req...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `convert`

Occurrences: 2

Context: ...ero_centering is True      return extractor   def convert(output_path: str):     flax_model_path = "checkpo...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `crop_size`

Occurrences: 1

Context: ...actor.do_center_crop is True     assert extractor.crop_size == {"width": 224, "height": 224}     assert extra...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `do_center_crop`

Occurrences: 1

Context: ...ze == {"shortest_edge": 256}     assert extractor.do_center_crop is True     assert extractor.crop_size == {"width...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `do_normalize`

Occurrences: 1

Context: ...hose when calling this func)     assert extractor.do_normalize is False     assert extractor.do_rescale is True ...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `do_rescale`

Occurrences: 1

Context: ...ractor.do_normalize is False     assert extractor.do_rescale is True     assert extractor.rescale_factor == 1 ...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ...tor = VivitImageProcessor()      assert extractor.do_resize is True     assert extractor.size == {"shortest_e...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `do_zero_centering`

Occurrences: 1

Context: ...e in original implementation     assert extractor.do_zero_centering is True      return extractor   def convert(outpu...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `download_checkpoint`

Occurrences: 2

Context: ...rmers.image_utils import PILImageResampling   def download_checkpoint(path):     url = "https://storage.googleapis.com/...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `encoder_norm`

Occurrences: 2

Context: ...state_dict["optimizer"]["target"]["Transformer"]["encoder_norm"]["bias"]     new_state["layernorm.weight"] = sta...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...tensors="pt")      outputs = model(**inputs)      expected_shape = torch.Size([1, 400])     expected_slice = torch...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...s)      expected_shape = torch.Size([1, 400])     expected_slice = torch.tensor([-1.0543, 2.0764, -0.2104, 0.4439,...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `flax.training.checkpoints`

Occurrences: 1

Context: ...ort numpy as np import requests import torch from flax.training.checkpoints import restore_checkpoint from huggingface_hub im...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `flax_model_path`

Occurrences: 4

Context: ...rn extractor   def convert(output_path: str):     flax_model_path = "checkpoint"      if not os.path.exists(flax_mo...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `get_n_layers`

Occurrences: 2

Context: ...el"]         ),     }      return new_state   def get_n_layers(state_dict):     return sum(1 if "encoderblock_" ...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `get_processor`

Occurrences: 2

Context: .../vivit/configs/kinetics400/vivit_base_k400.py def get_processor() -> VivitImageProcessor:     extractor = VivitIm...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `get_vivit_config`

Occurrences: 2

Context: ...itelines(req.iter_content(chunk_size=2048))   def get_vivit_config() -> VivitConfig:     config = VivitConfig()     ...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `hf_hub_download`

Occurrences: 3

Context: ...rt restore_checkpoint from huggingface_hub import hf_hub_download  from transformers import VivitConfig, VivitForVi...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...aining.checkpoints import restore_checkpoint from huggingface_hub import hf_hub_download  from transformers import ...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...   config = get_vivit_config()      assert config.image_size == 224     assert config.num_frames == 32      mo...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...sification, VivitImageProcessor from transformers.image_utils import PILImageResampling   def download_checkpoi...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `iter_content`

Occurrences: 1

Context: ...stream=True) as req:             f.writelines(req.iter_content(chunk_size=2048))   def get_vivit_config() -> Viv...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `json`

Occurrences: 3

Context: ...scenic/projects/vivit """  import argparse import json import os.path from collections import OrderedDic...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ... state["LayerNorm_0"]["scale"],         prefix + "layernorm_after.bias": state["LayerNorm_1"]["bias"],         pref...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ...lock_0"]["Dense_1"]["kernel"]),         prefix + "layernorm_before.bias": state["LayerNorm_0"]["bias"],         pref...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...l = VivitForVideoClassification(config)     model.load_state_dict(new_state)     model.eval()      extractor = get_...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `new_state`

Occurrences: 17

Context: ...ock_{i}"]      prefix = f"encoder.layer.{i}."     new_state = {         prefix + "intermediate.dense.bias": s...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `normalization_mean`

Occurrences: 1

Context: ...ne can seen that add_image has default values for normalization_mean and normalization_std set to 0 and 1     # which ...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `normalization_std`

Occurrences: 1

Context: ...age has default values for normalization_mean and normalization_std set to 0 and 1     # which effectively means no n...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `num_frames`

Occurrences: 1

Context: ...assert config.image_size == 224     assert config.num_frames == 32      model = VivitForVideoClassification(co...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...vitConfig:     config = VivitConfig()      config.num_labels = 400     repo_id = "huggingface/label-files"    ...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `numpy`

Occurrences: 1

Context: ....path from collections import OrderedDict  import numpy as np import requests import torch from flax.trai...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `os.path`

Occurrences: 2

Context: ...cts/vivit """  import argparse import json import os.path from collections import OrderedDict  import numpy...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `output_model_name`

Occurrences: 2

Context: ...arse.ArgumentParser()      parser.add_argument("--output_model_name", "-o", type=str, help="Output path for the conve...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `output_path`

Occurrences: 3

Context: ...ering is True      return extractor   def convert(output_path: str):     flax_model_path = "checkpoint"      if...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `output_projection`

Occurrences: 2

Context: ...= np.transpose(state_dict["optimizer"]["target"]["output_projection"]["kernel"])         new_state["classifier.bias"]...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... converted HuggingFace model")      args = parser.parse_args()     convert(args.output_model_name) ...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `patch_embeddings`

Occurrences: 2

Context: ...ncoder_norm"]["scale"]      new_state["embeddings.patch_embeddings.projection.weight"] = np.transpose(         state...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `pos_embedding`

Occurrences: 1

Context: ...rget"]["Transformer"]["posembed_input"][         "pos_embedding"     ]      for i in range(transformer_layers):  ...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `posembed_input`

Occurrences: 1

Context: ...state_dict["optimizer"]["target"]["Transformer"]["posembed_input"][         "pos_embedding"     ]      for i in ra...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `position_embeddings`

Occurrences: 1

Context: ...izer"]["target"]["cls"]     new_state["embeddings.position_embeddings"] = state_dict["optimizer"]["target"]["Transforme...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `prepare_video`

Occurrences: 2

Context: ... 141, 146, 150, 154, 158, 162, 166, 170, 174] def prepare_video():     file = hf_hub_download(         repo_id="h...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 3

Context: ... = VivitConfig()      config.num_labels = 400     repo_id = "huggingface/label-files"     filename = "kinet...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `repo_type`

Occurrences: 2

Context: ...json.load(open(hf_hub_download(repo_id, filename, repo_type="dataset"), "r"))     id2label = {int(k): v for k...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `requests`

Occurrences: 2

Context: ...ons import OrderedDict  import numpy as np import requests import torch from flax.training.checkpoints impor...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `rescale_factor`

Occurrences: 1

Context: ...extractor.do_rescale is True     assert extractor.rescale_factor == 1 / 255      # zero-centering = True in origin...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `restore_checkpoint`

Occurrences: 2

Context: ...mport torch from flax.training.checkpoints import restore_checkpoint from huggingface_hub import hf_hub_download  from...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...o = prepare_video()     inputs = extractor(video, return_tensors="pt")      outputs = model(**inputs)      expecte...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...ice, atol=1e-4), outputs.logits[0, :5]      model.save_pretrained(output_path)     extractor.save_pretrained(output...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `shortest_edge`

Occurrences: 1

Context: ....do_resize is True     assert extractor.size == {"shortest_edge": 256}     assert extractor.do_center_crop is Tru...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 17

Context: ....shape[2])).T   def transform_state_encoder_block(state_dict, i):     state = state_dict["optimizer"]["target"...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `torch`

Occurrences: 5

Context: ...edDict  import numpy as np import requests import torch from flax.training.checkpoints import restore_che...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `transform_attention`

Occurrences: 7

Context: ...ideo = np.load(file)     return list(video)   def transform_attention(current: np.ndarray):     if np.ndim(current) == ...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `transform_attention_bias`

Occurrences: 2

Context: ...ay):     if np.ndim(current) == 2:         return transform_attention_bias(current)      elif np.ndim(current) == 3:        ...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `transform_attention_kernel`

Occurrences: 2

Context: ...)      elif np.ndim(current) == 3:         return transform_attention_kernel(current)      else:         raise Exception(f"Inv...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `transform_attention_output_weight`

Occurrences: 2

Context: ...0], current.shape[1] * current.shape[2])).T   def transform_attention_output_weight(current: np.ndarray):     return np.reshape(curre...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `transform_state`

Occurrences: 2

Context: ...dict["optimizer"]["target"]["Transformer"])   def transform_state(state_dict, classification_head=False):     trans...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `transform_state_encoder_block`

Occurrences: 2

Context: ...0] * current.shape[1], current.shape[2])).T   def transform_state_encoder_block(state_dict, i):     state = state_dict["optimizer...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `transformer_layers`

Occurrences: 2

Context: ...state(state_dict, classification_head=False):     transformer_layers = get_n_layers(state_dict)      new_state = Order...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...from huggingface_hub import hf_hub_download  from transformers import VivitConfig, VivitForVideoClassification, ...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...tForVideoClassification, VivitImageProcessor from transformers.image_utils import PILImageResampling   def download_checkpoi...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

### `video_tfrecord_dataset`

Occurrences: 1

Context: ...earch/scenic/blob/main/scenic/projects/vivit/data/video_tfrecord_dataset.py # dataset specific config: # https://github.co...

[View in documentation](convert_vivit_flax_to_pytorch.py_docs.md)

