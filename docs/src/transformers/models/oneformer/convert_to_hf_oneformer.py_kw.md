# Keywords: convert_to_hf_oneformer.py

**File**: `src/transformers/models/oneformer/convert_to_hf_oneformer.py`
**Keywords extracted**: 305

---

## Keyword Index

### `ArgumentParser`

Occurrences: 2

Context: ...mer"""  import os import sys from argparse import ArgumentParser from collections.abc import Iterator from datacla...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `CLIPTokenizer`

Occurrences: 3

Context: ...pt ImportError:     pass from transformers import CLIPTokenizer, DinatConfig, SwinConfig from transformers.models...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `DetectionCheckpointer`

Occurrences: 2

Context: ..., nn   try:     from detectron2.checkpoint import DetectionCheckpointer     from detectron2.config import get_cfg     fro...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `DinatConfig`

Occurrences: 2

Context: ...     pass from transformers import CLIPTokenizer, DinatConfig, SwinConfig from transformers.models.oneformer.im...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 SHI Labs and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `Image`

Occurrences: 3

Context: ...mport torchvision.transforms as T from PIL import Image from torch import Tensor, nn   try:     from dete...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...projects.deeplab import add_deeplab_config except ImportError:     pass from transformers import CLIPTokenizer,...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `Iterator`

Occurrences: 2

Context: ...import ArgumentParser from collections.abc import Iterator from dataclasses import dataclass from pathlib im...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `MetadataCatalog`

Occurrences: 3

Context: ...ig import get_cfg     from detectron2.data import MetadataCatalog     from detectron2.projects.deeplab import add_d...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `OneFormer`

Occurrences: 7

Context: ... and # limitations under the License.  """Convert OneFormer checkpoints from the original repository. URL: ht...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `OneFormer.oneformer`

Occurrences: 2

Context: ....parent))     # and import what's needed     from OneFormer.oneformer import add_common_config, add_dinat_config, add_o...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `OneFormer.oneformer.oneformer_model`

Occurrences: 1

Context: ...g, add_oneformer_config, add_swin_config     from OneFormer.oneformer.oneformer_model import OneFormer as OriginalOneFormer      if not...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `OneFormerConfig`

Occurrences: 8

Context: ....models.oneformer.modeling_oneformer import (     OneFormerConfig,     OneFormerForUniversalSegmentation,     OneFo...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `OneFormerForUniversalSegmentation`

Occurrences: 3

Context: ...eling_oneformer import (     OneFormerConfig,     OneFormerForUniversalSegmentation,     OneFormerForUniversalSegmentationOutput,    ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `OneFormerForUniversalSegmentationOutput`

Occurrences: 3

Context: ...onfig,     OneFormerForUniversalSegmentation,     OneFormerForUniversalSegmentationOutput,     OneFormerModel,     OneFormerModelOutput, ) ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `OneFormerImageProcessor`

Occurrences: 2

Context: ...odels.oneformer.image_processing_oneformer import OneFormerImageProcessor from transformers.models.oneformer.modeling_onefo...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `OneFormerModel`

Occurrences: 4

Context: ...     OneFormerForUniversalSegmentationOutput,     OneFormerModel,     OneFormerModelOutput, ) from transformers.mo...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `OneFormerModelOutput`

Occurrences: 2

Context: ...versalSegmentationOutput,     OneFormerModel,     OneFormerModelOutput, ) from transformers.models.oneformer.processing_...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `OneFormerProcessor`

Occurrences: 4

Context: ...mers.models.oneformer.processing_oneformer import OneFormerProcessor from transformers.utils import logging   StateDic...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `OriginalOneFormer`

Occurrences: 3

Context: ...mer.oneformer.oneformer_model import OneFormer as OriginalOneFormer      if not save_directory.exists():         save...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `OriginalOneFormerCheckpointToOursConverter`

Occurrences: 3

Context: ...ginal_config.INPUT.MAX_SEQ_LEN,         )   class OriginalOneFormerCheckpointToOursConverter:     def __init__(self, original_model: nn.Module...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `OriginalOneFormerConfigToOursConverter`

Occurrences: 2

Context: ...fig_file)     cfg.freeze()     return cfg   class OriginalOneFormerConfigToOursConverter:     def __call__(self, original_config: object, ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `OriginalOneFormerConfigToProcessorConverter`

Occurrences: 2

Context: ...abel2id,         )          return config   class OriginalOneFormerConfigToProcessorConverter:     def __call__(self, original_config: object, ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `Path`

Occurrences: 17

Context: ... dataclasses import dataclass from pathlib import Path from pprint import pformat from typing import Any...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...=Path,         help="Path to the folder to output PyTorch models.",     )     parser.add_argument(         ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `StateDict`

Occurrences: 19

Context: ...rocessor from transformers.utils import logging   StateDict = dict[str, Tensor]  logging.set_verbosity_info()...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `SwinConfig`

Occurrences: 3

Context: ...m transformers import CLIPTokenizer, DinatConfig, SwinConfig from transformers.models.oneformer.image_processi...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `Tensor`

Occurrences: 2

Context: ...orms as T from PIL import Image from torch import Tensor, nn   try:     from detectron2.checkpoint import ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `ToTensor`

Occurrences: 2

Context: ...          T.Resize((640, 640)),                 T.ToTensor(),                 T.Normalize(                  ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `TrackedStateDict`

Occurrences: 2

Context: ...ogging.get_logger()  torch.manual_seed(0)   class TrackedStateDict:     def __init__(self, to_track: dict):         ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...        )             else:                 raise ValueError(f"embed dim {model.SWIN.EMBED_DIM} not supported ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `__call__`

Occurrences: 2

Context: ...s OriginalOneFormerConfigToOursConverter:     def __call__(self, original_config: object, is_swin: bool) -> ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `__getitem__`

Occurrences: 1

Context: ...ack         self._seen: set[str] = set()      def __getitem__(self, key: str) -> Any:         return self.to_tr...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `__init__`

Occurrences: 2

Context: ....manual_seed(0)   class TrackedStateDict:     def __init__(self, to_track: dict):         """This class "tra...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `__setitem__`

Occurrences: 1

Context: ...> Any:         return self.to_track[key]      def __setitem__(self, key: str, item: Any):         self._seen.ad...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `_preprocess_text`

Occurrences: 2

Context: ...eFormerProcessor,     model_repo: str, ):     def _preprocess_text(text_list=None, max_length=77):         if text_l...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...   " implementation."         )     )      parser.add_argument(         "--checkpoints_dir",         type=Path, ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `add_common_config`

Occurrences: 2

Context: ...  cfg = get_cfg()     add_deeplab_config(cfg)     add_common_config(cfg)     add_oneformer_config(cfg)     add_swin_c...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `add_deeplab_config`

Occurrences: 2

Context: ...talog     from detectron2.projects.deeplab import add_deeplab_config except ImportError:     pass from transformers im...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `add_dinat_config`

Occurrences: 2

Context: ...neformer_config(cfg)     add_swin_config(cfg)     add_dinat_config(cfg)     cfg.merge_from_file(args.config_file)   ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `add_oneformer_config`

Occurrences: 2

Context: ...eeplab_config(cfg)     add_common_config(cfg)     add_oneformer_config(cfg)     add_swin_config(cfg)     add_dinat_confi...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `add_swin_config`

Occurrences: 2

Context: ...mon_config(cfg)     add_oneformer_config(cfg)     add_swin_config(cfg)     add_dinat_config(cfg)     cfg.merge_from...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...et_size,             mode="bilinear",             align_corners=False,         )     # remove the null class `[.....

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `argparse`

Occurrences: 1

Context: .../SHI-Labs/OneFormer"""  import os import sys from argparse import ArgumentParser from collections.abc import...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ue)          attention_masks, input_ids = tokens["attention_mask"], tokens["input_ids"]          token_inputs = []...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `attention_masks`

Occurrences: 2

Context: ... max_length=max_length, truncation=True)          attention_masks, input_ids = tokens["attention_mask"], tokens["in...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `attention_weights`

Occurrences: 2

Context: ...       rename_keys_for_weight_bias(f"{src_prefix}.attention_weights", f"{dst_prefix}.attention_weights")             ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `attn_keys`

Occurrences: 9

Context: ...tn(src_prefix: str, dst_prefix: str):             attn_keys = [                 (f"{src_prefix}.in_proj_bias"...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `attn_mask`

Occurrences: 2

Context: ...nput_ids"]          token_inputs = []         for attn_mask, input_id in zip(attention_masks, input_ids):    ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `backbone_config`

Occurrences: 9

Context: ...   if model.SWIN.EMBED_DIM == 96:                 backbone_config = SwinConfig.from_pretrained(                    ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `backbone_type`

Occurrences: 2

Context: ...   )      backbone_types = ["tiny", "large"]      backbone_type = list(filter(lambda x: x in model_name_raw, back...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `backbone_types`

Occurrences: 2

Context: ...r 'ade20k' or 'cityscapes' in it "         )      backbone_types = ["tiny", "large"]      backbone_type = list(fil...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `block_idx`

Occurrences: 58

Context: ...r layer_idx in range(num_layers):             for block_idx in range(config.backbone_config.depths[layer_idx]...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `c_fc`

Occurrences: 1

Context: ...nd(rename_keys_for_weight_bias(f"{src_prefix}.mlp.c_fc", f"{dst_prefix}.mlp.fc1"))             resblock_...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `c_proj`

Occurrences: 1

Context: ...nd(rename_keys_for_weight_bias(f"{src_prefix}.mlp.c_proj", f"{dst_prefix}.mlp.fc2"))             resblock_...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `checkpoint_file`

Occurrences: 5

Context: ...       logger.info("Test passed!")   def get_name(checkpoint_file: Path):     model_name_raw: str = checkpoint_file...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `checkpoints_dir`

Occurrences: 6

Context: ...n oneformer      @staticmethod     def using_dirs(checkpoints_dir: Path, config_dir: Path) -> Iterator[tuple[object...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `cityscapes_panoptic`

Occurrences: 1

Context: ...es" in model_repo:             class_info_file = "cityscapes_panoptic.json"         else:             raise ValueError(...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `class`

Occurrences: 7

Context: ...er = logging.get_logger()  torch.manual_seed(0)   class TrackedStateDict:     def __init__(self, to_track...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `class_embed`

Occurrences: 2

Context: ...       rename_keys_for_weight_bias(f"{src_prefix}.class_embed", f"{dst_prefix}.decoder.class_embed")         ) ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `class_info_file`

Occurrences: 5

Context: ...)          if "ade20k" in model_repo:             class_info_file = "ade20k_panoptic.json"         elif "coco" in m...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `class_input_proj`

Occurrences: 1

Context: ...s_for_weight_bias(                 f"{src_prefix}.class_input_proj", f"{dst_prefix}.decoder.query_input_projection" ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `class_queries_logits`

Occurrences: 4

Context: ...ationOutput, target_size: tuple[int, int]):     # class_queries_logits has shape [BATCH, QUERIES, CLASSES + 1]     class...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `class_transformer`

Occurrences: 2

Context: ...s_for_weight_bias(                 f"{src_prefix}.class_transformer.decoder.norm", f"{dst_prefix}.decoder.query_trans...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `class_weight`

Occurrences: 1

Context: ...ht=model.ONE_FORMER.NO_OBJECT_WEIGHT,             class_weight=model.ONE_FORMER.CLASS_WEIGHT,             mask_w...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `coco_panoptic`

Occurrences: 1

Context: ...co" in model_repo:             class_info_file = "coco_panoptic.json"         elif "cityscapes" in model_repo:   ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...port sys from argparse import ArgumentParser from collections.abc import Iterator from dataclasses import dataclass...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `commit_message`

Occurrences: 2

Context: ...h.join("shi-labs", config_file.stem),             commit_message="Add configs",             use_temp_dir=True,    ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `common_stride`

Occurrences: 1

Context: ...rs=model.ONE_FORMER.CLASS_DEC_LAYERS,             common_stride=model.SEM_SEG_HEAD.COMMON_STRIDE,             id2...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `config_dir`

Occurrences: 4

Context: ...cmethod     def using_dirs(checkpoints_dir: Path, config_dir: Path) -> Iterator[tuple[object, Path, Path]]:   ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `config_file`

Occurrences: 12

Context: ...ed by oneformer/detectron2 implementation"""      config_file: str   def setup_cfg(args: Args):     # load conf...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `configs_dir`

Occurrences: 2

Context: ...     ),     )     parser.add_argument(         "--configs_dir",         type=Path,         help=(             "...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `contrastive_temperature`

Occurrences: 1

Context: ...=model.ONE_FORMER.CONTRASTIVE_WEIGHT,             contrastive_temperature=model.ONE_FORMER.CONTRASTIVE_TEMPERATURE,        ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `contrastive_weight`

Occurrences: 1

Context: ..._weight=model.ONE_FORMER.DICE_WEIGHT,             contrastive_weight=model.ONE_FORMER.CONTRASTIVE_WEIGHT,             ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `conv_dim`

Occurrences: 1

Context: ...coder_n_ctx=model.TEXT_ENCODER.N_CTX,             conv_dim=model.SEM_SEG_HEAD.CONVS_DIM,             mask_di...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `convert`

Occurrences: 3

Context: ...ed_keys, dst_state_dict, src_state_dict)      def convert(self, oneformer: OneFormerModel, is_swin: bool) -...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `cross_attn`

Occurrences: 1

Context: ...oss_attention_layers.{idx}", f"{dst_prefix}.{idx}.cross_attn"                 )             )              tra...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `cross_attn_layer_keys`

Occurrences: 4

Context: ...er(src_prefix: str, dst_prefix: str):             cross_attn_layer_keys = []              cross_attn_layer_keys.extend(re...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...tions.abc import Iterator from dataclasses import dataclass from pathlib import Path from pprint import pform...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...tParser from collections.abc import Iterator from dataclasses import dataclass from pathlib import Path from pp...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `dataset_catalog`

Occurrences: 4

Context: ...g:         model = original_config.MODEL          dataset_catalog = MetadataCatalog.get(original_config.DATASETS.TE...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `decoder_layers`

Occurrences: 3

Context: ...        encoder_feedforward_dim=1024,             decoder_layers=model.ONE_FORMER.DEC_LAYERS,             use_task...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `decoder_norm`

Occurrences: 2

Context: ...       rename_keys_for_weight_bias(f"{src_prefix}.decoder_norm", f"{dst_prefix}.decoder.decoder_norm")         )...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `detectron2.checkpoint`

Occurrences: 1

Context: ...mage from torch import Tensor, nn   try:     from detectron2.checkpoint import DetectionCheckpointer     from detectron2....

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `detectron2.config`

Occurrences: 1

Context: ....checkpoint import DetectionCheckpointer     from detectron2.config import get_cfg     from detectron2.data import Me...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `detectron2.data`

Occurrences: 1

Context: ...   from detectron2.config import get_cfg     from detectron2.data import MetadataCatalog     from detectron2.projec...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `detectron2.projects.deeplab`

Occurrences: 1

Context: ...m detectron2.data import MetadataCatalog     from detectron2.projects.deeplab import add_deeplab_config except ImportError:    ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `dice_weight`

Occurrences: 1

Context: ..._weight=model.ONE_FORMER.MASK_WEIGHT,             dice_weight=model.ONE_FORMER.DICE_WEIGHT,             contras...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `diff`

Occurrences: 2

Context: ...d(key)         self.to_track[key] = item      def diff(self) -> list[str]:         """This method return...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `dim_feedforward`

Occurrences: 1

Context: ...    dropout=model.ONE_FORMER.DROPOUT,             dim_feedforward=model.ONE_FORMER.DIM_FEEDFORWARD,             pre...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `drop_path_rate`

Occurrences: 2

Context: ...win-tiny-patch4-window7-224",                     drop_path_rate=model.SWIN.DROP_PATH_RATE,                     ou...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `dst_key`

Occurrences: 2

Context: ... src_state_dict: StateDict):         for src_key, dst_key in renamed_keys:             dst_state_dict[dst_k...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `dst_prefix`

Occurrences: 154

Context: ...ict: StateDict, config: OneFormerConfig):         dst_prefix: str = "pixel_level_module.encoder"         src_p...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `dst_state_dict`

Occurrences: 46

Context: ...op_all(self, renamed_keys: list[tuple[str, str]], dst_state_dict: StateDict, src_state_dict: StateDict):         f...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `encoder_feedforward_dim`

Occurrences: 1

Context: ....SEM_SEG_HEAD.TRANSFORMER_ENC_LAYERS,             encoder_feedforward_dim=1024,             decoder_layers=model.ONE_FORMER...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `encoder_hidden_states`

Occurrences: 1

Context: ...odel_backbone_features.values(), our_model_output.encoder_hidden_states         ):             assert torch.allclose(orig...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `encoder_keys`

Occurrences: 7

Context: ...er(src_prefix: str, dst_prefix: str):             encoder_keys = []             encoder_keys.extend(rename_keys_...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `encoder_layers`

Occurrences: 2

Context: ...        norm=model.SEM_SEG_HEAD.NORM,             encoder_layers=model.SEM_SEG_HEAD.TRANSFORMER_ENC_LAYERS,       ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `enforce_input_proj`

Occurrences: 1

Context: ...  pre_norm=model.ONE_FORMER.PRE_NORM,             enforce_input_proj=model.ONE_FORMER.ENFORCE_INPUT_PROJ,             ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `ffn_layer_keys`

Occurrences: 5

Context: ...er(src_prefix: str, dst_prefix: str):             ffn_layer_keys = []              ffn_layer_keys.extend(rename_ke...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `file`

Occurrences: 3

Context: ...rsion 2.0 (the "License"); # you may not use this file except in compliance with the License. # You may ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `final_layer_norm`

Occurrences: 1

Context: ...weight_bias(f"{src_prefix}.norm2", f"{dst_prefix}.final_layer_norm"))             encoder_keys.extend(rename_keys_fo...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `forward_features`

Occurrences: 1

Context: ... _, _ = original_model.sem_seg_head.pixel_decoder.forward_features(             original_model_backbone_features    ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `from`

Occurrences: 22

Context: ...er the License.  """Convert OneFormer checkpoints from the original repository. URL: https://github.com/...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `from_config`

Occurrences: 1

Context: ...le))         oneformer_kwargs = OriginalOneFormer.from_config(original_config)          original_model = Origin...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ... 96:                 backbone_config = SwinConfig.from_pretrained(                     "microsoft/swin-tiny-patch4-...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `get_cfg`

Occurrences: 2

Context: ...ionCheckpointer     from detectron2.config import get_cfg     from detectron2.data import MetadataCatalog  ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...r]  logging.set_verbosity_info() logger = logging.get_logger()  torch.manual_seed(0)   class TrackedStateDict:...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `get_name`

Occurrences: 2

Context: ...     )          logger.info("Test passed!")   def get_name(checkpoint_file: Path):     model_name_raw: str =...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `here`

Occurrences: 1

Context: ...l implementation directory. You can download from here: "             "https://github.com/SHI-Labs/OneFo...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `hidden_dim`

Occurrences: 1

Context: ...mask_dim=model.SEM_SEG_HEAD.MASK_DIM,             hidden_dim=model.ONE_FORMER.HIDDEN_DIM,             norm=mod...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `hidden_states_norms`

Occurrences: 4

Context: ...}.weight",                         f"{dst_prefix}.hidden_states_norms.stage{layer_idx + 1}.weight",                    ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...abels=model.SEM_SEG_HEAD.NUM_CLASSES,             ignore_index=dataset_catalog.ignore_label,             class_i...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `ignore_label`

Occurrences: 1

Context: ...CLASSES,             ignore_index=dataset_catalog.ignore_label,             class_info_file=class_info_file,    ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `ignore_value`

Occurrences: 1

Context: ...s=True,             return_dict=True,             ignore_value=model.SEM_SEG_HEAD.IGNORE_VALUE,             num_...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ..._processor = OneFormerImageProcessor(             image_mean=(torch.tensor(model.PIXEL_MEAN) / 255).tolist(), ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `image_processing_oneformer`

Occurrences: 1

Context: ...ig, SwinConfig from transformers.models.oneformer.image_processing_oneformer import OneFormerImageProcessor from transformers....

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...    raise ValueError("Invalid Dataset!")          image_processor = OneFormerImageProcessor(             image_mean...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...or(model.PIXEL_MEAN) / 255).tolist(),             image_std=(torch.tensor(model.PIXEL_STD) / 255).tolist(),  ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `img_data`

Occurrences: 2

Context: ...ps://praeclarumjj3.github.io/files/coco.jpeg"     img_data = requests.get(url, stream=True).raw     im = Ima...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `importance_sample_ratio`

Occurrences: 1

Context: ...io=model.ONE_FORMER.OVERSAMPLE_RATIO,             importance_sample_ratio=model.ONE_FORMER.IMPORTANCE_SAMPLE_RATIO,        ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `in_proj_bias`

Occurrences: 9

Context: ...lf_attn.in_proj_weight"             )             in_proj_bias = src_state_dict.pop(                 f"{src_pref...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `in_proj_weight`

Occurrences: 9

Context: ...ut projection layer of self-attention             in_proj_weight = src_state_dict.pop(                 f"{src_pref...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `init_std`

Occurrences: 1

Context: ...l.ONE_FORMER.IMPORTANCE_SAMPLE_RATIO,             init_std=0.02,             init_xavier_std=1.0,           ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `init_xavier_std`

Occurrences: 1

Context: ...PLE_RATIO,             init_std=0.02,             init_xavier_std=1.0,             layer_norm_eps=1e-05,           ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `input_id`

Occurrences: 2

Context: ...         token_inputs = []         for attn_mask, input_id in zip(attention_masks, input_ids):             t...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...ength, truncation=True)          attention_masks, input_ids = tokens["attention_mask"], tokens["input_ids"]  ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `input_proj`

Occurrences: 2

Context: ...        [                         (f"{src_prefix}.input_proj.{i}.{j}.weight", f"{dst_prefix}.input_projections...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `input_projections`

Occurrences: 2

Context: ...refix}.input_proj.{i}.{j}.weight", f"{dst_prefix}.input_projections.{i}.{j}.weight"),                         (f"{src...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `is_swin`

Occurrences: 9

Context: ...:     def __call__(self, original_config: object, is_swin: bool) -> OneFormerConfig:         model = origin...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `is_training`

Occurrences: 2

Context: ....0,             layer_norm_eps=1e-05,             is_training=False,             use_auxiliary_loss=model.ONE_F...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...state_dict[f"{dst_prefix}.{i}.self_attn.self_attn.k_proj.weight"] = in_proj_weight[256:512, :]            ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ... dilations=model.DiNAT.DILATIONS,                 kernel_size=model.DiNAT.KERNEL_SIZE,                 out_feat...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `layer_idx`

Occurrences: 85

Context: ... = len(config.backbone_config.depths)         for layer_idx in range(num_layers):             for block_idx i...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `layer_norm_eps`

Occurrences: 1

Context: ....02,             init_xavier_std=1.0,             layer_norm_eps=1e-05,             is_training=False,            ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `layernorm_after`

Occurrences: 3

Context: ...ix}.encoder.layers.{layer_idx}.blocks.{block_idx}.layernorm_after.weight",                         ),              ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `layernorm_before`

Occurrences: 3

Context: ...ix}.encoder.layers.{layer_idx}.blocks.{block_idx}.layernorm_before.weight",                         ),              ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `level_embed`

Occurrences: 4

Context: ... renamed_keys.extend([(f"{src_prefix}.transformer.level_embed", f"{dst_prefix}.level_embed")])          # layer...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `ln_final`

Occurrences: 2

Context: ...extend(rename_keys_for_weight_bias(f"{src_prefix}.ln_final", f"{dst_prefix}.ln_final"))          for i in ra...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...         logger.info("🙌 Done")          oneformer.load_state_dict(dst_state_dict)          return oneformer      @s...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `logging`

Occurrences: 3

Context: ...OneFormerProcessor from transformers.utils import logging   StateDict = dict[str, Tensor]  logging.set_verb...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `manual_seed`

Occurrences: 1

Context: ...osity_info() logger = logging.get_logger()  torch.manual_seed(0)   class TrackedStateDict:     def __init__(sel...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `mask_dim`

Occurrences: 1

Context: ...onv_dim=model.SEM_SEG_HEAD.CONVS_DIM,             mask_dim=model.SEM_SEG_HEAD.MASK_DIM,             hidden_d...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `mask_embed`

Occurrences: 2

Context: ...r_weight_bias(                     f"{src_prefix}.mask_embed.layers.{i}", f"{dst_prefix}.decoder.mask_embed.la...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `mask_features`

Occurrences: 4

Context: ...nd(             [                 (f"{src_prefix}.mask_features.weight", f"{dst_prefix}.mask_projection.weight"),...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `mask_projection`

Occurrences: 2

Context: ...src_prefix}.mask_features.weight", f"{dst_prefix}.mask_projection.weight"),                 (f"{src_prefix}.mask_fe...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `mask_weight`

Occurrences: 1

Context: ...weight=model.ONE_FORMER.CLASS_WEIGHT,             mask_weight=model.ONE_FORMER.MASK_WEIGHT,             dice_we...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `masks_classes`

Occurrences: 2

Context: ...   )     # remove the null class `[..., :-1]`     masks_classes = class_queries_logits.softmax(dim=-1)[..., :-1] ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `masks_probs`

Occurrences: 2

Context: ...obs has shape [BATCH, QUERIES, HEIGHT, WIDTH]     masks_probs = masks_queries_logits.sigmoid()     # now we wan...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `masks_queries_logits`

Occurrences: 6

Context: ...eries_logits = outputs.class_queries_logits     # masks_queries_logits has shape [BATCH, QUERIES, HEIGHT, WIDTH]     mas...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `max_length`

Occurrences: 5

Context: ... str, ):     def _preprocess_text(text_list=None, max_length=77):         if text_list is None:             ra...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `max_seq_len`

Occurrences: 1

Context: ...n=original_config.INPUT.TASK_SEQ_LEN,             max_seq_len=original_config.INPUT.MAX_SEQ_LEN,             te...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `max_seq_length`

Occurrences: 1

Context: ...h=original_config.INPUT.TASK_SEQ_LEN,             max_seq_length=original_config.INPUT.MAX_SEQ_LEN,         )   cl...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `max_size`

Occurrences: 1

Context: ...      size=model_input.MIN_SIZE_TEST,             max_size=model_input.MAX_SIZE_TEST,             num_labels...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `merge_from_file`

Occurrences: 1

Context: ...win_config(cfg)     add_dinat_config(cfg)     cfg.merge_from_file(args.config_file)     cfg.freeze()     return cfg...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `model_input`

Occurrences: 3

Context: ...or:         model = original_config.MODEL         model_input = original_config.INPUT         dataset_catalog =...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `model_name`

Occurrences: 6

Context: ... x: x in model_name_raw, backbone_types))[0]      model_name = f"oneformer_{dataset}_{backbone}_{backbone_type...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `model_name_raw`

Occurrences: 7

Context: ...sed!")   def get_name(checkpoint_file: Path):     model_name_raw: str = checkpoint_file.stem      backbone = "swin...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `model_repo`

Occurrences: 7

Context: ...:     def __call__(self, original_config: object, model_repo: str) -> OneFormerProcessor:         model = orig...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `modeling_oneformer`

Occurrences: 1

Context: ...ImageProcessor from transformers.models.oneformer.modeling_oneformer import (     OneFormerConfig,     OneFormerForUni...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `multi_scale_features`

Occurrences: 3

Context: ...he same."             )         mask_features, _, multi_scale_features, _, _ = original_model.sem_seg_head.pixel_decoder...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `multihead_attn`

Occurrences: 4

Context: ...              rename_keys_for_attn(f"{src_prefix}.multihead_attn", f"{dst_prefix}.multihead_attn")             )  ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...im=0)         return token_inputs      with torch.no_grad():         tokenizer = CLIPTokenizer.from_pretrai...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `no_object_weight`

Occurrences: 1

Context: ...=model.ONE_FORMER.NUM_OBJECT_QUERIES,             no_object_weight=model.ONE_FORMER.NO_OBJECT_WEIGHT,             cl...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ..._norm=model.ONE_FORMER.USE_TASK_NORM,             num_attention_heads=model.ONE_FORMER.NHEADS,             dropout=mode...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `num_classes`

Occurrences: 1

Context: ...alue=model.SEM_SEG_HEAD.IGNORE_VALUE,             num_classes=model.SEM_SEG_HEAD.NUM_CLASSES,             num_q...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...  max_size=model_input.MAX_SIZE_TEST,             num_labels=model.SEM_SEG_HEAD.NUM_CLASSES,             ignor...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `num_layers`

Occurrences: 6

Context: ...prefix}.embeddings.norm.bias"),         ]         num_layers = len(config.backbone_config.depths)         for ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `num_queries`

Occurrences: 1

Context: ...asses=model.SEM_SEG_HEAD.NUM_CLASSES,             num_queries=model.ONE_FORMER.NUM_OBJECT_QUERIES,             ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `oneformer_dir`

Occurrences: 4

Context: ...dels.",     )     parser.add_argument(         "--oneformer_dir",         required=True,         type=Path,      ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `oneformer_for_universal_segmentation`

Occurrences: 5

Context: ... = converter.convert(oneformer, is_swin)          oneformer_for_universal_segmentation = OneFormerForUniversalSegmentation(config=config...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `oneformer_kwargs`

Occurrences: 2

Context: ... setup_cfg(Args(config_file=config_file))         oneformer_kwargs = OriginalOneFormer.from_config(original_config) ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `oneformer_model`

Occurrences: 1

Context: ...fig, add_swin_config     from OneFormer.oneformer.oneformer_model import OneFormer as OriginalOneFormer      if not...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `original_config`

Occurrences: 14

Context: ...rmerConfigToOursConverter:     def __call__(self, original_config: object, is_swin: bool) -> OneFormerConfig:      ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `original_model`

Occurrences: 14

Context: ...CheckpointToOursConverter:     def __init__(self, original_model: nn.Module, config: OneFormerConfig):         sel...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `original_model_backbone_features`

Occurrences: 3

Context: ...t, max_length=processor.task_seq_length)          original_model_backbone_features = original_model.backbone(x.clone())          our...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `original_model_feature`

Occurrences: 4

Context: ...sk_token, output_hidden_states=True)          for original_model_feature, our_model_feature in zip(             original_m...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `original_model_out`

Occurrences: 2

Context: ...at()          # let's test the full model         original_model_out = original_model([{"image": y.clone(), "task": "T...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `original_pixel_decoder_features`

Occurrences: 4

Context: ...iginal_model_backbone_features         )          original_pixel_decoder_features = []         original_pixel_decoder_features.appe...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `original_segmentation`

Occurrences: 2

Context: ...one(), "task": "The task is semantic"}])          original_segmentation = original_model_out[0]["sem_seg"]          our_m...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `our_model`

Occurrences: 5

Context: ... segmentation   def test(     original_model,     our_model: OneFormerForUniversalSegmentation,     processor...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `our_model_feature`

Occurrences: 4

Context: ...states=True)          for original_model_feature, our_model_feature in zip(             original_model_backbone_featu...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `our_model_out`

Occurrences: 2

Context: ...ation = original_model_out[0]["sem_seg"]          our_model_out: OneFormerForUniversalSegmentationOutput = our_mo...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `our_model_output`

Occurrences: 3

Context: ...res = original_model.backbone(x.clone())          our_model_output: OneFormerModelOutput = our_model.model(x.clone()...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `our_segmentation`

Occurrences: 2

Context: ...ken, output_hidden_states=True         )          our_segmentation = post_process_sem_seg_output(our_model_out, targ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `out_features`

Occurrences: 3

Context: ...te=model.SWIN.DROP_PATH_RATE,                     out_features=["stage1", "stage2", "stage3", "stage4"],        ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `out_proj`

Occurrences: 6

Context: ...extend(rename_keys_for_weight_bias(f"{src_prefix}.out_proj", f"{dst_prefix}.out_proj"))              return ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `output_attentions`

Occurrences: 1

Context: ...     backbone_config=backbone_config,             output_attentions=True,             output_hidden_states=True,     ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `output_auxiliary_logits`

Occurrences: 1

Context: ...ss=model.ONE_FORMER.DEEP_SUPERVISION,             output_auxiliary_logits=True,             strides=[4, 8, 16, 32],        ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `output_hidden_states`

Occurrences: 3

Context: ...,             output_attentions=True,             output_hidden_states=True,             return_dict=True,             i...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `output_proj`

Occurrences: 2

Context: ...       rename_keys_for_weight_bias(f"{src_prefix}.output_proj", f"{dst_prefix}.output_proj")             )     ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `oversample_ratio`

Occurrences: 1

Context: ...ts=model.ONE_FORMER.TRAIN_NUM_POINTS,             oversample_ratio=model.ONE_FORMER.OVERSAMPLE_RATIO,             im...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...bs/OneFormer"         ),     )      args = parser.parse_args()      checkpoints_dir: Path = args.checkpoints_d...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `patch_embed`

Occurrences: 6

Context: ... = [             (                 f"{src_prefix}.patch_embed.proj.weight",                 f"{dst_prefix}.embe...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `patch_embeddings`

Occurrences: 3

Context: ...eight",                 f"{dst_prefix}.embeddings.patch_embeddings.projection.weight",             ),             (f...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...t Iterator from dataclasses import dataclass from pathlib import Path from pprint import pformat from typin...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `pformat`

Occurrences: 3

Context: ...class from pathlib import Path from pprint import pformat from typing import Any  import requests import to...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `pixel_decoder`

Occurrences: 2

Context: ....decoder"         src_prefix: str = "sem_seg_head.pixel_decoder"          if is_swin:             self.replace_sw...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `pixel_decoder_hidden_states`

Occurrences: 1

Context: ...original_pixel_decoder_features, our_model_output.pixel_decoder_hidden_states         ):             assert torch.allclose(orig...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `pixel_level_module`

Occurrences: 3

Context: ...fig: OneFormerConfig):         dst_prefix: str = "pixel_level_module.encoder"         src_prefix: str = "backbone"    ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `pop_all`

Occurrences: 8

Context: ...ginal_model         self.config = config      def pop_all(self, renamed_keys: list[tuple[str, str]], dst_st...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `positional_embedding`

Occurrences: 2

Context: ...nd(             [                 (f"{src_prefix}.positional_embedding", f"{dst_prefix}.positional_embedding"),         ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `post_process_sem_seg_output`

Occurrences: 2

Context: ...yaml"              yield config, checkpoint   def post_process_sem_seg_output(outputs: OneFormerForUniversalSegmentationOutput,...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `pprint`

Occurrences: 1

Context: ...es import dataclass from pathlib import Path from pprint import pformat from typing import Any  import req...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `pre_norm`

Occurrences: 1

Context: ...ard=model.ONE_FORMER.DIM_FEEDFORWARD,             pre_norm=model.ONE_FORMER.PRE_NORM,             enforce_in...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...o_track.copy()   # Image to verify the result def prepare_img():     url = "https://praeclarumjj3.github.io/fil...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `processing_oneformer`

Occurrences: 1

Context: ...ModelOutput, ) from transformers.models.oneformer.processing_oneformer import OneFormerProcessor from transformers.utils...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `prompt_ctx`

Occurrences: 2

Context: ...lock_keys          renamed_keys = [             ("prompt_ctx.weight", "text_mapper.prompt_ctx.weight"),       ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `push_to_hub`

Occurrences: 2

Context: ...d(save_directory / model_name)          processor.push_to_hub(             repo_id=os.path.join("shi-labs", con...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 2

Context: ...     ),     )     parser.add_argument(         "--pytorch_dump_folder_path",         required=True,         type=Path,      ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...state_dict[f"{dst_prefix}.{i}.self_attn.self_attn.q_proj.weight"] = in_proj_weight[:256, :]             ds...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `queries_embedder`

Occurrences: 1

Context: ..."{src_prefix}.query_embed.weight", f"{dst_prefix}.queries_embedder.weight"),             (f"{src_prefix}.level_embed...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `query_dec_layers`

Occurrences: 2

Context: ...=model.ONE_FORMER.ENFORCE_INPUT_PROJ,             query_dec_layers=model.ONE_FORMER.CLASS_DEC_LAYERS,             co...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `query_embed`

Occurrences: 1

Context: ...     renamed_keys = [             (f"{src_prefix}.query_embed.weight", f"{dst_prefix}.queries_embedder.weight")...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `query_input_projection`

Occurrences: 1

Context: ...prefix}.class_input_proj", f"{dst_prefix}.decoder.query_input_projection"             )         )          renamed_keys.ex...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `query_transformer`

Occurrences: 2

Context: ...transformer.decoder.norm", f"{dst_prefix}.decoder.query_transformer.decoder.norm"             )         )          # ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `query_transformer_layer_keys`

Occurrences: 9

Context: ...er(src_prefix: str, dst_prefix: str):             query_transformer_layer_keys = []              query_transformer_layer_keys.ex...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `relative_position_bias_table`

Occurrences: 2

Context: ...refix}.layers.{layer_idx}.blocks.{block_idx}.attn.relative_position_bias_table",                             f"{dst_prefix}.enco...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `relative_position_index`

Occurrences: 2

Context: ...refix}.layers.{layer_idx}.blocks.{block_idx}.attn.relative_position_index",                             f"{dst_prefix}.enco...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `rename_keys_for_attn`

Occurrences: 6

Context: ...f"{dst_prefix}.bias"),             ]          def rename_keys_for_attn(src_prefix: str, dst_prefix: str):             at...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `rename_keys_for_cross_attn_layer`

Occurrences: 2

Context: ... return query_transformer_layer_keys          def rename_keys_for_cross_attn_layer(src_prefix: str, dst_prefix: str):             cr...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `rename_keys_for_encoder_layer`

Occurrences: 2

Context: ...)              return self_attn_keys          def rename_keys_for_encoder_layer(src_prefix: str, dst_prefix: str):             en...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `rename_keys_for_ffn_layer`

Occurrences: 2

Context: ...         return self_attn_layer_keys          def rename_keys_for_ffn_layer(src_prefix: str, dst_prefix: str):             ff...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `rename_keys_for_layer`

Occurrences: 2

Context: ...roj"))              return attn_keys          def rename_keys_for_layer(src_prefix: str, dst_prefix: str):             re...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `rename_keys_for_query_transformer_layer`

Occurrences: 2

Context: ...roj"))              return attn_keys          def rename_keys_for_query_transformer_layer(src_prefix: str, dst_prefix: str):             qu...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `rename_keys_for_self_attn`

Occurrences: 4

Context: ...f"{dst_prefix}.bias"),             ]          def rename_keys_for_self_attn(src_prefix: str, dst_prefix: str):             se...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `rename_keys_for_self_attn_layer`

Occurrences: 2

Context: ...        return cross_attn_layer_keys          def rename_keys_for_self_attn_layer(src_prefix: str, dst_prefix: str):             se...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `rename_keys_for_transformer_decoder_layer`

Occurrences: 2

Context: ...)              return ffn_layer_keys          def rename_keys_for_transformer_decoder_layer(src_prefix: str, dst_prefix: str, idx: int):     ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `rename_keys_for_weight_bias`

Occurrences: 46

Context: ...        src_prefix: str = "backbone"          def rename_keys_for_weight_bias(src_prefix: str, dst_prefix: str):             re...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `renamed_keys`

Occurrences: 49

Context: ...      self.config = config      def pop_all(self, renamed_keys: list[tuple[str, str]], dst_state_dict: StateDict...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `replace_dinat_backbone`

Occurrences: 2

Context: ...ct, src_state_dict)      # Dinat Backbone     def replace_dinat_backbone(self, dst_state_dict: StateDict, src_state_dict: ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `replace_keys_qkv_transformer_decoder`

Occurrences: 2

Context: ...rc_state_dict)      # Transformer Decoder     def replace_keys_qkv_transformer_decoder(self, dst_state_dict: StateDict, src_state_dict: ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `replace_pixel_module`

Occurrences: 2

Context: ...ate_dict)      # Backbone + Pixel Decoder     def replace_pixel_module(self, dst_state_dict: StateDict, src_state_dict: ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `replace_swin_backbone`

Occurrences: 2

Context: ...te_dict.pop(src_key)      # Swin Backbone     def replace_swin_backbone(self, dst_state_dict: StateDict, src_state_dict: ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `replace_task_mlp`

Occurrences: 2

Context: ..._decoder(dst_state_dict, src_state_dict)      def replace_task_mlp(self, dst_state_dict: StateDict, src_state_dict: ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `replace_text_mapper`

Occurrences: 2

Context: ...ed_keys, dst_state_dict, src_state_dict)      def replace_text_mapper(self, dst_state_dict: StateDict, src_state_dict: ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `replace_text_projector`

Occurrences: 2

Context: ...ed_keys, dst_state_dict, src_state_dict)      def replace_text_projector(self, dst_state_dict: StateDict, src_state_dict: ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `replace_transformer_module`

Occurrences: 2

Context: ...attn.v_proj.bias"] = in_proj_bias[-256:]      def replace_transformer_module(self, dst_state_dict: StateDict, src_state_dict: ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...name)          processor.push_to_hub(             repo_id=os.path.join("shi-labs", config_file.stem),      ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `requests`

Occurrences: 2

Context: ...int import pformat from typing import Any  import requests import torch import torchvision.transforms as T f...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `resblock_keys`

Occurrences: 7

Context: ...er(src_prefix: str, dst_prefix: str):             resblock_keys = []              resblock_keys.extend(rename_key...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...           output_hidden_states=True,             return_dict=True,             ignore_value=model.SEM_SEG_HEAD...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `sampling_offsets`

Occurrences: 2

Context: ...       rename_keys_for_weight_bias(f"{src_prefix}.sampling_offsets", f"{dst_prefix}.sampling_offsets")             )...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `save_directory`

Occurrences: 5

Context: ...s_dir     config_dir: Path = args.configs_dir     save_directory: Path = args.pytorch_dump_folder_path     oneform...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...r.info(f"Saving {model_name}")          processor.save_pretrained(save_directory / model_name)         oneformer_fo...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `self_attn`

Occurrences: 22

Context: ...s.extend(rename_keys_for_self_attn(f"{src_prefix}.self_attn", f"{dst_prefix}.self_attn"))              return...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `self_attn_keys`

Occurrences: 6

Context: ...tn(src_prefix: str, dst_prefix: str):             self_attn_keys = []             self_attn_keys.extend(          ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `self_attn_layer_keys`

Occurrences: 4

Context: ...er(src_prefix: str, dst_prefix: str):             self_attn_layer_keys = []              self_attn_layer_keys.extend(ren...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 1

Context: ...weight_bias(f"{src_prefix}.norm1", f"{dst_prefix}.self_attn_layer_norm")             )             encoder_keys.extend(r...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `sem_seg`

Occurrences: 1

Context: ...   original_segmentation = original_model_out[0]["sem_seg"]          our_model_out: OneFormerForUniversalSe...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `sem_seg_head`

Occurrences: 4

Context: ..._level_module.decoder"         src_prefix: str = "sem_seg_head.pixel_decoder"          if is_swin:             s...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... logging   StateDict = dict[str, Tensor]  logging.set_verbosity_info() logger = logging.get_logger()  torch.manual_see...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `setup_cfg`

Occurrences: 3

Context: ...on2 implementation"""      config_file: str   def setup_cfg(args: Args):     # load config from file and comm...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `src_att_bias`

Occurrences: 8

Context: ...cks.{block_idx}.attn.qkv.weight"]                 src_att_bias = src_state_dict[f"{src_prefix}.layers.{layer_idx...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `src_att_weight`

Occurrences: 10

Context: ...jection layer of cross-attention                  src_att_weight = src_state_dict[f"{src_prefix}.layers.{layer_idx...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `src_key`

Occurrences: 2

Context: ...tateDict, src_state_dict: StateDict):         for src_key, dst_key in renamed_keys:             dst_state_d...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `src_prefix`

Occurrences: 146

Context: ...refix: str = "pixel_level_module.encoder"         src_prefix: str = "backbone"          renamed_keys = [      ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `src_state_dict`

Occurrences: 37

Context: ...list[tuple[str, str]], dst_state_dict: StateDict, src_state_dict: StateDict):         for src_key, dst_key in rena...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `state_dict`

Occurrences: 2

Context: ...      dst_state_dict = TrackedStateDict(oneformer.state_dict())         src_state_dict = self.original_model.s...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `stuff_classes`

Occurrences: 1

Context: ...        id2label = dict(enumerate(dataset_catalog.stuff_classes))         label2id = {label: idx for idx, label i...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `sum_q`

Occurrences: 1

Context: ... to sum over the queries,     # $ out_{c,h,w} =  \sum_q p_{q,c} * m_{q,h,w} $     # where $ softmax(p) \i...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `target_size`

Occurrences: 4

Context: ...outputs: OneFormerForUniversalSegmentationOutput, target_size: tuple[int, int]):     # class_queries_logits has...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `task_encoder`

Occurrences: 1

Context: ...tate_dict: StateDict):         dst_prefix: str = "task_encoder"         src_prefix: str = "task_mlp"          de...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `task_input`

Occurrences: 2

Context: ...      )          x = tr(im).unsqueeze(0)          task_input = ["the task is semantic"]         task_token = _...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `task_mlp`

Occurrences: 2

Context: ...: str = "task_encoder"         src_prefix: str = "task_mlp"          def rename_keys_for_weight_bias(src_pre...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `task_seq_len`

Occurrences: 1

Context: ...,             strides=[4, 8, 16, 32],             task_seq_len=original_config.INPUT.TASK_SEQ_LEN,             m...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `task_seq_length`

Occurrences: 2

Context: ...sor,             tokenizer=tokenizer,             task_seq_length=original_config.INPUT.TASK_SEQ_LEN,             m...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `task_token`

Occurrences: 3

Context: ...    task_input = ["the task is semantic"]         task_token = _preprocess_text(task_input, max_length=process...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `text_encoder`

Occurrences: 2

Context: ...tateDict):         dst_prefix: str = "text_mapper.text_encoder"         src_prefix: str = "text_encoder"        ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `text_encoder_config`

Occurrences: 2

Context: ...med_keys = []          for i in range(self.config.text_encoder_config["text_encoder_proj_layers"]):             renamed...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `text_encoder_context_length`

Occurrences: 1

Context: ...coder_width=model.TEXT_ENCODER.WIDTH,             text_encoder_context_length=model.TEXT_ENCODER.CONTEXT_LENGTH,             te...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `text_encoder_n_ctx`

Occurrences: 1

Context: ...s=model.TEXT_ENCODER.PROJ_NUM_LAYERS,             text_encoder_n_ctx=model.TEXT_ENCODER.N_CTX,             conv_dim=mo...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `text_encoder_num_layers`

Occurrences: 2

Context: ...th=model.TEXT_ENCODER.CONTEXT_LENGTH,             text_encoder_num_layers=model.TEXT_ENCODER.NUM_LAYERS,             text_e...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `text_encoder_proj_layers`

Occurrences: 2

Context: ...b_size=model.TEXT_ENCODER.VOCAB_SIZE,             text_encoder_proj_layers=model.TEXT_ENCODER.PROJ_NUM_LAYERS,             t...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `text_encoder_vocab_size`

Occurrences: 1

Context: ...layers=model.TEXT_ENCODER.NUM_LAYERS,             text_encoder_vocab_size=model.TEXT_ENCODER.VOCAB_SIZE,             text_e...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `text_encoder_width`

Occurrences: 1

Context: ...en=original_config.INPUT.MAX_SEQ_LEN,             text_encoder_width=model.TEXT_ENCODER.WIDTH,             text_encode...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `text_list`

Occurrences: 3

Context: ...     model_repo: str, ):     def _preprocess_text(text_list=None, max_length=77):         if text_list is Non...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `text_mapper`

Occurrences: 3

Context: ...tate_dict: StateDict):         dst_prefix: str = "text_mapper.text_projector"         src_prefix: str = "text_p...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `text_projector`

Occurrences: 2

Context: ...tateDict):         dst_prefix: str = "text_mapper.text_projector"         src_prefix: str = "text_projector"      ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `to_track`

Occurrences: 8

Context: ...   class TrackedStateDict:     def __init__(self, to_track: dict):         """This class "tracks" a python d...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `token_embedding`

Occurrences: 2

Context: ...onal_embedding"),                 (f"{src_prefix}.token_embedding.weight", f"{dst_prefix}.token_embedding.weight"),...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `token_inputs`

Occurrences: 5

Context: ...s["attention_mask"], tokens["input_ids"]          token_inputs = []         for attn_mask, input_id in zip(atten...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `torch`

Occurrences: 17

Context: ...at from typing import Any  import requests import torch import torchvision.transforms as T from PIL impor...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `torchvision.transforms`

Occurrences: 1

Context: ...g import Any  import requests import torch import torchvision.transforms as T from PIL import Image from torch import Tens...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `tr_complete`

Occurrences: 2

Context: ... feature are not the same"             )          tr_complete = T.Compose(             [                 T.Resi...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `train_num_points`

Occurrences: 1

Context: ...l.ONE_FORMER.CONTRASTIVE_TEMPERATURE,             train_num_points=model.ONE_FORMER.TRAIN_NUM_POINTS,             ov...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `transformer_cross_attention_layers`

Occurrences: 1

Context: ...ss_attn_layer(                     f"{src_prefix}.transformer_cross_attention_layers.{idx}", f"{dst_prefix}.{idx}.cross_attn"         ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `transformer_decoder_layer_keys`

Occurrences: 5

Context: ...fix: str, dst_prefix: str, idx: int):             transformer_decoder_layer_keys = []              transformer_decoder_layer_keys....

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `transformer_ffn_layers`

Occurrences: 1

Context: ...         rename_keys_for_ffn_layer(f"{src_prefix}.transformer_ffn_layers.{idx}", f"{dst_prefix}.{idx}.ffn")             ) ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `transformer_module`

Occurrences: 2

Context: ...tate_dict: StateDict):         dst_prefix: str = "transformer_module.decoder.layers"         src_prefix: str = "sem_se...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `transformer_self_attention_layers`

Occurrences: 3

Context: ...rc_state_dict.pop(                 f"{src_prefix}.transformer_self_attention_layers.{i}.self_attn.in_proj_weight"             )      ...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `transformers`

Occurrences: 6

Context: ..._deeplab_config except ImportError:     pass from transformers import CLIPTokenizer, DinatConfig, SwinConfig fro...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `transformers.models.oneformer.image_processing_oneformer`

Occurrences: 1

Context: ...mport CLIPTokenizer, DinatConfig, SwinConfig from transformers.models.oneformer.image_processing_oneformer import OneFormerImageProcessor from transformers....

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `transformers.models.oneformer.modeling_oneformer`

Occurrences: 1

Context: ...ing_oneformer import OneFormerImageProcessor from transformers.models.oneformer.modeling_oneformer import (     OneFormerConfig,     OneFormerForUni...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `transformers.models.oneformer.processing_oneformer`

Occurrences: 1

Context: ... OneFormerModel,     OneFormerModelOutput, ) from transformers.models.oneformer.processing_oneformer import OneFormerProcessor from transformers.utils...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...ocessing_oneformer import OneFormerProcessor from transformers.utils import logging   StateDict = dict[str, Tensor]  l...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `typing`

Occurrences: 1

Context: ...thlib import Path from pprint import pformat from typing import Any  import requests import torch import t...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `use_auxiliary_loss`

Occurrences: 1

Context: ...1e-05,             is_training=False,             use_auxiliary_loss=model.ONE_FORMER.DEEP_SUPERVISION,             ou...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `use_task_norm`

Occurrences: 1

Context: ...r_layers=model.ONE_FORMER.DEC_LAYERS,             use_task_norm=model.ONE_FORMER.USE_TASK_NORM,             num_a...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `use_temp_dir`

Occurrences: 2

Context: ...        commit_message="Add configs",             use_temp_dir=True,         )         oneformer_for_universal_s...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `using_dirs`

Occurrences: 2

Context: ...      return oneformer      @staticmethod     def using_dirs(checkpoints_dir: Path, config_dir: Path) -> Itera...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...state_dict[f"{dst_prefix}.{i}.self_attn.self_attn.v_proj.weight"] = in_proj_weight[-256:, :]             d...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `value_proj`

Occurrences: 2

Context: ...extend(rename_keys_for_weight_bias(f"{src_prefix}.value_proj", f"{dst_prefix}.value_proj"))              retur...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

### `what`

Occurrences: 1

Context: ...ppend(str(oneformer_dir.parent))     # and import what's needed     from OneFormer.oneformer import add_...

[View in documentation](convert_to_hf_oneformer.py_docs.md)

