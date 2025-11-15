# Keywords: convert_zoedepth_to_hf.py

**File**: `src/transformers/models/zoedepth/convert_zoedepth_to_hf.py`
**Keywords extracted**: 108

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `BeitConfig`

Occurrences: 2

Context: ...d from PIL import Image  from transformers import BeitConfig, ZoeDepthConfig, ZoeDepthForDepthEstimation, ZoeD...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ngface_hub import hf_hub_download from PIL import Image  from transformers import BeitConfig, ZoeDepthCon...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `NielsRogge`

Occurrences: 2

Context: ...lone -b understanding_zoedepth https://github.com/NielsRogge/ZoeDepth !python inference.py """  import argpars...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `Path`

Occurrences: 3

Context: ...rence.py """  import argparse from pathlib import Path  import torch from huggingface_hub import hf_hub_...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... required=False,         help="Path to the output PyTorch model directory.",     )     parser.add_argument(...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `ZoeDepth`

Occurrences: 8

Context: ...s and # limitations under the License. """Convert ZoeDepth checkpoints from the original repository. URL: ht...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `ZoeDepthConfig`

Occurrences: 2

Context: ...mport Image  from transformers import BeitConfig, ZoeDepthConfig, ZoeDepthForDepthEstimation, ZoeDepthImageProcess...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `ZoeDepthForDepthEstimation`

Occurrences: 2

Context: ...m transformers import BeitConfig, ZoeDepthConfig, ZoeDepthForDepthEstimation, ZoeDepthImageProcessor from transformers.utils i...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `ZoeDepthImageProcessor`

Occurrences: 3

Context: ...nfig, ZoeDepthConfig, ZoeDepthForDepthEstimation, ZoeDepthImageProcessor from transformers.utils import logging   logging....

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--model_name",         default="ZoeD_N"...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...lsRogge/ZoeDepth !python inference.py """  import argparse from pathlib import Path  import torch from huggi...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `backbone_config`

Occurrences: 5

Context: ...epth_config(model_name):     image_size = 384     backbone_config = BeitConfig(         image_size=image_size,     ...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `bin_centers_type`

Occurrences: 3

Context: ...   neck_hidden_sizes = [256, 512, 1024, 1024]     bin_centers_type = "softplus" if model_name in ["ZoeD_N", "ZoeD_NK...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `bin_configurations`

Occurrences: 4

Context: ... "normed"     if model_name == "ZoeD_NK":         bin_configurations = [             {"name": "nyu", "n_bins": 64, "mi...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `cats_pixel_values`

Occurrences: 2

Context: ...5dbb81984f01c89e83eec10f8d07efd10743d",     )     cats_pixel_values = torch.load(filepath, map_location="cpu", weight...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `cls_token`

Occurrences: 3

Context: ...ion"         )     if "core.core.pretrained.model.cls_token" in name:         name = name.replace("core.core....

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `conditional_log_binomial`

Occurrences: 3

Context: ...("attractors", "metric_head.attractors")      if "conditional_log_binomial" in name:         name = name.replace("conditiona...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `convert_state_dict`

Occurrences: 2

Context: ....value.bias"] = in_proj_bias[-hidden_size:]   def convert_state_dict(orig_state_dict):     for key in orig_state_dict....

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `convert_zoedepth_checkpoint`

Occurrences: 2

Context: ...rt("RGB")     return image   @torch.no_grad() def convert_zoedepth_checkpoint(model_name, pytorch_dump_folder_path, push_to_hub...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...h}")         Path(pytorch_dump_folder_path).mkdir(exist_ok=True)         model.save_pretrained(pytorch_dump_...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `expected_shape`

Occurrences: 4

Context: ...gs of BEiT     if model_name == "ZoeD_N":         expected_shape = torch.Size([1, 384, 384])         expected_slic...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `expected_slice`

Occurrences: 4

Context: ...xpected_shape = torch.Size([1, 384, 384])         expected_slice = torch.tensor([[1.0328, 1.0604, 1.0747], [1.0816...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `fc_norm`

Occurrences: 1

Context: ...y in state_dict.copy():         if (             "fc_norm" in key             or "relative_position_index" ...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `force_reload`

Occurrences: 1

Context: ...rstanding_zoedepth", model_name, pretrained=True, force_reload=True     )     original_model.eval()     state_di...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `fusion_stage`

Occurrences: 4

Context: ...ame.replace("core.core.scratch.refinenet1", "neck.fusion_stage.layers.3")     if "core.core.scratch.refinenet2" ...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def get_zoedepth_config(model_name): ...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `get_zoedepth_config`

Occurrences: 2

Context: ...nfo() logger = logging.get_logger(__name__)   def get_zoedepth_config(model_name):     image_size = 384     backbone_co...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `hf_hub_download`

Occurrences: 4

Context: ...rt Path  import torch from huggingface_hub import hf_hub_download from PIL import Image  from transformers import B...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 16

Context: ...image_size,         num_hidden_layers=24,         hidden_size=1024,         intermediate_size=4096,         num...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...parse from pathlib import Path  import torch from huggingface_hub import hf_hub_download from PIL import Image  fro...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `image_processor`

Occurrences: 5

Context: ...fy image processor     image = prepare_img()      image_processor = ZoeDepthImageProcessor()     pixel_values = ima...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...ame__)   def get_zoedepth_config(model_name):     image_size = 384     backbone_config = BeitConfig(         i...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `in_proj_bias`

Occurrences: 5

Context: ...der.layers.{i}.self_attn.in_proj_weight")         in_proj_bias = state_dict.pop(f"patch_transformer.transformer_...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `in_proj_weight`

Occurrences: 9

Context: ...entation, this is a single matrix + bias)         in_proj_weight = state_dict.pop(f"patch_transformer.transformer_...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...dden_layers=24,         hidden_size=1024,         intermediate_size=4096,         num_attention_heads=16,         use...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `k_idx`

Occurrences: 1

Context: ... "relative_position_index" in key             or "k_idx" in key             or "K_minus_1" in key        ...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `layernorm_after`

Occurrences: 1

Context: ...ot in name:         name = name.replace("norm2", "layernorm_after")     if "mlp.fc1" in name:         name = name.r...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `layernorm_before`

Occurrences: 1

Context: ...ot in name:         name = name.replace("norm1", "layernorm_before")     if "norm2" in name and "patch_transformer" ...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...el = ZoeDepthForDepthEstimation(config)     model.load_state_dict(state_dict)     model.eval()      # verify image ...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `logging`

Occurrences: 3

Context: ...epthImageProcessor from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `map_location`

Occurrences: 2

Context: ...     original_pixel_values = torch.load(filepath, map_location="cpu", weights_only=True)     assert torch.allclo...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `max_depth`

Occurrences: 3

Context: ...{"name": "nyu", "n_bins": 64, "min_depth": 1e-3, "max_depth": 10.0},             {"name": "kitti", "n_bins": ...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `metric_head`

Occurrences: 11

Context: ...        name = name.replace("patch_transformer", "metric_head.patch_transformer")      if "mlp_classifier.0" in...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `min_depth`

Occurrences: 3

Context: ...ns = [             {"name": "nyu", "n_bins": 64, "min_depth": 1e-3, "max_depth": 10.0},             {"name": ...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `mlp_classifier`

Occurrences: 6

Context: ...ormer", "metric_head.patch_transformer")      if "mlp_classifier.0" in name:         name = name.replace("mlp_clas...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `model_name`

Occurrences: 18

Context: ...ng.get_logger(__name__)   def get_zoedepth_config(model_name):     image_size = 384     backbone_config = Beit...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `model_name_to_repo_id`

Occurrences: 2

Context: ...ch_dump_folder_path)      if push_to_hub:         model_name_to_repo_id = {             "ZoeD_N": "zoedepth-nyu",        ...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `n_bins`

Occurrences: 3

Context: ...n_configurations = [             {"name": "nyu", "n_bins": 64, "min_depth": 1e-3, "max_depth": 10.0},     ...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `neck_hidden_sizes`

Occurrences: 3

Context: ...# beit-large-512 uses [5, 11, 17, 23],     )      neck_hidden_sizes = [256, 512, 1024, 1024]     bin_centers_type = "...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `new_name`

Occurrences: 2

Context: ...state_dict.pop(key)          # rename key         new_name = rename_key(key)         orig_state_dict[new_nam...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...ilepath).convert("RGB")     return image   @torch.no_grad() def convert_zoedepth_checkpoint(model_name, pyt...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...ize=1024,         intermediate_size=4096,         num_attention_heads=16,         use_relative_position_bias=True,     ...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...eitConfig(         image_size=image_size,         num_hidden_layers=24,         hidden_size=1024,         intermediat...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `num_patch_transformer_layers`

Occurrences: 1

Context: ...   bin_configurations=bin_configurations,         num_patch_transformer_layers=4 if model_name == "ZoeD_NK" else None,         p...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `orig_state_dict`

Occurrences: 5

Context: ...proj_bias[-hidden_size:]   def convert_state_dict(orig_state_dict):     for key in orig_state_dict.copy():         ...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `original_model`

Occurrences: 3

Context: ...config(model_name)      # load original model     original_model = torch.hub.load(         "NielsRogge/ZoeDepth:un...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `original_pixel_values`

Occurrences: 2

Context: ...alues.pt",         repo_type="dataset",     )     original_pixel_values = torch.load(filepath, map_location="cpu", weight...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `out_conv`

Occurrences: 2

Context: ... = name.replace("conv2", "convolution2")      if "out_conv" in name:         name = name.replace("out_conv",...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `out_features`

Occurrences: 1

Context: ...rue,         reshape_hidden_states=False,         out_features=["stage6", "stage12", "stage18", "stage24"],  # b...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `output_conv`

Occurrences: 6

Context: ...e depth estimation head     if "core.core.scratch.output_conv.0" in name:         name = name.replace("core.cor...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...    action="store_true",     )      args = parser.parse_args()     convert_zoedepth_checkpoint(args.model_name...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `patch_embed`

Occurrences: 2

Context: ...ncoder.layer")     if "core.core.pretrained.model.patch_embed.proj" in name:         name = name.replace(      ...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `patch_embeddings`

Occurrences: 1

Context: ...ned.model.patch_embed.proj", "backbone.embeddings.patch_embeddings.projection"         )     if "core.core.pretraine...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `patch_transformer`

Occurrences: 13

Context: ...mbeddings.cls_token")     if "norm1" in name and "patch_transformer" not in name:         name = name.replace("norm1"...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `patch_transformer_hidden_size`

Occurrences: 1

Context: ...s=4 if model_name == "ZoeD_NK" else None,         patch_transformer_hidden_size=128 if model_name == "ZoeD_NK" else None,        ...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `patch_transformer_intermediate_size`

Occurrences: 1

Context: ...128 if model_name == "ZoeD_NK" else None,         patch_transformer_intermediate_size=1024 if model_name == "ZoeD_NK" else None,       ...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `patch_transformer_num_attention_heads`

Occurrences: 1

Context: ...024 if model_name == "ZoeD_NK" else None,         patch_transformer_num_attention_heads=4 if model_name == "ZoeD_NK" else None,     )    ...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...th !python inference.py """  import argparse from pathlib import Path  import torch from huggingface_hub im...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `pixel_values`

Occurrences: 4

Context: ...   image_processor = ZoeDepthImageProcessor()     pixel_values = image_processor(image, return_tensors="pt").pix...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `predicted_depth`

Occurrences: 1

Context: ...s_only=True)     depth = model(cats_pixel_values).predicted_depth      # Verify logits     # These were obtained by...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...as   # We will verify our results on an image def prepare_img():     filepath = hf_hub_download(repo_id="shariq...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ..._checkpoint(model_name, pytorch_dump_folder_path, push_to_hub):     """     Copy/paste/tweak model's weights to...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 8

Context: ...rad() def convert_zoedepth_checkpoint(model_name, pytorch_dump_folder_path, push_to_hub):     """     Copy/paste/tweak model...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `q_bias`

Occurrences: 3

Context: ...rained.model.blocks.{i}.attn.qkv.weight")         q_bias = state_dict.pop(f"core.core.pretrained.model.blo...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `read_in_q_k_v`

Occurrences: 2

Context: ...h encoder layer into queries, keys and values def read_in_q_k_v(state_dict, config):     hidden_size = config.bac...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `read_in_q_k_v_metric_head`

Occurrences: 2

Context: ...s", "transformer_encoder")      return name   def read_in_q_k_v_metric_head(state_dict):     hidden_size = 128     for i in r...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `readout_projects`

Occurrences: 4

Context: ...t_postprocess1.0.project", "neck.reassemble_stage.readout_projects.0"         )     if "core.core.pretrained.act_pos...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `reassemble_stage`

Occurrences: 11

Context: ...ore.pretrained.act_postprocess1.0.project", "neck.reassemble_stage.readout_projects.0"         )     if "core.core.p...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `relative_head`

Occurrences: 4

Context: ... name.replace("core.core.scratch.output_conv.0", "relative_head.conv1")      if "core.core.scratch.output_conv.2"...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `relative_position_bias`

Occurrences: 2

Context: ...ion_bias_table",             "attention.attention.relative_position_bias.relative_position_bias_table",         )     if "...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `relative_position_bias_table`

Occurrences: 3

Context: ...ttn.proj", "attention.output.dense")     if "attn.relative_position_bias_table" in name:         name = name.replace(           ...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `relative_position_index`

Occurrences: 4

Context: ...tive_position_bias_table",         )     if "attn.relative_position_index" in name:         name = name.replace(           ...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `remove_ignore_keys`

Occurrences: 2

Context: ...new_name] = val      return orig_state_dict   def remove_ignore_keys(state_dict):     for key in state_dict.copy():   ...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ... None,     )      return config, image_size   def rename_key(name):     # Transformer backbone     if "core.co...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `repo_id`

Occurrences: 6

Context: ...def prepare_img():     filepath = hf_hub_download(repo_id="shariqfarooq/ZoeDepth", filename="examples/perso...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `repo_type`

Occurrences: 3

Context: ...ooq/ZoeDepth", filename="examples/person_1.jpeg", repo_type="space")     image = Image.open(filepath).convert...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `reshape_hidden_states`

Occurrences: 1

Context: ...         use_relative_position_bias=True,         reshape_hidden_states=False,         out_features=["stage6", "stage12",...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `residual_layer`

Occurrences: 1

Context: ...v1", "convolution1")      if "conv2" in name and "residual_layer" in name:         name = name.replace("conv2", "c...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...essor()     pixel_values = image_processor(image, return_tensors="pt").pixel_values     filepath = hf_hub_download...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...p_folder_path).mkdir(exist_ok=True)         model.save_pretrained(pytorch_dump_folder_path)         image_processor...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `seed_bin_regressor`

Occurrences: 3

Context: ...ors", "metric_head.seed_bin_regressors")      if "seed_bin_regressor" in name and "seed_bin_regressors" not in name:  ...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `seed_bin_regressors`

Occurrences: 4

Context: ...("projectors", "metric_head.projectors")      if "seed_bin_regressors" in name:         name = name.replace("seed_bin_r...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `seed_projector`

Occurrences: 3

Context: ...ssor", "metric_head.seed_bin_regressor")      if "seed_projector" in name:         name = name.replace("seed_proje...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `self_attn`

Occurrences: 8

Context: ..."patch_transformer.transformer_encoder.layers.{i}.self_attn.in_proj_weight")         in_proj_bias = state_dic...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def get...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `state_dict`

Occurrences: 30

Context: ...      return name   def read_in_q_k_v_metric_head(state_dict):     hidden_size = 128     for i in range(4):   ...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push_to_hub",         action="store_true",     )      args = parser.parse_args()     conve...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `torch`

Occurrences: 14

Context: ... import argparse from pathlib import Path  import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `transformer_encoder`

Occurrences: 11

Context: ...me.replace("conv2", "metric_head.conv2")      if "transformer_encoder.layers" in name:         name = name.replace("tra...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...mport hf_hub_download from PIL import Image  from transformers import BeitConfig, ZoeDepthConfig, ZoeDepthForDep...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...thForDepthEstimation, ZoeDepthImageProcessor from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `understanding_zoedepth`

Occurrences: 2

Context: ...ined by running the following code: !git clone -b understanding_zoedepth https://github.com/NielsRogge/ZoeDepth !python in...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `use_relative_position_bias`

Occurrences: 1

Context: ...ize=4096,         num_attention_heads=16,         use_relative_position_bias=True,         reshape_hidden_states=False,       ...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `v_bias`

Occurrences: 3

Context: ...pretrained.model.blocks.{i}.attn.q_bias")         v_bias = state_dict.pop(f"core.core.pretrained.model.blo...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `weights_only`

Occurrences: 2

Context: ...values = torch.load(filepath, map_location="cpu", weights_only=True)     assert torch.allclose(pixel_values, ori...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

### `zoedepth_pixel_values`

Occurrences: 2

Context: ...   repo_id="nielsr/test-image",         filename="zoedepth_pixel_values.pt",         repo_type="dataset",     )     origi...

[View in documentation](convert_zoedepth_to_hf.py_docs.md)

