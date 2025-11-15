# Keywords: custom_quantization_int8_example.py

**File**: `examples/quantization/custom_quantization_int8_example.py`
**Keywords extracted**: 85

---

## Keyword Index

### `AutoModelForCausalLM`

Occurrences: 2

Context: ...ngface_hub import HfApi  from transformers import AutoModelForCausalLM, AutoTokenizer from transformers.quantizers impor...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...i  from transformers import AutoModelForCausalLM, AutoTokenizer from transformers.quantizers import HfQuantizer, ...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `HfApi`

Occurrences: 2

Context: ...rt init_empty_weights from huggingface_hub import HfApi  from transformers import AutoModelForCausalLM, A...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `HfQuantizer`

Occurrences: 2

Context: ...AutoTokenizer from transformers.quantizers import HfQuantizer, get_module_from_name, register_quantization_conf...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `Int8SymmetricConfig`

Occurrences: 3

Context: ...ister_quantization_config("int8_symmetric") class Int8SymmetricConfig(QuantizationConfigMixin):     """     Configurati...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `Int8SymmetricLinear`

Occurrences: 6

Context: ...n   # Implement INT8 Symmetric Linear layer class Int8SymmetricLinear(torch.nn.Module):     def __init__(self, in_featu...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `Int8SymmetricQuantizer`

Occurrences: 1

Context: ...ict   @register_quantizer("int8_symmetric") class Int8SymmetricQuantizer(HfQuantizer):     """     Implementation of INT8 ...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `QuantizationConfigMixin`

Occurrences: 3

Context: ...rom transformers.utils.quantization_config import QuantizationConfigMixin   # Implement INT8 Symmetric Linear layer class I...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...   )      if not has_been_replaced:         raise ValueError(             "You are loading your model using IN...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `__init__`

Occurrences: 5

Context: ...ass Int8SymmetricLinear(torch.nn.Module):     def __init__(self, in_features, out_features, bias, dtype=torc...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `__repr__`

Occurrences: 1

Context: ..._to_not_convert = modules_to_not_convert      def __repr__(self):         config_dict = self.to_dict()      ...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `_process_model_after_weight_loading`

Occurrences: 1

Context: ...ssing_keys if k not in not_missing_keys]      def _process_model_after_weight_loading(self, model, **kwargs):         """         Post-...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `_process_model_before_weight_loading`

Occurrences: 1

Context: ...uantization_config = quantization_config      def _process_model_before_weight_loading(self, model, **kwargs):         """         Repla...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `_replace_with_int8_symmetric_linear`

Occurrences: 3

Context: ...r layers with INT8 symmetric quantized layers def _replace_with_int8_symmetric_linear(     model,     modules_to_not_convert=None,     ...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `abs_max_per_row`

Occurrences: 2

Context: ...ights but got a quantized weight_scale")          abs_max_per_row = torch.max(torch.abs(param_value), dim=1, keepdi...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `accelerate`

Occurrences: 1

Context: ...rch.nn as nn import torch.nn.functional as F from accelerate import init_empty_weights from huggingface_hub im...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `config_dict`

Occurrences: 4

Context: ...s_to_not_convert      def __repr__(self):         config_dict = self.to_dict()         return f"{self.__class__...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `create_quantized_param`

Occurrences: 1

Context: ...        return True         return False      def create_quantized_param(         self,         model,         param_value...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `create_repo`

Occurrences: 1

Context: ...o_id = "medmekk/Llama-3.2-1B-INT8-CUSTOM"     api.create_repo(repo_id, private=False)     api.upload_folder(fol...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `current_key_name`

Occurrences: 9

Context: ...(     model,     modules_to_not_convert=None,     current_key_name=None,     quantization_config=None,     has_been_...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `current_key_name_str`

Occurrences: 3

Context: ...s not in the `modules_to_not_convert`             current_key_name_str = ".".join(current_key_name)             if not a...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `default_config_dict`

Occurrences: 2

Context: ...ny]:         config_dict = self.to_dict()         default_config_dict = Int8SymmetricConfig().to_dict()          serial...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `dequant_weight`

Occurrences: 2

Context: ...lf.bias = None      def forward(self, x):         dequant_weight = self.weight * self.weight_scale         output ...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `device_map`

Occurrences: 1

Context: ..._config=Int8SymmetricConfig(), dtype=torch.float, device_map="cpu"     )      tokenizer = AutoTokenizer.from_p...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `folder_path`

Occurrences: 1

Context: ...epo(repo_id, private=False)     api.upload_folder(folder_path=output_model_dir, repo_id=repo_id, repo_type="mod...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `forward`

Occurrences: 1

Context: ...      else:             self.bias = None      def forward(self, x):         dequant_weight = self.weight * ...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ..."__main__":     model_int8 = AutoModelForCausalLM.from_pretrained(         "meta-llama/Llama-3.2-1B", quantization_...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `generated_text`

Occurrences: 2

Context: ...nces=1,         no_repeat_ngram_size=2,     )     generated_text = tokenizer.decode(output[0], skip_special_tokens...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `get_module_from_name`

Occurrences: 4

Context: ... from transformers.quantizers import HfQuantizer, get_module_from_name, register_quantization_config, register_quantizer...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `has_been_replaced`

Occurrences: 8

Context: ..._key_name=None,     quantization_config=None,     has_been_replaced=False,     pre_quantized=False, ):     """     Re...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ... F from accelerate import init_empty_weights from huggingface_hub import HfApi  from transformers import AutoModelF...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `in_features`

Occurrences: 7

Context: ...icLinear(torch.nn.Module):     def __init__(self, in_features, out_features, bias, dtype=torch.float32):       ...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `include_buffers`

Occurrences: 1

Context: ...       ):                 with init_empty_weights(include_buffers=True):                     in_features = module.i...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `init_empty_weights`

Occurrences: 2

Context: ...t torch.nn.functional as F from accelerate import init_empty_weights from huggingface_hub import HfApi  from transform...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `input_text`

Occurrences: 2

Context: ...er.from_pretrained("meta-llama/Llama-3.2-1B")     input_text = "once there is"     inputs = tokenizer(input_te...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `is_serializable`

Occurrences: 1

Context: ... loaded.         """         return True      def is_serializable(self, safe_serialization=None):         return Tr...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `is_trainable`

Occurrences: 1

Context: ...None):         return True      @property     def is_trainable(self) -> bool:         return False   # Example u...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `json`

Occurrences: 2

Context: ...import json from typing import Any, Optional  import torch im...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ... versions.     """     modules_to_not_convert = ["lm_head"] if modules_to_not_convert is None else modules_...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `max_length`

Occurrences: 1

Context: ... = model_int8.generate(         **inputs,         max_length=100,         num_return_sequences=1,         no_r...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `missing_keys`

Occurrences: 3

Context: ...device)      def update_missing_keys(self, model, missing_keys: list[str], prefix: str) -> list[str]:         no...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `modules_to_not_convert`

Occurrences: 22

Context: ...eplace_with_int8_symmetric_linear(     model,     modules_to_not_convert=None,     current_key_name=None,     quantization...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `named_children`

Occurrences: 1

Context: ...rent_key_name = []      for name, module in model.named_children():         current_key_name.append(name)         ...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `named_modules`

Occurrences: 1

Context: ...ssing_keys = []         for name, module in model.named_modules():             if isinstance(module, Int8Symmetri...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `no_repeat_ngram_size`

Occurrences: 1

Context: ...ngth=100,         num_return_sequences=1,         no_repeat_ngram_size=2,     )     generated_text = tokenizer.decode(ou...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `not_missing_keys`

Occurrences: 3

Context: ...ys: list[str], prefix: str) -> list[str]:         not_missing_keys = []         for name, module in model.named_modu...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `num_return_sequences`

Occurrences: 1

Context: ...        **inputs,         max_length=100,         num_return_sequences=1,         no_repeat_ngram_size=2,     )     gene...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `out_features`

Occurrences: 9

Context: ...h.nn.Module):     def __init__(self, in_features, out_features, bias, dtype=torch.float32):         super().__in...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `output_model_dir`

Occurrences: 4

Context: ...generated_text)      # Save and upload to HUB     output_model_dir = "Llama-3.2-1B-INT8-CUSTOM"     model_int8.save_...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `param_name`

Occurrences: 5

Context: ... )      def param_needs_quantization(self, model, param_name: str, **kwargs) -> bool:         module, tensor_n...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `param_needs_quantization`

Occurrences: 1

Context: ..._quantized=self.pre_quantized,         )      def param_needs_quantization(self, model, param_name: str, **kwargs) -> bool: ...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `param_value`

Occurrences: 4

Context: ...tized_param(         self,         model,         param_value: "torch.Tensor",         param_name: str,        ...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `pre_quantized`

Occurrences: 10

Context: ...ion_config=None,     has_been_replaced=False,     pre_quantized=False, ):     """     Recursively replaces nn.Lin...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `quant_method`

Occurrences: 1

Context: ...tional[list[str]] = None, **kwargs):         self.quant_method = "int8_symmetric"         self.modules_to_not_co...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `quantization_config`

Occurrences: 15

Context: ...onfig, register_quantizer from transformers.utils.quantization_config import QuantizationConfigMixin   # Implement INT8...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `register_buffer`

Occurrences: 3

Context: ...   self.out_features = out_features          self.register_buffer("weight", torch.zeros((out_features, in_features)...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `register_quantization_config`

Occurrences: 2

Context: ...ntizers import HfQuantizer, get_module_from_name, register_quantization_config, register_quantizer from transformers.utils.quant...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `register_quantizer`

Occurrences: 2

Context: ...t_module_from_name, register_quantization_config, register_quantizer from transformers.utils.quantization_config impor...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `replace_with_int8_symmetric_linear`

Occurrences: 2

Context: ...pop(-1)     return model, has_been_replaced   def replace_with_int8_symmetric_linear(     model, modules_to_not_convert=None, current_...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `repo_id`

Occurrences: 4

Context: ...retrained(output_model_dir)     api = HfApi()     repo_id = "medmekk/Llama-3.2-1B-INT8-CUSTOM"     api.crea...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...er(folder_path=output_model_dir, repo_id=repo_id, repo_type="model") ...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `requires_calibration`

Occurrences: 1

Context: ...ion of INT8 symmetric quantization.      """      requires_calibration = False     requires_parameters_quantization = Tr...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `requires_grad_`

Occurrences: 1

Context: ...d = True                     model._modules[name].requires_grad_(False)          if len(list(module.children())) >...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `requires_parameters_quantization`

Occurrences: 1

Context: ...n.      """      requires_calibration = False     requires_parameters_quantization = True      def __init__(self, quantization_confi...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...once there is"     inputs = tokenizer(input_text, return_tensors="pt").to("cpu")     output = model_int8.generate(...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `safe_serialization`

Occurrences: 1

Context: ...       return True      def is_serializable(self, safe_serialization=None):         return True      @property     def...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...l_dir = "Llama-3.2-1B-INT8-CUSTOM"     model_int8.save_pretrained(output_model_dir)     tokenizer.save_pretrained(o...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `serializable_config_dict`

Occurrences: 3

Context: ...g_dict = Int8SymmetricConfig().to_dict()          serializable_config_dict = {}         for key, value in config_dict.items(...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...     generated_text = tokenizer.decode(output[0], skip_special_tokens=True)     print(generated_text)      # Save and u...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `sort_keys`

Occurrences: 1

Context: ...ss__.__name__} {json.dumps(config_dict, indent=2, sort_keys=True)}\n"      def to_diff_dict(self) -> dict[str...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `target_device`

Occurrences: 3

Context: ... "torch.Tensor",         param_name: str,         target_device: "torch.device",         **kwargs,     ):        ...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `tensor_name`

Occurrences: 8

Context: ...ram_name: str, **kwargs) -> bool:         module, tensor_name = get_module_from_name(model, param_name)        ...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `to_dict`

Occurrences: 3

Context: ...   def __repr__(self):         config_dict = self.to_dict()         return f"{self.__class__.__name__} {jso...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `to_diff_dict`

Occurrences: 1

Context: ...nfig_dict, indent=2, sort_keys=True)}\n"      def to_diff_dict(self) -> dict[str, Any]:         config_dict = se...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `torch`

Occurrences: 17

Context: ...ort json from typing import Any, Optional  import torch import torch.nn as nn import torch.nn.functional ...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `torch.nn`

Occurrences: 3

Context: ... typing import Any, Optional  import torch import torch.nn as nn import torch.nn.functional as F from accele...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ...tional  import torch import torch.nn as nn import torch.nn.functional as F from accelerate import init_empty_weights fr...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...y_weights from huggingface_hub import HfApi  from transformers import AutoModelForCausalLM, AutoTokenizer from t...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `transformers.quantizers`

Occurrences: 1

Context: ...s import AutoModelForCausalLM, AutoTokenizer from transformers.quantizers import HfQuantizer, get_module_from_name, registe...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `transformers.utils.quantization_config`

Occurrences: 1

Context: ...ster_quantization_config, register_quantizer from transformers.utils.quantization_config import QuantizationConfigMixin   # Implement INT8...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `typing`

Occurrences: 1

Context: ...import json from typing import Any, Optional  import torch import torch.n...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `update_missing_keys`

Occurrences: 1

Context: ...scale"] = weight_scale.to(target_device)      def update_missing_keys(self, model, missing_keys: list[str], prefix: str...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `upload_folder`

Occurrences: 1

Context: ...  api.create_repo(repo_id, private=False)     api.upload_folder(folder_path=output_model_dir, repo_id=repo_id, re...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `weight_quantized`

Occurrences: 2

Context: ...  weight_scale = abs_max_per_row / 127.0          weight_quantized = torch.round(param_value / weight_scale).clamp(-...

[View in documentation](custom_quantization_int8_example.py_docs.md)

### `weight_scale`

Occurrences: 8

Context: ... dtype=torch.int8))         self.register_buffer("weight_scale", torch.zeros((out_features, 1), dtype=dtype))   ...

[View in documentation](custom_quantization_int8_example.py_docs.md)

