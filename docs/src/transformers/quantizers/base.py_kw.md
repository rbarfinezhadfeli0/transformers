# Keywords: base.py

**File**: `src/transformers/quantizers/base.py`
**Keywords extracted**: 130

---

## Keyword Index

### `AttributeError`

Occurrences: 1

Context: ...quires_parameters_quantization:             raise AttributeError(                 f"`.create_quantized_param()` me...

[View in documentation](base.py_docs.md)

### `CustomDtype`

Occurrences: 5

Context: ...` and for 4-bit we pass a custom enum `accelerate.CustomDtype.int4`.          Args:             dtype (`torch.d...

[View in documentation](base.py_docs.md)

### `GitHub`

Occurrences: 1

Context: ...ntation of `dequantize`, please raise an issue on GitHub."         )      def get_param_name(self, param_n...

[View in documentation](base.py_docs.md)

### `HfQuantizer`

Occurrences: 1

Context: ...d(name)      return filtered_module_names   class HfQuantizer(ABC):     """     Abstract class of the HuggingFa...

[View in documentation](base.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](base.py_docs.md)

### `Llama4TextMLP`

Occurrences: 2

Context: ...transformers.models.llama4.modeling_llama4 import Llama4TextMLP          super().__init__([Llama4TextMLP(config) ...

[View in documentation](base.py_docs.md)

### `ModuleList`

Occurrences: 3

Context: ...able():     import torch     from torch.nn import ModuleList else:     ModuleList = str  logger = logging.get_...

[View in documentation](base.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...      def _dequantize(self, model):         raise NotImplementedError(             f"{self.quantization_config.quant_me...

[View in documentation](base.py_docs.md)

### `PreTrainedModel`

Occurrences: 13

Context: ...f TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel  if is_torch_available():     import torch     fr...

[View in documentation](base.py_docs.md)

### `QuantizationConfigMixin`

Occurrences: 3

Context: ..., logging from ..utils.quantization_config import QuantizationConfigMixin, QuantizationMethod from .quantizers_utils import...

[View in documentation](base.py_docs.md)

### `QuantizationMethod`

Occurrences: 3

Context: ...antization_config import QuantizationConfigMixin, QuantizationMethod from .quantizers_utils import get_module_from_nam...

[View in documentation](base.py_docs.md)

### `SequentialLlama4TextExperts`

Occurrences: 2

Context: ...g.get_text_config()                     )   class SequentialLlama4TextExperts(ModuleList):     """     A module that implements...

[View in documentation](base.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...thod from copy import deepcopy from typing import TYPE_CHECKING, Any, Optional, Union  from ..utils import is_acc...

[View in documentation](base.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... and self.requires_calibration:             raise ValueError(                 f"The quantization method {quant...

[View in documentation](base.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...requires_parameters_quantization = False      def __init__(self, quantization_config: QuantizationConfigMixi...

[View in documentation](base.py_docs.md)

### `_assign_original_dtype`

Occurrences: 3

Context: ... str  logger = logging.get_logger(__file__)   def _assign_original_dtype(module, original_dtype):     # not very nice in a...

[View in documentation](base.py_docs.md)

### `_convert_model_for_quantization`

Occurrences: 2

Context: ...d         if self.pre_quantized:             self._convert_model_for_quantization(model)         self._process_model_before_weight_...

[View in documentation](base.py_docs.md)

### `_dequantize`

Occurrences: 2

Context: ...es support this.         """         model = self._dequantize(model)          # Delete quantizer and quantizati...

[View in documentation](base.py_docs.md)

### `_process_model_after_weight_loading`

Occurrences: 4

Context: ...gn_original_dtype(model, original_dtype)      def _process_model_after_weight_loading(self, model: "PreTrainedModel", **kwargs):       ...

[View in documentation](base.py_docs.md)

### `_process_model_before_weight_loading`

Occurrences: 5

Context: ...ules_to_not_convert` that is modified         in `_process_model_before_weight_loading`.          Args:             model (`~transformer...

[View in documentation](base.py_docs.md)

### `accelerate`

Occurrences: 5

Context: ...rom_name   if is_accelerate_available():     from accelerate.utils import find_tied_parameters  if TYPE_CHECKI...

[View in documentation](base.py_docs.md)

### `accelerate.utils`

Occurrences: 2

Context: ...rom_name   if is_accelerate_available():     from accelerate.utils import find_tied_parameters  if TYPE_CHECKING:   ...

[View in documentation](base.py_docs.md)

### `add_default_skips`

Occurrences: 2

Context: ...fp32_modules: Optional[list[str]] = None,         add_default_skips: bool = False,     ):         if skip_modules is ...

[View in documentation](base.py_docs.md)

### `adjust_max_memory`

Occurrences: 1

Context: ...n self.modules_to_not_convert)         }      def adjust_max_memory(self, max_memory: dict[str, Union[int, str]]) -> ...

[View in documentation](base.py_docs.md)

### `adjust_target_dtype`

Occurrences: 2

Context: ...d.         """         return device_map      def adjust_target_dtype(self, dtype: "torch.dtype") -> "torch.dtype":    ...

[View in documentation](base.py_docs.md)

### `caching_allocator_warmup`

Occurrences: 1

Context: ...f):         """         The factor to be used in `caching_allocator_warmup` to get the number of bytes to pre-allocate to wa...

[View in documentation](base.py_docs.md)

### `checkpoint_files`

Occurrences: 1

Context: ...lf, model: "PreTrainedModel", config, dtype=None, checkpoint_files=None, **kwargs):         """         Setting mode...

[View in documentation](base.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](base.py_docs.md)

### `create_quantized_param`

Occurrences: 3

Context: ...r a given param needs quantization as defined by `create_quantized_param`.         """         return False      def creat...

[View in documentation](base.py_docs.md)

### `custom_dtype`

Occurrences: 2

Context: ...used when the method is overriden             if (custom_dtype := self.adjust_target_dtype(torch.float16)) in ma...

[View in documentation](base.py_docs.md)

### `deepcopy`

Occurrences: 2

Context: ...m abc import ABC, abstractmethod from copy import deepcopy from typing import TYPE_CHECKING, Any, Optional, ...

[View in documentation](base.py_docs.md)

### `dequantize`

Occurrences: 3

Context: ...ethod         model.is_quantized = False      def dequantize(self, model):         """         Potentially deq...

[View in documentation](base.py_docs.md)

### `device_map`

Occurrences: 11

Context: ...    return dtype      def update_device_map(self, device_map: Optional[dict[str, Any]]) -> Optional[dict[str, ...

[View in documentation](base.py_docs.md)

### `element_size`

Occurrences: 1

Context: ... return model.get_parameter_or_buffer(param_name).element_size()      def update_missing_keys(self, model, missi...

[View in documentation](base.py_docs.md)

### `expected_keys`

Occurrences: 3

Context: ...g_keys      def update_expected_keys(self, model, expected_keys: list[str], loaded_keys: list[str]) -> list[str]:...

[View in documentation](base.py_docs.md)

### `expert_idx`

Occurrences: 4

Context: ...out = torch.zeros_like(hidden_states)         for expert_idx in range(self.num_experts):             routed_ou...

[View in documentation](base.py_docs.md)

### `filtered_module_names`

Occurrences: 3

Context: ...ys     names_to_remove = [".weight", ".bias"]     filtered_module_names = []     for name in list_untouched:         for ...

[View in documentation](base.py_docs.md)

### `find_tied_parameters`

Occurrences: 2

Context: ...ate_available():     from accelerate.utils import find_tied_parameters  if TYPE_CHECKING:     from ..modeling_utils impo...

[View in documentation](base.py_docs.md)

### `forward`

Occurrences: 1

Context: ...f.num_experts = config.num_local_experts      def forward(         self,         hidden_states: "torch.Tens...

[View in documentation](base.py_docs.md)

### `from`

Occurrences: 17

Context: ... permissions and # limitations under the License. from abc import ABC, abstractmethod from copy import d...

[View in documentation](base.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...ass is used only for transformers.PreTrainedModel.from_pretrained and cannot be easily used outside the scope of th...

[View in documentation](base.py_docs.md)

### `get_accelerator_warm_up_factor`

Occurrences: 1

Context: ..._quantized = False          return model      def get_accelerator_warm_up_factor(self):         """         The factor to be used ...

[View in documentation](base.py_docs.md)

### `get_default_dtype`

Occurrences: 1

Context: ...nal_dtype = dtype if dtype is not None else torch.get_default_dtype()         config._pre_quantization_dtype = origin...

[View in documentation](base.py_docs.md)

### `get_keys_to_not_convert`

Occurrences: 2

Context: ...ssign_original_dtype(child, original_dtype)   def get_keys_to_not_convert(model):     r"""     An utility function to get t...

[View in documentation](base.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...List else:     ModuleList = str  logger = logging.get_logger(__file__)   def _assign_original_dtype(module, or...

[View in documentation](base.py_docs.md)

### `get_module_from_name`

Occurrences: 2

Context: ... QuantizationMethod from .quantizers_utils import get_module_from_name   if is_accelerate_available():     from accelera...

[View in documentation](base.py_docs.md)

### `get_modules_to_not_convert`

Occurrences: 1

Context: ...     return param_name      @staticmethod     def get_modules_to_not_convert(         model: "PreTrainedModel",         skip_m...

[View in documentation](base.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...f not has_tied_params:         output_emb = model.get_output_embeddings()         if output_emb is not None:             ...

[View in documentation](base.py_docs.md)

### `get_param_name`

Occurrences: 1

Context: ...ase raise an issue on GitHub."         )      def get_param_name(self, param_name: str) -> str:         """       ...

[View in documentation](base.py_docs.md)

### `get_parameter_or_buffer`

Occurrences: 1

Context: ...return mapping[custom_dtype]         return model.get_parameter_or_buffer(param_name).element_size()      def update_missin...

[View in documentation](base.py_docs.md)

### `get_special_dtypes_update`

Occurrences: 1

Context: ...ist[str]:         return unexpected_keys      def get_special_dtypes_update(self, model, dtype: "torch.dtype") -> dict[str, "...

[View in documentation](base.py_docs.md)

### `get_state_dict_and_metadata`

Occurrences: 1

Context: ... can be compiled"""         return False      def get_state_dict_and_metadata(self, model, safe_serialization=False):         "...

[View in documentation](base.py_docs.md)

### `get_text_config`

Occurrences: 1

Context: ...dule_name"](                         model.config.get_text_config()                     )   class SequentialLlama4T...

[View in documentation](base.py_docs.md)

### `has_tied_params`

Occurrences: 2

Context: ...d_model)     tied_keys = sum(tied_params, [])     has_tied_params = len(tied_keys) > 0      # If there is not tied ...

[View in documentation](base.py_docs.md)

### `hf_quantizer`

Occurrences: 3

Context: ...the model.         """         if hasattr(model, "hf_quantizer"):             del model.hf_quantizer         if ...

[View in documentation](base.py_docs.md)

### `hidden_states`

Occurrences: 6

Context: ...l_experts      def forward(         self,         hidden_states: "torch.Tensor",     ) -> "torch.Tensor":        ...

[View in documentation](base.py_docs.md)

### `infer_auto_device_map`

Occurrences: 1

Context: ... str]]:         """adjust max_memory argument for infer_auto_device_map() if extra memory is needed for quantization"""  ...

[View in documentation](base.py_docs.md)

### `init_empty_weights`

Occurrences: 3

Context: ...odel)  # this has 0 cost since it is done inside `init_empty_weights` context manager`     tied_model.tie_weights()   ...

[View in documentation](base.py_docs.md)

### `is_accelerate_available`

Occurrences: 2

Context: ...ECKING, Any, Optional, Union  from ..utils import is_accelerate_available, is_torch_available, logging from ..utils.quantiz...

[View in documentation](base.py_docs.md)

### `is_compileable`

Occurrences: 1

Context: ...ng"""         return False      @property     def is_compileable(self) -> bool:         """Flag indicating whether...

[View in documentation](base.py_docs.md)

### `is_qat_trainable`

Occurrences: 1

Context: ...urn modules_to_not_convert      @property     def is_qat_trainable(self) -> bool:         """Flag indicating whether...

[View in documentation](base.py_docs.md)

### `is_quantized`

Occurrences: 3

Context: ...before_weight_loading`.         """         model.is_quantized = True         model.quantization_method = self.q...

[View in documentation](base.py_docs.md)

### `is_serializable`

Occurrences: 1

Context: ...   return state_dict      @abstractmethod     def is_serializable(self, safe_serialization=None): ...      @propert...

[View in documentation](base.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ion  from ..utils import is_accelerate_available, is_torch_available, logging from ..utils.quantization_config import ...

[View in documentation](base.py_docs.md)

### `is_trainable`

Occurrences: 1

Context: ...): ...      @property     @abstractmethod     def is_trainable(self): ...      def _convert_model_for_quantizati...

[View in documentation](base.py_docs.md)

### `list_last_module`

Occurrences: 4

Context: ...()         if output_emb is not None:             list_last_module = [name for name, module in model.named_modules()...

[View in documentation](base.py_docs.md)

### `list_modules`

Occurrences: 2

Context: ...simply keep the last module in full precision     list_modules = list(model.named_parameters())     list_last_mo...

[View in documentation](base.py_docs.md)

### `list_untouched`

Occurrences: 2

Context: ...tion = set(list_last_module) - set(tied_keys)     list_untouched = list(set(tied_keys)) + list(intersection)      ...

[View in documentation](base.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ... for CausalLM modules     we may want to keep the lm_head in full precision for numerical stability reasons...

[View in documentation](base.py_docs.md)

### `loaded_keys`

Occurrences: 2

Context: ...ected_keys(self, model, expected_keys: list[str], loaded_keys: list[str]) -> list[str]:         """         Ove...

[View in documentation](base.py_docs.md)

### `max_memory`

Occurrences: 3

Context: ...nvert)         }      def adjust_max_memory(self, max_memory: dict[str, Union[int, str]]) -> dict[str, Union[i...

[View in documentation](base.py_docs.md)

### `missing_keys`

Occurrences: 4

Context: ..._size()      def update_missing_keys(self, model, missing_keys: list[str], prefix: str) -> list[str]:         ""...

[View in documentation](base.py_docs.md)

### `modeling_utils`

Occurrences: 2

Context: ...ind_tied_parameters  if TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel  if is_torch_available(): ...

[View in documentation](base.py_docs.md)

### `module_class_name`

Occurrences: 4

Context: ...ame, module in model.named_modules():             module_class_name = module.__class__.__name__             if module...

[View in documentation](base.py_docs.md)

### `module_name`

Occurrences: 2

Context: ...LES_TO_PATCH_FOR_QUANTIZATION[module_class_name]["module_name"](                         model.config.get_text_...

[View in documentation](base.py_docs.md)

### `modules_to_not_convert`

Occurrences: 10

Context: ... of your model that you want to quantize.         modules_to_not_convert (`list[str]`, *optional*):             The list o...

[View in documentation](base.py_docs.md)

### `name_to_remove`

Occurrences: 3

Context: ... = []     for name in list_untouched:         for name_to_remove in names_to_remove:             if name_to_remove...

[View in documentation](base.py_docs.md)

### `named_modules`

Occurrences: 2

Context: ...ist_last_module = [name for name, module in model.named_modules() if id(module) == id(output_emb)]             re...

[View in documentation](base.py_docs.md)

### `named_parameters`

Occurrences: 2

Context: ...e in full precision     list_modules = list(model.named_parameters())     list_last_module = [list_modules[-1][0]]  ...

[View in documentation](base.py_docs.md)

### `names_to_remove`

Occurrences: 2

Context: ...ection)      # remove ".weight" from the keys     names_to_remove = [".weight", ".bias"]     filtered_module_names ...

[View in documentation](base.py_docs.md)

### `num_experts`

Occurrences: 3

Context: ...in range(config.num_local_experts)])         self.num_experts = config.num_local_experts      def forward(     ...

[View in documentation](base.py_docs.md)

### `num_local_experts`

Occurrences: 2

Context: ...it__([Llama4TextMLP(config) for _ in range(config.num_local_experts)])         self.num_experts = config.num_local_ex...

[View in documentation](base.py_docs.md)

### `original_dtype`

Occurrences: 6

Context: ...er(__file__)   def _assign_original_dtype(module, original_dtype):     # not very nice in a recursive function but...

[View in documentation](base.py_docs.md)

### `output_emb`

Occurrences: 3

Context: ...ull precision     if not has_tied_params:         output_emb = model.get_output_embeddings()         if output...

[View in documentation](base.py_docs.md)

### `output_embedding`

Occurrences: 1

Context: ... is not tied weights, we want to keep the lm_head（output_embedding) in full precision     if not has_tied_params:   ...

[View in documentation](base.py_docs.md)

### `param_element_size`

Occurrences: 1

Context: ...ce_map.         """         return dtype      def param_element_size(self, model: "PreTrainedModel", param_name: str) ...

[View in documentation](base.py_docs.md)

### `param_name`

Occurrences: 8

Context: ...aram_element_size(self, model: "PreTrainedModel", param_name: str) -> float:         "Return the element size ...

[View in documentation](base.py_docs.md)

### `param_needs_quantization`

Occurrences: 3

Context: ...ize (in bytes) for `param_name`."         if self.param_needs_quantization(model, param_name):             from accelerate.u...

[View in documentation](base.py_docs.md)

### `parent_module`

Occurrences: 2

Context: ...   with init_empty_weights():                     parent_module, name = get_module_from_name(model, name)        ...

[View in documentation](base.py_docs.md)

### `postprocess_model`

Occurrences: 1

Context: ...dModel", **kwargs):         return model      def postprocess_model(self, model: "PreTrainedModel", **kwargs):       ...

[View in documentation](base.py_docs.md)

### `pre_quantized`

Occurrences: 6

Context: ...gs.pop("modules_to_not_convert", [])         self.pre_quantized = kwargs.pop("pre_quantized", True)          if n...

[View in documentation](base.py_docs.md)

### `preprocess_model`

Occurrences: 1

Context: ..., model, **kwargs):         return model      def preprocess_model(self, model: "PreTrainedModel", config, dtype=Non...

[View in documentation](base.py_docs.md)

### `quant_method`

Occurrences: 4

Context: ...   f"The quantization method {quantization_config.quant_method} does require the model to be pre-quantized."    ...

[View in documentation](base.py_docs.md)

### `quantization_config`

Occurrences: 13

Context: ...ailable, is_torch_available, logging from ..utils.quantization_config import QuantizationConfigMixin, QuantizationMetho...

[View in documentation](base.py_docs.md)

### `quantization_method`

Occurrences: 4

Context: ..."         model.is_quantized = True         model.quantization_method = self.quantization_config.quant_method         i...

[View in documentation](base.py_docs.md)

### `quantization_methods`

Occurrences: 2

Context: ...LES_TO_PATCH_FOR_QUANTIZATION[module_class_name]["quantization_methods"]             ):                 with init_empty_...

[View in documentation](base.py_docs.md)

### `quantizers_utils`

Occurrences: 1

Context: ...QuantizationConfigMixin, QuantizationMethod from .quantizers_utils import get_module_from_name   if is_accelerate_av...

[View in documentation](base.py_docs.md)

### `remove_quantization_config`

Occurrences: 1

Context: ...el_after_weight_loading(model, **kwargs)      def remove_quantization_config(self, model):         """         Remove the quan...

[View in documentation](base.py_docs.md)

### `required_packages`

Occurrences: 2

Context: ...to not convert when quantizing the model.         required_packages (`list[str]`, *optional*):             The list o...

[View in documentation](base.py_docs.md)

### `requires_calibration`

Occurrences: 3

Context: ...s to install prior to using the quantizer         requires_calibration (`bool`):             Whether the quantization me...

[View in documentation](base.py_docs.md)

### `requires_parameters_quantization`

Occurrences: 4

Context: ...s to calibrate the model before using it.         requires_parameters_quantization (`bool`):             Whether the quantization me...

[View in documentation](base.py_docs.md)

### `routed_out`

Occurrences: 3

Context: ...num_experts, -1, hidden_states.shape[-1])         routed_out = torch.zeros_like(hidden_states)         for exp...

[View in documentation](base.py_docs.md)

### `safe_serialization`

Occurrences: 2

Context: ...     def get_state_dict_and_metadata(self, model, safe_serialization=False):         """Get state dict and metadata. U...

[View in documentation](base.py_docs.md)

### `skip_modules`

Occurrences: 4

Context: ...onvert(         model: "PreTrainedModel",         skip_modules: Optional[list[str]] = None,         keep_in_fp32...

[View in documentation](base.py_docs.md)

### `state_dict`

Occurrences: 4

Context: ...:         """         Take needed components from state_dict (those from which `param_needs_quantization` is T...

[View in documentation](base.py_docs.md)

### `target_dtype`

Occurrences: 2

Context: ...  Override this method if you want to adjust the `target_dtype` variable used in `from_pretrained`         to co...

[View in documentation](base.py_docs.md)

### `tie_weights`

Occurrences: 1

Context: ...it_empty_weights` context manager`     tied_model.tie_weights()      tied_params = find_tied_parameters(tied_mo...

[View in documentation](base.py_docs.md)

### `tied_keys`

Occurrences: 4

Context: ...ied_params = find_tied_parameters(tied_model)     tied_keys = sum(tied_params, [])     has_tied_params = len(...

[View in documentation](base.py_docs.md)

### `tied_model`

Occurrences: 3

Context: ... then     # check if it contains tied weights     tied_model = deepcopy(model)  # this has 0 cost since it is ...

[View in documentation](base.py_docs.md)

### `tied_params`

Occurrences: 2

Context: ...ontext manager`     tied_model.tie_weights()      tied_params = find_tied_parameters(tied_model)     tied_keys ...

[View in documentation](base.py_docs.md)

### `torch`

Occurrences: 19

Context: ...TrainedModel  if is_torch_available():     import torch     from torch.nn import ModuleList else:     Mod...

[View in documentation](base.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ...f is_torch_available():     import torch     from torch.nn import ModuleList else:     ModuleList = str  log...

[View in documentation](base.py_docs.md)

### `transformers.models.llama4.modeling_llama4`

Occurrences: 1

Context: ..."""      def __init__(self, config):         from transformers.models.llama4.modeling_llama4 import Llama4TextMLP          super().__init__([L...

[View in documentation](base.py_docs.md)

### `typing`

Occurrences: 1

Context: ...BC, abstractmethod from copy import deepcopy from typing import TYPE_CHECKING, Any, Optional, Union  from ...

[View in documentation](base.py_docs.md)

### `unexpected_keys`

Occurrences: 2

Context: ...keys      def update_unexpected_keys(self, model, unexpected_keys: list[str]) -> list[str]:         return unexpect...

[View in documentation](base.py_docs.md)

### `update_device_map`

Occurrences: 1

Context: ...rained`         """         return dtype      def update_device_map(self, device_map: Optional[dict[str, Any]]) -> Op...

[View in documentation](base.py_docs.md)

### `update_dtype`

Occurrences: 1

Context: ...owing what you are doing."             )      def update_dtype(self, dtype: "torch.dtype") -> "torch.dtype":    ...

[View in documentation](base.py_docs.md)

### `update_ep_plan`

Occurrences: 1

Context: ...an for the scales"         return config      def update_ep_plan(self, config):         "updates the tp plan for t...

[View in documentation](base.py_docs.md)

### `update_expected_keys`

Occurrences: 2

Context: ...         """         return missing_keys      def update_expected_keys(self, model, expected_keys: list[str], loaded_key...

[View in documentation](base.py_docs.md)

### `update_missing_keys`

Occurrences: 1

Context: ...ter_or_buffer(param_name).element_size()      def update_missing_keys(self, model, missing_keys: list[str], prefix: str...

[View in documentation](base.py_docs.md)

### `update_state_dict_with_metadata`

Occurrences: 1

Context: ... quantization"""         return None, {}      def update_state_dict_with_metadata(self, state_dict, metadata):         """Update st...

[View in documentation](base.py_docs.md)

### `update_tp_plan`

Occurrences: 1

Context: ...turn nothing.         """         return      def update_tp_plan(self, config):         "updates the tp plan for t...

[View in documentation](base.py_docs.md)

### `update_unexpected_keys`

Occurrences: 1

Context: ...        """         return expected_keys      def update_unexpected_keys(self, model, unexpected_keys: list[str]) -> list[...

[View in documentation](base.py_docs.md)

### `validate_environment`

Occurrences: 1

Context: ...self.__class__.__name__}."             )      def validate_environment(self, *args, **kwargs):         """         This ...

[View in documentation](base.py_docs.md)

### `which`

Occurrences: 1

Context: ...ake needed components from state_dict (those from which `param_needs_quantization` is True) and create   ...

[View in documentation](base.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...dden_states.shape[-1])         routed_out = torch.zeros_like(hidden_states)         for expert_idx in range(se...

[View in documentation](base.py_docs.md)

