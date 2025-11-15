# Keywords: backbone_utils.py

**File**: `src/transformers/utils/backbone_utils.py`
**Keywords extracted**: 59

---

## Keyword Index

### `AutoBackbone`

Occurrences: 5

Context: ...f specified.     """     from transformers import AutoBackbone, AutoConfig      backbone_config = getattr(config...

[View in documentation](backbone_utils.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ...   """     from transformers import AutoBackbone, AutoConfig      backbone_config = getattr(config, "backbone_...

[View in documentation](backbone_utils.py_docs.md)

### `BackboneConfigMixin`

Occurrences: 1

Context: ...pop("_out_indices")         return output   class BackboneConfigMixin:     """     A Mixin to support handling the `out...

[View in documentation](backbone_utils.py_docs.md)

### `BackboneMixin`

Occurrences: 1

Context: ...   return output_features, output_indices   class BackboneMixin:     backbone_type: BackboneType | None = None   ...

[View in documentation](backbone_utils.py_docs.md)

### `BackboneType`

Occurrences: 7

Context: ...nfiguration_utils import PreTrainedConfig   class BackboneType(enum.Enum):     TIMM = "timm"     TRANSFORMERS = ...

[View in documentation](backbone_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](backbone_utils.py_docs.md)

### `Iterable`

Occurrences: 4

Context: ...t enum import inspect from collections.abc import Iterable from typing import TYPE_CHECKING, Union   if TYPE...

[View in documentation](backbone_utils.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...rn_dict: bool | None = None,     ):         raise NotImplementedError("This method should be implemented by the derived...

[View in documentation](backbone_utils.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...E_CHECKING:     from ..configuration_utils import PreTrainedConfig   class BackboneType(enum.Enum):     TIMM = "timm...

[View in documentation](backbone_utils.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...ollections.abc import Iterable from typing import TYPE_CHECKING, Union   if TYPE_CHECKING:     from ..configurati...

[View in documentation](backbone_utils.py_docs.md)

### `ValueError`

Occurrences: 21

Context: ...    """     if stage_names is None:         raise ValueError("Stage_names must be set for transformers backbon...

[View in documentation](backbone_utils.py_docs.md)

### `_align_output_features_output_indices`

Occurrences: 2

Context: ...espond to the same stages if both are set")   def _align_output_features_output_indices(     out_features: list[str] | None,     out_indi...

[View in documentation](backbone_utils.py_docs.md)

### `_init_backbone`

Occurrences: 1

Context: ...el init         self.num_features = None      def _init_backbone(self, config) -> None:         """         Method...

[View in documentation](backbone_utils.py_docs.md)

### `_init_timm_backbone`

Occurrences: 3

Context: ..._kwargs`     has_attentions: bool = True      def _init_timm_backbone(self, config) -> None:         """         Initia...

[View in documentation](backbone_utils.py_docs.md)

### `_init_transformers_backbone`

Occurrences: 2

Context: ..._out_indices = out_features, out_indices      def _init_transformers_backbone(self, config) -> None:         stage_names = geta...

[View in documentation](backbone_utils.py_docs.md)

### `after`

Occurrences: 1

Context: ...od is called by the constructor of the base class after the         pretrained model weights have been lo...

[View in documentation](backbone_utils.py_docs.md)

### `backbone_checkpoint`

Occurrences: 9

Context: ...attr(config, "use_pretrained_backbone", None)     backbone_checkpoint = getattr(config, "backbone", None)     backbone_...

[View in documentation](backbone_utils.py_docs.md)

### `backbone_config`

Occurrences: 21

Context: ...transformers import AutoBackbone, AutoConfig      backbone_config = getattr(config, "backbone_config", None)     us...

[View in documentation](backbone_utils.py_docs.md)

### `backbone_kwargs`

Occurrences: 15

Context: ...heckpoint = getattr(config, "backbone", None)     backbone_kwargs = getattr(config, "backbone_kwargs", None)     ba...

[View in documentation](backbone_utils.py_docs.md)

### `backbone_type`

Occurrences: 7

Context: ...atures, output_indices   class BackboneMixin:     backbone_type: BackboneType | None = None      # Attribute to i...

[View in documentation](backbone_utils.py_docs.md)

### `channels`

Occurrences: 3

Context: ...e_names=stage_names         )         # Number of channels for each stage. This is set in the transformer ba...

[View in documentation](backbone_utils.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...r components."""  import enum import inspect from collections.abc import Iterable from typing import TYPE_CHECKING,...

[View in documentation](backbone_utils.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...PE_CHECKING, Union   if TYPE_CHECKING:     from ..configuration_utils import PreTrainedConfig   class BackboneType(enum...

[View in documentation](backbone_utils.py_docs.md)

### `create_model`

Occurrences: 1

Context: ...es reflects the input type of out_indices on the `create_model` call,         # in later versions >= 1, it is al...

[View in documentation](backbone_utils.py_docs.md)

### `enum`

Occurrences: 2

Context: ...sed by backbones and their components."""  import enum import inspect from collections.abc import Iterab...

[View in documentation](backbone_utils.py_docs.md)

### `feature_info`

Occurrences: 4

Context: ...es = [stage["module"] for stage in self._backbone.feature_info.info]         self.num_features = [stage["num_chs...

[View in documentation](backbone_utils.py_docs.md)

### `forward`

Occurrences: 2

Context: ...          signature = dict(inspect.signature(self.forward).parameters)             kwargs = {k: v for k, v ...

[View in documentation](backbone_utils.py_docs.md)

### `forward_with_filtered_kwargs`

Occurrences: 2

Context: ... `False` for conv-based models to be able to run `forward_with_filtered_kwargs`     has_attentions: bool = True      def _init_t...

[View in documentation](backbone_utils.py_docs.md)

### `from_config`

Occurrences: 2

Context: ...e_checkpoint is None:         return AutoBackbone.from_config(config=config, **backbone_kwargs)      # config f...

[View in documentation](backbone_utils.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...etrained weights.         backbone = AutoBackbone.from_pretrained(             backbone_checkpoint,             use...

[View in documentation](backbone_utils.py_docs.md)

### `get_aligned_output_features_output_indices`

Occurrences: 6

Context: ...dices]     return out_features, out_indices   def get_aligned_output_features_output_indices(     out_features: list[str] | None,     out_indi...

[View in documentation](backbone_utils.py_docs.md)

### `has_attentions`

Occurrences: 2

Context: ...be able to run `forward_with_filtered_kwargs`     has_attentions: bool = True      def _init_timm_backbone(self, c...

[View in documentation](backbone_utils.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...ones and their components."""  import enum import inspect from collections.abc import Iterable from typing ...

[View in documentation](backbone_utils.py_docs.md)

### `load_backbone`

Occurrences: 2

Context: ...t.pop("_out_indices")         return output   def load_backbone(config):     """     Loads the backbone model fro...

[View in documentation](backbone_utils.py_docs.md)

### `module_name`

Occurrences: 1

Context: ...       out_features = self._backbone.feature_info.module_name()          # We verify the out indices and out fe...

[View in documentation](backbone_utils.py_docs.md)

### `num_chs`

Occurrences: 1

Context: ...re_info.info]         self.num_features = [stage["num_chs"] for stage in self._backbone.feature_info.info] ...

[View in documentation](backbone_utils.py_docs.md)

### `num_features`

Occurrences: 3

Context: ...in self._backbone.feature_info.info]         self.num_features = [stage["num_chs"] for stage in self._backbone.f...

[View in documentation](backbone_utils.py_docs.md)

### `out_feature_channels`

Occurrences: 2

Context: ...self.stage_names         )      @property     def out_feature_channels(self):         # the current backbones will outpu...

[View in documentation](backbone_utils.py_docs.md)

### `out_features`

Occurrences: 96

Context: ...rmers"   def verify_out_features_out_indices(     out_features: Iterable[str] | None, out_indices: Iterable[int]...

[View in documentation](backbone_utils.py_docs.md)

### `out_indices`

Occurrences: 96

Context: ..._indices(     out_features: Iterable[str] | None, out_indices: Iterable[int] | None, stage_names: Iterable[str]...

[View in documentation](backbone_utils.py_docs.md)

### `output_attentions`

Occurrences: 2

Context: ... not self.has_attentions:             kwargs.pop("output_attentions", None)         if self.backbone_type == Backbone...

[View in documentation](backbone_utils.py_docs.md)

### `output_features`

Occurrences: 3

Context: ...indices=out_indices, stage_names=stage_names)     output_features, output_indices = _align_output_features_output_i...

[View in documentation](backbone_utils.py_docs.md)

### `output_hidden_states`

Occurrences: 1

Context: ...ward(         self,         pixel_values,         output_hidden_states: bool | None = None,         output_attentions: b...

[View in documentation](backbone_utils.py_docs.md)

### `output_indices`

Occurrences: 3

Context: ...es, stage_names=stage_names)     output_features, output_indices = _align_output_features_output_indices(         ...

[View in documentation](backbone_utils.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...**kwargs)      def forward(         self,         pixel_values,         output_hidden_states: bool | None = None...

[View in documentation](backbone_utils.py_docs.md)

### `positive_indices`

Occurrences: 9

Context: ...ivalent: [-1,] -> [len(stage_names) - 1,]         positive_indices = tuple(idx % len(stage_names) if idx < 0 else id...

[View in documentation](backbone_utils.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...   output_attentions: bool | None = None,         return_dict: bool | None = None,     ):         raise NotImpl...

[View in documentation](backbone_utils.py_docs.md)

### `sorted_feats`

Occurrences: 2

Context: ... got {out_features}")         if out_features != (sorted_feats := [feat for feat in stage_names if feat in out_f...

[View in documentation](backbone_utils.py_docs.md)

### `sorted_negative`

Occurrences: 2

Context: ...s != tuple(sorted(positive_indices)):             sorted_negative = [idx for _, idx in sorted(zip(positive_indices,...

[View in documentation](backbone_utils.py_docs.md)

### `stage_names`

Occurrences: 48

Context: ...e[str] | None, out_indices: Iterable[int] | None, stage_names: Iterable[str] | None ):     """     Verify that ...

[View in documentation](backbone_utils.py_docs.md)

### `timm`

Occurrences: 5

Context: ...nfig   class BackboneType(enum.Enum):     TIMM = "timm"     TRANSFORMERS = "transformers"   def verify_o...

[View in documentation](backbone_utils.py_docs.md)

### `to_dict`

Occurrences: 6

Context: ...d be implemented by the derived class.")      def to_dict(self):         """         Serializes this instan...

[View in documentation](backbone_utils.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...enum.Enum):     TIMM = "timm"     TRANSFORMERS = "transformers"   def verify_out_features_out_indices(     out_f...

[View in documentation](backbone_utils.py_docs.md)

### `typing`

Occurrences: 1

Context: ...inspect from collections.abc import Iterable from typing import TYPE_CHECKING, Union   if TYPE_CHECKING:  ...

[View in documentation](backbone_utils.py_docs.md)

### `use_pretrained_backbone`

Occurrences: 10

Context: ... = getattr(config, "use_timm_backbone", None)     use_pretrained_backbone = getattr(config, "use_pretrained_backbone", None...

[View in documentation](backbone_utils.py_docs.md)

### `use_timm_backbone`

Occurrences: 13

Context: ...   """         self.config = config          self.use_timm_backbone = getattr(config, "use_timm_backbone", False)    ...

[View in documentation](backbone_utils.py_docs.md)

### `verify_backbone_config_arguments`

Occurrences: 1

Context: ...config=backbone_config)     return backbone   def verify_backbone_config_arguments(     use_timm_backbone: bool,     use_pretrained_...

[View in documentation](backbone_utils.py_docs.md)

### `verify_out_features_out_indices`

Occurrences: 4

Context: ... = "timm"     TRANSFORMERS = "transformers"   def verify_out_features_out_indices(     out_features: Iterable[str] | None, out_indi...

[View in documentation](backbone_utils.py_docs.md)

