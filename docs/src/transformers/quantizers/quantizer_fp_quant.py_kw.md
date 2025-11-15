# Keywords: quantizer_fp_quant.py

**File**: `src/transformers/quantizers/quantizer_fp_quant.py`
**Keywords extracted**: 59

---

## Keyword Index

### `FPQuantHfQuantizer`

Occurrences: 1

Context: ...ch  logger = logging.get_logger(__name__)   class FPQuantHfQuantizer(HfQuantizer):     """     Quantizer for the FP-Qu...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `FPQuantLinear`

Occurrences: 5

Context: ...: str) -> list[str]:         from fp_quant import FPQuantLinear          fp_quant_names = {name for name, module ...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `HfQuantizer`

Occurrences: 2

Context: ...import TYPE_CHECKING, Optional  from .base import HfQuantizer from .quantizers_utils import get_module_from_nam...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `ImportError`

Occurrences: 2

Context: ...tion_config.pseudoquantization:             raise ImportError(                 "Using `fp_quant` with real quan...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...d not is_torch_xpu_available():             raise NotImplementedError(                 "FPQuant quantization is only su...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `PreTrainedModel`

Occurrences: 5

Context: ...f TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel  from ..utils import is_fp_quant_available, is_qu...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `QuantizationConfigMixin`

Occurrences: 2

Context: ..., logging from ..utils.quantization_config import QuantizationConfigMixin   if is_torch_available():     import torch  logg...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...limitations under the License. from typing import TYPE_CHECKING, Optional  from .base import HfQuantizer from .qu...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...tion_config.pseudoquantization:             raise ValueError(                 "You are attempting to load a FP...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...rue     required_packages = ["fp_quant"]      def __init__(self, quantization_config: QuantizationConfigMixi...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `_process_model_before_weight_loading`

Occurrences: 1

Context: ...e necessary         module.pre_forward()      def _process_model_before_weight_loading(         self,         model: "PreTrainedModel", ...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `adapt_fp_quant_config`

Occurrences: 2

Context: ...near          from ..integrations.fp_quant import adapt_fp_quant_config          replace_with_fp_quant_linear(           ...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `create_quantized_param`

Occurrences: 1

Context: ...torch.bfloat16`.")          return dtype      def create_quantized_param(         self,         model: "PreTrainedModel", ...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `device_map`

Occurrences: 9

Context: ...zation_config      def validate_environment(self, device_map, **kwargs):         if not torch.cuda.is_availabl...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `fp_quant`

Occurrences: 10

Context: ...is_qat_trainable = True     required_packages = ["fp_quant"]      def __init__(self, quantization_config: Qu...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `fp_quant_linear_config`

Occurrences: 1

Context: ...h_fp_quant_linear(             model,             fp_quant_linear_config=adapt_fp_quant_config(self.quantization_config), ...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `fp_quant_names`

Occurrences: 2

Context: ...      from fp_quant import FPQuantLinear          fp_quant_names = {name for name, module in model.named_modules()...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `full_key`

Occurrences: 2

Context: ....bias"):                 return False             full_key = f"{prefix}.{key}"             return any(name i...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...h_available():     import torch  logger = logging.get_logger(__name__)   class FPQuantHfQuantizer(HfQuantizer)...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `get_module_from_name`

Occurrences: 3

Context: ... import HfQuantizer from .quantizers_utils import get_module_from_name   if TYPE_CHECKING:     from ..modeling_utils imp...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `is_available`

Occurrences: 1

Context: ... device_map, **kwargs):         if not torch.cuda.is_available() and not is_torch_xpu_available():             r...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `is_fp_quant_available`

Occurrences: 2

Context: ...utils import PreTrainedModel  from ..utils import is_fp_quant_available, is_qutlass_available, is_torch_available, is_tor...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `is_qat_trainable`

Occurrences: 1

Context: ...e     requires_parameters_quantization = True     is_qat_trainable = True     required_packages = ["fp_quant"]      ...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `is_qutlass_available`

Occurrences: 2

Context: ...Model  from ..utils import is_fp_quant_available, is_qutlass_available, is_torch_available, is_torch_xpu_available, logg...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `is_serializable`

Occurrences: 1

Context: ..."             )         return trainable      def is_serializable(self, safe_serialization=None):         return Tr...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...port is_fp_quant_available, is_qutlass_available, is_torch_available, is_torch_xpu_available, logging from ..utils.qua...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `is_torch_xpu_available`

Occurrences: 2

Context: ...ilable, is_qutlass_available, is_torch_available, is_torch_xpu_available, logging from ..utils.quantization_config import ...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `is_trainable`

Occurrences: 1

Context: ...f not should_exclude(key)]      @property     def is_trainable(self, model: Optional["PreTrainedModel"] = None):...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `missing_keys`

Occurrences: 2

Context: ..._config      def update_missing_keys(self, model, missing_keys: list[str], prefix: str) -> list[str]:         fr...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...t_module_from_name   if TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel  from ..utils import is_fp...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `named_modules`

Occurrences: 1

Context: ... fp_quant_names = {name for name, module in model.named_modules() if isinstance(module, FPQuantLinear)}          ...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `param_name`

Occurrences: 7

Context: ...el",         param_value: "torch.Tensor",         param_name: str,         target_device: "torch.device",     ...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `param_needs_quantization`

Occurrences: 1

Context: ...serialization=None):         return True      def param_needs_quantization(self, model: "PreTrainedModel", param_name: str, ...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `param_value`

Occurrences: 4

Context: ...  self,         model: "PreTrainedModel",         param_value: "torch.Tensor",         param_name: str,        ...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `pre_forward`

Occurrences: 1

Context: ...ation and set None where necessary         module.pre_forward()      def _process_model_before_weight_loading( ...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `quantization_config`

Occurrences: 13

Context: ...ble, is_torch_xpu_available, logging from ..utils.quantization_config import QuantizationConfigMixin   if is_torch_avai...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `quantizers_utils`

Occurrences: 1

Context: ...NG, Optional  from .base import HfQuantizer from .quantizers_utils import get_module_from_name   if TYPE_CHECKING:  ...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `replace_with_fp_quant_linear`

Occurrences: 2

Context: ...    **kwargs,     ):         from fp_quant import replace_with_fp_quant_linear          from ..integrations.fp_quant import adap...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `required_packages`

Occurrences: 1

Context: ...antization = True     is_qat_trainable = True     required_packages = ["fp_quant"]      def __init__(self, quantizati...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `requires_calibration`

Occurrences: 1

Context: ...antization of full-precision models.     """      requires_calibration = False     requires_parameters_quantization = Tr...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ...   param_value.to(target_device),                 requires_grad=False,             )             module.weight = ...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `requires_parameters_quantization`

Occurrences: 1

Context: ...ls.     """      requires_calibration = False     requires_parameters_quantization = True     is_qat_trainable = True     required_p...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `safe_serialization`

Occurrences: 1

Context: ...  return trainable      def is_serializable(self, safe_serialization=None):         return True      def param_needs_q...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `should_exclude`

Occurrences: 2

Context: ...f isinstance(module, FPQuantLinear)}          def should_exclude(key: str) -> bool:             if key.endswith("....

[View in documentation](quantizer_fp_quant.py_docs.md)

### `store_master_weights`

Occurrences: 6

Context: ... module holds either:         #  * `weight` when `store_master_weights=True`         #  * `qweight` and `scales` when `s...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `target_device`

Occurrences: 5

Context: ... "torch.Tensor",         param_name: str,         target_device: "torch.device",         **kwargs,     ):        ...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `tensor_name`

Occurrences: 2

Context: ...om fp_quant import FPQuantLinear          module, tensor_name = get_module_from_name(model, param_name)        ...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `torch`

Occurrences: 13

Context: ...ConfigMixin   if is_torch_available():     import torch  logger = logging.get_logger(__name__)   class FP...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import TYPE_CHECKING, Optional  from .base import...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `update_dtype`

Occurrences: 1

Context: ...vice from the device_map."             )      def update_dtype(self, dtype: "torch.dtype") -> "torch.dtype":    ...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `update_missing_keys`

Occurrences: 1

Context: ...zation_config = self.quantization_config      def update_missing_keys(self, model, missing_keys: list[str], prefix: str...

[View in documentation](quantizer_fp_quant.py_docs.md)

### `validate_environment`

Occurrences: 1

Context: ...uantization_config = quantization_config      def validate_environment(self, device_map, **kwargs):         if not torch...

[View in documentation](quantizer_fp_quant.py_docs.md)

