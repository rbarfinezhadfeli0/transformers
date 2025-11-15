# Keywords: convert_hiera_to_hf.py

**File**: `src/transformers/models/hiera/convert_hiera_to_hf.py`
**Keywords extracted**: 122

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `BitImageProcessor`

Occurrences: 2

Context: ...ision import transforms  from transformers import BitImageProcessor, HieraConfig, HieraForImageClassification, HieraF...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `CenterCrop`

Occurrences: 1

Context: ...nterpolationMode.BICUBIC),             transforms.CenterCrop(224),             transforms.ToTensor(),         ...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `EduardoPacheco`

Occurrences: 1

Context: ...b_name = f"{model_name}-in1k"         repo_id = f"EduardoPacheco/{hub_name}"         print(f"Pushing model and pro...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `Hiera`

Occurrences: 3

Context: ...s and # limitations under the License. """Convert Hiera checkpoints from the original repository.  URL: h...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `HieraConfig`

Occurrences: 9

Context: ...orms  from transformers import BitImageProcessor, HieraConfig, HieraForImageClassification, HieraForPreTraining...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `HieraForImageClassification`

Occurrences: 2

Context: ...ansformers import BitImageProcessor, HieraConfig, HieraForImageClassification, HieraForPreTraining, HieraModel from transformer...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `HieraForPreTraining`

Occurrences: 3

Context: ...cessor, HieraConfig, HieraForImageClassification, HieraForPreTraining, HieraModel from transformers.image_utils import ...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `HieraModel`

Occurrences: 2

Context: ...HieraForImageClassification, HieraForPreTraining, HieraModel from transformers.image_utils import IMAGENET_DEF...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `IMAGENET_DEFAULT_MEAN`

Occurrences: 3

Context: ..., HieraModel from transformers.image_utils import IMAGENET_DEFAULT_MEAN, IMAGENET_DEFAULT_STD from transformers.utils imp...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ngface_hub import hf_hub_download from PIL import Image from torchvision import transforms  from transfor...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `InterpolationMode`

Occurrences: 1

Context: ... 224) * 224), interpolation=transforms.functional.InterpolationMode.BICUBIC),             transforms.CenterCrop(224),...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model directory."     )     parser.add_argument( ...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `ToTensor`

Occurrences: 1

Context: ...ransforms.CenterCrop(224),             transforms.ToTensor(),             transforms.Normalize(IMAGENET_DEFA...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...2], depths=[2, 6, 36, 4])     else:         raise ValueError(f"Unrecognized model name: {model_name}")      if...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `add_argument`

Occurrences: 6

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--model-name",         default="hiera-t...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...s://github.com/facebookresearch/hiera """  import argparse import json import math  import requests import t...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `base_model`

Occurrences: 13

Context: ...ight) def create_rename_keys(config: HieraConfig, base_model: bool, mae_model: bool):     rename_keys = []    ...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ..._last_hidden = expected_intermediates[-1]         batch_size, _, _, hidden_dim = expected_last_hidden.shape   ...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `convert_hiera_checkpoint`

Occurrences: 2

Context: ..._labels      return config   @torch.no_grad() def convert_hiera_checkpoint(args):     model_name = args.model_name     base_...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `create_rename_keys`

Occurrences: 2

Context: ...inal name on the left, our name on the right) def create_rename_keys(config: HieraConfig, base_model: bool, mae_model:...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `decoder_block`

Occurrences: 12

Context: ...   (f"decoder_blocks.{i}.norm1.weight", f"decoder.decoder_block.layers.{i}.layernorm_before.weight"),            ...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `decoder_blocks`

Occurrences: 12

Context: ....extend(                 [                     (f"decoder_blocks.{i}.norm1.weight", f"decoder.decoder_block.layers...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `decoder_depth`

Occurrences: 2

Context: ...        ]         )         for i in range(config.decoder_depth):             rename_keys.extend(                ...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `decoder_embed`

Occurrences: 2

Context: ..., "decoder.decoder_pred.bias"),                 ("decoder_embed.weight", "decoder.decoder_embeddings.weight"),   ...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `decoder_embeddings`

Occurrences: 2

Context: ...                ("decoder_embed.weight", "decoder.decoder_embeddings.weight"),                 ("decoder_embed.bias", ...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `decoder_hidden_size`

Occurrences: 1

Context: ...         config.num_query_pool = 2         config.decoder_hidden_size = 512         config.decoder_depth = 8         co...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `decoder_norm`

Occurrences: 4

Context: ....decoder_position_embeddings"),                 ("decoder_norm.weight", "decoder.decoder_norm.weight"),         ...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `decoder_num_heads`

Occurrences: 1

Context: ...2         config.decoder_depth = 8         config.decoder_num_heads = 16         # Table 3b from Hiera: A Hierarchica...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `decoder_pos_embed`

Occurrences: 1

Context: ..._token", "decoder.mask_token"),                 ("decoder_pos_embed", "decoder.decoder_position_embeddings"),        ...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `decoder_position_embeddings`

Occurrences: 1

Context: ...),                 ("decoder_pos_embed", "decoder.decoder_position_embeddings"),                 ("decoder_norm.weight", "decod...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `decoder_pred`

Occurrences: 4

Context: ..., "decoder.decoder_norm.bias"),                 ("decoder_pred.weight", "decoder.decoder_pred.weight"),         ...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `dim_in`

Occurrences: 2

Context: ...0     for stage_idx in range(num_stages):         dim_in = dims[stage_idx]         dim_out = dims[stage_id...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `dim_out`

Occurrences: 2

Context: ...stages):         dim_in = dims[stage_idx]         dim_out = dims[stage_idx + 1]         for layer_idx in ra...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `embed_dim`

Occurrences: 5

Context: ...imensions for input and stages     dims = [config.embed_dim] + [int(config.embed_dim * config.embed_dim_multi...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `embed_dim_multiplier`

Occurrences: 1

Context: ...onfig.embed_dim] + [int(config.embed_dim * config.embed_dim_multiplier**i) for i in range(num_stages)]      global_layer...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `encoder_norm`

Occurrences: 4

Context: ...name_keys.extend(             [                 ("encoder_norm.weight", "encoder_norm.weight"),                 ...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `expected_intermediates`

Occurrences: 2

Context: ...im=-1)      if base_model:         expected_prob, expected_intermediates = original_model(expected_pixel_values, return_in...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `expected_last_hidden`

Occurrences: 5

Context: ..._pixel_values, return_intermediates=True)         expected_last_hidden = expected_intermediates[-1]         batch_size, ...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `expected_loss`

Occurrences: 2

Context: ...dom_masking(expected_pixel_values, noise)         expected_loss, _, _, _ = original_model(expected_pixel_values, ...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `expected_pixel_values`

Occurrences: 7

Context: ...sor(images=input_image, return_tensors="pt")      expected_pixel_values = original_image_preprocessor(input_image).unsque...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `expected_prob`

Occurrences: 3

Context: ...ogits.softmax(dim=-1)      if base_model:         expected_prob, expected_intermediates = original_model(expected...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `folder_path`

Occurrences: 1

Context: ...     parser.add_argument(         "--pytorch-dump-folder_path", default=None, type=str, help="Path to the outpu...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `get_hiera_config`

Occurrences: 2

Context: ...      return id2label, label2id, num_labels   def get_hiera_config(model_name: str, base_model: bool, mae_model: boo...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `get_labels_for_classifier`

Occurrences: 2

Context: ...ts.get(url, stream=True).raw)     return im   def get_labels_for_classifier(model_name: str) -> tuple[dict[int, str], dict[st...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   # here we list all keys to be renamed...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `global_layer_idx`

Occurrences: 16

Context: ...m_multiplier**i) for i in range(num_stages)]      global_layer_idx = 0     for stage_idx in range(num_stages):      ...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...requests import torch from huggingface_hub import hf_hub_download from PIL import Image from torchvision import tra...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `hidden_dim`

Occurrences: 2

Context: ...ected_intermediates[-1]         batch_size, _, _, hidden_dim = expected_last_hidden.shape         expected_las...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `hub_name`

Occurrences: 5

Context: ...ch_dump_folder_path)      if push_to_hub:         hub_name = model_name         if base_model:             h...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...on import math  import requests import torch from huggingface_hub import hf_hub_download from PIL import Image from...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `ignore_keys`

Occurrences: 2

Context: ... def remove_classification_head_(state_dict):     ignore_keys = ["head.projection.weight", "head.projection.bia...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...     image_processor = BitImageProcessor(         image_mean=IMAGENET_DEFAULT_MEAN, image_std=IMAGENET_DEFAULT...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `image_processor`

Occurrences: 5

Context: ...MEAN, IMAGENET_DEFAULT_STD),         ]     )      image_processor = BitImageProcessor(         image_mean=IMAGENET_...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...[         i // s // ms for i, s, ms in zip(config.image_size, config.patch_stride, config.masked_unit_size)   ...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...cessor(         image_mean=IMAGENET_DEFAULT_MEAN, image_std=IMAGENET_DEFAULT_STD, size={"shortest_edge": 256}...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...HieraForPreTraining, HieraModel from transformers.image_utils import IMAGENET_DEFAULT_MEAN, IMAGENET_DEFAULT_ST...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `input_image`

Occurrences: 6

Context: ...  print("Unexpected keys:", unexpected_keys)      input_image = prepare_img()      original_image_preprocessor ...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `json`

Occurrences: 3

Context: ...acebookresearch/hiera """  import argparse import json import math  import requests import torch from hu...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...hidden_dim)         assert torch.allclose(outputs.last_hidden_state, expected_last_hidden, atol=1e-3)         print("...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `layer_idx`

Occurrences: 16

Context: ...        dim_out = dims[stage_idx + 1]         for layer_idx in range(config.depths[stage_idx]):             r...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `layernorm_after`

Occurrences: 4

Context: ...era.encoder.stages.{stage_idx}.layers.{layer_idx}.layernorm_after.weight"))             rename_keys.append((f"block...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `layernorm_before`

Occurrences: 4

Context: ...era.encoder.stages.{stage_idx}.layers.{layer_idx}.layernorm_before.weight"))             rename_keys.append((f"block...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...eval()      missing_keys, unexpected_keys = model.load_state_dict(new_state_dict, strict=False)     print("Missing ...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `logging`

Occurrences: 3

Context: ...AGENET_DEFAULT_STD from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `mae_model`

Occurrences: 14

Context: ...ename_keys(config: HieraConfig, base_model: bool, mae_model: bool):     rename_keys = []     # fmt: off     n...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `manual_seed`

Occurrences: 1

Context: ...windows = math.prod(mask_spatial_shape)     torch.manual_seed(2)     noise = torch.rand(1, num_windows)     out...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `mask_ratio`

Occurrences: 1

Context: ...mer without the Bells-and-Whistles         config.mask_ratio = 0.6     else:         id2label, label2id, num_l...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `mask_spatial_shape`

Occurrences: 2

Context: ...MAE we pass a noise to generate a random mask     mask_spatial_shape = [         i // s // ms for i, s, ms in zip(conf...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `mask_token`

Occurrences: 2

Context: ...rm.bias", "encoder_norm.bias"),                 ("mask_token", "decoder.mask_token"),                 ("decode...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `masked_unit_size`

Occurrences: 1

Context: ...ip(config.image_size, config.patch_stride, config.masked_unit_size)     ]     num_windows = math.prod(mask_spatial_s...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `math`

Occurrences: 2

Context: ...rch/hiera """  import argparse import json import math  import requests import torch from huggingface_hu...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `missing_keys`

Occurrences: 2

Context: ...mageClassification(config)      model.eval()      missing_keys, unexpected_keys = model.load_state_dict(new_stat...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `model_name`

Occurrences: 20

Context: ...aw)     return im   def get_labels_for_classifier(model_name: str) -> tuple[dict[int, str], dict[str, int], in...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `multi_scale_fusion_heads`

Occurrences: 4

Context: ....extend(                 [                     (f"multi_scale_fusion_heads.{i}.weight", f"multiscale_fusion.multi_scale_fusi...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `multiscale_fusion`

Occurrences: 2

Context: ...       (f"multi_scale_fusion_heads.{i}.weight", f"multiscale_fusion.multi_scale_fusion_heads.{i}.weight"),           ...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `new_state_dict`

Occurrences: 3

Context: ...ad_(original_state_dict)      # # Rename keys     new_state_dict = original_state_dict.copy()     rename_keys = cr...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...m_labels = num_labels      return config   @torch.no_grad() def convert_hiera_checkpoint(args):     model_n...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `noise`

Occurrences: 6

Context: ...ues[0, :3, :3, :3]=}")      # If is MAE we pass a noise to generate a random mask     mask_spatial_shape ...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `num_heads`

Occurrences: 3

Context: ...224":         config = HieraConfig(embed_dim=112, num_heads=[2, 4, 8, 16])     elif model_name == "hiera-larg...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `num_labels`

Occurrences: 5

Context: ...abel2id = {v: k for k, v in id2label.items()}     num_labels = len(id2label)      return id2label, label2id, n...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `num_query_pool`

Occurrences: 2

Context: ...    ]             )         for i in range(config.num_query_pool):             rename_keys.extend(                ...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `num_stages`

Occurrences: 3

Context: ...l: bool):     rename_keys = []     # fmt: off     num_stages = len(config.depths)     # embedding dimensions f...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `num_windows`

Occurrences: 2

Context: ....patch_stride, config.masked_unit_size)     ]     num_windows = math.prod(mask_spatial_shape)     torch.manual_...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `original_checkpoint_name`

Occurrences: 2

Context: ...name}" if mae_model else original_model_name      original_checkpoint_name = "mae_in1k_ft_in1k" if not (base_model or mae_mo...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `original_image_preprocessor`

Occurrences: 3

Context: ...ected_keys)      input_image = prepare_img()      original_image_preprocessor = transforms.Compose(         [             trans...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `original_model`

Occurrences: 6

Context: ...ot (base_model or mae_model) else "mae_in1k"      original_model = torch.hub.load(         "facebookresearch/hiera...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `original_model_name`

Occurrences: 5

Context: ..., mae_model)      # Load original hiera model     original_model_name = model_name.replace("-", "_")     original_model...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `original_state_dict`

Occurrences: 3

Context: ...kpoint_name,     )      original_model.eval()     original_state_dict = original_model.state_dict()     # Don't need to...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...to HieraForPreTraining."     )      args = parser.parse_args()     convert_hiera_checkpoint(args) ...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `patch_embed`

Occurrences: 2

Context: ...s     rename_keys.extend(         [             ("patch_embed.proj.weight", "hiera.embeddings.patch_embeddings....

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `patch_embeddings`

Occurrences: 3

Context: ...    ("patch_embed.proj.weight", "hiera.embeddings.patch_embeddings.projection.weight"),             ("patch_embed.pr...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `patch_stride`

Occurrences: 1

Context: ... ms for i, s, ms in zip(config.image_size, config.patch_stride, config.masked_unit_size)     ]     num_windows =...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...ge).unsqueeze(0)     assert torch.allclose(inputs.pixel_values, expected_pixel_values, atol=1e-4)     print("Pix...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `pos_embed`

Occurrences: 1

Context: ....bias")         ]     )      rename_keys.append(("pos_embed", "hiera.embeddings.position_embeddings"))      i...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `position_embeddings`

Occurrences: 1

Context: ...ename_keys.append(("pos_embed", "hiera.embeddings.position_embeddings"))      if base_model:         # layernorm + pool...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `prepare_img`

Occurrences: 3

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 5

Context: ...p_folder_path = args.pytorch_dump_folder_path     push_to_hub = args.push_to_hub     mae_model = args.mae_model...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 6

Context: ...s.model_name     base_model = args.base_model     pytorch_dump_folder_path = args.pytorch_dump_folder_path     push_to_hub =...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `random_masking`

Occurrences: 1

Context: ...mask, _ = model.hiera.embeddings.patch_embeddings.random_masking(expected_pixel_values, noise)         expected_lo...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `remove_classification_head_`

Occurrences: 2

Context: ...     )     # fmt: on     return rename_keys   def remove_classification_head_(state_dict):     ignore_keys = ["head.projection....

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...gnore_keys:         state_dict.pop(k, None)   def rename_key(dct, old, new):     val = dct.pop(old)     dct[ne...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `rename_keys`

Occurrences: 27

Context: ...raConfig, base_model: bool, mae_model: bool):     rename_keys = []     # fmt: off     num_stages = len(config.d...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `repo_id`

Occurrences: 6

Context: ...> tuple[dict[int, str], dict[str, int], int]:     repo_id = "huggingface/label-files"      filename = "imag...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...json.load(open(hf_hub_download(repo_id, filename, repo_type="dataset"), "r"))     id2label = {int(k): v for k...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `requests`

Occurrences: 2

Context: ...  import argparse import json import math  import requests import torch from huggingface_hub import hf_hub_d...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `return_intermediates`

Occurrences: 1

Context: ...rmediates = original_model(expected_pixel_values, return_intermediates=True)         expected_last_hidden = expected_int...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...     inputs = image_processor(images=input_image, return_tensors="pt")      expected_pixel_values = original_image...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...me} to {pytorch_dump_folder_path}")         model.save_pretrained(pytorch_dump_folder_path)         image_processor...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   # here ...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `shortest_edge`

Occurrences: 1

Context: ...AULT_MEAN, image_std=IMAGENET_DEFAULT_STD, size={"shortest_edge": 256}     )     inputs = image_processor(images=...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `stage_idx`

Occurrences: 18

Context: ...ge(num_stages)]      global_layer_idx = 0     for stage_idx in range(num_stages):         dim_in = dims[stage...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `state_dict`

Occurrences: 3

Context: ...urn rename_keys   def remove_classification_head_(state_dict):     ignore_keys = ["head.projection.weight", "h...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `store_true`

Occurrences: 4

Context: ...ument(         "--verify-logits",         action="store_true",         help="Whether or not to verify the logi...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `torch`

Occurrences: 9

Context: ...e import json import math  import requests import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `torchvision`

Occurrences: 1

Context: ...import hf_hub_download from PIL import Image from torchvision import transforms  from transformers import BitIm...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...rt Image from torchvision import transforms  from transformers import BitImageProcessor, HieraConfig, HieraForIm...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...ssification, HieraForPreTraining, HieraModel from transformers.image_utils import IMAGENET_DEFAULT_MEAN, IMAGENET_DEFAULT_ST...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ... IMAGENET_DEFAULT_MEAN, IMAGENET_DEFAULT_STD from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `transforms`

Occurrences: 7

Context: ...oad from PIL import Image from torchvision import transforms  from transformers import BitImageProcessor, Hier...

[View in documentation](convert_hiera_to_hf.py_docs.md)

### `unexpected_keys`

Occurrences: 2

Context: ...tion(config)      model.eval()      missing_keys, unexpected_keys = model.load_state_dict(new_state_dict, strict=Fa...

[View in documentation](convert_hiera_to_hf.py_docs.md)

