# Keywords: quantizer_bnb_8bit.py

**File**: `src/transformers/quantizers/quantizer_bnb_8bit.py`
**Keywords extracted**: 73

---

## Keyword Index

### `Bnb8BitHfQuantizer`

Occurrences: 1

Context: ...1D  logger = logging.get_logger(__name__)   class Bnb8BitHfQuantizer(HfQuantizer):     """     8-bit quantization from...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `Conv1D`

Occurrences: 3

Context: ...    import torch      from ..pytorch_utils import Conv1D  logger = logging.get_logger(__name__)   class Bn...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `HfQuantizer`

Occurrences: 2

Context: ...TYPE_CHECKING, Optional, Union  from .base import HfQuantizer   if TYPE_CHECKING:     from ..modeling_utils imp...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `ImportError`

Occurrences: 2

Context: ... not is_accelerate_available():             raise ImportError(                 f"Using `bitsandbytes` 8-bit qua...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `PreTrainedModel`

Occurrences: 5

Context: ...f TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel  from ..utils import (     ACCELERATE_MIN_VERSION...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...limitations under the License. from typing import TYPE_CHECKING, Optional, Union  from .base import HfQuantizer  ...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...p_without_lm_head.values():                 raise ValueError(                     "Some modules are dispatched...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ackages = ["bitsandbytes", "accelerate"]      def __init__(self, quantization_config, **kwargs):         sup...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `_dequantize`

Occurrences: 1

Context: ...nable(self) -> bool:         return True      def _dequantize(self, model):         from ..integrations import ...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `_process_model_after_weight_loading`

Occurrences: 1

Context: ...ule._parameters[tensor_name] = new_value      def _process_model_after_weight_loading(self, model: "PreTrainedModel", **kwargs):       ...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `_process_model_before_weight_loading`

Occurrences: 1

Context: ...f.is_serializable()         return model      def _process_model_before_weight_loading(         self,         model: "PreTrainedModel", ...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `adjust_max_memory`

Occurrences: 1

Context: ...  "for more details. "                 )      def adjust_max_memory(self, max_memory: dict[str, Union[int, str]]) -> ...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `adjust_target_dtype`

Occurrences: 1

Context: ...             )         return device_map      def adjust_target_dtype(self, target_dtype: "torch.dtype") -> "torch.dtyp...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `bitsandbytes`

Occurrences: 13

Context: ...HfQuantizer):     """     8-bit quantization from bitsandbytes quantization method:         before loading: conv...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `bnb_keys`

Occurrences: 2

Context: ...unexpected_keys: list[str]) -> list[str]:         bnb_keys = ["SCB", "weight_format"]         return [k for ...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `create_quantized_param`

Occurrences: 1

Context: ... bnb.nn.Linear8bitLt) and name != "bias"      def create_quantized_param(         self,         model: "PreTrainedModel", ...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `current_device`

Occurrences: 2

Context: ...e():                 device_map = {"": torch.cuda.current_device()}             elif is_torch_xpu_available():    ...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `dequantize_and_replace`

Occurrences: 2

Context: ...(self, model):         from ..integrations import dequantize_and_replace          model = dequantize_and_replace(         ...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `device_map`

Occurrences: 22

Context: ...ckend_availability(raise_exception=True)          device_map = kwargs.get("device_map")         if (          ...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `device_map_without_lm_head`

Occurrences: 3

Context: ...t8_enable_fp32_cpu_offload         ):             device_map_without_lm_head = {                 key: device_map[key] for key ...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ... a custom `device_map` to "                     "`from_pretrained`. Check "                     "https://huggingfac...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...m ..pytorch_utils import Conv1D  logger = logging.get_logger(__name__)   class Bnb8BitHfQuantizer(HfQuantizer)...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `get_module_from_name`

Occurrences: 3

Context: ...ble,     logging, ) from .quantizers_utils import get_module_from_name   if is_torch_available():     import torch      ...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `get_modules_to_not_convert`

Occurrences: 1

Context: ...fload          self.modules_to_not_convert = self.get_modules_to_not_convert(             model, self.quantization_config.llm_...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `is_accelerate_available`

Occurrences: 2

Context: ...TE_MIN_VERSION,     BITSANDBYTES_MIN_VERSION,     is_accelerate_available,     is_bitsandbytes_available,     is_torch_avai...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `is_available`

Occurrences: 1

Context: ... if device_map is None:             if torch.cuda.is_available():                 device_map = {"": torch.cuda.c...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `is_bitsandbytes_available`

Occurrences: 2

Context: ...TES_MIN_VERSION,     is_accelerate_available,     is_bitsandbytes_available,     is_torch_available,     is_torch_xpu_availab...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `is_serializable`

Occurrences: 3

Context: ...name)          if self.pre_quantized and not self.is_serializable():             raise ValueError(                 ...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ate_available,     is_bitsandbytes_available,     is_torch_available,     is_torch_xpu_available,     logging, ) from ...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `is_torch_xpu_available`

Occurrences: 2

Context: ...tsandbytes_available,     is_torch_available,     is_torch_xpu_available,     logging, ) from .quantizers_utils import get...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `is_trainable`

Occurrences: 1

Context: ...None):         return True      @property     def is_trainable(self) -> bool:         return True      def _dequ...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `keys_on_cpu`

Occurrences: 3

Context: ...dict) and len(device_map.keys()) > 1:             keys_on_cpu = [key for key, value in device_map.items() if va...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `main_classes`

Occurrences: 1

Context: ..."https://huggingface.co/docs/transformers/main/en/main_classes/quantization#offload-between-cpu-and-gpu "       ...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `max_memory`

Occurrences: 4

Context: ...               )      def adjust_max_memory(self, max_memory: dict[str, Union[int, str]]) -> dict[str, Union[i...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...import HfQuantizer   if TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel  from ..utils import (    ...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `modules_to_not_convert`

Occurrences: 8

Context: ...m_int8_skip_modules is not None:             self.modules_to_not_convert = self.quantization_config.llm_int8_skip_modules ...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `new_value`

Occurrences: 3

Context: ......         SCB = kwargs.pop("SCB", None)         new_value = bnb.nn.Int8Params(param_value.to("cpu"), requir...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `old_value`

Occurrences: 2

Context: ...             param_value = param_value.T          old_value = getattr(module, tensor_name)         kwargs = o...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `param_name`

Occurrences: 4

Context: ...eeds_quantization(self, model: "PreTrainedModel", param_name: str, **kwargs) -> bool:         import bitsandby...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `param_needs_quantization`

Occurrences: 1

Context: ...ot any(k.endswith(x) for x in bnb_keys)]      def param_needs_quantization(self, model: "PreTrainedModel", param_name: str, ...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `param_value`

Occurrences: 5

Context: ...  self,         model: "PreTrainedModel",         param_value: "torch.Tensor",         param_name: str,        ...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `pre_quantized`

Occurrences: 3

Context: ...ule_from_name(model, param_name)          if self.pre_quantized and not self.is_serializable():             raise...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ...s_torch_available():     import torch      from ..pytorch_utils import Conv1D  logger = logging.get_logger(__name...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `quantization_config`

Occurrences: 13

Context: ...sandbytes", "accelerate"]      def __init__(self, quantization_config, **kwargs):         super().__init__(quantization...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `quantizers_utils`

Occurrences: 1

Context: ...     is_torch_xpu_available,     logging, ) from .quantizers_utils import get_module_from_name   if is_torch_availab...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `raise_exception`

Occurrences: 1

Context: ...bility          validate_bnb_backend_availability(raise_exception=True)          device_map = kwargs.get("device_ma...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `replace_with_bnb_linear`

Occurrences: 2

Context: ...kwargs,     ):         from ..integrations import replace_with_bnb_linear          llm_int8_enable_fp32_cpu_offload = self....

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `required_packages`

Occurrences: 1

Context: ...tion = True     requires_calibration = False      required_packages = ["bitsandbytes", "accelerate"]      def __init_...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `requires_calibration`

Occurrences: 1

Context: ...e     requires_parameters_quantization = True     requires_calibration = False      required_packages = ["bitsandbytes",...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ..._value = bnb.nn.Int8Params(param_value.to("cpu"), requires_grad=False, **kwargs).to(target_device)         if SCB...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `requires_parameters_quantization`

Occurrences: 1

Context: ...     """      use_keep_in_fp32_modules = True     requires_parameters_quantization = True     requires_calibration = False      requ...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `safe_serialization`

Occurrences: 1

Context: ...uantization_config      def is_serializable(self, safe_serialization=None):         return True      @property     def...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `source_cls`

Occurrences: 1

Context: ...posing when loading.         if issubclass(module.source_cls, Conv1D) and not self.pre_quantized:             ...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `state`

Occurrences: 1

Context: ...it at fitst .cuda() call     saving:         from state dict, as usual; saves weights and 'SCB' component...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `target_device`

Occurrences: 3

Context: ... "torch.Tensor",         param_name: str,         target_device: "torch.device",         **kwargs,     ):        ...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `target_dtype`

Occurrences: 4

Context: ...urn device_map      def adjust_target_dtype(self, target_dtype: "torch.dtype") -> "torch.dtype":         if targ...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `tensor_name`

Occurrences: 5

Context: ...      import bitsandbytes as bnb          module, tensor_name = get_module_from_name(model, param_name)        ...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `torch`

Occurrences: 16

Context: ...e_from_name   if is_torch_available():     import torch      from ..pytorch_utils import Conv1D  logger =...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import TYPE_CHECKING, Optional, Union  from .base...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `unexpected_keys`

Occurrences: 2

Context: ...int8      def update_unexpected_keys(self, model, unexpected_keys: list[str]) -> list[str]:         bnb_keys = ["SC...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `update_device_map`

Occurrences: 1

Context: ...ype = torch.float16         return dtype      def update_device_map(self, device_map):         if device_map is None:...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `update_dtype`

Occurrences: 1

Context: ...emory.items()}         return max_memory      def update_dtype(self, dtype: "torch.dtype") -> "torch.dtype":    ...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `update_unexpected_keys`

Occurrences: 1

Context: ...quantization")         return torch.int8      def update_unexpected_keys(self, model, unexpected_keys: list[str]) -> list[...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `validate_bnb_backend_availability`

Occurrences: 2

Context: ...            )          from ..integrations import validate_bnb_backend_availability          validate_bnb_backend_availability(raise_...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `validate_environment`

Occurrences: 1

Context: ...uantization_config.llm_int8_skip_modules      def validate_environment(self, *args, **kwargs):         if not is_acceler...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

### `weight_format`

Occurrences: 2

Context: ...t[str]) -> list[str]:         bnb_keys = ["SCB", "weight_format"]         return [k for k in unexpected_keys if n...

[View in documentation](quantizer_bnb_8bit.py_docs.md)

