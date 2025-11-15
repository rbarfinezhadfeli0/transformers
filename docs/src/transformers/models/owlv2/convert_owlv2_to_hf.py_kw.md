# Keywords: convert_owlv2_to_hf.py

**File**: `src/transformers/models/owlv2/convert_owlv2_to_hf.py`
**Keywords extracted**: 114

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()      # Required parameters     parser.add_argum...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `FLAX`

Occurrences: 1

Context: ...ame of the Owlv2 model you'd like to convert from FLAX to PyTorch.",     )     parser.add_argument(     ...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ngface_hub import hf_hub_download from PIL import Image  from transformers import (     CLIPTokenizer,   ...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `MutableMapping`

Occurrences: 1

Context: ..._key else k          if isinstance(v, collections.MutableMapping):             items.extend(flatten_nested_dict(v,...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ...he Owlv2 model you'd like to convert from FLAX to PyTorch.",     )     parser.add_argument(         "--chec...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...entParser()      # Required parameters     parser.add_argument(         "--model_name",         default="owlv2-b...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...enic/tree/main/scenic/projects/owl_vit"""  import argparse import collections import os  import jax import j...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `box_head`

Occurrences: 6

Context: ...name_keys.append(("obj_box_head/Dense_0/kernel", "box_head.dense0.weight"))     rename_keys.append(("obj_box...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `c_fc`

Occurrences: 4

Context: ...ackbone/clip/visual/transformer/resblocks.{i}/mlp/c_fc/kernel", f"owlv2.vision_model.encoder.layers.{i}....

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `c_proj`

Occurrences: 4

Context: ...ackbone/clip/visual/transformer/resblocks.{i}/mlp/c_proj/kernel", f"owlv2.vision_model.encoder.layers.{i}....

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `checkpoint_path`

Occurrences: 4

Context: ...o_grad() def convert_owlv2_checkpoint(model_name, checkpoint_path, pytorch_dump_folder_path, push_to_hub, verify_lo...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `checkpoints`

Occurrences: 5

Context: ...# limitations under the License. """Convert OWLv2 checkpoints from the original repository.  URL: https://githu...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `class_embedding`

Occurrences: 2

Context: ...der     rename_keys.append(("backbone/clip/visual/class_embedding", "owlv2.vision_model.embeddings.class_embedding"...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `class_head`

Occurrences: 12

Context: ...as", "layer_norm.bias"))     rename_keys.append(("class_head/Dense_0/kernel", "class_head.dense0.weight"))    ...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `collections`

Occurrences: 2

Context: ...cenic/projects/owl_vit"""  import argparse import collections import os  import jax import jax.numpy as jnp imp...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `convert_owlv2_checkpoint`

Occurrences: 2

Context: ....from_numpy(np.array(val))   @torch.no_grad() def convert_owlv2_checkpoint(model_name, checkpoint_path, pytorch_dump_folder_...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `create_rename_keys`

Occurrences: 2

Context: ...inal name on the left, our name on the right) def create_rename_keys(config, model_name):     rename_keys = []      # ...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `expected_boxes`

Occurrences: 7

Context: ...1, -22.2705, -21.8850]]             )             expected_boxes = torch.tensor(                 [[0.0136, 0.0223,...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `expected_logits`

Occurrences: 7

Context: ...f model_name == "owlv2-base-patch16":             expected_logits = torch.tensor(                 [[-10.0043, -9.02...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `expected_objectness_logits`

Occurrences: 7

Context: ....0638, 0.1539, 0.1255]]             )             expected_objectness_logits = torch.tensor(                 [[-5.6589, -7.770...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...bone/clip/text/ln_final/scale", "owlv2.text_model.final_layer_norm.weight"))     rename_keys.append(("backbone/clip/...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `flatten_nested_dict`

Occurrences: 3

Context: ...im=projection_dim,     )      return config   def flatten_nested_dict(params, parent_key="", sep="/"):     items = []  ...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `flax.training`

Occurrences: 1

Context: ...numpy as jnp import numpy as np import torch from flax.training import checkpoints from huggingface_hub import hf...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `flax_params`

Occurrences: 2

Context: ...el_name else variables["optimizer"]["target"]     flax_params = jax.tree_util.tree_map(lambda x: x.astype(jnp.f...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...      val = val.reshape(-1)      dct[new] = torch.from_numpy(np.array(val))   @torch.no_grad() def convert_owl...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...nitialize tokenizer     tokenizer = CLIPTokenizer.from_pretrained("openai/clip-vit-base-patch32", pad_token="!", mo...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def get_owlv2_config(model_name):    ...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `get_owlv2_config`

Occurrences: 2

Context: ...nfo() logger = logging.get_logger(__name__)   def get_owlv2_config(model_name):     if "large" in model_name:       ...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `hf_hub_download`

Occurrences: 4

Context: ...ng import checkpoints from huggingface_hub import hf_hub_download from PIL import Image  from transformers import (...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...atch_size,         image_size=image_size,         hidden_size=vision_hidden_size,         num_hidden_layers=vis...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ... torch from flax.training import checkpoints from huggingface_hub import hf_hub_download from PIL import Image  fro...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...ze, "width": config.vision_config.image_size}     image_processor = Owlv2ImageProcessor(size=size)     # Initialize...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `image_size`

Occurrences: 6

Context: ...odel_name):     if "large" in model_name:         image_size = 1008         patch_size = 14         vision_hid...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...kenizer=tokenizer)      # Verify pixel_values and input_ids     filepath = hf_hub_download(repo_id="nielsr/te...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...m_hidden_layers=vision_num_hidden_layers,         intermediate_size=vision_intermediate_size,         num_attention_h...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `jax.numpy`

Occurrences: 1

Context: ...e import collections import os  import jax import jax.numpy as jnp import numpy as np import torch from flax....

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `k_proj`

Occurrences: 6

Context: ...f"owlv2.vision_model.encoder.layers.{i}.self_attn.k_proj.weight"))         rename_keys.append((f"backbone/...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ...eys.append(("backbone/merged_class_token/scale", "layer_norm.weight"))     rename_keys.append(("backbone/merge...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `ln_final`

Occurrences: 2

Context: ...s"))      rename_keys.append(("backbone/clip/text/ln_final/scale", "owlv2.text_model.final_layer_norm.weight...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `ln_post`

Occurrences: 2

Context: ...))      rename_keys.append(("backbone/clip/visual/ln_post/scale", "owlv2.vision_model.post_layernorm.weight...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `ln_pre`

Occurrences: 2

Context: ..."))     rename_keys.append(("backbone/clip/visual/ln_pre/scale", "owlv2.vision_model.pre_layernorm.weight"...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...config)     missing_keys, unexpected_keys = model.load_state_dict(state_dict, strict=False)     assert missing_keys...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `logging`

Occurrences: 3

Context: ...lv2VisionConfig, ) from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `logit_scale`

Occurrences: 6

Context: ...ogit scale     rename_keys.append(("backbone/clip/logit_scale", "owlv2.logit_scale"))      # projection heads  ...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `logit_shift`

Occurrences: 4

Context: ...ense0.bias"))     rename_keys.append(("class_head/logit_shift/kernel", "class_head.logit_shift.weight"))     re...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `merged_class_token`

Occurrences: 2

Context: ...s and box heads     rename_keys.append(("backbone/merged_class_token/scale", "layer_norm.weight"))     rename_keys.app...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `missing_keys`

Occurrences: 2

Context: ...l     model = Owlv2ForObjectDetection(config)     missing_keys, unexpected_keys = model.load_state_dict(state_di...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `model_max_length`

Occurrences: 1

Context: ...ed("openai/clip-vit-base-patch32", pad_token="!", model_max_length=16)     # Initialize processor     processor = Ow...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `model_name`

Occurrences: 22

Context: ...gging.get_logger(__name__)   def get_owlv2_config(model_name):     if "large" in model_name:         image_siz...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `new_key`

Occurrences: 3

Context: ...ems = []      for k, v in params.items():         new_key = parent_key + sep + k if parent_key else k      ...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...t[new] = torch.from_numpy(np.array(val))   @torch.no_grad() def convert_owlv2_checkpoint(model_name, checkp...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ...termediate_size=vision_intermediate_size,         num_attention_heads=vision_num_attention_heads,     )     text_config...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...,         hidden_size=vision_hidden_size,         num_hidden_layers=vision_num_hidden_layers,         intermediate_si...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...port collections import os  import jax import jax.numpy as jnp import numpy as np import torch from flax....

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `obj_box_head`

Occurrences: 6

Context: ...head.logit_shift.bias"))     rename_keys.append(("obj_box_head/Dense_0/kernel", "box_head.dense0.weight"))     r...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `objectness_head`

Occurrences: 12

Context: ... "v2" in model_name:         rename_keys.append(("objectness_head/Dense_0/kernel", "objectness_head.dense0.weight")...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `objectness_logits`

Occurrences: 4

Context: ...s         pred_boxes = outputs.pred_boxes         objectness_logits = outputs.objectness_logits      if verify_logits...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `original_input_ids`

Occurrences: 2

Context: ...me="owlv2_input_ids.pt", repo_type="dataset")     original_input_ids = torch.load(filepath, weights_only=True).squeeze...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `original_pixel_values`

Occurrences: 2

Context: ...it_pixel_values_960.pt", repo_type="dataset")     original_pixel_values = torch.load(filepath, weights_only=True).permute...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `out_proj`

Occurrences: 6

Context: ...f"owlv2.vision_model.encoder.layers.{i}.self_attn.out_proj.weight"))         rename_keys.append((f"backbone/...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `owl_vit`

Occurrences: 2

Context: .../google-research/scenic/tree/main/scenic/projects/owl_vit"""  import argparse import collections import os ...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...r.from_pretrained("openai/clip-vit-base-patch32", pad_token="!", model_max_length=16)     # Initialize proces...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `parent_key`

Occurrences: 3

Context: ...  return config   def flatten_nested_dict(params, parent_key="", sep="/"):     items = []      for k, v in par...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...mage preprocessor to the hub")      args = parser.parse_args()     convert_owlv2_checkpoint(         args.mode...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `patch_embedding`

Occurrences: 2

Context: ...ual/conv1/kernel", "owlv2.vision_model.embeddings.patch_embedding.weight"))     rename_keys.append(("backbone/clip/...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ... in model_name:         image_size = 1008         patch_size = 14         vision_hidden_size = 1024         vi...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...age_processor, tokenizer=tokenizer)      # Verify pixel_values and input_ids     filepath = hf_hub_download(repo...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `position_embedding`

Occurrences: 3

Context: ...tional_embedding", "owlv2.vision_model.embeddings.position_embedding.weight"))     rename_keys.append(("backbone/clip/...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `positional_embedding`

Occurrences: 2

Context: ..."))     rename_keys.append(("backbone/clip/visual/positional_embedding", "owlv2.vision_model.embeddings.position_embeddi...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `post_layernorm`

Occurrences: 2

Context: ...e/clip/visual/ln_post/scale", "owlv2.vision_model.post_layernorm.weight"))     rename_keys.append(("backbone/clip/...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `pre_layernorm`

Occurrences: 2

Context: ...ne/clip/visual/ln_pre/scale", "owlv2.vision_model.pre_layernorm.weight"))     rename_keys.append(("backbone/clip/...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `pred_boxes`

Occurrences: 4

Context: ...**inputs)         logits = outputs.logits         pred_boxes = outputs.pred_boxes         objectness_logits = ...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `projection_dim`

Occurrences: 4

Context: ...4         vision_num_attention_heads = 16         projection_dim = 768         text_hidden_size = 768         text...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ..._name, checkpoint_path, pytorch_dump_folder_path, push_to_hub, verify_logits):     """     Copy/paste/tweak mod...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 8

Context: ...ert_owlv2_checkpoint(model_name, checkpoint_path, pytorch_dump_folder_path, push_to_hub, verify_logits):     """     Copy/pa...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `q_proj`

Occurrences: 6

Context: ...f"owlv2.vision_model.encoder.layers.{i}.self_attn.q_proj.weight"))         rename_keys.append((f"backbone/...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `rename_and_reshape_key`

Occurrences: 2

Context: ...s"))      # fmt: on      return rename_keys   def rename_and_reshape_key(dct, old, new, config):     val = dct.pop(old)   ...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `rename_keys`

Occurrences: 77

Context: ...) def create_rename_keys(config, model_name):     rename_keys = []      # fmt: off     # CLIP vision encoder   ...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `repo_id`

Occurrences: 3

Context: ...lues and input_ids     filepath = hf_hub_download(repo_id="nielsr/test-image", filename="owlvit_pixel_value...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `repo_type`

Occurrences: 3

Context: ...st-image", filename="owlvit_pixel_values_960.pt", repo_type="dataset")     original_pixel_values = torch.load...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `restore_checkpoint`

Occurrences: 1

Context: ...retrained-checkpoints     variables = checkpoints.restore_checkpoint(checkpoint_path, target=None)     variables = var...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...     inputs = processor(text=texts, images=image, return_tensors="pt")      if "large" not in model_name:         ...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...os.mkdir(pytorch_dump_folder_path)          model.save_pretrained(pytorch_dump_folder_path)         processor.save_...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `self_attn`

Occurrences: 16

Context: .../kernel", f"owlv2.vision_model.encoder.layers.{i}.self_attn.q_proj.weight"))         rename_keys.append((f"ba...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def get...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `state_dict`

Occurrences: 3

Context: ...if x.dtype == jnp.bfloat16 else x, variables)     state_dict = flatten_nested_dict(flax_params)      # Rename ...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `store_false`

Occurrences: 1

Context: ...ument(         "--verify_logits",         action="store_false",         required=False,         help="Path to t...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...     parser.add_argument("--push_to_hub", action="store_true", help="Push model and image preprocessor to the ...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `text_config`

Occurrences: 5

Context: ...ntion_heads=vision_num_attention_heads,     )     text_config = Owlv2TextConfig(         hidden_size=text_hidde...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `text_hidden_size`

Occurrences: 3

Context: ...n_heads = 16         projection_dim = 768         text_hidden_size = 768         text_intermediate_size = 3072      ...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `text_intermediate_size`

Occurrences: 3

Context: ..._dim = 768         text_hidden_size = 768         text_intermediate_size = 3072         text_num_attention_heads = 12     ...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `text_model`

Occurrences: 24

Context: ...bone/clip/text/token_embedding/embedding", "owlv2.text_model.embeddings.token_embedding.weight"))     rename_k...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `text_num_attention_heads`

Occurrences: 3

Context: ...768         text_intermediate_size = 3072         text_num_attention_heads = 12         text_num_hidden_layers = 12     else...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `text_num_hidden_layers`

Occurrences: 3

Context: ...072         text_num_attention_heads = 12         text_num_hidden_layers = 12     else:         image_size = 960         p...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `text_projection`

Occurrences: 2

Context: ...heads     rename_keys.append(("backbone/clip/text/text_projection/kernel", "owlv2.text_projection.weight"))      # ...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...ig = Owlv2Config(         text_config=text_config.to_dict(),         vision_config=vision_config.to_dict(),...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `token_embedding`

Occurrences: 3

Context: ...coder     rename_keys.append(("backbone/clip/text/token_embedding/embedding", "owlv2.text_model.embeddings.token_em...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `torch`

Occurrences: 29

Context: ...import jax.numpy as jnp import numpy as np import torch from flax.training import checkpoints from huggin...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...mport hf_hub_download from PIL import Image  from transformers import (     CLIPTokenizer,     Owlv2Config,     ...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...   Owlv2TextConfig,     Owlv2VisionConfig, ) from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `tree_map`

Occurrences: 1

Context: ...mizer"]["target"]     flax_params = jax.tree_util.tree_map(lambda x: x.astype(jnp.float32) if x.dtype == jnp...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `tree_util`

Occurrences: 1

Context: ...bles["optimizer"]["target"]     flax_params = jax.tree_util.tree_map(lambda x: x.astype(jnp.float32) if x.dty...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `unexpected_keys`

Occurrences: 2

Context: ...Owlv2ForObjectDetection(config)     missing_keys, unexpected_keys = model.load_state_dict(state_dict, strict=False)...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `v_proj`

Occurrences: 6

Context: ...f"owlv2.vision_model.encoder.layers.{i}.self_attn.v_proj.weight"))         rename_keys.append((f"backbone/...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `verify_logits`

Occurrences: 4

Context: ...oint_path, pytorch_dump_folder_path, push_to_hub, verify_logits):     """     Copy/paste/tweak model's weights to...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `vision_config`

Occurrences: 7

Context: ...eads = 8         text_num_hidden_layers = 12      vision_config = Owlv2VisionConfig(         patch_size=patch_siz...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `vision_hidden_size`

Occurrences: 3

Context: ...image_size = 1008         patch_size = 14         vision_hidden_size = 1024         vision_intermediate_size = 4096   ...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `vision_intermediate_size`

Occurrences: 3

Context: ...ze = 14         vision_hidden_size = 1024         vision_intermediate_size = 4096         vision_num_hidden_layers = 24     ...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `vision_model`

Occurrences: 27

Context: ...d(("backbone/clip/visual/class_embedding", "owlv2.vision_model.embeddings.class_embedding"))     rename_keys.app...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `vision_num_attention_heads`

Occurrences: 3

Context: ...096         vision_num_hidden_layers = 24         vision_num_attention_heads = 16         projection_dim = 768         text_hi...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `vision_num_hidden_layers`

Occurrences: 3

Context: ...4         vision_intermediate_size = 4096         vision_num_hidden_layers = 24         vision_num_attention_heads = 16     ...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `visual_projection`

Occurrences: 1

Context: ... strict=False)     assert missing_keys == ["owlv2.visual_projection.weight"]     assert unexpected_keys == []     mod...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

### `weights_only`

Occurrences: 2

Context: ...     original_pixel_values = torch.load(filepath, weights_only=True).permute(0, 3, 1, 2)      filepath = hf_hub_...

[View in documentation](convert_owlv2_to_hf.py_docs.md)

