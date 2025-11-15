# Keywords: quantizer_fbgemm_fp8.py

**File**: `src/transformers/quantizers/quantizer_fbgemm_fp8.py`
**Keywords extracted**: 86

---

## Keyword Index

### `FbgemmFp8HfQuantizer`

Occurrences: 1

Context: ...h   logger = logging.get_logger(__name__)   class FbgemmFp8HfQuantizer(HfQuantizer):     """     FP8 quantization using ...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `FbgemmFp8Linear`

Occurrences: 6

Context: ...args) -> bool:         from ..integrations import FbgemmFp8Linear, FbgemmFp8Llama4TextExperts          module, tens...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `HfQuantizer`

Occurrences: 2

Context: ...import TYPE_CHECKING, Optional  from .base import HfQuantizer   if TYPE_CHECKING:     from ..modeling_utils imp...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `ImportError`

Occurrences: 3

Context: ...   if not is_torch_available():             raise ImportError(                 "Using fbgemm fp8 quantization r...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `InstallationInstructions`

Occurrences: 1

Context: ...https://pytorch.org/FBGEMM/fbgemm_gpu-development/InstallationInstructions.html#fbgemm-gpu-install-libraries"             ) ...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `PreTrainedModel`

Occurrences: 4

Context: ...f TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel  from ..utils import is_accelerate_available, is_...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ... not torch.cuda.is_available():             raise RuntimeError("Using FP8 quantized models with fbgemm kernels r...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...limitations under the License. from typing import TYPE_CHECKING, Optional  from .base import HfQuantizer   if TYP...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...apability         if major < 9:             raise ValueError(                 "FP8 quantized models is only su...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..._packages = ["fbgemm-gpu", "accelerate"]      def __init__(self, quantization_config, **kwargs):         sup...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `_process_model_before_weight_loading`

Occurrences: 1

Context: ...(target_device))          del param_name      def _process_model_before_weight_loading(         self,         model: "PreTrainedModel", ...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `base_model_tp_plan`

Occurrences: 2

Context: ...ot None:                 config.get_text_config().base_model_tp_plan = text_plan             else:                 con...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `compute_capability`

Occurrences: 2

Context: ...els with fbgemm kernels requires a GPU")          compute_capability = torch.cuda.get_device_capability()         majo...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `create_quantized_param`

Occurrences: 1

Context: ...        return True         return False      def create_quantized_param(         self,         model: "PreTrainedModel", ...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `device_map`

Occurrences: 10

Context: ...ability >= 9.0 (e.g H100)"             )          device_map = kwargs.get("device_map")         if device_map ...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `down_proj`

Occurrences: 5

Context: ...iginal_shape[1])             elif tensor_name == "down_proj":                 # Process each expert separatel...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `down_proj_scale`

Occurrences: 1

Context: ...r_name == "gate_up_proj_scale" or tensor_name == "down_proj_scale":                     raise ValueError("Expect un...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `fbgemm_gpu`

Occurrences: 1

Context: ...library by following : https://pytorch.org/FBGEMM/fbgemm_gpu-development/InstallationInstructions.html#fbgemm-...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `feed_forward`

Occurrences: 15

Context: ...we don't need to add it                 "layers.*.feed_forward.shared_expert.gate_proj.weight": "local_colwise",...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `flattened_param`

Occurrences: 4

Context: ...al_shape = transposed_param.shape                 flattened_param = transposed_param.reshape(-1, original_shape[-1]...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `gate_proj`

Occurrences: 4

Context: ...             "layers.*.feed_forward.shared_expert.gate_proj.weight": "local_colwise",                 "layers...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `gate_up_proj`

Occurrences: 3

Context: ...lama4TextExperts):             if tensor_name == "gate_up_proj":                 # Process each expert separatel...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `gate_up_proj_scale`

Occurrences: 2

Context: ...me == "bias"):                 if tensor_name == "gate_up_proj_scale" or tensor_name == "down_proj_scale":            ...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `get_device_capability`

Occurrences: 1

Context: ... a GPU")          compute_capability = torch.cuda.get_device_capability()         major, minor = compute_capability      ...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._available():     import torch   logger = logging.get_logger(__name__)   class FbgemmFp8HfQuantizer(HfQuantize...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `get_module_from_name`

Occurrences: 3

Context: ..._available, logging from .quantizers_utils import get_module_from_name   if is_torch_available():     import torch   log...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `get_modules_to_not_convert`

Occurrences: 1

Context: ...p_plan         self.modules_to_not_convert = self.get_modules_to_not_convert(             model, self.quantization_config.modu...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `get_text_config`

Occurrences: 2

Context: ...cal_colwise",             }             if config.get_text_config() is not None:                 config.get_text_co...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ...lel plan for layernorms                 "layers.*.input_layernorm.weight": "sequence_parallel",                 "la...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `is_accelerate_available`

Occurrences: 2

Context: ...utils import PreTrainedModel  from ..utils import is_accelerate_available, is_fbgemm_gpu_available, is_torch_available, log...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `is_available`

Occurrences: 1

Context: ...erate`)"             )          if not torch.cuda.is_available():             raise RuntimeError("Using FP8 quan...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `is_fbgemm_gpu_available`

Occurrences: 2

Context: ...del  from ..utils import is_accelerate_available, is_fbgemm_gpu_available, is_torch_available, logging from .quantizers_uti...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `is_serializable`

Occurrences: 1

Context: ...    return config          return config      def is_serializable(self, safe_serialization=None):         return Tr...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...is_accelerate_available, is_fbgemm_gpu_available, is_torch_available, logging from .quantizers_utils import get_module...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `is_trainable`

Occurrences: 1

Context: ...None):         return True      @property     def is_trainable(self) -> bool:         return False ...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...cal_colwise",                 "layers.*.self_attn.k_proj.weight": "local_colwise",                 "layers...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `local_colwise`

Occurrences: 21

Context: ...          # We are using a different tp plan with local_colwise and local_rowwise for the attention because fbgem...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `local_packed_rowwise`

Occurrences: 3

Context: ...                # For Fused implementation we use local_packed_rowwise for the gate_up_proj, and the same for the packed...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `local_rowwise`

Occurrences: 7

Context: ... using a different tp plan with local_colwise and local_rowwise for the attention because fbgemm operations canno...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `missing_keys`

Occurrences: 3

Context: ..._config      def update_missing_keys(self, model, missing_keys: list[str], prefix: str) -> list[str]:         fr...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...import HfQuantizer   if TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel  from ..utils import is_ac...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `modules_to_not_convert`

Occurrences: 4

Context: ...ar          tp_plan = model._tp_plan         self.modules_to_not_convert = self.get_modules_to_not_convert(             mo...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `named_modules`

Occurrences: 1

Context: ...ssing_keys = []         for name, module in model.named_modules():             if isinstance(module, (FbgemmFp8Li...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `new_value`

Occurrences: 8

Context: ...shape back to original dimensions                 new_value = new_value_flat.reshape(original_shape)         ...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `new_value_flat`

Occurrences: 4

Context: ...ing per row instead of per column                 new_value_flat, weight_scale_flat = torch.ops.fbgemm.quantize_fp...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `not_missing_keys`

Occurrences: 3

Context: ...emmFp8Linear, FbgemmFp8Llama4TextExperts          not_missing_keys = []         for name, module in model.named_modu...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...cal_colwise",                 "layers.*.self_attn.o_proj.weight": "local_rowwise",                 "layers...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `original_shape`

Occurrences: 10

Context: ... # Reshape to 2D for quantization                 original_shape = transposed_param.shape                 flattene...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `param_name`

Occurrences: 5

Context: ...eeds_quantization(self, model: "PreTrainedModel", param_name: str, **kwargs) -> bool:         from ..integrati...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `param_needs_quantization`

Occurrences: 1

Context: ...at16"             )         return dtype      def param_needs_quantization(self, model: "PreTrainedModel", param_name: str, ...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `param_value`

Occurrences: 5

Context: ...  self,         model: "PreTrainedModel",         param_value: "torch.Tensor",         param_name: str,        ...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `post_attention_layernorm`

Occurrences: 1

Context: ...": "sequence_parallel",                 "layers.*.post_attention_layernorm.weight": "sequence_parallel",                 "no...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `pre_quantized`

Occurrences: 7

Context: ...t None:             if (                 not self.pre_quantized                 and isinstance(device_map, dict) ...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...sing dtensors                 "layers.*.self_attn.q_proj.weight": "local_colwise",                 "layers...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `quantization_config`

Occurrences: 9

Context: ...bgemm-gpu", "accelerate"]      def __init__(self, quantization_config, **kwargs):         super().__init__(quantization...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `quantizers_utils`

Occurrences: 1

Context: ..._gpu_available, is_torch_available, logging from .quantizers_utils import get_module_from_name   if is_torch_availab...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `replace_with_fbgemm_fp8_linear`

Occurrences: 2

Context: ...kwargs,     ):         from ..integrations import replace_with_fbgemm_fp8_linear          tp_plan = model._tp_plan         self.mo...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `required_packages`

Occurrences: 1

Context: ...tion = True     requires_calibration = False      required_packages = ["fbgemm-gpu", "accelerate"]      def __init__(...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `requires_calibration`

Occurrences: 1

Context: ...      requires_parameters_quantization = True     requires_calibration = False      required_packages = ["fbgemm-gpu", "...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `requires_parameters_quantization`

Occurrences: 1

Context: ...P8 quantization using fbgemm kernels     """      requires_parameters_quantization = True     requires_calibration = False      requ...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `safe_serialization`

Occurrences: 1

Context: ...     return config      def is_serializable(self, safe_serialization=None):         return True      @property     def...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `self_attn`

Occurrences: 8

Context: ...       # using dtensors                 "layers.*.self_attn.q_proj.weight": "local_colwise",                 ...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `sequence_parallel`

Occurrences: 4

Context: ...tn": "gather",                 # We keep the same sequence_parallel plan for layernorms                 "layers.*.inp...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `shared_expert`

Occurrences: 5

Context: ... to add it                 "layers.*.feed_forward.shared_expert.gate_proj.weight": "local_colwise",              ...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `target_device`

Occurrences: 4

Context: ... "torch.Tensor",         param_name: str,         target_device: "torch.device",         **kwargs,     ):        ...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `tensor_name`

Occurrences: 15

Context: ...near, FbgemmFp8Llama4TextExperts          module, tensor_name = get_module_from_name(model, param_name)        ...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `text_plan`

Occurrences: 3

Context: ...Llama4" in config.__class__.__name__:             text_plan = {                 # We are using a different tp...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `torch`

Occurrences: 23

Context: ...e_from_name   if is_torch_available():     import torch   logger = logging.get_logger(__name__)   class F...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `tp_plan`

Occurrences: 3

Context: ...ns import replace_with_fbgemm_fp8_linear          tp_plan = model._tp_plan         self.modules_to_not_conv...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `transposed_param`

Occurrences: 6

Context: ...se the second and third dimension                 transposed_param = param_value.transpose(1, 2)                  # ...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import TYPE_CHECKING, Optional  from .base import...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `up_proj`

Occurrences: 4

Context: ...             "layers.*.feed_forward.shared_expert.up_proj.weight": "local_colwise",                 "layers...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `update_dtype`

Occurrences: 1

Context: ... from the device_map."                 )      def update_dtype(self, dtype: "torch.dtype") -> "torch.dtype":    ...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `update_missing_keys`

Occurrences: 1

Context: ...zation_config = self.quantization_config      def update_missing_keys(self, model, missing_keys: list[str], prefix: str...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `update_tp_plan`

Occurrences: 1

Context: ...ssing_keys if k not in not_missing_keys]      def update_tp_plan(self, config):         if "Llama4" in config.__cl...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...cal_colwise",                 "layers.*.self_attn.v_proj.weight": "local_colwise",                 "layers...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `validate_environment`

Occurrences: 1

Context: ...uantization_config = quantization_config      def validate_environment(self, *args, **kwargs):         if not is_torch_a...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...        if device_map is None:             logger.warning_once(                 "You have loaded an FP8 model on...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `weight_scale`

Occurrences: 16

Context: ...         else:                 if tensor_name == "weight_scale":                     raise ValueError("Expect un...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

### `weight_scale_flat`

Occurrences: 4

Context: ...ead of per column                 new_value_flat, weight_scale_flat = torch.ops.fbgemm.quantize_fp8_per_row(flattened...

[View in documentation](quantizer_fbgemm_fp8.py_docs.md)

