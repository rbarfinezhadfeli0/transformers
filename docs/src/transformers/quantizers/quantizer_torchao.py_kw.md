# Keywords: quantizer_torchao.py

**File**: `src/transformers/quantizers/quantizer_torchao.py`
**Keywords extracted**: 144

---

## Keyword Index

### `ALL_AUTOQUANT_CLASS_LIST`

Occurrences: 2

Context: ...uant             from torchao.quantization import ALL_AUTOQUANT_CLASS_LIST              model = torch.compile(model, mode="m...

[View in documentation](quantizer_torchao.py_docs.md)

### `AOBaseConfig`

Occurrences: 7

Context: ...lerate.utils import CustomDtype          # Import AOBaseConfig directly since we know we have the right version ...

[View in documentation](quantizer_torchao.py_docs.md)

### `AffineQuantizedTensor`

Occurrences: 2

Context: ...tion_type(weight):     from torchao.dtypes import AffineQuantizedTensor     from torchao.quantization.linear_activation_q...

[View in documentation](quantizer_torchao.py_docs.md)

### `CustomDtype`

Occurrences: 3

Context: ...orch.dtype":         from accelerate.utils import CustomDtype          # Import AOBaseConfig directly since we ...

[View in documentation](quantizer_torchao.py_docs.md)

### `FqnToConfig`

Occurrences: 7

Context: ....append(torch.nn.Embedding)              # Handle FqnToConfig, introduced in torchao 0.15.0+             if sel...

[View in documentation](quantizer_torchao.py_docs.md)

### `HfQuantizer`

Occurrences: 2

Context: ... from packaging import version  from .base import HfQuantizer from .quantizers_utils import get_module_from_nam...

[View in documentation](quantizer_torchao.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](quantizer_torchao.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ... if not is_torchao_available():             raise ImportError("Loading an torchao quantized model requires torc...

[View in documentation](quantizer_torchao.py_docs.md)

### `LinearActivationQuantizedTensor`

Occurrences: 2

Context: ...ization.linear_activation_quantized_tensor import LinearActivationQuantizedTensor      if isinstance(weight, AffineQuantizedTensor)...

[View in documentation](quantizer_torchao.py_docs.md)

### `MethodType`

Occurrences: 1

Context: ...inear):                 module.extra_repr = types.MethodType(_linear_extra_repr, module)         else:        ...

[View in documentation](quantizer_torchao.py_docs.md)

### `ModuleFqnToConfig`

Occurrences: 4

Context: ...                     return              # handle ModuleFqnToConfig, introduced in torchao 0.12.0+             # TODO...

[View in documentation](quantizer_torchao.py_docs.md)

### `PreTrainedModel`

Occurrences: 6

Context: ...f TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel  from safetensors import safe_open  from ..utils ...

[View in documentation](quantizer_torchao.py_docs.md)

### `RuntimeError`

Occurrences: 2

Context: ...version.parse("2.5.0"):                     raise RuntimeError(                         f"In order to use torcha...

[View in documentation](quantizer_torchao.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...collections import defaultdict from typing import TYPE_CHECKING, Optional, Union  from packaging import version  ...

[View in documentation](quantizer_torchao.py_docs.md)

### `TorchAoHfQuantizer`

Occurrences: 1

Context: ...se(importlib.metadata.version("torchao"))   class TorchAoHfQuantizer(HfQuantizer):     """     Quantizer for torchao: ...

[View in documentation](quantizer_torchao.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...in device_map.values():                     raise ValueError(                         "You are attempting to p...

[View in documentation](quantizer_torchao.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...alse     required_packages = ["torchao"]      def __init__(self, quantization_config, **kwargs):         sup...

[View in documentation](quantizer_torchao.py_docs.md)

### `_linear_extra_repr`

Occurrences: 2

Context: ...tion_type(weight.original_weight_tensor)})"   def _linear_extra_repr(self):     weight = _quantization_type(self.weigh...

[View in documentation](quantizer_torchao.py_docs.md)

### `_process_model_after_weight_loading`

Occurrences: 1

Context: ...     self.set_metadata(checkpoint_files)      def _process_model_after_weight_loading(self, model, **kwargs):         """No process req...

[View in documentation](quantizer_torchao.py_docs.md)

### `_process_model_before_weight_loading`

Occurrences: 3

Context: ...emory.items()}         return max_memory      def _process_model_before_weight_loading(         self, model: "PreTrainedModel", keep_in_...

[View in documentation](quantizer_torchao.py_docs.md)

### `_quantization_type`

Occurrences: 4

Context: ... return str_match.group(1)      return None   def _quantization_type(weight):     from torchao.dtypes import AffineQua...

[View in documentation](quantizer_torchao.py_docs.md)

### `accelerate.utils`

Occurrences: 1

Context: ...pe: "torch.dtype") -> "torch.dtype":         from accelerate.utils import CustomDtype          # Import AOBaseConfig...

[View in documentation](quantizer_torchao.py_docs.md)

### `adjust_max_memory`

Occurrences: 1

Context: ...all --upgrade accelerate`"             )      def adjust_max_memory(self, max_memory: dict[str, Union[int, str]]) -> ...

[View in documentation](quantizer_torchao.py_docs.md)

### `adjust_target_dtype`

Occurrences: 1

Context: ...       else:             return None, {}      def adjust_target_dtype(self, dtype: "torch.dtype") -> "torch.dtype":    ...

[View in documentation](quantizer_torchao.py_docs.md)

### `ao_params`

Occurrences: 6

Context: ...re all gathered             if not hasattr(self, "ao_params"):                 self.ao_params = defaultdict(d...

[View in documentation](quantizer_torchao.py_docs.md)

### `autoquant`

Occurrences: 7

Context: ...vation_int8_weight": torch.int8,                 "autoquant": None,             }             return map_to_t...

[View in documentation](quantizer_torchao.py_docs.md)

### `caching_allocator_warmup`

Occurrences: 1

Context: ...self):         """         This factor is used in caching_allocator_warmup to determine how many bytes to pre-allocate for a...

[View in documentation](quantizer_torchao.py_docs.md)

### `checkpoint_files`

Occurrences: 6

Context: ...lf, model: "PreTrainedModel", config, dtype=None, checkpoint_files=None, **kwargs):         """         Setting mode...

[View in documentation](quantizer_torchao.py_docs.md)

### `collections`

Occurrences: 1

Context: ...nse. import importlib import re import types from collections import defaultdict from typing import TYPE_CHECKI...

[View in documentation](quantizer_torchao.py_docs.md)

### `config_name`

Occurrences: 10

Context: ...gging.get_logger(__name__)   def fuzzy_match_size(config_name: str) -> Optional[str]:     """     Extract the s...

[View in documentation](quantizer_torchao.py_docs.md)

### `create_quantized_param`

Occurrences: 1

Context: ...UANTIZABLE)) and tensor_name == "weight"      def create_quantized_param(         self,         model: "PreTrainedModel", ...

[View in documentation](quantizer_torchao.py_docs.md)

### `custom_param_fqn_config`

Occurrences: 2

Context: ... to custom param name                             custom_param_fqn_config = FqnToConfig({top_level_param_name: c})         ...

[View in documentation](quantizer_torchao.py_docs.md)

### `defaultdict`

Occurrences: 2

Context: ...ib import re import types from collections import defaultdict from typing import TYPE_CHECKING, Optional, Union...

[View in documentation](quantizer_torchao.py_docs.md)

### `device_map`

Occurrences: 9

Context: ...torchao`)")          self.offload = False         device_map = kwargs.get("device_map")         if isinstance(...

[View in documentation](quantizer_torchao.py_docs.md)

### `element_size`

Occurrences: 2

Context: ...lculating memory usage with param.numel() * param.element_size() doesn't give the correct size for quantized wei...

[View in documentation](quantizer_torchao.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...stance(module, nn.Linear):                 module.extra_repr = types.MethodType(_linear_extra_repr, module)   ...

[View in documentation](quantizer_torchao.py_docs.md)

### `filter_fn`

Occurrences: 3

Context: ...       quantize_(module, custom_param_fqn_config, filter_fn=None)                     return              # h...

[View in documentation](quantizer_torchao.py_docs.md)

### `flatten_tensor_state_dict`

Occurrences: 2

Context: ...etensors.safetensors_support import (             flatten_tensor_state_dict,             unflatten_tensor_state_dict,        ...

[View in documentation](quantizer_torchao.py_docs.md)

### `fqn_matches_fqn_config`

Occurrences: 3

Context: ...    from torchao.quantization import FqnToConfig, fqn_matches_fqn_config                  if isinstance(self.quantization_...

[View in documentation](quantizer_torchao.py_docs.md)

### `fqn_to_config`

Occurrences: 4

Context: ..."_default" in self.quantization_config.quant_type.fqn_to_config                             and isinstance(module...

[View in documentation](quantizer_torchao.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...f" You can also set with `weights_only=False` in `from_pretrained` if you don't want to update torch"              ...

[View in documentation](quantizer_torchao.py_docs.md)

### `full_ao_keys`

Occurrences: 3

Context: ...ds a `:_data` suffix so we need this         self.full_ao_keys = self.weight_ao_keys + ["_data"]      def valida...

[View in documentation](quantizer_torchao.py_docs.md)

### `full_name`

Occurrences: 3

Context: ...om torchao.quantization import quantize_          full_name = param_name         # Those are the pre quantize...

[View in documentation](quantizer_torchao.py_docs.md)

### `fuzzy_match_size`

Occurrences: 4

Context: ...hao   logger = logging.get_logger(__name__)   def fuzzy_match_size(config_name: str) -> Optional[str]:     """     E...

[View in documentation](quantizer_torchao.py_docs.md)

### `get_accelerator_warm_up_factor`

Occurrences: 1

Context: ...         return _is_torchao_serializable      def get_accelerator_warm_up_factor(self):         """         This factor is used in...

[View in documentation](quantizer_torchao.py_docs.md)

### `get_apply_tensor_subclass`

Occurrences: 3

Context: ...                config = self.quantization_config.get_apply_tensor_subclass()                 if isinstance(config, FqnToConf...

[View in documentation](quantizer_torchao.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ..._output_embeddings:             input_emb = model.get_input_embeddings()             input_emb_names = [name for name, m...

[View in documentation](quantizer_torchao.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ils import is_metadata_torchao   logger = logging.get_logger(__name__)   def fuzzy_match_size(config_name: str...

[View in documentation](quantizer_torchao.py_docs.md)

### `get_module_from_name`

Occurrences: 3

Context: ... import HfQuantizer from .quantizers_utils import get_module_from_name   if TYPE_CHECKING:     from ..modeling_utils imp...

[View in documentation](quantizer_torchao.py_docs.md)

### `get_modules_to_not_convert`

Occurrences: 1

Context: ...    ):         self.modules_to_not_convert = self.get_modules_to_not_convert(             model, self.quantization_config.modu...

[View in documentation](quantizer_torchao.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ... == id(input_emb)]             output_emb = model.get_output_embeddings()             output_emb_names = [name for name, ...

[View in documentation](quantizer_torchao.py_docs.md)

### `get_state_dict_and_metadata`

Occurrences: 1

Context: ...ype = torch.float32         return dtype      def get_state_dict_and_metadata(self, model, safe_serialization: Optional[bool] =...

[View in documentation](quantizer_torchao.py_docs.md)

### `get_text_config`

Occurrences: 1

Context: ...ie_weights()                 setattr(model.config.get_text_config(decoder=True), "tie_word_embeddings", False)     ...

[View in documentation](quantizer_torchao.py_docs.md)

### `huggingface_hub`

Occurrences: 2

Context: ...zable = version.parse(importlib.metadata.version("huggingface_hub")) >= version.parse(             "0.25.0"        ...

[View in documentation](quantizer_torchao.py_docs.md)

### `importlib`

Occurrences: 5

Context: ...sions and # limitations under the License. import importlib import re import types from collections import de...

[View in documentation](quantizer_torchao.py_docs.md)

### `in_features`

Occurrences: 2

Context: ...f.weight)     if weight is None:         return f"in_features={self.weight.shape[1]}, out_features={self.weight...

[View in documentation](quantizer_torchao.py_docs.md)

### `include_input_output_embeddings`

Occurrences: 2

Context: ...les         )         if self.quantization_config.include_input_output_embeddings:             input_emb = model.get_input_embeddin...

[View in documentation](quantizer_torchao.py_docs.md)

### `input_emb`

Occurrences: 2

Context: ...nfig.include_input_output_embeddings:             input_emb = model.get_input_embeddings()             input_...

[View in documentation](quantizer_torchao.py_docs.md)

### `input_emb_names`

Occurrences: 2

Context: ...ut_emb = model.get_input_embeddings()             input_emb_names = [name for name, module in model.named_modules()...

[View in documentation](quantizer_torchao.py_docs.md)

### `input_embed`

Occurrences: 2

Context: ...the weights             # 3. quantize             input_embed = model.get_input_embeddings()             if sel...

[View in documentation](quantizer_torchao.py_docs.md)

### `input_quant_func`

Occurrences: 1

Context: ... f"{weight.__class__.__name__}(activation={weight.input_quant_func}, weight={_quantization_type(weight.original_weig...

[View in documentation](quantizer_torchao.py_docs.md)

### `is_compileable`

Occurrences: 1

Context: ...d_quant_types_for_training      @property     def is_compileable(self) -> bool:         return True      def set_m...

[View in documentation](quantizer_torchao.py_docs.md)

### `is_metadata_torchao`

Occurrences: 2

Context: ...ao.prototype.safetensors.safetensors_utils import is_metadata_torchao   logger = logging.get_logger(__name__)   def fuz...

[View in documentation](quantizer_torchao.py_docs.md)

### `is_serializable`

Occurrences: 1

Context: ...             return model         return      def is_serializable(self, safe_serialization=None) -> bool:         i...

[View in documentation](quantizer_torchao.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...safetensors import safe_open  from ..utils import is_torch_available, is_torchao_available, logging   if is_torch_avai...

[View in documentation](quantizer_torchao.py_docs.md)

### `is_torchao_available`

Occurrences: 4

Context: ...afe_open  from ..utils import is_torch_available, is_torchao_available, logging   if is_torch_available():     import to...

[View in documentation](quantizer_torchao.py_docs.md)

### `is_trainable`

Occurrences: 1

Context: ...ization_config.quant_type]      @property     def is_trainable(self) -> bool:         supported_quant_types_for_...

[View in documentation](quantizer_torchao.py_docs.md)

### `is_unsafe_serialization`

Occurrences: 2

Context: ...ensors), not need for anything either             is_unsafe_serialization = ":" not in full_name             if tensor_name...

[View in documentation](quantizer_torchao.py_docs.md)

### `linear_activation_quantized_tensor`

Occurrences: 1

Context: ...fineQuantizedTensor     from torchao.quantization.linear_activation_quantized_tensor import LinearActivationQuantizedTensor      if is...

[View in documentation](quantizer_torchao.py_docs.md)

### `map_to_target_dtype`

Occurrences: 5

Context: ...al mapping for non-AOBaseConfig types             map_to_target_dtype = {                 "int4_weight_only": CustomDty...

[View in documentation](quantizer_torchao.py_docs.md)

### `max_memory`

Occurrences: 4

Context: ...`"             )      def adjust_max_memory(self, max_memory: dict[str, Union[int, str]]) -> dict[str, Union[i...

[View in documentation](quantizer_torchao.py_docs.md)

### `maybe_module_fqn_pattern`

Occurrences: 10

Context: ...                else:                         for maybe_module_fqn_pattern in config.fqn_to_config:                         ...

[View in documentation](quantizer_torchao.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...t_module_from_name   if TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel  from safetensors import s...

[View in documentation](quantizer_torchao.py_docs.md)

### `module_fqn`

Occurrences: 13

Context: ...fig.quant_type, FqnToConfig):                     module_fqn, param_name_fqn = param_name.rsplit(".", 1)      ...

[View in documentation](quantizer_torchao.py_docs.md)

### `module_fqn_to_config`

Occurrences: 10

Context: ...             )                         c = config.module_fqn_to_config[param_name]                     elif module_fqn i...

[View in documentation](quantizer_torchao.py_docs.md)

### `modules_to_not_convert`

Occurrences: 8

Context: ...l[list[str]] = None, **kwargs     ):         self.modules_to_not_convert = self.get_modules_to_not_convert(             mo...

[View in documentation](quantizer_torchao.py_docs.md)

### `name`

Occurrences: 7

Context: ...Extract size digit using fuzzy match on the class name                 config_name = quant_type.__class_...

[View in documentation](quantizer_torchao.py_docs.md)

### `named_modules`

Occurrences: 2

Context: ...input_emb_names = [name for name, module in model.named_modules() if id(module) == id(input_emb)]             out...

[View in documentation](quantizer_torchao.py_docs.md)

### `new_param`

Occurrences: 3

Context: ...me]) == len(self.weight_ao_keys):                 new_param = unflatten_tensor_state_dict(self.ao_params[para...

[View in documentation](quantizer_torchao.py_docs.md)

### `original_weight_tensor`

Occurrences: 1

Context: ...ut_quant_func}, weight={_quantization_type(weight.original_weight_tensor)})"   def _linear_extra_repr(self):     weight = ...

[View in documentation](quantizer_torchao.py_docs.md)

### `out_features`

Occurrences: 2

Context: ...     return f"in_features={self.weight.shape[1]}, out_features={self.weight.shape[0]}, weight=None"     else:   ...

[View in documentation](quantizer_torchao.py_docs.md)

### `output_emb`

Occurrences: 2

Context: ...les() if id(module) == id(input_emb)]             output_emb = model.get_output_embeddings()             outpu...

[View in documentation](quantizer_torchao.py_docs.md)

### `output_emb_names`

Occurrences: 2

Context: ...t_emb = model.get_output_embeddings()             output_emb_names = [name for name, module in model.named_modules()...

[View in documentation](quantizer_torchao.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...yping import TYPE_CHECKING, Optional, Union  from packaging import version  from .base import HfQuantizer fro...

[View in documentation](quantizer_torchao.py_docs.md)

### `param_name`

Occurrences: 24

Context: ...eeds_quantization(self, model: "PreTrainedModel", param_name: str, **kwargs) -> bool:         if self.quantiza...

[View in documentation](quantizer_torchao.py_docs.md)

### `param_name_fqn`

Occurrences: 1

Context: ...pe, FqnToConfig):                     module_fqn, param_name_fqn = param_name.rsplit(".", 1)                     i...

[View in documentation](quantizer_torchao.py_docs.md)

### `param_needs_quantization`

Occurrences: 1

Context: ...endswith(x) for x in self.full_ao_keys)]      def param_needs_quantization(self, model: "PreTrainedModel", param_name: str, ...

[View in documentation](quantizer_torchao.py_docs.md)

### `param_value`

Occurrences: 6

Context: ...  self,         model: "PreTrainedModel",         param_value: "torch.Tensor",         param_name: str,        ...

[View in documentation](quantizer_torchao.py_docs.md)

### `pre_quantized`

Occurrences: 3

Context: ...      self.offload = True                 if self.pre_quantized and "disk" in device_map.values():               ...

[View in documentation](quantizer_torchao.py_docs.md)

### `preprocess_model`

Occurrences: 2

Context: ...tion_config.get_apply_tensor_subclass())      def preprocess_model(self, model: "PreTrainedModel", config, dtype=Non...

[View in documentation](quantizer_torchao.py_docs.md)

### `qtensor_class_list`

Occurrences: 1

Context: ...autoquant(                 model,                 qtensor_class_list=ALL_AUTOQUANT_CLASS_LIST,                 set_ind...

[View in documentation](quantizer_torchao.py_docs.md)

### `quant_type`

Occurrences: 25

Context: ...)          if isinstance(self.quantization_config.quant_type, str):             is_int_4 = "int4" in self.quan...

[View in documentation](quantizer_torchao.py_docs.md)

### `quant_type_kwargs`

Occurrences: 1

Context: ...False,                 **self.quantization_config.quant_type_kwargs,             )             return model         r...

[View in documentation](quantizer_torchao.py_docs.md)

### `quantization_config`

Occurrences: 36

Context: ...ed_packages = ["torchao"]      def __init__(self, quantization_config, **kwargs):         super().__init__(quantization...

[View in documentation](quantizer_torchao.py_docs.md)

### `quantize_`

Occurrences: 5

Context: ...     """         from torchao.quantization import quantize_          full_name = param_name         # Those a...

[View in documentation](quantizer_torchao.py_docs.md)

### `quantizers_utils`

Occurrences: 1

Context: ...port version  from .base import HfQuantizer from .quantizers_utils import get_module_from_name   if TYPE_CHECKING:  ...

[View in documentation](quantizer_torchao.py_docs.md)

### `required_packages`

Occurrences: 1

Context: ...ation = True     requires_calibration = False     required_packages = ["torchao"]      def __init__(self, quantizatio...

[View in documentation](quantizer_torchao.py_docs.md)

### `requires_calibration`

Occurrences: 1

Context: ...      requires_parameters_quantization = True     requires_calibration = False     required_packages = ["torchao"]      ...

[View in documentation](quantizer_torchao.py_docs.md)

### `requires_grad`

Occurrences: 6

Context: ...                   param_value.to(target_device), requires_grad=param_value.requires_grad                 )      ...

[View in documentation](quantizer_torchao.py_docs.md)

### `requires_parameters_quantization`

Occurrences: 1

Context: ...chao: https://github.com/pytorch/ao/     """      requires_parameters_quantization = True     requires_calibration = False     requi...

[View in documentation](quantizer_torchao.py_docs.md)

### `safe_open`

Occurrences: 2

Context: ...s import PreTrainedModel  from safetensors import safe_open  from ..utils import is_torch_available, is_torch...

[View in documentation](quantizer_torchao.py_docs.md)

### `safe_serialization`

Occurrences: 5

Context: ...     def get_state_dict_and_metadata(self, model, safe_serialization: Optional[bool] = False):         """         If ...

[View in documentation](quantizer_torchao.py_docs.md)

### `safetensors`

Occurrences: 8

Context: ...rom ..modeling_utils import PreTrainedModel  from safetensors import safe_open  from ..utils import is_torch_av...

[View in documentation](quantizer_torchao.py_docs.md)

### `safetensors_support`

Occurrences: 1

Context: ...4.0"):         from torchao.prototype.safetensors.safetensors_support import (             flatten_tensor_state_dict,  ...

[View in documentation](quantizer_torchao.py_docs.md)

### `safetensors_utils`

Occurrences: 1

Context: ...     )         from torchao.prototype.safetensors.safetensors_utils import is_metadata_torchao   logger = logging.get...

[View in documentation](quantizer_torchao.py_docs.md)

### `set_inductor_config`

Occurrences: 1

Context: ...ss_list=ALL_AUTOQUANT_CLASS_LIST,                 set_inductor_config=False,                 **self.quantization_config...

[View in documentation](quantizer_torchao.py_docs.md)

### `set_metadata`

Occurrences: 2

Context: ...o needs access to all metadata later         self.set_metadata(checkpoint_files)      def _process_model_after_w...

[View in documentation](quantizer_torchao.py_docs.md)

### `size_digit`

Occurrences: 4

Context: ...e = quant_type.__class__.__name__                 size_digit = fuzzy_match_size(config_name)                  ...

[View in documentation](quantizer_torchao.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...           return flatten_tensor_state_dict(model.state_dict())             else:                 raise Runtim...

[View in documentation](quantizer_torchao.py_docs.md)

### `str_match`

Occurrences: 3

Context: ...   """     config_name = config_name.lower()      str_match = re.search(r"(\d)weight", config_name)      if s...

[View in documentation](quantizer_torchao.py_docs.md)

### `strings`

Occurrences: 1

Context: ...nal[str]:     """     Extract the size digit from strings like "4weight", "8weight".     Returns the digit ...

[View in documentation](quantizer_torchao.py_docs.md)

### `supported_quant_types_for_training`

Occurrences: 2

Context: ...perty     def is_trainable(self) -> bool:         supported_quant_types_for_training = [             "int8_weight_only",             "...

[View in documentation](quantizer_torchao.py_docs.md)

### `target_device`

Occurrences: 4

Context: ... "torch.Tensor",         param_name: str,         target_device: "torch.device",         **kwargs,     ):        ...

[View in documentation](quantizer_torchao.py_docs.md)

### `tensor_name`

Occurrences: 7

Context: ...of nn.Linear and nn.Embedding             module, tensor_name = get_module_from_name(model, param_name)        ...

[View in documentation](quantizer_torchao.py_docs.md)

### `tie_weights`

Occurrences: 2

Context: ... 1. load the weight to model             # 2. run tie_weights to populate the weights             # 3. quantize...

[View in documentation](quantizer_torchao.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...attr(model.config.get_text_config(decoder=True), "tie_word_embeddings", False)              # handle FqnToConfig, intro...

[View in documentation](quantizer_torchao.py_docs.md)

### `top_level_param_name`

Occurrences: 3

Context: ...ig, FqnToConfig):                     module_fqn, top_level_param_name = param_name.rsplit(".", 1)                     c...

[View in documentation](quantizer_torchao.py_docs.md)

### `torch`

Occurrences: 25

Context: ...le, logging   if is_torch_available():     import torch     import torch.nn as nn  if is_torchao_availabl...

[View in documentation](quantizer_torchao.py_docs.md)

### `torch.nn`

Occurrences: 6

Context: ...is_torch_available():     import torch     import torch.nn as nn  if is_torchao_available():     import torc...

[View in documentation](quantizer_torchao.py_docs.md)

### `torch_version`

Occurrences: 3

Context: ...ly")             if weights_only:                 torch_version = version.parse(importlib.metadata.version("torch...

[View in documentation](quantizer_torchao.py_docs.md)

### `torchao`

Occurrences: 37

Context: ...h.nn as nn  if is_torchao_available():     import torchao      if version.parse(importlib.metadata.version(...

[View in documentation](quantizer_torchao.py_docs.md)

### `torchao.core.config`

Occurrences: 2

Context: ...on() > version.Version("0.9.0"):             from torchao.core.config import AOBaseConfig              quant_type = sel...

[View in documentation](quantizer_torchao.py_docs.md)

### `torchao.dtypes`

Occurrences: 1

Context: ...n None   def _quantization_type(weight):     from torchao.dtypes import AffineQuantizedTensor     from torchao.qua...

[View in documentation](quantizer_torchao.py_docs.md)

### `torchao.prototype.safetensors.safetensors_support`

Occurrences: 1

Context: ...rchao")) >= version.parse("0.14.0"):         from torchao.prototype.safetensors.safetensors_support import (             flatten_tensor_state_dict,  ...

[View in documentation](quantizer_torchao.py_docs.md)

### `torchao.prototype.safetensors.safetensors_utils`

Occurrences: 1

Context: ...flatten_tensor_state_dict,         )         from torchao.prototype.safetensors.safetensors_utils import is_metadata_torchao   logger = logging.get...

[View in documentation](quantizer_torchao.py_docs.md)

### `torchao.quantization`

Occurrences: 8

Context: ...chao.dtypes import AffineQuantizedTensor     from torchao.quantization.linear_activation_quantized_tensor import LinearA...

[View in documentation](quantizer_torchao.py_docs.md)

### `torchao.quantization.linear_activation_quantized_tensor`

Occurrences: 1

Context: ...chao.dtypes import AffineQuantizedTensor     from torchao.quantization.linear_activation_quantized_tensor import LinearActivationQuantizedTensor      if is...

[View in documentation](quantizer_torchao.py_docs.md)

### `types`

Occurrences: 4

Context: ...er the License. import importlib import re import types from collections import defaultdict from typing i...

[View in documentation](quantizer_torchao.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt types from collections import defaultdict from typing import TYPE_CHECKING, Optional, Union  from packa...

[View in documentation](quantizer_torchao.py_docs.md)

### `unexpected_keys`

Occurrences: 2

Context: ...turn      def update_unexpected_keys(self, model, unexpected_keys: list[str]) -> list[str]:         return [k for k...

[View in documentation](quantizer_torchao.py_docs.md)

### `unflatten_tensor_state_dict`

Occurrences: 2

Context: ...           flatten_tensor_state_dict,             unflatten_tensor_state_dict,         )         from torchao.prototype.safeten...

[View in documentation](quantizer_torchao.py_docs.md)

### `untie_embedding_weights`

Occurrences: 1

Context: ...eddings()             if self.quantization_config.untie_embedding_weights and id(module) == id(input_embed):               ...

[View in documentation](quantizer_torchao.py_docs.md)

### `update_dtype`

Occurrences: 1

Context: ...t to update torch"                     )      def update_dtype(self, dtype):         if self.quantization_config...

[View in documentation](quantizer_torchao.py_docs.md)

### `update_unexpected_keys`

Occurrences: 1

Context: ...t_emb_names             ]         return      def update_unexpected_keys(self, model, unexpected_keys: list[str]) -> list[...

[View in documentation](quantizer_torchao.py_docs.md)

### `validate_environment`

Occurrences: 1

Context: ...o_keys = self.weight_ao_keys + ["_data"]      def validate_environment(self, *args, **kwargs):         if not is_torchao...

[View in documentation](quantizer_torchao.py_docs.md)

### `version`

Occurrences: 25

Context: ..._CHECKING, Optional, Union  from packaging import version  from .base import HfQuantizer from .quantizers_u...

[View in documentation](quantizer_torchao.py_docs.md)

### `warning_once`

Occurrences: 2

Context: ...d dtype != torch.bfloat16:                 logger.warning_once(                     f"Setting dtype to {dtype} f...

[View in documentation](quantizer_torchao.py_docs.md)

### `weight_ao_keys`

Occurrences: 4

Context: ...ao codebase         if is_int_4:             self.weight_ao_keys = ["qdata", "scale", "zero_point"]         else: ...

[View in documentation](quantizer_torchao.py_docs.md)

### `weights_only`

Occurrences: 4

Context: ...     )         if self.pre_quantized:             weights_only = kwargs.get("weights_only")             if weigh...

[View in documentation](quantizer_torchao.py_docs.md)

### `zero_point`

Occurrences: 1

Context: ...        self.weight_ao_keys = ["qdata", "scale", "zero_point"]         else:             self.weight_ao_keys =...

[View in documentation](quantizer_torchao.py_docs.md)

