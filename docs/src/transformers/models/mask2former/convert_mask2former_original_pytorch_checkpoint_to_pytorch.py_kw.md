# Keywords: convert_mask2former_original_pytorch_checkpoint_to_pytorch.py

**File**: `src/transformers/models/mask2former/convert_mask2former_original_pytorch_checkpoint_to_pytorch.py`
**Keywords extracted**: 226

---

## Keyword Index

### `ArgumentParser`

Occurrences: 2

Context: ...ense. import json import sys from argparse import ArgumentParser from collections.abc import Iterator from datacla...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `DetectionCheckpointer`

Occurrences: 2

Context: ...transforms as T from detectron2.checkpoint import DetectionCheckpointer from detectron2.config import get_cfg from detect...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...f-8 # Copyright 2022 Meta Platforms, Inc. and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ngface_hub import hf_hub_download from PIL import Image from torch import Tensor, nn  from transformers i...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `Iterator`

Occurrences: 2

Context: ...import ArgumentParser from collections.abc import Iterator from dataclasses import dataclass from pathlib im...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `Mask2Former.mask2former.config`

Occurrences: 1

Context: ...and model from original source code repo     from Mask2Former.mask2former.config import add_maskformer2_config     from Mask2Forme...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `Mask2Former.mask2former.maskformer_model`

Occurrences: 1

Context: ...mer.config import add_maskformer2_config     from Mask2Former.mask2former.maskformer_model import MaskFormer as OriginalMask2Former      for...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `MaskFormer`

Occurrences: 1

Context: ...m Mask2Former.mask2former.maskformer_model import MaskFormer as OriginalMask2Former      for config_file, chec...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `OriginalMask2FormerCheckpointToOursConverter`

Occurrences: 3

Context: ...          size_divisibility=32,         )   class OriginalMask2FormerCheckpointToOursConverter:     def __init__(self, original_model: nn.Module...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `OriginalMask2FormerConfigToImageProcessorConverter`

Occurrences: 2

Context: ...N_STRIDE,         )         return config   class OriginalMask2FormerConfigToImageProcessorConverter:     def __call__(self, original_config: object) ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `OriginalMask2FormerConfigToOursConverter`

Occurrences: 2

Context: ...fig_file)     cfg.freeze()     return cfg   class OriginalMask2FormerConfigToOursConverter:     def __call__(self, original_config: object) ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `Path`

Occurrences: 14

Context: ... dataclasses import dataclass from pathlib import Path from pprint import pformat from typing import Any...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `StateDict`

Occurrences: 19

Context: ...utput, ) from transformers.utils import logging   StateDict = dict[str, Tensor]  logging.set_verbosity_info()...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `SwinConfig`

Occurrences: 4

Context: ...k2FormerImageProcessor,     Mask2FormerModel,     SwinConfig, ) from transformers.models.mask2former.modeling_...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `Tensor`

Occurrences: 2

Context: ..._download from PIL import Image from torch import Tensor, nn  from transformers import (     Mask2FormerCo...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ToTensor`

Occurrences: 1

Context: ...= T.Compose(             [T.Resize((384, 384)), T.ToTensor()],         )         y = (tr_complete(im) * 255....

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `TrackedStateDict`

Occurrences: 3

Context: ...ogging.get_logger()  torch.manual_seed(0)   class TrackedStateDict:     def __init__(self, to_track: dict):         ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...4"]             )         else:             raise ValueError(f"embed dim {model.SWIN.EMBED_DIM} not supported ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `__call__`

Occurrences: 2

Context: ...OriginalMask2FormerConfigToOursConverter:     def __call__(self, original_config: object) -> Mask2FormerConf...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `__getitem__`

Occurrences: 1

Context: ...ack         self._seen: set[str] = set()      def __getitem__(self, key: str) -> Any:         return self.to_tr...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `__init__`

Occurrences: 2

Context: ....manual_seed(0)   class TrackedStateDict:     def __init__(self, to_track: dict):         """This class "tra...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `__setitem__`

Occurrences: 1

Context: ...> Any:         return self.to_track[key]      def __setitem__(self, key: str, item: Any):         self._seen.ad...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...kbone) to our implementations."     )      parser.add_argument(         "--checkpoints_dir",         type=Path, ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `add_deeplab_config`

Occurrences: 2

Context: ...t get_cfg from detectron2.projects.deeplab import add_deeplab_config from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `add_maskformer2_config`

Occurrences: 2

Context: ...  cfg = get_cfg()     add_deeplab_config(cfg)     add_maskformer2_config(cfg)     cfg.merge_from_file(args.config_file)   ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 1

Context: ...ns under the License. import json import sys from argparse import ArgumentParser from collections.abc import...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...model.SWIN.DROP_PATH_RATE         backbone_config.attention_probs_dropout_prob = model.SWIN.ATTN_DROP_RATE         backbone_conf...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `attention_weights`

Occurrences: 2

Context: ...       rename_keys_for_weight_bias(f"{src_prefix}.attention_weights", f"{dst_prefix}.attention_weights")             ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `backbone_config`

Occurrences: 12

Context: ...       if model.SWIN.EMBED_DIM == 96:             backbone_config = SwinConfig.from_pretrained(                 "mi...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `backbone_type`

Occurrences: 2

Context: ...iny", "small", "base_IN21k", "base", "large"]     backbone_type = list(filter(lambda x: x in model_name_raw, back...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `backbone_types`

Occurrences: 2

Context: ...   " in it "         )      backbone = "swin"     backbone_types = ["tiny", "small", "base_IN21k", "base", "large"...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `block_idx`

Occurrences: 70

Context: ...r layer_idx in range(num_layers):             for block_idx in range(config.backbone_config.depths[layer_idx]...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `checkpoint_file`

Occurrences: 7

Context: ... logger.info("Test passed!")   def get_model_name(checkpoint_file: Path):     # model_name_raw is something like ma...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `checkpoints_dir`

Occurrences: 6

Context: ...mask2former      @staticmethod     def using_dirs(checkpoints_dir: Path, config_dir: Path) -> Iterator[tuple[object...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `class`

Occurrences: 9

Context: ...er = logging.get_logger()  torch.manual_seed(0)   class TrackedStateDict:     def __init__(self, to_track...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `class_embed`

Occurrences: 2

Context: ...     renamed_keys = [             (f"{src_prefix}.class_embed.weight", f"{dst_prefix}class_predictor.weight"), ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `class_predictor`

Occurrences: 2

Context: ...f"{src_prefix}.class_embed.weight", f"{dst_prefix}class_predictor.weight"),             (f"{src_prefix}.class_embed...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `class_queries_logits`

Occurrences: 1

Context: ...s_logits         our_class_logits = our_model_out.class_queries_logits          assert original_mask_logits.shape == our...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `class_weight`

Occurrences: 1

Context: ...t=model.MASK_FORMER.NO_OBJECT_WEIGHT,             class_weight=model.MASK_FORMER.CLASS_WEIGHT,             mask_...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...port sys from argparse import ArgumentParser from collections.abc import Iterator from dataclasses import dataclass...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `common_stride`

Occurrences: 1

Context: ...model.MASK_FORMER.ENFORCE_INPUT_PROJ,             common_stride=model.SEM_SEG_HEAD.COMMON_STRIDE,         )      ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `config_dir`

Occurrences: 4

Context: ...cmethod     def using_dirs(checkpoints_dir: Path, config_dir: Path) -> Iterator[tuple[object, Path, Path]]:   ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `config_file`

Occurrences: 7

Context: ...d by mask2former/detectron implementation"""      config_file: str   def setup_cfg(args: Args):     # load conf...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `config_file_name`

Occurrences: 2

Context: ...nfig file corresponding to checkpoint             config_file_name = f"{checkpoint.parents[0].stem}.yaml"           ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `configs_dir`

Occurrences: 2

Context: ...     ),     )     parser.add_argument(         "--configs_dir",         type=Path,         help=(             "...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `convert`

Occurrences: 3

Context: ...ed_keys, dst_state_dict, src_state_dict)      def convert(self, mask2former: Mask2FormerModel) -> Mask2Form...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `convert_universal_segmentation`

Occurrences: 2

Context: ...t(state_dict)         return mask2former      def convert_universal_segmentation(         self, mask2former: Mask2FormerForUnivers...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `cross_attn`

Occurrences: 4

Context: ...t",                     f"{dst_prefix}.layers.{i}.cross_attn.in_proj_weight",                 )             ) ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `cross_attn_layer_norm`

Occurrences: 2

Context: ...t",                     f"{dst_prefix}.layers.{i}.cross_attn_layer_norm.weight",                 )             )         ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...tions.abc import Iterator from dataclasses import dataclass from pathlib import Path from pprint import pform...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...tParser from collections.abc import Iterator from dataclasses import dataclass from pathlib import Path from pp...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `dataset_name`

Occurrences: 10

Context: ...     # find associated config file              # dataset_name e.g 'coco'             dataset_name = checkpoint....

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `decoder_layers`

Occurrences: 3

Context: ...        encoder_feedforward_dim=1024,             decoder_layers=model.MASK_FORMER.DEC_LAYERS,             num_att...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `decoder_norm`

Occurrences: 2

Context: ...nd(             [                 (f"{src_prefix}.decoder_norm.weight", f"{dst_prefix}.layernorm.weight"),      ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `detectron2.checkpoint`

Occurrences: 1

Context: ...ort torch import torchvision.transforms as T from detectron2.checkpoint import DetectionCheckpointer from detectron2.conf...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `detectron2.config`

Occurrences: 1

Context: ...ron2.checkpoint import DetectionCheckpointer from detectron2.config import get_cfg from detectron2.projects.deeplab i...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `detectron2.projects.deeplab`

Occurrences: 1

Context: ...ointer from detectron2.config import get_cfg from detectron2.projects.deeplab import add_deeplab_config from huggingface_hub im...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `dice_weight`

Occurrences: 1

Context: ...weight=model.MASK_FORMER.MASK_WEIGHT,             dice_weight=model.MASK_FORMER.DICE_WEIGHT,             train_...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `diff`

Occurrences: 2

Context: ...d(key)         self.to_track[key] = item      def diff(self) -> list[str]:         """This method return...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `dim_feedforward`

Occurrences: 1

Context: ...   dropout=model.MASK_FORMER.DROPOUT,             dim_feedforward=model.MASK_FORMER.DIM_FEEDFORWARD,             pr...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `drop_path_rate`

Occurrences: 1

Context: ...ot supported for Swin!")          backbone_config.drop_path_rate = model.SWIN.DROP_PATH_RATE         backbone_conf...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `dst_key`

Occurrences: 2

Context: ... src_state_dict: StateDict):         for src_key, dst_key in renamed_keys:             dst_state_dict[dst_k...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `dst_prefix`

Occurrences: 119

Context: ...ateDict, config: Mask2FormerConfig     ):         dst_prefix: str = "pixel_level_module.encoder"         src_p...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `dst_state_dict`

Occurrences: 48

Context: ...op_all(self, renamed_keys: list[tuple[str, str]], dst_state_dict: StateDict, src_state_dict: StateDict):         f...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...    backbone_config = SwinConfig(                 embed_dim=128,                 window_size=12,             ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_feedforward_dim`

Occurrences: 1

Context: ....SEM_SEG_HEAD.TRANSFORMER_ENC_LAYERS,             encoder_feedforward_dim=1024,             decoder_layers=model.MASK_FORME...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_hidden_states`

Occurrences: 1

Context: ...odel_backbone_features.values(), our_model_output.encoder_hidden_states         ):             assert torch.allclose(orig...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_keys`

Occurrences: 7

Context: ...er(src_prefix: str, dst_prefix: str):             encoder_keys = []             encoder_keys.extend(rename_keys_...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_layers`

Occurrences: 2

Context: ...den_dim=model.MASK_FORMER.HIDDEN_DIM,             encoder_layers=model.SEM_SEG_HEAD.TRANSFORMER_ENC_LAYERS,       ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `enforce_input_proj`

Occurrences: 1

Context: ... pre_norm=model.MASK_FORMER.PRE_NORM,             enforce_input_proj=model.MASK_FORMER.ENFORCE_INPUT_PROJ,            ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `feature_size`

Occurrences: 1

Context: ...label,             label2id=label2id,             feature_size=model.SEM_SEG_HEAD.CONVS_DIM,             mask_fe...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `feature_strides`

Occurrences: 1

Context: ...s=model.MASK_FORMER.DEEP_SUPERVISION,             feature_strides=[4, 8, 16, 32],             backbone_config=backb...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `file`

Occurrences: 4

Context: ...rsion 2.0 (the "License"); # you may not use this file except in compliance with the License. # You may ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `final_layer_norm`

Occurrences: 3

Context: ...weight_bias(f"{src_prefix}.norm2", f"{dst_prefix}.final_layer_norm"))             encoder_keys.extend(rename_keys_fo...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `forward_features`

Occurrences: 1

Context: ...tures = original_model.sem_seg_head.pixel_decoder.forward_features(             original_model_backbone_features    ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `from`

Occurrences: 20

Context: ...tations under the License. import json import sys from argparse import ArgumentParser from collections.a...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `from_config`

Occurrences: 1

Context: ...         mask2former_kwargs = OriginalMask2Former.from_config(original_config)         original_model = Origina...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...M == 96:             backbone_config = SwinConfig.from_pretrained(                 "microsoft/swin-tiny-patch4-wind...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `get_cfg`

Occurrences: 2

Context: ...tectionCheckpointer from detectron2.config import get_cfg from detectron2.projects.deeplab import add_deepl...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...r]  logging.set_verbosity_info() logger = logging.get_logger()  torch.manual_seed(0)   class TrackedStateDict:...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `get_model_name`

Occurrences: 2

Context: ...     )          logger.info("Test passed!")   def get_model_name(checkpoint_file: Path):     # model_name_raw is s...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `here`

Occurrences: 1

Context: ...l implementation directory. You can download from here:"             " https://github.com/facebookresear...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...rt add_deeplab_config from huggingface_hub import hf_hub_download from PIL import Image from torch import Tensor, n...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hidden_dim`

Occurrences: 1

Context: ...ure_size=model.SEM_SEG_HEAD.MASK_DIM,             hidden_dim=model.MASK_FORMER.HIDDEN_DIM,             encoder...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hidden_states_norms`

Occurrences: 4

Context: ...}.weight",                         f"{dst_prefix}.hidden_states_norms.{layer_idx}.weight",                     ),      ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `high_tolerance_models`

Occurrences: 2

Context: ...r_segmentation)          tolerance = 3e-1         high_tolerance_models = [             "mask2former-swin-base-IN21k-coco...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...2.projects.deeplab import add_deeplab_config from huggingface_hub import hf_hub_download from PIL import Image from...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...abels=model.SEM_SEG_HEAD.NUM_CLASSES,             ignore_index=model.SEM_SEG_HEAD.IGNORE_VALUE,             size...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ignore_value`

Occurrences: 1

Context: ...ask2FormerConfig = Mask2FormerConfig(             ignore_value=model.SEM_SEG_HEAD.IGNORE_VALUE,             num_...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...    return Mask2FormerImageProcessor(             image_mean=(torch.tensor(model.PIXEL_MEAN) / 255).tolist(), ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `image_processor`

Occurrences: 6

Context: ...r_model: Mask2FormerForUniversalSegmentation,     image_processor: Mask2FormerImageProcessor,     tolerance: float,...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...or(model.PIXEL_MEAN) / 255).tolist(),             image_std=(torch.tensor(model.PIXEL_STD) / 255).tolist(),  ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `img_data`

Occurrences: 2

Context: ...ges.cocodataset.org/val2017/000000039769.jpg"     img_data = requests.get(url, stream=True).raw     im = Ima...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `importance_sample_ratio`

Occurrences: 1

Context: ...o=model.MASK_FORMER.OVERSAMPLE_RATIO,             importance_sample_ratio=model.MASK_FORMER.IMPORTANCE_SAMPLE_RATIO,       ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `in_proj_bias`

Occurrences: 7

Context: ...sformer_cross_attention_layers.{i}.multihead_attn.in_proj_bias",                     f"{dst_prefix}.layers.{i}.c...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `in_proj_weight`

Occurrences: 7

Context: ...sformer_cross_attention_layers.{i}.multihead_attn.in_proj_weight",                     f"{dst_prefix}.layers.{i}.c...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `init_std`

Occurrences: 1

Context: ....MASK_FORMER.IMPORTANCE_SAMPLE_RATIO,             init_std=0.02,             init_xavier_std=1.0,           ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `init_xavier_std`

Occurrences: 1

Context: ...PLE_RATIO,             init_std=0.02,             init_xavier_std=1.0,             use_auxiliary_loss=model.MASK_FO...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `input_proj`

Occurrences: 2

Context: ...        [                         (f"{src_prefix}.input_proj.{i}.{j}.weight", f"{dst_prefix}.input_projections...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `input_projections`

Occurrences: 2

Context: ...refix}.input_proj.{i}.{j}.weight", f"{dst_prefix}.input_projections.{i}.{j}.weight"),                         (f"{src...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `json`

Occurrences: 10

Context: ...sions and # limitations under the License. import json import sys from argparse import ArgumentParser fr...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...      dst_state_dict[f"{dst_prefix}.{i}.self_attn.k_proj.weight"] = in_proj_weight[256:512, :]            ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layer_idx`

Occurrences: 97

Context: ... = len(config.backbone_config.depths)         for layer_idx in range(num_layers):             for block_idx i...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layernorm_after`

Occurrences: 4

Context: ...del.encoder.layers.{layer_idx}.blocks.{block_idx}.layernorm_after.weight",                         ),              ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layernorm_before`

Occurrences: 4

Context: ...del.encoder.layers.{layer_idx}.blocks.{block_idx}.layernorm_before.weight",                         ),              ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `level_embed`

Occurrences: 4

Context: ... renamed_keys.extend([(f"{src_prefix}.transformer.level_embed", f"{dst_prefix}.level_embed")])          # layer...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 2

Context: ...y in dst_state_dict.to_track}         mask2former.load_state_dict(state_dict)         return mask2former      def c...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...rmerModelOutput, ) from transformers.utils import logging   StateDict = dict[str, Tensor]  logging.set_verb...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `logits`

Occurrences: 3

Context: ...riginal Mask2Former code to return mask and class logits         original_class_logits, original_mask_logi...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `manual_seed`

Occurrences: 1

Context: ...osity_info() logger = logging.get_logger()  torch.manual_seed(0)   class TrackedStateDict:     def __init__(sel...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mask_embed`

Occurrences: 2

Context: ...         (                         f"{src_prefix}.mask_embed.layers.{i}.weight",                         f"{ds...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mask_embedder`

Occurrences: 2

Context: ...                    f"{dst_prefix}.mask_predictor.mask_embedder.{i}.0.weight",                     ),            ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mask_feature_size`

Occurrences: 1

Context: ...re_size=model.SEM_SEG_HEAD.CONVS_DIM,             mask_feature_size=model.SEM_SEG_HEAD.MASK_DIM,             hidden_d...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mask_features`

Occurrences: 3

Context: ...nd(             [                 (f"{src_prefix}.mask_features.weight", f"{dst_prefix}.mask_projection.weight"),...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mask_predictor`

Occurrences: 2

Context: ...}.weight",                         f"{dst_prefix}.mask_predictor.mask_embedder.{i}.0.weight",                     ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mask_projection`

Occurrences: 2

Context: ...src_prefix}.mask_features.weight", f"{dst_prefix}.mask_projection.weight"),                 (f"{src_prefix}.mask_fe...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mask_weight`

Occurrences: 1

Context: ...eight=model.MASK_FORMER.CLASS_WEIGHT,             mask_weight=model.MASK_FORMER.MASK_WEIGHT,             dice_w...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `maskformer_model`

Occurrences: 1

Context: ...skformer2_config     from Mask2Former.mask2former.maskformer_model import MaskFormer as OriginalMask2Former      for...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `masks_queries_logits`

Occurrences: 1

Context: ....clone())         our_mask_logits = our_model_out.masks_queries_logits         our_class_logits = our_model_out.class_qu...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `max_size`

Occurrences: 1

Context: ...      size=model_input.MIN_SIZE_TEST,             max_size=model_input.MAX_SIZE_TEST,             num_labels...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `merge_from_file`

Occurrences: 1

Context: ...nfig(cfg)     add_maskformer2_config(cfg)     cfg.merge_from_file(args.config_file)     cfg.freeze()     return cfg...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mlp_len`

Occurrences: 2

Context: ...ayernorm.bias"),             ]         )          mlp_len = 3         for i in range(mlp_len):             ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `model_input`

Occurrences: 3

Context: ...or:         model = original_config.MODEL         model_input = original_config.INPUT          return Mask2Form...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `model_name`

Occurrences: 8

Context: ...e_raw, backbone_types))[0].replace("_", "-")      model_name = f"mask2former-{backbone}-{backbone_type}-{datas...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `model_name_raw`

Occurrences: 3

Context: ... def get_model_name(checkpoint_file: Path):     # model_name_raw is something like maskformer2_swin_small_bs16_50e...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `multi_scale_features`

Occurrences: 2

Context: ...   # Test pixel decoder         mask_features, _, multi_scale_features = original_model.sem_seg_head.pixel_decoder.forwa...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `multihead_attn`

Occurrences: 4

Context: ...rc_prefix}.transformer_cross_attention_layers.{i}.multihead_attn.in_proj_weight",                     f"{dst_prefi...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...rocessor,     tolerance: float, ):     with torch.no_grad():         original_model = original_model.eval()...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `no_object_weight`

Occurrences: 1

Context: ...model.MASK_FORMER.NUM_OBJECT_QUERIES,             no_object_weight=model.MASK_FORMER.NO_OBJECT_WEIGHT,             c...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ..._layers=model.MASK_FORMER.DEC_LAYERS,             num_attention_heads=model.MASK_FORMER.NHEADS,             dropout=mod...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...            depths=(2, 2, 18, 2),                 num_heads=(4, 8, 16, 32),                 out_features=["st...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 2

Context: ...alue=model.SEM_SEG_HEAD.IGNORE_VALUE,             num_labels=model.SEM_SEG_HEAD.NUM_CLASSES,             num_q...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_layers`

Occurrences: 3

Context: ...}.model.embeddings.norm.bias"),         ]         num_layers = len(config.backbone_config.depths)         for ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_queries`

Occurrences: 1

Context: ...abels=model.SEM_SEG_HEAD.NUM_CLASSES,             num_queries=model.MASK_FORMER.NUM_OBJECT_QUERIES,            ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `original`

Occurrences: 5

Context: ... * 255.0).to(torch.int).float()          # modify original Mask2Former code to return mask and class logits ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `original_class_logits`

Occurrences: 3

Context: ...rmer code to return mask and class logits         original_class_logits, original_mask_logits = original_model([{"image":...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `original_config`

Occurrences: 8

Context: ...rmerConfigToOursConverter:     def __call__(self, original_config: object) -> Mask2FormerConfig:         model = or...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `original_mask_logits`

Occurrences: 3

Context: ...k and class logits         original_class_logits, original_mask_logits = original_model([{"image": y.clone().squeeze(0)}...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `original_model`

Occurrences: 15

Context: ...CheckpointToOursConverter:     def __init__(self, original_model: nn.Module, config: Mask2FormerConfig):         s...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `original_model_backbone_features`

Occurrences: 3

Context: ...im, return_tensors="pt")["pixel_values"]          original_model_backbone_features = original_model.backbone(x.clone())         our_...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `original_model_feature`

Occurrences: 4

Context: ...states=True)          # Test backbone         for original_model_feature, our_model_feature in zip(             original_m...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `our_class_logits`

Occurrences: 3

Context: ...gits = our_model_out.masks_queries_logits         our_class_logits = our_model_out.class_queries_logits          ass...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `our_mask_logits`

Occurrences: 3

Context: ...SegmentationOutput = our_model(x.clone())         our_mask_logits = our_model_out.masks_queries_logits         our_...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `our_model`

Occurrences: 5

Context: ...g, checkpoint   def test(     original_model,     our_model: Mask2FormerForUniversalSegmentation,     image_p...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `our_model_feature`

Occurrences: 4

Context: ...Test backbone         for original_model_feature, our_model_feature in zip(             original_model_backbone_featu...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `our_model_out`

Occurrences: 3

Context: ...model([{"image": y.clone().squeeze(0)}])          our_model_out: Mask2FormerForUniversalSegmentationOutput = our_...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `our_model_output`

Occurrences: 3

Context: ...ures = original_model.backbone(x.clone())         our_model_output: Mask2FormerModelOutput = our_model.model(x.clone...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `out_features`

Occurrences: 3

Context: ...        "microsoft/swin-tiny-patch4-window7-224", out_features=["stage1", "stage2", "stage3", "stage4"]         ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `out_proj`

Occurrences: 8

Context: ...}.transformer_self_attention_layers.{i}.self_attn.out_proj.weight",                     f"{dst_prefix}.layer...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `output_hidden_states`

Occurrences: 1

Context: ...sk2FormerModelOutput = our_model.model(x.clone(), output_hidden_states=True)          # Test backbone         for origin...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `output_proj`

Occurrences: 2

Context: ...       rename_keys_for_weight_bias(f"{src_prefix}.output_proj", f"{dst_prefix}.output_proj")             )     ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `oversample_ratio`

Occurrences: 1

Context: ...s=model.MASK_FORMER.TRAIN_NUM_POINTS,             oversample_ratio=model.MASK_FORMER.OVERSAMPLE_RATIO,             i...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: .../Mask2Former"         ),     )      args = parser.parse_args()      checkpoints_dir: Path = args.checkpoints_d...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `patch_embed`

Occurrences: 8

Context: ... = [             (                 f"{src_prefix}.patch_embed.proj.weight",                 f"{dst_prefix}.mode...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `patch_embeddings`

Occurrences: 4

Context: ...,                 f"{dst_prefix}.model.embeddings.patch_embeddings.projection.weight",             ),             (f...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...t Iterator from dataclasses import dataclass from pathlib import Path from pprint import pformat from typin...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pformat`

Occurrences: 4

Context: ...class from pathlib import Path from pprint import pformat from typing import Any  import requests import to...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pixel_decoder`

Occurrences: 2

Context: ....decoder"         src_prefix: str = "sem_seg_head.pixel_decoder"          self.replace_swin_backbone(dst_state_di...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pixel_decoder_hidden_states`

Occurrences: 1

Context: ...           multi_scale_features, our_model_output.pixel_decoder_hidden_states         ):             assert torch.allclose(orig...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pixel_level_module`

Occurrences: 3

Context: ...sk2FormerConfig     ):         dst_prefix: str = "pixel_level_module.encoder"         src_prefix: str = "backbone"    ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ... image_processor(images=im, return_tensors="pt")["pixel_values"]          original_model_backbone_features = ori...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pop_all`

Occurrences: 7

Context: ...ginal_model         self.config = config      def pop_all(self, renamed_keys: list[tuple[str, str]], dst_st...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pprint`

Occurrences: 1

Context: ...es import dataclass from pathlib import Path from pprint import pformat from typing import Any  import req...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pre_norm`

Occurrences: 1

Context: ...rd=model.MASK_FORMER.DIM_FEEDFORWARD,             pre_norm=model.MASK_FORMER.PRE_NORM,             enforce_i...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `push_to_hub`

Occurrences: 2

Context: ...{model_name} to hub...")          image_processor.push_to_hub(model_name)         mask2former_for_segmentation....

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...      dst_state_dict[f"{dst_prefix}.{i}.self_attn.q_proj.weight"] = in_proj_weight[:256, :]             ds...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `queries_embedder`

Occurrences: 1

Context: ..."{src_prefix}.query_embed.weight", f"{dst_prefix}.queries_embedder.weight"),             (f"{src_prefix}.query_feat....

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `queries_features`

Occurrences: 1

Context: ...f"{src_prefix}.query_feat.weight", f"{dst_prefix}.queries_features.weight"),             (f"{src_prefix}.level_embed...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `query_embed`

Occurrences: 1

Context: ...     renamed_keys = [             (f"{src_prefix}.query_embed.weight", f"{dst_prefix}.queries_embedder.weight")...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `query_feat`

Occurrences: 1

Context: ...es_embedder.weight"),             (f"{src_prefix}.query_feat.weight", f"{dst_prefix}.queries_features.weight")...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `relative_position_bias_table`

Occurrences: 4

Context: ...refix}.layers.{layer_idx}.blocks.{block_idx}.attn.relative_position_bias_table",                             f"{dst_prefix}.mode...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `relative_position_index`

Occurrences: 4

Context: ...refix}.layers.{layer_idx}.blocks.{block_idx}.attn.relative_position_index",                             f"{dst_prefix}.mode...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `rename_keys`

Occurrences: 18

Context: ...c_prefix: str = "sem_seg_head.predictor"          rename_keys = []         for i in range(self.config.decoder_l...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `rename_keys_for_encoder_layer`

Occurrences: 2

Context: ...)              return self_attn_keys          def rename_keys_for_encoder_layer(src_prefix: str, dst_prefix: str):             en...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `rename_keys_for_self_attn`

Occurrences: 2

Context: ...f"{dst_prefix}.bias"),             ]          def rename_keys_for_self_attn(src_prefix: str, dst_prefix: str):             se...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `rename_keys_for_weight_bias`

Occurrences: 9

Context: ...e_dict, src_state_dict, self.config)          def rename_keys_for_weight_bias(src_prefix: str, dst_prefix: str):             re...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `rename_keys_in_masked_attention_decoder`

Occurrences: 2

Context: ...rc_state_dict)      # Transformer Decoder     def rename_keys_in_masked_attention_decoder(self, dst_state_dict: StateDict, src_state_dict: ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `renamed_keys`

Occurrences: 36

Context: ...      self.config = config      def pop_all(self, renamed_keys: list[tuple[str, str]], dst_state_dict: StateDict...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `replace_keys_qkv_transformer_decoder`

Occurrences: 2

Context: ...ed_keys, dst_state_dict, src_state_dict)      def replace_keys_qkv_transformer_decoder(self, dst_state_dict: StateDict, src_state_dict: ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `replace_masked_attention_decoder`

Occurrences: 2

Context: ...           )          return rename_keys      def replace_masked_attention_decoder(self, dst_state_dict: StateDict, src_state_dict: ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `replace_maskformer_swin_backbone`

Occurrences: 1

Context: ...t[dst_key] = src_state_dict.pop(src_key)      def replace_maskformer_swin_backbone(         self, dst_state_dict: StateDict, src_sta...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `replace_pixel_module`

Occurrences: 2

Context: ...ate_dict)      # Backbone + Pixel Decoder     def replace_pixel_module(self, dst_state_dict: StateDict, src_state_dict: ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `replace_swin_backbone`

Occurrences: 2

Context: ...ed_keys, dst_state_dict, src_state_dict)      def replace_swin_backbone(self, dst_state_dict: StateDict, src_state_dict: ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `replace_transformer_module`

Occurrences: 2

Context: ...attn.v_proj.bias"] = in_proj_bias[-256:]      def replace_transformer_module(self, dst_state_dict: StateDict, src_state_dict: ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `replace_universal_segmentation_module`

Occurrences: 2

Context: ..._decoder(dst_state_dict, src_state_dict)      def replace_universal_segmentation_module(self, dst_state_dict: StateDict, src_state_dict: ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...g:         model = original_config.MODEL          repo_id = "huggingface/label-files"         if model.SEM_...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...json.load(open(hf_hub_download(repo_id, filename, repo_type="dataset"), "r"))         id2label = {int(k): v f...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `requests`

Occurrences: 2

Context: ...int import pformat from typing import Any  import requests import torch import torchvision.transforms as T f...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...pare_img()         x = image_processor(images=im, return_tensors="pt")["pixel_values"]          original_model_bac...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `sampling_offsets`

Occurrences: 2

Context: ...       rename_keys_for_weight_bias(f"{src_prefix}.sampling_offsets", f"{dst_prefix}.sampling_offsets")             )...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `segmentation_task`

Occurrences: 2

Context: ...task type e.g 'instance-segmentation'             segmentation_task = checkpoint.parents[1].stem              # confi...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `segmentation_task_name`

Occurrences: 4

Context: ...noptic-segmentation`, `semantic-segmentation`     segmentation_task_name: str = checkpoint_file.parents[1].stem     if seg...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `segmentation_task_type`

Occurrences: 1

Context: ...aw: str = checkpoint_file.parents[0].stem      # `segmentation_task_type` must be one of the following: `instance-segmenta...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `self_attn`

Occurrences: 14

Context: ...s.extend(rename_keys_for_self_attn(f"{src_prefix}.self_attn", f"{dst_prefix}.self_attn"))              return...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `self_attn_keys`

Occurrences: 6

Context: ...tn(src_prefix: str, dst_prefix: str):             self_attn_keys = []             self_attn_keys.extend(          ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 3

Context: ...weight_bias(f"{src_prefix}.norm1", f"{dst_prefix}.self_attn_layer_norm")             )             encoder_keys.extend(r...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `sem_seg_head`

Occurrences: 7

Context: ..._level_module.decoder"         src_prefix: str = "sem_seg_head.pixel_decoder"          self.replace_swin_backbon...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... logging   StateDict = dict[str, Tensor]  logging.set_verbosity_info() logger = logging.get_logger()  torch.manual_see...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `setup_cfg`

Occurrences: 3

Context: ...ron implementation"""      config_file: str   def setup_cfg(args: Args):     # load config from file and comm...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `size_divisibility`

Occurrences: 1

Context: ...ndex=model.SEM_SEG_HEAD.IGNORE_VALUE,             size_divisibility=32,         )   class OriginalMask2FormerCheckpoi...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `src_att_bias`

Occurrences: 8

Context: ...cks.{block_idx}.attn.qkv.weight"]                 src_att_bias = src_state_dict[f"{src_prefix}.layers.{layer_idx...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `src_att_weight`

Occurrences: 10

Context: ...jection layer of cross-attention                  src_att_weight = src_state_dict[f"{src_prefix}.layers.{layer_idx...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `src_key`

Occurrences: 2

Context: ...tateDict, src_state_dict: StateDict):         for src_key, dst_key in renamed_keys:             dst_state_d...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `src_prefix`

Occurrences: 111

Context: ...refix: str = "pixel_level_module.encoder"         src_prefix: str = "backbone"          renamed_keys = [      ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `src_state_dict`

Occurrences: 36

Context: ...list[tuple[str, str]], dst_state_dict: StateDict, src_state_dict: StateDict):         for src_key, dst_key in rena...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 8

Context: ...    dst_state_dict = TrackedStateDict(mask2former.state_dict())         src_state_dict = self.original_model.s...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `to_track`

Occurrences: 10

Context: ...   class TrackedStateDict:     def __init__(self, to_track: dict):         """This class "tracks" a python d...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 11

Context: ...at from typing import Any  import requests import torch import torchvision.transforms as T from detectron...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `torchvision.transforms`

Occurrences: 1

Context: ...g import Any  import requests import torch import torchvision.transforms as T from detectron2.checkpoint import DetectionC...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `tr_complete`

Occurrences: 2

Context: ...   )          # Let's test the full model         tr_complete = T.Compose(             [T.Resize((384, 384)), T...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `train_num_points`

Occurrences: 1

Context: ...weight=model.MASK_FORMER.DICE_WEIGHT,             train_num_points=model.MASK_FORMER.TRAIN_NUM_POINTS,             o...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformer_cross_attention_layers`

Occurrences: 6

Context: ...             (                     f"{src_prefix}.transformer_cross_attention_layers.{i}.multihead_attn.in_proj_weight",              ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformer_ffn_layers`

Occurrences: 6

Context: ...name_keys.append(                 (f"{src_prefix}.transformer_ffn_layers.{i}.linear1.weight", f"{dst_prefix}.layers.{i}.fc...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformer_module`

Occurrences: 4

Context: ...tate_dict: StateDict):         dst_prefix: str = "transformer_module.decoder"         src_prefix: str = "sem_seg_head....

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformer_self_attention_layers`

Occurrences: 6

Context: ...             (                     f"{src_prefix}.transformer_self_attention_layers.{i}.self_attn.out_proj.weight",                  ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...L import Image from torch import Tensor, nn  from transformers import (     Mask2FormerConfig,     Mask2FormerFo...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers.models.mask2former.modeling_mask2former`

Occurrences: 1

Context: ...sor,     Mask2FormerModel,     SwinConfig, ) from transformers.models.mask2former.modeling_mask2former import (     Mask2FormerForUniversalSegmentationO...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...ntationOutput,     Mask2FormerModelOutput, ) from transformers.utils import logging   StateDict = dict[str, Tensor]  l...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `typing`

Occurrences: 1

Context: ...thlib import Path from pprint import pformat from typing import Any  import requests import torch import t...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `use_auxiliary_loss`

Occurrences: 1

Context: ....02,             init_xavier_std=1.0,             use_auxiliary_loss=model.MASK_FORMER.DEEP_SUPERVISION,             f...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `using_dirs`

Occurrences: 2

Context: ...    return mask2former      @staticmethod     def using_dirs(checkpoints_dir: Path, config_dir: Path) -> Itera...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...      dst_state_dict[f"{dst_prefix}.{i}.self_attn.v_proj.weight"] = in_proj_weight[-256:, :]             d...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `value_proj`

Occurrences: 2

Context: ...extend(rename_keys_for_weight_bias(f"{src_prefix}.value_proj", f"{dst_prefix}.value_proj"))              retur...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `window_size`

Occurrences: 1

Context: ...g(                 embed_dim=128,                 window_size=12,                 depths=(2, 2, 18, 2),        ...

[View in documentation](convert_mask2former_original_pytorch_checkpoint_to_pytorch.py_docs.md)

