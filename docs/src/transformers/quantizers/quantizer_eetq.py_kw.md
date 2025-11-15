# Keywords: quantizer_eetq.py

**File**: `src/transformers/quantizers/quantizer_eetq.py`
**Keywords extracted**: 56

---

## Keyword Index

### `EETQ`

Occurrences: 10

Context: ...HfQuantizer):     """     8-bit quantization from EETQ quantization method:         before loading: conv...

[View in documentation](quantizer_eetq.py_docs.md)

### `EetqHfQuantizer`

Occurrences: 1

Context: ...h   logger = logging.get_logger(__name__)   class EetqHfQuantizer(HfQuantizer):     """     8-bit quantization from...

[View in documentation](quantizer_eetq.py_docs.md)

### `EetqLinear`

Occurrences: 4

Context: ... str, **kwargs) -> bool:         from eetq import EetqLinear          module, tensor_name = get_module_from_na...

[View in documentation](quantizer_eetq.py_docs.md)

### `FuXi`

Occurrences: 2

Context: ...version of eetq from : https://github.com/NetEase-FuXi/EETQ"             )          try:             imp...

[View in documentation](quantizer_eetq.py_docs.md)

### `HfQuantizer`

Occurrences: 2

Context: ...import TYPE_CHECKING, Optional  from .base import HfQuantizer   if TYPE_CHECKING:     from ..modeling_utils imp...

[View in documentation](quantizer_eetq.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](quantizer_eetq.py_docs.md)

### `ImportError`

Occurrences: 4

Context: ...    if not is_eetq_available():             raise ImportError(                 "Using `eetq` 8-bit quantization...

[View in documentation](quantizer_eetq.py_docs.md)

### `NetEase`

Occurrences: 2

Context: ... latest version of eetq from : https://github.com/NetEase-FuXi/EETQ"             )          try:           ...

[View in documentation](quantizer_eetq.py_docs.md)

### `PreTrainedModel`

Occurrences: 4

Context: ...f TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel  from ..utils import is_accelerate_available, is_...

[View in documentation](quantizer_eetq.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ... not torch.cuda.is_available():             raise RuntimeError("No GPU found. A GPU is needed for quantization."...

[View in documentation](quantizer_eetq.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...limitations under the License. from typing import TYPE_CHECKING, Optional  from .base import HfQuantizer   if TYP...

[View in documentation](quantizer_eetq.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...k" in device_map.values()):                 raise ValueError(                     "You are attempting to load ...

[View in documentation](quantizer_eetq.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...quired_packages = ["eetq", "accelerate"]      def __init__(self, quantization_config, **kwargs):         sup...

[View in documentation](quantizer_eetq.py_docs.md)

### `_process_model_before_weight_loading`

Occurrences: 1

Context: ...scales", weight_scale.to(target_device))      def _process_model_before_weight_loading(         self,         model: "PreTrainedModel", ...

[View in documentation](quantizer_eetq.py_docs.md)

### `create_quantized_param`

Occurrences: 1

Context: ...        return True         return False      def create_quantized_param(         self,         model: "PreTrainedModel", ...

[View in documentation](quantizer_eetq.py_docs.md)

### `device_map`

Occurrences: 9

Context: ...und. A GPU is needed for quantization.")          device_map = kwargs.get("device_map")         if device_map ...

[View in documentation](quantizer_eetq.py_docs.md)

### `eetq`

Occurrences: 9

Context: ...es_calibration = False      required_packages = ["eetq", "accelerate"]      def __init__(self, quantizat...

[View in documentation](quantizer_eetq.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._available():     import torch   logger = logging.get_logger(__name__)   class EetqHfQuantizer(HfQuantizer):  ...

[View in documentation](quantizer_eetq.py_docs.md)

### `get_module_from_name`

Occurrences: 3

Context: ..._available, logging from .quantizers_utils import get_module_from_name   if is_torch_available():     import torch   log...

[View in documentation](quantizer_eetq.py_docs.md)

### `get_modules_to_not_convert`

Occurrences: 1

Context: ...inear          self.modules_to_not_convert = self.get_modules_to_not_convert(             model, self.quantization_config.modu...

[View in documentation](quantizer_eetq.py_docs.md)

### `is_accelerate_available`

Occurrences: 2

Context: ...utils import PreTrainedModel  from ..utils import is_accelerate_available, is_eetq_available, is_torch_available, logging f...

[View in documentation](quantizer_eetq.py_docs.md)

### `is_available`

Occurrences: 1

Context: ...install accelerate`)")          if not torch.cuda.is_available():             raise RuntimeError("No GPU found. ...

[View in documentation](quantizer_eetq.py_docs.md)

### `is_eetq_available`

Occurrences: 2

Context: ...del  from ..utils import is_accelerate_available, is_eetq_available, is_torch_available, logging from .quantizers_uti...

[View in documentation](quantizer_eetq.py_docs.md)

### `is_serializable`

Occurrences: 1

Context: ...zation_config = self.quantization_config      def is_serializable(self, safe_serialization=None):         return Tr...

[View in documentation](quantizer_eetq.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...mport is_accelerate_available, is_eetq_available, is_torch_available, logging from .quantizers_utils import get_module...

[View in documentation](quantizer_eetq.py_docs.md)

### `is_trainable`

Occurrences: 1

Context: ...None):         return True      @property     def is_trainable(self) -> bool:         return True ...

[View in documentation](quantizer_eetq.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...import HfQuantizer   if TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel  from ..utils import is_ac...

[View in documentation](quantizer_eetq.py_docs.md)

### `modules_to_not_convert`

Occurrences: 4

Context: ...ons import replace_with_eetq_linear          self.modules_to_not_convert = self.get_modules_to_not_convert(             mo...

[View in documentation](quantizer_eetq.py_docs.md)

### `new_value`

Occurrences: 2

Context: ...= get_module_from_name(model, param_name)         new_value, weight_scale = quantize_and_preprocess_weights(p...

[View in documentation](quantizer_eetq.py_docs.md)

### `param_name`

Occurrences: 4

Context: ...eeds_quantization(self, model: "PreTrainedModel", param_name: str, **kwargs) -> bool:         from eetq import...

[View in documentation](quantizer_eetq.py_docs.md)

### `param_needs_quantization`

Occurrences: 1

Context: ...ciency with EETQ.")         return dtype      def param_needs_quantization(self, model: "PreTrainedModel", param_name: str, ...

[View in documentation](quantizer_eetq.py_docs.md)

### `param_value`

Occurrences: 3

Context: ...  self,         model: "PreTrainedModel",         param_value: "torch.Tensor",         param_name: str,        ...

[View in documentation](quantizer_eetq.py_docs.md)

### `pre_quantized`

Occurrences: 4

Context: ...instance(module, EetqLinear):             if self.pre_quantized or tensor_name == "bias":                 return ...

[View in documentation](quantizer_eetq.py_docs.md)

### `quantization_config`

Occurrences: 9

Context: ... = ["eetq", "accelerate"]      def __init__(self, quantization_config, **kwargs):         super().__init__(quantization...

[View in documentation](quantizer_eetq.py_docs.md)

### `quantize_and_preprocess_weights`

Occurrences: 2

Context: ...args,     ):         from eetq import EetqLinear, quantize_and_preprocess_weights          module, tensor_name = get_module_from_na...

[View in documentation](quantizer_eetq.py_docs.md)

### `quantizers_utils`

Occurrences: 1

Context: ...eetq_available, is_torch_available, logging from .quantizers_utils import get_module_from_name   if is_torch_availab...

[View in documentation](quantizer_eetq.py_docs.md)

### `replace_with_eetq_linear`

Occurrences: 2

Context: ...kwargs,     ):         from ..integrations import replace_with_eetq_linear          self.modules_to_not_convert = self.get_m...

[View in documentation](quantizer_eetq.py_docs.md)

### `required_packages`

Occurrences: 1

Context: ...tion = True     requires_calibration = False      required_packages = ["eetq", "accelerate"]      def __init__(self, ...

[View in documentation](quantizer_eetq.py_docs.md)

### `requires_calibration`

Occurrences: 1

Context: ...      requires_parameters_quantization = True     requires_calibration = False      required_packages = ["eetq", "accele...

[View in documentation](quantizer_eetq.py_docs.md)

### `requires_parameters_quantization`

Occurrences: 1

Context: ...itLt into 8bit at first .cuda() call     """      requires_parameters_quantization = True     requires_calibration = False      requ...

[View in documentation](quantizer_eetq.py_docs.md)

### `safe_serialization`

Occurrences: 1

Context: ...uantization_config      def is_serializable(self, safe_serialization=None):         return True      @property     def...

[View in documentation](quantizer_eetq.py_docs.md)

### `shard_checkpoint`

Occurrences: 2

Context: ...       except ImportError as exc:             if "shard_checkpoint" in str(exc):                 # EETQ 1.0.0 is cur...

[View in documentation](quantizer_eetq.py_docs.md)

### `target_device`

Occurrences: 3

Context: ... "torch.Tensor",         param_name: str,         target_device: "torch.device",         **kwargs,     ):        ...

[View in documentation](quantizer_eetq.py_docs.md)

### `tensor_name`

Occurrences: 7

Context: ...     from eetq import EetqLinear          module, tensor_name = get_module_from_name(model, param_name)        ...

[View in documentation](quantizer_eetq.py_docs.md)

### `torch`

Occurrences: 12

Context: ...e_from_name   if is_torch_available():     import torch   logger = logging.get_logger(__name__)   class E...

[View in documentation](quantizer_eetq.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import TYPE_CHECKING, Optional  from .base import...

[View in documentation](quantizer_eetq.py_docs.md)

### `update_dtype`

Occurrences: 1

Context: ... from the device_map."                 )      def update_dtype(self, dtype: "torch.dtype") -> "torch.dtype":    ...

[View in documentation](quantizer_eetq.py_docs.md)

### `validate_environment`

Occurrences: 1

Context: ...uantization_config = quantization_config      def validate_environment(self, *args, **kwargs):         if not is_eetq_av...

[View in documentation](quantizer_eetq.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...        if device_map is None:             logger.warning_once(                 "You have loaded an EETQ model o...

[View in documentation](quantizer_eetq.py_docs.md)

### `weight_scale`

Occurrences: 4

Context: ...e_from_name(model, param_name)         new_value, weight_scale = quantize_and_preprocess_weights(param_value)   ...

[View in documentation](quantizer_eetq.py_docs.md)

### `weight_scales`

Occurrences: 1

Context: ..._value.to(target_device)         module.register("weight_scales", weight_scale.to(target_device))      def _proce...

[View in documentation](quantizer_eetq.py_docs.md)

