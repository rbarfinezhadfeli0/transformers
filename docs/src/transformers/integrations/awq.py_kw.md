# Keywords: awq.py

**File**: `src/transformers/integrations/awq.py`
**Keywords extracted**: 133

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...ckaging import version  from ..activations import ACT2FN from ..modeling_utils import PreTrainedModel from...

[View in documentation](awq.py_docs.md)

### `AttentionMaskConverter`

Occurrences: 1

Context: ... is dropped by our models and dealt     # by the `AttentionMaskConverter` module.     if len(fused_attention_modules) > 0:...

[View in documentation](awq.py_docs.md)

### `AwqBackendPackingMethod`

Occurrences: 3

Context: ...ing from ..utils.quantization_config import (     AwqBackendPackingMethod,     AwqConfig,     AWQLinearVersion,     Exllama...

[View in documentation](awq.py_docs.md)

### `AwqConfig`

Occurrences: 5

Context: ..._config import (     AwqBackendPackingMethod,     AwqConfig,     AWQLinearVersion,     ExllamaVersion, )   if...

[View in documentation](awq.py_docs.md)

### `ExllamaVersion`

Occurrences: 5

Context: ...gMethod,     AwqConfig,     AWQLinearVersion,     ExllamaVersion, )   if is_torch_available():     import torch   ...

[View in documentation](awq.py_docs.md)

### `FasterTransformerRMSNorm`

Occurrences: 4

Context: ...sedMLP         from awq.modules.fused.norm import FasterTransformerRMSNorm     else:         raise ValueError("Fusing is onl...

[View in documentation](awq.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](awq.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ..._names, module, target_cls):     """     Fuse the LayerNorm layers into a target class using autoawq      Arg...

[View in documentation](awq.py_docs.md)

### `PreTrainedModel`

Occurrences: 7

Context: ...ations import ACT2FN from ..modeling_utils import PreTrainedModel from ..utils import is_auto_awq_available, is_ipe...

[View in documentation](awq.py_docs.md)

### `QuantAttentionFused`

Occurrences: 4

Context: ...TOAWQ:         from awq.modules.fused.attn import QuantAttentionFused         from awq.modules.fused.mlp import QuantFu...

[View in documentation](awq.py_docs.md)

### `QuantFusedMLP`

Occurrences: 4

Context: ...onFused         from awq.modules.fused.mlp import QuantFusedMLP         from awq.modules.fused.norm import Faster...

[View in documentation](awq.py_docs.md)

### `RefinedWebModel`

Occurrences: 1

Context: ... {"act": "act", "layer_before_act": "c_fc"},     "RefinedWebModel": {"act": "act", "layer_before_act": "dense_h_to_...

[View in documentation](awq.py_docs.md)

### `ScaledActivation`

Occurrences: 2

Context: ...del, model_type):     from awq.modules.act import ScaledActivation      if model_type not in AWQ_SCALES_MAPPINGS:   ...

[View in documentation](awq.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...isinstance(model, PreTrainedModel):         raise TypeError(f"The model should be an instance of `PreTrainedM...

[View in documentation](awq.py_docs.md)

### `ValueError`

Occurrences: 7

Context: ...    if not is_auto_awq_available():         raise ValueError(             "AWQ (either `autoawq` or `llmawq`) ...

[View in documentation](awq.py_docs.md)

### `WQLinear`

Occurrences: 2

Context: ...   else:         from awq.quantize.qmodule import WQLinear          target_cls = WQLinear      for name, mod...

[View in documentation](awq.py_docs.md)

### `WQLinear_Exllama`

Occurrences: 2

Context: ...           from awq.modules.linear.exllama import WQLinear_Exllama                  target_cls = WQLinear_Exllama   ...

[View in documentation](awq.py_docs.md)

### `WQLinear_ExllamaV2`

Occurrences: 2

Context: ...         from awq.modules.linear.exllamav2 import WQLinear_ExllamaV2                  target_cls = WQLinear_ExllamaV2 ...

[View in documentation](awq.py_docs.md)

### `WQLinear_GEMM`

Occurrences: 5

Context: ...:             from awq.modules.linear.gemm import WQLinear_GEMM              target_cls = WQLinear_GEMM         e...

[View in documentation](awq.py_docs.md)

### `WQLinear_GEMV`

Occurrences: 6

Context: ...:             from awq.modules.linear.gemv import WQLinear_GEMV              target_cls = WQLinear_GEMV         e...

[View in documentation](awq.py_docs.md)

### `WQLinear_IPEX`

Occurrences: 5

Context: ...         from awq.modules.linear.gemm_ipex import WQLinear_IPEX              target_cls = WQLinear_IPEX         e...

[View in documentation](awq.py_docs.md)

### `_fuse_awq_attention_layers`

Occurrences: 2

Context: ...tention layers         attention_has_been_fused = _fuse_awq_attention_layers(             model, module, modules_to_fuse, name...

[View in documentation](awq.py_docs.md)

### `_fuse_awq_layernorm`

Occurrences: 2

Context: ...  continue          # Replace layer norms         _fuse_awq_layernorm(modules_to_fuse["layernorm"], module, FasterTrans...

[View in documentation](awq.py_docs.md)

### `_fuse_awq_mlp`

Occurrences: 2

Context: ...uantization_config.version != "ipex":             _fuse_awq_mlp(model, name, modules_to_fuse["mlp"], module, Quan...

[View in documentation](awq.py_docs.md)

### `act_name`

Occurrences: 2

Context: ...r name, module in model.named_children():         act_name = AWQ_SCALES_MAPPINGS[model_type]["act"]         ...

[View in documentation](awq.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...e)         hidden_act = config.hidden_act         activation_fn = ACT2FN[hidden_act]         new_module = target_...

[View in documentation](awq.py_docs.md)

### `attention_has_been_fused`

Occurrences: 2

Context: ...ow.")          # Replace attention layers         attention_has_been_fused = _fuse_awq_attention_layers(             model, ...

[View in documentation](awq.py_docs.md)

### `awq.modules.act`

Occurrences: 1

Context: ..._quantization_scales(model, model_type):     from awq.modules.act import ScaledActivation      if model_type not in...

[View in documentation](awq.py_docs.md)

### `awq.modules.fused.attn`

Occurrences: 1

Context: ... == AwqBackendPackingMethod.AUTOAWQ:         from awq.modules.fused.attn import QuantAttentionFused         from awq.modul...

[View in documentation](awq.py_docs.md)

### `awq.modules.fused.mlp`

Occurrences: 1

Context: ...used.attn import QuantAttentionFused         from awq.modules.fused.mlp import QuantFusedMLP         from awq.modules.fus...

[View in documentation](awq.py_docs.md)

### `awq.modules.fused.norm`

Occurrences: 1

Context: ...dules.fused.mlp import QuantFusedMLP         from awq.modules.fused.norm import FasterTransformerRMSNorm     else:        ...

[View in documentation](awq.py_docs.md)

### `awq.modules.linear`

Occurrences: 10

Context: ...ersion == AWQLinearVersion.GEMM:             from awq.modules.linear.gemm import WQLinear_GEMM              target_cls...

[View in documentation](awq.py_docs.md)

### `awq.modules.linear.exllama`

Occurrences: 2

Context: ...ion"] == ExllamaVersion.ONE:                 from awq.modules.linear.exllama import WQLinear_Exllama                  target_c...

[View in documentation](awq.py_docs.md)

### `awq.modules.linear.exllamav2`

Occurrences: 2

Context: ...ion"] == ExllamaVersion.TWO:                 from awq.modules.linear.exllamav2 import WQLinear_ExllamaV2                  target...

[View in documentation](awq.py_docs.md)

### `awq.modules.linear.gemm`

Occurrences: 1

Context: ...ersion == AWQLinearVersion.GEMM:             from awq.modules.linear.gemm import WQLinear_GEMM              target_cls = WQ...

[View in documentation](awq.py_docs.md)

### `awq.modules.linear.gemm_ipex`

Occurrences: 2

Context: ...ersion == AWQLinearVersion.IPEX:             from awq.modules.linear.gemm_ipex import WQLinear_IPEX              target_cls = WQ...

[View in documentation](awq.py_docs.md)

### `awq.modules.linear.gemv`

Occurrences: 1

Context: ...ersion == AWQLinearVersion.GEMV:             from awq.modules.linear.gemv import WQLinear_GEMV              target_cls = WQ...

[View in documentation](awq.py_docs.md)

### `awq.quantize.qmodule`

Occurrences: 1

Context: ...tization_config.version}")     else:         from awq.quantize.qmodule import WQLinear          target_cls = WQLinear   ...

[View in documentation](awq.py_docs.md)

### `c_fc`

Occurrences: 2

Context: ..."starcoder2": {"act": "act", "layer_before_act": "c_fc"},     "RefinedWebModel": {"act": "act", "layer_b...

[View in documentation](awq.py_docs.md)

### `cat_dim`

Occurrences: 6

Context: ...    linear_target_cls = WQLinear_GEMV             cat_dim = 0         elif isinstance(q_proj, WQLinear_GEMM...

[View in documentation](awq.py_docs.md)

### `child_name`

Occurrences: 4

Context: ...oj, up_proj, activation_fn)          parent_name, child_name = current_module_name.rsplit(".", 1)         pare...

[View in documentation](awq.py_docs.md)

### `current_fused_mapping`

Occurrences: 9

Context: ...ation_config.modules_to_fuse is not None:         current_fused_mapping = quantization_config.modules_to_fuse         cur...

[View in documentation](awq.py_docs.md)

### `current_key_name`

Occurrences: 9

Context: ...t_convert=None,     quantization_config=None,     current_key_name=None,     has_been_replaced=False, ) -> bool:    ...

[View in documentation](awq.py_docs.md)

### `current_module_name`

Occurrences: 6

Context: ...        del old_module   def _fuse_awq_mlp(model, current_module_name, fuse_module_names, module, target_cls):     """ ...

[View in documentation](awq.py_docs.md)

### `dict`

Occurrences: 3

Context: ...d.         quantization_config (`Union[AwqConfig, dict]`):             The quantization configuration to...

[View in documentation](awq.py_docs.md)

### `down_proj`

Occurrences: 6

Context: ..._proj"],         "mlp": ["gate_proj", "up_proj", "down_proj"],         "layernorm": ["input_layernorm", "post...

[View in documentation](awq.py_docs.md)

### `exllama_config`

Occurrences: 9

Context: ...rsion.EXLLAMA:             if quantization_config.exllama_config["version"] == ExllamaVersion.ONE:                ...

[View in documentation](awq.py_docs.md)

### `exllama_post_init`

Occurrences: 2

Context: ...E:         from awq.modules.linear.exllama import exllama_post_init          model = exllama_post_init(model)     eli...

[View in documentation](awq.py_docs.md)

### `exllamav2_post_init`

Occurrences: 2

Context: ...         from awq.modules.linear.exllamav2 import exllamav2_post_init          model = exllamav2_post_init(            ...

[View in documentation](awq.py_docs.md)

### `fc_in`

Occurrences: 1

Context: ...,     "gptj": {"act": "act", "layer_before_act": "fc_in"},     "gpt_neox": {"act": "act", "layer_before_a...

[View in documentation](awq.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ...g, dict):         quantization_config = AwqConfig.from_dict(quantization_config)     backend = quantization_c...

[View in documentation](awq.py_docs.md)

### `fuse_awq_modules`

Occurrences: 1

Context: ...         )     return current_fused_mapping   def fuse_awq_modules(model, quantization_config):     """     Optional...

[View in documentation](awq.py_docs.md)

### `fuse_max_seq_len`

Occurrences: 2

Context: ...used_mapping["max_seq_len"] = quantization_config.fuse_max_seq_len     elif model.config.model_type in AWQ_FUSED_MAP...

[View in documentation](awq.py_docs.md)

### `fuse_module_names`

Occurrences: 10

Context: ...ustom"     return model   def _fuse_awq_layernorm(fuse_module_names, module, target_cls):     """     Fuse the LayerN...

[View in documentation](awq.py_docs.md)

### `fused_attention_layer`

Occurrences: 3

Context: ...t_k_iters          qkv_layer.bias = bias          fused_attention_layer = target_cls(             modules_to_fuse["hidden...

[View in documentation](awq.py_docs.md)

### `fused_attention_modules`

Occurrences: 5

Context: ... is only supported for the AutoAWQ backend")      fused_attention_modules = []      for name, module in model.named_modules...

[View in documentation](awq.py_docs.md)

### `fused_attention_parent_module`

Occurrences: 1

Context: ...       module_name in fused_attention_modules for fused_attention_parent_module in fused_attention_modules             ):        ...

[View in documentation](awq.py_docs.md)

### `fused_mapping`

Occurrences: 1

Context: ...he supported `AWQ_FUSED_MAPPINGS`. Please pass a `fused_mapping` argument"             " in the `quantization_con...

[View in documentation](awq.py_docs.md)

### `gate_proj`

Occurrences: 7

Context: ..., "k_proj", "v_proj", "o_proj"],         "mlp": ["gate_proj", "up_proj", "down_proj"],         "layernorm": [...

[View in documentation](awq.py_docs.md)

### `gelu_impl`

Occurrences: 1

Context: ...layer_before_act": "c_fc"},     "bloom": {"act": "gelu_impl", "layer_before_act": "dense_h_to_4h"}, }   def r...

[View in documentation](awq.py_docs.md)

### `gemm_ipex`

Occurrences: 2

Context: ...Version.IPEX:             from awq.modules.linear.gemm_ipex import WQLinear_IPEX              target_cls = WQ...

[View in documentation](awq.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...torch     import torch.nn as nn  logger = logging.get_logger(__name__)  AWQ_FUSED_MAPPINGS = {     "mistral": ...

[View in documentation](awq.py_docs.md)

### `get_modules_to_fuse`

Occurrences: 2

Context: ...pop(-1)     return model, has_been_replaced   def get_modules_to_fuse(model, quantization_config):     """     Returns ...

[View in documentation](awq.py_docs.md)

### `get_submodule`

Occurrences: 2

Context: ...module_name.rsplit(".", 1)         parent = model.get_submodule(parent_name)         setattr(parent, child_name, ...

[View in documentation](awq.py_docs.md)

### `get_text_config`

Occurrences: 2

Context: ...s well (e.g. Llava)         config = model.config.get_text_config(decoder=True)          # Handle hidden_size, num_...

[View in documentation](awq.py_docs.md)

### `gpt_bigcode`

Occurrences: 1

Context: ..."act", "layer_before_act": "dense_h_to_4h"},     "gpt_bigcode": {"act": "act", "layer_before_act": "c_fc"},    ...

[View in documentation](awq.py_docs.md)

### `gpt_neox`

Occurrences: 1

Context: ...{"act": "act", "layer_before_act": "fc_in"},     "gpt_neox": {"act": "act", "layer_before_act": "dense_h_to_...

[View in documentation](awq.py_docs.md)

### `group_size`

Occurrences: 3

Context: ...bit=quantization_config.bits,                     group_size=quantization_config.group_size,                  ...

[View in documentation](awq.py_docs.md)

### `has_been_replaced`

Occurrences: 7

Context: ...ation_config=None,     current_key_name=None,     has_been_replaced=False, ) -> bool:     """     Public method that ...

[View in documentation](awq.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...odel.config.get_text_config(decoder=True)         hidden_act = config.hidden_act         activation_fn = ACT2F...

[View in documentation](awq.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ...g.get_text_config(decoder=True)          # Handle hidden_size, num_attention_heads, num_key_value_heads on our ...

[View in documentation](awq.py_docs.md)

### `importlib`

Occurrences: 2

Context: ...re Weight Quantization) integration file"  import importlib  from packaging import version  from ..activation...

[View in documentation](awq.py_docs.md)

### `in_features`

Occurrences: 5

Context: ...r key in modules_to_not_convert):                 in_features = module.in_features                 out_features...

[View in documentation](awq.py_docs.md)

### `input_layernorm`

Occurrences: 4

Context: ..., "up_proj", "down_proj"],         "layernorm": ["input_layernorm", "post_attention_layernorm", "norm"],         "u...

[View in documentation](awq.py_docs.md)

### `ipex_post_init`

Occurrences: 2

Context: ..."""      from awq.modules.linear.gemm_ipex import ipex_post_init      model = ipex_post_init(model)      return mo...

[View in documentation](awq.py_docs.md)

### `is_auto_awq_available`

Occurrences: 2

Context: ..._utils import PreTrainedModel from ..utils import is_auto_awq_available, is_ipex_available, is_torch_available, logging f...

[View in documentation](awq.py_docs.md)

### `is_hf_transformers`

Occurrences: 1

Context: ...0000.0),         )          fused_attention_layer.is_hf_transformers = True          parent_name, child_name = current...

[View in documentation](awq.py_docs.md)

### `is_ipex_available`

Occurrences: 2

Context: ...dModel from ..utils import is_auto_awq_available, is_ipex_available, is_torch_available, logging from ..utils.quantiz...

[View in documentation](awq.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ... import is_auto_awq_available, is_ipex_available, is_torch_available, logging from ..utils.quantization_config import ...

[View in documentation](awq.py_docs.md)

### `k_proj`

Occurrences: 11

Context: ...    "mistral": {         "attention": ["q_proj", "k_proj", "v_proj", "o_proj"],         "mlp": ["gate_proj...

[View in documentation](awq.py_docs.md)

### `layer_before_act`

Occurrences: 12

Context: ...ES_MAPPINGS = {     "starcoder2": {"act": "act", "layer_before_act": "c_fc"},     "RefinedWebModel": {"act": "act", ...

[View in documentation](awq.py_docs.md)

### `layer_before_act_name`

Occurrences: 2

Context: ... = AWQ_SCALES_MAPPINGS[model_type]["act"]         layer_before_act_name = AWQ_SCALES_MAPPINGS[model_type]["layer_before_a...

[View in documentation](awq.py_docs.md)

### `linear_target_cls`

Occurrences: 4

Context: ...if isinstance(q_proj, WQLinear_GEMV):             linear_target_cls = WQLinear_GEMV             cat_dim = 0         e...

[View in documentation](awq.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...t convert. If a module name is in the list (e.g. `lm_head`), it will not be             converted.         ...

[View in documentation](awq.py_docs.md)

### `max_batch_size`

Occurrences: 2

Context: ..._len=exllama_config["max_input_len"],             max_batch_size=exllama_config["max_batch_size"],         )     e...

[View in documentation](awq.py_docs.md)

### `max_input_len`

Occurrences: 2

Context: ...llamav2_post_init(             model,             max_input_len=exllama_config["max_input_len"],             max_...

[View in documentation](awq.py_docs.md)

### `max_seq_len`

Occurrences: 3

Context: ...ig.modules_to_fuse         current_fused_mapping["max_seq_len"] = quantization_config.fuse_max_seq_len     elif...

[View in documentation](awq.py_docs.md)

### `model_type`

Occurrences: 8

Context: ..._4h"}, }   def replace_quantization_scales(model, model_type):     from awq.modules.act import ScaledActivatio...

[View in documentation](awq.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... version  from ..activations import ACT2FN from ..modeling_utils import PreTrainedModel from ..utils import is_aut...

[View in documentation](awq.py_docs.md)

### `module_has_been_fused`

Occurrences: 4

Context: ...s.linear import WQLinear_GEMM, WQLinear_GEMV      module_has_been_fused = False      if len(modules_to_fuse["attention"])...

[View in documentation](awq.py_docs.md)

### `module_name`

Occurrences: 6

Context: ... if len(fused_attention_modules) > 0:         for module_name, module in model.named_modules():             if ...

[View in documentation](awq.py_docs.md)

### `module_name_to_not_convert`

Occurrences: 2

Context: ...es_to_not_convert is not None:             if any(module_name_to_not_convert in name for module_name_to_not_convert in modules...

[View in documentation](awq.py_docs.md)

### `modules_to_fuse`

Occurrences: 21

Context: ...}")      # Always default to `quantization_config.modules_to_fuse`     if quantization_config.modules_to_fuse is no...

[View in documentation](awq.py_docs.md)

### `modules_to_not_convert`

Occurrences: 13

Context: ...del   def replace_with_awq_linear(     model,     modules_to_not_convert=None,     quantization_config=None,     current_k...

[View in documentation](awq.py_docs.md)

### `named_children`

Occurrences: 2

Context: ...       return model     for name, module in model.named_children():         act_name = AWQ_SCALES_MAPPINGS[model_t...

[View in documentation](awq.py_docs.md)

### `named_modules`

Occurrences: 2

Context: ...ntion_modules = []      for name, module in model.named_modules():         if modules_to_not_convert is not None:...

[View in documentation](awq.py_docs.md)

### `new_module`

Occurrences: 2

Context: ...       activation_fn = ACT2FN[hidden_act]         new_module = target_cls(gate_proj, down_proj, up_proj, activ...

[View in documentation](awq.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...nfig(decoder=True)          # Handle hidden_size, num_attention_heads, num_key_value_heads on our own.         hidden_s...

[View in documentation](awq.py_docs.md)

### `num_key_value_heads`

Occurrences: 6

Context: ...       # Handle hidden_size, num_attention_heads, num_key_value_heads on our own.         hidden_size = config.hidden_s...

[View in documentation](awq.py_docs.md)

### `o_proj`

Occurrences: 7

Context: ...     "attention": ["q_proj", "k_proj", "v_proj", "o_proj"],         "mlp": ["gate_proj", "up_proj", "down_...

[View in documentation](awq.py_docs.md)

### `old_module`

Occurrences: 5

Context: ...     if hasattr(module, module_name):             old_module = getattr(module, module_name)             module...

[View in documentation](awq.py_docs.md)

### `out_features`

Occurrences: 8

Context: ...before_act"])             size = layer_before_act.out_features             scale_like = torch.ones(size)        ...

[View in documentation](awq.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...zation) integration file"  import importlib  from packaging import version  from ..activations import ACT2FN ...

[View in documentation](awq.py_docs.md)

### `parent_name`

Occurrences: 4

Context: ...proj, down_proj, up_proj, activation_fn)          parent_name, child_name = current_module_name.rsplit(".", 1) ...

[View in documentation](awq.py_docs.md)

### `post_attention_layernorm`

Occurrences: 4

Context: ...proj"],         "layernorm": ["input_layernorm", "post_attention_layernorm", "norm"],         "use_alibi": False,     },    ...

[View in documentation](awq.py_docs.md)

### `post_init_awq_exllama_modules`

Occurrences: 1

Context: ...ed = True      return module_has_been_fused   def post_init_awq_exllama_modules(model, exllama_config):     """     Runs post ini...

[View in documentation](awq.py_docs.md)

### `post_init_awq_ipex_modules`

Occurrences: 1

Context: ...lama_config['version']}")      return model   def post_init_awq_ipex_modules(model):     """     Runs post init for IPEX layer...

[View in documentation](awq.py_docs.md)

### `previous_device`

Occurrences: 5

Context: ... = getattr(module, fuse_module_names[2])          previous_device = gate_proj.qweight.device          # Deal also w...

[View in documentation](awq.py_docs.md)

### `q_proj`

Occurrences: 23

Context: ...PINGS = {     "mistral": {         "attention": ["q_proj", "k_proj", "v_proj", "o_proj"],         "mlp": [...

[View in documentation](awq.py_docs.md)

### `qkv_layer`

Occurrences: 8

Context: ...=0) if q_proj.bias is not None else None          qkv_layer = linear_target_cls(             q_proj.w_bit,   ...

[View in documentation](awq.py_docs.md)

### `quantization_config`

Occurrences: 35

Context: ...ailable, is_torch_available, logging from ..utils.quantization_config import (     AwqBackendPackingMethod,     AwqConf...

[View in documentation](awq.py_docs.md)

### `replace_quantization_scales`

Occurrences: 2

Context: ...l", "layer_before_act": "dense_h_to_4h"}, }   def replace_quantization_scales(model, model_type):     from awq.modules.act impo...

[View in documentation](awq.py_docs.md)

### `replace_with_awq_linear`

Occurrences: 2

Context: ...scales(module, model_type)     return model   def replace_with_awq_linear(     model,     modules_to_not_convert=None,     ...

[View in documentation](awq.py_docs.md)

### `requires_grad_`

Occurrences: 1

Context: ...ected errors                 model._modules[name].requires_grad_(False)         if len(list(module.children())) > ...

[View in documentation](awq.py_docs.md)

### `rope_theta`

Occurrences: 3

Context: ...m", "norm"],         "use_alibi": False,         "rope_theta": 1000000.0,     },     "llama": {         "atten...

[View in documentation](awq.py_docs.md)

### `scale_like`

Occurrences: 2

Context: ... size = layer_before_act.out_features             scale_like = torch.ones(size)             model._modules[nam...

[View in documentation](awq.py_docs.md)

### `split_k_iters`

Occurrences: 2

Context: ...(qkv_layer, WQLinear_GEMV):             qkv_layer.split_k_iters = q_proj.split_k_iters          qkv_layer.bias = ...

[View in documentation](awq.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...oj.bias is not None,             next(iter(module.state_dict().values())).device,         )          qkv_layer...

[View in documentation](awq.py_docs.md)

### `target_cls`

Occurrences: 16

Context: ...les.linear.gemm import WQLinear_GEMM              target_cls = WQLinear_GEMM         elif quantization_config....

[View in documentation](awq.py_docs.md)

### `text_config`

Occurrences: 1

Context: ...ice          # Deal also with the case model has `text_config` attribute         config = model.config.get_text...

[View in documentation](awq.py_docs.md)

### `torch`

Occurrences: 9

Context: ...aVersion, )   if is_torch_available():     import torch     import torch.nn as nn  logger = logging.get_l...

[View in documentation](awq.py_docs.md)

### `torch.nn`

Occurrences: 3

Context: ...is_torch_available():     import torch     import torch.nn as nn  logger = logging.get_logger(__name__)  AWQ...

[View in documentation](awq.py_docs.md)

### `up_proj`

Occurrences: 7

Context: ...v_proj", "o_proj"],         "mlp": ["gate_proj", "up_proj", "down_proj"],         "layernorm": ["input_laye...

[View in documentation](awq.py_docs.md)

### `use_alibi`

Occurrences: 6

Context: ...m", "post_attention_layernorm", "norm"],         "use_alibi": False,     },     "mixtral": {         "attenti...

[View in documentation](awq.py_docs.md)

### `using`

Occurrences: 3

Context: ...    Fuse the LayerNorm layers into a target class using autoawq      Args:         fuse_module_names (`li...

[View in documentation](awq.py_docs.md)

### `v_proj`

Occurrences: 11

Context: ...al": {         "attention": ["q_proj", "k_proj", "v_proj", "o_proj"],         "mlp": ["gate_proj", "up_pro...

[View in documentation](awq.py_docs.md)

### `variance_epsilon`

Occurrences: 1

Context: ...    old_module.weight,                 old_module.variance_epsilon,             ).to(old_module.weight.device)      ...

[View in documentation](awq.py_docs.md)

### `version`

Occurrences: 21

Context: ...on file"  import importlib  from packaging import version  from ..activations import ACT2FN from ..modeling...

[View in documentation](awq.py_docs.md)

### `w_bit`

Occurrences: 2

Context: ...._modules[name] = target_cls(                     w_bit=quantization_config.bits,                     gro...

[View in documentation](awq.py_docs.md)

