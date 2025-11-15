# Keywords: quantizer_mxfp4.py

**File**: `src/transformers/quantizers/quantizer_mxfp4.py`
**Keywords extracted**: 111

---

## Keyword Index

### `FlexCtx`

Occurrences: 3

Context: ...kernels_hub)                     PrecisionConfig, FlexCtx, InFlexData = (                         triton_ke...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `GptOssConfig`

Occurrences: 2

Context: ...    def update_tp_plan(self, config):         if "GptOssConfig" in config.__class__.__name__:             if get...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `GptOssExperts`

Occurrences: 4

Context: ...    from ..models.gpt_oss.modeling_gpt_oss import GptOssExperts          # if we are dequantizing, the model does...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `HfQuantizer`

Occurrences: 2

Context: ...import TYPE_CHECKING, Optional  from .base import HfQuantizer   if TYPE_CHECKING:     from ..modeling_utils imp...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `ImportError`

Occurrences: 4

Context: ...els-community/triton_kernels")             except ImportError:                 raise ImportError("kernels packa...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `InFlexData`

Occurrences: 3

Context: ...ub)                     PrecisionConfig, FlexCtx, InFlexData = (                         triton_kernels_hub.ma...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `Mxfp4GptOssExperts`

Occurrences: 9

Context: ...args) -> bool:         from ..integrations import Mxfp4GptOssExperts         from ..models.gpt_oss.modeling_gpt_oss im...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `Mxfp4HfQuantizer`

Occurrences: 1

Context: ...ogger(__name__) triton_kernels_hub = None   class Mxfp4HfQuantizer(HfQuantizer):     """     FP4 quantization using ...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `PreTrainedModel`

Occurrences: 6

Context: ...f TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel  from ..utils import (     is_accelerate_availabl...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `PrecisionConfig`

Occurrences: 3

Context: ...am_value, triton_kernels_hub)                     PrecisionConfig, FlexCtx, InFlexData = (                         ...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ...   return             else:                 raise RuntimeError("Quantizing a model using MXFP4 requires a GPU") ...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...limitations under the License. from typing import TYPE_CHECKING, Optional  from .base import HfQuantizer   if TYP...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ... this case so we raise an error             raise ValueError(                 "MXFP4 quantization is only supp...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...      required_packages = ["accelerate"]      def __init__(self, quantization_config, **kwargs):         sup...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `_lazy_import_kernels`

Occurrences: 4

Context: ...g         self.triton_kernels_hub = None      def _lazy_import_kernels(self):         """Lazy import and initialize kern...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `_process_model_after_weight_loading`

Occurrences: 1

Context: ...   **shard_kwargs,                     )      def _process_model_after_weight_loading(self, model: "PreTrainedModel", **kwargs):       ...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `_process_model_before_weight_loading`

Occurrences: 1

Context: ...nd(key)         return new_expected_keys      def _process_model_before_weight_loading(         self,         model: "PreTrainedModel", ...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `base_model_ep_plan`

Occurrences: 2

Context: ...class__.__name__:             if getattr(config, "base_model_ep_plan", None) is not None:                 config.base_...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `base_model_tp_plan`

Occurrences: 2

Context: ...class__.__name__:             if getattr(config, "base_model_tp_plan", None) is not None:                 config.base_...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `casting_dtype`

Occurrences: 4

Context: ...pty_param = kwargs.get("empty_param")             casting_dtype = kwargs.get("casting_dtype")             to_cont...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `checkpoint_keys`

Occurrences: 1

Context: ...del: "PreTrainedModel", expected_keys: list[str], checkpoint_keys: list[str]):         # Replace expected_keys for ...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `compute_capability`

Occurrences: 2

Context: ... is_kernels_available()         else:             compute_capability = torch.cuda.get_device_capability()             ...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `create_quantized_param`

Occurrences: 1

Context: ...        return True         return False      def create_quantized_param(         self,         model: "PreTrainedModel", ...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `device_map`

Occurrences: 11

Context: ...             self._lazy_import_kernels()          device_map = kwargs.get("device_map")         if device_map ...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `device_mesh`

Occurrences: 4

Context: ...            rank = kwargs.get("rank")             device_mesh = kwargs.get("device_mesh")             if ("bloc...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `down_proj`

Occurrences: 11

Context: ...les, and blocks only params like gate_up_proj and down_proj so we need to handle this case differently       ...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `down_proj_bias`

Occurrences: 1

Context: ...antize         ):             if tensor_name in ["down_proj_bias", "gate_up_proj_bias"]:                 return Fa...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `down_proj_blocks`

Occurrences: 8

Context: ...ams going here are either gate_up_proj_blocks, or down_proj_blocks, or gate_up_proj_scales, or down_proj_scales     ...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `down_proj_precision_config`

Occurrences: 2

Context: ...down_proj_scales"] = (                     module.down_proj_precision_config.weight_scale.storage.layout.unswizzle_data(      ...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `down_proj_scales`

Occurrences: 5

Context: ..., or down_proj_blocks, or gate_up_proj_scales, or down_proj_scales         else:             #  This is when loading...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `dq_param_name`

Occurrences: 3

Context: ...tization_config.dequantize:                     # dq_param_name is the name of the parameter without the blocks o...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `empty_cache`

Occurrences: 2

Context: ...torch.cuda.is_available():             torch.cuda.empty_cache()         elif torch.xpu.is_available():         ...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `empty_param`

Occurrences: 4

Context: ...tized model (blocks and scales exist)             empty_param = kwargs.get("empty_param")             casting_d...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `expected_keys`

Occurrences: 3

Context: ...ate_expected_keys(self, model: "PreTrainedModel", expected_keys: list[str], checkpoint_keys: list[str]):         ...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `flex_ctx`

Occurrences: 1

Context: ...       PrecisionConfig(weight_scale=weight_scale, flex_ctx=FlexCtx(rhs_data=InFlexData())),                 ...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...ntization_config=Mxfp4Config(dequantize=True) to .from_pretrained()"         )         return False ...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `gate_up_proj`

Occurrences: 12

Context: ... doesn't have scales, and blocks only params like gate_up_proj and down_proj so we need to handle this case diff...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `gate_up_proj_bias`

Occurrences: 1

Context: ...            if tensor_name in ["down_proj_bias", "gate_up_proj_bias"]:                 return False             retur...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `gate_up_proj_blocks`

Occurrences: 8

Context: ...les")          # The params going here are either gate_up_proj_blocks, or down_proj_blocks, or gate_up_proj_scales, or ...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `gate_up_proj_precision_config`

Occurrences: 2

Context: ...e_up_proj_scales"] = (                     module.gate_up_proj_precision_config.weight_scale.storage.layout.unswizzle_data(      ...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `gate_up_proj_scales`

Occurrences: 5

Context: ...ther gate_up_proj_blocks, or down_proj_blocks, or gate_up_proj_scales, or down_proj_scales         else:             # ...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `get_device_capability`

Occurrences: 1

Context: ...else:             compute_capability = torch.cuda.get_device_capability()             gpu_is_supported = compute_capabili...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `get_kernel`

Occurrences: 2

Context: ...         try:                 from kernels import get_kernel                  self.triton_kernels_hub = get_ke...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...h_available():     import torch  logger = logging.get_logger(__name__) triton_kernels_hub = None   class Mxfp4...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `get_module_from_name`

Occurrences: 6

Context: ...ble,     logging, ) from .quantizers_utils import get_module_from_name   if is_torch_available():     import torch  logg...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `get_modules_to_not_convert`

Occurrences: 1

Context: ...inear          self.modules_to_not_convert = self.get_modules_to_not_convert(             model, self.quantization_config.modu...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `get_param_name`

Occurrences: 1

Context: ...                 )         return config      def get_param_name(self, param_name: str) -> str:         if self.qu...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `get_state_dict_and_metadata`

Occurrences: 1

Context: ..._proj_blocks")         return param_name      def get_state_dict_and_metadata(self, model, safe_serialization: bool = False):  ...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `gpt_oss`

Occurrences: 2

Context: ...s import Mxfp4GptOssExperts         from ..models.gpt_oss.modeling_gpt_oss import GptOssExperts          # ...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `gpu_is_supported`

Occurrences: 4

Context: ...         if torch.xpu.is_available():             gpu_is_supported = True             kernels_available = is_triton_...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `grouped_gemm`

Occurrences: 8

Context: ...     "layers.*.mlp.experts.gate_up_proj_blocks": "grouped_gemm",                         "layers.*.mlp.experts.g...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `hidden_size`

Occurrences: 3

Context: ...tr(model.config, "num_local_experts", 32)         hidden_size = getattr(model.config, "hidden_size", 2880)     ...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `is_accelerate_available`

Occurrences: 2

Context: ...import PreTrainedModel  from ..utils import (     is_accelerate_available,     is_kernels_available,     is_torch_available...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `is_available`

Occurrences: 5

Context: ...e:             return          if not (torch.cuda.is_available() or torch.xpu.is_available()):             if se...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `is_kernels_available`

Occurrences: 3

Context: .....utils import (     is_accelerate_available,     is_kernels_available,     is_torch_available,     is_triton_available,...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `is_serializable`

Occurrences: 1

Context: ...= {}         return state_dict, metadata      def is_serializable(self, safe_serialization=None):         return Tr...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...celerate_available,     is_kernels_available,     is_torch_available,     is_triton_available,     logging, ) from .qu...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `is_trainable`

Occurrences: 1

Context: ...None):         return True      @property     def is_trainable(self) -> bool:         logger.warning_once(      ...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `is_triton_available`

Occurrences: 3

Context: ...is_kernels_available,     is_torch_available,     is_triton_available,     logging, ) from .quantizers_utils import get...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `kernels`

Occurrences: 11

Context: ...tizer):     """     FP4 quantization using fbgemm kernels     """      requires_parameters_quantization = T...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `kernels_available`

Occurrences: 4

Context: ...:             gpu_is_supported = True             kernels_available = is_triton_available("3.5.0") and is_kernels_ava...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `matmul_ogs`

Occurrences: 3

Context: ...ta = (                         triton_kernels_hub.matmul_ogs.PrecisionConfig,                         triton_k...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `missing_keys`

Occurrences: 3

Context: ..._config      def update_missing_keys(self, model, missing_keys: list[str], prefix: str) -> list[str]:         fr...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `model`

Occurrences: 46

Context: ...quires a GPU, we will default to dequantizing the model to bf16"                 )                 self.q...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `modeling_gpt_oss`

Occurrences: 2

Context: ... Mxfp4GptOssExperts         from ..models.gpt_oss.modeling_gpt_oss import GptOssExperts          # if we are dequant...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...import HfQuantizer   if TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel  from ..utils import (    ...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `modules_to_not_convert`

Occurrences: 4

Context: ...ns import replace_with_mxfp4_linear          self.modules_to_not_convert = self.get_modules_to_not_convert(             mo...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `named_modules`

Occurrences: 2

Context: ...ssing_keys = []         for name, module in model.named_modules():             if isinstance(module, Mxfp4GptOssE...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `new_expected_keys`

Occurrences: 10

Context: ...j with their _blocks and _scales variants         new_expected_keys = []         for key in expected_keys:           ...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `not_missing_keys`

Occurrences: 3

Context: .....integrations import Mxfp4GptOssExperts          not_missing_keys = []         for name, module in model.named_modu...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `num_local_experts`

Occurrences: 5

Context: ...   state_dict = model.state_dict()          # Get num_local_experts from model config         num_local_experts = get...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `param_name`

Occurrences: 25

Context: ...eeds_quantization(self, model: "PreTrainedModel", param_name: str, **kwargs) -> bool:         from ..integrati...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `param_needs_quantization`

Occurrences: 1

Context: ...type,             )         return dtype      def param_needs_quantization(self, model: "PreTrainedModel", param_name: str, ...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `param_value`

Occurrences: 4

Context: ...  self,         model: "PreTrainedModel",         param_value: "torch.Tensor",         param_name: str,        ...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `pre_quantized`

Occurrences: 7

Context: ...or torch.xpu.is_available()):             if self.pre_quantized:                 logger.warning_once(            ...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `quantization_config`

Occurrences: 22

Context: ...packages = ["accelerate"]      def __init__(self, quantization_config, **kwargs):         super().__init__(quantization...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `quantizers_utils`

Occurrences: 1

Context: ...le,     is_triton_available,     logging, ) from .quantizers_utils import get_module_from_name   if is_torch_availab...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `remove_quantization_config`

Occurrences: 1

Context: ....quantization_config.dequantize:             self.remove_quantization_config(model)         # clean cache due to triton ops   ...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `replace_with_mxfp4_linear`

Occurrences: 2

Context: ...kwargs,     ):         from ..integrations import replace_with_mxfp4_linear          self.modules_to_not_convert = self.get_m...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `required_packages`

Occurrences: 1

Context: ...tion = True     requires_calibration = False      required_packages = ["accelerate"]      def __init__(self, quantiza...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `requires_calibration`

Occurrences: 1

Context: ...      requires_parameters_quantization = True     requires_calibration = False      required_packages = ["accelerate"]  ...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `requires_parameters_quantization`

Occurrences: 1

Context: ...P4 quantization using fbgemm kernels     """      requires_parameters_quantization = True     requires_calibration = False      requ...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `rhs_data`

Occurrences: 1

Context: ...onfig(weight_scale=weight_scale, flex_ctx=FlexCtx(rhs_data=InFlexData())),                     )            ...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `safe_serialization`

Occurrences: 2

Context: ...     def get_state_dict_and_metadata(self, model, safe_serialization: bool = False):         from ..integrations impor...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `shard_kwargs`

Occurrences: 3

Context: ..._module_from_name(model, param_name)              shard_kwargs = {                 "empty_param": empty_param,  ...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `state_dict`

Occurrences: 7

Context: .....integrations import Mxfp4GptOssExperts          state_dict = model.state_dict()          # Get num_local_exp...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `target_device`

Occurrences: 4

Context: ... "torch.Tensor",         param_name: str,         target_device: "torch.device",         **kwargs,     ):        ...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `tensor_name`

Occurrences: 3

Context: ...e or "scales" in param_name):             module, tensor_name = get_module_from_name(model, param_name[: -len("...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `to_contiguous`

Occurrences: 4

Context: ...g_dtype = kwargs.get("casting_dtype")             to_contiguous = kwargs.get("to_contiguous")             rank = ...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `torch`

Occurrences: 20

Context: ...e_from_name   if is_torch_available():     import torch  logger = logging.get_logger(__name__) triton_ker...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `triton_kernels`

Occurrences: 1

Context: ...riton_kernels_hub = get_kernel("kernels-community/triton_kernels")             except ImportError:                ...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `triton_kernels_hub`

Occurrences: 11

Context: ...port torch  logger = logging.get_logger(__name__) triton_kernels_hub = None   class Mxfp4HfQuantizer(HfQuantizer):    ...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `triton_weight_tensor`

Occurrences: 4

Context: ...(module, Mxfp4GptOssExperts):                     triton_weight_tensor, weight_scale = quantize_to_mxfp4(param_value, tr...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import TYPE_CHECKING, Optional  from .base import...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `unswizzle_data`

Occurrences: 4

Context: ...               module.gate_up_proj.storage.layout.unswizzle_data(module.gate_up_proj.storage.data)                ...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `update_dtype`

Occurrences: 1

Context: ... from the device_map."                 )      def update_dtype(self, dtype: "torch.dtype") -> "torch.dtype":    ...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `update_ep_plan`

Occurrences: 1

Context: ...                 )         return config      def update_ep_plan(self, config):         if "GptOssConfig" in confi...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `update_expected_keys`

Occurrences: 1

Context: ...e():             torch.xpu.empty_cache()      def update_expected_keys(self, model: "PreTrainedModel", expected_keys: li...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `update_missing_keys`

Occurrences: 1

Context: ...zation_config = self.quantization_config      def update_missing_keys(self, model, missing_keys: list[str], prefix: str...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `update_tp_plan`

Occurrences: 1

Context: ...ssing_keys if k not in not_missing_keys]      def update_tp_plan(self, config):         if "GptOssConfig" in confi...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `use_kernels`

Occurrences: 4

Context: ..._convert, keep_in_fp32_modules         )          use_kernels = kwargs.get("use_kernels", False)         # if w...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `validate_environment`

Occurrences: 1

Context: ...)         return self.triton_kernels_hub      def validate_environment(self, *args, **kwargs):         if not is_torch_a...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `warning_once`

Occurrences: 6

Context: ...    if self.pre_quantized:                 logger.warning_once(                     "Using MXFP4 quantized model...

[View in documentation](quantizer_mxfp4.py_docs.md)

### `weight_scale`

Occurrences: 9

Context: ...perts):                     triton_weight_tensor, weight_scale = quantize_to_mxfp4(param_value, triton_kernels_h...

[View in documentation](quantizer_mxfp4.py_docs.md)

