# Keywords: custom_quantization.py

**File**: `examples/quantization/custom_quantization.py`
**Keywords extracted**: 39

---

## Keyword Index

### `AutoModelForCausalLM`

Occurrences: 2

Context: ...mport Any  import torch  from transformers import AutoModelForCausalLM, AutoTokenizer from transformers.quantizers impor...

[View in documentation](custom_quantization.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...h  from transformers import AutoModelForCausalLM, AutoTokenizer from transformers.quantizers import HfQuantizer, ...

[View in documentation](custom_quantization.py_docs.md)

### `CustomConfig`

Occurrences: 3

Context: ...n   @register_quantization_config("custom") class CustomConfig(QuantizationConfigMixin):     def __init__(self):...

[View in documentation](custom_quantization.py_docs.md)

### `CustomQuantizer`

Occurrences: 1

Context: ...config_dict   @register_quantizer("custom") class CustomQuantizer(HfQuantizer):     def __init__(self, quantization...

[View in documentation](custom_quantization.py_docs.md)

### `HfQuantizer`

Occurrences: 2

Context: ...AutoTokenizer from transformers.quantizers import HfQuantizer, register_quantization_config, register_quantizer...

[View in documentation](custom_quantization.py_docs.md)

### `QuantizationConfigMixin`

Occurrences: 3

Context: ...rom transformers.utils.quantization_config import QuantizationConfigMixin   @register_quantization_config("custom") class C...

[View in documentation](custom_quantization.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...ss CustomConfig(QuantizationConfigMixin):     def __init__(self):         self.quant_method = "custom"      ...

[View in documentation](custom_quantization.py_docs.md)

### `__repr__`

Occurrences: 1

Context: ...lf.bits,         }         return output      def __repr__(self):         config_dict = self.to_dict()      ...

[View in documentation](custom_quantization.py_docs.md)

### `_process_model_after_weight_loading`

Occurrences: 1

Context: ...f, model, **kwargs):         return True      def _process_model_after_weight_loading(self, model, **kwargs):         return True      ...

[View in documentation](custom_quantization.py_docs.md)

### `_process_model_before_weight_loading`

Occurrences: 1

Context: ...ype = kwargs.get("dtype", torch.float32)      def _process_model_before_weight_loading(self, model, **kwargs):         return True      ...

[View in documentation](custom_quantization.py_docs.md)

### `config_dict`

Occurrences: 4

Context: ...   return output      def __repr__(self):         config_dict = self.to_dict()         return f"{self.__class__...

[View in documentation](custom_quantization.py_docs.md)

### `default_config_dict`

Occurrences: 2

Context: ...y]:         config_dict = self.to_dict()          default_config_dict = CustomConfig().to_dict()          serializable_...

[View in documentation](custom_quantization.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ... return False   model_8bit = AutoModelForCausalLM.from_pretrained(     "facebook/opt-350m", quantization_config=Cus...

[View in documentation](custom_quantization.py_docs.md)

### `generated_text`

Occurrences: 2

Context: ...return_sequences=1,     no_repeat_ngram_size=2, ) generated_text = tokenizer.decode(output[0], skip_special_tokens...

[View in documentation](custom_quantization.py_docs.md)

### `input_text`

Occurrences: 2

Context: ...utoTokenizer.from_pretrained("facebook/opt-350m") input_text = "once there is" inputs = tokenizer(input_text, ...

[View in documentation](custom_quantization.py_docs.md)

### `is_available`

Occurrences: 1

Context: ...evice = kwargs.get("device", "cuda" if torch.cuda.is_available() else "cpu")         self.dtype = kwargs.get("dt...

[View in documentation](custom_quantization.py_docs.md)

### `is_serializable`

Occurrences: 1

Context: ...f, model, **kwargs):         return True      def is_serializable(self) -> bool:         return True      def is_tr...

[View in documentation](custom_quantization.py_docs.md)

### `is_trainable`

Occurrences: 1

Context: ...zable(self) -> bool:         return True      def is_trainable(self) -> bool:         return False   model_8bit ...

[View in documentation](custom_quantization.py_docs.md)

### `json`

Occurrences: 2

Context: ...import json from typing import Any  import torch  from transf...

[View in documentation](custom_quantization.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...) output = model_8bit.generate(     **inputs,     max_length=100,     num_return_sequences=1,     no_repeat_ng...

[View in documentation](custom_quantization.py_docs.md)

### `no_repeat_ngram_size`

Occurrences: 1

Context: ...  max_length=100,     num_return_sequences=1,     no_repeat_ngram_size=2, ) generated_text = tokenizer.decode(output[0],...

[View in documentation](custom_quantization.py_docs.md)

### `num_bits`

Occurrences: 1

Context: ...> dict[str, Any]:         output = {             "num_bits": self.bits,         }         return output     ...

[View in documentation](custom_quantization.py_docs.md)

### `num_return_sequences`

Occurrences: 1

Context: ...t.generate(     **inputs,     max_length=100,     num_return_sequences=1,     no_repeat_ngram_size=2, ) generated_text =...

[View in documentation](custom_quantization.py_docs.md)

### `quant_method`

Occurrences: 1

Context: ...onfigMixin):     def __init__(self):         self.quant_method = "custom"         self.bits = 8      def to_dict...

[View in documentation](custom_quantization.py_docs.md)

### `quantization_config`

Occurrences: 6

Context: ...onfig, register_quantizer from transformers.utils.quantization_config import QuantizationConfigMixin   @register_quanti...

[View in documentation](custom_quantization.py_docs.md)

### `register_quantization_config`

Occurrences: 2

Context: ... from transformers.quantizers import HfQuantizer, register_quantization_config, register_quantizer from transformers.utils.quant...

[View in documentation](custom_quantization.py_docs.md)

### `register_quantizer`

Occurrences: 2

Context: ...import HfQuantizer, register_quantization_config, register_quantizer from transformers.utils.quantization_config impor...

[View in documentation](custom_quantization.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ... = "once there is" inputs = tokenizer(input_text, return_tensors="pt") output = model_8bit.generate(     **inputs,...

[View in documentation](custom_quantization.py_docs.md)

### `scale_map`

Occurrences: 1

Context: ...ization_config = quantization_config         self.scale_map = {}         self.device = kwargs.get("device", "...

[View in documentation](custom_quantization.py_docs.md)

### `serializable_config_dict`

Occurrences: 3

Context: ...t_config_dict = CustomConfig().to_dict()          serializable_config_dict = {}          for key, value in config_dict.items...

[View in documentation](custom_quantization.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...2, ) generated_text = tokenizer.decode(output[0], skip_special_tokens=True)  print(generated_text) ...

[View in documentation](custom_quantization.py_docs.md)

### `sort_keys`

Occurrences: 1

Context: ...ss__.__name__} {json.dumps(config_dict, indent=2, sort_keys=True)}\n"      def to_diff_dict(self) -> dict[str...

[View in documentation](custom_quantization.py_docs.md)

### `to_dict`

Occurrences: 4

Context: ..._method = "custom"         self.bits = 8      def to_dict(self) -> dict[str, Any]:         output = {      ...

[View in documentation](custom_quantization.py_docs.md)

### `to_diff_dict`

Occurrences: 1

Context: ...nfig_dict, indent=2, sort_keys=True)}\n"      def to_diff_dict(self) -> dict[str, Any]:         config_dict = se...

[View in documentation](custom_quantization.py_docs.md)

### `torch`

Occurrences: 3

Context: ...import json from typing import Any  import torch  from transformers import AutoModelForCausalLM, A...

[View in documentation](custom_quantization.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...t json from typing import Any  import torch  from transformers import AutoModelForCausalLM, AutoTokenizer from t...

[View in documentation](custom_quantization.py_docs.md)

### `transformers.quantizers`

Occurrences: 1

Context: ...s import AutoModelForCausalLM, AutoTokenizer from transformers.quantizers import HfQuantizer, register_quantization_config,...

[View in documentation](custom_quantization.py_docs.md)

### `transformers.utils.quantization_config`

Occurrences: 1

Context: ...ster_quantization_config, register_quantizer from transformers.utils.quantization_config import QuantizationConfigMixin   @register_quanti...

[View in documentation](custom_quantization.py_docs.md)

### `typing`

Occurrences: 1

Context: ...import json from typing import Any  import torch  from transformers impor...

[View in documentation](custom_quantization.py_docs.md)

