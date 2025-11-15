# Keywords: modeling_gguf_pytorch_utils.py

**File**: `src/transformers/modeling_gguf_pytorch_utils.py`
**Keywords extracted**: 131

---

## Keyword Index

### `BloomModel`

Occurrences: 1

Context: ..._name      # Some model like Bloom converted from BloomModel instead of BloomForCausalLM     # Therefore, we n...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `BloomTensorProcessor`

Occurrences: 2

Context: ...] = torch.from_numpy(np.copy(exp_weight))   class BloomTensorProcessor(TensorProcessor):     def __init__(self, config=N...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `GGUFReader`

Occurrences: 2

Context: ...nd is_torch_available():         from gguf import GGUFReader, dequantize     else:         logger.error(      ...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `GGUFTensor`

Occurrences: 13

Context: ...TO_TRANSFORMERS_MAPPING["config"].keys())   class GGUFTensor(NamedTuple):     weights: np.ndarray     name: st...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `GPT2TensorProcessor`

Occurrences: 2

Context: ...n GGUFTensor(weights, name, {"bid": bid})   class GPT2TensorProcessor(TensorProcessor):     def __init__(self, config=N...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `Gemma2TensorProcessor`

Occurrences: 3

Context: ...     return GGUFTensor(weights, name, {})   class Gemma2TensorProcessor(TensorProcessor):     def __init__(self, config=N...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The ggml.ai team and The HuggingFace Inc. team. and pygguf author (github.com/99991) #...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `ImportError`

Occurrences: 2

Context: ...stallation instructions."         )         raise ImportError("Please install torch and gguf>=0.10.0 to load a ...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `Lfm2TensorProcessor`

Occurrences: 2

Context: ...     return GGUFTensor(weights, name, {})   class Lfm2TensorProcessor(TensorProcessor):     def __init__(self, config=N...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `LlamaTensorProcessor`

Occurrences: 2

Context: ...     return GGUFTensor(weights, name, {})   class LlamaTensorProcessor(TensorProcessor):     def __init__(self, config=N...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `MODEL_ARCH_NAMES`

Occurrences: 2

Context: ...nd is_torch_available():         from gguf import MODEL_ARCH_NAMES, get_tensor_name_map     else:         logger.err...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `MambaTensorProcessor`

Occurrences: 2

Context: ...     return GGUFTensor(weights, name, {})   class MambaTensorProcessor(TensorProcessor):     def __init__(self, config=N...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `NamedTuple`

Occurrences: 2

Context: ... under the License.  import re from typing import NamedTuple, Optional  import numpy as np from tqdm.auto impo...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `NemotronTensorProcessor`

Occurrences: 2

Context: ...     return GGUFTensor(weights, name, {})   class NemotronTensorProcessor(TensorProcessor):     def __init__(self, config=N...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...         break     if arch is None:         raise NotImplementedError(             f"Unknown gguf model_type: {model_ty...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `ProcessorClass`

Occurrences: 2

Context: ...ig = parsed_parameters.get("config", {})          ProcessorClass = TENSOR_PROCESSORS.get(architecture, TensorProce...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `PyTorch`

Occurrences: 6

Context: ....error(             "Loading a GGUF checkpoint in PyTorch, requires both PyTorch and GGUF>=0.10.0 to be ins...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `Qwen2MoeTensorProcessor`

Occurrences: 3

Context: ...n w.swapaxes(2, 1).reshape(weights.shape)   class Qwen2MoeTensorProcessor(TensorProcessor):     def __init__(self, config=N...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `T5TensorProcessor`

Occurrences: 3

Context: ...axis=1).flatten()         return qkv_bias   class T5TensorProcessor(TensorProcessor):     def __init__(self, config=N...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `TensorProcessor`

Occurrences: 11

Context: ....ndarray     name: str     metadata: dict   class TensorProcessor:     def __init__(self, config=None):         sel...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...ot in GGUF_SUPPORTED_ARCHITECTURES:         raise ValueError(f"GGUF model with architecture {architecture} is ...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `__init__`

Occurrences: 19

Context: ...  metadata: dict   class TensorProcessor:     def __init__(self, config=None):         self.config = config ...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `_reverse_permute_weights`

Occurrences: 3

Context: ....attn_q." in name:                 weights = self._reverse_permute_weights(weights, num_heads, num_heads)             elif "...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `_reverse_reshape_bias`

Occurrences: 2

Context: ...             else:                 weights = self._reverse_reshape_bias(weights, num_heads, n_embed)         return GGUFT...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `_reverse_reshape_weights`

Occurrences: 2

Context: ... "weight" in name:                 weights = self._reverse_reshape_weights(weights, num_heads, n_embed)             else:   ...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `_split_moe_expert_tensor`

Occurrences: 2

Context: ...      if tensor_key_mapping:                 self._split_moe_expert_tensor(weights, parsed_parameters, name, tensor_key_mapp...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `array_split`

Occurrences: 2

Context: ...vert_hf_to_gguf.py#L972-L985         q, k, v = np.array_split(weights, 3, axis=0)          q = q.reshape(n_head...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `attn_bias_name`

Occurrences: 2

Context: ...ensors     if "stablelm" in architecture:         attn_bias_name = {"attn_q.bias", "attn_k.bias", "attn_v.bias"}  ...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `attn_k`

Occurrences: 3

Context: ...cess(self, weights, name, **kwargs):         if ".attn_k." in name or ".attn_q." in name:             num_...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `attn_output`

Occurrences: 2

Context: ...       or "ffn_up.weight" in name             or "attn_output.weight" in name         ):             weights = ...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `attn_q`

Occurrences: 3

Context: ...me, **kwargs):         if ".attn_k." in name or ".attn_q." in name:             num_heads = self.config.ge...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `attn_qkv`

Occurrences: 2

Context: ...ocess(self, weights, name, **kwargs):         if "attn_qkv" in name:             num_heads = self.config["n_...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `attn_v`

Occurrences: 1

Context: ... attn_bias_name = {"attn_q.bias", "attn_k.bias", "attn_v.bias"}         ffn_norm_name = "ffn_norm"        ...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `bias_name`

Occurrences: 2

Context: ...ffn_norm_name = "ffn_norm"         qkv_bias = any(bias_name in tensor.name for tensor in reader.tensors for b...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `block_auto_adjust_ff_dim`

Occurrences: 2

Context: ...e_size from the GGUF checkpoint so we need to set block_auto_adjust_ff_dim to False         parsed_parameters["config"]["blo...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `config_key`

Occurrences: 3

Context: ..._key.split(".")         prefix = split[0]         config_key = ".".join(split[1:])          value = [_gguf_par...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `convert_hf_to_gguf`

Occurrences: 8

Context: ...cpp/blob/a38b884c6c4b0c256583acfaaabdf556c62fabea/convert_hf_to_gguf.py#L1402-L1408         if num_kv_heads is not Non...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `exp_weight`

Occurrences: 2

Context: ...("mlp.experts.", f"mlp.experts.{i}.")             exp_weight = weights[i]             parsed_parameters["tenso...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `expand_dims`

Occurrences: 3

Context: ... quantized one is (2048)             weights = np.expand_dims(weights, axis=0)         return GGUFTensor(weight...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `ffn_down`

Occurrences: 1

Context: ...        "attn_qkv.weight" in name             or "ffn_down.weight" in name             or "ffn_up.weight" in...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `ffn_gate_inp_shexp`

Occurrences: 1

Context: ... return GGUFTensor(weights, None, {})         if "ffn_gate_inp_shexp" in name:             # for compatibility tensor ...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `ffn_norm`

Occurrences: 2

Context: ...e tensors     # If `use_parallel_residual=False`, ffn_norm will be present in the tensors     if "stablelm" ...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `ffn_norm_name`

Occurrences: 2

Context: ...tn_q.bias", "attn_k.bias", "attn_v.bias"}         ffn_norm_name = "ffn_norm"         qkv_bias = any(bias_name in ...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `ffn_up`

Occurrences: 1

Context: ...     or "ffn_down.weight" in name             or "ffn_up.weight" in name             or "attn_output.weigh...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `file_type`

Occurrences: 2

Context: ...unt": "kv_count",         },         "general": {"file_type": "file_type", "quantization_version": "quantizat...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `from_numpy`

Occurrences: 3

Context: ...  parsed_parameters["tensors"][temp_name] = torch.from_numpy(np.copy(exp_weight))   class BloomTensorProcessor...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `full_attn_idxs`

Occurrences: 2

Context: ...num_key_value_heads         ## we need to set the full_attn_idxs to the layers that are full-attention         par...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `get_gguf_hf_weights_map`

Occurrences: 3

Context: ...l_executor/model_loader/loader.py#L1115-L1147 def get_gguf_hf_weights_map(     hf_model,     model_type: Optional[str] = No...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `get_logger`

Occurrences: 2

Context: ...port is_gguf_available from .utils.logging import get_logger   if is_torch_available():     import torch  logg...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `get_name`

Occurrences: 1

Context: ...ffix = "." + suffix          gguf_name = name_map.get_name(name)         if gguf_name is None:             c...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `get_tensor_name_map`

Occurrences: 2

Context: ...ble():         from gguf import MODEL_ARCH_NAMES, get_tensor_name_map     else:         logger.error(             "Load...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `gguf`

Occurrences: 14

Context: ...ttps://github.com/ggerganov/ggml/blob/master/docs/gguf.md for details.     """     if is_gguf_available(...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `gguf_checkpoint_path`

Occurrences: 3

Context: ...rn gguf_to_hf_name_map   def load_gguf_checkpoint(gguf_checkpoint_path, return_tensors=False, model_to_load=None):     "...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `gguf_key`

Occurrences: 8

Context: ...ll key-value pairs in a columnized format     for gguf_key, field in reader.fields.items():         gguf_key...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `gguf_name`

Occurrences: 3

Context: ....", 1)             suffix = "." + suffix          gguf_name = name_map.get_name(name)         if gguf_name is...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `gguf_num_key_value_heads`

Occurrences: 3

Context: ...meters["config"]["model_type"] == "lfm2":         gguf_num_key_value_heads = parsed_parameters["config"]["num_key_value_head...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `gguf_to_hf_name_map`

Occurrences: 5

Context: ... => gguf and gguf => hf mappings are reversed     gguf_to_hf_name_map = {}     state_dict = hf_model.state_dict()     f...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `hf_model`

Occurrences: 5

Context: ...r.py#L1115-L1147 def get_gguf_hf_weights_map(     hf_model,     model_type: Optional[str] = None,     num_la...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `hf_name`

Occurrences: 9

Context: ...{}     state_dict = hf_model.state_dict()     for hf_name in state_dict:         # An exception for qwen2mo...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `hidden_dim`

Occurrences: 2

Context: ...nv.weight" in name:             ## GGUF shape is [hidden_dim, L_cache], HF expects [hidden_dim, 1, L_cache]   ...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...nfig["n_head"]             n_embed = self.config["hidden_size"]             if "weight" in name:               ...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `https`

Occurrences: 18

Context: ...Inc. team. and pygguf author (github.com/99991) # https://github.com/99991/pygguf # # Licensed under the ...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...from .utils import is_torch_available from .utils.import_utils import is_gguf_available from .utils.logging impo...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...lue_heads)         ## we already read the correct intermediate_size from the GGUF checkpoint so we need to set block_...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `is_gated_act`

Occurrences: 1

Context: ...rchitecture:         parsed_parameters["config"]["is_gated_act"] = True         if model_name and "umt5" in mode...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `is_gguf_available`

Occurrences: 3

Context: ...s_torch_available from .utils.import_utils import is_gguf_available from .utils.logging import get_logger   if is_tor...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...PING,     _gguf_parse_value, ) from .utils import is_torch_available from .utils.import_utils import is_gguf_available...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `k_bias`

Occurrences: 4

Context: ...r/convert_hf_to_gguf.py#L986-L998         q_bias, k_bias, v_bias = np.array_split(weights, 3)          q_b...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `kv_count`

Occurrences: 2

Context: ...     "tensor_count": "tensor_count",             "kv_count": "kv_count",         },         "general": {"fil...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ...al to skip further processing             name = "lm_head.weight"             parsed_parameters = kwargs.ge...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `load_gguf_checkpoint`

Occurrences: 1

Context: ...te(sub_map)      return gguf_to_hf_name_map   def load_gguf_checkpoint(gguf_checkpoint_path, return_tensors=False, model...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `model`

Occurrences: 4

Context: ...ict:         # An exception for qwen2moe/qwen3moe model, where the expert layers are packed         if mo...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `model_executor`

Occurrences: 1

Context: ...thub.com/vllm-project/vllm/blob/v0.6.4.post1/vllm/model_executor/model_loader/loader.py#L1115-L1147 def get_gguf_h...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `model_loader`

Occurrences: 1

Context: ...roject/vllm/blob/v0.6.4.post1/vllm/model_executor/model_loader/loader.py#L1115-L1147 def get_gguf_hf_weights_map...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `model_name`

Occurrences: 4

Context: ...nts may miss `general.name` field in metadata     model_name = read_field(reader, "general.name")      updated...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `model_to_load`

Occurrences: 2

Context: ...point(gguf_checkpoint_path, return_tensors=False, model_to_load=None):     """     Load a GGUF file and return a ...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `model_type`

Occurrences: 23

Context: ...47 def get_gguf_hf_weights_map(     hf_model,     model_type: Optional[str] = None,     num_layers: Optional[i...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `modeling_gemma`

Occurrences: 1

Context: ...40dfcbbe00a916d4fc6/src/transformers/models/gemma/modeling_gemma.py#L89     def process(self, weights, name, **kwa...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `n_embed`

Occurrences: 16

Context: ...    num_heads = self.config["n_head"]             n_embed = self.config["hidden_size"]             if "weig...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `n_head`

Occurrences: 22

Context: ...rmute_weights(         self, weights: np.ndarray, n_head: int, num_kv_heads: Optional[int] = None     ) ->...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `name_map`

Occurrences: 2

Context: ...pp/tree/master/gguf-py#development"         )     name_map = get_tensor_name_map(arch, num_layers)      # Us...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `named_children`

Occurrences: 3

Context: ...submodule as well to get a correct mapping     if named_children := hf_model.named_children():         for name, c...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...in name:             num_heads = self.config.get("num_attention_heads")             num_kv_heads = self.config.get("num...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `num_experts`

Occurrences: 1

Context: ...apping[name]         w_counter = self.config.get("num_experts", 60)         for i in range(0, w_counter):      ...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `num_heads`

Occurrences: 8

Context: ...tn_k." in name or ".attn_q." in name:             num_heads = self.config.get("num_attention_heads")         ...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ... else model_type     num_layers = hf_model.config.num_hidden_layers if num_layers is None else num_layers     # hack:...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `num_key_value_heads`

Occurrences: 5

Context: ...ads")             num_kv_heads = self.config.get("num_key_value_heads")              if None in (num_heads, num_kv_head...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `num_kv_heads`

Occurrences: 9

Context: ...elf.config.get("num_attention_heads")             num_kv_heads = self.config.get("num_key_value_heads")         ...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `num_layers`

Occurrences: 6

Context: ..._model,     model_type: Optional[str] = None,     num_layers: Optional[int] = None,     qual_name: str = "", )...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...e from typing import NamedTuple, Optional  import numpy as np from tqdm.auto import tqdm  from .integrati...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `parameter_renames`

Occurrences: 4

Context: ...re, updated_architecture)          for parameter, parameter_renames in GGUF_TO_TRANSFORMERS_MAPPING.items():         ...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `parsed_parameters`

Occurrences: 32

Context: ...ng = kwargs.get("tensor_key_mapping")             parsed_parameters = kwargs.get("parsed_parameters")             if ...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `process`

Occurrences: 11

Context: ...one):         self.config = config or {}      def process(self, weights, name, **kwargs):         return GG...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `q_bias`

Occurrences: 4

Context: ...ob/master/convert_hf_to_gguf.py#L986-L998         q_bias, k_bias, v_bias = np.array_split(weights, 3)     ...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `qkv_bias`

Occurrences: 6

Context: ..._bias.reshape(n_head, n_embed // n_head)          qkv_bias = np.stack([q_bias, k_bias, v_bias], axis=1).flat...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `qkv_proj`

Occurrences: 1

Context: ...l_residual from tensors     # If `qkv_bias=True`, qkv_proj with bias will be present in the tensors     # If...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `qkv_weights`

Occurrences: 2

Context: ...shape(n_head, n_embed // n_head, n_embed)         qkv_weights = np.stack([q, k, v], axis=1)          return qkv...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `qual_name`

Occurrences: 4

Context: ...= None,     num_layers: Optional[int] = None,     qual_name: str = "", ):     """     GGUF uses this naming c...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `quantization_version`

Occurrences: 2

Context: ...},         "general": {"file_type": "file_type", "quantization_version": "quantization_version"},     },     "config": G...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `read_field`

Occurrences: 3

Context: ...ocessor,     "lfm2": Lfm2TensorProcessor, }   def read_field(reader, field):     if field not in reader.fields...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `reader_keys`

Occurrences: 6

Context: ...f_checkpoint_path)     fields = reader.fields     reader_keys = list(fields.keys())      parsed_parameters = {k...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `renamed_config_key`

Occurrences: 4

Context: ...key in parameter_renames[prefix]:                 renamed_config_key = parameter_renames[prefix][config_key]          ...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...   def load_gguf_checkpoint(gguf_checkpoint_path, return_tensors=False, model_to_load=None):     """     Load a GG...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `shared_expert_gate`

Occurrences: 1

Context: ..." in name:             # for compatibility tensor shared_expert_gate must be (1, 2048) dim,             # quantized on...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `source`

Occurrences: 1

Context: ...             "you can install `gguf` package from source refer to "             "https://github.com/ggerga...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `ssm_a`

Occurrences: 1

Context: ...hts = np.expand_dims(weights, axis=1)         if "ssm_a" in name:             # Original exponential impl...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `state_dict`

Occurrences: 3

Context: ...ngs are reversed     gguf_to_hf_name_map = {}     state_dict = hf_model.state_dict()     for hf_name in state_...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `sub_map`

Occurrences: 4

Context: ...   for name, child in named_children:             sub_map = get_gguf_hf_weights_map(child, model_type, num_...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `temp_name`

Occurrences: 2

Context: ...        for i in range(0, w_counter):             temp_name = name.replace("mlp.experts.", f"mlp.experts.{i}....

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `tensor_count`

Occurrences: 2

Context: ... {             "version": "version",             "tensor_count": "tensor_count",             "kv_count": "kv_cou...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `tensor_key_mapping`

Occurrences: 11

Context: ...**kwargs):         if "_exp" in name:             tensor_key_mapping = kwargs.get("tensor_key_mapping")             pa...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...         weights = dequantize(tensor.data, tensor.tensor_type)              result = processor.process(        ...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `tensors`

Occurrences: 16

Context: ...eight = weights[i]             parsed_parameters["tensors"][temp_name] = torch.from_numpy(np.copy(exp_weigh...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `tie_word_embeddings`

Occurrences: 3

Context: ...chitecture} is not supported yet.")      # Handle tie_word_embeddings, if lm_head.weight is not present in tensors,    ...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `tokenizer`

Occurrences: 8

Context: ...},     },     "config": GGUF_CONFIG_MAPPING,     "tokenizer": {"tokenizer": GGUF_TOKENIZER_MAPPING["tokenizer...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `tokenizer_config`

Occurrences: 2

Context: ...izer": GGUF_TOKENIZER_MAPPING["tokenizer"]},     "tokenizer_config": {"tokenizer": GGUF_TOKENIZER_MAPPING["tokenizer...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `tokenizer_parameters`

Occurrences: 3

Context: ...size" not in parsed_parameters["config"]:         tokenizer_parameters = parsed_parameters["tokenizer"]         if "toke...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `torch`

Occurrences: 6

Context: ... get_logger   if is_torch_available():     import torch  logger = get_logger(__name__)   GGUF_TO_TRANSFOR...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `tqdm`

Occurrences: 3

Context: ...ort NamedTuple, Optional  import numpy as np from tqdm.auto import tqdm  from .integrations import (    ...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `tqdm.auto`

Occurrences: 1

Context: ...ort NamedTuple, Optional  import numpy as np from tqdm.auto import tqdm  from .integrations import (     GGUF...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `typing`

Occurrences: 1

Context: ... # limitations under the License.  import re from typing import NamedTuple, Optional  import numpy as np f...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `updated_architecture`

Occurrences: 10

Context: ...el_name = read_field(reader, "general.name")      updated_architecture = None     # in llama.cpp mistral models use the ...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `use_parallel_residual`

Occurrences: 5

Context: ...tablelm architecture, we need to set qkv_bias and use_parallel_residual from tensors     # If `qkv_bias=True`, qkv_proj w...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `use_qkv_bias`

Occurrences: 1

Context: ...der.tensors)         parsed_parameters["config"]["use_qkv_bias"] = qkv_bias         parsed_parameters["config"][...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `v_bias`

Occurrences: 4

Context: ...t_hf_to_gguf.py#L986-L998         q_bias, k_bias, v_bias = np.array_split(weights, 3)          q_bias = q_...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...num_kv_heads > 0         ]      # retrieve config vocab_size from tokenizer     # Please refer to https://gith...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

### `w_counter`

Occurrences: 2

Context: ...2         name = tensor_key_mapping[name]         w_counter = self.config.get("num_experts", 60)         for ...

[View in documentation](modeling_gguf_pytorch_utils.py_docs.md)

