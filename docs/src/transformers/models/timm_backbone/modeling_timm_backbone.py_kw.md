# Keywords: modeling_timm_backbone.py

**File**: `src/transformers/models/timm_backbone/modeling_timm_backbone.py`
**Keywords extracted**: 59

---

## Keyword Index

### `BackboneMixin`

Occurrences: 2

Context: ...ires_backends from ...utils.backbone_utils import BackboneMixin from .configuration_timm_backbone import TimmBack...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `BackboneOutput`

Occurrences: 3

Context: ...on  import torch  from ...modeling_outputs import BackboneOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `FloatTensor`

Occurrences: 1

Context: ...orward(         self,         pixel_values: torch.FloatTensor,         output_attentions: Optional[bool] = None...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `Optional`

Occurrences: 4

Context: ...imitations under the License.  from typing import Optional, Union  import torch  from ...modeling_outputs im...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...port BackboneOutput from ...modeling_utils import PreTrainedModel from ...utils import is_timm_available, is_torch_...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `SyncBatchNorm`

Occurrences: 1

Context: ...     )          # Converts all `BatchNorm2d` and `SyncBatchNorm` or `BatchNormAct2d` and `SyncBatchNormAct2d` lay...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `Tensor`

Occurrences: 2

Context: ...   if is_torch_available():     from torch import Tensor   class TimmBackbone(PreTrainedModel, BackboneMix...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `TimmBackbone`

Occurrences: 3

Context: ...available():     from torch import Tensor   class TimmBackbone(PreTrainedModel, BackboneMixin):     """     Wrap...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `TimmBackboneConfig`

Occurrences: 5

Context: ...oneMixin from .configuration_timm_backbone import TimmBackboneConfig   if is_timm_available():     import timm   if is...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...    if config.backbone is None:             raise ValueError("backbone is not set in the config. Please set it...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...g = False     config: TimmBackboneConfig      def __init__(self, config, **kwargs):         requires_backend...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ..._2d(self._backbone)      @torch.no_grad()     def _init_weights(self, module):         """         Empty init wei...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ..._torch_available, requires_backends from ...utils.backbone_utils import BackboneMixin from .configuration_timm_bac...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `configuration_timm_backbone`

Occurrences: 1

Context: .....utils.backbone_utils import BackboneMixin from .configuration_timm_backbone import TimmBackboneConfig   if is_timm_available(...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `create_model`

Occurrences: 1

Context: ...onfig.num_channels)         self._backbone = timm.create_model(             config.backbone,             pretrai...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `feature_info`

Occurrences: 2

Context: ...: str(layer["index"]) for layer in self._backbone.feature_info.get_dicts()         }         self._all_layers = ...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `feature_maps`

Occurrences: 7

Context: ...e.return_layers = self._return_layers             feature_maps = tuple(hidden_states[i] for i in self.out_indice...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `features_only`

Occurrences: 7

Context: ...ssible for transformer architectures.             features_only=config.features_only,             in_chans=in_cha...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `forward`

Occurrences: 1

Context: ...of the class in the library.         """      def forward(         self,         pixel_values: torch.FloatT...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `freeze_batch_norm_2d`

Occurrences: 4

Context: ...rmAct2d` respectively         if getattr(config, "freeze_batch_norm_2d", False):             self.freeze_batch_norm_2d()...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...._init_backbone(config)      @classmethod     def from_pretrained(cls, pretrained_model_name_or_path, *model_args, ...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `get_dicts`

Occurrences: 1

Context: ...index"]) for layer in self._backbone.feature_info.get_dicts()         }         self._all_layers = {layer["mo...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `hidden_states`

Occurrences: 9

Context: ...bone.return_layers = self._all_layers             hidden_states = self._backbone(pixel_values, **kwargs)         ...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `in_chans`

Occurrences: 4

Context: ...t_indices", None) is not None else (-1,)          in_chans = kwargs.pop("in_chans", config.num_channels)    ...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...    """      main_input_name = "pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = F...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `is_timm_available`

Occurrences: 2

Context: ...utils import PreTrainedModel from ...utils import is_timm_available, is_torch_available, requires_backends from ...ut...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...inedModel from ...utils import is_timm_available, is_torch_available, requires_backends from ...utils.backbone_utils i...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...in the library keeping the same API.     """      main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `model_args`

Occurrences: 1

Context: ...m_pretrained(cls, pretrained_model_name_or_path, *model_args, **kwargs):         requires_backends(cls, ["visi...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...ing import Optional, Union  import torch  from ...modeling_outputs import BackboneOutput from ...modeling_utils impo...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ......modeling_outputs import BackboneOutput from ...modeling_utils import PreTrainedModel from ...utils import is_ti...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...nfreeze_batch_norm_2d(self._backbone)      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...         in_chans = kwargs.pop("in_chans", config.num_channels)         self._backbone = timm.create_model(     ...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `out_features`

Occurrences: 3

Context: ...a timm model name.")          if hasattr(config, "out_features") and config.out_features is not None:           ...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `out_indices`

Occurrences: 12

Context: ...ures is not supported by TimmBackbone. Please use out_indices instead.")          pretrained = getattr(config, ...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `output_attentions`

Occurrences: 6

Context: ...         pixel_values: torch.FloatTensor,         output_attentions: Optional[bool] = None,         output_hidden_sta...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `output_hidden_states`

Occurrences: 8

Context: ...o control the output of the model when called. If output_hidden_states is True, then         # return_layers is modified...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `pixel_values`

Occurrences: 4

Context: ...ing the same API.     """      main_input_name = "pixel_values"     input_modalities = "image"     supports_grad...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `pretrained_model_name_or_path`

Occurrences: 2

Context: ...g)      @classmethod     def from_pretrained(cls, pretrained_model_name_or_path, *model_args, **kwargs):         requires_backend...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `requires_backends`

Occurrences: 3

Context: ...ils import is_timm_available, is_torch_available, requires_backends from ...utils.backbone_utils import BackboneMixin...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `return_dict`

Occurrences: 5

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         **kwargs,     ) -...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `return_layers`

Occurrences: 3

Context: .... If output_hidden_states is True, then         # return_layers is modified to include all layers.         self._...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = False     config: TimmBackboneConfig      def _...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `timm`

Occurrences: 11

Context: ...ckboneConfig   if is_timm_available():     import timm   if is_torch_available():     from torch import ...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `timm_backbone`

Occurrences: 1

Context: ...s(cls, ["vision", "timm"])         from ...models.timm_backbone import TimmBackboneConfig          config = kwarg...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `torch`

Occurrences: 4

Context: ...ense.  from typing import Optional, Union  import torch  from ...modeling_outputs import BackboneOutput f...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from typing import Optional, Union  import torch  from ...mod...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `unfreeze_batch_norm_2d`

Occurrences: 2

Context: ...del.freeze_batch_norm_2d(self._backbone)      def unfreeze_batch_norm_2d(self):         timm.utils.model.unfreeze_batch_no...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `use_pretrained_backbone`

Occurrences: 7

Context: ...instead.")          pretrained = getattr(config, "use_pretrained_backbone", None)         if pretrained is None:           ...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `use_return_dict`

Occurrences: 1

Context: ..._dict if return_dict is not None else self.config.use_return_dict         output_hidden_states = (             outp...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `use_timm`

Occurrences: 2

Context: ...args.pop("config", TimmBackboneConfig())          use_timm = kwargs.pop("use_timm_backbone", True)         i...

[View in documentation](modeling_timm_backbone.py_docs.md)

### `use_timm_backbone`

Occurrences: 2

Context: ...BackboneConfig())          use_timm = kwargs.pop("use_timm_backbone", True)         if not use_timm:             rais...

[View in documentation](modeling_timm_backbone.py_docs.md)

