# Keywords: modeling_utils.py

**File**: `src/transformers/modeling_utils.py`
**Keywords extracted**: 850

---

## Keyword Index

### `.distributed`

Occurrences: 10

Context: ...rom_offload   _torch_distributed_available = torch.distributed.is_available() _is_dtensor_available = _torch_dis...

[View in documentation](modeling_utils.py_docs.md)

### `.utils`

Occurrences: 4

Context: ... torch.distributions import constraints from torch.utils.checkpoint import checkpoint  from . import initi...

[View in documentation](modeling_utils.py_docs.md)

### `AttentionInterface`

Occurrences: 6

Context: ..."does not follow the functional approach based on AttentionInterface "                     "(see https://huggingface.c...

[View in documentation](modeling_utils.py_docs.md)

### `AttributeError`

Occurrences: 6

Context: ...aram._is_hf_initialized = True             except AttributeError:                 pass      def get_parameter_or_b...

[View in documentation](modeling_utils.py_docs.md)

### `AutoModel`

Occurrences: 9

Context: ...       ```python         from transformers import AutoModel          model = AutoModel.from_pretrained("googl...

[View in documentation](modeling_utils.py_docs.md)

### `BertConfig`

Occurrences: 1

Context: ...   ```python         >>> from transformers import BertConfig, BertModel          >>> # Download model and conf...

[View in documentation](modeling_utils.py_docs.md)

### `BertModel`

Occurrences: 4

Context: ...         >>> from transformers import BertConfig, BertModel          >>> # Download model and configuration f...

[View in documentation](modeling_utils.py_docs.md)

### `Callable`

Occurrences: 5

Context: ...ns import defaultdict from collections.abc import Callable, Sequence from contextlib import contextmanager f...

[View in documentation](modeling_utils.py_docs.md)

### `CompileConfig`

Occurrences: 4

Context: ...import custom_object_save from .generation import CompileConfig, GenerationConfig from .integrations import PeftA...

[View in documentation](modeling_utils.py_docs.md)

### `ContextManagers`

Occurrences: 3

Context: ...ME,     WEIGHTS_INDEX_NAME,     WEIGHTS_NAME,     ContextManagers,     KernelConfig,     PushToHubMixin,     cached...

[View in documentation](modeling_utils.py_docs.md)

### `DTensor`

Occurrences: 2

Context: ...ailable:     from torch.distributed.tensor import DTensor  if is_sagemaker_mp_enabled():     import smdistr...

[View in documentation](modeling_utils.py_docs.md)

### `DataParallel`

Occurrences: 2

Context: ...device     except StopIteration:         # For nn.DataParallel compatibility in PyTorch 1.5          def find_te...

[View in documentation](modeling_utils.py_docs.md)

### `Decoder`

Occurrences: 2

Context: ...orch import nn         import torch         class Decoder(nn.Module):             def __init__(self):      ...

[View in documentation](modeling_utils.py_docs.md)

### `DeepSpeed`

Occurrences: 9

Context: ...ds_init_called:             logger.info("Detected DeepSpeed ZeRO-3: activating zero.init() for this model")  ...

[View in documentation](modeling_utils.py_docs.md)

### `Device`

Occurrences: 2

Context: ...rnels`"             )         from kernels import Device, Mode, kernelize          mode = Mode.INFERENCE i...

[View in documentation](modeling_utils.py_docs.md)

### `DeviceMesh`

Occurrences: 2

Context: ...size.             device_mesh (`torch.distributed.DeviceMesh`, *optional*):                 A torch device mes...

[View in documentation](modeling_utils.py_docs.md)

### `DistributedConfig`

Occurrences: 2

Context: ...revert_weight_conversion from .distributed import DistributedConfig from .dynamic_module_utils import custom_object_s...

[View in documentation](modeling_utils.py_docs.md)

### `DownloadKwargs`

Occurrences: 2

Context: ...lInterface, OutputRecorder from .utils.hub import DownloadKwargs, create_and_tag_model_card, get_checkpoint_shard_...

[View in documentation](modeling_utils.py_docs.md)

### `DropOut`

Occurrences: 1

Context: ...l()  # Set model in evaluation mode to deactivate DropOut modules by default         model.set_use_kernels(...

[View in documentation](modeling_utils.py_docs.md)

### `EmbeddingAccessMixin`

Occurrences: 2

Context: ...rs(exclude_embeddings=exclude_embeddings)   class EmbeddingAccessMixin:     """     Base utilities to regroup getters an...

[View in documentation](modeling_utils.py_docs.md)

### `Encoder`

Occurrences: 2

Context: ...self.embedding = nn.Embedding(8,8)          class Encoder(nn.Module):             def __init__(self):      ...

[View in documentation](modeling_utils.py_docs.md)

### `EncoderDecoder`

Occurrences: 2

Context: ...self.embedding = nn.Embedding(8,8)          class EncoderDecoder(nn.Module):             def __init__(self):      ...

[View in documentation](modeling_utils.py_docs.md)

### `Enum`

Occurrences: 2

Context: ...contextlib import contextmanager from enum import Enum from functools import partial, wraps from itertoo...

[View in documentation](modeling_utils.py_docs.md)

### `FeatureExtractor`

Occurrences: 1

Context: ...    Encode raw audio retrieved from a respective `FeatureExtractor` into discrete audio codebooks (with x channels) ...

[View in documentation](modeling_utils.py_docs.md)

### `FutureWarning`

Occurrences: 2

Context: ...ated and will be removed in v5 of Transformers.", FutureWarning             )         else:             device = ...

[View in documentation](modeling_utils.py_docs.md)

### `GGUF`

Occurrences: 5

Context: ...ile}")      elif gguf_file:         # Case 1: the GGUF file is present locally         if os.path.isfile...

[View in documentation](modeling_utils.py_docs.md)

### `GatheredParameters`

Occurrences: 10

Context: ...import deepspeed              with deepspeed.zero.GatheredParameters(model_embeds.weight, modifier_rank=None):        ...

[View in documentation](modeling_utils.py_docs.md)

### `GeneralInterface`

Occurrences: 2

Context: ... from .utils.generic import _CAN_RECORD_REGISTRY, GeneralInterface, OutputRecorder from .utils.hub import DownloadKw...

[View in documentation](modeling_utils.py_docs.md)

### `GenerationConfig`

Occurrences: 2

Context: ...bject_save from .generation import CompileConfig, GenerationConfig from .integrations import PeftAdapterMixin, deeps...

[View in documentation](modeling_utils.py_docs.md)

### `GenerationMixin`

Occurrences: 7

Context: ...n generate sequences with `.generate()` from the `GenerationMixin`.          Under the hood, on classes where this ...

[View in documentation](modeling_utils.py_docs.md)

### `GitHub`

Occurrences: 4

Context: ...ons/new"                 " or in the Transformers GitHub repo: https://github.com/huggingface/transformers...

[View in documentation](modeling_utils.py_docs.md)

### `GroupNorm`

Occurrences: 1

Context: ...        elif (             isinstance(module, (nn.GroupNorm, nn.BatchNorm1d, nn.BatchNorm2d, nn.BatchNorm3d))...

[View in documentation](modeling_utils.py_docs.md)

### `HQQLinear`

Occurrences: 9

Context: ...od.HQQ:             from hqq.core.quantize import HQQLinear              # Since HQQLinear stores some tensor...

[View in documentation](modeling_utils.py_docs.md)

### `HfQuantizer`

Occurrences: 5

Context: ... import id_tensor_storage from .quantizers import HfQuantizer from .quantizers.auto import get_hf_quantizer fro...

[View in documentation](modeling_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...eam Authors, Facebook AI Research authors and The HuggingFace Inc. team. # Copyright (c) 2018, NVIDIA CORPORATI...

[View in documentation](modeling_utils.py_docs.md)

### `ImportError`

Occurrences: 14

Context: ...    try:             import psutil         except ImportError:             raise ImportError("You need to insta...

[View in documentation](modeling_utils.py_docs.md)

### `InstructBlipForConditionalGeneration`

Occurrences: 1

Context: ... an instance attribute, so models like         # `InstructBlipForConditionalGeneration` can dynamically update it without modifying the ...

[View in documentation](modeling_utils.py_docs.md)

### `KernelConfig`

Occurrences: 2

Context: ..._NAME,     WEIGHTS_NAME,     ContextManagers,     KernelConfig,     PushToHubMixin,     cached_file,     check_t...

[View in documentation](modeling_utils.py_docs.md)

### `LOSS_MAPPING`

Occurrences: 5

Context: ...   verify_tp_plan, ) from .loss.loss_utils import LOSS_MAPPING from .modeling_flash_attention_utils import lazy_...

[View in documentation](modeling_utils.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ... nn.BatchNorm2d, nn.BatchNorm3d))             or "LayerNorm" in module.__class__.__name__             or "RMS...

[View in documentation](modeling_utils.py_docs.md)

### `LayerNorms`

Occurrences: 1

Context: ...  # We cannot use `isinstance` on the RMSNorms or LayerNorms, as they usually are custom modules which change ...

[View in documentation](modeling_utils.py_docs.md)

### `LlamaAttention`

Occurrences: 6

Context: ...record_outputs = {                  "attentions": LlamaAttention,                  "hidden_states": LlamaDecoderLa...

[View in documentation](modeling_utils.py_docs.md)

### `LlamaDecoderLayer`

Occurrences: 3

Context: ... to either:              - A module class (e.g., `LlamaDecoderLayer`), using default index conventions:              ...

[View in documentation](modeling_utils.py_docs.md)

### `LlamaModel`

Occurrences: 1

Context: ...u can do this:           ```python          class LlamaModel(PreTrainedModel):              _can_record_output...

[View in documentation](modeling_utils.py_docs.md)

### `MistralModel`

Occurrences: 1

Context: ...s), return self         # This handles cases like MistralModel which is itself the decoder         return self  ...

[View in documentation](modeling_utils.py_docs.md)

### `ModuleUtilsMixin`

Occurrences: 6

Context: ...get_parameter_device(parameter: Union[nn.Module, "ModuleUtilsMixin"]):     try:         return next(parameter.parame...

[View in documentation](modeling_utils.py_docs.md)

### `MultiheadAttention`

Occurrences: 1

Context: ....padding_idx])         elif isinstance(module, nn.MultiheadAttention):             # This uses torch's original init  ...

[View in documentation](modeling_utils.py_docs.md)

### `MultivariateNormal`

Occurrences: 1

Context: ...ibution = torch.distributions.multivariate_normal.MultivariateNormal(                 mean_embeddings, covariance_matr...

[View in documentation](modeling_utils.py_docs.md)

### `MyClass`

Occurrences: 2

Context: ...orch import nn         import torch         class MyClass(nn.Module):             def __init__(self):      ...

[View in documentation](modeling_utils.py_docs.md)

### `NotImplementedError`

Occurrences: 6

Context: ...se_model.get_input_embeddings()             raise NotImplementedError(                 f"`get_input_embeddings` not aut...

[View in documentation](modeling_utils.py_docs.md)

### `OutputRecorder`

Occurrences: 7

Context: ...ic import _CAN_RECORD_REGISTRY, GeneralInterface, OutputRecorder from .utils.hub import DownloadKwargs, create_and...

[View in documentation](modeling_utils.py_docs.md)

### `ParameterList`

Occurrences: 1

Context: ...(".")[:-1]) for key in names}          # torch.nn.ParameterList is a special case where two parameter keywords   ...

[View in documentation](modeling_utils.py_docs.md)

### `PartialState`

Occurrences: 2

Context: ..., you should set device_map={"                 ": PartialState().process_index} where PartialState comes from ac...

[View in documentation](modeling_utils.py_docs.md)

### `PathLike`

Occurrences: 11

Context: ...ad_state_dict(     checkpoint_file: Union[str, os.PathLike],     is_quantized: bool = False,     map_locatio...

[View in documentation](modeling_utils.py_docs.md)

### `PeftAdapterMixin`

Occurrences: 2

Context: ...onfig, GenerationConfig from .integrations import PeftAdapterMixin, deepspeed_config, is_deepspeed_zero3_enabled, is...

[View in documentation](modeling_utils.py_docs.md)

### `PipelineParallel`

Occurrences: 4

Context: ...ype      return config, dtype, dtype_orig   class PipelineParallel(Enum):     inputs = 0     outputs = 1   class Mod...

[View in documentation](modeling_utils.py_docs.md)

### `PreTrainedAudioTokenizerBase`

Occurrences: 1

Context: ...AttentionInterface = AttentionInterface()   class PreTrainedAudioTokenizerBase(PreTrainedModel):     """     Class that addition...

[View in documentation](modeling_utils.py_docs.md)

### `PreTrainedConfig`

Occurrences: 14

Context: ...lization as init from .configuration_utils import PreTrainedConfig from .conversion_mapping import get_checkpoint_co...

[View in documentation](modeling_utils.py_docs.md)

### `PreTrainedModel`

Occurrences: 28

Context: ...e = TypeVar("SpecificPreTrainedModelType", bound="PreTrainedModel") _init_weights = True _is_quantized = False _is_...

[View in documentation](modeling_utils.py_docs.md)

### `PushToHubMixin`

Occurrences: 4

Context: ..._NAME,     ContextManagers,     KernelConfig,     PushToHubMixin,     cached_file,     check_torch_load_is_safe,  ...

[View in documentation](modeling_utils.py_docs.md)

### `PyTorch`

Occurrences: 10

Context: ...n:         # For nn.DataParallel compatibility in PyTorch 1.5          def find_tensor_attributes(module: n...

[View in documentation](modeling_utils.py_docs.md)

### `QuantizationConfigMixin`

Occurrences: 2

Context: ...rameters.             quantization_config (`Union[QuantizationConfigMixin,Dict]`, *optional*):                 A dictionary...

[View in documentation](modeling_utils.py_docs.md)

### `QuantizationMethod`

Occurrences: 9

Context: ...ict_report from .utils.quantization_config import QuantizationMethod   if is_accelerate_available():     from accelera...

[View in documentation](modeling_utils.py_docs.md)

### `RotaryEmbedding`

Occurrences: 1

Context: ...values())[0]             # This is needed for the RotaryEmbedding, which was not initialized on the correct device ...

[View in documentation](modeling_utils.py_docs.md)

### `RuntimeError`

Occurrences: 2

Context: ...   if len(error_names) > 0:                 raise RuntimeError(                     f"The weights trying to be s...

[View in documentation](modeling_utils.py_docs.md)

### `SpecificPreTrainedModelType`

Occurrences: 4

Context: ... os.environ.get("XLA_DOWNCAST_BF16", "0").upper() SpecificPreTrainedModelType = TypeVar("SpecificPreTrainedModelType", bound="P...

[View in documentation](modeling_utils.py_docs.md)

### `StopIteration`

Occurrences: 1

Context: ...rn next(parameter.parameters()).device     except StopIteration:         # For nn.DataParallel compatibility in P...

[View in documentation](modeling_utils.py_docs.md)

### `Tensor`

Occurrences: 29

Context: ...ort save_file as safe_save_file from torch import Tensor, nn from torch.distributions import constraints f...

[View in documentation](modeling_utils.py_docs.md)

### `Thread`

Occurrences: 3

Context: ...from itertools import cycle from threading import Thread from typing import Any, Optional, TypeVar, Union,...

[View in documentation](modeling_utils.py_docs.md)

### `TimmWrapperModel`

Occurrences: 1

Context: ...cular model.         # (initially introduced with TimmWrapperModel to remove prefix and make checkpoints compatible ...

[View in documentation](modeling_utils.py_docs.md)

### `TypeError`

Occurrences: 3

Context: ...ance(config, PreTrainedConfig):             raise TypeError(                 f"Parameter config in `{self.__c...

[View in documentation](modeling_utils.py_docs.md)

### `TypeVar`

Occurrences: 2

Context: ...g import Thread from typing import Any, Optional, TypeVar, Union, get_type_hints from zipfile import is_zip...

[View in documentation](modeling_utils.py_docs.md)

### `UnicodeDecodeError`

Occurrences: 1

Context: ...ly."                     ) from e         except (UnicodeDecodeError, ValueError):             raise OSError(f"Unable ...

[View in documentation](modeling_utils.py_docs.md)

### `UserWarning`

Occurrences: 1

Context: ... the generation config.",                         UserWarning,                     )                     for pa...

[View in documentation](modeling_utils.py_docs.md)

### `ValueError`

Occurrences: 48

Context: ...              else:                         raise ValueError(f"Cannot load safetensors of unknown dtype {k_dty...

[View in documentation](modeling_utils.py_docs.md)

### `WeightConverter`

Occurrences: 4

Context: ...onversion_mapping from .core_model_loading import WeightConverter, convert_and_load_state_dict_in_model, revert_wei...

[View in documentation](modeling_utils.py_docs.md)

### `_CAN_RECORD_REGISTRY`

Occurrences: 2

Context: ...ilable,     logging, ) from .utils.generic import _CAN_RECORD_REGISTRY, GeneralInterface, OutputRecorder from .utils.hub...

[View in documentation](modeling_utils.py_docs.md)

### `__init__`

Occurrences: 26

Context: ...es from     # `config.base_model_tp_plan` during `__init__`.     # It should identify the layers exactly: if...

[View in documentation](modeling_utils.py_docs.md)

### `__init_subclass__`

Occurrences: 2

Context: ..."input_ids": torch.tensor(DUMMY_INPUTS)}      def __init_subclass__(cls, **kwargs):         super().__init_subclass__...

[View in documentation](modeling_utils.py_docs.md)

### `__version__`

Occurrences: 2

Context: ...s smp     from smdistributed.modelparallel import __version__ as SMP_VERSION      IS_SAGEMAKER_MP_POST_1_10 = v...

[View in documentation](modeling_utils.py_docs.md)

### `_add_variant`

Occurrences: 27

Context: ...m_type: tensor}, strict=False, assign=True)   def _add_variant(weights_name: str, variant: Optional[str] = None)...

[View in documentation](modeling_utils.py_docs.md)

### `_adjust_bias`

Occurrences: 2

Context: ..._level_params[source_n])                     self._adjust_bias(parent, top_level_params[source_n])              ...

[View in documentation](modeling_utils.py_docs.md)

### `_adjust_missing_and_unexpected_keys`

Occurrences: 2

Context: ...eys         missing_keys, unexpected_keys = model._adjust_missing_and_unexpected_keys(missing_keys, unexpected_keys)          # Post-pr...

[View in documentation](modeling_utils.py_docs.md)

### `_backward_compatibility_gradient_checkpointing`

Occurrences: 2

Context: ...the keys         self.init_weights()         self._backward_compatibility_gradient_checkpointing()      @property     def tp_plan(self) -> dict[st...

[View in documentation](modeling_utils.py_docs.md)

### `_can_set_attn_implementation`

Occurrences: 3

Context: ...rn applicable_attention      @classmethod     def _can_set_attn_implementation(cls) -> bool:         """Detect whether the class...

[View in documentation](modeling_utils.py_docs.md)

### `_check_and_adjust_attn_implementation`

Occurrences: 3

Context: ... self.config._attn_implementation_internal = self._check_and_adjust_attn_implementation(             self.config._attn_implementation, is...

[View in documentation](modeling_utils.py_docs.md)

### `_copy_lm_head_original_to_resized`

Occurrences: 3

Context: ...rs(params, modifier_rank=0):                 self._copy_lm_head_original_to_resized(                     new_lm_head, old_lm_head, nu...

[View in documentation](modeling_utils.py_docs.md)

### `_end_ptr`

Occurrences: 3

Context: ...orch checkpoint file '{checkpoint_file}'.")   def _end_ptr(tensor: torch.Tensor) -> int:     # extract the e...

[View in documentation](modeling_utils.py_docs.md)

### `_find_disjoint`

Occurrences: 2

Context: ...n tied.keys()])     return tied_weight_keys   def _find_disjoint(tensors: list[set[str]], state_dict: dict[str, to...

[View in documentation](modeling_utils.py_docs.md)

### `_find_identical`

Occurrences: 2

Context: ...    return shared_tensors, disjoint_tensors   def _find_identical(tensors: list[set[str]], state_dict: dict[str, to...

[View in documentation](modeling_utils.py_docs.md)

### `_fix_state_dict_key_on_save`

Occurrences: 3

Context: ...o         return model      @staticmethod     def _fix_state_dict_key_on_save(key) -> tuple[str, bool]:         """         Sim...

[View in documentation](modeling_utils.py_docs.md)

### `_fix_state_dict_keys_on_save`

Occurrences: 2

Context: ...s compatible with timm)         state_dict = self._fix_state_dict_keys_on_save(state_dict)         # If model was sharded, we ca...

[View in documentation](modeling_utils.py_docs.md)

### `_flash_attn_2_can_dispatch`

Occurrences: 3

Context: ...ise, can't generate         return False      def _flash_attn_2_can_dispatch(self, is_init_check: bool = False) -> bool:      ...

[View in documentation](modeling_utils.py_docs.md)

### `_flash_attn_3_can_dispatch`

Occurrences: 3

Context: ...we can return `True`         return True      def _flash_attn_3_can_dispatch(self, is_init_check: bool = False) -> bool:      ...

[View in documentation](modeling_utils.py_docs.md)

### `_flex_attn_can_dispatch`

Occurrences: 2

Context: ...le_flash_sdp(False)          return True      def _flex_attn_can_dispatch(self, is_init_check: bool = False) -> bool:      ...

[View in documentation](modeling_utils.py_docs.md)

### `_from_config`

Occurrences: 1

Context: ...  @classmethod     @restore_default_dtype     def _from_config(cls, config, **kwargs):         """         All c...

[View in documentation](modeling_utils.py_docs.md)

### `_get_dtype`

Occurrences: 2

Context: ...  return checkpoint_files, sharded_metadata   def _get_dtype(     cls,     dtype: Optional[Union[str, torch.dt...

[View in documentation](modeling_utils.py_docs.md)

### `_get_no_split_modules`

Occurrences: 1

Context: ...atures = input_embeddings.num_embeddings      def _get_no_split_modules(self, device_map: str):         """         Get t...

[View in documentation](modeling_utils.py_docs.md)

### `_get_resized_embeddings`

Occurrences: 3

Context: ..._input_embeddings()         new_embeddings = self._get_resized_embeddings(             old_embeddings, new_num_tokens, pad_...

[View in documentation](modeling_utils.py_docs.md)

### `_get_resized_lm_head`

Occurrences: 2

Context: ...         else:                 new_lm_head = self._get_resized_lm_head(old_lm_head, new_num_tokens, mean_resizing=mean_r...

[View in documentation](modeling_utils.py_docs.md)

### `_get_resolved_checkpoint_files`

Occurrences: 2

Context: ...}.{variant}.{name}"     return weights_name   def _get_resolved_checkpoint_files(     pretrained_model_name_or_path: Optional[Unio...

[View in documentation](modeling_utils.py_docs.md)

### `_get_tied_weight_keys`

Occurrences: 3

Context: ...   stop = tensor.data_ptr()     return stop   def _get_tied_weight_keys(module: nn.Module) -> list[str]:     tied_weight_...

[View in documentation](modeling_utils.py_docs.md)

### `_hook_rss_memory_post_forward`

Occurrences: 2

Context: ...ss         return None      @staticmethod     def _hook_rss_memory_post_forward(module, *args, **kwargs):         try:           ...

[View in documentation](modeling_utils.py_docs.md)

### `_hook_rss_memory_pre_forward`

Occurrences: 2

Context: ...ed as a mixin.     """      @staticmethod     def _hook_rss_memory_pre_forward(module, *args, **kwargs):         try:           ...

[View in documentation](modeling_utils.py_docs.md)

### `_init_added_embeddings_weights_with_mean`

Occurrences: 4

Context: ...t], modifier_rank=None):                     self._init_added_embeddings_weights_with_mean(                         old_embeddings, new_embe...

[View in documentation](modeling_utils.py_docs.md)

### `_init_added_lm_head_bias_with_mean`

Occurrences: 3

Context: ...as_new_lm_head_bias:                         self._init_added_lm_head_bias_with_mean(old_lm_head, new_lm_head, added_num_tokens)      ...

[View in documentation](modeling_utils.py_docs.md)

### `_init_added_lm_head_weights_with_mean`

Occurrences: 3

Context: ...ms, modifier_rank=None):                     self._init_added_lm_head_weights_with_mean(                         old_lm_head, new_lm_head...

[View in documentation](modeling_utils.py_docs.md)

### `_init_weights`

Occurrences: 13

Context: ...ficPreTrainedModelType", bound="PreTrainedModel") _init_weights = True _is_quantized = False _is_ds_init_called =...

[View in documentation](modeling_utils.py_docs.md)

### `_initialize_missing_keys`

Occurrences: 2

Context: ...thout the `_is_hf_initialzed` flag)         model._initialize_missing_keys(is_quantized)          # Tie the weights         ...

[View in documentation](modeling_utils.py_docs.md)

### `_initialize_weights`

Occurrences: 5

Context: ....normal_(module.gate, mean=0.0, std=std)      def _initialize_weights(self, module):         """         Initialize the...

[View in documentation](modeling_utils.py_docs.md)

### `_load_parameter_into_model`

Occurrences: 3

Context: ...hared)     return shared_tensors, identical   def _load_parameter_into_model(model: "PreTrainedModel", param_name: str, tensor...

[View in documentation](modeling_utils.py_docs.md)

### `_load_pretrained_model`

Occurrences: 2

Context: ... mismatched_keys, offload_index, error_msgs = cls._load_pretrained_model(             model,             state_dict,      ...

[View in documentation](modeling_utils.py_docs.md)

### `_load_state_dict_into_zero3_model`

Occurrences: 2

Context: ...ty_weights, ) from .integrations.deepspeed import _load_state_dict_into_zero3_model from .integrations.eager_paged import eager_paged...

[View in documentation](modeling_utils.py_docs.md)

### `_move_missing_keys_from_meta_to_cpu`

Occurrences: 2

Context: ...s | {k[0] for k in mismatched_keys}         model._move_missing_keys_from_meta_to_cpu(miss_and_mismatched, dtype, hf_quantizer)        ...

[View in documentation](modeling_utils.py_docs.md)

### `_resize_token_embeddings`

Occurrences: 2

Context: ...he model.         """         model_embeds = self._resize_token_embeddings(new_num_tokens, pad_to_multiple_of, mean_resizing...

[View in documentation](modeling_utils.py_docs.md)

### `_sdpa_can_dispatch`

Occurrences: 2

Context: ...                  )          return True      def _sdpa_can_dispatch(self, is_init_check: bool = False) -> bool:      ...

[View in documentation](modeling_utils.py_docs.md)

### `_set_default_dtype`

Occurrences: 3

Context: ... {dtype}"             )          dtype_orig = cls._set_default_dtype(dtype)     else:         # set fp32 as the defaul...

[View in documentation](modeling_utils.py_docs.md)

### `_set_gradient_checkpointing`

Occurrences: 11

Context: ...b         # we will fall back to the overwritten `_set_gradient_checkpointing` method         _is_using_old_format = "value" in...

[View in documentation](modeling_utils.py_docs.md)

### `_skip_init`

Occurrences: 2

Context: ..._init_weights      _init_weights = False      def _skip_init(*args, **kwargs):         pass      # Save the or...

[View in documentation](modeling_utils.py_docs.md)

### `_wrapper`

Occurrences: 2

Context: ...uld restore it.     """      @wraps(func)     def _wrapper(*args, **kwargs):         old_dtype = torch.get_d...

[View in documentation](modeling_utils.py_docs.md)

### `abstractmethod`

Occurrences: 3

Context: ...ort re import sys import warnings from abc import abstractmethod from collections import defaultdict from collecti...

[View in documentation](modeling_utils.py_docs.md)

### `accelerate`

Occurrences: 9

Context: ...zero3_enabled, is_fsdp_enabled from .integrations.accelerate import (     _get_device_map,     accelerate_disp...

[View in documentation](modeling_utils.py_docs.md)

### `accelerate.hooks`

Occurrences: 1

Context: ...onMethod   if is_accelerate_available():     from accelerate.hooks import add_hook_to_module     from accelerate.uti...

[View in documentation](modeling_utils.py_docs.md)

### `accelerate.utils`

Occurrences: 2

Context: ...celerate.hooks import add_hook_to_module     from accelerate.utils import (         extract_model_from_parallel,    ...

[View in documentation](modeling_utils.py_docs.md)

### `accelerate.utils.modeling`

Occurrences: 1

Context: ...      extract_model_from_parallel,     )     from accelerate.utils.modeling import get_state_dict_from_offload   _torch_distr...

[View in documentation](modeling_utils.py_docs.md)

### `accelerate_dispatch`

Occurrences: 2

Context: ...ions.accelerate import (     _get_device_map,     accelerate_dispatch,     check_and_set_device_map,     expand_device_...

[View in documentation](modeling_utils.py_docs.md)

### `accelerator_device_map`

Occurrences: 3

Context: ...meta devices, and cast to proper torch.device     accelerator_device_map = {         param: torch.device(device) for param...

[View in documentation](modeling_utils.py_docs.md)

### `active_adapter`

Occurrences: 5

Context: ...    state_dict = peft_state_dict                  active_adapter = self.active_adapters()                  if len(...

[View in documentation](modeling_utils.py_docs.md)

### `active_adapters`

Occurrences: 1

Context: ...state_dict                  active_adapter = self.active_adapters()                  if len(active_adapter) > 1:   ...

[View in documentation](modeling_utils.py_docs.md)

### `adapter_kwargs`

Occurrences: 9

Context: ...    variant = kwargs.pop("variant", None)         adapter_kwargs = kwargs.pop("adapter_kwargs", {})         adapte...

[View in documentation](modeling_utils.py_docs.md)

### `adapter_name`

Occurrences: 5

Context: ...       "by iteratively calling `model.set_adapter(adapter_name)` then `model.save_pretrained(...)`"             ...

[View in documentation](modeling_utils.py_docs.md)

### `add_hook_to_module`

Occurrences: 3

Context: ...ate_available():     from accelerate.hooks import add_hook_to_module     from accelerate.utils import (         extrac...

[View in documentation](modeling_utils.py_docs.md)

### `add_memory_hooks`

Occurrences: 2

Context: ...m_rss_diff") else 0)         return None      def add_memory_hooks(self):         """         Add a memory hook befo...

[View in documentation](modeling_utils.py_docs.md)

### `add_model_tags`

Occurrences: 2

Context: ...r(self.config, "gradient_checkpointing")      def add_model_tags(self, tags: Union[list[str], str]) -> None:      ...

[View in documentation](modeling_utils.py_docs.md)

### `add_prefix`

Occurrences: 2

Context: ...     def retrieve_modules_from_names(self, names, add_prefix=False, remove_prefix=False):         module_keys ...

[View in documentation](modeling_utils.py_docs.md)

### `add_safe_globals`

Occurrences: 1

Context: ...aries and any types added via torch.serialization.add_safe_globals().                 When set to False, we can load...

[View in documentation](modeling_utils.py_docs.md)

### `added_num_tokens`

Occurrences: 17

Context: ...`mean_resizing=False`"             )              added_num_tokens = new_num_tokens - old_num_tokens             if ...

[View in documentation](modeling_utils.py_docs.md)

### `additional_unexpected_patterns`

Occurrences: 2

Context: ...") for buffer, _ in self.named_buffers())         additional_unexpected_patterns = [r"rotary_emb\.inv_freq"] if has_inv_freq_buffe...

[View in documentation](modeling_utils.py_docs.md)

### `adjust_generation_fn`

Occurrences: 2

Context: ...      if model.can_generate() and hasattr(model, "adjust_generation_fn"):             model.adjust_generation_fn(       ...

[View in documentation](modeling_utils.py_docs.md)

### `all_pointer`

Occurrences: 3

Context: ...(), set(), set(), set()         else:             all_pointer = set()             if checkpoint_files is not No...

[View in documentation](modeling_utils.py_docs.md)

### `all_tied_weights_keys`

Occurrences: 7

Context: ...self.config.tie_encoder_decoder:             self.all_tied_weights_keys = {}         else:             self.all_tied_weig...

[View in documentation](modeling_utils.py_docs.md)

### `allocation_factor`

Occurrences: 1

Context: ...n the model size in this function (i.e. using an `allocation_factor` > 1) as     cudaMalloc is not a bottleneck at al...

[View in documentation](modeling_utils.py_docs.md)

### `allow_in_graph`

Occurrences: 1

Context: ...models are text      @property     @torch._dynamo.allow_in_graph     def can_record_outputs(self) -> dict[str, Out...

[View in documentation](modeling_utils.py_docs.md)

### `allowed_name`

Occurrences: 4

Context: ... )          if (             any(                 allowed_name in class_name.__name__.lower()                 fo...

[View in documentation](modeling_utils.py_docs.md)

### `applicable_attention`

Occurrences: 9

Context: ...tr], is_init_check: bool = False) -> str:         applicable_attention = "sdpa" if requested_attention is None else requ...

[View in documentation](modeling_utils.py_docs.md)

### `applicable_attn_implementation`

Occurrences: 11

Context: ... sdpa (to potentially eager).         """         applicable_attn_implementation = attn_implementation          # If FA not instal...

[View in documentation](modeling_utils.py_docs.md)

### `archive_file`

Occurrences: 8

Context: ...ly defined, load this by default.                 archive_file = os.path.join(pretrained_model_name_or_path, sub...

[View in documentation](modeling_utils.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...patible with FA3         if hasattr(self.config, "attention_dropout") and self.config.attention_dropout > 0:         ...

[View in documentation](modeling_utils.py_docs.md)

### `attention_interface`

Occurrences: 2

Context: ..."(see https://huggingface.co/docs/transformers/en/attention_interface)"                 )             else:            ...

[View in documentation](modeling_utils.py_docs.md)

### `attention_mask`

Occurrences: 22

Context: ..._extended_attention_mask_for_decoder(input_shape, attention_mask, device=None):         if device is not None:    ...

[View in documentation](modeling_utils.py_docs.md)

### `attn_implementation`

Occurrences: 41

Context: ...._set_default_dtype(dtype)          # If passing `attn_implementation` as kwargs, respect it (it will be applied recurs...

[View in documentation](modeling_utils.py_docs.md)

### `attribute`

Occurrences: 26

Context: ....info(                         "Since the `dtype` attribute can't be found in model's config object, "       ...

[View in documentation](modeling_utils.py_docs.md)

### `audio_codes`

Occurrences: 1

Context: ...    """      @abstractmethod     def decode(self, audio_codes: torch.Tensor, *args, **kwargs):         """Decod...

[View in documentation](modeling_utils.py_docs.md)

### `audio_tokenizer`

Occurrences: 1

Context: ...ss that additionally defines the behavior of any `audio_tokenizer` to be added.     Characteristic for any of them:...

[View in documentation](modeling_utils.py_docs.md)

### `auto_class`

Occurrences: 8

Context: ...@classmethod     def register_for_auto_class(cls, auto_class="AutoModel"):         """         Register this c...

[View in documentation](modeling_utils.py_docs.md)

### `auto_conversion`

Occurrences: 4

Context: ...ule_from_name from .safetensors_conversion import auto_conversion from .utils import (     ADAPTER_SAFE_WEIGHTS_NAM...

[View in documentation](modeling_utils.py_docs.md)

### `auto_module`

Occurrences: 2

Context: ...ame__          import transformers.models.auto as auto_module          if not hasattr(auto_module, auto_class):...

[View in documentation](modeling_utils.py_docs.md)

### `base_model`

Occurrences: 16

Context: ...eturn self.embed_tokens         else:             base_model = getattr(self, "base_model_prefix", None)       ...

[View in documentation](modeling_utils.py_docs.md)

### `base_model_ep_plan`

Occurrences: 2

Context: ...e else {}             self._ep_plan = self.config.base_model_ep_plan.copy() if self.config.base_model_ep_plan is not N...

[View in documentation](modeling_utils.py_docs.md)

### `base_model_pp_plan`

Occurrences: 4

Context: ...e models, this     # attribute comes from `config.base_model_pp_plan` during `post_init`.     #     # The variable nam...

[View in documentation](modeling_utils.py_docs.md)

### `base_model_prefix`

Occurrences: 9

Context: ...    else:             base_model = getattr(self, "base_model_prefix", None)             if base_model is not None:   ...

[View in documentation](modeling_utils.py_docs.md)

### `base_model_tp_plan`

Occurrences: 5

Context: ...e models, this attribute comes from     # `config.base_model_tp_plan` during `__init__`.     # It should identify the ...

[View in documentation](modeling_utils.py_docs.md)

### `batch_size`

Occurrences: 7

Context: ...           device = attention_mask.device         batch_size, seq_length = input_shape         seq_ids = torch...

[View in documentation](modeling_utils.py_docs.md)

### `bias_mean`

Occurrences: 2

Context: ..._lm_head, new_lm_head, added_num_tokens):         bias_mean = torch.mean(old_lm_head.bias.data, axis=0, dtype...

[View in documentation](modeling_utils.py_docs.md)

### `bias_std`

Occurrences: 2

Context: ...d.bias.data, axis=0, dtype=torch.float32)         bias_std = torch.std(old_lm_head.bias.data, axis=0).to(tor...

[View in documentation](modeling_utils.py_docs.md)

### `big_modeling`

Occurrences: 1

Context: ...ttps://hf.co/docs/accelerate/main/en/usage_guides/big_modeling#designing-a-device-map).             max_memory (...

[View in documentation](modeling_utils.py_docs.md)

### `bitsandbytes`

Occurrences: 8

Context: ..._bitsandbytes_available():                 import bitsandbytes as bnb             else:                 raise Va...

[View in documentation](modeling_utils.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...se.             if (                 (self.config.bos_token_id is not None and self.config.bos_token_id == self....

[View in documentation](modeling_utils.py_docs.md)

### `byte_count`

Occurrences: 6

Context: ...avoid having to Malloc afterwards     for device, byte_count in total_byte_count.items():         if device.ty...

[View in documentation](modeling_utils.py_docs.md)

### `cache`

Occurrences: 10

Context: ...          try:                 # Load from URL or cache if already cached                 cached_file_kwa...

[View in documentation](modeling_utils.py_docs.md)

### `cache_dir`

Occurrences: 18

Context: ... will download the data if necessary.     """     cache_dir = download_kwargs.get("cache_dir")     force_down...

[View in documentation](modeling_utils.py_docs.md)

### `cached_file`

Occurrences: 7

Context: ...nagers,     KernelConfig,     PushToHubMixin,     cached_file,     check_torch_load_is_safe,     copy_func,    ...

[View in documentation](modeling_utils.py_docs.md)

### `cached_file_kwargs`

Occurrences: 11

Context: ...om URL or cache if already cached                 cached_file_kwargs = {                     "cache_dir": cache_dir,  ...

[View in documentation](modeling_utils.py_docs.md)

### `caching_allocator_warmup`

Occurrences: 2

Context: ...device_map(device_map, expected_keys)             caching_allocator_warmup(model, expanded_device_map, hf_quantizer)        ...

[View in documentation](modeling_utils.py_docs.md)

### `can_generate`

Occurrences: 7

Context: ...enerationConfig.from_model_config(config) if self.can_generate() else None          # Overwrite the class attrib...

[View in documentation](modeling_utils.py_docs.md)

### `can_record_outputs`

Occurrences: 2

Context: ...nd `input_values` for speech models).         - **can_record_outputs** (dict):     """      config_class = None     ba...

[View in documentation](modeling_utils.py_docs.md)

### `casting`

Occurrences: 3

Context: ...= None     # the _keep_in_fp32_modules will avoid casting to anything other than float32, except bfloat16  ...

[View in documentation](modeling_utils.py_docs.md)

### `causal_mask`

Occurrences: 9

Context: ...= torch.arange(seq_length, device=device)         causal_mask = seq_ids[None, None, :].repeat(batch_size, seq_l...

[View in documentation](modeling_utils.py_docs.md)

### `check_and_set_device_map`

Occurrences: 2

Context: ...    _get_device_map,     accelerate_dispatch,     check_and_set_device_map,     expand_device_map,     init_empty_weights, )...

[View in documentation](modeling_utils.py_docs.md)

### `check_torch_load_is_safe`

Occurrences: 2

Context: ...lConfig,     PushToHubMixin,     cached_file,     check_torch_load_is_safe,     copy_func,     download_url,     has_file,  ...

[View in documentation](modeling_utils.py_docs.md)

### `checkpoint`

Occurrences: 33

Context: ...distributions import constraints from torch.utils.checkpoint import checkpoint  from . import initialization a...

[View in documentation](modeling_utils.py_docs.md)

### `checkpoint_file`

Occurrences: 9

Context: ...["U64"] = torch.uint64   def load_state_dict(     checkpoint_file: Union[str, os.PathLike],     is_quantized: bool ...

[View in documentation](modeling_utils.py_docs.md)

### `checkpoint_files`

Occurrences: 21

Context: ...harded_metadata = None     if is_sharded:         checkpoint_files, sharded_metadata = get_checkpoint_shard_files(  ...

[View in documentation](modeling_utils.py_docs.md)

### `child_annotation`

Occurrences: 3

Context: ...    # defined in this particular subclass         child_annotation = cls.__dict__.get("__annotations__", {}).get("co...

[View in documentation](modeling_utils.py_docs.md)

### `child_attribute`

Occurrences: 3

Context: ...__annotations__", {}).get("config", None)         child_attribute = cls.__dict__.get("config_class", None)         ...

[View in documentation](modeling_utils.py_docs.md)

### `ckpt_file`

Occurrences: 4

Context: ...       merged_state_dict = {}                 for ckpt_file in checkpoint_files:                     merged_s...

[View in documentation](modeling_utils.py_docs.md)

### `class_config`

Occurrences: 2

Context: ...ute = cls.config_class          # priority (child class_config -> child annotation -> global class_config -> glo...

[View in documentation](modeling_utils.py_docs.md)

### `class_file`

Occurrences: 2

Context: ...ng yet another property flag.         """         class_file = sys.modules[cls.__module__].__file__         wi...

[View in documentation](modeling_utils.py_docs.md)

### `class_name`

Occurrences: 4

Context: ...             any(                 allowed_name in class_name.__name__.lower()                 for class_name i...

[View in documentation](modeling_utils.py_docs.md)

### `collections`

Occurrences: 5

Context: ...sions and # limitations under the License. import collections import copy import functools import gc import imp...

[View in documentation](modeling_utils.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ctmethod from collections import defaultdict from collections.abc import Callable, Sequence from contextlib import ...

[View in documentation](modeling_utils.py_docs.md)

### `commit_hash`

Occurrences: 15

Context: ...folder = download_kwargs.get("subfolder", "")     commit_hash = download_kwargs.get("commit_hash")     if trans...

[View in documentation](modeling_utils.py_docs.md)

### `commit_message`

Occurrences: 4

Context: ...ist_ok=True)          if push_to_hub:             commit_message = kwargs.pop("commit_message", None)             ...

[View in documentation](modeling_utils.py_docs.md)

### `compile_config`

Occurrences: 7

Context: ..._kernels = False      def get_compiled_call(self, compile_config: Optional[CompileConfig]) -> Callable:         ""...

[View in documentation](modeling_utils.py_docs.md)

### `compute_dtype`

Occurrences: 2

Context: ...rent messy implementation of HQQLinear, updating `compute_dtype`                     # followed by calling the `c...

[View in documentation](modeling_utils.py_docs.md)

### `config`

Occurrences: 187

Context: ...or(                 "The transformers file in the config seems to be incorrect: it is neither a safetensor...

[View in documentation](modeling_utils.py_docs.md)

### `config_class`

Occurrences: 11

Context: ...tes (overridden by derived classes):          - **config_class** ([`PreTrainedConfig`]) -- A subclass of [`PreTr...

[View in documentation](modeling_utils.py_docs.md)

### `config_dict_or_path`

Occurrences: 2

Context: ...             init_contexts = [deepspeed.zero.Init(config_dict_or_path=deepspeed_config()), set_zero3_state()]          ...

[View in documentation](modeling_utils.py_docs.md)

### `config_path`

Occurrences: 2

Context: ...isinstance(config, PreTrainedConfig):             config_path = config if config is not None else pretrained_mo...

[View in documentation](modeling_utils.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...point  from . import initialization as init from .configuration_utils import PreTrainedConfig from .conversion_mapping ...

[View in documentation](modeling_utils.py_docs.md)

### `constraints`

Occurrences: 2

Context: ...import Tensor, nn from torch.distributions import constraints from torch.utils.checkpoint import checkpoint  fr...

[View in documentation](modeling_utils.py_docs.md)

### `contextlib`

Occurrences: 1

Context: ...om collections.abc import Callable, Sequence from contextlib import contextmanager from enum import Enum from ...

[View in documentation](modeling_utils.py_docs.md)

### `contextmanager`

Occurrences: 4

Context: ... import Callable, Sequence from contextlib import contextmanager from enum import Enum from functools import parti...

[View in documentation](modeling_utils.py_docs.md)

### `conversion_mapping`

Occurrences: 1

Context: ...configuration_utils import PreTrainedConfig from .conversion_mapping import get_checkpoint_conversion_mapping from .co...

[View in documentation](modeling_utils.py_docs.md)

### `convert_and_load_state_dict_in_model`

Occurrences: 2

Context: ... from .core_model_loading import WeightConverter, convert_and_load_state_dict_in_model, revert_weight_conversion from .distributed impor...

[View in documentation](modeling_utils.py_docs.md)

### `copy`

Occurrences: 21

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](modeling_utils.py_docs.md)

### `copy_func`

Occurrences: 2

Context: ...   cached_file,     check_torch_load_is_safe,     copy_func,     download_url,     has_file,     is_accelerat...

[View in documentation](modeling_utils.py_docs.md)

### `core_model_loading`

Occurrences: 1

Context: ...ng import get_checkpoint_conversion_mapping from .core_model_loading import WeightConverter, convert_and_load_state_di...

[View in documentation](modeling_utils.py_docs.md)

### `covariance_matrix`

Occurrences: 1

Context: ...tivariateNormal(                 mean_embeddings, covariance_matrix=epsilon * covariance             )             ne...

[View in documentation](modeling_utils.py_docs.md)

### `create_and_tag_model_card`

Occurrences: 2

Context: ...utRecorder from .utils.hub import DownloadKwargs, create_and_tag_model_card, get_checkpoint_shard_files from .utils.import_ut...

[View in documentation](modeling_utils.py_docs.md)

### `create_compatible_mapping`

Occurrences: 1

Context: ...the kernels library                 kernel_config.create_compatible_mapping(self)                  # This is a context manage...

[View in documentation](modeling_utils.py_docs.md)

### `create_extended_attention_mask_for_decoder`

Occurrences: 3

Context: ...xtended_attention_mask      @staticmethod     def create_extended_attention_mask_for_decoder(input_shape, attention_mask, device=None):       ...

[View in documentation](modeling_utils.py_docs.md)

### `create_pr`

Occurrences: 4

Context: ...ave_directory.split(os.path.sep)[-1])             create_pr = kwargs.pop("create_pr", False)             repo...

[View in documentation](modeling_utils.py_docs.md)

### `cross_attentions`

Occurrences: 1

Context: ...dex=1, layer-name="self_attn"),                  "cross_attentions": OutputRecorder(LlamaAttention, index=1, layer_n...

[View in documentation](modeling_utils.py_docs.md)

### `cross_attn`

Occurrences: 1

Context: ...tputRecorder(LlamaAttention, index=1, layer_name="cross_attn")              }          ```         """        ...

[View in documentation](modeling_utils.py_docs.md)

### `cuda`

Occurrences: 26

Context: ...n("flash_attn"))                 if torch.version.cuda:                     if flash_attention_version <...

[View in documentation](modeling_utils.py_docs.md)

### `curr_dtype`

Occurrences: 6

Context: ...lif isinstance(dtype, dict):             for key, curr_dtype in dtype.items():                 if hasattr(conf...

[View in documentation](modeling_utils.py_docs.md)

### `current_device`

Occurrences: 1

Context: ...e.index is not None else torch_accelerator_module.current_device()             device_memory = torch_accelerator_m...

[View in documentation](modeling_utils.py_docs.md)

### `current_peft_config`

Occurrences: 2

Context: ...tive_adapter = active_adapter[0]                  current_peft_config = self.peft_config[active_adapter]               ...

[View in documentation](modeling_utils.py_docs.md)

### `custom_kernel`

Occurrences: 2

Context: ...    "org/model@main"                   "org/model:custom_kernel"                   "org/model@v1.2.3:custom_kerne...

[View in documentation](modeling_utils.py_docs.md)

### `custom_object_save`

Occurrences: 2

Context: ...stributedConfig from .dynamic_module_utils import custom_object_save from .generation import CompileConfig, Generation...

[View in documentation](modeling_utils.py_docs.md)

### `cycle`

Occurrences: 3

Context: ...tools import partial, wraps from itertools import cycle from threading import Thread from typing import A...

[View in documentation](modeling_utils.py_docs.md)

### `d_model`

Occurrences: 1

Context: ...y on the number of         tokens (valid if `12 * d_model << sequence_length`) as laid out in [this        ...

[View in documentation](modeling_utils.py_docs.md)

### `data_ptr`

Occurrences: 4

Context: ...or.nelement():         stop = tensor.view(-1)[-1].data_ptr() + tensor.element_size()     else:         stop ...

[View in documentation](modeling_utils.py_docs.md)

### `decode`

Occurrences: 2

Context: ...ack to raw audio     It is possible that they can decode in different ways given a different representatio...

[View in documentation](modeling_utils.py_docs.md)

### `deepspeed`

Occurrences: 28

Context: ...map,     init_empty_weights, ) from .integrations.deepspeed import _load_state_dict_into_zero3_model from .in...

[View in documentation](modeling_utils.py_docs.md)

### `deepspeed_config`

Occurrences: 3

Context: ...onfig from .integrations import PeftAdapterMixin, deepspeed_config, is_deepspeed_zero3_enabled, is_fsdp_enabled from...

[View in documentation](modeling_utils.py_docs.md)

### `default_config`

Occurrences: 2

Context: ...onfig = compile_config or CompileConfig()         default_config = getattr(self.generation_config, "compile_config...

[View in documentation](modeling_utils.py_docs.md)

### `default_device`

Occurrences: 4

Context: ...2.3 - use cpu otherwise to align the behavior     default_device = torch.get_default_device() if is_torch_greater_...

[View in documentation](modeling_utils.py_docs.md)

### `default_dtype`

Occurrences: 3

Context: ...   # set fp32 as the default dtype for BC         default_dtype = torch.get_default_dtype()         config.dtype ...

[View in documentation](modeling_utils.py_docs.md)

### `default_embedding`

Occurrences: 2

Context: ..._input_embed_layer", "embed_tokens")          if (default_embedding := getattr(self, name, None)) is not None:       ...

[View in documentation](modeling_utils.py_docs.md)

### `defaultdict`

Occurrences: 4

Context: ...abc import abstractmethod from collections import defaultdict from collections.abc import Callable, Sequence fr...

[View in documentation](modeling_utils.py_docs.md)

### `dequantize`

Occurrences: 4

Context: ...tr, str]]):         self._pp_plan = plan      def dequantize(self):         """         Potentially dequantize...

[View in documentation](modeling_utils.py_docs.md)

### `derived`

Occurrences: 5

Context: ...                       "will use dtype={dtype} as derived from model's weights"                     )      ...

[View in documentation](modeling_utils.py_docs.md)

### `device`

Occurrences: 121

Context: ...manager_or_global_device():     """     Test if a device context manager is currently in use, or if it is ...

[View in documentation](modeling_utils.py_docs.md)

### `device_count`

Occurrences: 1

Context: ...ersion.hip is not None             and torch.cuda.device_count() > 1             and version.parse(torch.__versi...

[View in documentation](modeling_utils.py_docs.md)

### `device_in_context`

Occurrences: 3

Context: ...in case `device_map` is not provided.     """     device_in_context = torch.tensor([]).device     # `get_default_devi...

[View in documentation](modeling_utils.py_docs.md)

### `device_map`

Occurrences: 52

Context: ...the correct device to load the model on, in case `device_map` is not provided.     """     device_in_context =...

[View in documentation](modeling_utils.py_docs.md)

### `device_memory`

Occurrences: 2

Context: ...h_accelerator_module.current_device()             device_memory = torch_accelerator_module.mem_get_info(index)[0]...

[View in documentation](modeling_utils.py_docs.md)

### `device_mesh`

Occurrences: 17

Context: ...provided would default to world size.             device_mesh (`torch.distributed.DeviceMesh`, *optional*):    ...

[View in documentation](modeling_utils.py_docs.md)

### `device_type`

Occurrences: 2

Context: ...atic Mixed-Precision via the `with torch.autocast(device_type='torch_device'):` decorator,"                 ' o...

[View in documentation](modeling_utils.py_docs.md)

### `disable_input_require_grads`

Occurrences: 2

Context: ..._forward_hook(make_inputs_require_grads)      def disable_input_require_grads(self):         """         Removes the `_require_...

[View in documentation](modeling_utils.py_docs.md)

### `discrete`

Occurrences: 4

Context: ...for any of them:         1. Encode raw audio into discrete audio codebooks (with x channels)         2. Deco...

[View in documentation](modeling_utils.py_docs.md)

### `disjoint_names`

Occurrences: 2

Context: ...iguration do NOT match.             shared_names, disjoint_names = _find_disjoint(shared_ptrs.values(), state_dict...

[View in documentation](modeling_utils.py_docs.md)

### `disjoint_tensors`

Occurrences: 3

Context: ...rs[-1].add(name)             last_stop = stop     disjoint_tensors = []     shared_tensors = []     for tensors in f...

[View in documentation](modeling_utils.py_docs.md)

### `disk_offload_folder`

Occurrences: 2

Context: ...a,             device_map=device_map,             disk_offload_folder=offload_folder,             dtype=dtype,         ...

[View in documentation](modeling_utils.py_docs.md)

### `disk_offload_index`

Occurrences: 2

Context: ..._sizes=ignore_mismatched_sizes,         )         disk_offload_index = None         return model, missing_keys, unexpe...

[View in documentation](modeling_utils.py_docs.md)

### `distribute_model`

Occurrences: 2

Context: ..._PARALLEL_STYLES,     _get_parameter_tp_plan,     distribute_model,     initialize_tensor_parallelism,     repack_we...

[View in documentation](modeling_utils.py_docs.md)

### `distributed_config`

Occurrences: 6

Context: ...ules         """         if hasattr(self.config, "distributed_config") and self.config.distributed_config.enable_exper...

[View in documentation](modeling_utils.py_docs.md)

### `down_proj`

Occurrences: 2

Context: ..., std=std)         if isinstance(getattr(module, "down_proj", None), nn.Parameter):             init.normal_(...

[View in documentation](modeling_utils.py_docs.md)

### `download_kwargs`

Occurrences: 14

Context: ...al[str],     use_safetensors: Optional[bool],     download_kwargs: DownloadKwargs,     user_agent: dict,     is_rem...

[View in documentation](modeling_utils.py_docs.md)

### `download_kwargs_with_commit`

Occurrences: 4

Context: ...        "subfolder": subfolder,         }         download_kwargs_with_commit = {**download_kwargs, "commit_hash": commit_hash}...

[View in documentation](modeling_utils.py_docs.md)

### `download_url`

Occurrences: 2

Context: ...     check_torch_load_is_safe,     copy_func,     download_url,     has_file,     is_accelerate_available,     i...

[View in documentation](modeling_utils.py_docs.md)

### `dtype`

Occurrences: 247

Context: ...   """     Decorator to restore the default torch dtype     at the end of the function. Serves     as a b...

[View in documentation](modeling_utils.py_docs.md)

### `dtype_orig`

Occurrences: 12

Context: ...able, but we won't rely on it till v5     """     dtype_orig = None     is_sharded = sharded_metadata is not N...

[View in documentation](modeling_utils.py_docs.md)

### `dtype_plan`

Occurrences: 5

Context: ...flag     _keep_in_fp32_modules_strict = None      dtype_plan: Optional[dict[str, torch.dtype]] = None      # a...

[View in documentation](modeling_utils.py_docs.md)

### `dtype_present_in_args`

Occurrences: 7

Context: ...dtype directly through `from_pretrained`.         dtype_present_in_args = "dtype" in kwargs          if not dtype_present...

[View in documentation](modeling_utils.py_docs.md)

### `dummy_inputs`

Occurrences: 1

Context: ...._can_record_outputs or {}      @property     def dummy_inputs(self) -> dict[str, torch.Tensor]:         """    ...

[View in documentation](modeling_utils.py_docs.md)

### `dummy_model`

Occurrences: 2

Context: ...       with torch.device("meta"):                 dummy_model = cls(config)             state_dict = load_gguf_...

[View in documentation](modeling_utils.py_docs.md)

### `dynamic_module_utils`

Occurrences: 1

Context: ... from .distributed import DistributedConfig from .dynamic_module_utils import custom_object_save from .generation import...

[View in documentation](modeling_utils.py_docs.md)

### `each`

Occurrences: 19

Context: ...`dict` with valid `dtype` "                 f"for each sub-config in composite configs, but received {dt...

[View in documentation](modeling_utils.py_docs.md)

### `eager_attention_forward`

Occurrences: 1

Context: ...\)", code):             return (                 "eager_attention_forward" in code                 and "ALL_ATTENTION_FUNCT...

[View in documentation](modeling_utils.py_docs.md)

### `eager_paged`

Occurrences: 1

Context: ...ad_state_dict_into_zero3_model from .integrations.eager_paged import eager_paged_attention_forward from .integr...

[View in documentation](modeling_utils.py_docs.md)

### `eager_paged_attention_forward`

Occurrences: 2

Context: ...zero3_model from .integrations.eager_paged import eager_paged_attention_forward from .integrations.flash_attention import flash_a...

[View in documentation](modeling_utils.py_docs.md)

### `element_size`

Occurrences: 6

Context: ...   stop = tensor.view(-1)[-1].data_ptr() + tensor.element_size()     else:         stop = tensor.data_ptr()     ...

[View in documentation](modeling_utils.py_docs.md)

### `embed_tokens`

Occurrences: 10

Context: ...should be set.     """      _input_embed_layer = "embed_tokens"  # default layer that holds input embeddings.   ...

[View in documentation](modeling_utils.py_docs.md)

### `embedding_param_names`

Occurrences: 2

Context: ...  """          if exclude_embeddings:             embedding_param_names = [                 f"{name}.weight" for name, mo...

[View in documentation](modeling_utils.py_docs.md)

### `empty_like`

Occurrences: 2

Context: ...named_parameters():                 value = torch.empty_like(param, dtype=dtype, device="cpu")                ...

[View in documentation](modeling_utils.py_docs.md)

### `enable_expert_parallel`

Occurrences: 1

Context: ...buted_config") and self.config.distributed_config.enable_expert_parallel:             return self._ep_plan         return ...

[View in documentation](modeling_utils.py_docs.md)

### `enable_flash_sdp`

Occurrences: 1

Context: ...s."             )             torch.backends.cuda.enable_flash_sdp(False)          return True      def _flex_attn_c...

[View in documentation](modeling_utils.py_docs.md)

### `enable_input_require_grads`

Occurrences: 2

Context: ...         del subconfig._attn_was_changed      def enable_input_require_grads(self):         """         Enables the gradients ...

[View in documentation](modeling_utils.py_docs.md)

### `encode`

Occurrences: 1

Context: .... see `DAC`.     """      @abstractmethod     def encode(self, input_values: torch.Tensor, *args, **kwargs...

[View in documentation](modeling_utils.py_docs.md)

### `encoder_attention_mask`

Occurrences: 6

Context: ..._dtype(self)      def invert_attention_mask(self, encoder_attention_mask: Tensor) -> Tensor:         """         Invert an...

[View in documentation](modeling_utils.py_docs.md)

### `encoder_extended_attention_mask`

Occurrences: 10

Context: ...if encoder_attention_mask.dim() == 3:             encoder_extended_attention_mask = encoder_attention_mask[:, None, :, :]         i...

[View in documentation](modeling_utils.py_docs.md)

### `enum`

Occurrences: 2

Context: ...quence from contextlib import contextmanager from enum import Enum from functools import partial, wraps ...

[View in documentation](modeling_utils.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...fig.pad_token_id)                 or (self.config.eos_token_id is not None and self.config.eos_token_id == self....

[View in documentation](modeling_utils.py_docs.md)

### `error_msgs`

Occurrences: 8

Context: ... unexpected_keys, mismatched_keys, offload_index, error_msgs = cls._load_pretrained_model(             model, ...

[View in documentation](modeling_utils.py_docs.md)

### `error_names`

Occurrences: 5

Context: ...ys = set(_get_tied_weight_keys(self))             error_names = []             to_delete_names = set()         ...

[View in documentation](modeling_utils.py_docs.md)

### `estimate_tokens`

Occurrences: 4

Context: ...umel())          return sum(total_numel)      def estimate_tokens(self, input_dict: dict[str, Union[torch.Tensor, A...

[View in documentation](modeling_utils.py_docs.md)

### `eval`

Occurrences: 3

Context: ...is set in evaluation mode by default using `model.eval()` (Dropout modules are deactivated). To train   ...

[View in documentation](modeling_utils.py_docs.md)

### `exclude_embeddings`

Occurrences: 7

Context: ...um_parameters(self, only_trainable: bool = False, exclude_embeddings: bool = False) -> int:         """         Get nu...

[View in documentation](modeling_utils.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...      return          os.makedirs(save_directory, exist_ok=True)          if push_to_hub:             commit...

[View in documentation](modeling_utils.py_docs.md)

### `existing`

Occurrences: 6

Context: ...         # Validate that the layer patterns match existing model structure. We check this by getting all par...

[View in documentation](modeling_utils.py_docs.md)

### `expand_device_map`

Occurrences: 2

Context: ...erate_dispatch,     check_and_set_device_map,     expand_device_map,     init_empty_weights, ) from .integrations.dee...

[View in documentation](modeling_utils.py_docs.md)

### `expanded_device_map`

Occurrences: 4

Context: ... is not None and not is_hqq_or_quark:             expanded_device_map = expand_device_map(device_map, expected_keys)   ...

[View in documentation](modeling_utils.py_docs.md)

### `expected_keys`

Occurrences: 3

Context: ...P hooks added, quantized layers replaces)         expected_keys = list(model.state_dict().keys())         if logg...

[View in documentation](modeling_utils.py_docs.md)

### `extended_attention_mask`

Occurrences: 10

Context: ...,                 axis=-1,             )          extended_attention_mask = causal_mask[:, None, :, :] * attention_mask[:, ...

[View in documentation](modeling_utils.py_docs.md)

### `extra_args`

Occurrences: 3

Context: ...lse:                 map_location = "cpu"         extra_args = {}         # mmap can only be used with files s...

[View in documentation](modeling_utils.py_docs.md)

### `extract_model_from_parallel`

Occurrences: 2

Context: ...module     from accelerate.utils import (         extract_model_from_parallel,     )     from accelerate.utils.modeling import ...

[View in documentation](modeling_utils.py_docs.md)

### `file_pointer`

Occurrences: 3

Context: ... to cpu to then write to disk                     file_pointer = safe_open(                         os.path.join...

[View in documentation](modeling_utils.py_docs.md)

### `file_type`

Occurrences: 1

Context: ...or and fix the device map          user_agent = {"file_type": "model", "framework": "pytorch", "from_auto_cla...

[View in documentation](modeling_utils.py_docs.md)

### `filename_no_suffix`

Occurrences: 2

Context: ...le, e.g. pytorch_model-00001-of-00005             filename_no_suffix = filename.replace(".bin", "").replace(".safetens...

[View in documentation](modeling_utils.py_docs.md)

### `filename_pattern`

Occurrences: 3

Context: ..._serialization else ADAPTER_WEIGHTS_NAME          filename_pattern = weights_name.replace(".bin", "{suffix}.bin").re...

[View in documentation](modeling_utils.py_docs.md)

### `filename_to_tensors`

Occurrences: 7

Context: ...             and filename not in state_dict_split.filename_to_tensors                 and is_main_process              ...

[View in documentation](modeling_utils.py_docs.md)

### `files_timestamps`

Occurrences: 2

Context: ... self._create_repo(repo_id, **kwargs)             files_timestamps = self._get_files_timestamps(save_directory)     ...

[View in documentation](modeling_utils.py_docs.md)

### `filtered_tensors`

Occurrences: 6

Context: ...Tensor]) -> tuple[list[set[str]], list[str]]:     filtered_tensors = []     for shared in tensors:         if len(sh...

[View in documentation](modeling_utils.py_docs.md)

### `find_spec`

Occurrences: 2

Context: ...       return True              if importlib.util.find_spec("flash_attn") is None:                 raise Impo...

[View in documentation](modeling_utils.py_docs.md)

### `find_tensor_attributes`

Occurrences: 4

Context: ...arallel compatibility in PyTorch 1.5          def find_tensor_attributes(module: nn.Module) -> list[tuple[str, Tensor]]:  ...

[View in documentation](modeling_utils.py_docs.md)

### `first_tuple`

Occurrences: 2

Context: ...rs(get_members_fn=find_tensor_attributes)         first_tuple = next(gen)         return first_tuple[1].device ...

[View in documentation](modeling_utils.py_docs.md)

### `flash_attention`

Occurrences: 1

Context: ... eager_paged_attention_forward from .integrations.flash_attention import flash_attention_forward from .integrations...

[View in documentation](modeling_utils.py_docs.md)

### `flash_attention_forward`

Occurrences: 3

Context: ...forward from .integrations.flash_attention import flash_attention_forward from .integrations.flash_paged import paged_atten...

[View in documentation](modeling_utils.py_docs.md)

### `flash_attention_version`

Occurrences: 5

Context: ...2 installed version compatibility                 flash_attention_version = version.parse(importlib.metadata.version("flash...

[View in documentation](modeling_utils.py_docs.md)

### `flash_attn`

Occurrences: 6

Context: ...rn True              if importlib.util.find_spec("flash_attn") is None:                 raise ImportError(f"{p...

[View in documentation](modeling_utils.py_docs.md)

### `flash_paged`

Occurrences: 1

Context: ...import flash_attention_forward from .integrations.flash_paged import paged_attention_forward from .integrations...

[View in documentation](modeling_utils.py_docs.md)

### `flex_attention`

Occurrences: 5

Context: ...import paged_attention_forward from .integrations.flex_attention import flex_attention_forward from .integrations....

[View in documentation](modeling_utils.py_docs.md)

### `flex_attention_forward`

Occurrences: 2

Context: ..._forward from .integrations.flex_attention import flex_attention_forward from .integrations.hub_kernels import is_kernel, ...

[View in documentation](modeling_utils.py_docs.md)

### `float`

Occurrences: 7

Context: ..._available():                 if t.dtype == torch.float:                     return torch.bfloat16       ...

[View in documentation](modeling_utils.py_docs.md)

### `floating_point_ops`

Occurrences: 1

Context: ...stimate_tokens"] = True         return 0      def floating_point_ops(         self, input_dict: dict[str, Union[torch....

[View in documentation](modeling_utils.py_docs.md)

### `force_download`

Occurrences: 14

Context: ... cache_dir = download_kwargs.get("cache_dir")     force_download = download_kwargs.get("force_download", False)   ...

[View in documentation](modeling_utils.py_docs.md)

### `force_import`

Occurrences: 1

Context: ...t_flash_attention(applicable_attn_implementation, force_import=True)         return applicable_attn_implementati...

[View in documentation](modeling_utils.py_docs.md)

### `from_auto_class`

Occurrences: 5

Context: ...line = kwargs.pop("_from_pipeline", None)         from_auto_class = kwargs.pop("_from_auto", False)         dtype =...

[View in documentation](modeling_utils.py_docs.md)

### `from_flax`

Occurrences: 1

Context: ...", "_fast_init", "low_cpu_mem_usage", "from_tf", "from_flax", "offload_state_dict"]:             _ = kwargs.p...

[View in documentation](modeling_utils.py_docs.md)

### `from_model_config`

Occurrences: 1

Context: ...        self.generation_config = GenerationConfig.from_model_config(config) if self.can_generate() else None         ...

[View in documentation](modeling_utils.py_docs.md)

### `from_pipeline`

Occurrences: 5

Context: ... kwargs.pop("output_loading_info", False)         from_pipeline = kwargs.pop("_from_pipeline", None)         from...

[View in documentation](modeling_utils.py_docs.md)

### `from_pretrained`

Occurrences: 21

Context: ...             f"`model = {self.__class__.__name__}.from_pretrained(PRETRAINED_MODEL_NAME)`"             )         se...

[View in documentation](modeling_utils.py_docs.md)

### `from_seq_length`

Occurrences: 1

Context: ... a self-attention mask of dimensions [batch_size, from_seq_length, to_seq_length]         # ourselves in which case...

[View in documentation](modeling_utils.py_docs.md)

### `from_tf`

Occurrences: 1

Context: ...in ["mirror", "_fast_init", "low_cpu_mem_usage", "from_tf", "from_flax", "offload_state_dict"]:            ...

[View in documentation](modeling_utils.py_docs.md)

### `full_annotation`

Occurrences: 3

Context: ...class (this subclass or any parent class)         full_annotation = get_type_hints(cls).get("config", None)        ...

[View in documentation](modeling_utils.py_docs.md)

### `full_attribute`

Occurrences: 3

Context: ...= get_type_hints(cls).get("config", None)         full_attribute = cls.config_class          # priority (child cla...

[View in documentation](modeling_utils.py_docs.md)

### `full_filename`

Occurrences: 3

Context: ...lename in os.listdir(save_directory):             full_filename = os.path.join(save_directory, filename)         ...

[View in documentation](modeling_utils.py_docs.md)

### `full_tensor`

Occurrences: 5

Context: ...state_dict[tensor], DTensor):                     full_tensor = state_dict[tensor].full_tensor()               ...

[View in documentation](modeling_utils.py_docs.md)

### `functools`

Occurrences: 3

Context: ...he License. import collections import copy import functools import gc import importlib.metadata import inspec...

[View in documentation](modeling_utils.py_docs.md)

### `gate_up_proj`

Occurrences: 2

Context: ...dule.bias)         if isinstance(getattr(module, "gate_up_proj", None), nn.Parameter):             init.normal_(...

[View in documentation](modeling_utils.py_docs.md)

### `gen_tuple`

Occurrences: 4

Context: ..._tensor_attributes)     last_tuple = None     for gen_tuple in gen:         last_tuple = gen_tuple         if...

[View in documentation](modeling_utils.py_docs.md)

### `generation_config`

Occurrences: 8

Context: ...th         self.warnings_issued = {}         self.generation_config = GenerationConfig.from_model_config(config) if s...

[View in documentation](modeling_utils.py_docs.md)

### `generic_name`

Occurrences: 2

Context: ...        if tp_plan_regex is not None:             generic_name = re.sub(r"\.\d+\.", ".*.", param_name)          ...

[View in documentation](modeling_utils.py_docs.md)

### `get_accelerator_warm_up_factor`

Occurrences: 1

Context: ...tor = 2 if hf_quantizer is None else hf_quantizer.get_accelerator_warm_up_factor()      # Remove disk, cpu and meta devices, and c...

[View in documentation](modeling_utils.py_docs.md)

### `get_adapter_state_dict`

Occurrences: 1

Context: ...     )                 state_dict = model_to_save.get_adapter_state_dict(state_dict=state_dict)                  if save_p...

[View in documentation](modeling_utils.py_docs.md)

### `get_buffer`

Occurrences: 2

Context: ...ror. This combines         `get_parameter()` and `get_buffer()` in a single handy function. If the target is a...

[View in documentation](modeling_utils.py_docs.md)

### `get_checkpoint_conversion_mapping`

Occurrences: 3

Context: ... PreTrainedConfig from .conversion_mapping import get_checkpoint_conversion_mapping from .core_model_loading import WeightConverter, ...

[View in documentation](modeling_utils.py_docs.md)

### `get_checkpoint_shard_files`

Occurrences: 2

Context: ...import DownloadKwargs, create_and_tag_model_card, get_checkpoint_shard_files from .utils.import_utils import (     ENV_VARS_TR...

[View in documentation](modeling_utils.py_docs.md)

### `get_compiled_call`

Occurrences: 1

Context: ... )             self._use_kernels = False      def get_compiled_call(self, compile_config: Optional[CompileConfig]) ->...

[View in documentation](modeling_utils.py_docs.md)

### `get_correct_attn_implementation`

Occurrences: 3

Context: ...            applicable_attn_implementation = self.get_correct_attn_implementation(                 applicable_attn_implementation, ...

[View in documentation](modeling_utils.py_docs.md)

### `get_decoder`

Occurrences: 5

Context: ...       self._require_grads_hook.remove()      def get_decoder(self):         """         Best-effort lookup of ...

[View in documentation](modeling_utils.py_docs.md)

### `get_default_device`

Occurrences: 2

Context: ...evice_in_context = torch.tensor([]).device     # `get_default_device` was only introduced in torch>=2.3 - use cpu othe...

[View in documentation](modeling_utils.py_docs.md)

### `get_default_dtype`

Occurrences: 3

Context: ...apper(*args, **kwargs):         old_dtype = torch.get_default_dtype()         try:             return func(*args, **k...

[View in documentation](modeling_utils.py_docs.md)

### `get_device_capability`

Occurrences: 2

Context: ...vailable():                 major, _ = torch.cuda.get_device_capability()                 if major < 9:                  ...

[View in documentation](modeling_utils.py_docs.md)

### `get_dtype`

Occurrences: 1

Context: ...get_slice(k)                     k_dtype = _slice.get_dtype()                     if k_dtype in str_to_torch_...

[View in documentation](modeling_utils.py_docs.md)

### `get_extended_attention_mask`

Occurrences: 1

Context: ...]         return extended_attention_mask      def get_extended_attention_mask(         self,         attention_mask: Tensor,   ...

[View in documentation](modeling_utils.py_docs.md)

### `get_extra_state`

Occurrences: 4

Context: ...state"             and getattr(module.__class__, "get_extra_state", torch.nn.Module.get_extra_state)             is...

[View in documentation](modeling_utils.py_docs.md)

### `get_hf_quantizer`

Occurrences: 2

Context: ...s import HfQuantizer from .quantizers.auto import get_hf_quantizer from .quantizers.quantizers_utils import get_modu...

[View in documentation](modeling_utils.py_docs.md)

### `get_init_context`

Occurrences: 2

Context: ...rn super().float(*args)      @classmethod     def get_init_context(cls, is_quantized: bool, _is_ds_init_called: bool...

[View in documentation](modeling_utils.py_docs.md)

### `get_input_embeddings`

Occurrences: 7

Context: ...fault layer that holds input embeddings.      def get_input_embeddings(self) -> nn.Module:         """         Returns t...

[View in documentation](modeling_utils.py_docs.md)

### `get_input_embs`

Occurrences: 1

Context: ...re, so we return None.             # Legit use of get_input_embs?             self.get_input_embeddings()         ...

[View in documentation](modeling_utils.py_docs.md)

### `get_local_rank`

Occurrences: 1

Context: ...       False,                         device_mesh.get_local_rank(),                         device_mesh,          ...

[View in documentation](modeling_utils.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...SAGEMAKER_MP_POST_1_10 = False   logger = logging.get_logger(__name__)  XLA_USE_BF16 = os.environ.get("XLA_USE...

[View in documentation](modeling_utils.py_docs.md)

### `get_members_fn`

Occurrences: 2

Context: ...rn tuples          gen = parameter._named_members(get_members_fn=find_tensor_attributes)         first_tuple = nex...

[View in documentation](modeling_utils.py_docs.md)

### `get_memory_footprint`

Occurrences: 1

Context: ...urn super().push_to_hub(*args, **kwargs)      def get_memory_footprint(self, return_buffers=True):         r"""         ...

[View in documentation](modeling_utils.py_docs.md)

### `get_module_from_name`

Occurrences: 3

Context: ...uantizer from .quantizers.quantizers_utils import get_module_from_name from .safetensors_conversion import auto_conversi...

[View in documentation](modeling_utils.py_docs.md)

### `get_output_embeddings`

Occurrences: 3

Context: ...override in the subclass."             )      def get_output_embeddings(self):         if not hasattr(self, "lm_head"):  ...

[View in documentation](modeling_utils.py_docs.md)

### `get_param_name`

Occurrences: 1

Context: ...s not None:             param_name = hf_quantizer.get_param_name(param_name)          try:             param = mod...

[View in documentation](modeling_utils.py_docs.md)

### `get_parameter`

Occurrences: 4

Context: ... longer shared)                     tensor = self.get_parameter(name)                     ptrs[id(tensor)].append...

[View in documentation](modeling_utils.py_docs.md)

### `get_parameter_device`

Occurrences: 2

Context: ...   return None     return device_in_context   def get_parameter_device(parameter: Union[nn.Module, "ModuleUtilsMixin"]):...

[View in documentation](modeling_utils.py_docs.md)

### `get_parameter_dtype`

Occurrences: 3

Context: ...t(gen)         return first_tuple[1].device   def get_parameter_dtype(parameter: Union[nn.Module, "ModuleUtilsMixin"]):...

[View in documentation](modeling_utils.py_docs.md)

### `get_parameter_or_buffer`

Occurrences: 2

Context: ...ept AttributeError:                 pass      def get_parameter_or_buffer(self, target: str):         """         Return th...

[View in documentation](modeling_utils.py_docs.md)

### `get_position_embeddings`

Occurrences: 2

Context: ...elf.__class__.__module__}.py`"         )      def get_position_embeddings(self) -> Union[nn.Embedding, tuple[nn.Embedding]]...

[View in documentation](modeling_utils.py_docs.md)

### `get_rank`

Occurrences: 1

Context: ...lized()                     and torch.distributed.get_rank() > 0                 )                 or (is_fs...

[View in documentation](modeling_utils.py_docs.md)

### `get_shape`

Occurrences: 1

Context: ...          state_dict[k] = torch.empty(size=_slice.get_shape(), dtype=dtype, device="meta")                 el...

[View in documentation](modeling_utils.py_docs.md)

### `get_slice`

Occurrences: 2

Context: ...ocation == "meta":                     _slice = f.get_slice(k)                     k_dtype = _slice.get_dtype...

[View in documentation](modeling_utils.py_docs.md)

### `get_state_dict_and_metadata`

Occurrences: 1

Context: ...:             state_dict, metadata = hf_quantizer.get_state_dict_and_metadata(self, safe_serialization)         metadata["forma...

[View in documentation](modeling_utils.py_docs.md)

### `get_state_dict_dtype`

Occurrences: 3

Context: ...       return t.dtype     return last_dtype   def get_state_dict_dtype(state_dict):     """     Returns the first found ...

[View in documentation](modeling_utils.py_docs.md)

### `get_state_dict_from_offload`

Occurrences: 3

Context: ...,     )     from accelerate.utils.modeling import get_state_dict_from_offload   _torch_distributed_available = torch.distribute...

[View in documentation](modeling_utils.py_docs.md)

### `get_submodule`

Occurrences: 1

Context: ...lit(".", 1)                         parent = self.get_submodule(parent_path)                     else:           ...

[View in documentation](modeling_utils.py_docs.md)

### `get_tensor`

Occurrences: 1

Context: ...      else:                     state_dict[k] = f.get_tensor(k)             return state_dict      # Fallback ...

[View in documentation](modeling_utils.py_docs.md)

### `get_text_config`

Occurrences: 3

Context: ...the library             std = getattr(self.config.get_text_config(), "initializer_range", 0.02)          if isinsta...

[View in documentation](modeling_utils.py_docs.md)

### `get_torch_context_manager_or_global_device`

Occurrences: 1

Context: ...fault_dtype(old_dtype)      return _wrapper   def get_torch_context_manager_or_global_device():     """     Test if a device context manager i...

[View in documentation](modeling_utils.py_docs.md)

### `get_type_hints`

Occurrences: 2

Context: ...from typing import Any, Optional, TypeVar, Union, get_type_hints from zipfile import is_zipfile  import torch from...

[View in documentation](modeling_utils.py_docs.md)

### `get_world_size`

Occurrences: 1

Context: ...           param_byte_count //= torch.distributed.get_world_size() if tp_plan_regex.search(generic_name) else 1   ...

[View in documentation](modeling_utils.py_docs.md)

### `gguf_file`

Occurrences: 19

Context: ...r, os.PathLike]],     variant: Optional[str],     gguf_file: Optional[str],     use_safetensors: Optional[boo...

[View in documentation](modeling_utils.py_docs.md)

### `gradient_checkpointing`

Occurrences: 9

Context: ..._gradient_checkpointing and getattr(self.config, "gradient_checkpointing", False):             self.gradient_checkpointing...

[View in documentation](modeling_utils.py_docs.md)

### `gradient_checkpointing_disable`

Occurrences: 1

Context: ... that uses checkpointing."             )      def gradient_checkpointing_disable(self):         """         Deactivates gradient c...

[View in documentation](modeling_utils.py_docs.md)

### `gradient_checkpointing_enable`

Occurrences: 2

Context: ...gradient_checkpointing", False):             self.gradient_checkpointing_enable()             # Remove the attribute now that is ...

[View in documentation](modeling_utils.py_docs.md)

### `gradient_checkpointing_func`

Occurrences: 6

Context: ...ointing_kwargs = {"use_reentrant": True}          gradient_checkpointing_func = functools.partial(checkpoint, **gradient_checkp...

[View in documentation](modeling_utils.py_docs.md)

### `gradient_checkpointing_kwargs`

Occurrences: 7

Context: ...ts()      def gradient_checkpointing_enable(self, gradient_checkpointing_kwargs=None):         """         Activates gradient che...

[View in documentation](modeling_utils.py_docs.md)

### `guard_torch_init_functions`

Occurrences: 1

Context: ...nitialized = True      @torch.no_grad()     @init.guard_torch_init_functions()     def initialize_weights(self):         """  ...

[View in documentation](modeling_utils.py_docs.md)

### `half`

Occurrences: 5

Context: ...need to multiply the number of parameters by 2 as half of the parameters are                 # used for ...

[View in documentation](modeling_utils.py_docs.md)

### `has_file`

Occurrences: 3

Context: ...oad_is_safe,     copy_func,     download_url,     has_file,     is_accelerate_available,     is_bitsandbytes...

[View in documentation](modeling_utils.py_docs.md)

### `has_file_kwargs`

Occurrences: 5

Context: ...lse SAFE_WEIGHTS_NAME                             has_file_kwargs = {                                 "revision": r...

[View in documentation](modeling_utils.py_docs.md)

### `has_inv_freq_buffers`

Occurrences: 2

Context: ... add it manually to the existing patterns         has_inv_freq_buffers = any(buffer.endswith("rotary_emb.inv_freq") for ...

[View in documentation](modeling_utils.py_docs.md)

### `has_new_lm_head_bias`

Occurrences: 9

Context: ...ed else (new_num_tokens, old_lm_head_dim)         has_new_lm_head_bias = old_lm_head.bias is not None          # When us...

[View in documentation](modeling_utils.py_docs.md)

### `having`

Occurrences: 4

Context: ...    "You seem to have cloned a repository without having git-lfs installed. Please install "              ...

[View in documentation](modeling_utils.py_docs.md)

### `hf_device_map`

Occurrences: 4

Context: ...p             if (                 hasattr(self, "hf_device_map")                 and len(set(self.hf_device_map....

[View in documentation](modeling_utils.py_docs.md)

### `hf_quantizer`

Occurrences: 48

Context: ...pport         dequantization.         """         hf_quantizer = getattr(self, "hf_quantizer", None)          if...

[View in documentation](modeling_utils.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...          Maps output names (e.g., "attentions", "hidden_states")          to either:              - A module cla...

[View in documentation](modeling_utils.py_docs.md)

### `hqq.core.quantize`

Occurrences: 2

Context: ...None) == QuantizationMethod.HQQ:             from hqq.core.quantize import HQQLinear              # Since HQQLinear s...

[View in documentation](modeling_utils.py_docs.md)

### `hub_kernels`

Occurrences: 3

Context: ... import flex_attention_forward from .integrations.hub_kernels import is_kernel, load_and_register_attn_kernel f...

[View in documentation](modeling_utils.py_docs.md)

### `huggingface.co`

Occurrences: 14

Context: ...g to load it"                     " from 'https://huggingface.co/models', make sure you don't have a local directo...

[View in documentation](modeling_utils.py_docs.md)

### `huggingface_hub`

Occurrences: 2

Context: ...from zipfile import is_zipfile  import torch from huggingface_hub import split_torch_state_dict_into_shards from pa...

[View in documentation](modeling_utils.py_docs.md)

### `id_tensor_storage`

Occurrences: 2

Context: ...import_flash_attention from .pytorch_utils import id_tensor_storage from .quantizers import HfQuantizer from .quantiz...

[View in documentation](modeling_utils.py_docs.md)

### `identical_names`

Occurrences: 2

Context: ... show a proper warning.             shared_names, identical_names = _find_identical(shared_names, state_dict)      ...

[View in documentation](modeling_utils.py_docs.md)

### `ignore_errors_during_conversion`

Occurrences: 1

Context: ...h,),                                     kwargs={"ignore_errors_during_conversion": True, **cached_file_kwargs},                   ...

[View in documentation](modeling_utils.py_docs.md)

### `ignore_key`

Occurrences: 3

Context: ...ys_to_ignore_on_save is not None:             for ignore_key in self._keys_to_ignore_on_save:                 ...

[View in documentation](modeling_utils.py_docs.md)

### `ignore_metadata_errors`

Occurrences: 4

Context: ...ubMixin.push_to_hub`] method.         """         ignore_metadata_errors = kwargs.pop("ignore_metadata_errors", False)    ...

[View in documentation](modeling_utils.py_docs.md)

### `ignore_mismatched_sizes`

Occurrences: 7

Context: ...Optional[Union[str, os.PathLike]] = None,         ignore_mismatched_sizes: bool = False,         force_download: bool = Fal...

[View in documentation](modeling_utils.py_docs.md)

### `ignore_missing_regex`

Occurrences: 4

Context: ...d or []) + additional_unexpected_patterns         ignore_missing_regex, ignore_unexpected_regex = None, None         if ...

[View in documentation](modeling_utils.py_docs.md)

### `ignore_unexpected_regex`

Occurrences: 4

Context: ...unexpected_patterns         ignore_missing_regex, ignore_unexpected_regex = None, None         if len(missing_patterns) > 0...

[View in documentation](modeling_utils.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...odel_card, get_checkpoint_shard_files from .utils.import_utils import (     ENV_VARS_TRUE_VALUES,     is_hugging...

[View in documentation](modeling_utils.py_docs.md)

### `importlib.metadata`

Occurrences: 2

Context: ...ons import copy import functools import gc import importlib.metadata import inspect import json import os import re im...

[View in documentation](modeling_utils.py_docs.md)

### `inherits`

Occurrences: 5

Context: ...ith `.generate()`.         """         # Directly inherits `GenerationMixin` -> can generate         if "Gen...

[View in documentation](modeling_utils.py_docs.md)

### `init_contexts`

Occurrences: 7

Context: ...U first             import deepspeed              init_contexts = [deepspeed.zero.Init(config_dict_or_path=deepsp...

[View in documentation](modeling_utils.py_docs.md)

### `init_empty_weights`

Occurrences: 3

Context: ...ck_and_set_device_map,     expand_device_map,     init_empty_weights, ) from .integrations.deepspeed import _load_stat...

[View in documentation](modeling_utils.py_docs.md)

### `init_func`

Occurrences: 3

Context: ...e original initialization functions     for name, init_func in TORCH_INIT_FUNCTIONS.items():         setattr(...

[View in documentation](modeling_utils.py_docs.md)

### `init_std`

Occurrences: 2

Context: ..._range or 0.02         elif hasattr(self.config, "init_std"):             std = self.config.init_std        ...

[View in documentation](modeling_utils.py_docs.md)

### `init_weights`

Occurrences: 3

Context: ...tialize the weights and tie the keys         self.init_weights()         self._backward_compatibility_gradient_c...

[View in documentation](modeling_utils.py_docs.md)

### `initialization`

Occurrences: 14

Context: ...utils.checkpoint import checkpoint  from . import initialization as init from .configuration_utils import PreTrain...

[View in documentation](modeling_utils.py_docs.md)

### `initialize_tensor_parallelism`

Occurrences: 2

Context: ..._get_parameter_tp_plan,     distribute_model,     initialize_tensor_parallelism,     repack_weights,     replace_state_dict_local...

[View in documentation](modeling_utils.py_docs.md)

### `initialize_weights`

Occurrences: 4

Context: ...()     @init.guard_torch_init_functions()     def initialize_weights(self):         """         This is equivalent to ...

[View in documentation](modeling_utils.py_docs.md)

### `initializer_factor`

Occurrences: 2

Context: ...onfig.init_std         elif hasattr(self.config, "initializer_factor"):             std = self.config.initializer_fact...

[View in documentation](modeling_utils.py_docs.md)

### `initializer_range`

Occurrences: 8

Context: ...tly.         """         if hasattr(self.config, "initializer_range"):             std = self.config.initializer_rang...

[View in documentation](modeling_utils.py_docs.md)

### `input_dict`

Occurrences: 5

Context: ...n sum(total_numel)      def estimate_tokens(self, input_dict: dict[str, Union[torch.Tensor, Any]]) -> int:    ...

[View in documentation](modeling_utils.py_docs.md)

### `input_embeddings`

Occurrences: 3

Context: ... )      def _adjust_bias(self, output_embeddings, input_embeddings):         if getattr(output_embeddings, "bias", N...

[View in documentation](modeling_utils.py_docs.md)

### `input_ids`

Occurrences: 9

Context: ...ise ValueError(                 f"Wrong shape for input_ids (shape {input_shape}) or attention_mask (shape {a...

[View in documentation](modeling_utils.py_docs.md)

### `input_layer_embed`

Occurrences: 1

Context: ...s and setters for embeddings.     Introduces the `input_layer_embed` attribute, which indicates     where the input e...

[View in documentation](modeling_utils.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...alues are: text, image, video, audio and time     input_modalities: Union[str, list[str]] = "text"  # most models ar...

[View in documentation](modeling_utils.py_docs.md)

### `input_shape`

Occurrences: 6

Context: ...   def create_extended_attention_mask_for_decoder(input_shape, attention_mask, device=None):         if device ...

[View in documentation](modeling_utils.py_docs.md)

### `input_values`

Occurrences: 2

Context: ...    models, `pixel_values` for vision models and `input_values` for speech models).         - **can_record_outpu...

[View in documentation](modeling_utils.py_docs.md)

### `inside`

Occurrences: 11

Context: ...te_code: bool,  # Because we can't determine this inside this function, we need it to be passed in     tra...

[View in documentation](modeling_utils.py_docs.md)

### `inspect`

Occurrences: 3

Context: ...ctools import gc import importlib.metadata import inspect import json import os import re import sys import...

[View in documentation](modeling_utils.py_docs.md)

### `install_message`

Occurrences: 6

Context: ... be used due to the following error:"             install_message = "Please refer to the documentation of https://h...

[View in documentation](modeling_utils.py_docs.md)

### `inv_freq`

Occurrences: 3

Context: ...   # Old checkpoints may have keys for rotary_emb.inv_freq forach layer, however we moved this buffer to the...

[View in documentation](modeling_utils.py_docs.md)

### `invert_attention_mask`

Occurrences: 1

Context: ...        return get_parameter_dtype(self)      def invert_attention_mask(self, encoder_attention_mask: Tensor) -> Tensor: ...

[View in documentation](modeling_utils.py_docs.md)

### `is_accelerate_available`

Occurrences: 4

Context: ...   copy_func,     download_url,     has_file,     is_accelerate_available,     is_bitsandbytes_available,     is_flash_attn...

[View in documentation](modeling_utils.py_docs.md)

### `is_accelerator_device`

Occurrences: 2

Context: ...ule)         else:             return model   def is_accelerator_device(device: Union[str, int, torch.device]) -> bool:  ...

[View in documentation](modeling_utils.py_docs.md)

### `is_available`

Occurrences: 6

Context: ... _torch_distributed_available = torch.distributed.is_available() _is_dtensor_available = _torch_distributed_avai...

[View in documentation](modeling_utils.py_docs.md)

### `is_backend_compatible`

Occurrences: 1

Context: ...urn self._compiled_call      @classmethod     def is_backend_compatible(cls):         return cls._supports_attention_back...

[View in documentation](modeling_utils.py_docs.md)

### `is_bitsandbytes_available`

Occurrences: 2

Context: ...l,     has_file,     is_accelerate_available,     is_bitsandbytes_available,     is_flash_attn_2_available,     is_flash_attn...

[View in documentation](modeling_utils.py_docs.md)

### `is_covariance_psd`

Occurrences: 2

Context: ...positive definite.         epsilon = 1e-9         is_covariance_psd = constraints.positive_definite.check(epsilon * c...

[View in documentation](modeling_utils.py_docs.md)

### `is_decoder`

Occurrences: 2

Context: ...if not (attention_mask.dim() == 2 and self.config.is_decoder):             # show warning only if it won't be ...

[View in documentation](modeling_utils.py_docs.md)

### `is_floating_point`

Occurrences: 5

Context: ...ters():         last_dtype = t.dtype         if t.is_floating_point():             # Adding fix for https://github.co...

[View in documentation](modeling_utils.py_docs.md)

### `is_fsdp_enabled`

Occurrences: 3

Context: ...in, deepspeed_config, is_deepspeed_zero3_enabled, is_fsdp_enabled from .integrations.accelerate import (     _get_d...

[View in documentation](modeling_utils.py_docs.md)

### `is_gradient_checkpointing`

Occurrences: 1

Context: ...able_input_require_grads()      @property     def is_gradient_checkpointing(self) -> bool:         """         Whether gradie...

[View in documentation](modeling_utils.py_docs.md)

### `is_gradient_checkpointing_set`

Occurrences: 4

Context: ...eckpointing_func: Callable = checkpoint):         is_gradient_checkpointing_set = False          # Apply it on the top-level modu...

[View in documentation](modeling_utils.py_docs.md)

### `is_hf_initialized`

Occurrences: 1

Context: ...).          Params that are not missing have the `is_hf_initialized` flag.         """         # This will only initi...

[View in documentation](modeling_utils.py_docs.md)

### `is_hqq_or_quark`

Occurrences: 2

Context: ...  is_quantized = hf_quantizer is not None         is_hqq_or_quark = is_quantized and hf_quantizer.quantization_conf...

[View in documentation](modeling_utils.py_docs.md)

### `is_huggingface_hub_greater_or_equal`

Occurrences: 2

Context: ...port_utils import (     ENV_VARS_TRUE_VALUES,     is_huggingface_hub_greater_or_equal,     is_sagemaker_mp_enabled,     is_tracing, ) f...

[View in documentation](modeling_utils.py_docs.md)

### `is_init_check`

Occurrences: 20

Context: ...on(             self.config._attn_implementation, is_init_check=True         )          # for initialization of t...

[View in documentation](modeling_utils.py_docs.md)

### `is_initialized`

Occurrences: 3

Context: ...uted.is_available()         and torch.distributed.is_initialized()         and int(os.environ.get("LOCAL_RANK", "-...

[View in documentation](modeling_utils.py_docs.md)

### `is_kernel`

Occurrences: 2

Context: ...ion_forward from .integrations.hub_kernels import is_kernel, load_and_register_attn_kernel from .integrations...

[View in documentation](modeling_utils.py_docs.md)

### `is_kernels_available`

Occurrences: 4

Context: ...n_2_available,     is_flash_attn_3_available,     is_kernels_available,     is_offline_mode,     is_remote_url,     is_t...

[View in documentation](modeling_utils.py_docs.md)

### `is_local`

Occurrences: 4

Context: ...path = str(pretrained_model_name_or_path)         is_local = os.path.isdir(pretrained_model_name_or_path)   ...

[View in documentation](modeling_utils.py_docs.md)

### `is_local_dist_rank_0`

Occurrences: 3

Context: ...uantized = False _is_ds_init_called = False   def is_local_dist_rank_0():     return (         torch.distributed.is_avai...

[View in documentation](modeling_utils.py_docs.md)

### `is_main_process`

Occurrences: 7

Context: ... save_directory: Union[str, os.PathLike],         is_main_process: bool = True,         state_dict: Optional[dict] ...

[View in documentation](modeling_utils.py_docs.md)

### `is_offline_mode`

Occurrences: 4

Context: ...h_attn_3_available,     is_kernels_available,     is_offline_mode,     is_remote_url,     is_torch_flex_attn_availa...

[View in documentation](modeling_utils.py_docs.md)

### `is_quantized`

Occurrences: 33

Context: ...    checkpoint_file: Union[str, os.PathLike],     is_quantized: bool = False,     map_location: Optional[Union[s...

[View in documentation](modeling_utils.py_docs.md)

### `is_remote_code`

Occurrences: 3

Context: ...kwargs: DownloadKwargs,     user_agent: dict,     is_remote_code: bool,  # Because we can't determine this inside ...

[View in documentation](modeling_utils.py_docs.md)

### `is_remote_url`

Occurrences: 2

Context: ...   is_kernels_available,     is_offline_mode,     is_remote_url,     is_torch_flex_attn_available,     is_torch_g...

[View in documentation](modeling_utils.py_docs.md)

### `is_sagemaker_mp_enabled`

Occurrences: 2

Context: ...UES,     is_huggingface_hub_greater_or_equal,     is_sagemaker_mp_enabled,     is_tracing, ) from .utils.loading_report imp...

[View in documentation](modeling_utils.py_docs.md)

### `is_serializable`

Occurrences: 1

Context: ...ntizer, HfQuantizer)             and hf_quantizer.is_serializable(safe_serialization=safe_serialization)         ) ...

[View in documentation](modeling_utils.py_docs.md)

### `is_sharded`

Occurrences: 13

Context: ...ansformers_explicit_filename}"             )      is_sharded = False      if pretrained_model_name_or_path is ...

[View in documentation](modeling_utils.py_docs.md)

### `is_tensor`

Occurrences: 2

Context: ..., v) for k, v in module.__dict__.items() if torch.is_tensor(v)]             return tuples          gen = para...

[View in documentation](modeling_utils.py_docs.md)

### `is_torch_flex_attn_available`

Occurrences: 2

Context: ...able,     is_offline_mode,     is_remote_url,     is_torch_flex_attn_available,     is_torch_greater_or_equal,     is_torch_mlu_...

[View in documentation](modeling_utils.py_docs.md)

### `is_torch_greater_or_equal`

Occurrences: 4

Context: ...remote_url,     is_torch_flex_attn_available,     is_torch_greater_or_equal,     is_torch_mlu_available,     is_torch_npu_ava...

[View in documentation](modeling_utils.py_docs.md)

### `is_torch_mlu_available`

Occurrences: 2

Context: ...ttn_available,     is_torch_greater_or_equal,     is_torch_mlu_available,     is_torch_npu_available,     is_torch_xla_ava...

[View in documentation](modeling_utils.py_docs.md)

### `is_torch_npu_available`

Occurrences: 3

Context: ...greater_or_equal,     is_torch_mlu_available,     is_torch_npu_available,     is_torch_xla_available,     logging, ) from ...

[View in documentation](modeling_utils.py_docs.md)

### `is_torch_xla_available`

Occurrences: 4

Context: ...ch_mlu_available,     is_torch_npu_available,     is_torch_xla_available,     logging, ) from .utils.generic import _CAN_R...

[View in documentation](modeling_utils.py_docs.md)

### `is_tracing`

Occurrences: 2

Context: ...reater_or_equal,     is_sagemaker_mp_enabled,     is_tracing, ) from .utils.loading_report import log_state_di...

[View in documentation](modeling_utils.py_docs.md)

### `is_zipfile`

Occurrences: 2

Context: ...ypeVar, Union, get_type_hints from zipfile import is_zipfile  import torch from huggingface_hub import split_t...

[View in documentation](modeling_utils.py_docs.md)

### `itertools`

Occurrences: 1

Context: ...rt Enum from functools import partial, wraps from itertools import cycle from threading import Thread from ty...

[View in documentation](modeling_utils.py_docs.md)

### `json`

Occurrences: 9

Context: ...c import importlib.metadata import inspect import json import os import re import sys import warnings fr...

[View in documentation](modeling_utils.py_docs.md)

### `k_dtype`

Occurrences: 4

Context: ...      _slice = f.get_slice(k)                     k_dtype = _slice.get_dtype()                     if k_dty...

[View in documentation](modeling_utils.py_docs.md)

### `k_v_iterator`

Occurrences: 3

Context: ... if sharded_metadata is None:                     k_v_iterator = dict.fromkeys(                         safe_ope...

[View in documentation](modeling_utils.py_docs.md)

### `kaiming_normal`

Occurrences: 2

Context: ... "kaiming_uniform": nn.init.kaiming_uniform,     "kaiming_normal": nn.init.kaiming_normal,     "orthogonal_": nn.i...

[View in documentation](modeling_utils.py_docs.md)

### `kaiming_normal_`

Occurrences: 2

Context: ...kaiming_uniform_": nn.init.kaiming_uniform_,     "kaiming_normal_": nn.init.kaiming_normal_,     "uniform": nn.init...

[View in documentation](modeling_utils.py_docs.md)

### `kaiming_uniform`

Occurrences: 2

Context: ...     "xavier_normal": nn.init.xavier_normal,     "kaiming_uniform": nn.init.kaiming_uniform,     "kaiming_normal": ...

[View in documentation](modeling_utils.py_docs.md)

### `kaiming_uniform_`

Occurrences: 2

Context: ...   "xavier_normal_": nn.init.xavier_normal_,     "kaiming_uniform_": nn.init.kaiming_uniform_,     "kaiming_normal_"...

[View in documentation](modeling_utils.py_docs.md)

### `keep_vars`

Occurrences: 2

Context: ...ized:             import deepspeed              # keep_vars=True as we need the original tensors, so that the...

[View in documentation](modeling_utils.py_docs.md)

### `kernel_config`

Occurrences: 11

Context: ...texts      def set_use_kernels(self, use_kernels, kernel_config):         if use_kernels:             if not is_k...

[View in documentation](modeling_utils.py_docs.md)

### `kernel_mapping`

Occurrences: 1

Context: ...            with use_kernel_mapping(kernel_config.kernel_mapping):                     self.use_kernels = True    ...

[View in documentation](modeling_utils.py_docs.md)

### `kernel_name`

Occurrences: 3

Context: ...           <namespace>/<repo_name>[@<revision>][:<kernel_name>]                  - <namespace> and <repo_name> ...

[View in documentation](modeling_utils.py_docs.md)

### `kernelize`

Occurrences: 6

Context: ...t kernel mapping                 # We are calling kernelize inside this context manager using the use_kernels...

[View in documentation](modeling_utils.py_docs.md)

### `kernels`

Occurrences: 15

Context: ... get the kernel from hub if         it matches hf kernels pattern.          Args:             attn_implemen...

[View in documentation](modeling_utils.py_docs.md)

### `key_mapping`

Occurrences: 8

Context: ...load wrapper tensor subclass weights.             key_mapping (`dict[str, str], *optional*):                 A ...

[View in documentation](modeling_utils.py_docs.md)

### `language_model`

Occurrences: 3

Context: ...ntify the layers exactly: if you want to TP model.language_model.layers.fc1     # by passing `tp_plan` to the init...

[View in documentation](modeling_utils.py_docs.md)

### `last_dtype`

Occurrences: 6

Context: ...wise returns the last dtype it found.     """     last_dtype = None     for t in parameter.parameters():      ...

[View in documentation](modeling_utils.py_docs.md)

### `last_name`

Occurrences: 2

Context: ...ame))         areas.sort()          _, last_stop, last_name = areas[0]         filtered_tensors.append({last_...

[View in documentation](modeling_utils.py_docs.md)

### `last_stop`

Occurrences: 3

Context: ...(tensor), name))         areas.sort()          _, last_stop, last_name = areas[0]         filtered_tensors.ap...

[View in documentation](modeling_utils.py_docs.md)

### `last_tuple`

Occurrences: 4

Context: ...embers(get_members_fn=find_tensor_attributes)     last_tuple = None     for gen_tuple in gen:         last_tup...

[View in documentation](modeling_utils.py_docs.md)

### `layer_name`

Occurrences: 2

Context: ......)` with `target_class`, optional `index`, and `layer_name`.           Examples:              These two are ...

[View in documentation](modeling_utils.py_docs.md)

### `layer_pattern`

Occurrences: 5

Context: ...    # Ensure the styles are all valid         for layer_pattern, parallel_style in plan.items():             if p...

[View in documentation](modeling_utils.py_docs.md)

### `lazy_import_flash_attention`

Occurrences: 2

Context: ...PPING from .modeling_flash_attention_utils import lazy_import_flash_attention from .pytorch_utils import id_tensor_storage from...

[View in documentation](modeling_utils.py_docs.md)

### `lm_head`

Occurrences: 8

Context: ...t_embeddings(self):         if not hasattr(self, "lm_head"):             return None         try:          ...

[View in documentation](modeling_utils.py_docs.md)

### `lm_head_dim`

Occurrences: 2

Context: ...ansposed or not. If True `old_lm_head.size()` is `lm_head_dim,                 vocab_size` else `vocab_size, lm...

[View in documentation](modeling_utils.py_docs.md)

### `load_adapter`

Occurrences: 1

Context: ...amic weight loader for adapters             model.load_adapter(                 _adapter_model_path,            ...

[View in documentation](modeling_utils.py_docs.md)

### `load_and_register_attn_kernel`

Occurrences: 2

Context: ... from .integrations.hub_kernels import is_kernel, load_and_register_attn_kernel from .integrations.peft import maybe_load_adapter...

[View in documentation](modeling_utils.py_docs.md)

### `load_gguf_checkpoint`

Occurrences: 2

Context: ...         from .modeling_gguf_pytorch_utils import load_gguf_checkpoint              # we need a dummy model to get the s...

[View in documentation](modeling_utils.py_docs.md)

### `load_state_dict`

Occurrences: 5

Context: ...   str_to_torch_dtype["U64"] = torch.uint64   def load_state_dict(     checkpoint_file: Union[str, os.PathLike],   ...

[View in documentation](modeling_utils.py_docs.md)

### `loading_info`

Occurrences: 2

Context: ...   )          if output_loading_info:             loading_info = {                 "missing_keys": missing_keys,...

[View in documentation](modeling_utils.py_docs.md)

### `loading_report`

Occurrences: 1

Context: ...gemaker_mp_enabled,     is_tracing, ) from .utils.loading_report import log_state_dict_report from .utils.quantiza...

[View in documentation](modeling_utils.py_docs.md)

### `local_files_only`

Occurrences: 21

Context: ...     proxies = download_kwargs.get("proxies")     local_files_only = download_kwargs.get("local_files_only", False) ...

[View in documentation](modeling_utils.py_docs.md)

### `local_packed_rowwise`

Occurrences: 1

Context: ..._get_parameter_tp_plan(tensor, self._tp_plan) == "local_packed_rowwise":                         full_tensor = repack_we...

[View in documentation](modeling_utils.py_docs.md)

### `log_state_dict_report`

Occurrences: 2

Context: ...  is_tracing, ) from .utils.loading_report import log_state_dict_report from .utils.quantization_config import Quantizati...

[View in documentation](modeling_utils.py_docs.md)

### `loss_function`

Occurrences: 3

Context: ... True         return False      @property     def loss_function(self):         if hasattr(self, "_loss_function")...

[View in documentation](modeling_utils.py_docs.md)

### `loss_groups`

Occurrences: 2

Context: ...    if loss_type not in LOSS_MAPPING:             loss_groups = f"({'|'.join(LOSS_MAPPING)})"             loss_...

[View in documentation](modeling_utils.py_docs.md)

### `loss_type`

Occurrences: 17

Context: ...         # for initialization of the loss         loss_type = self.__class__.__name__         if loss_type no...

[View in documentation](modeling_utils.py_docs.md)

### `loss_utils`

Occurrences: 1

Context: ...stribute_module,     verify_tp_plan, ) from .loss.loss_utils import LOSS_MAPPING from .modeling_flash_attentio...

[View in documentation](modeling_utils.py_docs.md)

### `low_cpu_mem_usage`

Occurrences: 1

Context: ...rgs         for name in ["mirror", "_fast_init", "low_cpu_mem_usage", "from_tf", "from_flax", "offload_state_dict"]: ...

[View in documentation](modeling_utils.py_docs.md)

### `main_input_name`

Occurrences: 4

Context: ...        self.warnings_issued = {}         if self.main_input_name in input_dict:             return input_dict[self...

[View in documentation](modeling_utils.py_docs.md)

### `make_inputs_require_grads`

Occurrences: 2

Context: ...the model weights fixed.         """          def make_inputs_require_grads(module, input, output):             output.requir...

[View in documentation](modeling_utils.py_docs.md)

### `map_location`

Occurrences: 10

Context: ...os.PathLike],     is_quantized: bool = False,     map_location: Optional[Union[str, torch.device]] = "cpu",     ...

[View in documentation](modeling_utils.py_docs.md)

### `mark_tied_weights_as_initialized`

Occurrences: 2

Context: ...it's very important for efficiency)         model.mark_tied_weights_as_initialized()          # Move missing (and potentially mismat...

[View in documentation](modeling_utils.py_docs.md)

### `matches_pattern`

Occurrences: 2

Context: ...or name in sorted(names):                         matches_pattern = any(re.search(pat, name) for pat in _tied_weigh...

[View in documentation](modeling_utils.py_docs.md)

### `max_memory`

Occurrences: 4

Context: ...big_modeling#designing-a-device-map).             max_memory (`Dict`, *optional*):                 A dictionar...

[View in documentation](modeling_utils.py_docs.md)

### `max_shard_size`

Occurrences: 7

Context: ....save,         push_to_hub: bool = False,         max_shard_size: Union[int, str] = "5GB",         safe_serializat...

[View in documentation](modeling_utils.py_docs.md)

### `maybe_load_adapters`

Occurrences: 2

Context: ...gister_attn_kernel from .integrations.peft import maybe_load_adapters from .integrations.sdpa_attention import sdpa_att...

[View in documentation](modeling_utils.py_docs.md)

### `mean_embeddings`

Occurrences: 4

Context: ..._embeddings.weight.data.to(torch.float32)         mean_embeddings = torch.mean(old_embeddings_weight, axis=0)      ...

[View in documentation](modeling_utils.py_docs.md)

### `mean_resizing`

Occurrences: 22

Context: ...pad_to_multiple_of: Optional[int] = None,         mean_resizing: bool = True,     ) -> nn.Embedding:         """ ...

[View in documentation](modeling_utils.py_docs.md)

### `mem_bufs`

Occurrences: 2

Context: ...ameters())         if return_buffers:             mem_bufs = sum(buf.nelement() * buf.element_size() for buf...

[View in documentation](modeling_utils.py_docs.md)

### `mem_get_info`

Occurrences: 1

Context: ...         device_memory = torch_accelerator_module.mem_get_info(index)[0]             # Allow up to (max device m...

[View in documentation](modeling_utils.py_docs.md)

### `mem_rss_diff`

Occurrences: 8

Context: ...    module.mem_rss_post_forward = mem.rss         mem_rss_diff = module.mem_rss_post_forward - module.mem_rss_pr...

[View in documentation](modeling_utils.py_docs.md)

### `mem_rss_post_forward`

Occurrences: 3

Context: ...       mem = process.memory_info()         module.mem_rss_post_forward = mem.rss         mem_rss_diff = module.mem_rss_p...

[View in documentation](modeling_utils.py_docs.md)

### `mem_rss_pre_forward`

Occurrences: 3

Context: ...       mem = process.memory_info()         module.mem_rss_pre_forward = mem.rss         return None      @staticmethod ...

[View in documentation](modeling_utils.py_docs.md)

### `memory_allocated`

Occurrences: 1

Context: ...   index             ) - torch_accelerator_module.memory_allocated(index)             byte_count = max(0, byte_count...

[View in documentation](modeling_utils.py_docs.md)

### `memory_info`

Occurrences: 2

Context: ...psutil.Process(os.getpid())         mem = process.memory_info()         module.mem_rss_pre_forward = mem.rss   ...

[View in documentation](modeling_utils.py_docs.md)

### `memory_reserved`

Occurrences: 1

Context: ...         unused_memory = torch_accelerator_module.memory_reserved(                 index             ) - torch_acce...

[View in documentation](modeling_utils.py_docs.md)

### `merged_state_dict`

Occurrences: 9

Context: ...load from."                     )                 merged_state_dict = {}                 for ckpt_file in checkpoint_...

[View in documentation](modeling_utils.py_docs.md)

### `meta`

Occurrences: 21

Context: ... in f.keys():                 if map_location == "meta":                     _slice = f.get_slice(k)    ...

[View in documentation](modeling_utils.py_docs.md)

### `method`

Occurrences: 19

Context: ...y      def post_init(self):         """         A method executed at the end of each Transformer model ini...

[View in documentation](modeling_utils.py_docs.md)

### `mismatched_keys`

Occurrences: 10

Context: ...ion         model, missing_keys, unexpected_keys, mismatched_keys, offload_index, error_msgs = cls._load_pretrained...

[View in documentation](modeling_utils.py_docs.md)

### `mismatched_shapes`

Occurrences: 1

Context: ...     mismatched_keys=mismatched_keys,             mismatched_shapes=mismatched_keys,             misc=misc,          ...

[View in documentation](modeling_utils.py_docs.md)

### `misplaced_generation_parameters`

Occurrences: 4

Context: ...neration config, move them there.                 misplaced_generation_parameters = model_to_save.config._get_non_default_generatio...

[View in documentation](modeling_utils.py_docs.md)

### `miss_and_mismatched`

Occurrences: 2

Context: ...as they are not in the loaded state dict)         miss_and_mismatched = missing_keys | {k[0] for k in mismatched_keys} ...

[View in documentation](modeling_utils.py_docs.md)

### `missing_keys`

Occurrences: 30

Context: ...f._initialize_weights)      def tie_weights(self, missing_keys: Optional[set[str]] = None):         """         ...

[View in documentation](modeling_utils.py_docs.md)

### `missing_patterns`

Occurrences: 3

Context: ...v_freq"] if has_inv_freq_buffers else []          missing_patterns = self._keys_to_ignore_on_load_missing or []     ...

[View in documentation](modeling_utils.py_docs.md)

### `model`

Occurrences: 384

Context: ...s is used to infer the correct device to load the model on, in case `device_map` is not provided.     """...

[View in documentation](modeling_utils.py_docs.md)

### `model_args`

Occurrences: 3

Context: ...path: Optional[Union[str, os.PathLike]],         *model_args,         config: Optional[Union[PreTrainedConfig,...

[View in documentation](modeling_utils.py_docs.md)

### `model_card`

Occurrences: 2

Context: ...Eventually create an empty model card             model_card = create_and_tag_model_card(                 repo...

[View in documentation](modeling_utils.py_docs.md)

### `model_doc`

Occurrences: 1

Context: .... See https://huggingface.co/docs/transformers/en/model_doc/auto#auto-classes"                 "\n  - If you ...

[View in documentation](modeling_utils.py_docs.md)

### `model_embeds`

Occurrences: 6

Context: ...beddings Module of the model.         """         model_embeds = self._resize_token_embeddings(new_num_tokens, p...

[View in documentation](modeling_utils.py_docs.md)

### `model_init_context`

Occurrences: 2

Context: ...e_or_path = pretrained_model_name_or_path         model_init_context = cls.get_init_context(is_quantized, _is_ds_init_...

[View in documentation](modeling_utils.py_docs.md)

### `model_kwargs`

Occurrences: 6

Context: ...pretrained_model_name_or_path             config, model_kwargs = cls.config_class.from_pretrained(              ...

[View in documentation](modeling_utils.py_docs.md)

### `model_param_names`

Occurrences: 2

Context: ...ames and seeing if any match the patterns         model_param_names = [name for name, _ in self.named_parameters()]  ...

[View in documentation](modeling_utils.py_docs.md)

### `model_state_dict`

Occurrences: 2

Context: ...del(self, key, value)             return          model_state_dict = self.state_dict()         # The tied weight key...

[View in documentation](modeling_utils.py_docs.md)

### `model_tags`

Occurrences: 8

Context: ...prefix = ""     main_input_name = "input_ids"     model_tags = None      _checkpoint_conversion_mapping = {}  ...

[View in documentation](modeling_utils.py_docs.md)

### `model_to_load`

Occurrences: 1

Context: ...ckpoint(checkpoint_files[0], return_tensors=True, model_to_load=dummy_model)[                 "tensors"          ...

[View in documentation](modeling_utils.py_docs.md)

### `model_to_save`

Occurrences: 13

Context: ...self if we are using distributed training         model_to_save = unwrap_model(self)         # save the string ve...

[View in documentation](modeling_utils.py_docs.md)

### `model_type`

Occurrences: 5

Context: ...s: Optional[list[WeightConverter]] = None         model_type = getattr(config, "model_type", None)         if ...

[View in documentation](modeling_utils.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...) from .loss.loss_utils import LOSS_MAPPING from .modeling_flash_attention_utils import lazy_import_flash_attention from .pytorch_...

[View in documentation](modeling_utils.py_docs.md)

### `modeling_gguf_pytorch_utils`

Occurrences: 1

Context: ...not None          if gguf_file:             from .modeling_gguf_pytorch_utils import load_gguf_checkpoint              # we nee...

[View in documentation](modeling_utils.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...e `mem_rss_diff` attribute of each module (see [`~modeling_utils.ModuleUtilsMixin.add_memory_hooks`]).         """...

[View in documentation](modeling_utils.py_docs.md)

### `modifier_rank`

Occurrences: 10

Context: ...peed.zero.GatheredParameters(model_embeds.weight, modifier_rank=None):                 vocab_size = model_embeds....

[View in documentation](modeling_utils.py_docs.md)

### `module_keys`

Occurrences: 4

Context: ..., add_prefix=False, remove_prefix=False):         module_keys = {".".join(key.split(".")[:-1]) for key in names...

[View in documentation](modeling_utils.py_docs.md)

### `module_manager`

Occurrences: 1

Context: ...T_1_10:             for smp_to_hf, _ in smp.state.module_manager.translate_functions:                 state_dict =...

[View in documentation](modeling_utils.py_docs.md)

### `module_map`

Occurrences: 5

Context: ...rectory)          # for offloaded modules         module_map = {}          # Save the model         if state_d...

[View in documentation](modeling_utils.py_docs.md)

### `module_name`

Occurrences: 4

Context: ...ct = dict.fromkeys(shard, "")                 for module_name in shard:                     # note that get_sta...

[View in documentation](modeling_utils.py_docs.md)

### `module_state_dict`

Occurrences: 2

Context: ...                     continue                     module_state_dict = module.state_dict()                      for ke...

[View in documentation](modeling_utils.py_docs.md)

### `module_type`

Occurrences: 2

Context: ...es = [                 f"{name}.weight" for name, module_type in self.named_modules() if isinstance(module_type...

[View in documentation](modeling_utils.py_docs.md)

### `modules_to_check`

Occurrences: 4

Context: ...    """         _no_split_modules = set()         modules_to_check = [self]         while len(modules_to_check) > 0:...

[View in documentation](modeling_utils.py_docs.md)

### `multivariate_normal`

Occurrences: 1

Context: ...t.             distribution = torch.distributions.multivariate_normal.MultivariateNormal(                 mean_embeddin...

[View in documentation](modeling_utils.py_docs.md)

### `my_model_directory`

Occurrences: 1

Context: ...   [`~PreTrainedModel.save_pretrained`], e.g., `./my_model_directory/`.                     - `None` if you are both p...

[View in documentation](modeling_utils.py_docs.md)

### `name_or_path`

Occurrences: 3

Context: ...         self.loss_type = loss_type          self.name_or_path = config.name_or_path         self.warnings_issue...

[View in documentation](modeling_utils.py_docs.md)

### `named_buffers`

Occurrences: 2

Context: ...remove_duplicate=False)) | dict(             self.named_buffers(remove_duplicate=False)         )         for tar...

[View in documentation](modeling_utils.py_docs.md)

### `named_children`

Occurrences: 1

Context: ...not None else {}         for name, module in self.named_children():             # Parallel plans             if pl...

[View in documentation](modeling_utils.py_docs.md)

### `named_modules`

Occurrences: 4

Context: ... list[str] = []     for name, submodule in module.named_modules():         tied = getattr(submodule, "_tied_weigh...

[View in documentation](modeling_utils.py_docs.md)

### `named_parameters`

Occurrences: 6

Context: ...            parameter for name, parameter in self.named_parameters() if name not in embedding_param_names           ...

[View in documentation](modeling_utils.py_docs.md)

### `needs`

Occurrences: 10

Context: ...former model initialization, to execute code that needs the model's         modules properly initialized ...

[View in documentation](modeling_utils.py_docs.md)

### `new_embeddings`

Occurrences: 26

Context: ...self.lm_head      def set_output_embeddings(self, new_embeddings):         """         Sets the model's output emb...

[View in documentation](modeling_utils.py_docs.md)

### `new_lm_head`

Occurrences: 28

Context: ...old_lm_head, torch.nn.Embedding):                 new_lm_head = self._get_resized_embeddings(old_lm_head, new_n...

[View in documentation](modeling_utils.py_docs.md)

### `new_lm_head_shape`

Occurrences: 2

Context: ...           )          # Build new lm head         new_lm_head_shape = (old_lm_head_dim, new_num_tokens) if not transp...

[View in documentation](modeling_utils.py_docs.md)

### `new_num_position_embeddings`

Occurrences: 1

Context: ...o_copy]      def resize_position_embeddings(self, new_num_position_embeddings: int):         raise NotImplementedError(        ...

[View in documentation](modeling_utils.py_docs.md)

### `new_num_tokens`

Occurrences: 42

Context: ...ef resize_token_embeddings(         self,         new_num_tokens: Optional[int] = None,         pad_to_multiple_of...

[View in documentation](modeling_utils.py_docs.md)

### `no_grad`

Occurrences: 4

Context: ...er             return          return      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_utils.py_docs.md)

### `no_init_weights`

Occurrences: 3

Context: ...eollava",     "vipllava", ]   @contextmanager def no_init_weights():     """     Context manager to globally disabl...

[View in documentation](modeling_utils.py_docs.md)

### `not_initialized_parameters`

Occurrences: 2

Context: ...is_hf_initialized" is present on them             not_initialized_parameters = list(                 {v for v in self.state_di...

[View in documentation](modeling_utils.py_docs.md)

### `num_bytes`

Occurrences: 4

Context: ...r(param, "element_size"):                         num_bytes = param.element_size()                     elif h...

[View in documentation](modeling_utils.py_docs.md)

### `num_embeddings`

Occurrences: 4

Context: ...s, "out_features") and hasattr(input_embeddings, "num_embeddings"):             output_embeddings.out_features = i...

[View in documentation](modeling_utils.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...oder, make the mask broadcastable to [batch_size, num_heads, seq_length, seq_length]             if self.conf...

[View in documentation](modeling_utils.py_docs.md)

### `num_parameters`

Occurrences: 3

Context: ...n         return extended_attention_mask      def num_parameters(self, only_trainable: bool = False, exclude_embed...

[View in documentation](modeling_utils.py_docs.md)

### `num_tokens_to_copy`

Occurrences: 10

Context: ..._lm_head, new_lm_head, added_num_tokens)          num_tokens_to_copy = min(old_num_tokens, new_num_tokens)          if...

[View in documentation](modeling_utils.py_docs.md)

### `object_class`

Occurrences: 1

Context: ...sh_to_hub.__doc__.format(         object="model", object_class="AutoModel", object_files="model file"     )   de...

[View in documentation](modeling_utils.py_docs.md)

### `object_files`

Occurrences: 1

Context: ...        object="model", object_class="AutoModel", object_files="model file"     )   def unwrap_model(model: nn.M...

[View in documentation](modeling_utils.py_docs.md)

### `offload_buffers`

Occurrences: 4

Context: ...folder where we will offload weights.             offload_buffers (`bool`, *optional*):                 Whether or ...

[View in documentation](modeling_utils.py_docs.md)

### `offload_folder`

Occurrences: 5

Context: ...n will be used for tensor parallelism             offload_folder (`str` or `os.PathLike`, *optional*):            ...

[View in documentation](modeling_utils.py_docs.md)

### `offload_index`

Occurrences: 2

Context: ..., missing_keys, unexpected_keys, mismatched_keys, offload_index, error_msgs = cls._load_pretrained_model(        ...

[View in documentation](modeling_utils.py_docs.md)

### `offload_state_dict`

Occurrences: 1

Context: ...t", "low_cpu_mem_usage", "from_tf", "from_flax", "offload_state_dict"]:             _ = kwargs.pop(name, None)        ...

[View in documentation](modeling_utils.py_docs.md)

### `old_centered_embeddings`

Occurrences: 3

Context: ...torch.mean(old_embeddings_weight, axis=0)         old_centered_embeddings = old_embeddings_weight - mean_embeddings        ...

[View in documentation](modeling_utils.py_docs.md)

### `old_dtype`

Occurrences: 2

Context: ...(func)     def _wrapper(*args, **kwargs):         old_dtype = torch.get_default_dtype()         try:         ...

[View in documentation](modeling_utils.py_docs.md)

### `old_embedding_dim`

Occurrences: 3

Context: ...ifier_rank=None):                 old_num_tokens, old_embedding_dim = old_embeddings.weight.size()         else:     ...

[View in documentation](modeling_utils.py_docs.md)

### `old_embeddings`

Occurrences: 41

Context: ...to_multiple_of=None, mean_resizing=True):         old_embeddings = self.get_input_embeddings()         new_embeddi...

[View in documentation](modeling_utils.py_docs.md)

### `old_embeddings_requires_grad`

Occurrences: 2

Context: ... add_hook_to_module(new_embeddings, hook)         old_embeddings_requires_grad = old_embeddings.weight.requires_grad         new...

[View in documentation](modeling_utils.py_docs.md)

### `old_embeddings_weight`

Occurrences: 3

Context: ..., old_num_tokens, added_num_tokens     ):         old_embeddings_weight = old_embeddings.weight.data.to(torch.float32)   ...

[View in documentation](modeling_utils.py_docs.md)

### `old_init_weights`

Occurrences: 2

Context: ...arge models.     """     global _init_weights     old_init_weights = _init_weights      _init_weights = False      d...

[View in documentation](modeling_utils.py_docs.md)

### `old_lm_head`

Occurrences: 47

Context: ...=True).tie_word_embeddings         ):             old_lm_head = self.get_output_embeddings()             if isi...

[View in documentation](modeling_utils.py_docs.md)

### `old_lm_head_dim`

Occurrences: 7

Context: ...ifier_rank=None):                 old_num_tokens, old_lm_head_dim = (                     old_lm_head.weight.size()...

[View in documentation](modeling_utils.py_docs.md)

### `old_lm_head_requires_grad`

Occurrences: 2

Context: ...add_hook_to_module(new_lm_head, hook)             old_lm_head_requires_grad = old_lm_head.weight.requires_grad             ne...

[View in documentation](modeling_utils.py_docs.md)

### `old_num_tokens`

Occurrences: 22

Context: ...ings.weight, modifier_rank=None):                 old_num_tokens, old_embedding_dim = old_embeddings.weight.size()...

[View in documentation](modeling_utils.py_docs.md)

### `only_trainable`

Occurrences: 3

Context: ...nded_attention_mask      def num_parameters(self, only_trainable: bool = False, exclude_embeddings: bool = False) ...

[View in documentation](modeling_utils.py_docs.md)

### `out_features`

Occurrences: 2

Context: ...         )         if hasattr(output_embeddings, "out_features") and hasattr(input_embeddings, "num_embeddings")...

[View in documentation](modeling_utils.py_docs.md)

### `output_attentions`

Occurrences: 3

Context: ...d) and initiate the model (e.g.,                 `output_attentions=True`). Behaves differently depending on whether ...

[View in documentation](modeling_utils.py_docs.md)

### `output_embeddings`

Occurrences: 9

Context: ...)}"                 )      def _adjust_bias(self, output_embeddings, input_embeddings):         if getattr(output_emb...

[View in documentation](modeling_utils.py_docs.md)

### `output_loading_info`

Occurrences: 4

Context: ...The proxies are used on each request.             output_loading_info(`bool`, *optional*, defaults to `False`):        ...

[View in documentation](modeling_utils.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...ub import split_torch_state_dict_into_shards from packaging import version from safetensors import safe_open ...

[View in documentation](modeling_utils.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 18

Context: ...    new_num_tokens: Optional[int] = None,         pad_to_multiple_of: Optional[int] = None,         mean_resizing: boo...

[View in documentation](modeling_utils.py_docs.md)

### `pad_token_id`

Occurrences: 7

Context: ...  if (attention_mask is not None) or (self.config.pad_token_id is None):             return          # Check onl...

[View in documentation](modeling_utils.py_docs.md)

### `padding_idx`

Occurrences: 10

Context: ..., so it looses the flag                 if module.padding_idx is not None and not getattr(module.weight, "_is_h...

[View in documentation](modeling_utils.py_docs.md)

### `paged_attention_forward`

Occurrences: 2

Context: ...ion_forward from .integrations.flash_paged import paged_attention_forward from .integrations.flex_attention import flex_att...

[View in documentation](modeling_utils.py_docs.md)

### `parallel_style`

Occurrences: 3

Context: ...e styles are all valid         for layer_pattern, parallel_style in plan.items():             if parallel_style no...

[View in documentation](modeling_utils.py_docs.md)

### `parallelize`

Occurrences: 1

Context: ...), but for now this enough. # TODO: we should def parallelize this we are otherwise just waiting               ...

[View in documentation](modeling_utils.py_docs.md)

### `param_byte_count`

Occurrences: 3

Context: ...omposite models or `keep_in_fp32_modules`         param_byte_count = param.numel() * param.element_size()          i...

[View in documentation](modeling_utils.py_docs.md)

### `param_devices`

Occurrences: 6

Context: ...rrectly         if not is_init_check:             param_devices = list({param.device for param in self.parameters...

[View in documentation](modeling_utils.py_docs.md)

### `param_name`

Occurrences: 17

Context: ...ad_parameter_into_model(model: "PreTrainedModel", param_name: str, tensor: torch.Tensor):     """Cast a single...

[View in documentation](modeling_utils.py_docs.md)

### `param_needs_quantization`

Occurrences: 1

Context: ...          if not is_quantized or not hf_quantizer.param_needs_quantization(self, key):                     _load_parameter_i...

[View in documentation](modeling_utils.py_docs.md)

### `param_type`

Occurrences: 2

Context: ... the `model`, with value `tensor`."""     module, param_type = get_module_from_name(model, param_name)     # T...

[View in documentation](modeling_utils.py_docs.md)

### `param_value`

Occurrences: 2

Context: ...            )                     for param_name, param_value in misplaced_generation_parameters.items():      ...

[View in documentation](modeling_utils.py_docs.md)

### `parent_path`

Occurrences: 3

Context: ...      if "." in target_n:                         parent_path, last = target_n.rsplit(".", 1)                  ...

[View in documentation](modeling_utils.py_docs.md)

### `partial`

Occurrences: 4

Context: ...nager from enum import Enum from functools import partial, wraps from itertools import cycle from threading...

[View in documentation](modeling_utils.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...h, 1) <= seq_ids[None, :, None]         # in case past_key_values are used we need to add a prefix ones mask to the...

[View in documentation](modeling_utils.py_docs.md)

### `path_to_weights`

Occurrences: 2

Context: ...state_dict          if index is None:             path_to_weights = os.path.join(save_directory, weights_name)     ...

[View in documentation](modeling_utils.py_docs.md)

### `pattern_matched`

Occurrences: 3

Context: ... = layer_pattern.replace("*", r"\d+")             pattern_matched = False             for param_name in model_param...

[View in documentation](modeling_utils.py_docs.md)

### `peft_config`

Occurrences: 1

Context: ...er[0]                  current_peft_config = self.peft_config[active_adapter]                 current_peft_conf...

[View in documentation](modeling_utils.py_docs.md)

### `peft_model`

Occurrences: 1

Context: ...85013987aa82aa1af3da1236b6902556ce3e483e/src/peft/peft_model.py#L334             # When training with PEFT, on...

[View in documentation](modeling_utils.py_docs.md)

### `peft_state_dict`

Occurrences: 3

Context: ...odel`."                     )                     peft_state_dict = {}                     for key, value in state_...

[View in documentation](modeling_utils.py_docs.md)

### `perf_infer_gpu_one`

Occurrences: 1

Context: ...ation of https://huggingface.co/docs/transformers/perf_infer_gpu_one#flashattention-2 to install Flash Attention 2."  ...

[View in documentation](modeling_utils.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...del (often `input_ids` for NLP           models, `pixel_values` for vision models and `input_values` for speech ...

[View in documentation](modeling_utils.py_docs.md)

### `positive_definite`

Occurrences: 1

Context: ...on = 1e-9         is_covariance_psd = constraints.positive_definite.check(epsilon * covariance).all()         if is_c...

[View in documentation](modeling_utils.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...te comes from `config.base_model_pp_plan` during `post_init`.     #     # The variable names for the inputs a...

[View in documentation](modeling_utils.py_docs.md)

### `postprocess_model`

Occurrences: 1

Context: ...quantizer = hf_quantizer             hf_quantizer.postprocess_model(model, config=config)  # usually a no-op but some...

[View in documentation](modeling_utils.py_docs.md)

### `potential`

Occurrences: 4

Context: ...rom_name(model, param_name)     # This will check potential shape mismatch if skipped before     module.load_...

[View in documentation](modeling_utils.py_docs.md)

### `pp_plan`

Occurrences: 3

Context: ...      return self._tp_plan      @property     def pp_plan(self) -> dict[str, tuple[str, str]]:         retu...

[View in documentation](modeling_utils.py_docs.md)

### `pr_number`

Occurrences: 1

Context: ...made on the Hub, you can pass `revision="refs/pr/<pr_number>"`.                  </Tip>             attn_impl...

[View in documentation](modeling_utils.py_docs.md)

### `prefix_seq_len`

Occurrences: 2

Context: ...k.shape[1] < attention_mask.shape[1]:             prefix_seq_len = attention_mask.shape[1] - causal_mask.shape[1] ...

[View in documentation](modeling_utils.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 3

Context: ...           return True         # Detects whether `prepare_inputs_for_generation` has been overwritten in the model. Prior to v4.4...

[View in documentation](modeling_utils.py_docs.md)

### `preprocess_model`

Occurrences: 1

Context: ...(does not touch weights)             hf_quantizer.preprocess_model(                 model=model,                 dev...

[View in documentation](modeling_utils.py_docs.md)

### `pretrained`

Occurrences: 9

Context: ...{checkpoint_file} which is necessary to load this pretrained "                         "model. Make sure you h...

[View in documentation](modeling_utils.py_docs.md)

### `pretrained_model_name_or_path`

Occurrences: 53

Context: ...ts_name   def _get_resolved_checkpoint_files(     pretrained_model_name_or_path: Optional[Union[str, os.PathLike]],     variant: ...

[View in documentation](modeling_utils.py_docs.md)

### `previous`

Occurrences: 5

Context: ..."         Change the default dtype and return the previous one. This is needed when wanting to instantiate t...

[View in documentation](modeling_utils.py_docs.md)

### `process_index`

Occurrences: 1

Context: ...t device_map={"                 ": PartialState().process_index} where PartialState comes from accelerate library...

[View in documentation](modeling_utils.py_docs.md)

### `psutil`

Occurrences: 8

Context: ...*args, **kwargs):         try:             import psutil         except ImportError:             raise Imp...

[View in documentation](modeling_utils.py_docs.md)

### `push_to_hub`

Occurrences: 14

Context: ...ace with the name "my-custom-bert".         model.push_to_hub("my-custom-bert")         ```         """        ...

[View in documentation](modeling_utils.py_docs.md)

### `pytorch`

Occurrences: 11

Context: ...:             # Adding fix for https://github.com/pytorch/xla/issues/4152             # Fixes issue where t...

[View in documentation](modeling_utils.py_docs.md)

### `pytorch_model`

Occurrences: 3

Context: ...    If specified, weights are saved in the format pytorch_model.<variant>.bin.             token (`str` or `bool`...

[View in documentation](modeling_utils.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ...on_utils import lazy_import_flash_attention from .pytorch_utils import id_tensor_storage from .quantizers import ...

[View in documentation](modeling_utils.py_docs.md)

### `quant_method`

Occurrences: 2

Context: ... quantized with {hf_quantizer.quantization_config.quant_method} and is not serializable - check out the warnings...

[View in documentation](modeling_utils.py_docs.md)

### `quant_storage`

Occurrences: 2

Context: ...t_size()                     elif hasattr(param, "quant_storage"):                         num_bytes = param.quan...

[View in documentation](modeling_utils.py_docs.md)

### `quantization_config`

Occurrences: 8

Context: ...g_report import log_state_dict_report from .utils.quantization_config import QuantizationMethod   if is_accelerate_avai...

[View in documentation](modeling_utils.py_docs.md)

### `quantization_method`

Occurrences: 6

Context: ...self, *args, **kwargs):         if getattr(self, "quantization_method", None) == QuantizationMethod.HQQ:             fr...

[View in documentation](modeling_utils.py_docs.md)

### `quantization_serializable`

Occurrences: 2

Context: ...zer = getattr(self, "hf_quantizer", None)         quantization_serializable = (             hf_quantizer is not None         ...

[View in documentation](modeling_utils.py_docs.md)

### `quantizers_utils`

Occurrences: 1

Context: ...ers.auto import get_hf_quantizer from .quantizers.quantizers_utils import get_module_from_name from .safetensors_con...

[View in documentation](modeling_utils.py_docs.md)

### `regex_pattern`

Occurrences: 2

Context: ... pattern to regex (replace * with .*)             regex_pattern = layer_pattern.replace("*", r"\d+")             ...

[View in documentation](modeling_utils.py_docs.md)

### `register_for_auto_class`

Occurrences: 1

Context: ...eturn retrieved_modules      @classmethod     def register_for_auto_class(cls, auto_class="AutoModel"):         """        ...

[View in documentation](modeling_utils.py_docs.md)

### `register_forward_hook`

Occurrences: 2

Context: ...._hook_rss_memory_pre_forward)             module.register_forward_hook(self._hook_rss_memory_post_forward)         self....

[View in documentation](modeling_utils.py_docs.md)

### `register_forward_pre_hook`

Occurrences: 1

Context: ... for module in self.modules():             module.register_forward_pre_hook(self._hook_rss_memory_pre_forward)             mo...

[View in documentation](modeling_utils.py_docs.md)

### `register_kernel_mapping_transformers`

Occurrences: 2

Context: ...            from .integrations.hub_kernels import register_kernel_mapping_transformers              register_kernel_mapping_transformers...

[View in documentation](modeling_utils.py_docs.md)

### `remove_duplicate`

Occurrences: 2

Context: ...    top_level_params = dict(self.named_parameters(remove_duplicate=False)) | dict(             self.named_buffers(re...

[View in documentation](modeling_utils.py_docs.md)

### `remove_prefix`

Occurrences: 2

Context: ...modules_from_names(self, names, add_prefix=False, remove_prefix=False):         module_keys = {".".join(key.split...

[View in documentation](modeling_utils.py_docs.md)

### `repack_weights`

Occurrences: 2

Context: ...ute_model,     initialize_tensor_parallelism,     repack_weights,     replace_state_dict_local_with_dtensor,     s...

[View in documentation](modeling_utils.py_docs.md)

### `replace_state_dict_local_with_dtensor`

Occurrences: 2

Context: ...alize_tensor_parallelism,     repack_weights,     replace_state_dict_local_with_dtensor,     shard_and_distribute_module,     verify_tp_p...

[View in documentation](modeling_utils.py_docs.md)

### `repo_id`

Occurrences: 7

Context: ...             repository you want to push to with `repo_id` (will default to the name of `save_directory` in...

[View in documentation](modeling_utils.py_docs.md)

### `repo_name`

Occurrences: 2

Context: ...ences in the form:                   <namespace>/<repo_name>[@<revision>][:<kernel_name>]                  - ...

[View in documentation](modeling_utils.py_docs.md)

### `requested_attention`

Occurrences: 5

Context: ...on      def get_correct_attn_implementation(self, requested_attention: Optional[str], is_init_check: bool = False) -> s...

[View in documentation](modeling_utils.py_docs.md)

### `requested_implementation`

Occurrences: 7

Context: ...atch the corresponding value.         """         requested_implementation = (             attn_implementation             i...

[View in documentation](modeling_utils.py_docs.md)

### `requires_grad`

Occurrences: 5

Context: ...r param in total_parameters:             if param.requires_grad or not only_trainable:                 # For 4bit...

[View in documentation](modeling_utils.py_docs.md)

### `requires_grad_`

Occurrences: 3

Context: ..._grads(module, input, output):             output.requires_grad_(True)          self._require_grads_hook = self.ge...

[View in documentation](modeling_utils.py_docs.md)

### `reset_memory_hooks_state`

Occurrences: 3

Context: ...dule and can be reset to zero         with `model.reset_memory_hooks_state()`.         """         for module in self.module...

[View in documentation](modeling_utils.py_docs.md)

### `resize_position_embeddings`

Occurrences: 2

Context: ...d_lm_head.bias.data[:num_tokens_to_copy]      def resize_position_embeddings(self, new_num_position_embeddings: int):         ...

[View in documentation](modeling_utils.py_docs.md)

### `resize_token_embeddings`

Occurrences: 1

Context: ...)         return list(_no_split_modules)      def resize_token_embeddings(         self,         new_num_tokens: Optional[i...

[View in documentation](modeling_utils.py_docs.md)

### `resolved_archive_file`

Occurrences: 18

Context: ...ename = pretrained_model_name_or_path             resolved_archive_file = download_url(pretrained_model_name_or_path)    ...

[View in documentation](modeling_utils.py_docs.md)

### `restore_default_dtype`

Occurrences: 3

Context: ...finally:         _is_ds_init_called = False   def restore_default_dtype(func):     """     Decorator to restore the defau...

[View in documentation](modeling_utils.py_docs.md)

### `retrieve_modules_from_names`

Occurrences: 1

Context: ...hed_keys, disk_offload_index, error_msgs      def retrieve_modules_from_names(self, names, add_prefix=False, remove_prefix=Fals...

[View in documentation](modeling_utils.py_docs.md)

### `retrieved_modules`

Occurrences: 3

Context: ...ey) > 0 and key[-1].isdigit()}         )          retrieved_modules = []         # retrieve all modules that has at l...

[View in documentation](modeling_utils.py_docs.md)

### `return_buffers`

Occurrences: 3

Context: ...gs, **kwargs)      def get_memory_footprint(self, return_buffers=True):         r"""         Get the memory footpr...

[View in documentation](modeling_utils.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ..._dict = load_gguf_checkpoint(checkpoint_files[0], return_tensors=True, model_to_load=dummy_model)[                ...

[View in documentation](modeling_utils.py_docs.md)

### `return_unused_kwargs`

Occurrences: 1

Context: ...ned(                 config_path,                 return_unused_kwargs=True,                 gguf_file=gguf_file,       ...

[View in documentation](modeling_utils.py_docs.md)

### `revert_weight_conversion`

Occurrences: 2

Context: ...tConverter, convert_and_load_state_dict_in_model, revert_weight_conversion from .distributed import DistributedConfig from ....

[View in documentation](modeling_utils.py_docs.md)

### `rotary_emb`

Occurrences: 3

Context: ...  """         # Old checkpoints may have keys for rotary_emb.inv_freq forach layer, however we moved this buff...

[View in documentation](modeling_utils.py_docs.md)

### `safe_open`

Occurrences: 4

Context: ... packaging import version from safetensors import safe_open from safetensors.torch import save_file as safe_s...

[View in documentation](modeling_utils.py_docs.md)

### `safe_save_file`

Occurrences: 2

Context: ...e_open from safetensors.torch import save_file as safe_save_file from torch import Tensor, nn from torch.distribut...

[View in documentation](modeling_utils.py_docs.md)

### `safe_serialization`

Occurrences: 12

Context: ...                                "been saved with `safe_serialization=True` or do not set `use_safetensors=True`."     ...

[View in documentation](modeling_utils.py_docs.md)

### `safe_weights_name`

Occurrences: 2

Context: ...rt an auto conversion                             safe_weights_name = SAFE_WEIGHTS_INDEX_NAME if is_sharded else SAFE...

[View in documentation](modeling_utils.py_docs.md)

### `safetensors`

Occurrences: 28

Context: ...ct_into_shards from packaging import version from safetensors import safe_open from safetensors.torch import sa...

[View in documentation](modeling_utils.py_docs.md)

### `safetensors.torch`

Occurrences: 1

Context: ...rt version from safetensors import safe_open from safetensors.torch import save_file as safe_save_file from torch imp...

[View in documentation](modeling_utils.py_docs.md)

### `safetensors_conversion`

Occurrences: 1

Context: ...uantizers_utils import get_module_from_name from .safetensors_conversion import auto_conversion from .utils import (     A...

[View in documentation](modeling_utils.py_docs.md)

### `sample_shape`

Occurrences: 1

Context: ...kens :, :] = distribution.sample(                 sample_shape=(added_num_tokens,)             ).to(old_embeddin...

[View in documentation](modeling_utils.py_docs.md)

### `sanitize_kernel_mapping`

Occurrences: 1

Context: ...stered in the model                 kernel_config.sanitize_kernel_mapping(self)                  # This will create a compa...

[View in documentation](modeling_utils.py_docs.md)

### `save_config`

Occurrences: 3

Context: ... is not serializable."             )          if "save_config" in kwargs:             warnings.warn(           ...

[View in documentation](modeling_utils.py_docs.md)

### `save_directory`

Occurrences: 20

Context: ...)      def save_pretrained(         self,         save_directory: Union[str, os.PathLike],         is_main_process...

[View in documentation](modeling_utils.py_docs.md)

### `save_file`

Occurrences: 1

Context: ...rs import safe_open from safetensors.torch import save_file as safe_save_file from torch import Tensor, nn fr...

[View in documentation](modeling_utils.py_docs.md)

### `save_function`

Occurrences: 4

Context: ...       state_dict: Optional[dict] = None,         save_function: Callable = torch.save,         push_to_hub: bool...

[View in documentation](modeling_utils.py_docs.md)

### `save_index_file`

Occurrences: 5

Context: ... in {path_to_weights}")         else:             save_index_file = SAFE_WEIGHTS_INDEX_NAME if safe_serialization e...

[View in documentation](modeling_utils.py_docs.md)

### `save_original_format`

Occurrences: 3

Context: ...e,         save_peft_format: bool = True,         save_original_format: bool = False,  # TODO next PR will make it go to...

[View in documentation](modeling_utils.py_docs.md)

### `save_peft_format`

Occurrences: 4

Context: ...token: Optional[Union[str, bool]] = None,         save_peft_format: bool = True,         save_original_format: bool ...

[View in documentation](modeling_utils.py_docs.md)

### `save_pretrained`

Occurrences: 9

Context: ...t_checkpointing for m in self.modules())      def save_pretrained(         self,         save_directory: Union[str,...

[View in documentation](modeling_utils.py_docs.md)

### `saved`

Occurrences: 16

Context: ...                       "model. Make sure you have saved the model properly."                     ) from e...

[View in documentation](modeling_utils.py_docs.md)

### `saved_model`

Occurrences: 2

Context: ... # Model was saved using *save_pretrained('./test/saved_model/')* (for example purposes, not runnable).        ...

[View in documentation](modeling_utils.py_docs.md)

### `scaled_dot_product_attention`

Occurrences: 3

Context: ...ention implementation through torch.nn.functional.scaled_dot_product_attention yet."                 " Please request the suppor...

[View in documentation](modeling_utils.py_docs.md)

### `sdpa`

Occurrences: 11

Context: ...tation to use, including potential fallbacks from sdpa to eager, or from             None to sdpa (to po...

[View in documentation](modeling_utils.py_docs.md)

### `sdpa_attention`

Occurrences: 1

Context: ...eft import maybe_load_adapters from .integrations.sdpa_attention import sdpa_attention_forward from .integrations....

[View in documentation](modeling_utils.py_docs.md)

### `sdpa_attention_forward`

Occurrences: 2

Context: ...adapters from .integrations.sdpa_attention import sdpa_attention_forward from .integrations.sdpa_paged import sdpa_attenti...

[View in documentation](modeling_utils.py_docs.md)

### `sdpa_attention_paged_forward`

Occurrences: 2

Context: ...tion_forward from .integrations.sdpa_paged import sdpa_attention_paged_forward from .integrations.tensor_parallel import (     A...

[View in documentation](modeling_utils.py_docs.md)

### `sdpa_paged`

Occurrences: 1

Context: ... import sdpa_attention_forward from .integrations.sdpa_paged import sdpa_attention_paged_forward from .integra...

[View in documentation](modeling_utils.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...lso          come from `LlamaAttention` but from `self_attn` you can do this:           ```python          cl...

[View in documentation](modeling_utils.py_docs.md)

### `sep_token_id`

Occurrences: 4

Context: ...fig.pad_token_id)                 or (self.config.sep_token_id is not None and self.config.sep_token_id == self....

[View in documentation](modeling_utils.py_docs.md)

### `seq_ids`

Occurrences: 3

Context: ...     batch_size, seq_length = input_shape         seq_ids = torch.arange(seq_length, device=device)        ...

[View in documentation](modeling_utils.py_docs.md)

### `seq_length`

Occurrences: 7

Context: ...evice = attention_mask.device         batch_size, seq_length = input_shape         seq_ids = torch.arange(seq_...

[View in documentation](modeling_utils.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ...mber of         tokens (valid if `12 * d_model << sequence_length`) as laid out in [this         paper](https://hug...

[View in documentation](modeling_utils.py_docs.md)

### `set_adapter`

Occurrences: 1

Context: ...                   "by iteratively calling `model.set_adapter(adapter_name)` then `model.save_pretrained(...)`"...

[View in documentation](modeling_utils.py_docs.md)

### `set_attn_implementation`

Occurrences: 1

Context: ... existing models             return True      def set_attn_implementation(self, attn_implementation: Union[str, dict]):    ...

[View in documentation](modeling_utils.py_docs.md)

### `set_decoder`

Occurrences: 3

Context: ...s itself the decoder         return self      def set_decoder(self, decoder):         """         Symmetric set...

[View in documentation](modeling_utils.py_docs.md)

### `set_default_dtype`

Occurrences: 6

Context: ...rgs, **kwargs)         finally:             torch.set_default_dtype(old_dtype)      return _wrapper   def get_torch_c...

[View in documentation](modeling_utils.py_docs.md)

### `set_input_embeddings`

Occurrences: 4

Context: ...override in the subclass."             )      def set_input_embeddings(self, value: nn.Module):         """Fallback sett...

[View in documentation](modeling_utils.py_docs.md)

### `set_output_embeddings`

Occurrences: 2

Context: ... return None         return self.lm_head      def set_output_embeddings(self, new_embeddings):         """         Sets t...

[View in documentation](modeling_utils.py_docs.md)

### `set_quantized_state`

Occurrences: 2

Context: ...h.nn.init, name, init_func)   @contextmanager def set_quantized_state():     global _is_quantized     _is_quantized = T...

[View in documentation](modeling_utils.py_docs.md)

### `set_use_kernels`

Occurrences: 2

Context: ...weights()]          return init_contexts      def set_use_kernels(self, use_kernels, kernel_config):         if use...

[View in documentation](modeling_utils.py_docs.md)

### `set_zero3_state`

Occurrences: 3

Context: ...tails, refer to issue #34429. @contextmanager def set_zero3_state():     global _is_ds_init_called     _is_ds_init_...

[View in documentation](modeling_utils.py_docs.md)

### `shard_and_distribute_module`

Occurrences: 2

Context: ...s,     replace_state_dict_local_with_dtensor,     shard_and_distribute_module,     verify_tp_plan, ) from .loss.loss_utils impo...

[View in documentation](modeling_utils.py_docs.md)

### `shard_file`

Occurrences: 3

Context: ...ors, desc="Saving checkpoint shards")         for shard_file, tensors in filename_to_tensors:             shar...

[View in documentation](modeling_utils.py_docs.md)

### `shard_size`

Occurrences: 1

Context: .... Ensure that unallocated cpu memory exceeds the `shard_size` (5GB default)"                 )                ...

[View in documentation](modeling_utils.py_docs.md)

### `shard_state_dict`

Occurrences: 6

Context: ... # init state_dict for this shard                 shard_state_dict = dict.fromkeys(shard, "")                 for mo...

[View in documentation](modeling_utils.py_docs.md)

### `sharded_metadata`

Occurrences: 14

Context: ...checkpoint files if the checkpoint is sharded     sharded_metadata = None     if is_sharded:         checkpoint_file...

[View in documentation](modeling_utils.py_docs.md)

### `shared_names`

Occurrences: 5

Context: ...nsformers configuration do NOT match.             shared_names, disjoint_names = _find_disjoint(shared_ptrs.valu...

[View in documentation](modeling_utils.py_docs.md)

### `shared_ptrs`

Occurrences: 3

Context: ...tensor_storage(tensor)].append(name)              shared_ptrs = {ptr: names for ptr, names in ptrs.items() if l...

[View in documentation](modeling_utils.py_docs.md)

### `shared_tensors`

Occurrences: 6

Context: ...   last_stop = stop     disjoint_tensors = []     shared_tensors = []     for tensors in filtered_tensors:        ...

[View in documentation](modeling_utils.py_docs.md)

### `smart_apply`

Occurrences: 7

Context: ...     """         if not hasattr(torch.nn.Module, "smart_apply"):             # This function is equivalent to `...

[View in documentation](modeling_utils.py_docs.md)

### `smdistributed.modelparallel`

Occurrences: 2

Context: ...DTensor  if is_sagemaker_mp_enabled():     import smdistributed.modelparallel.torch as smp     from smdistributed.modelparallel...

[View in documentation](modeling_utils.py_docs.md)

### `smdistributed.modelparallel.torch`

Occurrences: 1

Context: ...DTensor  if is_sagemaker_mp_enabled():     import smdistributed.modelparallel.torch as smp     from smdistributed.modelparallel impor...

[View in documentation](modeling_utils.py_docs.md)

### `smp_to_hf`

Occurrences: 2

Context: ...    if IS_SAGEMAKER_MP_POST_1_10:             for smp_to_hf, _ in smp.state.module_manager.translate_function...

[View in documentation](modeling_utils.py_docs.md)

### `sort_keys`

Occurrences: 1

Context: ...            content = json.dumps(index, indent=2, sort_keys=True) + "\n"                 f.write(content)    ...

[View in documentation](modeling_utils.py_docs.md)

### `source_is_there`

Occurrences: 4

Context: ...     target_name = "^" + target_name              source_is_there = bool(missing_keys) and not re.search(          ...

[View in documentation](modeling_utils.py_docs.md)

### `source_n`

Occurrences: 3

Context: ...any target if regex                 for target_n, source_n in zip(target_params, cycle(source_params)):     ...

[View in documentation](modeling_utils.py_docs.md)

### `source_name`

Occurrences: 6

Context: ...plicate=False)         )         for target_name, source_name in mapping.items():             source_name = "^"...

[View in documentation](modeling_utils.py_docs.md)

### `source_params`

Occurrences: 5

Context: ...ys), flags=re.MULTILINE             )             source_params = sorted(filter(lambda x: re.search(source_name, ...

[View in documentation](modeling_utils.py_docs.md)

### `special_embeddings`

Occurrences: 1

Context: ...   # are appended to the module name, *e.g.* bert.special_embeddings.0         module_keys = module_keys.union(       ...

[View in documentation](modeling_utils.py_docs.md)

### `split_torch_state_dict_into_shards`

Occurrences: 2

Context: ...zipfile  import torch from huggingface_hub import split_torch_state_dict_into_shards from packaging import version from safetensors im...

[View in documentation](modeling_utils.py_docs.md)

### `state_dict`

Occurrences: 95

Context: ...     return last_dtype   def get_state_dict_dtype(state_dict):     """     Returns the first found floating dt...

[View in documentation](modeling_utils.py_docs.md)

### `state_dict_split`

Occurrences: 7

Context: ...e(".safetensors", "{suffix}.safetensors")         state_dict_split = split_torch_state_dict_into_shards(            ...

[View in documentation](modeling_utils.py_docs.md)

### `str_to_torch_dtype`

Occurrences: 6

Context: ...e is     return next(state_dict.values()).dtype   str_to_torch_dtype = {     "BOOL": torch.bool,     "U8": torch.uint8...

[View in documentation](modeling_utils.py_docs.md)

### `sub_config`

Occurrences: 6

Context: ...ey in config.sub_configs:                     if (sub_config := getattr(config, sub_config_key)) is not None: ...

[View in documentation](modeling_utils.py_docs.md)

### `sub_config_key`

Occurrences: 4

Context: ...         config.dtype = dtype                 for sub_config_key in config.sub_configs:                     if (su...

[View in documentation](modeling_utils.py_docs.md)

### `sub_configs`

Occurrences: 6

Context: ...type                 for sub_config_key in config.sub_configs:                     if (sub_config := getattr(co...

[View in documentation](modeling_utils.py_docs.md)

### `sub_implementation`

Occurrences: 11

Context: ...bmodule                 else:                     sub_implementation = requested_implementation                     if...

[View in documentation](modeling_utils.py_docs.md)

### `subconfig_key`

Occurrences: 8

Context: ...mplementation, dict):                         for subconfig_key in self.config.sub_configs:                      ...

[View in documentation](modeling_utils.py_docs.md)

### `such`

Occurrences: 4

Context: ...the model's         modules properly initialized (such as weight initialization).         """         # ...

[View in documentation](modeling_utils.py_docs.md)

### `supports`

Occurrences: 5

Context: ...ing_once(                 "Flash Attention 2 only supports torch.float16 and torch.bfloat16 dtypes, but"    ...

[View in documentation](modeling_utils.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 4

Context: ...he state_dict.     _tied_weights_keys = None      supports_gradient_checkpointing = False     _is_stateful = False      # Flash Att...

[View in documentation](modeling_utils.py_docs.md)

### `supports_pp_plan`

Occurrences: 1

Context: ...      return self._tp_size      @property     def supports_pp_plan(self):         if self._pp_plan is not None:     ...

[View in documentation](modeling_utils.py_docs.md)

### `supports_tp_plan`

Occurrences: 1

Context: ....warning_once(warn_string)      @property     def supports_tp_plan(self):         """         Returns whether the mo...

[View in documentation](modeling_utils.py_docs.md)

### `tags_kwargs`

Occurrences: 5

Context: ...s if self.model_tags is not None else []          tags_kwargs = kwargs.get("tags", [])         if isinstance(ta...

[View in documentation](modeling_utils.py_docs.md)

### `target_class`

Occurrences: 1

Context: ...              - Or an `OutputRecorder(...)` with `target_class`, optional `index`, and `layer_name`.           E...

[View in documentation](modeling_utils.py_docs.md)

### `target_is_not_there`

Occurrences: 2

Context: ...scard(target_n)             else:                 target_is_not_there = missing_keys and re.search(                    ...

[View in documentation](modeling_utils.py_docs.md)

### `target_is_there`

Occurrences: 1

Context: ...             f"source_is_there={source_is_there}, target_is_there={not target_is_not_there}, missing_keys={missing_...

[View in documentation](modeling_utils.py_docs.md)

### `target_n`

Occurrences: 5

Context: ...patch in many target if regex                 for target_n, source_n in zip(target_params, cycle(source_para...

[View in documentation](modeling_utils.py_docs.md)

### `target_name`

Occurrences: 6

Context: ...ers(remove_duplicate=False)         )         for target_name, source_name in mapping.items():             sour...

[View in documentation](modeling_utils.py_docs.md)

### `target_params`

Occurrences: 5

Context: ...e_name, x), top_level_params.keys()))             target_params = sorted(filter(lambda x: re.search(target_name, ...

[View in documentation](modeling_utils.py_docs.md)

### `tensor_parallel`

Occurrences: 1

Context: ...t sdpa_attention_paged_forward from .integrations.tensor_parallel import (     ALL_PARALLEL_STYLES,     _get_parame...

[View in documentation](modeling_utils.py_docs.md)

### `tensor_to_filename`

Occurrences: 1

Context: ...},                 "weight_map": state_dict_split.tensor_to_filename,             }          # Clean the folder from a...

[View in documentation](modeling_utils.py_docs.md)

### `test_model_weights_reload_no_missing_tied_weights`

Occurrences: 1

Context: ...          if missing_keys and source_is_there:  # test_model_weights_reload_no_missing_tied_weights                         missing_keys.discard(targ...

[View in documentation](modeling_utils.py_docs.md)

### `that`

Occurrences: 108

Context: ...manager was used -> we still check if the default that was potentially set is not cpu     if device_in_c...

[View in documentation](modeling_utils.py_docs.md)

### `this`

Occurrences: 117

Context: ...e, Version 2.0 (the "License"); # you may not use this file except in compliance with the License. # You...

[View in documentation](modeling_utils.py_docs.md)

### `those`

Occurrences: 7

Context: ...iant}. Use `variant=None` to load this model from those weights."                             )          ...

[View in documentation](modeling_utils.py_docs.md)

### `threading`

Occurrences: 1

Context: ...t partial, wraps from itertools import cycle from threading import Thread from typing import Any, Optional, T...

[View in documentation](modeling_utils.py_docs.md)

### `tie_encoder_decoder`

Occurrences: 3

Context: ...lf.config.tie_word_embeddings and not self.config.tie_encoder_decoder:             self.all_tied_weights_keys = {}     ...

[View in documentation](modeling_utils.py_docs.md)

### `tie_weights`

Occurrences: 5

Context: ...lf.smart_apply(self._initialize_weights)      def tie_weights(self, missing_keys: Optional[set[str]] = None):  ...

[View in documentation](modeling_utils.py_docs.md)

### `tie_weights_keys`

Occurrences: 1

Context: ...     f"There is an issue with your definition of `tie_weights_keys` for {source_name}:{target_name}. We found {sourc...

[View in documentation](modeling_utils.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...onfig is asking for it         if not self.config.tie_word_embeddings and not self.config.tie_encoder_decoder:         ...

[View in documentation](modeling_utils.py_docs.md)

### `tied_keys`

Occurrences: 2

Context: ... says to NOT tie, then it's empty)             if tied_keys := getattr(module, "all_tied_weights_keys", None)...

[View in documentation](modeling_utils.py_docs.md)

### `tied_param`

Occurrences: 2

Context: ...ning inits on them is very costly."""         for tied_param in self.all_tied_weights_keys.keys():            ...

[View in documentation](modeling_utils.py_docs.md)

### `tied_param_names`

Occurrences: 2

Context: ...    total_byte_count = defaultdict(lambda: 0)     tied_param_names = _get_tied_weight_keys(model)     for param_name...

[View in documentation](modeling_utils.py_docs.md)

### `tied_weight_keys`

Occurrences: 3

Context: ..._weight_keys(module: nn.Module) -> list[str]:     tied_weight_keys: list[str] = []     for name, submodule in module...

[View in documentation](modeling_utils.py_docs.md)

### `to_delete_names`

Occurrences: 4

Context: ...s(self))             error_names = []             to_delete_names = set()             for names in shared_ptrs.valu...

[View in documentation](modeling_utils.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ...l = torch.compile(self.__call__, **compile_config.to_dict())         return self._compiled_call      @class...

[View in documentation](modeling_utils.py_docs.md)

### `to_seq_length`

Occurrences: 1

Context: ... mask of dimensions [batch_size, from_seq_length, to_seq_length]         # ourselves in which case we just need t...

[View in documentation](modeling_utils.py_docs.md)

### `top_level_params`

Occurrences: 5

Context: ...# TODO let's pray this is not too slow :)         top_level_params = dict(self.named_parameters(remove_duplicate=Fal...

[View in documentation](modeling_utils.py_docs.md)

### `torch`

Occurrences: 222

Context: ...type_hints from zipfile import is_zipfile  import torch from huggingface_hub import split_torch_state_dic...

[View in documentation](modeling_utils.py_docs.md)

### `torch.distributed.tensor`

Occurrences: 1

Context: ...r_equal("2.5") if _is_dtensor_available:     from torch.distributed.tensor import DTensor  if is_sagemaker_mp_enabled():    ...

[View in documentation](modeling_utils.py_docs.md)

### `torch.distributions`

Occurrences: 2

Context: ... safe_save_file from torch import Tensor, nn from torch.distributions import constraints from torch.utils.checkpoint im...

[View in documentation](modeling_utils.py_docs.md)

### `torch.utils.checkpoint`

Occurrences: 2

Context: ... from torch.distributions import constraints from torch.utils.checkpoint import checkpoint  from . import initialization a...

[View in documentation](modeling_utils.py_docs.md)

### `torch_accelerator_module`

Occurrences: 5

Context: ...   if device.type in ["cuda", "xpu"]:             torch_accelerator_module = getattr(torch, device.type)             index =...

[View in documentation](modeling_utils.py_docs.md)

### `torch_device`

Occurrences: 2

Context: ...ecision via the `with torch.autocast(device_type='torch_device'):` decorator,"                 ' or load the mod...

[View in documentation](modeling_utils.py_docs.md)

### `torch_dtype`

Occurrences: 13

Context: ...in `from_pretrained`         # For BC on the old `torch_dtype`         dtype = kwargs.pop("dtype", config.dtype...

[View in documentation](modeling_utils.py_docs.md)

### `total_byte_count`

Occurrences: 3

Context: ...uted.is_initialized()         else None     )     total_byte_count = defaultdict(lambda: 0)     tied_param_names = _...

[View in documentation](modeling_utils.py_docs.md)

### `total_numel`

Occurrences: 4

Context: ...tal_parameters = list(self.parameters())          total_numel = []         is_loaded_in_4bit = getattr(self, "i...

[View in documentation](modeling_utils.py_docs.md)

### `total_parameters`

Occurrences: 4

Context: ...ule_type, nn.Embedding)             ]             total_parameters = [                 parameter for name, parameter...

[View in documentation](modeling_utils.py_docs.md)

### `tp_device`

Occurrences: 4

Context: ...is a single device for all parameters             tp_device = list(device_map.values())[0]             # This...

[View in documentation](modeling_utils.py_docs.md)

### `tp_plan`

Occurrences: 20

Context: ...model.language_model.layers.fc1     # by passing `tp_plan` to the init, it should be {"model.language_model...

[View in documentation](modeling_utils.py_docs.md)

### `tp_plan_regex`

Occurrences: 3

Context: ...p_plan = getattr(model, "_tp_plan", []) or []     tp_plan_regex = (         re.compile("|".join([re.escape(plan) ...

[View in documentation](modeling_utils.py_docs.md)

### `tp_size`

Occurrences: 10

Context: ...save_config")          # we need to check against tp_size, not tp_plan, as tp_plan is substituted to the cl...

[View in documentation](modeling_utils.py_docs.md)

### `train`

Occurrences: 6

Context: ...del.eval()` (Dropout modules are deactivated). To train         the model, you should first set it back i...

[View in documentation](modeling_utils.py_docs.md)

### `transformers`

Occurrences: 22

Context: ...           raise ValueError(                 "The transformers file in the config seems to be incorrect: it is n...

[View in documentation](modeling_utils.py_docs.md)

### `transformers.models.auto`

Occurrences: 1

Context: ... auto_class = auto_class.__name__          import transformers.models.auto as auto_module          if not hasattr(auto_modul...

[View in documentation](modeling_utils.py_docs.md)

### `transformers_explicit_filename`

Occurrences: 12

Context: ...ide this function, we need it to be passed in     transformers_explicit_filename: Optional[str] = None, ) -> tuple[Optional[list[s...

[View in documentation](modeling_utils.py_docs.md)

### `transformers_weights`

Occurrences: 1

Context: ...  transformers_explicit_filename=getattr(config, "transformers_weights", None),         )          is_quantized = hf_qua...

[View in documentation](modeling_utils.py_docs.md)

### `translate_functions`

Occurrences: 1

Context: ...     for smp_to_hf, _ in smp.state.module_manager.translate_functions:                 state_dict = smp_to_hf(state_dic...

[View in documentation](modeling_utils.py_docs.md)

### `trunc_normal_`

Occurrences: 2

Context: ...it.uniform_,     "normal_": nn.init.normal_,     "trunc_normal_": nn.init.trunc_normal_,     "constant_": nn.init...

[View in documentation](modeling_utils.py_docs.md)

### `trust_remote_code`

Occurrences: 5

Context: ...nctions."                 "\n  - If you're using `trust_remote_code=True`, you can get rid of this warning by loading...

[View in documentation](modeling_utils.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ls import cycle from threading import Thread from typing import Any, Optional, TypeVar, Union, get_type_hi...

[View in documentation](modeling_utils.py_docs.md)

### `unexpected_keys`

Occurrences: 15

Context: ...eight initialization         model, missing_keys, unexpected_keys, mismatched_keys, offload_index, error_msgs = cls...

[View in documentation](modeling_utils.py_docs.md)

### `unexpected_patterns`

Occurrences: 3

Context: ...elf._keys_to_ignore_on_load_missing or []         unexpected_patterns = (self._keys_to_ignore_on_load_unexpected or [])...

[View in documentation](modeling_utils.py_docs.md)

### `unused_memory`

Occurrences: 2

Context: ...y, we can skip/reduce the allocation.             unused_memory = torch_accelerator_module.memory_reserved(      ...

[View in documentation](modeling_utils.py_docs.md)

### `unwrap_model`

Occurrences: 3

Context: ...sing distributed training         model_to_save = unwrap_model(self)         # save the string version of dtype ...

[View in documentation](modeling_utils.py_docs.md)

### `usage_guides`

Occurrences: 1

Context: ...       map](https://hf.co/docs/accelerate/main/en/usage_guides/big_modeling#designing-a-device-map).            ...

[View in documentation](modeling_utils.py_docs.md)

### `use_alibi`

Occurrences: 1

Context: ....config, "alibi", False) or getattr(self.config, "use_alibi", False):             raise ValueError("Model is ...

[View in documentation](modeling_utils.py_docs.md)

### `use_kernel_mapping`

Occurrences: 2

Context: ...                )             from kernels import use_kernel_mapping              from .integrations.hub_kernels impor...

[View in documentation](modeling_utils.py_docs.md)

### `use_kernels`

Occurrences: 21

Context: ...turn init_contexts      def set_use_kernels(self, use_kernels, kernel_config):         if use_kernels:         ...

[View in documentation](modeling_utils.py_docs.md)

### `use_reentrant`

Occurrences: 1

Context: ...ne:             gradient_checkpointing_kwargs = {"use_reentrant": True}          gradient_checkpointing_func = fu...

[View in documentation](modeling_utils.py_docs.md)

### `use_safetensors`

Occurrences: 13

Context: ... Optional[str],     gguf_file: Optional[str],     use_safetensors: Optional[bool],     download_kwargs: DownloadKwa...

[View in documentation](modeling_utils.py_docs.md)

### `user_agent`

Occurrences: 14

Context: ...l[bool],     download_kwargs: DownloadKwargs,     user_agent: dict,     is_remote_code: bool,  # Because we ca...

[View in documentation](modeling_utils.py_docs.md)

### `using_pipeline`

Occurrences: 1

Context: ...rom_pipeline is not None:             user_agent["using_pipeline"] = from_pipeline          # Load config if we do...

[View in documentation](modeling_utils.py_docs.md)

### `valid_keys`

Occurrences: 3

Context: ...ention not in ["eager"] + ALL_ATTENTION_FUNCTIONS.valid_keys():             message = (                 f'Spec...

[View in documentation](modeling_utils.py_docs.md)

### `verify_tp_plan`

Occurrences: 2

Context: ...ith_dtensor,     shard_and_distribute_module,     verify_tp_plan, ) from .loss.loss_utils import LOSS_MAPPING from...

[View in documentation](modeling_utils.py_docs.md)

### `version`

Occurrences: 27

Context: ...orch_state_dict_into_shards from packaging import version from safetensors import safe_open from safetensor...

[View in documentation](modeling_utils.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ... matrix of the model if `new_num_tokens != config.vocab_size`.          Takes care of tying weights embeddings...

[View in documentation](modeling_utils.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...")          cls._auto_class = auto_class      def warn_if_padding_and_no_attention_mask(self, input_ids, attention_mask):         """    ...

[View in documentation](modeling_utils.py_docs.md)

### `warn_string`

Occurrences: 3

Context: ...ad_token_id in input_ids[:, [-1, 0]]:             warn_string = (                 "We strongly recommend passin...

[View in documentation](modeling_utils.py_docs.md)

### `warning_once`

Occurrences: 16

Context: ...ch_dtype", None)) is not None:             logger.warning_once("`torch_dtype` is deprecated! Use `dtype` instead...

[View in documentation](modeling_utils.py_docs.md)

### `warnings`

Occurrences: 13

Context: ...import json import os import re import sys import warnings from abc import abstractmethod from collections i...

[View in documentation](modeling_utils.py_docs.md)

### `warnings_issued`

Occurrences: 5

Context: ...tokens.         """         if not hasattr(self, "warnings_issued"):             self.warnings_issued = {}         ...

[View in documentation](modeling_utils.py_docs.md)

### `weight_conversions`

Occurrences: 7

Context: ..._map, weights_only, user_agent         )          weight_conversions: Optional[list[WeightConverter]] = None         m...

[View in documentation](modeling_utils.py_docs.md)

### `weight_map`

Occurrences: 2

Context: ...), **state_dict_split.metadata},                 "weight_map": state_dict_split.tensor_to_filename,           ...

[View in documentation](modeling_utils.py_docs.md)

### `weight_mapping`

Occurrences: 3

Context: ...           weights_only=weights_only,             weight_mapping=weight_conversions,         )          model.eval...

[View in documentation](modeling_utils.py_docs.md)

### `weight_shape`

Occurrences: 2

Context: ...hasattr(output_embeddings, "weight"):             weight_shape = output_embeddings.weight.shape             outp...

[View in documentation](modeling_utils.py_docs.md)

### `weights`

Occurrences: 69

Context: ...rror):             raise OSError(f"Unable to load weights from pytorch checkpoint file '{checkpoint_file}'....

[View in documentation](modeling_utils.py_docs.md)

### `weights_name`

Occurrences: 11

Context: ...r}, strict=False, assign=True)   def _add_variant(weights_name: str, variant: Optional[str] = None) -> str:     ...

[View in documentation](modeling_utils.py_docs.md)

### `weights_no_suffix`

Occurrences: 2

Context: ...ed settings to avoid race conditions.             weights_no_suffix = weights_name.replace(".bin", "").replace(".safe...

[View in documentation](modeling_utils.py_docs.md)

### `weights_only`

Occurrences: 17

Context: ...: Optional[Union[str, torch.device]] = "cpu",     weights_only: bool = True, ):     """     Reads a `safetensor`...

[View in documentation](modeling_utils.py_docs.md)

### `with`

Occurrences: 142

Context: ... # you may not use this file except in compliance with the License. # You may obtain a copy of the Licen...

[View in documentation](modeling_utils.py_docs.md)

### `within`

Occurrences: 2

Context: ....         """         # when we init a model from within another model (e.g. VLMs) and dispatch on FA2    ...

[View in documentation](modeling_utils.py_docs.md)

### `xavier_normal`

Occurrences: 2

Context: ...   "xavier_uniform": nn.init.xavier_uniform,     "xavier_normal": nn.init.xavier_normal,     "kaiming_uniform": n...

[View in documentation](modeling_utils.py_docs.md)

### `xavier_normal_`

Occurrences: 2

Context: ... "xavier_uniform_": nn.init.xavier_uniform_,     "xavier_normal_": nn.init.xavier_normal_,     "kaiming_uniform_":...

[View in documentation](modeling_utils.py_docs.md)

### `xavier_uniform`

Occurrences: 2

Context: ....init.uniform,     "normal": nn.init.normal,     "xavier_uniform": nn.init.xavier_uniform,     "xavier_normal": nn...

[View in documentation](modeling_utils.py_docs.md)

### `xavier_uniform_`

Occurrences: 2

Context: ...normal_,     "constant_": nn.init.constant_,     "xavier_uniform_": nn.init.xavier_uniform_,     "xavier_normal_": ...

[View in documentation](modeling_utils.py_docs.md)

### `zipfile`

Occurrences: 2

Context: ...ny, Optional, TypeVar, Union, get_type_hints from zipfile import is_zipfile  import torch from huggingface_...

[View in documentation](modeling_utils.py_docs.md)

