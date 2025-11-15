# Keywords: convert_maskformer_original_pytorch_checkpoint_to_pytorch.py

**File**: `src/transformers/models/maskformer/convert_maskformer_original_pytorch_checkpoint_to_pytorch.py`
**Keywords extracted**: 227

---

## Keyword Index

### `ArgumentParser`

Occurrences: 2

Context: ...nder the License. import sys from argparse import ArgumentParser from collections.abc import Iterator from datacla...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `DetectionCheckpointer`

Occurrences: 2

Context: ...transforms as T from detectron2.checkpoint import DetectionCheckpointer from detectron2.config import get_cfg from detect...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...f-8 # Copyright 2022 Meta Platforms, Inc. and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `Image`

Occurrences: 2

Context: ...deeplab import add_deeplab_config from PIL import Image from torch import Tensor, nn  from transformers.m...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `Iterator`

Occurrences: 2

Context: ...import ArgumentParser from collections.abc import Iterator from dataclasses import dataclass from pathlib im...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `MaskFormer`

Occurrences: 5

Context: ... type=Path,         help=(             "A path to MaskFormer's original implementation directory. You can down...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `MaskFormer.mask_former`

Occurrences: 2

Context: ....parent))     # and import what's needed     from MaskFormer.mask_former import add_mask_former_config     from MaskFormer...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `MaskFormer.mask_former.mask_former_model`

Occurrences: 1

Context: ...ask_former import add_mask_former_config     from MaskFormer.mask_former.mask_former_model import MaskFormer as OriginalMaskFormer      if n...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `MaskFormerConfig`

Occurrences: 7

Context: ...odels.maskformer.modeling_maskformer import (     MaskFormerConfig,     MaskFormerForInstanceSegmentation,     MaskF...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `MaskFormerForInstanceSegmentation`

Occurrences: 5

Context: ...ing_maskformer import (     MaskFormerConfig,     MaskFormerForInstanceSegmentation,     MaskFormerForInstanceSegmentationOutput,    ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `MaskFormerForInstanceSegmentationOutput`

Occurrences: 2

Context: ...onfig,     MaskFormerForInstanceSegmentation,     MaskFormerForInstanceSegmentationOutput,     MaskFormerModel,     MaskFormerModelOutput, ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `MaskFormerImageProcessor`

Occurrences: 4

Context: ...s.maskformer.feature_extraction_maskformer import MaskFormerImageProcessor from transformers.models.maskformer.modeling_mask...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `MaskFormerModel`

Occurrences: 4

Context: ...     MaskFormerForInstanceSegmentationOutput,     MaskFormerModel,     MaskFormerModelOutput, ) from transformers.u...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `MaskFormerModelOutput`

Occurrences: 2

Context: ...tanceSegmentationOutput,     MaskFormerModel,     MaskFormerModelOutput, ) from transformers.utils import logging   State...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `MetadataCatalog`

Occurrences: 3

Context: ...config import get_cfg from detectron2.data import MetadataCatalog from detectron2.projects.deeplab import add_deepl...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `OriginalMaskFormer`

Occurrences: 3

Context: ...ask_former.mask_former_model import MaskFormer as OriginalMaskFormer      if not save_directory.exists():         save...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `OriginalMaskFormerCheckpointToOursConverter`

Occurrences: 3

Context: ...y=32,  # 32 is required by swin         )   class OriginalMaskFormerCheckpointToOursConverter:     def __init__(self, original_model: nn.Module...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `OriginalMaskFormerConfigToImageProcessorConverter`

Occurrences: 2

Context: ...abel2id,         )          return config   class OriginalMaskFormerConfigToImageProcessorConverter:     def __call__(self, original_config: object) ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `OriginalMaskFormerConfigToOursConverter`

Occurrences: 2

Context: ...fig_file)     cfg.freeze()     return cfg   class OriginalMaskFormerConfigToOursConverter:     def __call__(self, original_config: object) ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `Path`

Occurrences: 17

Context: ... dataclasses import dataclass from pathlib import Path from pprint import pformat from typing import Any...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...=Path,         help="Path to the folder to output PyTorch models.",     )     parser.add_argument(         ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `StateDict`

Occurrences: 17

Context: ...utput, ) from transformers.utils import logging   StateDict = dict[str, Tensor]  logging.set_verbosity_info()...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `Tensor`

Occurrences: 2

Context: ...ab_config from PIL import Image from torch import Tensor, nn  from transformers.models.maskformer.feature_...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ToTensor`

Occurrences: 1

Context: ...          T.Resize((384, 384)),                 T.ToTensor(),                 T.Normalize(                  ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `TrackedStateDict`

Occurrences: 3

Context: ...ogging.get_logger()  torch.manual_seed(0)   class TrackedStateDict:     def __init__(self, to_track: dict):         ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...:         dataset = "ade"     else:         raise ValueError(f"{parent_name} must be wrong since we didn't fin...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `__call__`

Occurrences: 2

Context: ... OriginalMaskFormerConfigToOursConverter:     def __call__(self, original_config: object) -> MaskFormerConfi...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `__getitem__`

Occurrences: 1

Context: ...ack         self._seen: set[str] = set()      def __getitem__(self, key: str) -> Any:         return self.to_tr...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `__init__`

Occurrences: 2

Context: ....manual_seed(0)   class TrackedStateDict:     def __init__(self, to_track: dict):         """This class "tra...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `__setitem__`

Occurrences: 1

Context: ...> Any:         return self.to_track[key]      def __setitem__(self, key: str, item: Any):         self._seen.ad...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `activation_dropout`

Occurrences: 1

Context: ...       "attention_dropout": 0.0,                 "activation_dropout": 0.0,                 "init_std": 0.02,         ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...kbone) to our implementations."     )      parser.add_argument(         "--checkpoints_dir",         type=Path, ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `add_deeplab_config`

Occurrences: 2

Context: ...taCatalog from detectron2.projects.deeplab import add_deeplab_config from PIL import Image from torch import Tensor, n...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `add_mask_former_config`

Occurrences: 2

Context: ...  cfg = get_cfg()     add_deeplab_config(cfg)     add_mask_former_config(cfg)     cfg.merge_from_file(args.config_file)   ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 1

Context: ... # limitations under the License. import sys from argparse import ArgumentParser from collections.abc import...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ... "dropout": mask_former.DROPOUT,                 "attention_dropout": 0.0,                 "activation_dropout": 0.0,...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `auxiliary_loss`

Occurrences: 1

Context: ...       "scale_embedding": False,                 "auxiliary_loss": False,                 "dilation": False,      ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `backbone_config`

Occurrences: 3

Context: ...eries=mask_former.NUM_OBJECT_QUERIES,             backbone_config={                 "pretrain_img_size": swin.PRETR...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `backbone_type`

Occurrences: 2

Context: ...e_types = ["tiny", "small", "base", "large"]      backbone_type = list(filter(lambda x: x in model_name_raw, back...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `backbone_types`

Occurrences: 2

Context: ...ince we didn't find 'coco' or 'ade' in it ")      backbone_types = ["tiny", "small", "base", "large"]      backbon...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `block_idx`

Occurrences: 35

Context: ...r layer_idx in range(num_layers):             for block_idx in range(config.backbone_config.depths[layer_idx]...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ce_weight`

Occurrences: 1

Context: ... dice_weight=mask_former.DICE_WEIGHT,             ce_weight=1.0,             mask_weight=mask_former.MASK_WEI...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `checkpoint_file`

Occurrences: 6

Context: ...       logger.info("Test passed!")   def get_name(checkpoint_file: Path):     model_name_raw: str = checkpoint_file...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `checkpoints_dir`

Occurrences: 6

Context: ...mask_former      @staticmethod     def using_dirs(checkpoints_dir: Path, config_dir: Path) -> Iterator[tuple[object...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `class`

Occurrences: 6

Context: ...er = logging.get_logger()  torch.manual_seed(0)   class TrackedStateDict:     def __init__(self, to_track...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `class_embed`

Occurrences: 2

Context: ...     renamed_keys = [             (f"{src_prefix}.class_embed.weight", f"{dst_prefix}class_predictor.weight"), ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `class_predictor`

Occurrences: 2

Context: ...f"{src_prefix}.class_embed.weight", f"{dst_prefix}class_predictor.weight"),             (f"{src_prefix}.class_embed...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...port sys from argparse import ArgumentParser from collections.abc import Iterator from dataclasses import dataclass...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `commit_message`

Occurrences: 2

Context: ..._or_name=save_directory / model_name,             commit_message="Add model",             use_temp_dir=True,      ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `config_dir`

Occurrences: 4

Context: ...cmethod     def using_dirs(checkpoints_dir: Path, config_dir: Path) -> Iterator[tuple[object, Path, Path]]:   ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `config_file`

Occurrences: 7

Context: ...ed by maskformer/detectron implementation"""      config_file: str   def setup_cfg(args: Args):     # load conf...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `configs_dir`

Occurrences: 2

Context: ...     ),     )     parser.add_argument(         "--configs_dir",         type=Path,         help=(             "...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `convert`

Occurrences: 3

Context: ...ed_keys, dst_state_dict, src_state_dict)      def convert(self, mask_former: MaskFormerModel) -> MaskFormer...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `convert_instance_segmentation`

Occurrences: 2

Context: ..._state_dict)          return mask_former      def convert_instance_segmentation(         self, mask_former: MaskFormerForInstance...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `d_model`

Occurrences: 1

Context: ...       "decoder_layerdrop": 0.0,                 "d_model": mask_former.HIDDEN_DIM,                 "dropou...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...tions.abc import Iterator from dataclasses import dataclass from pathlib import Path from pprint import pform...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...tParser from collections.abc import Iterator from dataclasses import dataclass from pathlib import Path from pp...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `dataset_catalog`

Occurrences: 4

Context: ...el.MASK_FORMER         swin = model.SWIN          dataset_catalog = MetadataCatalog.get(original_config.DATASETS.TE...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `decoder_attention_heads`

Occurrences: 1

Context: ...m": mask_former.DIM_FEEDFORWARD,                 "decoder_attention_heads": mask_former.NHEADS,                 "encoder_la...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `decoder_config`

Occurrences: 3

Context: ... mask_weight=mask_former.MASK_WEIGHT,             decoder_config={                 "model_type": "detr",          ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 1

Context: ...layers": mask_former.DEC_LAYERS,                 "decoder_ffn_dim": mask_former.DIM_FEEDFORWARD,                 "d...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `decoder_layerdrop`

Occurrences: 1

Context: ...       "encoder_layerdrop": 0.0,                 "decoder_layerdrop": 0.0,                 "d_model": mask_former.HID...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `decoder_layers`

Occurrences: 3

Context: ...   "encoder_attention_heads": 8,                 "decoder_layers": mask_former.DEC_LAYERS,                 "decode...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `detectron2.checkpoint`

Occurrences: 1

Context: ...ort torch import torchvision.transforms as T from detectron2.checkpoint import DetectionCheckpointer from detectron2.conf...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `detectron2.config`

Occurrences: 1

Context: ...ron2.checkpoint import DetectionCheckpointer from detectron2.config import get_cfg from detectron2.data import Metada...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `detectron2.data`

Occurrences: 1

Context: ...ointer from detectron2.config import get_cfg from detectron2.data import MetadataCatalog from detectron2.projects.d...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `detectron2.projects.deeplab`

Occurrences: 1

Context: ... from detectron2.data import MetadataCatalog from detectron2.projects.deeplab import add_deeplab_config from PIL import Image f...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `detectron_conv`

Occurrences: 4

Context: ...t, self.config)          def rename_keys_for_conv(detectron_conv: str, mine_conv: str):             return [      ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `dice_weight`

Occurrences: 1

Context: ... "model_type": "swin",             },             dice_weight=mask_former.DICE_WEIGHT,             ce_weight=1....

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `diff`

Occurrences: 2

Context: ...d(key)         self.to_track[key] = item      def diff(self) -> list[str]:         """This method return...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `drop_path_rate`

Occurrences: 1

Context: ..."window_size": swin.WINDOW_SIZE,                 "drop_path_rate": swin.DROP_PATH_RATE,                 "model_typ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `dst_i`

Occurrences: 3

Context: ...s to know the size in advance)         for src_i, dst_i in zip(range(3, 0, -1), range(0, 3)):            ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `dst_key`

Occurrences: 2

Context: ... src_state_dict: StateDict):         for src_key, dst_key in renamed_keys:             dst_state_dict[dst_k...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `dst_prefix`

Occurrences: 74

Context: ...ct: StateDict, config: MaskFormerConfig):         dst_prefix: str = "pixel_level_module.encoder"         src_p...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `dst_state_dict`

Occurrences: 44

Context: ...op_all(self, renamed_keys: list[tuple[str, str]], dst_state_dict: StateDict, src_state_dict: StateDict):         f...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...  "patch_size": swin.PATCH_SIZE,                 "embed_dim": swin.EMBED_DIM,                 "depths": swin....

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ...        "encoder_ffn_dim": 2048,                 "encoder_attention_heads": 8,                 "decoder_layers": mask_forme...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_attn`

Occurrences: 8

Context: ...t",                     f"{dst_prefix}.layers.{i}.encoder_attn.out_proj.weight",                 )             )...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_attn_layer_norm`

Occurrences: 2

Context: ...yers.{i}.norm2.weight", f"{dst_prefix}.layers.{i}.encoder_attn_layer_norm.weight")             )             rename_keys.ap...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 1

Context: ...            "encoder_layers": 6,                 "encoder_ffn_dim": 2048,                 "encoder_attention_heads"...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_hidden_states`

Occurrences: 1

Context: ...odel_backbone_features.values(), our_model_output.encoder_hidden_states         ):             assert torch.allclose(orig...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_layerdrop`

Occurrences: 1

Context: ...tion_heads": mask_former.NHEADS,                 "encoder_layerdrop": 0.0,                 "decoder_layerdrop": 0.0, ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_layers`

Occurrences: 1

Context: ..."max_position_embeddings": 1024,                 "encoder_layers": 6,                 "encoder_ffn_dim": 2048,    ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `feature_extraction_maskformer`

Occurrences: 1

Context: ...t Tensor, nn  from transformers.models.maskformer.feature_extraction_maskformer import MaskFormerImageProcessor from transformers...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `file`

Occurrences: 3

Context: ...rsion 2.0 (the "License"); # you may not use this file except in compliance with the License. # You may ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...yers.{i}.norm3.weight", f"{dst_prefix}.layers.{i}.final_layer_norm.weight")             )             rename_keys.ap...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `forward_features`

Occurrences: 1

Context: ...l_out = original_model.sem_seg_head.pixel_decoder.forward_features(             original_model_backbone_features    ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fpn_feature_size`

Occurrences: 1

Context: ... MaskFormerConfig = MaskFormerConfig(             fpn_feature_size=model.SEM_SEG_HEAD.CONVS_DIM,             mask_fe...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `from`

Occurrences: 20

Context: ...s and # limitations under the License. import sys from argparse import ArgumentParser from collections.a...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `from_config`

Occurrences: 1

Context: ...)         mask_former_kwargs = OriginalMaskFormer.from_config(original_config)          original_model = Origin...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `get_cfg`

Occurrences: 2

Context: ...tectionCheckpointer from detectron2.config import get_cfg from detectron2.data import MetadataCatalog from ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...r]  logging.set_verbosity_info() logger = logging.get_logger()  torch.manual_seed(0)   class TrackedStateDict:...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `get_name`

Occurrences: 2

Context: ...     )          logger.info("Test passed!")   def get_name(checkpoint_file: Path):     model_name_raw: str =...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `here`

Occurrences: 4

Context: ...x}.fpn.stem"))          # add all the fpn layers (here we need some config parameters to know the size i...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hidden_states_norms`

Occurrences: 2

Context: ...}.weight",                         f"{dst_prefix}.hidden_states_norms.{layer_idx}.weight",                     ),      ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...abels=model.SEM_SEG_HEAD.NUM_CLASSES,             ignore_index=dataset_catalog.ignore_label,             size_di...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ignore_label`

Occurrences: 1

Context: ...CLASSES,             ignore_index=dataset_catalog.ignore_label,             size_divisibility=32,  # 32 is requi...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...     return MaskFormerImageProcessor(             image_mean=(torch.tensor(model.PIXEL_MEAN) / 255).tolist(), ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `image_processor`

Occurrences: 6

Context: ...el, our_model: MaskFormerForInstanceSegmentation, image_processor: MaskFormerImageProcessor):     with torch.no_gra...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...g_size": swin.PRETRAIN_IMG_SIZE,                 "image_size": swin.PRETRAIN_IMG_SIZE,                 "in_cha...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...or(model.PIXEL_MEAN) / 255).tolist(),             image_std=(torch.tensor(model.PIXEL_STD) / 255).tolist(),  ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `img_data`

Occurrences: 2

Context: ...ges.cocodataset.org/val2017/000000039769.jpg"     img_data = requests.get(url, stream=True).raw     im = Ima...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...e_size": swin.PRETRAIN_IMG_SIZE,                 "in_channels": 3,                 "patch_size": swin.PATCH_SIZ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `in_proj_bias`

Occurrences: 6

Context: ...layers.{i}.self_attn.in_proj_weight")             in_proj_bias = src_state_dict.pop(f"{src_prefix}.layers.{i}.se...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `in_proj_bias_cross_attn`

Occurrences: 4

Context: ...s.{i}.multihead_attn.in_proj_weight")             in_proj_bias_cross_attn = src_state_dict.pop(f"{src_prefix}.layers.{i}.mu...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `in_proj_weight`

Occurrences: 6

Context: ...ut projection layer of self-attention             in_proj_weight = src_state_dict.pop(f"{src_prefix}.layers.{i}.se...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `in_proj_weight_cross_attn`

Occurrences: 4

Context: ...t projection layer of cross-attention             in_proj_weight_cross_attn = src_state_dict.pop(f"{src_prefix}.layers.{i}.mu...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `init_std`

Occurrences: 1

Context: ...      "activation_dropout": 0.0,                 "init_std": 0.02,                 "init_xavier_std": 1.0,  ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `init_xavier_std`

Occurrences: 1

Context: ...               "init_std": 0.02,                 "init_xavier_std": 1.0,                 "scale_embedding": False, ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `input_proj`

Occurrences: 2

Context: ...es_embedder.weight"),             (f"{src_prefix}.input_proj.weight", f"{dst_prefix}.input_projection.weight")...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `input_projection`

Occurrences: 2

Context: ...f"{src_prefix}.input_proj.weight", f"{dst_prefix}.input_projection.weight"),             (f"{src_prefix}.input_proj....

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `k_proj`

Occurrences: 4

Context: ...st_state_dict[f"{dst_prefix}.layers.{i}.self_attn.k_proj.weight"] = in_proj_weight[256:512, :]            ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layer_idx`

Occurrences: 47

Context: ... = len(config.backbone_config.depths)         for layer_idx in range(num_layers):             for block_idx i...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ...del.encoder.layers.{layer_idx}.blocks.{block_idx}.layernorm_after.weight",                         ),              ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ...del.encoder.layers.{layer_idx}.blocks.{block_idx}.layernorm_before.weight",                         ),              ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 2

Context: ...       logger.info("🙌 Done")          mask_former.load_state_dict(dst_state_dict)          return mask_former      ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...rmerModelOutput, ) from transformers.utils import logging   StateDict = dict[str, Tensor]  logging.set_verb...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `manual_seed`

Occurrences: 1

Context: ...osity_info() logger = logging.get_logger()  torch.manual_seed(0)   class TrackedStateDict:     def __init__(sel...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mask_embed`

Occurrences: 2

Context: ...            [                     (f"{src_prefix}.mask_embed.layers.{i}.weight", f"{dst_prefix}mask_embedder.{...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mask_embedder`

Occurrences: 2

Context: ...fix}.mask_embed.layers.{i}.weight", f"{dst_prefix}mask_embedder.{i}.0.weight"),                     (f"{src_prefi...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mask_feature_size`

Occurrences: 1

Context: ...re_size=model.SEM_SEG_HEAD.CONVS_DIM,             mask_feature_size=model.SEM_SEG_HEAD.MASK_DIM,             num_labe...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mask_features`

Occurrences: 2

Context: ...     renamed_keys = [             (f"{src_prefix}.mask_features.weight", f"{dst_prefix}.mask_projection.weight"),...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mask_former`

Occurrences: 23

Context: ...ig:         model = original_config.MODEL         mask_former = model.MASK_FORMER         swin = model.SWIN    ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mask_former_for_instance_segmentation`

Occurrences: 7

Context: ...kformer = converter.convert(mask_former)          mask_former_for_instance_segmentation = MaskFormerForInstanceSegmentation(config=config...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mask_former_kwargs`

Occurrences: 2

Context: ... setup_cfg(Args(config_file=config_file))         mask_former_kwargs = OriginalMaskFormer.from_config(original_config)...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mask_former_model`

Occurrences: 1

Context: ...ask_former_config     from MaskFormer.mask_former.mask_former_model import MaskFormer as OriginalMaskFormer      if n...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mask_projection`

Occurrences: 2

Context: ...src_prefix}.mask_features.weight", f"{dst_prefix}.mask_projection.weight"),             (f"{src_prefix}.mask_featur...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mask_weight`

Occurrences: 1

Context: ...CE_WEIGHT,             ce_weight=1.0,             mask_weight=mask_former.MASK_WEIGHT,             decoder_conf...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `maskformer_dir`

Occurrences: 4

Context: ...dels.",     )     parser.add_argument(         "--maskformer_dir",         required=True,         type=Path,      ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...           "model_type": "detr",                 "max_position_embeddings": 1024,                 "encoder_layers": 6,     ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `max_size`

Occurrences: 1

Context: ...      size=model_input.MIN_SIZE_TEST,             max_size=model_input.MAX_SIZE_TEST,             num_labels...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `merge_from_file`

Occurrences: 1

Context: ...nfig(cfg)     add_mask_former_config(cfg)     cfg.merge_from_file(args.config_file)     cfg.freeze()     return cfg...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mine_conv`

Occurrences: 4

Context: ...    def rename_keys_for_conv(detectron_conv: str, mine_conv: str):             return [                 (f"{d...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mlp_len`

Occurrences: 2

Context: ...prefix}class_predictor.bias"),         ]          mlp_len = 3         for i in range(mlp_len):             ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `model_input`

Occurrences: 3

Context: ...or:         model = original_config.MODEL         model_input = original_config.INPUT         dataset_catalog =...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `model_name`

Occurrences: 8

Context: ... x: x in model_name_raw, backbone_types))[0]      model_name = f"maskformer-{backbone}-{backbone_type}-{datase...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `model_name_raw`

Occurrences: 3

Context: ...sed!")   def get_name(checkpoint_file: Path):     model_name_raw: str = checkpoint_file.stem     # model_name_raw ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `model_type`

Occurrences: 2

Context: ...path_rate": swin.DROP_PATH_RATE,                 "model_type": "swin",             },             dice_weight=...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `modeling_maskformer`

Occurrences: 1

Context: ...mageProcessor from transformers.models.maskformer.modeling_maskformer import (     MaskFormerConfig,     MaskFormerForI...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `multihead_attn`

Occurrences: 4

Context: ...  (                     f"{src_prefix}.layers.{i}.multihead_attn.out_proj.weight",                     f"{dst_pref...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...cessor: MaskFormerImageProcessor):     with torch.no_grad():         original_model = original_model.eval()...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `no_object_weight`

Occurrences: 1

Context: ...abels=model.SEM_SEG_HEAD.NUM_CLASSES,             no_object_weight=mask_former.NO_OBJECT_WEIGHT,             num_que...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...          "depths": swin.DEPTHS,                 "num_heads": swin.NUM_HEADS,                 "window_size": ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 2

Context: ...ure_size=model.SEM_SEG_HEAD.MASK_DIM,             num_labels=model.SEM_SEG_HEAD.NUM_CLASSES,             no_ob...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_layers`

Occurrences: 3

Context: ...}.model.embeddings.norm.bias"),         ]         num_layers = len(config.backbone_config.depths)         for ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_queries`

Occurrences: 1

Context: ..._weight=mask_former.NO_OBJECT_WEIGHT,             num_queries=mask_former.NUM_OBJECT_QUERIES,             backb...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `original_config`

Occurrences: 10

Context: ...rmerConfigToOursConverter:     def __call__(self, original_config: object) -> MaskFormerConfig:         model = ori...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `original_model`

Occurrences: 15

Context: ...CheckpointToOursConverter:     def __init__(self, original_model: nn.Module, config: MaskFormerConfig):         se...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `original_model_backbone_features`

Occurrences: 3

Context: ...      )          x = tr(im).unsqueeze(0)          original_model_backbone_features = original_model.backbone(x.clone())          our...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `original_model_feature`

Occurrences: 2

Context: ....clone(), output_hidden_states=True)          for original_model_feature, our_model_feature in zip(             original_m...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `original_model_out`

Occurrences: 2

Context: ...ame"          # let's test the full model         original_model_out = original_model([{"image": x.squeeze(0)}])      ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `original_model_pixel_out`

Occurrences: 2

Context: ...eatures are not the same."             )          original_model_pixel_out = original_model.sem_seg_head.pixel_decoder.forwa...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `original_segmentation`

Occurrences: 2

Context: ...riginal_model([{"image": x.squeeze(0)}])          original_segmentation = original_model_out[0]["sem_seg"]          our_m...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `our_model`

Occurrences: 5

Context: ...eld config, checkpoint   def test(original_model, our_model: MaskFormerForInstanceSegmentation, image_process...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `our_model_feature`

Occurrences: 2

Context: ...states=True)          for original_model_feature, our_model_feature in zip(             original_model_backbone_featu...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `our_model_out`

Occurrences: 2

Context: ...ation = original_model_out[0]["sem_seg"]          our_model_out: MaskFormerForInstanceSegmentationOutput = our_mo...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `our_model_output`

Occurrences: 3

Context: ...res = original_model.backbone(x.clone())          our_model_output: MaskFormerModelOutput = our_model.model(x.clone(...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `our_segmentation`

Occurrences: 2

Context: ...nstanceSegmentationOutput = our_model(x)          our_segmentation = image_processor.post_process_segmentation(our_m...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `out_proj`

Occurrences: 8

Context: ...              f"{src_prefix}.layers.{i}.self_attn.out_proj.weight",                     f"{dst_prefix}.layer...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `output_hidden_states`

Occurrences: 1

Context: ...askFormerModelOutput = our_model.model(x.clone(), output_hidden_states=True)          for original_model_feature, our_mo...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `parent_name`

Occurrences: 4

Context: ...former_panoptic_swin_base_IN21k_384_bs64_554k     parent_name: str = checkpoint_file.parents[0].stem     backbo...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...h/MaskFormer"         ),     )      args = parser.parse_args()      checkpoints_dir: Path = args.checkpoints_d...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `patch_embed`

Occurrences: 4

Context: ... = [             (                 f"{src_prefix}.patch_embed.proj.weight",                 f"{dst_prefix}.mode...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `patch_embeddings`

Occurrences: 2

Context: ...,                 f"{dst_prefix}.model.embeddings.patch_embeddings.projection.weight",             ),             (f...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...               "in_channels": 3,                 "patch_size": swin.PATCH_SIZE,                 "embed_dim": s...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...t Iterator from dataclasses import dataclass from pathlib import Path from pprint import pformat from typin...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pformat`

Occurrences: 4

Context: ...class from pathlib import Path from pprint import pformat from typing import Any  import requests import to...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pixel_decoder`

Occurrences: 2

Context: ....decoder"         src_prefix: str = "sem_seg_head.pixel_decoder"          self.replace_backbone(dst_state_dict, s...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pixel_decoder_last_hidden_state`

Occurrences: 1

Context: ...    original_model_pixel_out[0], our_model_output.pixel_decoder_last_hidden_state, atol=1e-4         ), "The pixel decoder feature ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pixel_level_module`

Occurrences: 2

Context: ...ig: MaskFormerConfig):         dst_prefix: str = "pixel_level_module.encoder"         src_prefix: str = "backbone"    ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pop_all`

Occurrences: 6

Context: ...ginal_model         self.config = config      def pop_all(self, renamed_keys: list[tuple[str, str]], dst_st...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `post_process_segmentation`

Occurrences: 1

Context: ...el(x)          our_segmentation = image_processor.post_process_segmentation(our_model_out, target_size=(384, 384))          a...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pprint`

Occurrences: 1

Context: ...es import dataclass from pathlib import Path from pprint import pformat from typing import Any  import req...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pretrain_img_size`

Occurrences: 1

Context: ...S,             backbone_config={                 "pretrain_img_size": swin.PRETRAIN_IMG_SIZE,                 "image_...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `push_to_hub`

Occurrences: 2

Context: ..._directory / model_name)          image_processor.push_to_hub(             repo_path_or_name=save_directory / m...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 2

Context: ...     ),     )     parser.add_argument(         "--pytorch_dump_folder_path",         required=True,         type=Path,      ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `q_proj`

Occurrences: 4

Context: ...st_state_dict[f"{dst_prefix}.layers.{i}.self_attn.q_proj.weight"] = in_proj_weight[:256, :]             ds...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `queries_embedder`

Occurrences: 1

Context: ..."{src_prefix}.query_embed.weight", f"{dst_prefix}.queries_embedder.weight"),             (f"{src_prefix}.input_proj....

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `query_embed`

Occurrences: 1

Context: ...     renamed_keys = [             (f"{src_prefix}.query_embed.weight", f"{dst_prefix}.queries_embedder.weight")...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `relative_position_bias_table`

Occurrences: 2

Context: ...refix}.layers.{layer_idx}.blocks.{block_idx}.attn.relative_position_bias_table",                             f"{dst_prefix}.mode...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `relative_position_index`

Occurrences: 2

Context: ...refix}.layers.{layer_idx}.blocks.{block_idx}.attn.relative_position_index",                             f"{dst_prefix}.mode...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `rename_keys`

Occurrences: 16

Context: ... name on the left, our name on the right)         rename_keys = []         for i in range(self.config.decoder_c...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `rename_keys_for_conv`

Occurrences: 4

Context: ...e_dict, src_state_dict, self.config)          def rename_keys_for_conv(detectron_conv: str, mine_conv: str):            ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `rename_keys_in_detr_decoder`

Occurrences: 2

Context: ...ed_keys, dst_state_dict, src_state_dict)      def rename_keys_in_detr_decoder(self, dst_state_dict: StateDict, src_state_dict: ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `renamed_keys`

Occurrences: 25

Context: ...      self.config = config      def pop_all(self, renamed_keys: list[tuple[str, str]], dst_state_dict: StateDict...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `replace_backbone`

Occurrences: 2

Context: ...t[dst_key] = src_state_dict.pop(src_key)      def replace_backbone(self, dst_state_dict: StateDict, src_state_dict: ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `replace_detr_decoder`

Occurrences: 2

Context: ....bias"] = in_proj_bias_cross_attn[-256:]      def replace_detr_decoder(self, dst_state_dict: StateDict, src_state_dict: ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `replace_instance_segmentation_module`

Occurrences: 2

Context: ...ed_keys, dst_state_dict, src_state_dict)      def replace_instance_segmentation_module(self, dst_state_dict: StateDict, src_state_dict: ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `replace_pixel_module`

Occurrences: 2

Context: ...ed_keys, dst_state_dict, src_state_dict)      def replace_pixel_module(self, dst_state_dict: StateDict, src_state_dict: ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `replace_q_k_v_in_detr_decoder`

Occurrences: 2

Context: ...           )          return rename_keys      def replace_q_k_v_in_detr_decoder(self, dst_state_dict: StateDict, src_state_dict: ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `replace_transformer_module`

Occurrences: 2

Context: ..._decoder(dst_state_dict, src_state_dict)      def replace_transformer_module(self, dst_state_dict: StateDict, src_state_dict: ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `repo_path_or_name`

Occurrences: 2

Context: ...         image_processor.push_to_hub(             repo_path_or_name=save_directory / model_name,             commit_m...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `requests`

Occurrences: 2

Context: ...int import pformat from typing import Any  import requests import torch import torchvision.transforms as T f...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `save_directory`

Occurrences: 7

Context: ...s_dir     config_dir: Path = args.configs_dir     save_directory: Path = args.pytorch_dump_folder_path     maskfor...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...(f"Saving {model_name}")          image_processor.save_pretrained(save_directory / model_name)         mask_former_...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `scale_embedding`

Occurrences: 1

Context: ...         "init_xavier_std": 1.0,                 "scale_embedding": False,                 "auxiliary_loss": False,...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `self_attn`

Occurrences: 12

Context: ...  (                     f"{src_prefix}.layers.{i}.self_attn.out_proj.weight",                     f"{dst_pref...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 2

Context: ...yers.{i}.norm1.weight", f"{dst_prefix}.layers.{i}.self_attn_layer_norm.weight")             )             rename_keys.ap...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `sem_seg`

Occurrences: 1

Context: ...   original_segmentation = original_model_out[0]["sem_seg"]          our_model_out: MaskFormerForInstanceSe...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `sem_seg_head`

Occurrences: 7

Context: ..._level_module.decoder"         src_prefix: str = "sem_seg_head.pixel_decoder"          self.replace_backbone(dst...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... logging   StateDict = dict[str, Tensor]  logging.set_verbosity_info() logger = logging.get_logger()  torch.manual_see...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `setup_cfg`

Occurrences: 3

Context: ...ron implementation"""      config_file: str   def setup_cfg(args: Args):     # load config from file and comm...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `size_divisibility`

Occurrences: 1

Context: ...e_index=dataset_catalog.ignore_label,             size_divisibility=32,  # 32 is required by swin         )   class O...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `src_att_bias`

Occurrences: 4

Context: ...cks.{block_idx}.attn.qkv.weight"]                 src_att_bias = src_state_dict[f"{src_prefix}.layers.{layer_idx...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `src_att_weight`

Occurrences: 5

Context: ...jection layer of cross-attention                  src_att_weight = src_state_dict[f"{src_prefix}.layers.{layer_idx...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `src_i`

Occurrences: 3

Context: ...rameters to know the size in advance)         for src_i, dst_i in zip(range(3, 0, -1), range(0, 3)):     ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `src_key`

Occurrences: 2

Context: ...tateDict, src_state_dict: StateDict):         for src_key, dst_key in renamed_keys:             dst_state_d...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `src_prefix`

Occurrences: 64

Context: ...refix: str = "pixel_level_module.encoder"         src_prefix: str = "backbone"          renamed_keys = [      ...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `src_state_dict`

Occurrences: 32

Context: ...list[tuple[str, str]], dst_state_dict: StateDict, src_state_dict: StateDict):         for src_key, dst_key in rena...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 4

Context: ...    dst_state_dict = TrackedStateDict(mask_former.state_dict())         src_state_dict = self.original_model.s...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `stuff_classes`

Occurrences: 1

Context: ...        id2label = dict(enumerate(dataset_catalog.stuff_classes))         label2id = {label: idx for idx, label i...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `target_size`

Occurrences: 1

Context: ...rocessor.post_process_segmentation(our_model_out, target_size=(384, 384))          assert torch.allclose(origin...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `to_track`

Occurrences: 8

Context: ...   class TrackedStateDict:     def __init__(self, to_track: dict):         """This class "tracks" a python d...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 11

Context: ...at from typing import Any  import requests import torch import torchvision.transforms as T from detectron...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `torchvision.transforms`

Occurrences: 1

Context: ...g import Any  import requests import torch import torchvision.transforms as T from detectron2.checkpoint import DetectionC...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformer_module`

Occurrences: 4

Context: ...tate_dict: StateDict):         dst_prefix: str = "transformer_module.decoder"         src_prefix: str = "sem_seg_head....

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers.models.maskformer.feature_extraction_maskformer`

Occurrences: 1

Context: ...L import Image from torch import Tensor, nn  from transformers.models.maskformer.feature_extraction_maskformer import MaskFormerImageProcessor from transformers...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers.models.maskformer.modeling_maskformer`

Occurrences: 1

Context: ...n_maskformer import MaskFormerImageProcessor from transformers.models.maskformer.modeling_maskformer import (     MaskFormerConfig,     MaskFormerForI...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...askFormerModel,     MaskFormerModelOutput, ) from transformers.utils import logging   StateDict = dict[str, Tensor]  l...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `typing`

Occurrences: 1

Context: ...thlib import Path from pprint import pformat from typing import Any  import requests import torch import t...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `use_temp_dir`

Occurrences: 2

Context: ...          commit_message="Add model",             use_temp_dir=True,         )         mask_former_for_instance_...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `using_dirs`

Occurrences: 2

Context: ...    return mask_former      @staticmethod     def using_dirs(checkpoints_dir: Path, config_dir: Path) -> Itera...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `v_proj`

Occurrences: 4

Context: ...st_state_dict[f"{dst_prefix}.layers.{i}.self_attn.v_proj.weight"] = in_proj_weight[-256:, :]             d...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `what`

Occurrences: 1

Context: ...pend(str(maskformer_dir.parent))     # and import what's needed     from MaskFormer.mask_former import a...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `window_size`

Occurrences: 1

Context: ...    "num_heads": swin.NUM_HEADS,                 "window_size": swin.WINDOW_SIZE,                 "drop_path_ra...

[View in documentation](convert_maskformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

