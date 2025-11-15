# Keywords: quantizer_hqq.py

**File**: `src/transformers/quantizers/quantizer_hqq.py`
**Keywords extracted**: 78

---

## Keyword Index

### `HQQLinear`

Occurrences: 13

Context: ...qq_available():     from hqq.core.quantize import HQQLinear      # This is a compatibility hack. HQQ-quantize...

[View in documentation](quantizer_hqq.py_docs.md)

### `HfQuantizer`

Occurrences: 2

Context: ...le, is_torch_available, logging from .base import HfQuantizer from .quantizers_utils import get_module_from_nam...

[View in documentation](quantizer_hqq.py_docs.md)

### `HqqHfQuantizer`

Occurrences: 1

Context: ...ht  logger = logging.get_logger(__name__)   class HqqHfQuantizer(HfQuantizer):     """     HQQ quantizer base HF c...

[View in documentation](quantizer_hqq.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](quantizer_hqq.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...     if not is_hqq_available():             raise ImportError(                 "A valid HQQ version (>=0.2.1) i...

[View in documentation](quantizer_hqq.py_docs.md)

### `PreTrainedModel`

Occurrences: 7

Context: ...f TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel   if is_torch_available():     import torch  if i...

[View in documentation](quantizer_hqq.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...collections import defaultdict from typing import TYPE_CHECKING  from ..integrations import prepare_for_hqq_linea...

[View in documentation](quantizer_hqq.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...sk" in device_map.values():                 raise ValueError(                     "You are attempting to use a...

[View in documentation](quantizer_hqq.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... = False     required_packages = ["hqq"]      def __init__(self, quantization_config, **kwargs):         if ...

[View in documentation](quantizer_hqq.py_docs.md)

### `_find_hqq_quantizable_layers`

Occurrences: 3

Context: ...lects all quantizable (linear) layers         def _find_hqq_quantizable_layers(model, layers):             for name, module in m...

[View in documentation](quantizer_hqq.py_docs.md)

### `_patch_layer_for_multigpu`

Occurrences: 3

Context: ...g_multi_gpu:                     hqq_layer = self._patch_layer_for_multigpu(hqq_layer)                  setattr(parent_module...

[View in documentation](quantizer_hqq.py_docs.md)

### `_process_model_after_weight_loading`

Occurrences: 1

Context: ...ization_config=self.quantization_config)      def _process_model_after_weight_loading(self, model: "PreTrainedModel", **kwargs):       ...

[View in documentation](quantizer_hqq.py_docs.md)

### `_process_model_before_weight_loading`

Occurrences: 2

Context: ...ear modules are first tagged with quant_config in _process_model_before_weight_loading().     """      use_keep_in_fp32_modules = False ...

[View in documentation](quantizer_hqq.py_docs.md)

### `collections`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from collections import defaultdict from typing import TYPE_CHECKI...

[View in documentation](quantizer_hqq.py_docs.md)

### `compute_dtype`

Occurrences: 4

Context: ...t(self):         return torch.empty(0, dtype=self.compute_dtype, device=self.device)      HQQLinear.weight = weig...

[View in documentation](quantizer_hqq.py_docs.md)

### `create_quantized_param`

Occurrences: 3

Context: ...aram of the Linear layer to go through         # `create_quantized_param`, even when `self.is_quantized == True`         r...

[View in documentation](quantizer_hqq.py_docs.md)

### `defaultdict`

Occurrences: 2

Context: ...tions under the License.  from collections import defaultdict from typing import TYPE_CHECKING  from ..integrat...

[View in documentation](quantizer_hqq.py_docs.md)

### `del_orig`

Occurrences: 3

Context: ...ch.float16,             device="cpu",             del_orig=False,         ).state_dict_keys() - {"bias"}    ...

[View in documentation](quantizer_hqq.py_docs.md)

### `device_map`

Occurrences: 8

Context: ...ault value since it was not specified.")          device_map = kwargs.get("device_map")         if isinstance(...

[View in documentation](quantizer_hqq.py_docs.md)

### `expected_keys`

Occurrences: 3

Context: ...ted_keys(         self, model: "PreTrainedModel", expected_keys: list[str], loaded_keys: list[str]     ) -> list[...

[View in documentation](quantizer_hqq.py_docs.md)

### `forward_with_device`

Occurrences: 2

Context: ..._layer_for_multigpu(self, hqq_layer):         def forward_with_device(self, x):             out = torch.matmul(x.to(sel...

[View in documentation](quantizer_hqq.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...      HQQLinear.weight = weight  logger = logging.get_logger(__name__)   class HqqHfQuantizer(HfQuantizer):   ...

[View in documentation](quantizer_hqq.py_docs.md)

### `get_module_from_name`

Occurrences: 4

Context: ... import HfQuantizer from .quantizers_utils import get_module_from_name   if TYPE_CHECKING:     from ..modeling_utils imp...

[View in documentation](quantizer_hqq.py_docs.md)

### `hqq.core.quantize`

Occurrences: 1

Context: ...    import torch  if is_hqq_available():     from hqq.core.quantize import HQQLinear      # This is a compatibility h...

[View in documentation](quantizer_hqq.py_docs.md)

### `hqq_keys`

Occurrences: 2

Context: ...t are serialized specifically by hqq         self.hqq_keys = HQQLinear(None, None).state_dict_keys() - {"bia...

[View in documentation](quantizer_hqq.py_docs.md)

### `hqq_layer`

Occurrences: 22

Context: ...q_params or module.bias is None):                 hqq_layer = HQQLinear(                     linear_layer=Non...

[View in documentation](quantizer_hqq.py_docs.md)

### `hqq_params`

Occurrences: 9

Context: ... them for later             if not hasattr(self, "hqq_params"):                 self.hqq_params = defaultdict(...

[View in documentation](quantizer_hqq.py_docs.md)

### `is_hqq_available`

Occurrences: 3

Context: ...import prepare_for_hqq_linear from ..utils import is_hqq_available, is_torch_available, logging from .base import Hf...

[View in documentation](quantizer_hqq.py_docs.md)

### `is_hqq_quantized`

Occurrences: 1

Context: ...odel: "PreTrainedModel", **kwargs):         model.is_hqq_quantized = True         model.is_hqq_serializable = self.i...

[View in documentation](quantizer_hqq.py_docs.md)

### `is_hqq_serializable`

Occurrences: 1

Context: ...      model.is_hqq_quantized = True         model.is_hqq_serializable = self.is_serializable()         return model    ...

[View in documentation](quantizer_hqq.py_docs.md)

### `is_quantized`

Occurrences: 1

Context: ...      # `create_quantized_param`, even when `self.is_quantized == True`         return isinstance(module, torch....

[View in documentation](quantizer_hqq.py_docs.md)

### `is_serializable`

Occurrences: 2

Context: ...d = True         model.is_hqq_serializable = self.is_serializable()         return model      def is_serializable(s...

[View in documentation](quantizer_hqq.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ..._hqq_linear from ..utils import is_hqq_available, is_torch_available, logging from .base import HfQuantizer from .quan...

[View in documentation](quantizer_hqq.py_docs.md)

### `is_trainable`

Occurrences: 1

Context: ...None):         return True      @property     def is_trainable(self) -> bool:         return True ...

[View in documentation](quantizer_hqq.py_docs.md)

### `linear_layer`

Occurrences: 2

Context: ...f_keys         _ref_keys = HQQLinear(             linear_layer=None,             quant_config=None,             ...

[View in documentation](quantizer_hqq.py_docs.md)

### `load_state_dict`

Occurrences: 3

Context: ... skip_module in skip_modules):             module.load_state_dict(                 {tensor_name: param_value.to(dev...

[View in documentation](quantizer_hqq.py_docs.md)

### `loaded_keys`

Occurrences: 3

Context: ...del: "PreTrainedModel", expected_keys: list[str], loaded_keys: list[str]     ) -> list[str]:         if not sel...

[View in documentation](quantizer_hqq.py_docs.md)

### `missing_keys`

Occurrences: 3

Context: ...ing_keys(         self, model: "PreTrainedModel", missing_keys: list[str], prefix: str, **kwargs     ) -> list[s...

[View in documentation](quantizer_hqq.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...t_module_from_name   if TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel   if is_torch_available():...

[View in documentation](quantizer_hqq.py_docs.md)

### `module_is_ready`

Occurrences: 2

Context: ...ve already been loaded, time to quantize!         module_is_ready = module.weight.device.type != "meta" and (      ...

[View in documentation](quantizer_hqq.py_docs.md)

### `module_name`

Occurrences: 5

Context: ...= get_module_from_name(model, param_name)         module_name = param_name.rsplit(".", 1)[0]         parent_mod...

[View in documentation](quantizer_hqq.py_docs.md)

### `module_quant_config`

Occurrences: 3

Context: ...ht_quant_params" in quant_config:                 module_quant_config = quant_config             elif module_tag in qua...

[View in documentation](quantizer_hqq.py_docs.md)

### `module_tag`

Occurrences: 3

Context: ...       )          if module_is_ready:             module_tag = ".".join(module.name.split(".")[-2:])          ...

[View in documentation](quantizer_hqq.py_docs.md)

### `named_children`

Occurrences: 1

Context: ...l, layers):             for name, module in model.named_children():                 if isinstance(module, (torch.n...

[View in documentation](quantizer_hqq.py_docs.md)

### `named_modules`

Occurrences: 1

Context: ... # Name modules         for name, module in model.named_modules():             module.name = name          # vali...

[View in documentation](quantizer_hqq.py_docs.md)

### `new_keys`

Occurrences: 8

Context: ...d_hqq_quantizable_layers(module, layers)          new_keys = set(expected_keys)          # Name modules     ...

[View in documentation](quantizer_hqq.py_docs.md)

### `param_name`

Occurrences: 5

Context: ...eeds_quantization(self, model: "PreTrainedModel", param_name: str, **kwargs) -> bool:         module, _ = get_...

[View in documentation](quantizer_hqq.py_docs.md)

### `param_needs_quantization`

Occurrences: 1

Context: ... ".bias")          return list(new_keys)      def param_needs_quantization(self, model: "PreTrainedModel", param_name: str, ...

[View in documentation](quantizer_hqq.py_docs.md)

### `param_value`

Occurrences: 4

Context: ...  self,         model: "PreTrainedModel",         param_value: "torch.Tensor",         param_name: str,        ...

[View in documentation](quantizer_hqq.py_docs.md)

### `parent_module`

Occurrences: 3

Context: ...odule_name = param_name.rsplit(".", 1)[0]         parent_module, node = get_module_from_name(model, module_name) ...

[View in documentation](quantizer_hqq.py_docs.md)

### `pre_quantized`

Occurrences: 3

Context: ...str, **kwargs     ) -> list[str]:         if self.pre_quantized:             return [key for key in missing_keys ...

[View in documentation](quantizer_hqq.py_docs.md)

### `prepare_for_hqq_linear`

Occurrences: 3

Context: ... import TYPE_CHECKING  from ..integrations import prepare_for_hqq_linear from ..utils import is_hqq_available, is_torch_av...

[View in documentation](quantizer_hqq.py_docs.md)

### `quant_config`

Occurrences: 12

Context: ...lass.     nn.Linear modules are first tagged with quant_config in _process_model_before_weight_loading().     ""...

[View in documentation](quantizer_hqq.py_docs.md)

### `quantization_config`

Occurrences: 8

Context: ...quired_packages = ["hqq"]      def __init__(self, quantization_config, **kwargs):         if not is_hqq_available():   ...

[View in documentation](quantizer_hqq.py_docs.md)

### `quantizers_utils`

Occurrences: 1

Context: ...able, logging from .base import HfQuantizer from .quantizers_utils import get_module_from_name   if TYPE_CHECKING:  ...

[View in documentation](quantizer_hqq.py_docs.md)

### `required_packages`

Occurrences: 1

Context: ...ation = True     requires_calibration = False     required_packages = ["hqq"]      def __init__(self, quantization_co...

[View in documentation](quantizer_hqq.py_docs.md)

### `requires_calibration`

Occurrences: 1

Context: ...e     requires_parameters_quantization = True     requires_calibration = False     required_packages = ["hqq"]      def ...

[View in documentation](quantizer_hqq.py_docs.md)

### `requires_parameters_quantization`

Occurrences: 1

Context: ...    """      use_keep_in_fp32_modules = False     requires_parameters_quantization = True     requires_calibration = False     requi...

[View in documentation](quantizer_hqq.py_docs.md)

### `safe_serialization`

Occurrences: 1

Context: ...      return model      def is_serializable(self, safe_serialization=None):         return True      @property     def...

[View in documentation](quantizer_hqq.py_docs.md)

### `skip_module`

Occurrences: 2

Context: ...itly skipped) -> simply load param         if any(skip_module in module.name for skip_module in skip_modules): ...

[View in documentation](quantizer_hqq.py_docs.md)

### `skip_modules`

Occurrences: 5

Context: ... layers that have HQQLinear state_dict. We ignore skip_modules and any layers with Linear state_dict() params   ...

[View in documentation](quantizer_hqq.py_docs.md)

### `state_dict`

Occurrences: 2

Context: ...lid modules are Linear layers that have HQQLinear state_dict. We ignore skip_modules and any layers with Linea...

[View in documentation](quantizer_hqq.py_docs.md)

### `state_dict_keys`

Occurrences: 2

Context: ...hqq         self.hqq_keys = HQQLinear(None, None).state_dict_keys() - {"bias"}      def validate_environment(self, ...

[View in documentation](quantizer_hqq.py_docs.md)

### `target_device`

Occurrences: 4

Context: ... "torch.Tensor",         param_name: str,         target_device: "torch.device",         **kwargs,     ):        ...

[View in documentation](quantizer_hqq.py_docs.md)

### `tensor_name`

Occurrences: 4

Context: ...device",         **kwargs,     ):         module, tensor_name = get_module_from_name(model, param_name)        ...

[View in documentation](quantizer_hqq.py_docs.md)

### `torch`

Occurrences: 16

Context: ...rainedModel   if is_torch_available():     import torch  if is_hqq_available():     from hqq.core.quantiz...

[View in documentation](quantizer_hqq.py_docs.md)

### `typing`

Occurrences: 1

Context: ...icense.  from collections import defaultdict from typing import TYPE_CHECKING  from ..integrations import ...

[View in documentation](quantizer_hqq.py_docs.md)

### `update_expected_keys`

Occurrences: 1

Context: ...del with initialized with torch.nn.Linear     def update_expected_keys(         self, model: "PreTrainedModel", expected...

[View in documentation](quantizer_hqq.py_docs.md)

### `update_missing_keys`

Occurrences: 1

Context: ..._gpu = len(set(device_map.values())) > 1      def update_missing_keys(         self, model: "PreTrainedModel", missing_...

[View in documentation](quantizer_hqq.py_docs.md)

### `using_multi_gpu`

Occurrences: 4

Context: ... **kwargs)         self.dtype = None         self.using_multi_gpu = False         # Keys that are serialized specif...

[View in documentation](quantizer_hqq.py_docs.md)

### `validate_environment`

Occurrences: 1

Context: ...None, None).state_dict_keys() - {"bias"}      def validate_environment(self, *args, **kwargs):         if self.dtype is ...

[View in documentation](quantizer_hqq.py_docs.md)

### `weight`

Occurrences: 11

Context: ... hack. HQQ-quantized linear layers do not have a `weight` attribute,     # but some models attempt to acce...

[View in documentation](quantizer_hqq.py_docs.md)

### `weight_quant_params`

Occurrences: 1

Context: ...join(module.name.split(".")[-2:])             if "weight_quant_params" in quant_config:                 module_quant_co...

[View in documentation](quantizer_hqq.py_docs.md)

