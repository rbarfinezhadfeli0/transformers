# Keywords: quantizer_bnb_4bit.py

**File**: `src/transformers/quantizers/quantizer_bnb_4bit.py`
**Keywords extracted**: 98

---

## Keyword Index

### `Bnb4BitHfQuantizer`

Occurrences: 1

Context: ...1D  logger = logging.get_logger(__name__)   class Bnb4BitHfQuantizer(HfQuantizer):     """     4-bit quantization from...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `Conv1D`

Occurrences: 3

Context: ...    import torch      from ..pytorch_utils import Conv1D  logger = logging.get_logger(__name__)   class Bn...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `CustomDtype`

Occurrences: 3

Context: ...orch.dtype":         from accelerate.utils import CustomDtype          if target_dtype != torch.int8:          ...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `HfQuantizer`

Occurrences: 2

Context: ...TYPE_CHECKING, Optional, Union  from .base import HfQuantizer from .quantizers_utils import get_module_from_nam...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `ImportError`

Occurrences: 2

Context: ... not is_accelerate_available():             raise ImportError(                 f"Using `bitsandbytes` 4-bit qua...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `PreTrainedModel`

Occurrences: 5

Context: ...f TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel  from ..utils import (     ACCELERATE_MIN_VERSION...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...nctools import cached_property from typing import TYPE_CHECKING, Optional, Union  from .base import HfQuantizer f...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...p_without_lm_head.values():                 raise ValueError(                     "Some modules are dispatched...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ackages = ["bitsandbytes", "accelerate"]      def __init__(self, quantization_config, **kwargs):         sup...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `_dequantize`

Occurrences: 1

Context: ...nable(self) -> bool:         return True      def _dequantize(self, model):         from ..integrations import ...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `_process_model_after_weight_loading`

Occurrences: 2

Context: ....quantizers.quantizer_bnb_8bit.Bnb8BitHfQuantizer._process_model_after_weight_loading with 8bit->4bit     def _process_model_after_weig...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `_process_model_before_weight_loading`

Occurrences: 2

Context: ....quantizers.quantizer_bnb_8bit.Bnb8BitHfQuantizer._process_model_before_weight_loading     def _process_model_before_weight_loading(    ...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `accelerate.utils`

Occurrences: 1

Context: ...pe: "torch.dtype") -> "torch.dtype":         from accelerate.utils import CustomDtype          if target_dtype != to...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `adjust_max_memory`

Occurrences: 2

Context: ....quantizers.quantizer_bnb_8bit.Bnb8BitHfQuantizer.adjust_max_memory     def adjust_max_memory(self, max_memory: dict[...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `adjust_target_dtype`

Occurrences: 1

Context: ...  "for more details. "                 )      def adjust_target_dtype(self, target_dtype: "torch.dtype") -> "torch.dtyp...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `bitsandbytes`

Occurrences: 11

Context: ...HfQuantizer):     """     4-bit quantization from bitsandbytes quantization method:         before loading: conv...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `bitsandbytes__`

Occurrences: 1

Context: ...      self.bnb_keys = [             f"quant_state.bitsandbytes__{self.quantization_config.bnb_4bit_quant_type}",  ...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `bnb_keys`

Occurrences: 6

Context: ...tate dict (on the params themselves)         self.bnb_keys = [             f"quant_state.bitsandbytes__{self...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ...lections import defaultdict from functools import cached_property from typing import TYPE_CHECKING, Optional, Union...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `collections`

Occurrences: 1

Context: ...issions and # limitations under the License. from collections import defaultdict from functools import cached_p...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `create_quantized_param`

Occurrences: 1

Context: ...             )         return param_name      def create_quantized_param(         self,         model: "PreTrainedModel", ...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `current_device`

Occurrences: 4

Context: ...e():                 device_map = {"": torch.cuda.current_device()}             elif is_torch_npu_available():    ...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `defaultdict`

Occurrences: 2

Context: ...ations under the License. from collections import defaultdict from functools import cached_property from typing...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `dequantize_and_replace`

Occurrences: 2

Context: ...(self, model):         from ..integrations import dequantize_and_replace          model = dequantize_and_replace(         ...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `device_map`

Occurrences: 24

Context: ...ckend_availability(raise_exception=True)          device_map = kwargs.get("device_map")         if (          ...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `device_map_without_lm_head`

Occurrences: 3

Context: ...t8_enable_fp32_cpu_offload         ):             device_map_without_lm_head = {                 key: device_map[key] for key ...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `from_prequantized`

Occurrences: 2

Context: ...t")                 new_value = bnb.nn.Params4bit.from_prequantized(                     data=weight,                ...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ... a custom `device_map` to "                     "`from_pretrained`. Check "                     "https://huggingfac...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `full_name`

Occurrences: 2

Context: ...   ):         import bitsandbytes as bnb          full_name = param_name          # update param name to get ...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `functools`

Occurrences: 1

Context: ...License. from collections import defaultdict from functools import cached_property from typing import TYPE_CH...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...m ..pytorch_utils import Conv1D  logger = logging.get_logger(__name__)   class Bnb4BitHfQuantizer(HfQuantizer)...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `get_module_from_name`

Occurrences: 3

Context: ... import HfQuantizer from .quantizers_utils import get_module_from_name   if TYPE_CHECKING:     from ..modeling_utils imp...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `get_modules_to_not_convert`

Occurrences: 1

Context: ...fload          self.modules_to_not_convert = self.get_modules_to_not_convert(             model, self.quantization_config.llm_...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `get_param_name`

Occurrences: 2

Context: ...e, bnb.nn.Linear4bit) and name != "bias"      def get_param_name(self, param_name: str) -> str:         """       ...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `is_accelerate_available`

Occurrences: 2

Context: ...TE_MIN_VERSION,     BITSANDBYTES_MIN_VERSION,     is_accelerate_available,     is_bitsandbytes_available,     is_torch_avai...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `is_available`

Occurrences: 1

Context: ... if device_map is None:             if torch.cuda.is_available():                 device_map = {"": torch.cuda.c...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `is_bitsandbytes_available`

Occurrences: 2

Context: ...TES_MIN_VERSION,     is_accelerate_available,     is_bitsandbytes_available,     is_torch_available,     is_torch_hpu_availab...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `is_bnb_supports_quant_storage_module`

Occurrences: 2

Context: ...        param_kwargs = {}                 if self.is_bnb_supports_quant_storage_module:                     param_kwargs["module"] = mod...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `is_serializable`

Occurrences: 2

Context: ... = True         model.is_4bit_serializable = self.is_serializable()         return model      def is_serializable(s...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ate_available,     is_bitsandbytes_available,     is_torch_available,     is_torch_hpu_available,     is_torch_npu_ava...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `is_torch_hpu_available`

Occurrences: 2

Context: ...tsandbytes_available,     is_torch_available,     is_torch_hpu_available,     is_torch_npu_available,     is_torch_xpu_ava...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `is_torch_npu_available`

Occurrences: 3

Context: ..._torch_available,     is_torch_hpu_available,     is_torch_npu_available,     is_torch_xpu_available,     logging, )   if ...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `is_torch_xpu_available`

Occurrences: 2

Context: ...ch_hpu_available,     is_torch_npu_available,     is_torch_xpu_available,     logging, )   if is_torch_available():     im...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `is_trainable`

Occurrences: 1

Context: ...   """         return True      @property     def is_trainable(self) -> bool:         return True      def _dequ...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `keys_on_cpu`

Occurrences: 3

Context: ...dict) and len(device_map.keys()) > 1:             keys_on_cpu = [key for key, value in device_map.items() if va...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `main_classes`

Occurrences: 1

Context: ..."https://huggingface.co/docs/transformers/main/en/main_classes/quantization#offload-between-cpu-and-gpu "       ...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `max_memory`

Occurrences: 4

Context: ...adjust_max_memory     def adjust_max_memory(self, max_memory: dict[str, Union[int, str]]) -> dict[str, Union[i...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...t_module_from_name   if TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel  from ..utils import (    ...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `module_name`

Occurrences: 7

Context: ..._name]         if self.pre_quantized:             module_name = param_name.rsplit(".", 1)[0]             # Save...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `modules_to_not_convert`

Occurrences: 8

Context: ...m_int8_skip_modules is not None:             self.modules_to_not_convert = self.quantization_config.llm_int8_skip_modules ...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `nested_absmax`

Occurrences: 1

Context: ..._double_quant:             self.bnb_keys.extend(["nested_absmax", "nested_quant_map"])      def validate_environm...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `nested_quant_map`

Occurrences: 1

Context: ...          self.bnb_keys.extend(["nested_absmax", "nested_quant_map"])      def validate_environment(self, *args, **k...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `new_value`

Occurrences: 9

Context: ...ce = f"npu:{target_device}"          # construct `new_value` for the module._parameters[tensor_name]         ...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `old_value`

Occurrences: 2

Context: ...    new_value = param_value.to("cpu")             old_value = getattr(module, tensor_name)              # Sup...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `param_kwargs`

Occurrences: 3

Context: ...name]) == len(self.bnb_keys) + 1:                 param_kwargs = {}                 if self.is_bnb_supports_quan...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `param_name`

Occurrences: 18

Context: ...eeds_quantization(self, model: "PreTrainedModel", param_name: str, **kwargs) -> bool:         import bitsandby...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `param_needs_quantization`

Occurrences: 1

Context: ...y(k.endswith(x) for x in self.bnb_keys)]      def param_needs_quantization(self, model: "PreTrainedModel", param_name: str, ...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `param_quant_stats`

Occurrences: 7

Context: ...re all gathered             if not hasattr(self, "param_quant_stats"):                 self.param_quant_stats = defau...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `param_value`

Occurrences: 3

Context: ...  self,         model: "PreTrainedModel",         param_value: "torch.Tensor",         param_name: str,        ...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `pre_quantized`

Occurrences: 2

Context: ... in ...weight.absmax.         """         if self.pre_quantized:             # We need to get the param name of q...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ...s_torch_available():     import torch      from ..pytorch_utils import Conv1D  logger = logging.get_logger(__name...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `quant_map`

Occurrences: 2

Context: ..._quant_type}",             "absmax",             "quant_map",         ]         if self.quantization_config.b...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `quant_state`

Occurrences: 4

Context: ...    from state dict, as usual; saves weights and `quant_state` components         loading:             need to ...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `quantization_config`

Occurrences: 15

Context: ...sandbytes", "accelerate"]      def __init__(self, quantization_config, **kwargs):         super().__init__(quantization...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `quantized_stats`

Occurrences: 1

Context: ...                 data=weight,                     quantized_stats=self.param_quant_stats[module_name],             ...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `quantizers_utils`

Occurrences: 1

Context: ...ional, Union  from .base import HfQuantizer from .quantizers_utils import get_module_from_name   if TYPE_CHECKING:  ...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `raise_exception`

Occurrences: 1

Context: ...bility          validate_bnb_backend_availability(raise_exception=True)          device_map = kwargs.get("device_ma...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `replace_with_bnb_linear`

Occurrences: 2

Context: ...kwargs,     ):         from ..integrations import replace_with_bnb_linear          llm_int8_enable_fp32_cpu_offload = self....

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `required_packages`

Occurrences: 1

Context: ...tion = True     requires_calibration = False      required_packages = ["bitsandbytes", "accelerate"]      def __init_...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `requires_calibration`

Occurrences: 1

Context: ...e     requires_parameters_quantization = True     requires_calibration = False      required_packages = ["bitsandbytes",...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `requires_grad`

Occurrences: 2

Context: ...ram_quant_stats[module_name],                     requires_grad=False,                     device=target_device, ...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `requires_parameters_quantization`

Occurrences: 1

Context: ...     """      use_keep_in_fp32_modules = True     requires_parameters_quantization = True     requires_calibration = False      requ...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `safe_serialization`

Occurrences: 1

Context: ...      return model      def is_serializable(self, safe_serialization=None):         return True      @cached_property ...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `source_cls`

Occurrences: 1

Context: ...ng when loading.             if issubclass(module.source_cls, Conv1D):                 new_value = new_value.T...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `state`

Occurrences: 2

Context: ...rst .cuda() call         saving:             from state dict, as usual; saves weights and `quant_state` c...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `target_device`

Occurrences: 6

Context: ... "torch.Tensor",         param_name: str,         target_device: "torch.device",         **kwargs,     ):        ...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `target_dtype`

Occurrences: 4

Context: ...             )      def adjust_target_dtype(self, target_dtype: "torch.dtype") -> "torch.dtype":         from ac...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `tensor_name`

Occurrences: 5

Context: ...= self.get_param_name(param_name)         module, tensor_name = get_module_from_name(model, param_name)        ...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `torch`

Occurrences: 17

Context: ... logging, )   if is_torch_available():     import torch      from ..pytorch_utils import Conv1D  logger =...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `torch_npu`

Occurrences: 1

Context: ...`torch.Tensor.to(<int num>)` is not supported by `torch_npu` (see this [issue](https://github.com/Ascend/pyto...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `transformers.quantizers.quantizer_bnb_8bit.Bnb8BitHfQuantizer._process_model_after_weight_loading`

Occurrences: 1

Context: ...fig = self.quantization_config      # Copied from transformers.quantizers.quantizer_bnb_8bit.Bnb8BitHfQuantizer._process_model_after_weight_loading with 8bit->4bit     def _process_model_after_weig...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `transformers.quantizers.quantizer_bnb_8bit.Bnb8BitHfQuantizer._process_model_before_weight_loading`

Occurrences: 1

Context: ...   )         return device_map      # Copied from transformers.quantizers.quantizer_bnb_8bit.Bnb8BitHfQuantizer._process_model_before_weight_loading     def _process_model_before_weight_loading(    ...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `transformers.quantizers.quantizer_bnb_8bit.Bnb8BitHfQuantizer.adjust_max_memory`

Occurrences: 1

Context: ...eters[tensor_name] = new_value      # Copied from transformers.quantizers.quantizer_bnb_8bit.Bnb8BitHfQuantizer.adjust_max_memory     def adjust_max_memory(self, max_memory: dict[...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `transformers.quantizers.quantizer_bnb_8bit.Bnb8BitHfQuantizer.update_dtype`

Occurrences: 1

Context: ...s()}         return max_memory      # Copied from transformers.quantizers.quantizer_bnb_8bit.Bnb8BitHfQuantizer.update_dtype     def update_dtype(self, dtype: "torch.dtype") ...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ltdict from functools import cached_property from typing import TYPE_CHECKING, Optional, Union  from .base...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `unexpected_keys`

Occurrences: 2

Context: ...INT4      def update_unexpected_keys(self, model, unexpected_keys: list[str]) -> list[str]:         return [k for k...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `update_device_map`

Occurrences: 1

Context: ...ype = torch.float16         return dtype      def update_device_map(self, device_map):         if device_map is None:...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `update_dtype`

Occurrences: 2

Context: ....quantizers.quantizer_bnb_8bit.Bnb8BitHfQuantizer.update_dtype     def update_dtype(self, dtype: "torch.dtype") ...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `update_unexpected_keys`

Occurrences: 1

Context: ...zation")         return CustomDtype.INT4      def update_unexpected_keys(self, model, unexpected_keys: list[str]) -> list[...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `validate_bnb_backend_availability`

Occurrences: 2

Context: ...            )          from ..integrations import validate_bnb_backend_availability          validate_bnb_backend_availability(raise_...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

### `validate_environment`

Occurrences: 1

Context: ...d(["nested_absmax", "nested_quant_map"])      def validate_environment(self, *args, **kwargs):         if not is_acceler...

[View in documentation](quantizer_bnb_4bit.py_docs.md)

