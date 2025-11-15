# Keywords: quantization_config.py

**File**: `src/transformers/utils/quantization_config.py`
**Keywords extracted**: 283

---

## Keyword Index

### `AOBaseConfig`

Occurrences: 10

Context: ...d: QuantizationMethod     quant_type: Union[str, "AOBaseConfig"]  # noqa: F821     modules_to_not_convert: list ...

[View in documentation](quantization_config.py_docs.md)

### `AWQLinearVersion`

Occurrences: 20

Context: ...OROUND = "auto-round"     MXFP4 = "mxfp4"   class AWQLinearVersion(str, Enum):     GEMM = "gemm"     GEMV = "gemv"  ...

[View in documentation](quantization_config.py_docs.md)

### `AqlmConfig`

Occurrences: 1

Context: ...return loading_attributes_dict   @dataclass class AqlmConfig(QuantizationConfigMixin):     """     This is a w...

[View in documentation](quantization_config.py_docs.md)

### `AutoQuantizationConfig`

Occurrences: 1

Context: ...:         """         Override from_dict, used in AutoQuantizationConfig.from_dict in quantizers/auto.py         """      ...

[View in documentation](quantization_config.py_docs.md)

### `AutoRound`

Occurrences: 1

Context: ...ou can play with a model that has been     loaded AutoRound quantization.      Args:         bits (`int`, *op...

[View in documentation](quantization_config.py_docs.md)

### `AutoRoundConfig`

Occurrences: 1

Context: ...}         return unused_kwargs   @dataclass class AutoRoundConfig(QuantizationConfigMixin):     """This is a wrappe...

[View in documentation](quantization_config.py_docs.md)

### `AutoTokenizer`

Occurrences: 1

Context: ...sed on the shape of example input     tokenizer = AutoTokenizer.from_pretrained(model_name)     input_text = "Wha...

[View in documentation](quantization_config.py_docs.md)

### `AwqBackendPackingMethod`

Occurrences: 10

Context: ...or(f"Unknown AWQLinearVersion {version}")   class AwqBackendPackingMethod(str, Enum):     AUTOAWQ = "autoawq"     LLMAWQ = ...

[View in documentation](quantization_config.py_docs.md)

### `AwqConfig`

Occurrences: 1

Context: ...ig_dict)         return config   @dataclass class AwqConfig(QuantizationConfigMixin):     """     This is a w...

[View in documentation](quantization_config.py_docs.md)

### `BaseQuantizeConfig`

Occurrences: 2

Context: ...gMixin):     """     This is wrapper around hqq's BaseQuantizeConfig.      Args:         nbits (`int`, *optional*, def...

[View in documentation](quantization_config.py_docs.md)

### `BitBlas`

Occurrences: 1

Context: ...ting axis=1 as faster backends such as TorchAO or BitBlas are only compatible with it.")          if axis n...

[View in documentation](quantization_config.py_docs.md)

### `BitNet`

Occurrences: 2

Context: ...in):     """     Configuration class for applying BitNet quantization.      Args:         modules_to_not_c...

[View in documentation](quantization_config.py_docs.md)

### `BitNetQuantConfig`

Occurrences: 1

Context: ...ype=quant_type, **config_dict)   @dataclass class BitNetQuantConfig(QuantizationConfigMixin):     """     Configurati...

[View in documentation](quantization_config.py_docs.md)

### `BitsAndBytesConfig`

Occurrences: 2

Context: ...eturn serializable_config_dict   @dataclass class BitsAndBytesConfig(QuantizationConfigMixin):     """     This is a w...

[View in documentation](quantization_config.py_docs.md)

### `CompressedTensorsConfig`

Occurrences: 3

Context: ...epted_weights} but found {self.weights}")   class CompressedTensorsConfig(QuantizationConfigMixin):     """     This is a w...

[View in documentation](quantization_config.py_docs.md)

### `CompressionFormat`

Occurrences: 2

Context: ...om compressed_tensors.config import (             CompressionFormat,             SparsityCompressionConfig,         )...

[View in documentation](quantization_config.py_docs.md)

### `Config`

Occurrences: 2

Context: ...rom quark.torch.quantization.config.config import Config         else:             raise ImportError(     ...

[View in documentation](quantization_config.py_docs.md)

### `EetqConfig`

Occurrences: 1

Context: ...but found {self.activations}")   @dataclass class EetqConfig(QuantizationConfigMixin):     """     This is a w...

[View in documentation](quantization_config.py_docs.md)

### `Enum`

Occurrences: 5

Context: ...s import dataclass, is_dataclass from enum import Enum from inspect import Parameter, signature from typ...

[View in documentation](quantization_config.py_docs.md)

### `ExllamaVersion`

Occurrences: 13

Context: ...          return serializable_config_dict   class ExllamaVersion(int, Enum):     ONE = 1     TWO = 2   @dataclass ...

[View in documentation](quantization_config.py_docs.md)

### `ForwardRef`

Occurrences: 1

Context: ...    config_groups (`typing.dict[str, typing.Union[ForwardRef('QuantizationScheme'), typing.list[str]]]`, *opti...

[View in documentation](quantization_config.py_docs.md)

### `HiggsConfig`

Occurrences: 2

Context: ...return loading_attributes_dict   @dataclass class HiggsConfig(QuantizationConfigMixin):     """     HiggsConfig...

[View in documentation](quantization_config.py_docs.md)

### `HqqConfig`

Occurrences: 2

Context: ...eturn_unused_kwargs, **kwargs)   @dataclass class HqqConfig(QuantizationConfigMixin):     """     This is wra...

[View in documentation](quantization_config.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...n/env python # coding=utf-8  # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # Modifications C...

[View in documentation](quantization_config.py_docs.md)

### `ImportError`

Occurrences: 3

Context: ...aseQuantizeConfig         else:             raise ImportError(                 "A valid HQQ version (>=0.2.1) i...

[View in documentation](quantization_config.py_docs.md)

### `Int4CPULayout`

Occurrences: 2

Context: ...e:                     from torchao.dtypes import Int4CPULayout                      quant_type_kwargs["layout"] ...

[View in documentation](quantization_config.py_docs.md)

### `Int4XPULayout`

Occurrences: 2

Context: ...                       from torchao.dtypes import Int4XPULayout                         from torchao.quantization...

[View in documentation](quantization_config.py_docs.md)

### `JsonExporterConfig`

Occurrences: 4

Context: ...     from quark.torch.export.config.config import JsonExporterConfig             from quark.torch.export.main_export.q...

[View in documentation](quantization_config.py_docs.md)

### `ModelCloud`

Occurrences: 1

Context: ...able`. Ref gptqmodel backends: https://github.com/ModelCloud/GPTQModel/blob/main/gptqmodel/utils/backend.py   ...

[View in documentation](quantization_config.py_docs.md)

### `NoneType`

Occurrences: 9

Context: ...r that arguments are correct - also replaces some NoneType arguments with their default values.         """ ...

[View in documentation](quantization_config.py_docs.md)

### `NotImplementedError`

Occurrences: 3

Context: ... and "awq" not in quant_method:             raise NotImplementedError(                 "Failed to convert to auto_round...

[View in documentation](quantization_config.py_docs.md)

### `Parameter`

Occurrences: 3

Context: ...taclass from enum import Enum from inspect import Parameter, signature from typing import Any, Optional, Unio...

[View in documentation](quantization_config.py_docs.md)

### `PathLike`

Occurrences: 2

Context: ...  def to_json_file(self, json_file_path: str | os.PathLike):         """         Save this instance to a JSO...

[View in documentation](quantization_config.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...ence between the config instance and the default `PreTrainedConfig()`                 is serialized to JSON string. ...

[View in documentation](quantization_config.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ... for `from_pretrained` method in                 `PreTrainedModel`.             kwargs (`dict[str, Any]`):         ...

[View in documentation](quantization_config.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 1

Context: ...r instance saved                     using the [`~PreTrainedTokenizer.save_pretrained`] method, e.g., `./my_model_direc...

[View in documentation](quantization_config.py_docs.md)

### `PreTrainedTokenizerBase`

Occurrences: 1

Context: ...rs are (2, 3, 4, 8).         tokenizer (`str` or `PreTrainedTokenizerBase`, *optional*):             The tokenizer used to ...

[View in documentation](quantization_config.py_docs.md)

### `QuantConfigParser`

Occurrences: 2

Context: ...rch.export.main_export.quant_config_parser import QuantConfigParser             from quark.torch.quantization.config....

[View in documentation](quantization_config.py_docs.md)

### `QuantizationArgs`

Occurrences: 2

Context: ..., 'frozen'         kv_cache_scheme (`typing.Union[QuantizationArgs, NoneType]`, *optional*):             specifies q...

[View in documentation](quantization_config.py_docs.md)

### `QuantizationConfig`

Occurrences: 4

Context: ... config instance and the default                 `QuantizationConfig()` is serialized to JSON file.         """       ...

[View in documentation](quantization_config.py_docs.md)

### `QuantizationConfigMixin`

Occurrences: 25

Context: ...utoawq"     LLMAWQ = "llm-awq"   @dataclass class QuantizationConfigMixin:     """     Mixin class for quantization config ...

[View in documentation](quantization_config.py_docs.md)

### `QuantizationMethod`

Occurrences: 23

Context: ...ch  logger = logging.get_logger(__name__)   class QuantizationMethod(str, Enum):     BITS_AND_BYTES = "bitsandbytes"  ...

[View in documentation](quantization_config.py_docs.md)

### `QuantizationScheme`

Occurrences: 3

Context: ...roups (`typing.dict[str, typing.Union[ForwardRef('QuantizationScheme'), typing.list[str]]]`, *optional*):             ...

[View in documentation](quantization_config.py_docs.md)

### `QuantizationStatus`

Occurrences: 4

Context: ...rmat if not `dense`         quantization_status (`QuantizationStatus`, *optional*, defaults to `"initialized"`):      ...

[View in documentation](quantization_config.py_docs.md)

### `QuantoConfig`

Occurrences: 1

Context: ...se until we support training")   @dataclass class QuantoConfig(QuantizationConfigMixin):     """     This is a w...

[View in documentation](quantization_config.py_docs.md)

### `QuarkConfig`

Occurrences: 1

Context: ...ust be a tuple of two positive integers")   class QuarkConfig(QuantizationConfigMixin):     def __init__(      ...

[View in documentation](quantization_config.py_docs.md)

### `SparsityCompressionConfig`

Occurrences: 4

Context: ...            from compressed_tensors.config import SparsityCompressionConfig             from compressed_tensors.quantization ...

[View in documentation](quantization_config.py_docs.md)

### `TorchAoConfig`

Occurrences: 7

Context: ...s_to_not_convert = ["lm_head"]   @dataclass class TorchAoConfig(QuantizationConfigMixin):     quant_method: Quant...

[View in documentation](quantization_config.py_docs.md)

### `TypeError`

Occurrences: 20

Context: ...if not isinstance(value, bool):             raise TypeError("load_in_4bit must be a boolean")          if sel...

[View in documentation](quantization_config.py_docs.md)

### `ValueError`

Occurrences: 62

Context: ...inearVersion.IPEX         else:             raise ValueError(f"Unknown AWQLinearVersion {version}")   class Aw...

[View in documentation](quantization_config.py_docs.md)

### `VptqConfig`

Occurrences: 1

Context: ...packed should always be True")   @dataclass class VptqConfig(QuantizationConfigMixin):     """     This is a w...

[View in documentation](quantization_config.py_docs.md)

### `VptqLayerConfig`

Occurrences: 2

Context: ...r_weights_not_to_quantize = []   @dataclass class VptqLayerConfig(QuantizationConfigMixin):     """     This is use...

[View in documentation](quantization_config.py_docs.md)

### `ZeroPointDomain`

Occurrences: 2

Context: ...from torchao.quantization.quant_primitives import ZeroPointDomain                          quant_type_kwargs["layou...

[View in documentation](quantization_config.py_docs.md)

### `__init__`

Occurrences: 20

Context: ...b=readme-ov-file#specify-backend     """      def __init__(         self,         bits: int = 4,         gro...

[View in documentation](quantization_config.py_docs.md)

### `__iter__`

Occurrences: 1

Context: ...     return copy.deepcopy(self.__dict__)      def __iter__(self):         """allows `dict(obj)` for situatio...

[View in documentation](quantization_config.py_docs.md)

### `__repr__`

Occurrences: 3

Context: ...).items():             yield attr, value      def __repr__(self):         return f"{self.__class__.__name__}...

[View in documentation](quantization_config.py_docs.md)

### `__version__`

Occurrences: 1

Context: ..._quark_available():             from quark import __version__ as quark_version             from quark.torch.exp...

[View in documentation](quantization_config.py_docs.md)

### `_get_ao_version`

Occurrences: 3

Context: ...      self.post_init()      @staticmethod     def _get_ao_version() -> version.Version:         """Centralized chec...

[View in documentation](quantization_config.py_docs.md)

### `_get_torchao_quant_type_to_method`

Occurrences: 3

Context: ...nt_type and its kwargs."""         methods = self._get_torchao_quant_type_to_method()          if self.quant_type not in methods:    ...

[View in documentation](quantization_config.py_docs.md)

### `_validate_string_quant_type`

Occurrences: 2

Context: ...sinstance(self.quant_type, str):             self._validate_string_quant_type()         elif ao_version > version.parse("0.9.0"...

[View in documentation](quantization_config.py_docs.md)

### `about`

Occurrences: 11

Context: ...ationConfigMixin):     """This is a wrapper class about all possible attributes and features that you can...

[View in documentation](quantization_config.py_docs.md)

### `abs_max`

Occurrences: 8

Context: ... forward_method (`str`, *optional*, defaults to `"abs_max"`):             The scaling to use for the forwar...

[View in documentation](quantization_config.py_docs.md)

### `accepted_activations`

Occurrences: 3

Context: ...ghts = ["float8", "int8", "int4", "int2"]         accepted_activations = [None, "int8", "float8"]         if self.weight...

[View in documentation](quantization_config.py_docs.md)

### `accepted_weights`

Occurrences: 6

Context: ...er that arguments are correct         """         accepted_weights = ["float8", "int8", "int4", "int2"]         acce...

[View in documentation](quantization_config.py_docs.md)

### `activation_scale_ub`

Occurrences: 5

Context: ...using fbgemm fp8 quantization.      Args:         activation_scale_ub (`float`, *optional*, defaults to 1200.0):       ...

[View in documentation](quantization_config.py_docs.md)

### `activation_scheme`

Occurrences: 8

Context: ...ed mainly for deepseek models.      Args:         activation_scheme (`str`, *optional*, defaults to `"dynamic"`):    ...

[View in documentation](quantization_config.py_docs.md)

### `ao_version`

Occurrences: 4

Context: ...lidate configuration and set defaults."""         ao_version = self._get_ao_version()          # Handle quant_...

[View in documentation](quantization_config.py_docs.md)

### `attributes_dict`

Occurrences: 6

Context: ...()      def get_loading_attributes(self):         attributes_dict = copy.deepcopy(self.__dict__)         loading_at...

[View in documentation](quantization_config.py_docs.md)

### `auto_awq`

Occurrences: 1

Context: ...ng `auto-awq` library awq quantization relying on auto_awq backend.      Args:         bits (`int`, *optiona...

[View in documentation](quantization_config.py_docs.md)

### `auto_gptq`

Occurrences: 2

Context: ...ng `optimum` api for gptq quantization relying on auto_gptq backend.      Args:         bits (`int`):        ...

[View in documentation](quantization_config.py_docs.md)

### `auto_round`

Occurrences: 5

Context: ....backend = backend         self.packing_format = "auto_round:gptq"         if kwargs is not None:             ...

[View in documentation](quantization_config.py_docs.md)

### `auto_trainable`

Occurrences: 5

Context: ... be used. Valid values for gptqmodel are `auto`, `auto_trainable` and more. For auto-gptq, only             valid ...

[View in documentation](quantization_config.py_docs.md)

### `autogptq_version`

Occurrences: 3

Context: ....metadata.version("optimum"))                     autogptq_version = version.parse(importlib.metadata.version("auto_...

[View in documentation](quantization_config.py_docs.md)

### `awq_version_supports_exllama`

Occurrences: 3

Context: ....version == AWQLinearVersion.EXLLAMA:             awq_version_supports_exllama = False             MIN_AWQ_VERSION = "0.2.0"    ...

[View in documentation](quantization_config.py_docs.md)

### `awq_version_supports_fusing`

Occurrences: 3

Context: ...          )          if self.do_fuse:             awq_version_supports_fusing = False             MIN_AWQ_VERSION = "0.1.7"    ...

[View in documentation](quantization_config.py_docs.md)

### `awq_version_supports_non_conversion`

Occurrences: 3

Context: ...f.modules_to_not_convert is not None:             awq_version_supports_non_conversion = False             MIN_AWQ_VERSION = "0.1.8"    ...

[View in documentation](quantization_config.py_docs.md)

### `backward_dtype`

Occurrences: 7

Context: ...ter for PTQ, `"quest"` is better for QAT.         backward_dtype (`str`, *optional*, defaults to `"bf16"`):       ...

[View in documentation](quantization_config.py_docs.md)

### `batch_size`

Occurrences: 6

Context: ...re preceding the first Transformer block.         batch_size (`int`, *optional*, defaults to 1):             T...

[View in documentation](quantization_config.py_docs.md)

### `being`

Occurrences: 1

Context: ... is useful to exclude certain linear modules from being quantized.             The block to quantize can ...

[View in documentation](quantization_config.py_docs.md)

### `bits`

Occurrences: 42

Context: ...loaded AutoRound quantization.      Args:         bits (`int`, *optional*, defaults to 4):             T...

[View in documentation](quantization_config.py_docs.md)

### `block_name_to_quantize`

Occurrences: 5

Context: ... sequence length that the model can take.         block_name_to_quantize (`str`, *optional*):             The transformers...

[View in documentation](quantization_config.py_docs.md)

### `cache_block_outputs`

Occurrences: 4

Context: ...            to `{"version": 1}` if unset.         cache_block_outputs (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](quantization_config.py_docs.md)

### `cache_implementation`

Occurrences: 1

Context: ...erate(**input_ids, max_new_tokens=MAX_NEW_TOKENS, cache_implementation="static")     # manually ran finalize_autoquant i...

[View in documentation](quantization_config.py_docs.md)

### `checkpoint_format`

Occurrences: 4

Context: ... through the previously quantized layers.         checkpoint_format (`str`, *optional*, defaults to `"gptq"`):       ...

[View in documentation](quantization_config.py_docs.md)

### `class`

Occurrences: 48

Context: ...rt torch  logger = logging.get_logger(__name__)   class QuantizationMethod(str, Enum):     BITS_AND_BYTES...

[View in documentation](quantization_config.py_docs.md)

### `compressed_tensors`

Occurrences: 6

Context: ...ation config options.     It is a wrapper around `compressed_tensors.QuantizationConfig`     Args:         config_grou...

[View in documentation](quantization_config.py_docs.md)

### `compressed_tensors.config`

Occurrences: 2

Context: ..._compressed_tensors_available():             from compressed_tensors.config import SparsityCompressionConfig             from...

[View in documentation](quantization_config.py_docs.md)

### `compressed_tensors.quantization`

Occurrences: 2

Context: ...import SparsityCompressionConfig             from compressed_tensors.quantization import QuantizationConfig         else:          ...

[View in documentation](quantization_config.py_docs.md)

### `compute_capability`

Occurrences: 2

Context: ...    if torch.cuda.is_available():                 compute_capability = torch.cuda.get_device_capability()             ...

[View in documentation](quantization_config.py_docs.md)

### `config`

Occurrences: 48

Context: ...igMixin:     """     Mixin class for quantization config     """      quant_method: QuantizationMethod    ...

[View in documentation](quantization_config.py_docs.md)

### `config_dict`

Occurrences: 48

Context: ...onMethod      @classmethod     def from_dict(cls, config_dict, return_unused_kwargs=False, **kwargs):         "...

[View in documentation](quantization_config.py_docs.md)

### `config_for_layers`

Occurrences: 5

Context: ...e`): calculate proxy error for each layer         config_for_layers (`Dict`, *optional*, defaults to `{}`): quantizat...

[View in documentation](quantization_config.py_docs.md)

### `config_from_dict`

Occurrences: 2

Context: ...if needed         from torchao.core.config import config_from_dict          quant_type = config_from_dict(quant_type...

[View in documentation](quantization_config.py_docs.md)

### `config_groups`

Occurrences: 6

Context: ...sed_tensors.QuantizationConfig`     Args:         config_groups (`typing.dict[str, typing.Union[ForwardRef('Quant...

[View in documentation](quantization_config.py_docs.md)

### `config_to_dict`

Occurrences: 2

Context: ...ation             from torchao.core.config import config_to_dict              # For now we assume there is 1 confi...

[View in documentation](quantization_config.py_docs.md)

### `copy`

Occurrences: 10

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](quantization_config.py_docs.md)

### `custom_mode`

Occurrences: 2

Context: ...is might be e.g. `"fp8"` or `"awq"`.         self.custom_mode = kwargs["quant_method"]         self.legacy = "e...

[View in documentation](quantization_config.py_docs.md)

### `damp_percent`

Occurrences: 6

Context: ... 128 and -1 uses per-column quantization.         damp_percent (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](quantization_config.py_docs.md)

### `dataclass`

Occurrences: 20

Context: ...ata import json import os from dataclasses import dataclass, is_dataclass from enum import Enum from inspect ...

[View in documentation](quantization_config.py_docs.md)

### `dataclasses`

Occurrences: 3

Context: ...limitations under the License. import copy import dataclasses import importlib.metadata import json import os f...

[View in documentation](quantization_config.py_docs.md)

### `default_config_dict`

Occurrences: 7

Context: ...()          # get the default config dict         default_config_dict = HqqConfig().to_dict()          serializable_con...

[View in documentation](quantization_config.py_docs.md)

### `desc_act`

Occurrences: 4

Context: ... for dampening. Recommended value is 0.1.         desc_act (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](quantization_config.py_docs.md)

### `device_map`

Occurrences: 3

Context: ... = AutoModelForCausalLM.from_pretrained(model_id, device_map="cuda", dtype=torch.bfloat16, quantization_config...

[View in documentation](quantization_config.py_docs.md)

### `dict`

Occurrences: 68

Context: ...ameters.          Args:             config_dict (`dict[str, Any]`):                 Dictionary that will...

[View in documentation](quantization_config.py_docs.md)

### `disable_exllama`

Occurrences: 5

Context: ...dict = super().to_dict()         config_dict.pop("disable_exllama", None)         return config_dict      def to_di...

[View in documentation](quantization_config.py_docs.md)

### `do_fuse`

Occurrences: 10

Context: ...their own models using `llm-awq` library.         do_fuse (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](quantization_config.py_docs.md)

### `dynamic_config`

Occurrences: 5

Context: ...s performed. Supported values are 0 or 1.         dynamic_config (dict, *optional*):             Parameters for dy...

[View in documentation](quantization_config.py_docs.md)

### `enable_norm`

Occurrences: 4

Context: ...tq config params for each layer     Args:         enable_norm (`bool`, *optional*, defaults to `True`): to cont...

[View in documentation](quantization_config.py_docs.md)

### `enable_perm`

Occurrences: 4

Context: ...ntrol if we have scale/bias for fp-weight         enable_perm (`bool`, *optional*, defaults to `True`): to perm...

[View in documentation](quantization_config.py_docs.md)

### `enable_proxy_error`

Occurrences: 6

Context: ...class about `vptq` parameters.      Args:         enable_proxy_error (`bool`, *optional*, defaults to `False`): calcul...

[View in documentation](quantization_config.py_docs.md)

### `enum`

Occurrences: 1

Context: ...m dataclasses import dataclass, is_dataclass from enum import Enum from inspect import Parameter, signat...

[View in documentation](quantization_config.py_docs.md)

### `exllama_config`

Occurrences: 25

Context: ...ic to the exllama backend with act-order.         exllama_config (`dict[str, Any]`, *optional*):             The e...

[View in documentation](quantization_config.py_docs.md)

### `exllama_version`

Occurrences: 4

Context: ...Version.ONE, ExllamaVersion.TWO]:                 exllama_version = self.exllama_config["version"]                 ...

[View in documentation](quantization_config.py_docs.md)

### `finalize_autoquant`

Occurrences: 3

Context: ...cache_implementation="static")     # manually ran finalize_autoquant if needed     if hasattr(quantized_model, "finali...

[View in documentation](quantization_config.py_docs.md)

### `forward_dtype`

Occurrences: 9

Context: ...tion using the FPQuant method.      Args:         forward_dtype (`str`, *optional*, defaults to `"nvfp4"`):      ...

[View in documentation](quantization_config.py_docs.md)

### `forward_method`

Occurrences: 8

Context: ...   The dtype to use for the forward pass.         forward_method (`str`, *optional*, defaults to `"abs_max"`):    ...

[View in documentation](quantization_config.py_docs.md)

### `fp_quant`

Occurrences: 1

Context: ...   FP8 = "fp8"     QUARK = "quark"     FPQUANT = "fp_quant"     AUTOROUND = "auto-round"     MXFP4 = "mxfp4"...

[View in documentation](quantization_config.py_docs.md)

### `from`

Occurrences: 50

Context: ...s import importlib.metadata import json import os from dataclasses import dataclass, is_dataclass from e...

[View in documentation](quantization_config.py_docs.md)

### `from_custom_config`

Occurrences: 1

Context: ...            self.quant_config = QuantConfigParser.from_custom_config(kwargs, is_bias_quantized=False)             self...

[View in documentation](quantization_config.py_docs.md)

### `from_dict`

Occurrences: 10

Context: ...hod: QuantizationMethod      @classmethod     def from_dict(cls, config_dict, return_unused_kwargs=False, **k...

[View in documentation](quantization_config.py_docs.md)

### `from_dict_optimum`

Occurrences: 1

Context: ...      return quant_dict      @classmethod     def from_dict_optimum(cls, config_dict):         """         Get compat...

[View in documentation](quantization_config.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...urn a list of unused keyword arguments. Used for `from_pretrained` method in                 `PreTrainedModel`.    ...

[View in documentation](quantization_config.py_docs.md)

### `from_str`

Occurrences: 2

Context: ...ama"     IPEX = "ipex"      @staticmethod     def from_str(version: str):         version = version.lower() ...

[View in documentation](quantization_config.py_docs.md)

### `fuse_max_seq_len`

Occurrences: 10

Context: ... mlp layers together for faster inference         fuse_max_seq_len (`int`, *optional*):             The Maximum sequ...

[View in documentation](quantization_config.py_docs.md)

### `get_apply_tensor_subclass`

Occurrences: 1

Context: ...       "autoquant": autoquant,         }      def get_apply_tensor_subclass(self):         """Create the appropriate quantiza...

[View in documentation](quantization_config.py_docs.md)

### `get_device_capability`

Occurrences: 1

Context: ...:                 compute_capability = torch.cuda.get_device_capability()                 major, minor = compute_capabili...

[View in documentation](quantization_config.py_docs.md)

### `get_loading_attributes`

Occurrences: 6

Context: ... must be greater than 0 or equal to -1")      def get_loading_attributes(self):         loading_attributes_dict = {"backen...

[View in documentation](quantization_config.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...h_available():     import torch  logger = logging.get_logger(__name__)   class QuantizationMethod(str, Enum): ...

[View in documentation](quantization_config.py_docs.md)

### `global_compression_ratio`

Occurrences: 4

Context: ...ache. If None, kv cache is not quantized.         global_compression_ratio (`typing.Union[float, NoneType]`, *optional*):   ...

[View in documentation](quantization_config.py_docs.md)

### `group_num`

Occurrences: 4

Context: ... to `True`): to perm input_channel or not         group_num (`int`, *optional*, defaults to `1`): how many si...

[View in documentation](quantization_config.py_docs.md)

### `group_size`

Occurrences: 37

Context: ...e to, supported numbers are (2, 3, 4, 8).         group_size (`int`, *optional*, defaults to 128): Group-size ...

[View in documentation](quantization_config.py_docs.md)

### `hadamard_group_size`

Occurrences: 15

Context: ...ights. Needed for QAT over layer weights.         hadamard_group_size (`int`, *optional*):             The group size f...

[View in documentation](quantization_config.py_docs.md)

### `hadamard_size`

Occurrences: 7

Context: ...near layers that should not be quantized.         hadamard_size (int, *optional*, defaults to 512):             H...

[View in documentation](quantization_config.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...e:             required_keys = [                 "hidden_size",                 "num_attention_heads",         ...

[View in documentation](quantization_config.py_docs.md)

### `hqq.core.quantize`

Occurrences: 1

Context: ...:         if is_hqq_available():             from hqq.core.quantize import BaseQuantizeConfig as HQQBaseQuantizeConfi...

[View in documentation](quantization_config.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...e,     is_torchao_available,     logging, ) from .import_utils import is_auto_gptq_available   if is_torch_avail...

[View in documentation](quantization_config.py_docs.md)

### `importlib.metadata`

Occurrences: 11

Context: ...he License. import copy import dataclasses import importlib.metadata import json import os from dataclasses import dat...

[View in documentation](quantization_config.py_docs.md)

### `in_features`

Occurrences: 3

Context: ...m: int = 1,         group_size: int = -1,         in_features: int = -1,         indices_as_float: bool = False...

[View in documentation](quantization_config.py_docs.md)

### `in_group_size`

Occurrences: 6

Context: ...class about `aqlm` parameters.      Args:         in_group_size (`int`, *optional*, defaults to 8):             T...

[View in documentation](quantization_config.py_docs.md)

### `include_input_output_embeddings`

Occurrences: 5

Context: ... | None     quant_type_kwargs: dict[str, Any]     include_input_output_embeddings: bool     untie_embedding_weights: bool      """T...

[View in documentation](quantization_config.py_docs.md)

### `indices_as_float`

Occurrences: 4

Context: ...efaults to `-1`): depends on out-features         indices_as_float (`bool`, *optional*, defaults to `False`): for Fi...

[View in documentation](quantization_config.py_docs.md)

### `inner_k_tiles`

Occurrences: 1

Context: ...o keyword arguments             `group_size` and `inner_k_tiles` currently. More API examples and documentation o...

[View in documentation](quantization_config.py_docs.md)

### `input_channel`

Occurrences: 1

Context: ...(`bool`, *optional*, defaults to `True`): to perm input_channel or not         group_num (`int`, *optional*, defa...

[View in documentation](quantization_config.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...input_text = "What are we having for dinner?"     input_ids = tokenizer(input_text, return_tensors="pt").to("...

[View in documentation](quantization_config.py_docs.md)

### `input_text`

Occurrences: 2

Context: ...r = AutoTokenizer.from_pretrained(model_name)     input_text = "What are we having for dinner?"     input_ids ...

[View in documentation](quantization_config.py_docs.md)

### `inspect`

Occurrences: 1

Context: ...ataclass, is_dataclass from enum import Enum from inspect import Parameter, signature from typing import An...

[View in documentation](quantization_config.py_docs.md)

### `instance`

Occurrences: 28

Context: ...str | os.PathLike):         """         Save this instance to a JSON file.          Args:             json_f...

[View in documentation](quantization_config.py_docs.md)

### `invalid_kwargs`

Occurrences: 3

Context: ...rameter.POSITIONAL_OR_KEYWORD]         }          invalid_kwargs = set(self.quant_type_kwargs) - valid_kwargs     ...

[View in documentation](quantization_config.py_docs.md)

### `is_auto_awq_available`

Occurrences: 4

Context: ...ckaging import version  from ..utils import (     is_auto_awq_available,     is_compressed_tensors_available,     is_gptq...

[View in documentation](quantization_config.py_docs.md)

### `is_auto_gptq_available`

Occurrences: 2

Context: ...ailable,     logging, ) from .import_utils import is_auto_gptq_available   if is_torch_available():     import torch  logg...

[View in documentation](quantization_config.py_docs.md)

### `is_available`

Occurrences: 5

Context: ... run this function             if not (torch.cuda.is_available() or torch.xpu.is_available()):                 r...

[View in documentation](quantization_config.py_docs.md)

### `is_bias_quantized`

Occurrences: 1

Context: ...ig = QuantConfigParser.from_custom_config(kwargs, is_bias_quantized=False)             self.json_export_config = Json...

[View in documentation](quantization_config.py_docs.md)

### `is_compressed_tensors_available`

Occurrences: 2

Context: ...m ..utils import (     is_auto_awq_available,     is_compressed_tensors_available,     is_gptqmodel_available,     is_hqq_available...

[View in documentation](quantization_config.py_docs.md)

### `is_dataclass`

Occurrences: 2

Context: ...json import os from dataclasses import dataclass, is_dataclass from enum import Enum from inspect import Paramet...

[View in documentation](quantization_config.py_docs.md)

### `is_gptqmodel_available`

Occurrences: 2

Context: ...ailable,     is_compressed_tensors_available,     is_gptqmodel_available,     is_hqq_available,     is_quark_available,   ...

[View in documentation](quantization_config.py_docs.md)

### `is_hqq_available`

Occurrences: 2

Context: ...ensors_available,     is_gptqmodel_available,     is_hqq_available,     is_quark_available,     is_torch_available, ...

[View in documentation](quantization_config.py_docs.md)

### `is_indice_packed`

Occurrences: 6

Context: ...al*, defaults to `False`): for Finetuning         is_indice_packed (`bool`, *optional*, defaults to `True`): should ...

[View in documentation](quantization_config.py_docs.md)

### `is_quantizable`

Occurrences: 1

Context: ...bit_use_double_quant must be a boolean")      def is_quantizable(self):         r"""         Returns `True` if the...

[View in documentation](quantization_config.py_docs.md)

### `is_quantization_compressed`

Occurrences: 2

Context: ....run_compressed = False             elif not self.is_quantization_compressed:                 logger.warning(                 ...

[View in documentation](quantization_config.py_docs.md)

### `is_quantized`

Occurrences: 2

Context: ...sed": self.run_compressed}      @property     def is_quantized(self):         return bool(self.quantization_conf...

[View in documentation](quantization_config.py_docs.md)

### `is_quark_available`

Occurrences: 2

Context: ...is_gptqmodel_available,     is_hqq_available,     is_quark_available,     is_torch_available,     is_torchao_available...

[View in documentation](quantization_config.py_docs.md)

### `is_sparsification_compressed`

Occurrences: 2

Context: ...      if self.run_compressed:             if self.is_sparsification_compressed:                 logger.warning(                 ...

[View in documentation](quantization_config.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...    is_hqq_available,     is_quark_available,     is_torch_available,     is_torchao_available,     logging, ) from .i...

[View in documentation](quantization_config.py_docs.md)

### `is_torchao_available`

Occurrences: 3

Context: ...  is_quark_available,     is_torch_available,     is_torchao_available,     logging, ) from .import_utils import is_auto...

[View in documentation](quantization_config.py_docs.md)

### `json`

Occurrences: 7

Context: ...port dataclasses import importlib.metadata import json import os from dataclasses import dataclass, is_d...

[View in documentation](quantization_config.py_docs.md)

### `json_export_config`

Occurrences: 3

Context: ...kwargs, is_bias_quantized=False)             self.json_export_config = JsonExporterConfig()         else:             ...

[View in documentation](quantization_config.py_docs.md)

### `json_file_path`

Occurrences: 3

Context: ...        return config      def to_json_file(self, json_file_path: str | os.PathLike):         """         Save thi...

[View in documentation](quantization_config.py_docs.md)

### `json_string`

Occurrences: 2

Context: ...         config_dict = self.to_dict()             json_string = json.dumps(config_dict, indent=2, sort_keys=Tru...

[View in documentation](quantization_config.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...mple: `modules_in_block_to_quantize =[["self_attn.k_proj", "self_attn.v_proj", "self_attn.q_proj"], ["self...

[View in documentation](quantization_config.py_docs.md)

### `kv_cache_scheme`

Occurrences: 5

Context: ...ie 'initialized', 'calibration', 'frozen'         kv_cache_scheme (`typing.Union[QuantizationArgs, NoneType]`, *opt...

[View in documentation](quantization_config.py_docs.md)

### `layer_param`

Occurrences: 2

Context: ...hat arguments are correct         """         for layer_param in self.config_for_layers.values():             V...

[View in documentation](quantization_config.py_docs.md)

### `linear_class`

Occurrences: 7

Context: ...shall not be quantized. Defaults to None.         linear_class (`str`, *optional*, defaults to `"bitlinear"`):  ...

[View in documentation](quantization_config.py_docs.md)

### `linear_weights_not_to_quantize`

Occurrences: 9

Context: ... Codebooks size is 2**nbits_per_codebook.         linear_weights_not_to_quantize (`Optional[list[str]]`, *optional*):             ...

[View in documentation](quantization_config.py_docs.md)

### `lm_head`

Occurrences: 5

Context: ..._modules (`list[str]`, *optional*, defaults to `['lm_head']`):             List of `nn.Linear` layers to sk...

[View in documentation](quantization_config.py_docs.md)

### `load_from_registry`

Occurrences: 1

Context: ... self.sparsity_config = SparsityCompressionConfig.load_from_registry(                 sparsity_config.get("format"), *...

[View in documentation](quantization_config.py_docs.md)

### `load_in_4bit`

Occurrences: 19

Context: ...nable 8-bit quantization with LLM.int8().         load_in_4bit (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](quantization_config.py_docs.md)

### `load_in_8bit`

Occurrences: 18

Context: ...s will be added to this class.      Args:         load_in_8bit (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](quantization_config.py_docs.md)

### `loading_attributes`

Occurrences: 6

Context: ...butes_dict = copy.deepcopy(self.__dict__)         loading_attributes = [             "use_exllama",             "exlla...

[View in documentation](quantization_config.py_docs.md)

### `loading_attributes_dict`

Occurrences: 8

Context: ...")      def get_loading_attributes(self):         loading_attributes_dict = {"backend": self.backend}         return loadin...

[View in documentation](quantization_config.py_docs.md)

### `main_export`

Occurrences: 1

Context: ...xporterConfig             from quark.torch.export.main_export.quant_config_parser import QuantConfigParser     ...

[View in documentation](quantization_config.py_docs.md)

### `max_batch_size`

Occurrences: 3

Context: ...len` key, and the maximum batch size through the `max_batch_size` key.             Defaults to `{"version": 2, "ma...

[View in documentation](quantization_config.py_docs.md)

### `max_input_len`

Occurrences: 3

Context: ... maximum sequence             length through the `max_input_len` key, and the maximum batch size through the `max...

[View in documentation](quantization_config.py_docs.md)

### `max_input_length`

Occurrences: 5

Context: ...ue` if unset. Only works with `bits` = 4.         max_input_length (`int`, *optional*):             The maximum inpu...

[View in documentation](quantization_config.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...NEW_TOKENS = 1000     model.generate(**input_ids, max_new_tokens=MAX_NEW_TOKENS, cache_implementation="static")   ...

[View in documentation](quantization_config.py_docs.md)

### `min_kv_scale`

Occurrences: 5

Context: ...is handled natively by Quark.                 if "min_kv_scale" in kwargs["export"] and version.parse(quark_vers...

[View in documentation](quantization_config.py_docs.md)

### `min_sqnr`

Occurrences: 2

Context: ...h for the best quantization for each layer     # `min_sqnr` is an option to control the accuracy of the mode...

[View in documentation](quantization_config.py_docs.md)

### `model_dump`

Occurrences: 2

Context: ...   quantization_config = self.quantization_config.model_dump()         else:             quantization_config["...

[View in documentation](quantization_config.py_docs.md)

### `model_id`

Occurrences: 3

Context: ...     model = AutoModelForCausalLM.from_pretrained(model_id, device_map="cuda", dtype=torch.bfloat16, quantiz...

[View in documentation](quantization_config.py_docs.md)

### `model_name`

Occurrences: 1

Context: ...put     tokenizer = AutoTokenizer.from_pretrained(model_name)     input_text = "What are we having for dinner?...

[View in documentation](quantization_config.py_docs.md)

### `model_seqlen`

Occurrences: 4

Context: ...ed to have model in fp16. Auto-gptq only.         model_seqlen (`int`, *optional*):             The maximum sequ...

[View in documentation](quantization_config.py_docs.md)

### `model_validate`

Occurrences: 1

Context: ...    self.quantization_config = QuantizationConfig.model_validate(                 {                     "config_gr...

[View in documentation](quantization_config.py_docs.md)

### `module_name_preceding_first_block`

Occurrences: 4

Context: ...using common patterns (e.g. model.layers)         module_name_preceding_first_block (`list[str]`, *optional*):             The layers...

[View in documentation](quantization_config.py_docs.md)

### `module_not_to_convert`

Occurrences: 1

Context: ...ut embedding will be removed from             the module_not_to_convert list as well if this flag is set.         untie_e...

[View in documentation](quantization_config.py_docs.md)

### `modules_in_block_to_quantize`

Occurrences: 7

Context: ...reuse as inputs for the succeeding block.         modules_in_block_to_quantize (`list[list[str]]`, *optional*):             List...

[View in documentation](quantization_config.py_docs.md)

### `modules_to_fuse`

Occurrences: 9

Context: ...nce length to generate when using fusing.         modules_to_fuse (`dict`, *optional*, default to `None`):         ...

[View in documentation](quantization_config.py_docs.md)

### `modules_to_not_convert`

Occurrences: 54

Context: ...heme with the one specified by the users.         modules_to_not_convert (`list`, *optional*, default to `None`):         ...

[View in documentation](quantization_config.py_docs.md)

### `must`

Occurrences: 39

Context: ...ze <= 0:             raise ValueError("group_size must be greater than 0 or equal to -1")      def get_l...

[View in documentation](quantization_config.py_docs.md)

### `my_model_directory`

Occurrences: 1

Context: ...ainedTokenizer.save_pretrained`] method, e.g., `./my_model_directory/`.         dataset (`Union[list[str]]`, *optional...

[View in documentation](quantization_config.py_docs.md)

### `nbits_per_codebook`

Occurrences: 7

Context: ... for the Additive Quantization procedure.         nbits_per_codebook (`int`, *optional*, defaults to 16):             ...

[View in documentation](quantization_config.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...[                 "hidden_size",                 "num_attention_heads",                 "num_key_value_heads",         ...

[View in documentation](quantization_config.py_docs.md)

### `num_centroids`

Occurrences: 4

Context: ...efaults to `True`): should always be True         num_centroids (`list`, *optional*, defaults to `[-1, -1]`): cen...

[View in documentation](quantization_config.py_docs.md)

### `num_codebooks`

Occurrences: 6

Context: ...ension. It's recommended to always use 1.         num_codebooks (`int`, *optional*, defaults to 1):             N...

[View in documentation](quantization_config.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...          "num_attention_heads",                 "num_key_value_heads",                 "mlp",                 "attenti...

[View in documentation](quantization_config.py_docs.md)

### `num_res_centroids`

Occurrences: 4

Context: ...`[-1, -1]`): centroid numbers of clusters         num_res_centroids (`list`, *optional*, defaults to `[-1, -1]`): dit...

[View in documentation](quantization_config.py_docs.md)

### `o_proj`

Occurrences: 3

Context: ...lf_attn.v_proj", "self_attn.q_proj"], ["self_attn.o_proj"]]`.             In this example, we will first q...

[View in documentation](quantization_config.py_docs.md)

### `optimum_version`

Occurrences: 5

Context: ... if is_auto_gptq_available():                     optimum_version = version.parse(importlib.metadata.version("optim...

[View in documentation](quantization_config.py_docs.md)

### `out_features`

Occurrences: 3

Context: ...      num_res_centroids: list = [-1, -1],         out_features: int = -1,         outlier_size: int = 0,        ...

[View in documentation](quantization_config.py_docs.md)

### `out_group_size`

Occurrences: 6

Context: ...The group size along the input dimension.         out_group_size (`int`, *optional*, defaults to 1):             T...

[View in documentation](quantization_config.py_docs.md)

### `outlier_size`

Occurrences: 4

Context: ...faults to `[-1, -1]`): ditto for residual         outlier_size (`int`, *optional*, defaults to `1`): outliers   ...

[View in documentation](quantization_config.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...ure from typing import Any, Optional, Union  from packaging import version  from ..utils import (     is_auto...

[View in documentation](quantization_config.py_docs.md)

### `packing_format`

Occurrences: 2

Context: ...= sym         self.backend = backend         self.packing_format = "auto_round:gptq"         if kwargs is not None...

[View in documentation](quantization_config.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...tch size used when processing the dataset         pad_token_id (`int`, *optional*):             The pad token id...

[View in documentation](quantization_config.py_docs.md)

### `post_init`

Occurrences: 33

Context: ...ethod = QuantizationMethod.AUTOROUND         self.post_init()      def post_init(self):         r"""Safety ch...

[View in documentation](quantization_config.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...self_attn.k_proj", "self_attn.v_proj", "self_attn.q_proj"], ["self_attn.o_proj"]]`.             In this ex...

[View in documentation](quantization_config.py_docs.md)

### `quant_api`

Occurrences: 1

Context: ...e("0.9.0"):             from torchao.quantization.quant_api import AOBaseConfig              if not isinstanc...

[View in documentation](quantization_config.py_docs.md)

### `quant_config`

Occurrences: 9

Context: ...  if dynamic_config is not None:             self.quant_config = {}             for key in dynamic_config:      ...

[View in documentation](quantization_config.py_docs.md)

### `quant_config_parser`

Occurrences: 1

Context: ...g             from quark.torch.export.main_export.quant_config_parser import QuantConfigParser             from quark.t...

[View in documentation](quantization_config.py_docs.md)

### `quant_dict`

Occurrences: 3

Context: ... dict for optimum gptq config         """         quant_dict = self.to_dict()         # make it compatible wit...

[View in documentation](quantization_config.py_docs.md)

### `quant_method`

Occurrences: 40

Context: ... Mixin class for quantization config     """      quant_method: QuantizationMethod      @classmethod     def fro...

[View in documentation](quantization_config.py_docs.md)

### `quant_primitives`

Occurrences: 1

Context: ...                        from torchao.quantization.quant_primitives import ZeroPointDomain                          q...

[View in documentation](quantization_config.py_docs.md)

### `quant_type`

Occurrences: 40

Context: ...gMixin):     quant_method: QuantizationMethod     quant_type: Union[str, "AOBaseConfig"]  # noqa: F821     mod...

[View in documentation](quantization_config.py_docs.md)

### `quant_type_kwargs`

Occurrences: 21

Context: ... F821     modules_to_not_convert: list | None     quant_type_kwargs: dict[str, Any]     include_input_output_embeddin...

[View in documentation](quantization_config.py_docs.md)

### `quantization_config`

Occurrences: 26

Context: ... compressed-tensors`."             )         self.quantization_config = None         self.sparsity_config = None       ...

[View in documentation](quantization_config.py_docs.md)

### `quantization_method`

Occurrences: 1

Context: ...n self.load_in_8bit or self.load_in_4bit      def quantization_method(self):         r"""         This method returns t...

[View in documentation](quantization_config.py_docs.md)

### `quantization_mode`

Occurrences: 7

Context: ...be either `bitlinear` or `autobitlinear`.         quantization_mode (`str`, *optional*, defaults to `"offline"`):    ...

[View in documentation](quantization_config.py_docs.md)

### `quantization_status`

Occurrences: 5

Context: ...         compressed format if not `dense`         quantization_status (`QuantizationStatus`, *optional*, defaults to `"...

[View in documentation](quantization_config.py_docs.md)

### `quantized_compressed`

Occurrences: 1

Context: ...          "`run_compressed` is only supported for quantized_compressed models"                     " and not for sparsif...

[View in documentation](quantization_config.py_docs.md)

### `quantized_model`

Occurrences: 2

Context: ...y ran finalize_autoquant if needed     if hasattr(quantized_model, "finalize_autoquant"):       print("finalizing a...

[View in documentation](quantization_config.py_docs.md)

### `quark`

Occurrences: 10

Context: ...t"     SPQR = "spqr"     FP8 = "fp8"     QUARK = "quark"     FPQUANT = "fp_quant"     AUTOROUND = "auto-r...

[View in documentation](quantization_config.py_docs.md)

### `quark.torch.export.config.config`

Occurrences: 1

Context: ...ort __version__ as quark_version             from quark.torch.export.config.config import JsonExporterConfig             from quark....

[View in documentation](quantization_config.py_docs.md)

### `quark.torch.export.main_export.quant_config_parser`

Occurrences: 1

Context: ...config import JsonExporterConfig             from quark.torch.export.main_export.quant_config_parser import QuantConfigParser             from quark.t...

[View in documentation](quantization_config.py_docs.md)

### `quark.torch.quantization.config.config`

Occurrences: 1

Context: ..._parser import QuantConfigParser             from quark.torch.quantization.config.config import Config         else:             raise Imp...

[View in documentation](quantization_config.py_docs.md)

### `quark_version`

Occurrences: 2

Context: ...e():             from quark import __version__ as quark_version             from quark.torch.export.config.config...

[View in documentation](quantization_config.py_docs.md)

### `required_keys`

Occurrences: 3

Context: ...and self.modules_to_fuse is not None:             required_keys = [                 "hidden_size",               ...

[View in documentation](quantization_config.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...or dinner?"     input_ids = tokenizer(input_text, return_tensors="pt").to("cuda")     MAX_NEW_TOKENS = 1000     mo...

[View in documentation](quantization_config.py_docs.md)

### `return_unused_kwargs`

Occurrences: 11

Context: ... @classmethod     def from_dict(cls, config_dict, return_unused_kwargs=False, **kwargs):         """         Instantiate...

[View in documentation](quantization_config.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ... activations before quantization/packing.         rms_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](quantization_config.py_docs.md)

### `run_compressed`

Occurrences: 14

Context: ...         format the model is represented as. Set `run_compressed` True to execute model as the             compres...

[View in documentation](quantization_config.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...                 using the [`~PreTrainedTokenizer.save_pretrained`] method, e.g., `./my_model_directory/`.         ...

[View in documentation](quantization_config.py_docs.md)

### `self_attn`

Occurrences: 6

Context: ...       Example: `modules_in_block_to_quantize =[["self_attn.k_proj", "self_attn.v_proj", "self_attn.q_proj"],...

[View in documentation](quantization_config.py_docs.md)

### `serializable_config_dict`

Occurrences: 9

Context: ...ault_config_dict = HqqConfig().to_dict()          serializable_config_dict = {}          # only serialize values that differ...

[View in documentation](quantization_config.py_docs.md)

### `shared_layer_config`

Occurrences: 4

Context: ...`{}`): quantization params for each layer         shared_layer_config (`Dict`, *optional*, defaults to `{}`): shared qu...

[View in documentation](quantization_config.py_docs.md)

### `skip_modules`

Occurrences: 8

Context: ...its dedicated quantization configuration.         skip_modules (`list[str]`, *optional*, defaults to `['lm_head'...

[View in documentation](quantization_config.py_docs.md)

### `sort_keys`

Occurrences: 4

Context: ...  json_string = json.dumps(config_dict, indent=2, sort_keys=True) + "\n"              writer.write(json_strin...

[View in documentation](quantization_config.py_docs.md)

### `sparsity_config`

Occurrences: 15

Context: ...uantize, supports regex prefixed by 're:'         sparsity_config (`typing.dict[str, typing.Any]`, *optional*):    ...

[View in documentation](quantization_config.py_docs.md)

### `store_master_weights`

Occurrences: 4

Context: ...  The dtype to use for the backward pass.         store_master_weights (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](quantization_config.py_docs.md)

### `that`

Occurrences: 80

Context: ...ct (`dict[str, Any]`):                 Dictionary that will be used to instantiate the configuration obj...

[View in documentation](quantization_config.py_docs.md)

### `those`

Occurrences: 3

Context: ...xin`]: The configuration object instantiated from those parameters.         """         config = cls(**co...

[View in documentation](quantization_config.py_docs.md)

### `to_dict`

Occurrences: 22

Context: ...utf-8") as writer:             config_dict = self.to_dict()             json_string = json.dumps(config_dic...

[View in documentation](quantization_config.py_docs.md)

### `to_dict_optimum`

Occurrences: 1

Context: ...llama", None)         return config_dict      def to_dict_optimum(self):         """         Get compatible dict fo...

[View in documentation](quantization_config.py_docs.md)

### `to_diff_dict`

Occurrences: 4

Context: ... use_diff is True:             config_dict = self.to_diff_dict()         else:             config_dict = self.to...

[View in documentation](quantization_config.py_docs.md)

### `to_json_file`

Occurrences: 1

Context: ...         else:             return config      def to_json_file(self, json_file_path: str | os.PathLike):        ...

[View in documentation](quantization_config.py_docs.md)

### `to_json_string`

Occurrences: 2

Context: ...         return f"{self.__class__.__name__} {self.to_json_string()}"      def to_json_string(self, use_diff: bool ...

[View in documentation](quantization_config.py_docs.md)

### `to_remove`

Occurrences: 6

Context: ... """         config = cls(**config_dict)          to_remove = []         for key, value in kwargs.items():   ...

[View in documentation](quantization_config.py_docs.md)

### `torch`

Occurrences: 30

Context: ...q_available   if is_torch_available():     import torch  logger = logging.get_logger(__name__)   class Qu...

[View in documentation](quantization_config.py_docs.md)

### `torchao.core.config`

Occurrences: 2

Context: ...andle AOBaseConfig serialization             from torchao.core.config import config_to_dict              # For now we a...

[View in documentation](quantization_config.py_docs.md)

### `torchao.dtypes`

Occurrences: 2

Context: ...sion.parse("2.7.9"):                         from torchao.dtypes import Int4XPULayout                         from...

[View in documentation](quantization_config.py_docs.md)

### `torchao.quantization`

Occurrences: 3

Context: ...ersion > version.parse("0.9.0"):             from torchao.quantization.quant_api import AOBaseConfig              if not...

[View in documentation](quantization_config.py_docs.md)

### `torchao.quantization.quant_api`

Occurrences: 1

Context: ...ersion > version.parse("0.9.0"):             from torchao.quantization.quant_api import AOBaseConfig              if not isinstanc...

[View in documentation](quantization_config.py_docs.md)

### `torchao.quantization.quant_primitives`

Occurrences: 1

Context: ...import Int4XPULayout                         from torchao.quantization.quant_primitives import ZeroPointDomain                          q...

[View in documentation](quantization_config.py_docs.md)

### `transform_init`

Occurrences: 6

Context: ...vide any speedup. For debugging purposes.         transform_init (`str`, *optional*, defaults to `"hadamard"`): a ...

[View in documentation](quantization_config.py_docs.md)

### `true_sequential`

Occurrences: 4

Context: ...   Whether to use symmetric quantization.         true_sequential (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](quantization_config.py_docs.md)

### `tune_metadata`

Occurrences: 6

Context: ... 256. Must be a divisor of hadamard_size.         tune_metadata ('dict', *optional*, defaults to {}):            ...

[View in documentation](quantization_config.py_docs.md)

### `typing`

Occurrences: 11

Context: ...num from inspect import Parameter, signature from typing import Any, Optional, Union  from packaging impor...

[View in documentation](quantization_config.py_docs.md)

### `untie_embedding_weights`

Occurrences: 5

Context: ...ny]     include_input_output_embeddings: bool     untie_embedding_weights: bool      """This is a config class for torchao ...

[View in documentation](quantization_config.py_docs.md)

### `unused_kwargs`

Occurrences: 2

Context: ...updated, without modifying the input dict         unused_kwargs = {key: value for key, value in kwargs.items() if...

[View in documentation](quantization_config.py_docs.md)

### `update`

Occurrences: 5

Context: ...g_dict, indent=2, sort_keys=True) + "\n"      def update(self, **kwargs):         """         Updates attr...

[View in documentation](quantization_config.py_docs.md)

### `use_alibi`

Occurrences: 1

Context: ...n",                 "layernorm",                 "use_alibi",             ]             if not all(key in sel...

[View in documentation](quantization_config.py_docs.md)

### `use_diff`

Occurrences: 4

Context: ... instance's parameters will be saved.             use_diff (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](quantization_config.py_docs.md)

### `use_exllama`

Occurrences: 13

Context: ...repare the dataset when `batch_size` > 1.         use_exllama (`bool`, *optional*):             Whether to use ...

[View in documentation](quantization_config.py_docs.md)

### `use_rms_norm`

Occurrences: 4

Context: ...overhead compared to online quantization.         use_rms_norm (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](quantization_config.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...ock_to_quantize =[["self_attn.k_proj", "self_attn.v_proj", "self_attn.q_proj"], ["self_attn.o_proj"]]`.   ...

[View in documentation](quantization_config.py_docs.md)

### `valid_kwargs`

Occurrences: 3

Context: ...ant_type]         sig = signature(method)         valid_kwargs = {             param.name             for param ...

[View in documentation](quantization_config.py_docs.md)

### `vector_lens`

Occurrences: 4

Context: ...`, *optional*, defaults to `1`): outliers         vector_lens (`list`, *optional*, defaults to `[-1, -1]`): cen...

[View in documentation](quantization_config.py_docs.md)

### `version`

Occurrences: 91

Context: ...mport Any, Optional, Union  from packaging import version  from ..utils import (     is_auto_awq_available,...

[View in documentation](quantization_config.py_docs.md)

### `view_as_float`

Occurrences: 4

Context: ...that is divisible by weight.shape[axis]).         view_as_float (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](quantization_config.py_docs.md)

### `weight_block_size`

Occurrences: 9

Context: ...only support scheme for now is "dynamic".         weight_block_size (`typing.tuple[int, int]`, *optional*, defaults t...

[View in documentation](quantization_config.py_docs.md)

### `which`

Occurrences: 17

Context: ...ny]`):                 Additional parameters from which to initialize the configuration object.          ...

[View in documentation](quantization_config.py_docs.md)

### `with`

Occurrences: 39

Context: ... # you may not use this file except in compliance with the License. # You may obtain a copy of the Licen...

[View in documentation](quantization_config.py_docs.md)

### `zero_point`

Occurrences: 4

Context: ... 128 and -1 uses per-column quantization.         zero_point (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](quantization_config.py_docs.md)

### `zero_point_domain`

Occurrences: 1

Context: ...yout()                         quant_type_kwargs["zero_point_domain"] = ZeroPointDomain.INT                     else:...

[View in documentation](quantization_config.py_docs.md)

