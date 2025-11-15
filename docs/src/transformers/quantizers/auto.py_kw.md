# Keywords: auto.py

**File**: `src/transformers/quantizers/auto.py`
**Keywords extracted**: 124

---

## Keyword Index

### `AqlmConfig`

Occurrences: 2

Context: ...ing from ..utils.quantization_config import (     AqlmConfig,     AutoRoundConfig,     AwqConfig,     BitNetQu...

[View in documentation](auto.py_docs.md)

### `AqlmHfQuantizer`

Occurrences: 2

Context: ...se import HfQuantizer from .quantizer_aqlm import AqlmHfQuantizer from .quantizer_auto_round import AutoRoundQuanti...

[View in documentation](auto.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ...ion  from ..models.auto.configuration_auto import AutoConfig from ..utils import logging from ..utils.quantiza...

[View in documentation](auto.py_docs.md)

### `AutoHfQuantizer`

Occurrences: 4

Context: ...wargs)         return quantization_config   class AutoHfQuantizer:     """      The Auto-HF quantizer class that ta...

[View in documentation](auto.py_docs.md)

### `AutoQuantizationConfig`

Occurrences: 4

Context: ... }  logger = logging.get_logger(__name__)   class AutoQuantizationConfig:     """     The Auto-HF quantization config clas...

[View in documentation](auto.py_docs.md)

### `AutoRoundConfig`

Occurrences: 6

Context: ....quantization_config import (     AqlmConfig,     AutoRoundConfig,     AwqConfig,     BitNetQuantConfig,     BitsAn...

[View in documentation](auto.py_docs.md)

### `AutoRoundQuantizer`

Occurrences: 2

Context: ...AqlmHfQuantizer from .quantizer_auto_round import AutoRoundQuantizer from .quantizer_awq import AwqQuantizer from .qua...

[View in documentation](auto.py_docs.md)

### `AwqConfig`

Occurrences: 3

Context: ...import (     AqlmConfig,     AutoRoundConfig,     AwqConfig,     BitNetQuantConfig,     BitsAndBytesConfig,  ...

[View in documentation](auto.py_docs.md)

### `AwqQuantizer`

Occurrences: 2

Context: ...ort AutoRoundQuantizer from .quantizer_awq import AwqQuantizer from .quantizer_bitnet import BitNetHfQuantizer f...

[View in documentation](auto.py_docs.md)

### `BitNetHfQuantizer`

Occurrences: 2

Context: ...import AwqQuantizer from .quantizer_bitnet import BitNetHfQuantizer from .quantizer_bnb_4bit import Bnb4BitHfQuantize...

[View in documentation](auto.py_docs.md)

### `BitNetQuantConfig`

Occurrences: 2

Context: ...lmConfig,     AutoRoundConfig,     AwqConfig,     BitNetQuantConfig,     BitsAndBytesConfig,     CompressedTensorsCon...

[View in documentation](auto.py_docs.md)

### `BitsAndBytesConfig`

Occurrences: 3

Context: ...Config,     AwqConfig,     BitNetQuantConfig,     BitsAndBytesConfig,     CompressedTensorsConfig,     EetqConfig,    ...

[View in documentation](auto.py_docs.md)

### `Bnb4BitHfQuantizer`

Occurrences: 2

Context: ...BitNetHfQuantizer from .quantizer_bnb_4bit import Bnb4BitHfQuantizer from .quantizer_bnb_8bit import Bnb8BitHfQuantize...

[View in documentation](auto.py_docs.md)

### `Bnb8BitHfQuantizer`

Occurrences: 2

Context: ...nb4BitHfQuantizer from .quantizer_bnb_8bit import Bnb8BitHfQuantizer from .quantizer_compressed_tensors import Compres...

[View in documentation](auto.py_docs.md)

### `CompressedTensorsConfig`

Occurrences: 3

Context: ...   BitNetQuantConfig,     BitsAndBytesConfig,     CompressedTensorsConfig,     EetqConfig,     FbgemmFp8Config,     FineGra...

[View in documentation](auto.py_docs.md)

### `CompressedTensorsHfQuantizer`

Occurrences: 2

Context: ...antizer from .quantizer_compressed_tensors import CompressedTensorsHfQuantizer from .quantizer_eetq import EetqHfQuantizer from ...

[View in documentation](auto.py_docs.md)

### `EetqConfig`

Occurrences: 2

Context: ...sAndBytesConfig,     CompressedTensorsConfig,     EetqConfig,     FbgemmFp8Config,     FineGrainedFP8Config,  ...

[View in documentation](auto.py_docs.md)

### `EetqHfQuantizer`

Occurrences: 2

Context: ...sedTensorsHfQuantizer from .quantizer_eetq import EetqHfQuantizer from .quantizer_fbgemm_fp8 import FbgemmFp8HfQuan...

[View in documentation](auto.py_docs.md)

### `FPQuantHfQuantizer`

Occurrences: 2

Context: ...nedFP8HfQuantizer from .quantizer_fp_quant import FPQuantHfQuantizer from .quantizer_gptq import GptqHfQuantizer from ...

[View in documentation](auto.py_docs.md)

### `FbgemmFp8HfQuantizer`

Occurrences: 2

Context: ...EetqHfQuantizer from .quantizer_fbgemm_fp8 import FbgemmFp8HfQuantizer from .quantizer_finegrained_fp8 import FineGraine...

[View in documentation](auto.py_docs.md)

### `FineGrainedFP8HfQuantizer`

Occurrences: 2

Context: ...fQuantizer from .quantizer_finegrained_fp8 import FineGrainedFP8HfQuantizer from .quantizer_fp_quant import FPQuantHfQuantize...

[View in documentation](auto.py_docs.md)

### `GptqHfQuantizer`

Occurrences: 2

Context: ...rt FPQuantHfQuantizer from .quantizer_gptq import GptqHfQuantizer from .quantizer_higgs import HiggsHfQuantizer fro...

[View in documentation](auto.py_docs.md)

### `HfQuantizer`

Occurrences: 4

Context: ...orchAoConfig,     VptqConfig, ) from .base import HfQuantizer from .quantizer_aqlm import AqlmHfQuantizer from ...

[View in documentation](auto.py_docs.md)

### `HiggsConfig`

Occurrences: 2

Context: ...FP8Config,     FPQuantConfig,     GPTQConfig,     HiggsConfig,     HqqConfig,     Mxfp4Config,     Quantization...

[View in documentation](auto.py_docs.md)

### `HiggsHfQuantizer`

Occurrences: 2

Context: ...port GptqHfQuantizer from .quantizer_higgs import HiggsHfQuantizer from .quantizer_hqq import HqqHfQuantizer from .q...

[View in documentation](auto.py_docs.md)

### `HqqConfig`

Occurrences: 2

Context: ...QuantConfig,     GPTQConfig,     HiggsConfig,     HqqConfig,     Mxfp4Config,     QuantizationConfigMixin,   ...

[View in documentation](auto.py_docs.md)

### `HqqHfQuantizer`

Occurrences: 2

Context: ...mport HiggsHfQuantizer from .quantizer_hqq import HqqHfQuantizer from .quantizer_mxfp4 import Mxfp4HfQuantizer fro...

[View in documentation](auto.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # Modifications C...

[View in documentation](auto.py_docs.md)

### `Mxfp4HfQuantizer`

Occurrences: 2

Context: ...mport HqqHfQuantizer from .quantizer_mxfp4 import Mxfp4HfQuantizer from .quantizer_quanto import QuantoHfQuantizer f...

[View in documentation](auto.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...r the License. import warnings from typing import Optional, Union  from ..models.auto.configuration_auto imp...

[View in documentation](auto.py_docs.md)

### `QuantizationConfig`

Occurrences: 2

Context: ...ating to the correct     `HfQuantizer` given the `QuantizationConfig`.     """      @classmethod     def from_config(c...

[View in documentation](auto.py_docs.md)

### `QuantizationConfigMixin`

Occurrences: 6

Context: ... HiggsConfig,     HqqConfig,     Mxfp4Config,     QuantizationConfigMixin,     QuantizationMethod,     QuantoConfig,     Qu...

[View in documentation](auto.py_docs.md)

### `QuantizationMethod`

Occurrences: 4

Context: ...    Mxfp4Config,     QuantizationConfigMixin,     QuantizationMethod,     QuantoConfig,     QuarkConfig,     SpQRConfi...

[View in documentation](auto.py_docs.md)

### `QuantoConfig`

Occurrences: 2

Context: ...ntizationConfigMixin,     QuantizationMethod,     QuantoConfig,     QuarkConfig,     SpQRConfig,     TorchAoConf...

[View in documentation](auto.py_docs.md)

### `QuantoHfQuantizer`

Occurrences: 2

Context: ...rt Mxfp4HfQuantizer from .quantizer_quanto import QuantoHfQuantizer from .quantizer_quark import QuarkHfQuantizer fro...

[View in documentation](auto.py_docs.md)

### `QuarkConfig`

Occurrences: 2

Context: ...in,     QuantizationMethod,     QuantoConfig,     QuarkConfig,     SpQRConfig,     TorchAoConfig,     VptqConfi...

[View in documentation](auto.py_docs.md)

### `QuarkHfQuantizer`

Occurrences: 2

Context: ...rt QuantoHfQuantizer from .quantizer_quark import QuarkHfQuantizer from .quantizer_spqr import SpQRHfQuantizer from ...

[View in documentation](auto.py_docs.md)

### `SpQRHfQuantizer`

Occurrences: 2

Context: ...port QuarkHfQuantizer from .quantizer_spqr import SpQRHfQuantizer from .quantizer_torchao import TorchAoHfQuantizer...

[View in documentation](auto.py_docs.md)

### `TorchAoConfig`

Occurrences: 2

Context: ...uantoConfig,     QuarkConfig,     SpQRConfig,     TorchAoConfig,     VptqConfig, ) from .base import HfQuantizer ...

[View in documentation](auto.py_docs.md)

### `TorchAoHfQuantizer`

Occurrences: 2

Context: ...rt SpQRHfQuantizer from .quantizer_torchao import TorchAoHfQuantizer from .quantizer_vptq import VptqHfQuantizer   AUT...

[View in documentation](auto.py_docs.md)

### `TypeError`

Occurrences: 2

Context: ...(cls, QuantizationConfigMixin):             raise TypeError("Config must extend QuantizationConfigMixin")    ...

[View in documentation](auto.py_docs.md)

### `ValueError`

Occurrences: 8

Context: ...     elif quant_method is None:             raise ValueError(                 "The model's quantization config...

[View in documentation](auto.py_docs.md)

### `VptqConfig`

Occurrences: 2

Context: ...arkConfig,     SpQRConfig,     TorchAoConfig,     VptqConfig, ) from .base import HfQuantizer from .quantizer_...

[View in documentation](auto.py_docs.md)

### `VptqHfQuantizer`

Occurrences: 2

Context: ...rt TorchAoHfQuantizer from .quantizer_vptq import VptqHfQuantizer   AUTO_QUANTIZER_MAPPING = {     "awq": AwqQuanti...

[View in documentation](auto.py_docs.md)

### `args`

Occurrences: 1

Context: ...es situations where both quantization_config from args and quantization_config from model config are pre...

[View in documentation](auto.py_docs.md)

### `configuration_auto`

Occurrences: 1

Context: ...typing import Optional, Union  from ..models.auto.configuration_auto import AutoConfig from ..utils import logging fro...

[View in documentation](auto.py_docs.md)

### `device_map`

Occurrences: 6

Context: ..._hf_quantizer(config, quantization_config, dtype, device_map, weights_only, user_agent):     pre_quantized = h...

[View in documentation](auto.py_docs.md)

### `disable_telemetry`

Occurrences: 1

Context: ...ation methods are supported. Can be disable with `disable_telemetry`         if not getattr(hf_quantizer.quantization...

[View in documentation](auto.py_docs.md)

### `fp_quant`

Occurrences: 2

Context: ...oHfQuantizer,     "quark": QuarkHfQuantizer,     "fp_quant": FPQuantHfQuantizer,     "eetq": EetqHfQuantizer...

[View in documentation](auto.py_docs.md)

### `from_config`

Occurrences: 3

Context: ...izationConfig`.     """      @classmethod     def from_config(cls, quantization_config: Union[QuantizationConfi...

[View in documentation](auto.py_docs.md)

### `from_dict`

Occurrences: 6

Context: ...n a dictionary.     """      @classmethod     def from_dict(cls, quantization_config_dict: dict):         qua...

[View in documentation](auto.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...antization_config_dict)      @classmethod     def from_pretrained(cls, pretrained_model_name_or_path, **kwargs):   ...

[View in documentation](auto.py_docs.md)

### `get_hf_quantizer`

Occurrences: 1

Context: ...eturn cls      return register_quantizer_fn   def get_hf_quantizer(config, quantization_config, dtype, device_map, w...

[View in documentation](auto.py_docs.md)

### `get_loading_attributes`

Occurrences: 1

Context: ...loading_attr_dict = quantization_config_from_args.get_loading_attributes()             for attr, val in loading_attr_dict....

[View in documentation](auto.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ig,     "mxfp4": Mxfp4Config, }  logger = logging.get_logger(__name__)   class AutoQuantizationConfig:     """...

[View in documentation](auto.py_docs.md)

### `hf_quantizer`

Occurrences: 11

Context: ...uantization_config = quantization_config          hf_quantizer = AutoHfQuantizer.from_config(             config...

[View in documentation](auto.py_docs.md)

### `loading_attr_dict`

Occurrences: 3

Context: ...nfig_from_args is not None         ):             loading_attr_dict = quantization_config_from_args.get_loading_attri...

[View in documentation](auto.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ration_auto import AutoConfig from ..utils import logging from ..utils.quantization_config import (     Aql...

[View in documentation](auto.py_docs.md)

### `merge_quantization_configs`

Occurrences: 2

Context: ...ig(quantization_config)      @classmethod     def merge_quantization_configs(         cls,         quantization_config: Union[...

[View in documentation](auto.py_docs.md)

### `model`

Occurrences: 9

Context: ...           raise ValueError(                 "The model's quantization config from the arguments has no `...

[View in documentation](auto.py_docs.md)

### `model_config`

Occurrences: 3

Context: ...pretrained_model_name_or_path, **kwargs):         model_config = AutoConfig.from_pretrained(pretrained_model_nam...

[View in documentation](auto.py_docs.md)

### `pre_quantized`

Occurrences: 7

Context: ...dtype, device_map, weights_only, user_agent):     pre_quantized = hasattr(config, "quantization_config")     if p...

[View in documentation](auto.py_docs.md)

### `pretrained_model_name_or_path`

Occurrences: 5

Context: ...t)      @classmethod     def from_pretrained(cls, pretrained_model_name_or_path, **kwargs):         model_config = AutoConfig.fro...

[View in documentation](auto.py_docs.md)

### `q_config`

Occurrences: 1

Context: ...      # Convert it to a QuantizationConfig if the q_config is a dict         if isinstance(quantization_conf...

[View in documentation](auto.py_docs.md)

### `quant_method`

Occurrences: 27

Context: ...ict(cls, quantization_config_dict: dict):         quant_method = quantization_config_dict.get("quant_method")   ...

[View in documentation](auto.py_docs.md)

### `quantization_config`

Occurrences: 46

Context: ...toConfig from ..utils import logging from ..utils.quantization_config import (     AqlmConfig,     AutoRoundConfig,    ...

[View in documentation](auto.py_docs.md)

### `quantization_config_dict`

Occurrences: 13

Context: ...     """      @classmethod     def from_dict(cls, quantization_config_dict: dict):         quant_method = quantization_confi...

[View in documentation](auto.py_docs.md)

### `quantization_config_from_args`

Occurrences: 9

Context: ...ig: Union[dict, QuantizationConfigMixin],         quantization_config_from_args: Optional[QuantizationConfigMixin],     ):       ...

[View in documentation](auto.py_docs.md)

### `quantizer_aqlm`

Occurrences: 1

Context: ...VptqConfig, ) from .base import HfQuantizer from .quantizer_aqlm import AqlmHfQuantizer from .quantizer_auto_round...

[View in documentation](auto.py_docs.md)

### `quantizer_auto_round`

Occurrences: 1

Context: ...from .quantizer_aqlm import AqlmHfQuantizer from .quantizer_auto_round import AutoRoundQuantizer from .quantizer_awq imp...

[View in documentation](auto.py_docs.md)

### `quantizer_awq`

Occurrences: 1

Context: ...ntizer_auto_round import AutoRoundQuantizer from .quantizer_awq import AwqQuantizer from .quantizer_bitnet import...

[View in documentation](auto.py_docs.md)

### `quantizer_bitnet`

Occurrences: 1

Context: ...zer from .quantizer_awq import AwqQuantizer from .quantizer_bitnet import BitNetHfQuantizer from .quantizer_bnb_4bit...

[View in documentation](auto.py_docs.md)

### `quantizer_compressed_tensors`

Occurrences: 1

Context: ...uantizer_bnb_8bit import Bnb8BitHfQuantizer from .quantizer_compressed_tensors import CompressedTensorsHfQuantizer from .quantiz...

[View in documentation](auto.py_docs.md)

### `quantizer_eetq`

Occurrences: 1

Context: ...tensors import CompressedTensorsHfQuantizer from .quantizer_eetq import EetqHfQuantizer from .quantizer_fbgemm_fp8...

[View in documentation](auto.py_docs.md)

### `quantizer_fp_quant`

Occurrences: 1

Context: ...rained_fp8 import FineGrainedFP8HfQuantizer from .quantizer_fp_quant import FPQuantHfQuantizer from .quantizer_gptq im...

[View in documentation](auto.py_docs.md)

### `quantizer_gptq`

Occurrences: 1

Context: ...uantizer_fp_quant import FPQuantHfQuantizer from .quantizer_gptq import GptqHfQuantizer from .quantizer_higgs impo...

[View in documentation](auto.py_docs.md)

### `quantizer_higgs`

Occurrences: 1

Context: ...from .quantizer_gptq import GptqHfQuantizer from .quantizer_higgs import HiggsHfQuantizer from .quantizer_hqq impor...

[View in documentation](auto.py_docs.md)

### `quantizer_hqq`

Occurrences: 1

Context: ...om .quantizer_higgs import HiggsHfQuantizer from .quantizer_hqq import HqqHfQuantizer from .quantizer_mxfp4 impor...

[View in documentation](auto.py_docs.md)

### `quantizer_quanto`

Occurrences: 1

Context: ...om .quantizer_mxfp4 import Mxfp4HfQuantizer from .quantizer_quanto import QuantoHfQuantizer from .quantizer_quark im...

[View in documentation](auto.py_docs.md)

### `quantizer_quark`

Occurrences: 1

Context: ... .quantizer_quanto import QuantoHfQuantizer from .quantizer_quark import QuarkHfQuantizer from .quantizer_spqr impo...

[View in documentation](auto.py_docs.md)

### `quantizer_spqr`

Occurrences: 1

Context: ...om .quantizer_quark import QuarkHfQuantizer from .quantizer_spqr import SpQRHfQuantizer from .quantizer_torchao im...

[View in documentation](auto.py_docs.md)

### `quantizer_torchao`

Occurrences: 1

Context: ...from .quantizer_spqr import SpQRHfQuantizer from .quantizer_torchao import TorchAoHfQuantizer from .quantizer_vptq im...

[View in documentation](auto.py_docs.md)

### `quantizer_vptq`

Occurrences: 1

Context: ...quantizer_torchao import TorchAoHfQuantizer from .quantizer_vptq import VptqHfQuantizer   AUTO_QUANTIZER_MAPPING =...

[View in documentation](auto.py_docs.md)

### `register_config_fn`

Occurrences: 2

Context: ... a custom quantization configuration."""      def register_config_fn(cls):         if method in AUTO_QUANTIZATION_CONF...

[View in documentation](auto.py_docs.md)

### `register_quantization_config`

Occurrences: 1

Context: ...           return False         return True   def register_quantization_config(method: str):     """Register a custom quantizati...

[View in documentation](auto.py_docs.md)

### `register_quantizer`

Occurrences: 1

Context: ...  return cls      return register_config_fn   def register_quantizer(name: str):     """Register a custom quantizer.""...

[View in documentation](auto.py_docs.md)

### `register_quantizer_fn`

Occurrences: 2

Context: ...:     """Register a custom quantizer."""      def register_quantizer_fn(cls):         if name in AUTO_QUANTIZER_MAPPING: ...

[View in documentation](auto.py_docs.md)

### `supports_quant_method`

Occurrences: 2

Context: ...rn quantization_config      @staticmethod     def supports_quant_method(quantization_config_dict):         quant_method =...

[View in documentation](auto.py_docs.md)

### `target_cls`

Occurrences: 4

Context: ...UANTIZER_MAPPING.keys())}"             )          target_cls = AUTO_QUANTIZATION_CONFIG_MAPPING[quant_method] ...

[View in documentation](auto.py_docs.md)

### `that`

Occurrences: 6

Context: ...    """     The Auto-HF quantization config class that takes care of automatically dispatching to the co...

[View in documentation](auto.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mitations under the License. import warnings from typing import Optional, Union  from ..models.auto.config...

[View in documentation](auto.py_docs.md)

### `update_device_map`

Occurrences: 1

Context: ...te_dtype(dtype)         device_map = hf_quantizer.update_device_map(device_map)         config = hf_quantizer.update_...

[View in documentation](auto.py_docs.md)

### `update_dtype`

Occurrences: 1

Context: ...ghts_only,         )         dtype = hf_quantizer.update_dtype(dtype)         device_map = hf_quantizer.update_d...

[View in documentation](auto.py_docs.md)

### `update_ep_plan`

Occurrences: 1

Context: ...ate_tp_plan(config)         config = hf_quantizer.update_ep_plan(config)          # In order to ensure popular qua...

[View in documentation](auto.py_docs.md)

### `update_tp_plan`

Occurrences: 1

Context: ...ice_map(device_map)         config = hf_quantizer.update_tp_plan(config)         config = hf_quantizer.update_ep_p...

[View in documentation](auto.py_docs.md)

### `user_agent`

Occurrences: 2

Context: ...tization_config, dtype, device_map, weights_only, user_agent):     pre_quantized = hasattr(config, "quantizati...

[View in documentation](auto.py_docs.md)

### `validate_environment`

Occurrences: 1

Context: ...if hf_quantizer is not None:         hf_quantizer.validate_environment(             dtype=dtype,             device_map=...

[View in documentation](auto.py_docs.md)

### `warning_msg`

Occurrences: 6

Context: ...ization_config_from_args is not None:             warning_msg = (                 "You passed `quantization_con...

[View in documentation](auto.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...sions and # limitations under the License. import warnings from typing import Optional, Union  from ..models...

[View in documentation](auto.py_docs.md)

### `weights_only`

Occurrences: 3

Context: ...r(config, quantization_config, dtype, device_map, weights_only, user_agent):     pre_quantized = hasattr(config,...

[View in documentation](auto.py_docs.md)

