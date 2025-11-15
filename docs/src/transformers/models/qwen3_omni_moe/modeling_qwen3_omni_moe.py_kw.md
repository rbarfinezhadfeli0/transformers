# Keywords: modeling_qwen3_omni_moe.py

**File**: `src/transformers/models/qwen3_omni_moe/modeling_qwen3_omni_moe.py`
**Keywords extracted**: 729

---

## Keyword Index

### `ACT2FN`

Occurrences: 11

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 6

Context: ...dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `AssertionError`

Occurrences: 1

Context: ... continue             else:                 raise AssertionError("Expect role id after <|im_start|> (assistant, us...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `BaseModelOutput`

Occurrences: 2

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPast,     CausalLMOutputW...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 10

Context: ...odeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPast,     CausalLMOutputWithPast,     MoeCausalLMOutpu...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `BytesIO`

Occurrences: 2

Context: ...le:          ```python         >>> from io import BytesIO         >>> from urllib.request import urlopen   ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Cache`

Occurrences: 11

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Callable`

Occurrences: 8

Context: ...License.  import math from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `DeepStack`

Occurrences: 4

Context: ...hinker, "         "not a pure text-only model, as DeepStack integrates visual features into the early hidden ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `DynamicCache`

Occurrences: 5

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 6

Context: ...ask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `FloatTensor`

Occurrences: 20

Context: ..."         Args:             hidden_states (`torch.FloatTensor`): input to the layer of shape `(batch, seq_len, ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `GenerationMixin`

Occurrences: 5

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...integrations import use_kernel_forward_fr...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 7

Context: ...ashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...pyright 2025 The Qwen team, Alibaba Group and the HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `LayerNorm`

Occurrences: 7

Context: ...on(config)         self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.dropout = config.dro...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `LongTensor`

Occurrences: 59

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         image_grid_thw: Optional[torch.L...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `ModuleList`

Occurrences: 15

Context: ...ce_positions, embed_dim)         self.layers = nn.ModuleList([Qwen3OmniMoeAudioEncoderLayer(config) for _ in r...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `MoeModelOutputWithPast`

Occurrences: 2

Context: ...utputWithPast,     MoeCausalLMOutputWithPast,     MoeModelOutputWithPast, ) from ...modeling_rope_utils import ROPE_INIT_F...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `NotImplementedError`

Occurrences: 2

Context: ...     if speaker_id is None:                 raise NotImplementedError(f"Speaker {speaker} not implemented")            ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Optional`

Occurrences: 104

Context: ...m dataclasses import dataclass from typing import Optional, Union  import numpy as np import torch from torc...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `OutputRecorder`

Occurrences: 6

Context: ...ng, can_return_tuple from ...utils.generic import OutputRecorder, TransformersKwargs, check_model_inputs from .con...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Parameter`

Occurrences: 15

Context: ...t torch from torch import nn from torch.nn import Parameter from torch.nn import functional as F  from ... im...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `PreTrainedConfig`

Occurrences: 2

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `PreTrainedModel`

Occurrences: 3

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `PretrainedModel`

Occurrences: 1

Context: ...on_step + 1,         )      # Should inherit from PretrainedModel, but cannot inherit multiple classes in modular  ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeAudioAttention`

Occurrences: 2

Context: ...s()      return attn_output, attn_weights   class Qwen3OmniMoeAudioAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeAudioEncoder`

Occurrences: 2

Context: ...`Qwen3OmniMoeAudioEncoderLayer`].     """ ) class Qwen3OmniMoeAudioEncoder(Qwen3OmniMoePreTrainedModel):     config: Qwen3Om...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeAudioEncoderLayer`

Occurrences: 5

Context: ...(attn_output)          return attn_output   class Qwen3OmniMoeAudioEncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeCausalConvNet`

Occurrences: 6

Context: ..."] = residual_codes         return inputs   class Qwen3OmniMoeCausalConvNet(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeCausalTransConvNet`

Occurrences: 3

Context: ...turn self.conv(hidden_state).contiguous()   class Qwen3OmniMoeCausalTransConvNet(nn.Module):     def __init__(self, in_channels, o...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeCode2Wav`

Occurrences: 3

Context: ...den = block(hidden)         return hidden   class Qwen3OmniMoeCode2Wav(Qwen3OmniMoePreTrainedModel):     input_modalitie...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeCode2WavAttention`

Occurrences: 3

Context: ...dden_states          return hidden_states   class Qwen3OmniMoeCode2WavAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeCode2WavDecoderBlock`

Occurrences: 3

Context: ...e)         return hidden_state + residual   class Qwen3OmniMoeCode2WavDecoderBlock(Qwen3OmniMoePreTrainedModel):     def __init__(se...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeCode2WavDecoderResidualUnit`

Occurrences: 2

Context: ...2         )          return hidden_states   class Qwen3OmniMoeCode2WavDecoderResidualUnit(nn.Module):     def __init__(self, dim: int = 16,...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeCode2WavLayerScale`

Occurrences: 3

Context: ...ght.shape)}, eps={self.variance_epsilon}"   class Qwen3OmniMoeCode2WavLayerScale(nn.Module):     """Layer scale from [Touvron et a...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeCode2WavMlp`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class Qwen3OmniMoeCode2WavMlp(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeCode2WavRMSNorm`

Occurrences: 4

Context: ...j   @use_kernel_forward_from_hub("RMSNorm") class Qwen3OmniMoeCode2WavRMSNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeCode2WavTransformerLayer`

Occurrences: 3

Context: ...ch.Tensor):         return self.scale * x   class Qwen3OmniMoeCode2WavTransformerLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeCode2WavTransformerModel`

Occurrences: 3

Context: ...     return hidden_states   @auto_docstring class Qwen3OmniMoeCode2WavTransformerModel(Qwen3OmniMoePreTrainedModel):     _can_record_out...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeConvNeXtBlock`

Occurrences: 2

Context: ...         return hidden_state.contiguous()   class Qwen3OmniMoeConvNeXtBlock(nn.Module):     def __init__(self, dim: int):    ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeForConditionalGeneration`

Occurrences: 2

Context: ...ex         return torch.cat(wavs, dim=-1)   class Qwen3OmniMoeForConditionalGeneration(Qwen3OmniMoePreTrainedModel, GenerationMixin):   ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeMLP`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class Qwen3OmniMoeMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoePreTrainedModel`

Occurrences: 13

Context: ...MoeVisionEncoderConfig, )   @auto_docstring class Qwen3OmniMoePreTrainedModel(PreTrainedModel):     config: Qwen3OmniMoeConfig ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoePreTrainedModelForConditionalGeneration`

Occurrences: 5

Context: ...hs // 100) * 13     return output_lengths   class Qwen3OmniMoePreTrainedModelForConditionalGeneration(Qwen3OmniMoePreTrainedModel):     input_modalitie...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeProcessor`

Occurrences: 2

Context: ..._vision_info         >>> from transformers import Qwen3OmniMoeProcessor, Qwen3OmniMoeThinkerForConditionalGeneration     ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeRMSNorm`

Occurrences: 8

Context: ...e   @use_kernel_forward_from_hub("RMSNorm") class Qwen3OmniMoeRMSNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeRotaryEmbedding`

Occurrences: 3

Context: ...idden_states         return hidden_states   class Qwen3OmniMoeRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeTalkerCodePredictorAttention`

Occurrences: 4

Context: ...ght.shape)}, eps={self.variance_epsilon}"   class Qwen3OmniMoeTalkerCodePredictorAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeTalkerCodePredictorDecoderLayer`

Occurrences: 4

Context: ...self.up_proj(x))         return down_proj   class Qwen3OmniMoeTalkerCodePredictorDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeTalkerCodePredictorModel`

Occurrences: 3

Context: ...e), sin.to(dtype=x.dtype)   @auto_docstring class Qwen3OmniMoeTalkerCodePredictorModel(Qwen3OmniMoePreTrainedModel):     config_class = ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeTalkerCodePredictorModelForConditionalGeneration`

Occurrences: 4

Context: ...turn self.codec_embedding   @auto_docstring class Qwen3OmniMoeTalkerCodePredictorModelForConditionalGeneration(Qwen3OmniMoePreTrainedModel, GenerationMixin):   ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeTalkerDecoderLayer`

Occurrences: 4

Context: ... hidden_dim)         return expert_output   class Qwen3OmniMoeTalkerDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeTalkerForConditionalGeneration`

Occurrences: 3

Context: ...turn self.codec_embedding   @auto_docstring class Qwen3OmniMoeTalkerForConditionalGeneration(Qwen3OmniMoeThinkerTextPreTrainedModel, Generatio...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeTalkerModel`

Occurrences: 3

Context: ...ures into the early hidden states."     ) ) class Qwen3OmniMoeTalkerModel(Qwen3OmniMoePreTrainedModel):     config: Qwen3Om...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeTalkerResizeMLP`

Occurrences: 3

Context: ...res"] = None          return model_inputs   class Qwen3OmniMoeTalkerResizeMLP(nn.Module):     def __init__(self, config: Qwen3O...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeTalkerRotaryEmbedding`

Occurrences: 2

Context: ...    generation_step: Optional[int] = None   class Qwen3OmniMoeTalkerRotaryEmbedding(Qwen3OmniMoeThinkerTextRotaryEmbedding):     pass...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeTalkerTextExperts`

Occurrences: 2

Context: ...self.up_proj(x))         return down_proj   class Qwen3OmniMoeTalkerTextExperts(nn.Module):     """Collection of expert weights s...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeTalkerTextMLP`

Occurrences: 2

Context: ...iMoeThinkerTextRotaryEmbedding):     pass   class Qwen3OmniMoeTalkerTextMLP(nn.Module):     def __init__(self, config, interm...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeTalkerTextSparseMoeBlock`

Occurrences: 4

Context: ...     return router_scores, router_indices   class Qwen3OmniMoeTalkerTextSparseMoeBlock(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeTalkerTextTopKRouter`

Occurrences: 2

Context: ...ype))          return final_hidden_states   class Qwen3OmniMoeTalkerTextTopKRouter(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeTextRMSNorm`

Occurrences: 4

Context: ...)   @use_kernel_forward_from_hub("RMSNorm") class Qwen3OmniMoeTextRMSNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeThinkerForConditionalGeneration`

Occurrences: 5

Context: ...io backbone and a language model.     """ ) class Qwen3OmniMoeThinkerForConditionalGeneration(     Qwen3OmniMoePreTrainedModelForConditionalGen...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeThinkerTextAttention`

Occurrences: 8

Context: ...alf(k) * sin)     return q_embed, k_embed   class Qwen3OmniMoeThinkerTextAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeThinkerTextDecoderLayer`

Occurrences: 8

Context: ...self.up_proj(x))         return down_proj   class Qwen3OmniMoeThinkerTextDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeThinkerTextExperts`

Occurrences: 3

Context: ...eqs[dim, ..., idx]         return freqs_t   class Qwen3OmniMoeThinkerTextExperts(nn.Module):     """     ModuleList of experts.   ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeThinkerTextMLP`

Occurrences: 3

Context: ...         return attn_output, attn_weights   class Qwen3OmniMoeThinkerTextMLP(nn.Module):     def __init__(self, config, interm...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeThinkerTextModel`

Occurrences: 3

Context: ...ures into the early hidden states."     ) ) class Qwen3OmniMoeThinkerTextModel(Qwen3OmniMoePreTrainedModel):     config: Qwen3Om...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeThinkerTextPreTrainedModel`

Occurrences: 3

Context: ...     return hidden_states   @auto_docstring class Qwen3OmniMoeThinkerTextPreTrainedModel(PreTrainedModel):     config = Qwen3OmniMoeTextCo...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeThinkerTextRMSNorm`

Occurrences: 8

Context: ...)   @use_kernel_forward_from_hub("RMSNorm") class Qwen3OmniMoeThinkerTextRMSNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeThinkerTextRotaryEmbedding`

Occurrences: 3

Context: ...st(self):         return self.merger_list   class Qwen3OmniMoeThinkerTextRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeThinkerTextSparseMoeBlock`

Occurrences: 6

Context: ...g.initializer_range         if isinstance(module, Qwen3OmniMoeThinkerTextSparseMoeBlock):             init.normal_(module.experts.gate_up...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeThinkerTextTopKRouter`

Occurrences: 4

Context: ...ype))          return final_hidden_states   class Qwen3OmniMoeThinkerTextTopKRouter(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeVisionAttention`

Occurrences: 2

Context: ...orig_k_dtype)     return q_embed, k_embed   class Qwen3OmniMoeVisionAttention(nn.Module):     def __init__(self, config: Qwen3O...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeVisionBlock`

Occurrences: 4

Context: ..._no_split_modules = ["Qwen3OmniMoeDecoderLayer", "Qwen3OmniMoeVisionBlock"]     _skip_keys_device_placement = "past_key_val...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeVisionEncoder`

Occurrences: 2

Context: ...den_states))         return hidden_states   class Qwen3OmniMoeVisionEncoder(Qwen3OmniMoePreTrainedModel):     config: Qwen3Om...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeVisionMLP`

Occurrences: 2

Context: ...den = layer(hidden)         return hidden   class Qwen3OmniMoeVisionMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeVisionPatchEmbed`

Occurrences: 2

Context: ...lf.act_fn(self.linear_fc1(hidden_state)))   class Qwen3OmniMoeVisionPatchEmbed(nn.Module):     def __init__(self, config) -> Non...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeVisionPatchMerger`

Occurrences: 3

Context: ...j(attn_output)         return attn_output   class Qwen3OmniMoeVisionPatchMerger(nn.Module):     def __init__(self, config: Qwen3O...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeVisionRotaryEmbedding`

Occurrences: 2

Context: ...f.embed_dim)         return hidden_states   class Qwen3OmniMoeVisionRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `ROPE_INIT_FUNCTIONS`

Occurrences: 3

Context: ...putWithPast, ) from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils impor...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `SinusoidsPositionEmbedding`

Occurrences: 3

Context: ... (hidden_states,)          return outputs   class SinusoidsPositionEmbedding(nn.Module):     def __init__(self, length, channe...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `SnakeBeta`

Occurrences: 6

Context: ..._values if use_cache else None,         )   class SnakeBeta(nn.Module):     """     A modified Snake function...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `TransformersKwargs`

Occurrences: 5

Context: ...uple from ...utils.generic import OutputRecorder, TransformersKwargs, check_model_inputs from .configuration_qwen3_omn...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `Unpack`

Occurrences: 10

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import auto_docstring, can_return_t...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `ValueError`

Occurrences: 11

Context: ...f.num_heads) != self.embed_dim:             raise ValueError(                 f"embed_dim must be divisible by...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `__init__`

Occurrences: 102

Context: ...rom 'Attention Is All You Need' paper"""      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `_deepstack_process`

Occurrences: 4

Context: ...al_embeds)):                 hidden_states = self._deepstack_process(                     hidden_states,              ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `_freeze_parameters`

Occurrences: 1

Context: ...inal processing         self.post_init()      def _freeze_parameters(self):         for param in self.parameters():   ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `_get_extra_padding_for_conv1d`

Occurrences: 2

Context: ...padding = self.kernel_size - self.stride      def _get_extra_padding_for_conv1d(self, hidden_state: torch.Tensor) -> int:        ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `_get_feat_extract_output_lengths`

Occurrences: 6

Context: ...l_(module.router.weight, mean=0.0, std=std)   def _get_feat_extract_output_lengths(input_lengths):     """     Computes the output l...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `_get_talker_assistant_parts`

Occurrences: 2

Context: ...t_hidden         return user_talker_part      def _get_talker_assistant_parts(         self, im_start_index, segment_end_index,...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `_get_talker_user_parts`

Occurrences: 2

Context: ...code2wav         self.has_talker = False      def _get_talker_user_parts(         self, im_start_index, segment_end_index,...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `_init_weights`

Occurrences: 4

Context: ...tion_backend = True      @torch.no_grad()     def _init_weights(self, module):         super()._init_weights(modu...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `_iter`

Occurrences: 2

Context: ...hunk in `token_indices`.         """          def _iter():             i, start_idx = 0, 0  # skip bos to...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `_prepare_4d_causal_attention_mask_with_cache_position`

Occurrences: 1

Context: ...es = ["image", "video", "audio", "text"]      def _prepare_4d_causal_attention_mask_with_cache_position(         self,         attention_mask: torch.Tens...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `_prepare_attention_mask`

Occurrences: 1

Context: ...: nn.Module):         self.conv1 = value      def _prepare_attention_mask(self, inputs_tensor: torch.Tensor, cu_seqlens: to...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `_update_model_kwargs_for_generation`

Occurrences: 4

Context: ...return self.model.get_input_embeddings()      def _update_model_kwargs_for_generation(self, outputs, model_kwargs, is_encoder_decoder=F...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `accept_hidden_layer`

Occurrences: 2

Context: ...          hidden_states[self.config.talker_config.accept_hidden_layer]                 for hidden_states in thinker_res...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `act_fn`

Occurrences: 16

Context: ...e_size, self.hidden_size, bias=True)         self.act_fn = ACT2FN[config.hidden_act]      def forward(self...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `activation_dropout`

Occurrences: 2

Context: ...= ACT2FN[config.activation_function]         self.activation_dropout = config.activation_dropout         self.fc1 = nn...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...       self.dropout = config.dropout         self.activation_fn = ACT2FN[config.activation_function]         self...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `activation_function`

Occurrences: 2

Context: ...ropout         self.activation_fn = ACT2FN[config.activation_function]         self.activation_dropout = config.activat...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...ext = processor.apply_chat_template(conversation, add_generation_prompt=True, tokenize=False)         >>> audios = [ libr...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `aftercnn_lens`

Occurrences: 5

Context: ...nput_features,         feature_lens=None,         aftercnn_lens=None,     ):         r"""         feature_lens (`...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ...  ]},         >>> ]          >>> text = processor.apply_chat_template(conversation, add_generation_prompt=True, tokeniz...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `apply_interleaved_mrope`

Occurrences: 2

Context: ...float()).transpose(2, 3)             freqs = self.apply_interleaved_mrope(freqs, self.mrope_section)             emb = torc...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 4

Context: ...eight.shape)}, eps={self.variance_epsilon}"   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `apply_rotary_pos_emb_vision`

Occurrences: 2

Context: ... :]     return torch.cat((-x2, x1), dim=-1)   def apply_rotary_pos_emb_vision(     q: torch.Tensor, k: torch.Tensor, cos: torch...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `assistant_codec_hidden`

Occurrences: 2

Context: ...,             dtype=torch.long,         )         assistant_codec_hidden = torch.cat(             (                 torch....

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `assistant_hidden`

Occurrences: 4

Context: ...mbed, tts_bos_embed, tts_eos_embed     ):         assistant_hidden = self.talker.text_projection(thinker_embed[:, im...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `assistant_text_hidden`

Occurrences: 4

Context: ...tts_pad_embed.device         )  # [1 t d]         assistant_text_hidden = torch.cat(             (                 assist...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `assistant_token_id`

Occurrences: 2

Context: ...r now)             elif role_token == self.config.assistant_token_id and i == len(im_start_indexes) - 2:              ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `attention_bias`

Occurrences: 12

Context: ....num_attention_heads * self.head_dim, bias=config.attention_bias         )         self.k_proj = nn.Linear(       ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `attention_dropout`

Occurrences: 15

Context: ...der_attention_heads         self.dropout = config.attention_dropout         self.head_dim = self.embed_dim // self.nu...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `attention_factor`

Occurrences: 4

Context: ...idden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `attention_interface`

Occurrences: 16

Context: ...(cu_seqlens[1:] - cu_seqlens[:-1]).max()          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `attention_mask`

Occurrences: 109

Context: ...n_mask_with_cache_position(         self,         attention_mask: torch.Tensor,         sequence_length: int,     ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `attention_scaling`

Occurrences: 6

Context: ..._FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = rope_init_fn(self.config, device)          self...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `attention_type`

Occurrences: 4

Context: ...idden_size, eps=config.rms_norm_eps)         self.attention_type = config.layer_types[layer_idx]      def forward(...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...eckpointingLayer):     def __init__(self, config, attn_implementation: str = "sdpa") -> None:         super().__init__(...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `attn_output`

Occurrences: 35

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `attn_outputs`

Occurrences: 2

Context: ..._states, value_states)             ]              attn_outputs = [                 attention_interface(         ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `attn_weights`

Occurrences: 15

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `audio_config`

Occurrences: 1

Context: ...er = Qwen3OmniMoeAudioEncoder._from_config(config.audio_config)         self.visual = Qwen3OmniMoeVisionEncoder....

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `audio_data_index`

Occurrences: 8

Context: ...      )                         video_data_index, audio_data_index = 0, 0                         while (           ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `audio_feature_lengths`

Occurrences: 17

Context: ..._mask: Optional[torch.LongTensor] = None,         audio_feature_lengths: Optional[torch.LongTensor] = None,     ):       ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `audio_features`

Occurrences: 6

Context: ...     feature_lens=feature_lens,         )         audio_features = audio_outputs.last_hidden_state          return...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `audio_idx`

Occurrences: 5

Context: ...,             )             image_idx, video_idx, audio_idx = 0, 0, 0             for i, input_ids in enumera...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `audio_len`

Occurrences: 6

Context: ...min_ed == ed_audio_start:                         audio_len = _get_feat_extract_output_lengths(audio_seqlens[...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `audio_llm_pos_ids`

Occurrences: 7

Context: ...audio_seqlens[audio_idx])                         audio_llm_pos_ids = torch.arange(audio_len).view(1, -1).expand(3, -...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `audio_mask`

Occurrences: 2

Context: ...ds.device, inputs_embeds.dtype)             _, _, audio_mask = self.get_placeholder_mask(input_ids, inputs_emb...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `audio_nums`

Occurrences: 5

Context: ..._mask[i]]                 image_nums, video_nums, audio_nums = 0, 0, 0                 vision_start_indices = ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `audio_outputs`

Occurrences: 2

Context: ... None else feature_attention_mask.sum(-1)         audio_outputs = self.audio_tower(             input_features,  ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `audio_seqlens`

Occurrences: 6

Context: ...        use_audio_in_video: bool = False,         audio_seqlens: Optional[torch.LongTensor] = None,         secon...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `audio_start_token_id`

Occurrences: 5

Context: ...en_id = self.config.vision_start_token_id         audio_start_token_id = self.config.audio_start_token_id         positi...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `audio_token_id`

Occurrences: 6

Context: ...deo_token_id = self.config.video_token_id         audio_token_id = self.config.audio_token_id         vision_start...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `audio_tower`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.audio_tower = Qwen3OmniMoeAudioEncoder._from_config(config.au...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `audio_url`

Occurrences: 2

Context: ...jpg"},         >>>             {"type": "audio", "audio_url": "https://qianwen-res.oss-cn-beijing.aliyuncs.co...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `auto_docstring`

Occurrences: 19

Context: ...ocessing_utils import Unpack from ...utils import auto_docstring, can_return_tuple from ...utils.generic import Ou...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `aux_loss`

Occurrences: 10

Context: ...t_text_config().vocab_size             )          aux_loss = None         if output_router_logits:          ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `base_h`

Occurrences: 3

Context: ...          dw = w_idxs - w_idxs_floor              base_h = h_idxs_floor * self.num_grid_per_side          ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `base_h_ceil`

Occurrences: 3

Context: ...h_idxs_floor * self.num_grid_per_side             base_h_ceil = h_idxs_ceil * self.num_grid_per_side           ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `base_model_prefix`

Occurrences: 7

Context: ...TrainedModel):     config: Qwen3OmniMoeConfig     base_model_prefix = "model"     input_modalities = ["image", "video...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...t_ids.size(1):]          >>> response = processor.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `batch_first`

Occurrences: 2

Context: ...d_feature = nn.utils.rnn.pad_sequence(chunk_list, batch_first=True).transpose(1, 2)         feature_lens_after_...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `batch_mask`

Occurrences: 3

Context: ... device=tensor_list[0].device,         )          batch_mask = torch.zeros(             (len(tensor_len), max_...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `batch_mask_after_cnn`

Occurrences: 3

Context: ..._after_cnn = feature_lens_after_cnn.max()         batch_mask_after_cnn = torch.zeros(             (len(tensor_len), max_...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `batch_size`

Occurrences: 40

Context: ...at,         cache_position: torch.Tensor,         batch_size: int,     ):         """         Creates a causal...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `block_cols`

Occurrences: 2

Context: ..., device=device)  # block row indices             block_cols = torch.arange(merged_w, device=device)  # block ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `block_rows`

Occurrences: 2

Context: ...t // merge_size, width // merge_size              block_rows = torch.arange(merged_h, device=device)  # block ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `bos_len`

Occurrences: 8

Context: ...rt + 1 == ed_audio_start:                         bos_len, eos_len = 2, 2                     else:        ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `cache_kwargs`

Occurrences: 6

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `cache_position`

Occurrences: 86

Context: ...: torch.device,         min_dtype: float,         cache_position: torch.Tensor,         batch_size: int,     ):   ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `can_return_tuple`

Occurrences: 4

Context: ...mport Unpack from ...utils import auto_docstring, can_return_tuple from ...utils.generic import OutputRecorder, Tran...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `causal_mask`

Occurrences: 15

Context: ...and requires no inversion or slicing.             causal_mask = attention_mask         else:             causal...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `causal_mask_mapping`

Occurrences: 7

Context: ...ared by e.g. `generate`         if not isinstance(causal_mask_mapping := attention_mask, dict):             # Prepare m...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `check_model_inputs`

Occurrences: 5

Context: ...eneric import OutputRecorder, TransformersKwargs, check_model_inputs from .configuration_qwen3_omni_moe import (     Q...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `chunk_lengths`

Occurrences: 6

Context: ...ature_lens / (self.n_window * 2)).long()          chunk_lengths = torch.tensor(             [self.n_window * 2] *...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `chunk_list`

Occurrences: 2

Context: ...[chunk_lengths == 0] = self.n_window * 2          chunk_list = input_features.T.split(chunk_lengths.tolist(), ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `chunk_num`

Occurrences: 3

Context: ...feat_extract_output_lengths(feature_lens)         chunk_num = torch.ceil(feature_lens / (self.n_window * 2))....

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `chunk_size`

Occurrences: 3

Context: ...n=-1, max=1)      def chunked_decode(self, codes, chunk_size=300, left_context_size=25):         wavs = []    ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `chunked`

Occurrences: 1

Context: ...ddings.         Reorganizes frequency layout from chunked [TTT...HHH...WWW] to         interleaved [THWTHWT...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `chunked_decode`

Occurrences: 2

Context: ...         return wav.clamp(min=-1, max=1)      def chunked_decode(self, codes, chunk_size=300, left_context_size=25...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `clamp_value`

Occurrences: 3

Context: ...hidden_states.dtype == torch.float16:             clamp_value = torch.finfo(hidden_states.dtype).max - 1000    ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `class`

Occurrences: 58

Context: ...n3OmniMoeVisionEncoderConfig, )   @auto_docstring class Qwen3OmniMoePreTrainedModel(PreTrainedModel):    ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         ```"""         output_router_lo...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `cnn_len`

Occurrences: 3

Context: ..._window_infer // (self.n_window * 2))         for cnn_len in aftercnn_lens:             cu_chunk_lens += [w...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `code_embedding`

Occurrences: 2

Context: ...ransformerModel._from_config(config)         self.code_embedding = nn.Embedding(config.codebook_size * config.num_...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `code_offset`

Occurrences: 2

Context: ..._size)         self.register_buffer(             "code_offset", torch.arange(config.num_quantizers).view(1, -1,...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `code_predictor`

Occurrences: 5

Context: ...dePredictorConfig     base_model_prefix = "talker.code_predictor.model"     _can_record_outputs = {         "atten...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `code_predictor_config`

Occurrences: 1

Context: ...eneration._from_config(             config=config.code_predictor_config         )         self.rope_deltas = None        ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `codebook_size`

Occurrences: 2

Context: ...        self.code_embedding = nn.Embedding(config.codebook_size * config.num_quantizers, config.hidden_size)     ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `codec_bos_id`

Occurrences: 1

Context: ...id,                     self.config.talker_config.codec_bos_id,                 ]             ],             dev...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `codec_embedding`

Occurrences: 4

Context: ...ttention" in self.config.layer_types         self.codec_embedding = nn.ModuleList(             [nn.Embedding(config...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `codec_eos_token_id`

Occurrences: 2

Context: ...                if i != self.config.talker_config.codec_eos_token_id             ]  # Suppress additional special toke...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `codec_head`

Occurrences: 2

Context: ... Qwen3OmniMoeTalkerResizeMLP(config)         self.codec_head = nn.Linear(config.text_config.hidden_size, confi...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `codec_hiddens`

Occurrences: 2

Context: ...          ).to(last_id_hidden.device)             codec_hiddens = torch.cat(                 [last_id_hidden] + m...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `codec_nothink_id`

Occurrences: 1

Context: ...  [                     self.config.talker_config.codec_nothink_id,                     self.config.talker_config.co...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `codec_pad_id`

Occurrences: 1

Context: ...id,                     self.config.talker_config.codec_pad_id,                     self.config.talker_config.co...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `codec_special_tokens`

Occurrences: 2

Context: ...          ),             dim=1,         )         codec_special_tokens = torch.tensor(             [                 [  ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `codec_think_bos_id`

Occurrences: 1

Context: ...id,                     self.config.talker_config.codec_think_bos_id,                     self.config.talker_config.co...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `codec_think_eos_id`

Occurrences: 1

Context: ...id,                     self.config.talker_config.codec_think_eos_id,                     speaker_id,                 ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `codes_chunk`

Occurrences: 2

Context: ...eft_context_size > 0 else start_index             codes_chunk = codes[..., start_index - context_size : end_ind...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `col_idx`

Occurrences: 4

Context: ...size + intra_row[None, None, :, None]             col_idx = block_cols[None, :, None, None] * merge_size + ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... limitations under the License.  import math from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `colwise_rep`

Occurrences: 2

Context: ...embed_tokens.weight"}     _tp_plan = {"lm_head": "colwise_rep"}     _pp_plan = {"lm_head": (["hidden_states"], ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 4

Context: ...rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `compute_device`

Occurrences: 4

Context: ...0      if isinstance(gate_logits, tuple):         compute_device = gate_logits[0].device         concatenated_gate...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `concatenated_gate_logits`

Occurrences: 3

Context: ...   compute_device = gate_logits[0].device         concatenated_gate_logits = torch.cat([layer_gate.to(compute_device) for la...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `config_class`

Occurrences: 7

Context: ...ons": Qwen3OmniMoeThinkerTextAttention,     }     config_class = Qwen3OmniMoeTextConfig      @torch.no_grad()   ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `context_size`

Occurrences: 3

Context: ..._index + chunk_size, codes.shape[-1])             context_size = left_context_size if start_index - left_context...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `conv_chunksize`

Occurrences: 3

Context: ...w_infer = self.config.n_window_infer         self.conv_chunksize = self.config.conv_chunksize         # Initialize...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `conv_out`

Occurrences: 2

Context: ...sample_hidden_size, 3, 2, padding=1)         self.conv_out = nn.Linear(             config.downsample_hidden...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `create_causal_mask`

Occurrences: 5

Context: ...nel_forward_from_hub from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeli...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `create_sliding_window_causal_mask`

Occurrences: 2

Context: ... from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeling_flash_attention_utils import Fla...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `cu_chunk_lens`

Occurrences: 4

Context: ...tes = padded_embed[padded_mask_after_cnn]         cu_chunk_lens = [0]         window_aftercnn = padded_mask_after...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `cu_seq_lens_k`

Occurrences: 2

Context: ..._seqlens,  # pass cu seq lens for FA2             cu_seq_lens_k=cu_seqlens,             max_length_q=max_seqlen, ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `cu_seq_lens_q`

Occurrences: 2

Context: ...ut,             scaling=self.scaling,             cu_seq_lens_q=cu_seqlens,  # pass cu seq lens for FA2          ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `cu_seqlens`

Occurrences: 34

Context: ...elf,         hidden_states: torch.Tensor,         cu_seqlens: Optional[torch.Tensor] = None,         attention...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `cu_seqlens_q`

Occurrences: 2

Context: ...owing factors:             #  - FA2 requires that cu_seqlens_q must have dtype int32             #  - torch.onnx...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `current_chunk`

Occurrences: 3

Context: ...i, start_idx = 0, 0  # skip bos token             current_chunk = 1             while i < len(token_indices):  # ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `current_hidden_states`

Occurrences: 12

Context: ...up_proj[expert_idx]).chunk(2, dim=-1)             current_hidden_states = self.act_fn(gate) * up             current_hidd...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `current_state`

Occurrences: 4

Context: ... torch.where(expert_mask[expert_idx])             current_state = hidden_states[token_idx]             gate, up =...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `custom_intro`

Occurrences: 4

Context: ...onal_embedding[:seqlen, :]   @auto_docstring(     custom_intro="""     Transformer encoder consisting of *config...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `d_model`

Occurrences: 8

Context: ...uper().__init__()         self.embed_dim = config.d_model         self.num_heads = config.encoder_attention...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `dataclass`

Occurrences: 4

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Optional, Union  import numpy ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...nsists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: BaseModelOutputWithPast = self....

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...nput_ids)          # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outpu...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...r outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: BaseModelOutputWithPa...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `decoder_dim`

Occurrences: 4

Context: ... super().__init__(config)         in_dim = config.decoder_dim // 2**layer_idx         out_dim = config.decoder_...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `decoder_layer`

Occurrences: 10

Context: ...          # decoder layers         for layer_idx, decoder_layer in enumerate(self.layers):             layer_outp...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `decoder_sparse_step`

Occurrences: 2

Context: ...nfig.num_experts > 0 and (layer_idx + 1) % config.decoder_sparse_step == 0         ):             self.mlp = Qwen3OmniM...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `deepstack_feature`

Occurrences: 2

Context: ...in self.deepstack_visual_indexes:                 deepstack_feature = self.deepstack_merger_list[self.deepstack_visua...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `deepstack_feature_lists`

Occurrences: 3

Context: ...ens = F.pad(cu_seqlens, (1, 0), value=0)          deepstack_feature_lists = []         for layer_num, blk in enumerate(self...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `deepstack_merger_list`

Occurrences: 2

Context: ...indexes:                 deepstack_feature = self.deepstack_merger_list[self.deepstack_visual_indexes.index(layer_num)]( ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `deepstack_visual_embeds`

Occurrences: 11

Context: ...pos_masks: Optional[torch.Tensor] = None,         deepstack_visual_embeds: Optional[list[torch.Tensor]] = None,         **k...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `deepstack_visual_indexes`

Occurrences: 5

Context: ...      )                 for _ in range(len(config.deepstack_visual_indexes))             ]         )         self.spatial_me...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `device_type`

Occurrences: 6

Context: ...].float()  # shape (3, bs, 1, positions)          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `disable_talker`

Occurrences: 1

Context: ...from_config(self.config.code2wav_config)      def disable_talker(self):         if hasattr(self, "talker"):       ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `do_sample`

Occurrences: 2

Context: ...=self.config.num_code_groups - 1,                 do_sample=True,                 top_k=50,                 t...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `down_proj`

Occurrences: 22

Context: ... std=std)             init.normal_(module.experts.down_proj, mean=0.0, std=std)             init.normal_(modu...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `downsample_hidden_size`

Occurrences: 6

Context: ... False         self.conv2d1 = nn.Conv2d(1, config.downsample_hidden_size, 3, 2, padding=1)         self.conv2d2 = nn.Conv2...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `dynamic_rope_update`

Occurrences: 3

Context: .....modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `eager_attention_forward`

Occurrences: 6

Context: ...um_key_value_heads * n_rep, slen, head_dim)   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `ed_audio_start`

Occurrences: 6

Context: ...ns and remain_audios > 0:                         ed_audio_start = input_tokens.index(audio_start_token_id, st)   ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `ed_vision_start`

Occurrences: 11

Context: ... 0                     ):                         ed_vision_start = input_tokens.index(vision_start_token_id, st)  ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `embed_dim`

Occurrences: 29

Context: ... config):         super().__init__()         self.embed_dim = config.d_model         self.num_heads = config....

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `embed_joint`

Occurrences: 4

Context: ...iscale, video_embeds_multiscale):                 embed_joint = img_embed.new_zeros(visual_pos_masks.sum(), img...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `embed_scale`

Occurrences: 1

Context: ...itions = config.max_source_positions         self.embed_scale = math.sqrt(embed_dim) if config.scale_embedding ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `embed_tokens`

Occurrences: 7

Context: ...self.vocab_size = config.vocab_size          self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `enable_audio_output`

Occurrences: 1

Context: ....thinker_config)         self.has_talker = config.enable_audio_output         if self.has_talker:             self.enab...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `enable_talker`

Occurrences: 4

Context: ...tput         if self.has_talker:             self.enable_talker()         self.post_init()      def enable_talker...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ... = config.d_model         self.num_heads = config.encoder_attention_heads         self.dropout = config.attention_dropout  ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 2

Context: ...      self.fc1 = nn.Linear(self.embed_dim, config.encoder_ffn_dim)         self.fc2 = nn.Linear(config.encoder_ffn_...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ...evice).cumsum(-1, dtype=torch.int32)          for encoder_layer in self.layers:             layer_outputs = encod...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `encoder_layers`

Occurrences: 2

Context: ..."""     Transformer encoder consisting of *config.encoder_layers* self attention layers. Each layer is a     [`Qwe...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `end_index`

Occurrences: 3

Context: ... while start_index < codes.shape[-1]:             end_index = min(start_index + chunk_size, codes.shape[-1]) ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `eos_len`

Occurrences: 7

Context: ... ed_audio_start:                         bos_len, eos_len = 2, 2                     else:                 ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `eos_token_id`

Occurrences: 2

Context: ...new_tokens": thinker_max_new_tokens,             "eos_token_id": thinker_eos_token_id,         }          talker...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `expand_as`

Occurrences: 3

Context: ...ial_image_mask = special_image_mask.unsqueeze(-1).expand_as(inputs_embeds).to(inputs_embeds.device)         i...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `expert_attention_mask`

Occurrences: 3

Context: ...s as 0 with the same shape of expert_mask         expert_attention_mask = (             attention_mask[None, :, :, None, ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `expert_hit`

Occurrences: 4

Context: ...t_mask = expert_mask.permute(2, 1, 0)             expert_hit = torch.greater(expert_mask.sum(dim=(-1, -2)), 0)...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `expert_idx`

Occurrences: 16

Context: ...mask.sum(dim=(-1, -2)), 0).nonzero()          for expert_idx in expert_hit:             expert_idx = expert_id...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `expert_mask`

Occurrences: 14

Context: ...hape[1]         with torch.no_grad():             expert_mask = torch.nn.functional.one_hot(top_k_index, num_cl...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `expert_output`

Occurrences: 5

Context: ...perts = self.gate(hidden_states_reshaped)         expert_output = self.experts(hidden_states_reshaped, selected_e...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `extra_padding`

Occurrences: 2

Context: ...gth      def forward(self, hidden_state):         extra_padding = self._get_extra_padding_for_conv1d(hidden_state...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `extra_repr`

Occurrences: 4

Context: ...f.weight * hidden_states.to(input_dtype)      def extra_repr(self):         return f"{tuple(self.weight.shape)...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `fast_pos_embed_interpolate`

Occurrences: 2

Context: ...ngs.flatten(1)         return embeddings      def fast_pos_embed_interpolate(self, grid_thw):         grid_ts, grid_hs, grid_w...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `feat_lengths`

Occurrences: 2

Context: ...    input_lengths_leave = input_lengths % 100     feat_lengths = (input_lengths_leave - 1) // 2 + 1     output_l...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `feature_attention_mask`

Occurrences: 16

Context: ...       input_features: torch.FloatTensor,         feature_attention_mask: Optional[torch.LongTensor] = None,         audio...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `feature_extractor`

Occurrences: 1

Context: ...nt'][1]['audio_url'] ).read()), sr=self.processor.feature_extractor.sampling_rate) ]         >>> images, videos = pro...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `feature_lens`

Occurrences: 9

Context: ...rd(         self,         input_features,         feature_lens=None,         aftercnn_lens=None,     ):         ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `feature_lens_after_cnn`

Occurrences: 5

Context: ...k_list, batch_first=True).transpose(1, 2)         feature_lens_after_cnn = _get_feat_extract_output_lengths(chunk_lengths)...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `feature_sequence_length`

Occurrences: 1

Context: ...ntion_mask (`torch.Tensor` of shape `(batch_size, feature_sequence_length)`, *optional*):             Mask to avoid perform...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `fill_value`

Occurrences: 3

Context: ...                (sequence_length, target_length), fill_value=min_dtype, dtype=dtype, device=device            ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `final_hidden_states`

Occurrences: 10

Context: ...hts: torch.Tensor,     ) -> torch.Tensor:         final_hidden_states = torch.zeros_like(hidden_states)         num_exp...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...fig.encoder_ffn_dim, self.embed_dim)         self.final_layer_norm = nn.LayerNorm(self.embed_dim)      def forward( ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `forward`

Occurrences: 51

Context: ...lf.embed_dim, self.embed_dim, bias=True)      def forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `freq_table`

Occurrences: 3

Context: ...ax_hw = int(grid_thw[:, 1:].max().item())         freq_table = self.rotary_pos_emb(max_hw)  # (max_hw, dim // ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `freqs_t`

Occurrences: 3

Context: ... (bs, seq_len, head_dim // 2)         """         freqs_t = freqs[0]  # just overwrite the first dimension ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `from`

Occurrences: 47

Context: ...#           This file was automatically generated from src/transformers/models/qwen3_omni_moe/modular_qw...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...ker = Qwen3OmniMoeThinkerForConditionalGeneration.from_pretrained("Qwen/Qwen2.5-Omni-7B")         >>> processor = Q...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `full_attention`

Occurrences: 2

Context: ...         causal_mask_mapping = {                 "full_attention": create_causal_mask(**mask_kwargs),             ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `functional`

Occurrences: 13

Context: ...om torch.nn import Parameter from torch.nn import functional as F  from ... import initialization as init from...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `gate_logits`

Occurrences: 7

Context: ...ensor] = None   def load_balancing_loss_func(     gate_logits: Union[torch.Tensor, tuple[torch.Tensor], None], ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `gate_proj`

Occurrences: 8

Context: ..._size is None else intermediate_size         self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `gate_up_proj`

Occurrences: 6

Context: ...oeBlock):             init.normal_(module.experts.gate_up_proj, mean=0.0, std=std)             init.normal_(modu...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `generate`

Occurrences: 7

Context: ...True` or `False`         >>> generation = thinker.generate(**inputs, max_new_tokens=2048)         >>> genera...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `generate_audio`

Occurrences: 3

Context: ...        # 1. Generate from thinker module         generate_audio = return_audio and self.has_talker         if gen...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...nerate(**inputs, max_new_tokens=2048)         >>> generate_ids = generation[:, inputs.input_ids.size(1):]       ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `generation_step`

Occurrences: 13

Context: ...WithPast(MoeCausalLMOutputWithPast):     r"""     generation_step (`int`, *optional*):         Current generation s...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `generation_steps`

Occurrences: 11

Context: ...putWithPast(CausalLMOutputWithPast):     r"""     generation_steps (`int`, *optional*)         Current generation st...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `get_audio_features`

Occurrences: 2

Context: ...ge_grid_thw)         return image_embeds      def get_audio_features(         self,         input_features: torch.Floa...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `get_chunked_index`

Occurrences: 1

Context: ..._list, dim=1)         return llm_pos_ids      def get_chunked_index(         self, token_indices: torch.Tensor, token...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `get_image_features`

Occurrences: 2

Context: ...eo_grid_thw)         return video_embeds      def get_image_features(self, pixel_values: torch.FloatTensor, image_grid...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `get_input_embeddings`

Occurrences: 18

Context: ...alse         self._requires_grad = False      def get_input_embeddings(self) -> nn.Module:         return self.conv1    ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `get_llm_pos_ids_for_vision`

Occurrences: 6

Context: ...           )          return causal_mask      def get_llm_pos_ids_for_vision(         self,         start_idx: int,         vi...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `get_placeholder_mask`

Occurrences: 4

Context: ...den_state          return audio_features      def get_placeholder_mask(         self,         input_ids: torch.LongTenso...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `get_rope_index`

Occurrences: 5

Context: ..._indices))          return list(_iter())      def get_rope_index(         self,         input_ids: Optional[torch....

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `get_seq_length`

Occurrences: 4

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `get_text_config`

Occurrences: 1

Context: ...its=logits, labels=labels, vocab_size=self.config.get_text_config().vocab_size             )          aux_loss = No...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `get_video_features`

Occurrences: 2

Context: ...  self.model.set_input_embeddings(value)      def get_video_features(         self, pixel_values_videos: torch.FloatTe...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `gradient_checkpointing`

Occurrences: 6

Context: ..._post = nn.LayerNorm(config.d_model)         self.gradient_checkpointing = False         self.conv2d1 = nn.Conv2d(1, confi...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `grid_hs`

Occurrences: 14

Context: ...int,         t_index: list[torch.Tensor],         grid_hs: list[torch.Tensor],         grid_ws: list[torch....

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `grid_t`

Occurrences: 6

Context: ...t + 1] == image_token_id:                         grid_t = image_grid_thw[image_idx][0]                   ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `grid_thw`

Occurrences: 20

Context: ..._checkpointing = False      def rot_pos_emb(self, grid_thw: torch.Tensor) -> torch.Tensor:         merge_siz...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `grid_ts`

Occurrences: 3

Context: ...st_pos_embed_interpolate(self, grid_thw):         grid_ts, grid_hs, grid_ws = grid_thw[:, 0], grid_thw[:, 1...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `grid_ws`

Occurrences: 14

Context: ...or],         grid_hs: list[torch.Tensor],         grid_ws: list[torch.Tensor],     ):         llm_pos_ids_l...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `h_idxs`

Occurrences: 4

Context: ... w in zip(grid_ts, grid_hs, grid_ws):             h_idxs = torch.linspace(0, self.num_grid_per_side - 1, h...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `h_idxs_ceil`

Occurrences: 2

Context: ...          w_idxs_floor = w_idxs.int()             h_idxs_ceil = (h_idxs.int() + 1).clip(max=self.num_grid_per_s...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `h_idxs_floor`

Occurrences: 3

Context: ...ce(0, self.num_grid_per_side - 1, w)              h_idxs_floor = h_idxs.int()             w_idxs_floor = w_idxs....

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `h_index`

Occurrences: 2

Context: ...grid_ws[vision_idx] // spatial_merge_size         h_index = torch.arange(llm_grid_h).view(1, -1, 1).expand(...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `has_sliding_layers`

Occurrences: 3

Context: ... self.gradient_checkpointing = False         self.has_sliding_layers = "sliding_attention" in self.config.layer_types ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `has_talker`

Occurrences: 6

Context: ...._from_config(config.thinker_config)         self.has_talker = config.enable_audio_output         if self.has_...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `head_dim`

Occurrences: 47

Context: ... go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `hidden_act`

Occurrences: 8

Context: ...e, bias=True)         self.act_fn = ACT2FN[config.hidden_act]      def forward(self, hidden_state):         re...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `hidden_dim`

Occurrences: 18

Context: ...elf.num_experts = config.num_experts         self.hidden_dim = config.hidden_size         self.intermediate_di...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `hidden_projection`

Occurrences: 2

Context: ... Qwen3OmniMoeTalkerResizeMLP(config)         self.hidden_projection = Qwen3OmniMoeTalkerResizeMLP(config)         sel...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `hidden_shape`

Occurrences: 12

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `hidden_size`

Occurrences: 105

Context: ...     super().__init__()         self.dim = config.hidden_size         self.num_heads = config.num_heads        ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `hidden_state`

Occurrences: 29

Context: ... ACT2FN[config.hidden_act]      def forward(self, hidden_state):         return self.linear_fc2(self.act_fn(self...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `hidden_states`

Occurrences: 329

Context: ...sition_ids, mrope_position_deltas   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     "...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `hidden_states_reshaped`

Occurrences: 8

Context: ..._length, hidden_dim = hidden_states.shape         hidden_states_reshaped = hidden_states.view(-1, hidden_dim)         rout...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `ideal_length`

Occurrences: 2

Context: ...el_size + self.padding) / self.stride + 1         ideal_length = (math.ceil(n_frames) - 1) * self.stride + (self...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `idx_list`

Occurrences: 3

Context: ...w[:, 2]         device = grid_thw.device          idx_list = [[] for _ in range(4)]         weight_list = [[...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `idx_tensor`

Occurrences: 2

Context: ...ight_list[i].extend(weights[i].tolist())          idx_tensor = torch.tensor(idx_list, dtype=torch.long, device...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `im_start`

Occurrences: 1

Context: ...     raise AssertionError("Expect role id after <|im_start|> (assistant, user, system)")         talker_inpu...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `im_start_index`

Occurrences: 12

Context: ...se      def _get_talker_user_parts(         self, im_start_index, segment_end_index, multimodal_mask, thinker_hidd...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `im_start_indexes`

Occurrences: 6

Context: ...        ).to(input_ids.device)  # [1 t d]         im_start_indexes = torch.cat(             (                 torch....

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `im_start_token_id`

Occurrences: 1

Context: ...        torch.nonzero(input_ids[0] == self.config.im_start_token_id).squeeze(),                 torch.tensor([thinker...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `image_embeds`

Occurrences: 7

Context: ...es = pixel_values.type(self.visual.dtype)         image_embeds = self.visual(pixel_values, grid_thw=image_grid_t...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `image_embeds_multiscale`

Occurrences: 3

Context: ...xel_values is not None:             image_embeds, image_embeds_multiscale = self.get_image_features(pixel_values, image_gri...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `image_features`

Occurrences: 5

Context: ...        inputs_embeds: torch.FloatTensor,         image_features: Optional[torch.FloatTensor] = None,         vide...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `image_grid_thw`

Occurrences: 23

Context: ...t_ids: Optional[torch.LongTensor] = None,         image_grid_thw: Optional[torch.LongTensor] = None,         video...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `image_idx`

Occurrences: 5

Context: ...evice=input_ids.device,             )             image_idx, video_idx, audio_idx = 0, 0, 0             for i...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `image_len`

Occurrences: 2

Context: ...                        )                         image_len = image_grid_thw[image_idx].prod() // (spatial_me...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `image_mask`

Occurrences: 12

Context: ...le = None         visual_pos_masks = None         image_mask, video_mask = None, None         # 2. Merge text ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `image_mask_joint`

Occurrences: 2

Context: ...  visual_embeds_multiscale_joint = ()             image_mask_joint = image_mask[visual_pos_masks]             video_...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `image_nums`

Occurrences: 5

Context: ...ds = input_ids[attention_mask[i]]                 image_nums, video_nums, audio_nums = 0, 0, 0                ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...FloatTensor` of shape `(batch_size, num_channels, image_size, image_size)`):                 The tensors corre...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `image_token_id`

Occurrences: 8

Context: ...tial_merge_size = self.spatial_merge_size         image_token_id = self.config.image_token_id         video_token_...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `image_url`

Occurrences: 1

Context: ...nt": [         >>>             {"type": "image", "image_url": "https://www.ilankelman.org/stopsigns/australia...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `img_embed`

Occurrences: 4

Context: ...nt = video_mask[visual_pos_masks]             for img_embed, vid_embed in zip(image_embeds_multiscale, video_...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `in_channels`

Occurrences: 8

Context: ...ch_size = config.temporal_patch_size         self.in_channels = config.in_channels         self.embed_dim = con...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `in_dim`

Occurrences: 3

Context: ...er_idx):         super().__init__(config)         in_dim = config.decoder_dim // 2**layer_idx         out_...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `in_features`

Occurrences: 5

Context: ...papers/2006.08195     """      def __init__(self, in_features, alpha=1.0):         super().__init__()         s...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `index_add_`

Occurrences: 2

Context: ...expert_idx, None]             final_hidden_states.index_add_(0, token_idx, current_hidden_states.to(final_hidd...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `initial_scale`

Occurrences: 2

Context: ..._()         channels = config.hidden_size         initial_scale = config.layer_scale_initial_scale         self.s...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `initialization`

Occurrences: 3

Context: ... torch.nn import functional as F  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `initializer_range`

Occurrences: 2

Context: ...)._init_weights(module)         std = self.config.initializer_range         if isinstance(module, Qwen3OmniMoeThinker...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `input_dtype`

Occurrences: 8

Context: ...ps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `input_embeds`

Occurrences: 6

Context: ...mask(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `input_features`

Occurrences: 16

Context: ...3OmniMoeAudioEncoderConfig     main_input_name = "input_features"     input_modalities = "audio"     _no_split_mod...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `input_ids`

Occurrences: 89

Context: ...))      def get_rope_index(         self,         input_ids: Optional[torch.LongTensor] = None,         image...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `input_layernorm`

Occurrences: 8

Context: ...diate_size=config.intermediate_size)         self.input_layernorm = Qwen3OmniMoeThinkerTextRMSNorm(config.hidden_si...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `input_lengths`

Occurrences: 8

Context: ..., std=std)   def _get_feat_extract_output_lengths(input_lengths):     """     Computes the output length of the c...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `input_lengths_leave`

Occurrences: 2

Context: ...e output length of the audio encoder     """      input_lengths_leave = input_lengths % 100     feat_lengths = (input_l...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `input_modalities`

Occurrences: 4

Context: ...OmniMoeConfig     base_model_prefix = "model"     input_modalities = ["image", "video", "audio", "text"]     support...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `input_shape`

Occurrences: 9

Context: ...le[torch.Tensor, Optional[torch.Tensor]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `input_tokens`

Occurrences: 10

Context: ...token_id).sum()                 )                 input_tokens = input_ids.tolist()                 llm_pos_ids_...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `inputs_embeds`

Occurrences: 103

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `inputs_tensor`

Occurrences: 5

Context: ...v1 = value      def _prepare_attention_mask(self, inputs_tensor: torch.Tensor, cu_seqlens: torch.Tensor) -> torch...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `intermediate_dim`

Occurrences: 6

Context: ...self.hidden_dim = config.hidden_size         self.intermediate_dim = config.moe_intermediate_size         self.gate_...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `intermediate_size`

Occurrences: 37

Context: ...elf.hidden_size = config.hidden_size         self.intermediate_size = config.intermediate_size         self.linear_fc...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `intra_col`

Occurrences: 2

Context: ...ce=device)  # intra-block row offsets             intra_col = torch.arange(merge_size, device=device)  # intr...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `intra_row`

Occurrences: 2

Context: ..., device=device)  # block col indices             intra_row = torch.arange(merge_size, device=device)  # intr...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `inv_freq`

Occurrences: 24

Context: ...Qwen3OmniMoeVisionRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `inv_freq_expanded`

Occurrences: 4

Context: ......].expand(3, position_ids.shape[0], -1)         inv_freq_expanded = self.inv_freq[None, None, :, None].float().expa...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `inv_timescales`

Occurrences: 2

Context: ....log(max_timescale) / (channels // 2 - 1)         inv_timescales = torch.exp(-log_timescale_increment * torch.aran...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `is_causal`

Occurrences: 8

Context: ... 0.0         self.is_decoder = False         self.is_causal = False         self.k_proj = nn.Linear(self.embe...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...        self.attention_dropout = 0.0         self.is_decoder = False         self.is_causal = False         se...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `is_encoder_decoder`

Occurrences: 4

Context: ...wargs_for_generation(self, outputs, model_kwargs, is_encoder_decoder=False, num_new_tokens=1):         model_kwargs = ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `is_tracing`

Occurrences: 3

Context: ...ion             dtype=grid_thw.dtype if torch.jit.is_tracing() else torch.int32,         )         cu_seqlens ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `k_embed`

Occurrences: 6

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     q_embed ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `k_norm`

Occurrences: 6

Context: ...# unlike olmo, only on the head dim!         self.k_norm = Qwen3OmniMoeThinkerTextRMSNorm(             sel...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `k_proj`

Occurrences: 8

Context: ...False         self.is_causal = False         self.k_proj = nn.Linear(self.embed_dim, self.embed_dim, bias=...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `kernel_size`

Occurrences: 17

Context: ...     self.embed_dim = config.hidden_size          kernel_size = [self.temporal_patch_size, self.patch_size, sel...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `key_sequence_length`

Occurrences: 1

Context: ...h_size, 1,                 query_sequence_length, key_sequence_length)` if default attention is used.             outpu...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `key_states`

Occurrences: 32

Context: ...t,     dropout: float = 0.0,     **kwargs, ):     key_states = repeat_kv(key, module.num_key_value_groups)    ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `key_value_length`

Occurrences: 4

Context: ...l 4D mask of shape `(batch_size, 1, query_length, key_value_length)` from a 2D mask of shape         `(batch_size, k...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `last_hidden_state`

Occurrences: 9

Context: ...oj2(hidden_states)         return BaseModelOutput(last_hidden_state=hidden_states)      def padded_and_mask_function(...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `last_id_hidden`

Occurrences: 6

Context: ...d_embed = kwargs.get("tts_pad_embed")             last_id_hidden = self.get_input_embeddings()(input_ids)         ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `last_residual_hidden`

Occurrences: 2

Context: ...n predictor_result.hidden_states[1:]]             last_residual_hidden = self.code_predictor.get_input_embeddings()[-1](...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `layer_gate`

Occurrences: 2

Context: ...ice         concatenated_gate_logits = torch.cat([layer_gate.to(compute_device) for layer_gate in gate_logits]...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `layer_idx`

Occurrences: 46

Context: ...ou Need' paper"""      def __init__(self, config, layer_idx):         super().__init__()         self.config ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `layer_name`

Occurrences: 1

Context: ...OutputRecorder(Qwen3OmniMoeThinkerTextTopKRouter, layer_name="mlp.router", index=0),         "hidden_states": ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `layer_num`

Occurrences: 3

Context: ...         deepstack_feature_lists = []         for layer_num, blk in enumerate(self.blocks):             hidde...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `layer_outputs`

Occurrences: 6

Context: ...    for encoder_layer in self.layers:             layer_outputs = encoder_layer(                 hidden_states,  ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `layer_scale_initial_scale`

Occurrences: 1

Context: ...config.hidden_size         initial_scale = config.layer_scale_initial_scale         self.scale = nn.Parameter(torch.full((cha...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `layer_state`

Occurrences: 1

Context: ...     # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: BaseModel...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `layer_type`

Occurrences: 3

Context: ...dx: int):         super().__init__()         self.layer_type = config.layer_types[layer_idx] if hasattr(config...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `layer_types`

Occurrences: 7

Context: ...per().__init__()         self.layer_type = config.layer_types[layer_idx] if hasattr(config, "layer_types") else...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `left_context_size`

Occurrences: 4

Context: ...  def chunked_decode(self, codes, chunk_size=300, left_context_size=25):         wavs = []         start_index = 0   ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `left_pad`

Occurrences: 3

Context: ...          pad = kernel_size - stride         self.left_pad = math.ceil(pad)         self.right_pad = pad = s...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `librosa`

Occurrences: 2

Context: ... urllib.request import urlopen         >>> import librosa         >>> from qwen_vl_utils import process_vis...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `llm_grid_h`

Occurrences: 4

Context: ...or],     ):         llm_pos_ids_list = []         llm_grid_h = grid_hs[vision_idx] // spatial_merge_size      ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `llm_grid_w`

Occurrences: 4

Context: ...grid_hs[vision_idx] // spatial_merge_size         llm_grid_w = grid_ws[vision_idx] // spatial_merge_size      ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `llm_pos_ids`

Occurrences: 8

Context: ...ids_list.append(_llm_pos_ids + start_idx)         llm_pos_ids = torch.cat(llm_pos_ids_list, dim=1)         retu...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `llm_pos_ids_list`

Occurrences: 22

Context: ...      grid_ws: list[torch.Tensor],     ):         llm_pos_ids_list = []         llm_grid_h = grid_hs[vision_idx] // ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `llm_positions`

Occurrences: 3

Context: ...w(1, -1).expand(3, -1) + st_idx)                  llm_positions = torch.cat([item.float() for item in llm_pos_ids...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `lm_head`

Occurrences: 11

Context: ...del_prefix = "thinker"     _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}     _no_spl...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `ln_post`

Occurrences: 2

Context: ... _ in range(config.encoder_layers)])         self.ln_post = nn.LayerNorm(config.d_model)         self.gradi...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `ln_q`

Occurrences: 2

Context: ...tshuffle_norm = use_postshuffle_norm         self.ln_q = nn.LayerNorm(self.hidden_size if use_postshuffl...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `load_balancing_loss_func`

Occurrences: 3

Context: ...e_deltas: Optional[torch.LongTensor] = None   def load_balancing_loss_func(     gate_logits: Union[torch.Tensor, tuple[torch...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `local_this`

Occurrences: 4

Context: ...    hidden_states = hidden_states.clone()         local_this = hidden_states[visual_pos_masks, :] + visual_emb...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `log_timescale_increment`

Occurrences: 2

Context: ...tionEmbedding needs even channels input")         log_timescale_increment = np.log(max_timescale) / (channels // 2 - 1)    ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `loss_function`

Occurrences: 3

Context: ...   if labels is not None:             loss = self.loss_function(                 logits=logits, labels=labels, vo...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...):     config: Qwen3OmniMoeAudioEncoderConfig     main_input_name = "input_features"     input_modalities = "audio"...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `mask_kwargs`

Occurrences: 5

Context: ...             # Prepare mask arguments             mask_kwargs = {                 "config": self.config,       ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `mask_length`

Occurrences: 4

Context: ...ntiguous memory for in-place edit                 mask_length = attention_mask.shape[-1]                 paddin...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...mask_length] = causal_mask[:, :, :, :mask_length].masked_fill(                     padding_mask, min_dtype     ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...k.float().cumsum(-1) - 1             position_ids.masked_fill_(attention_mask == 0, 1)             position_ids ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `masked_scatter`

Occurrences: 3

Context: ...embeds)             inputs_embeds = inputs_embeds.masked_scatter(audio_mask, audio_features)          if pixel_val...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...ations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask, create_sliding_window_...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `math`

Occurrences: 4

Context: ...ions and # limitations under the License.  import math from collections.abc import Callable from datacla...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `max_hw`

Occurrences: 3

Context: ...    merge_size = self.spatial_merge_size          max_hw = int(grid_thw[:, 1:].max().item())         freq_...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `max_len`

Occurrences: 3

Context: ...d tokens are not attended to.         """         max_len = tensor_len.max()         dim = tensor_list[0].s...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `max_len_after_cnn`

Occurrences: 2

Context: ...ens_after_cnn = (tensor_len - 1) // 2 + 1         max_len_after_cnn = feature_lens_after_cnn.max()         batch_mask...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `max_length_k`

Occurrences: 2

Context: ...             max_length_q=max_seqlen,             max_length_k=max_seqlen,             is_causal=False,         ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `max_length_q`

Occurrences: 2

Context: ...            cu_seq_lens_k=cu_seqlens,             max_length_q=max_seqlen,             max_length_k=max_seqlen, ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `max_new_tokens`

Occurrences: 4

Context: ...      >>> generation = thinker.generate(**inputs, max_new_tokens=2048)         >>> generate_ids = generation[:, in...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `max_position_ids`

Occurrences: 2

Context: ...(3, -1, -1).to(attention_mask.device)             max_position_ids = position_ids.max(0, keepdim=False)[0].max(-1, k...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `max_seq_len_cached`

Occurrences: 2

Context: ...ce=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `max_seqlen`

Occurrences: 7

Context: ...value_states.transpose(0, 1).unsqueeze(0)         max_seqlen = (cu_seqlens[1:] - cu_seqlens[:-1]).max()       ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `max_source_positions`

Occurrences: 3

Context: ...f.num_mel_bins = config.num_mel_bins         self.max_source_positions = config.max_source_positions         self.embed_...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `max_timescale`

Occurrences: 2

Context: ...Module):     def __init__(self, length, channels, max_timescale=10000):         super().__init__()         if cha...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `merge_size`

Occurrences: 16

Context: ... grid_thw: torch.Tensor) -> torch.Tensor:         merge_size = self.spatial_merge_size          max_hw = int(g...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `merged_h`

Occurrences: 4

Context: ...um_frames, height, width in grid_thw:             merged_h, merged_w = height // merge_size, width // merge_...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `merged_w`

Occurrences: 4

Context: ... height, width in grid_thw:             merged_h, merged_w = height // merge_size, width // merge_size      ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `merger_list`

Occurrences: 2

Context: ....__init__(config, *inputs, **kwargs)         self.merger_list = nn.ModuleList(             [                 Qw...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `mid_residual_hiddens`

Occurrences: 2

Context: ...ences.to(input_ids.device)), dim=-1)              mid_residual_hiddens = [hid[0].to(last_id_hidden.device) for hid in pr...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `min_dtype`

Occurrences: 4

Context: ...orch.dtype,         device: torch.device,         min_dtype: float,         cache_position: torch.Tensor,    ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `min_ed`

Occurrences: 7

Context: ...start = len(input_tokens) + 1                     min_ed = min(ed_vision_start, ed_audio_start)           ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `mlp_layer_scale`

Occurrences: 2

Context: ...en3OmniMoeCode2WavLayerScale(config)         self.mlp_layer_scale = Qwen3OmniMoeCode2WavLayerScale(config)         ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `mlp_only_layers`

Occurrences: 2

Context: ...g, layer_idx)         if (layer_idx not in config.mlp_only_layers) and (             config.num_experts > 0 and (la...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `mm_hidden`

Occurrences: 2

Context: ...ndex:segment_end_index][user_mm_mask]             mm_hidden = self.talker.hidden_projection(user_thinker_hidd...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `model_inputs`

Occurrences: 6

Context: ...d_per_grid=None,         **kwargs,     ):         model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `model_kwargs`

Occurrences: 11

Context: ...update_model_kwargs_for_generation(self, outputs, model_kwargs, is_encoder_decoder=False, num_new_tokens=1):    ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...l_mask, create_sliding_window_causal_mask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...utWithPast,     MoeModelOutputWithPast, ) from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update f...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `moe_intermediate_size`

Occurrences: 2

Context: ...idden_size         self.intermediate_dim = config.moe_intermediate_size         self.gate_up_proj = nn.Parameter(torch.em...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `mrope_position_deltas`

Occurrences: 8

Context: ...e `(3, batch_size, sequence_length)`)             mrope_position_deltas (`torch.Tensor` of shape `(batch_size)`)         ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `mrope_section`

Occurrences: 6

Context: ...  self.original_inv_freq = inv_freq          self.mrope_section = config.rope_parameters.get("mrope_section", [24...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `multimodal_mask`

Occurrences: 4

Context: ...         self, im_start_index, segment_end_index, multimodal_mask, thinker_hidden, thinker_embed     ):         use...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `multimodal_nums`

Occurrences: 2

Context: ...mage_nums, video_nums, audio_nums                 multimodal_nums = (                     image_nums + audio_nums i...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `n_frames`

Occurrences: 2

Context: ...:         length = hidden_state.shape[-1]         n_frames = (length - self.kernel_size + self.padding) / se...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `n_image_tokens`

Occurrences: 2

Context: ... input_ids == self.config.audio_token_id          n_image_tokens = special_image_mask.sum()         special_image_...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...ltas   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `n_starts`

Occurrences: 1

Context: ...       ),             dim=-1,         )  # Shape [n_starts + 1]; Take batch 0 since batched inference is not...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `n_video_tokens`

Occurrences: 2

Context: ...{image_features.shape[0]}"             )          n_video_tokens = special_video_mask.sum()         special_video_...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `n_window`

Occurrences: 7

Context: ...) if config.scale_embedding else 1.0         self.n_window = config.n_window         self.positional_embeddi...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `n_window_infer`

Occurrences: 3

Context: ...r(config.d_model, config.output_dim)         self.n_window_infer = self.config.n_window_infer         self.conv_ch...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ...tiscale):                 embed_joint = img_embed.new_zeros(visual_pos_masks.sum(), img_embed.shape[-1])     ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `no_div_by_zero`

Occurrences: 2

Context: ...r(torch.zeros(in_features) * alpha)          self.no_div_by_zero = 0.000000001      def forward(self, hidden_state...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `no_grad`

Occurrences: 7

Context: ...   _supports_attention_backend = True      @torch.no_grad()     def _init_weights(self, module):         su...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `norm_topk_prob`

Occurrences: 6

Context: ...elf.num_experts = config.num_experts         self.norm_topk_prob = config.norm_topk_prob         self.hidden_dim =...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `num_attention_heads`

Occurrences: 15

Context: ...num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim)     """     batch, num_key_val...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `num_audios`

Occurrences: 4

Context: ...     audio_seqlens (`torch.LongTensor` of shape `(num_audios)`, *optional*):                 The length of fea...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `num_channels`

Occurrences: 2

Context: ...ideos (`torch.FloatTensor` of shape `(batch_size, num_channels, image_size, image_size)`):                 The t...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `num_classes`

Occurrences: 2

Context: ...t_mask = torch.nn.functional.one_hot(top_k_index, num_classes=num_experts + 1)             expert_mask = expert...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `num_code_groups`

Occurrences: 4

Context: ...b_size, config.hidden_size) for _ in range(config.num_code_groups - 1)]         )          # Initialize weights and...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `num_experts`

Occurrences: 39

Context: ...rConfig):         super().__init__()         self.num_experts = config.num_experts         self.hidden_dim = co...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `num_experts_per_tok`

Occurrences: 8

Context: ...   super().__init__()         self.top_k = config.num_experts_per_tok         self.num_experts = config.num_experts    ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `num_frames`

Occurrences: 3

Context: ...g, device=device)          offset = 0         for num_frames, height, width in grid_thw:             merged_h,...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `num_grid_per_side`

Occurrences: 7

Context: ...tion_embeddings, config.hidden_size)         self.num_grid_per_side = int(config.num_position_embeddings**0.5)       ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `num_heads`

Occurrences: 14

Context: ...     self.embed_dim = config.d_model         self.num_heads = config.encoder_attention_heads         self.dro...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `num_hidden_layers`

Occurrences: 10

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )         self.norm = Qwen3OmniMoeTextR...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `num_images`

Occurrences: 4

Context: ...    image_grid_thw (`torch.LongTensor` of shape `(num_images, 3)`, *optional*):                 The temporal, ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `num_images_or_videos`

Occurrences: 1

Context: ....             grid_thw (`torch.Tensor` of shape `(num_images_or_videos, 3)`):                 The temporal, height and w...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `num_key_value_groups`

Occurrences: 7

Context: ...kwargs, ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `num_key_value_heads`

Occurrences: 13

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `num_layers`

Occurrences: 2

Context: ...   The deepstack visual embeddings. The shape is (num_layers, visual_seqlen, embed_dim).             The featu...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `num_mel_bins`

Occurrences: 3

Context: ...          embed_dim = config.d_model         self.num_mel_bins = config.num_mel_bins         self.max_source_pos...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `num_new_tokens`

Occurrences: 4

Context: ... outputs, model_kwargs, is_encoder_decoder=False, num_new_tokens=1):         model_kwargs = super()._update_model_...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `num_position_embeddings`

Occurrences: 2

Context: ...  )          self.pos_embed = nn.Embedding(config.num_position_embeddings, config.hidden_size)         self.num_grid_per_si...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `num_quantizers`

Occurrences: 4

Context: ...ding = nn.Embedding(config.codebook_size * config.num_quantizers, config.hidden_size)         self.register_buffer...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `num_tokens`

Occurrences: 3

Context: ...oords = coords.repeat(num_frames, 1)              num_tokens = coords.shape[0]             pos_ids[offset : of...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `num_videos`

Occurrences: 7

Context: ...    video_grid_thw (`torch.LongTensor` of shape `(num_videos, 3)`, *optional*):                 The temporal, ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...aclass from typing import Optional, Union  import numpy as np import torch from torch import nn from torc...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `o_proj`

Occurrences: 6

Context: ...bias=config.attention_bias         )         self.o_proj = nn.Linear(             config.num_attention_hea...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `one_hot`

Occurrences: 3

Context: ...():             expert_mask = torch.nn.functional.one_hot(top_k_index, num_classes=num_experts + 1)        ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `orig_k_dtype`

Occurrences: 2

Context: ...or, torch.Tensor]:     orig_q_dtype = q.dtype     orig_k_dtype = k.dtype     q, k = q.float(), k.float()     cos...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `orig_q_dtype`

Occurrences: 2

Context: ...ensor ) -> tuple[torch.Tensor, torch.Tensor]:     orig_q_dtype = q.dtype     orig_k_dtype = k.dtype     q, k = q...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `original_inv_freq`

Occurrences: 2

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq          self.mrope_section = config.r...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `original_max_seq_len`

Occurrences: 2

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `out_channels`

Occurrences: 4

Context: ...nit__(         self,         in_channels,         out_channels,         kernel_size,         dilation=1,        ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `out_dim`

Occurrences: 3

Context: ..._dim = config.decoder_dim // 2**layer_idx         out_dim = config.decoder_dim // 2 ** (layer_idx + 1)     ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `out_hidden_size`

Occurrences: 1

Context: ...               nn.Linear(self.hidden_size, config.out_hidden_size),             ]         )      def forward(self, ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...mbed_dim, self.embed_dim, bias=True)         self.out_proj = nn.Linear(self.embed_dim, self.embed_dim, bias=...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `output_attentions`

Occurrences: 2

Context: ...icated by very large negative values.             output_attentions (`bool`, *optional*):                 Whether or ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `output_dim`

Occurrences: 4

Context: ...    self.proj2 = nn.Linear(config.d_model, config.output_dim)         self.n_window_infer = self.config.n_wind...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `output_hidden_states`

Occurrences: 3

Context: ..._k=50,                 top_p=0.8,                 output_hidden_states=True,                 return_dict_in_generate=Tru...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `output_lengths`

Occurrences: 4

Context: ..._lengths = (input_lengths_leave - 1) // 2 + 1     output_lengths = ((feat_lengths - 1) // 2 + 1 - 1) // 2 + 1 + (i...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `output_modalities`

Occurrences: 1

Context: ...Mixin):     config_class = Qwen3OmniMoeConfig     output_modalities = ["text", "audio"]      def __init__(self, confi...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `output_router_logits`

Occurrences: 12

Context: ...     labels=None,         use_cache=None,         output_router_logits: Optional[bool] = None,         use_audio_in_vide...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `overall_loss`

Occurrences: 2

Context: ...r_per_expert_attention_mask, dim=0         )      overall_loss = torch.sum(tokens_per_expert * router_prob_per_e...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `pad_sequence`

Occurrences: 2

Context: ...t(), dim=0)         padded_feature = nn.utils.rnn.pad_sequence(chunk_list, batch_first=True).transpose(1, 2)    ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `pad_token_id`

Occurrences: 6

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `padded_and_mask_function`

Occurrences: 1

Context: ...lOutput(last_hidden_state=hidden_states)      def padded_and_mask_function(self, tensor_list, tensor_len, padding_value=0, p...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `padded_embed`

Occurrences: 15

Context: ...re.split(self.conv_chunksize, dim=0):             padded_embed = F.gelu(self.conv2d1(chunk))             padded_...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `padded_embeds`

Occurrences: 3

Context: ... to chunk to avoid OOM during convolution         padded_embeds = []         for chunk in padded_feature.split(se...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `padded_feature`

Occurrences: 5

Context: ...es.T.split(chunk_lengths.tolist(), dim=0)         padded_feature = nn.utils.rnn.pad_sequence(chunk_list, batch_fir...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `padded_mask_after_cnn`

Occurrences: 3

Context: ...eat_extract_output_lengths(chunk_lengths)         padded_mask_after_cnn = nn.utils.rnn.pad_sequence(             [torch.o...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `padded_tensor`

Occurrences: 5

Context: ...x()         dim = tensor_list[0].shape[0]         padded_tensor = torch.full(             size=(len(tensor_list),...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `padding_idx`

Occurrences: 4

Context: ...g):         super().__init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = c...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `padding_mask`

Occurrences: 4

Context: ...length = attention_mask.shape[-1]                 padding_mask = causal_mask[:, :, :, :mask_length] + attention_...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `padding_side`

Occurrences: 2

Context: ...n(self, tensor_list, tensor_len, padding_value=0, padding_side="right"):         """         Pads a sequence of ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `padding_value`

Occurrences: 2

Context: ..._and_mask_function(self, tensor_list, tensor_len, padding_value=0, padding_side="right"):         """         Pad...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `past_hidden`

Occurrences: 2

Context: ...lf.get_input_embeddings()(input_ids)              past_hidden = hidden_states[0][-1][:, -1:].to(last_id_hidden....

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `past_key_values`

Occurrences: 90

Context: ...eVisionBlock"]     _skip_keys_device_placement = "past_key_values"     _supports_flash_attn = True     _supports_sd...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `past_seen_tokens`

Occurrences: 12

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `patch_embed`

Occurrences: 2

Context: ...erge_size * self.spatial_merge_size          self.patch_embed = Qwen3OmniMoeVisionPatchEmbed(             confi...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `patch_pos_embeds`

Occurrences: 6

Context: ...r).to(device) * weight_tensor[:, :, None]         patch_pos_embeds = pos_embeds[0] + pos_embeds[1] + pos_embeds[2] +...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `patch_pos_embeds_permute`

Occurrences: 3

Context: ... * w for h, w in zip(grid_hs, grid_ws)])          patch_pos_embeds_permute = []         merge_size = self.config.spatial_mer...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `patch_size`

Occurrences: 8

Context: ... -> None:         super().__init__()         self.patch_size = config.patch_size         self.temporal_patch_s...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `pixel_values`

Occurrences: 12

Context: ...rn video_embeds      def get_image_features(self, pixel_values: torch.FloatTensor, image_grid_thw: Optional[torc...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `pixel_values_videos`

Occurrences: 12

Context: ...value)      def get_video_features(         self, pixel_values_videos: torch.FloatTensor, video_grid_thw: Optional[torc...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `pos_embed`

Occurrences: 9

Context: ...           config=config,         )          self.pos_embed = nn.Embedding(config.num_position_embeddings, co...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `pos_embeds`

Occurrences: 7

Context: ...lf.pos_embed.weight.dtype, device=device)         pos_embeds = self.pos_embed(idx_tensor).to(device) * weight_...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `pos_ids`

Occurrences: 3

Context: ...torch.prod(grid_thw, dim=1).sum().item())         pos_ids = torch.empty((total_tokens, 2), dtype=torch.long...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `position_embeddings`

Occurrences: 35

Context: ...y_pos_emb: Optional[torch.Tensor] = None,         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `position_id_per_seconds`

Occurrences: 5

Context: ...ken_id = self.config.audio_start_token_id         position_id_per_seconds = self.config.position_id_per_seconds          mr...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `position_ids`

Occurrences: 130

Context: ... T], here T is for text.                 temporal position_ids: [0, 1, 2, 3, 4]                 height position_...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `position_ids_expanded`

Occurrences: 4

Context: ...).expand(3, position_ids.shape[1], -1, 1)         position_ids_expanded = position_ids[:, :, None, :].float()  # shape (3...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `positional_embedding`

Occurrences: 7

Context: ...is, :]         self.register_buffer(             "positional_embedding",             torch.cat([torch.sin(scaled_time), ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `post_attention_layernorm`

Occurrences: 8

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = Qwen3OmniMoeThinkerTextRMSNorm(config.hidden_si...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `post_init`

Occurrences: 10

Context: ...e weights and apply final processing         self.post_init()      def _freeze_parameters(self):         for ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `pre_transformer`

Occurrences: 2

Context: ...le_rates + config.upsampling_ratios)         self.pre_transformer = Qwen3OmniMoeCode2WavTransformerModel._from_conf...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `predictor_result`

Occurrences: 4

Context: ...ce)  # hidden, last layer, last token             predictor_result = self.code_predictor.generate(                 i...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 4

Context: ... rope_deltas=self.rope_deltas,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `process_audio_info`

Occurrences: 1

Context: ... track in video, should same as the parameter in `process_audio_info`.         video_second_per_grid (`torch.LongTenso...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `process_vision_info`

Occurrences: 2

Context: ...ort librosa         >>> from qwen_vl_utils import process_vision_info         >>> from transformers import Qwen3OmniMoe...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import auto_docstring...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `q_embed`

Occurrences: 6

Context: ...queeze(-2).float(), sin.unsqueeze(-2).float()     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `q_norm`

Occurrences: 8

Context: ...bias=config.attention_bias         )         self.q_norm = Qwen3OmniMoeThinkerTextRMSNorm(             sel...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `q_proj`

Occurrences: 8

Context: ...mbed_dim, self.embed_dim, bias=True)         self.q_proj = nn.Linear(self.embed_dim, self.embed_dim, bias=...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `query_length`

Occurrences: 2

Context: ...reates a causal 4D mask of shape `(batch_size, 1, query_length, key_value_length)` from a 2D mask of shape      ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `query_sequence_length`

Occurrences: 1

Context: ...ntion is used or `(batch_size, 1,                 query_sequence_length, key_sequence_length)` if default attention is us...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `query_states`

Occurrences: 23

Context: ...    seq_length, _ = hidden_states.size()          query_states = self.q_proj(hidden_states).reshape(seq_length, ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `qwen_vl_utils`

Occurrences: 1

Context: ...lopen         >>> import librosa         >>> from qwen_vl_utils import process_vision_info         >>> from trans...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `register_buffer`

Occurrences: 8

Context: ...xis] * inv_timescales[np.newaxis, :]         self.register_buffer(             "positional_embedding",             ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `remain_audios`

Occurrences: 4

Context: ...= 0                 remain_images, remain_videos, remain_audios = image_nums, video_nums, audio_nums             ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `remain_images`

Occurrences: 3

Context: ... list = []                 st = 0                 remain_images, remain_videos, remain_audios = image_nums, video...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `remain_videos`

Occurrences: 4

Context: ...            st = 0                 remain_images, remain_videos, remain_audios = image_nums, video_nums, audio_nu...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `remove_index`

Occurrences: 3

Context: ...ken_indices: torch.Tensor, tokens_per_chunk: int, remove_index: int     ) -> list[tuple[int, int]]:         """ ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `repeat_interleave`

Occurrences: 2

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `repeat_kv`

Occurrences: 3

Context: ... return position_ids, mrope_position_deltas   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `repetition_penalty`

Occurrences: 1

Context: ...alker_config.codec_eos_token_id,                 "repetition_penalty": talker_repetition_penalty,                 "sup...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `requires_grad`

Occurrences: 2

Context: ...for param in self.parameters():             param.requires_grad = False         self._requires_grad = False      ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `residual_codes`

Occurrences: 7

Context: ...logits=None,         cache_position=None,         residual_codes=None,         trailing_text_hidden=None,         ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `return_audio`

Occurrences: 6

Context: ...        use_audio_in_video: bool = False,         return_audio: Optional[bool] = None,         thinker_max_new_t...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `return_dict_in_generate`

Occurrences: 3

Context: ...       output_hidden_states=True,                 return_dict_in_generate=True,             )             residual_codes = ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...text, audio=audios, images=images, videos=videos, return_tensors="pt", padding=True)          >>> # Generate      ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `right_pad`

Occurrences: 2

Context: ...      self.left_pad = math.ceil(pad)         self.right_pad = pad = self.left_pad      def forward(self, hidd...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `rms_norm_eps`

Occurrences: 16

Context: ...extRMSNorm(             self.head_dim, eps=config.rms_norm_eps         )  # unlike olmo, only on the head dim!  ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `role_token`

Occurrences: 5

Context: ...t_end_index = im_start_indexes[i + 1]             role_token = input_ids[0][im_start_index + 1]             # ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `rope_deltas`

Occurrences: 22

Context: ...usalLMOutputWithPast):     r"""     Args:         rope_deltas (`torch.LongTensor` of shape `(batch_size, )`, *o...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `rope_init_fn`

Occurrences: 6

Context: ... self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = sel...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `rope_theta`

Occurrences: 2

Context: ...       """         base = config.rope_parameters["rope_theta"]         dim = getattr(config, "head_dim", None)...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `rope_type`

Occurrences: 8

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `rot_pos_emb`

Occurrences: 2

Context: ...     self.gradient_checkpointing = False      def rot_pos_emb(self, grid_thw: torch.Tensor) -> torch.Tensor:   ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `rotary_emb`

Occurrences: 8

Context: ...idden_size, eps=config.rms_norm_eps)         self.rotary_emb = Qwen3OmniMoeThinkerTextRotaryEmbedding(config) ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `rotary_pos_emb`

Occurrences: 11

Context: ...Tensor,         cu_seqlens: torch.Tensor,         rotary_pos_emb: Optional[torch.Tensor] = None,         position_...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `rotate_half`

Occurrences: 5

Context: ...       return input_lengths, output_lengths   def rotate_half(x):     """Rotates half the hidden dims of the in...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `router_aux_loss_coef`

Occurrences: 6

Context: ...nfig.text_config.num_experts_per_tok         self.router_aux_loss_coef = config.text_config.router_aux_loss_coef        ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `router_indices`

Occurrences: 6

Context: ...pe=torch.float, dim=-1)         router_top_value, router_indices = torch.topk(router_logits, self.top_k, dim=-1)  ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `router_logits`

Occurrences: 19

Context: ...idden_states.reshape(-1, self.hidden_dim)         router_logits = F.linear(hidden_states, self.weight)  # (seq_le...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `router_per_expert_attention_mask`

Occurrences: 3

Context: ... with the same shape of tokens_per_expert         router_per_expert_attention_mask = (             attention_mask[None, :, :, None] ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `router_prob_per_expert`

Occurrences: 3

Context: ...e probability of routing to these experts         router_prob_per_expert = torch.mean(routing_weights, dim=0)     else:   ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `router_scores`

Occurrences: 4

Context: ... router_top_value.to(router_logits.dtype)         router_scores = torch.zeros_like(router_logits).scatter_(1, rou...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `router_top_value`

Occurrences: 12

Context: ...router_logits, dtype=torch.float, dim=-1)         router_top_value, router_indices = torch.topk(router_logits, self....

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `routing_weights`

Occurrences: 8

Context: ...aped = hidden_states.view(-1, hidden_dim)         routing_weights, selected_experts = self.router(hidden_states_res...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `row_idx`

Occurrences: 4

Context: ...  # Compute full-resolution positions             row_idx = block_rows[:, None, None, None] * merge_size + ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `sampling_rate`

Occurrences: 1

Context: ...'] ).read()), sr=self.processor.feature_extractor.sampling_rate) ]         >>> images, videos = process_vision_in...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `scale_embedding`

Occurrences: 1

Context: ...self.embed_scale = math.sqrt(embed_dim) if config.scale_embedding else 1.0         self.n_window = config.n_window ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `scaled_time`

Occurrences: 3

Context: ...nt * torch.arange(channels // 2).float())         scaled_time = torch.arange(length)[:, np.newaxis] * inv_times...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `second_per_grids`

Occurrences: 6

Context: ...qlens: Optional[torch.LongTensor] = None,         second_per_grids: Optional[torch.Tensor] = None,     ) -> tuple[to...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `segment_end_index`

Occurrences: 11

Context: ..._talker_user_parts(         self, im_start_index, segment_end_index, multimodal_mask, thinker_hidden, thinker_embed  ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `selected_experts`

Occurrences: 6

Context: ...tes.view(-1, hidden_dim)         routing_weights, selected_experts = self.router(hidden_states_reshaped)         fin...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `self_attn`

Occurrences: 10

Context: ...     self.embed_dim = config.d_model         self.self_attn = Qwen3OmniMoeAudioAttention(config)         self...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 2

Context: ...= Qwen3OmniMoeAudioAttention(config)         self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.dropo...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `self_attn_layer_scale`

Occurrences: 2

Context: ...ig.hidden_size, config.rms_norm_eps)         self.self_attn_layer_scale = Qwen3OmniMoeCode2WavLayerScale(config)         ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `seq_len`

Occurrences: 20

Context: ...         token_indices (`torch.Tensor` of shape `(seq_len, )`): A monotonically increasing list of         ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `seq_length`

Occurrences: 15

Context: ...""Input shape: Batch x Time x Channel"""          seq_length, _ = hidden_states.size()          query_states =...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `sequence_length`

Occurrences: 20

Context: ...lf,         attention_mask: torch.Tensor,         sequence_length: int,         target_length: int,         dtype: ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `set_input_embeddings`

Occurrences: 3

Context: ... -> nn.Module:         return self.conv1      def set_input_embeddings(self, value: nn.Module):         self.conv1 = val...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `shared_expert`

Occurrences: 2

Context: ...wen3OmniMoeTalkerTextExperts(config)         self.shared_expert = Qwen3OmniMoeTalkerTextMLP(             config, ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `shared_expert_gate`

Occurrences: 2

Context: ...d_expert_intermediate_size         )         self.shared_expert_gate = torch.nn.Linear(config.hidden_size, 1, bias=Fal...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `shared_expert_intermediate_size`

Occurrences: 1

Context: ...MLP(             config, intermediate_size=config.shared_expert_intermediate_size         )         self.shared_expert_gate = torch...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `shared_expert_output`

Occurrences: 4

Context: ...aped = hidden_states.view(-1, hidden_dim)         shared_expert_output = self.shared_expert(hidden_states_reshaped)     ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `shared_kwargs`

Occurrences: 3

Context: ...          return_audio = self.has_talker          shared_kwargs = {"use_audio_in_video": use_audio_in_video}     ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...> response = processor.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `sliding_attention`

Occurrences: 5

Context: ...ow = config.sliding_window if self.layer_type == "sliding_attention" else None      def forward(         self,       ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `sliding_window`

Occurrences: 12

Context: ...us post q_norm does not need reshape         self.sliding_window = None      def forward(         self,         hi...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `spatial_merge_size`

Occurrences: 24

Context: ... start_idx: int,         vision_idx: int,         spatial_merge_size: int,         t_index: list[torch.Tensor],       ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `spatial_merge_unit`

Occurrences: 1

Context: ... self.patch_size = config.patch_size         self.spatial_merge_unit = self.spatial_merge_size * self.spatial_merge_si...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `speaker_id`

Occurrences: 6

Context: ...         self, im_start_index, segment_end_index, speaker_id, thinker_embed, tts_pad_embed, tts_bos_embed, tts...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `special_audio_mask`

Occurrences: 5

Context: ...deo_mask = special_video_mask.all(-1)             special_audio_mask = (                 inputs_embeds                ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `special_image_mask`

Occurrences: 9

Context: ...    """         if input_ids is None:             special_image_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `special_video_mask`

Occurrences: 9

Context: ...age_mask = special_image_mask.all(-1)             special_video_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `src_len`

Occurrences: 1

Context: ...mask of size                 `(batch, 1, tgt_len, src_len)` where padding elements are indicated by very la...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `st_idx`

Occurrences: 14

Context: ... _ in range(multimodal_nums):                     st_idx = llm_pos_ids_list[-1].max() + 1 if len(llm_pos_i...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `start_idx`

Occurrences: 8

Context: ...get_llm_pos_ids_for_vision(         self,         start_idx: int,         vision_idx: int,         spatial_me...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `start_index`

Occurrences: 7

Context: ... left_context_size=25):         wavs = []         start_index = 0         while start_index < codes.shape[-1]: ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 2

Context: ...alities = ["image", "video", "audio", "text"]     supports_gradient_checkpointing = True     _no_split_modules = ["Qwen3OmniMoeDeco...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `suppress_tokens`

Occurrences: 1

Context: ...lty": talker_repetition_penalty,                 "suppress_tokens": talker_supppressed_tokens,                 "out...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `system_token_id`

Occurrences: 1

Context: ...m prompt             if role_token == self.config.system_token_id:                 continue             # Talker ta...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `t_index`

Occurrences: 14

Context: ...dx: int,         spatial_merge_size: int,         t_index: list[torch.Tensor],         grid_hs: list[torch....

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `t_ntoken_per_chunk`

Occurrences: 3

Context: ...he token values fall within successive ranges of `t_ntoken_per_chunk`.          For example, if `t_ntoken_per_chunk` i...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `tail_chunk_index`

Occurrences: 2

Context: ...    device=feature_lens.device,         )         tail_chunk_index = F.pad(chunk_num, (1, 0), value=-1).cumsum(0)[1:...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `talker_assistant_embeds`

Occurrences: 2

Context: ...d i == len(im_start_indexes) - 2:                 talker_assistant_embeds, talker_assistant_ids, trailing_text_hidden = sel...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `talker_assistant_ids`

Occurrences: 2

Context: ...es) - 2:                 talker_assistant_embeds, talker_assistant_ids, trailing_text_hidden = self._get_talker_assistan...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `talker_codes`

Occurrences: 2

Context: ...nd             **talker_kwargs,         )         talker_codes = (             torch.stack([hid[-1] for hid in t...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `talker_config`

Occurrences: 14

Context: ...ForConditionalGeneration._from_config(self.config.talker_config)         self.code2wav = Qwen3OmniMoeCode2Wav._fr...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `talker_do_sample`

Occurrences: 2

Context: ...       talker_max_new_tokens: int = 4096,         talker_do_sample: bool = True,         talker_top_k: int = 50,    ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `talker_input_embed`

Occurrences: 2

Context: ... <|im_start|> (assistant, user, system)")         talker_input_embed = torch.cat([embed.to(input_ids.device) for embed...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `talker_input_embeds`

Occurrences: 4

Context: ...chunk(3, dim=1)         )  # 3 * [1 1 d]          talker_input_embeds = []  # [1 t d]         talker_input_ids = []    ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `talker_input_id`

Occurrences: 2

Context: ...for embed in talker_input_embeds], dim=1)         talker_input_id = torch.cat([embed.to(input_ids.device) for embed...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `talker_input_ids`

Occurrences: 8

Context: ...embed=None,         generation_step=None,         talker_input_ids=None,         **kwargs,     ) -> MoeCausalLMOutpu...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `talker_kwargs`

Occurrences: 7

Context: ...ken_id": thinker_eos_token_id,         }          talker_kwargs = {}         token2wav_kwargs = {}         if ret...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `talker_max_new_tokens`

Occurrences: 2

Context: ...      thinker_eos_token_id: int = 151645,         talker_max_new_tokens: int = 4096,         talker_do_sample: bool = Tru...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `talker_repetition_penalty`

Occurrences: 2

Context: ...         talker_temperature: float = 0.9,         talker_repetition_penalty: float = 1.05,         **kwargs,     ):         i...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `talker_result`

Occurrences: 2

Context: ...e) for embed in talker_input_ids], dim=1)         talker_result = self.talker.generate(             inputs_embeds...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `talker_special_tokens`

Occurrences: 2

Context: ...o(input_ids.device)  # [1 t] # fmt: skip          talker_special_tokens = torch.tensor(             [[self.config.tts_bos...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `talker_supppressed_tokens`

Occurrences: 2

Context: ...batched inference with audio output")             talker_supppressed_tokens = [                 i                 for i in ra...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `talker_temperature`

Occurrences: 2

Context: ... = 50,         talker_top_p: float = 1.0,         talker_temperature: float = 0.9,         talker_repetition_penalty: ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `talker_top_k`

Occurrences: 2

Context: ...6,         talker_do_sample: bool = True,         talker_top_k: int = 50,         talker_top_p: float = 1.0,    ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `talker_top_p`

Occurrences: 2

Context: ...l = True,         talker_top_k: int = 50,         talker_top_p: float = 1.0,         talker_temperature: float =...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `talker_user_part`

Occurrences: 2

Context: ...ken == self.config.user_token_id:                 talker_user_part = self._get_talker_user_parts(                   ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `talker_wavs`

Occurrences: 2

Context: ...      .to(self.code2wav.device)         )         talker_wavs = self.code2wav.chunked_decode(talker_codes, chun...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `target_dtype`

Occurrences: 2

Context: ...en_states: torch.Tensor) -> torch.Tensor:         target_dtype = self.proj.weight.dtype         hidden_states = ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `target_length`

Occurrences: 4

Context: ...rch.Tensor,         sequence_length: int,         target_length: int,         dtype: torch.dtype,         device:...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `temporal_patch_size`

Occurrences: 6

Context: ...defines the temporal granularity.                 temporal_patch_size: The number of frames that compose one temporal p...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `tensor_len`

Occurrences: 6

Context: ...  def padded_and_mask_function(self, tensor_list, tensor_len, padding_value=0, padding_side="right"):         ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `tensor_list`

Occurrences: 5

Context: ...n_states)      def padded_and_mask_function(self, tensor_list, tensor_len, padding_value=0, padding_side="right...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `text_config`

Occurrences: 23

Context: ...g.vision_config)         self.vocab_size = config.text_config.vocab_size         self.model = Qwen3OmniMoeThink...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `text_len`

Occurrences: 10

Context: ...ision_start, ed_audio_start)                      text_len = min_ed - st                     if text_len != ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `text_position_ids`

Occurrences: 8

Context: ... == 3 and position_ids.shape[0] == 4:             text_position_ids = position_ids[0]             position_ids = posi...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `text_projection`

Occurrences: 4

Context: ...nfig.text_config.num_experts_per_tok         self.text_projection = Qwen3OmniMoeTalkerResizeMLP(config)         sel...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `tgt_len`

Occurrences: 1

Context: ...ttention mask of size                 `(batch, 1, tgt_len, src_len)` where padding elements are indicated b...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `thinker`

Occurrences: 11

Context: ...wen3OmniMoeThinkerConfig     base_model_prefix = "thinker"     _tied_weights_keys = {"lm_head.weight": "mod...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `thinker_config`

Occurrences: 4

Context: ...inkerForConditionalGeneration._from_config(config.thinker_config)         self.has_talker = config.enable_audio_ou...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `thinker_embed`

Occurrences: 7

Context: ...gment_end_index, multimodal_mask, thinker_hidden, thinker_embed     ):         user_talker_part = torch.empty(   ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `thinker_eos_token_id`

Occurrences: 2

Context: ...      thinker_max_new_tokens: int = 1024,         thinker_eos_token_id: int = 151645,         talker_max_new_tokens: int...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `thinker_hidden`

Occurrences: 7

Context: ..._start_index, segment_end_index, multimodal_mask, thinker_hidden, thinker_embed     ):         user_talker_part = ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `thinker_hidden_size`

Occurrences: 1

Context: ...it__()         self.linear_fc1 = nn.Linear(config.thinker_hidden_size, config.text_config.intermediate_size, bias=True)...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `thinker_kwargs`

Occurrences: 9

Context: ..."use_audio_in_video": use_audio_in_video}         thinker_kwargs = {             "max_new_tokens": thinker_max_new...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `thinker_max_new_tokens`

Occurrences: 2

Context: ...     return_audio: Optional[bool] = None,         thinker_max_new_tokens: int = 1024,         thinker_eos_token_id: int = ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `thinker_result`

Occurrences: 10

Context: ...kwargs["return_dict_in_generate"] = True          thinker_result = self.thinker.generate(input_ids=input_ids, **th...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `token_idx`

Occurrences: 8

Context: ..._experts:                 continue             _, token_idx = torch.where(expert_mask[expert_idx])           ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `token_indices`

Occurrences: 7

Context: ...pos_ids      def get_chunked_index(         self, token_indices: torch.Tensor, tokens_per_chunk: int, remove_inde...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `tokens_per_chunk`

Occurrences: 2

Context: ...index(         self, token_indices: torch.Tensor, tokens_per_chunk: int, remove_index: int     ) -> list[tuple[int, ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `tokens_per_expert`

Occurrences: 4

Context: ...rcentage of tokens routed to each experts         tokens_per_expert = torch.mean(expert_mask.float(), dim=0)         ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `tokens_per_second`

Occurrences: 2

Context: ...e frame is processed each second.                 tokens_per_second: This is a crucial parameter. It dictates how man...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `top_k`

Occurrences: 13

Context: ... config):         super().__init__()         self.top_k = config.num_experts_per_tok         self.num_exp...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `top_k_index`

Occurrences: 4

Context: ...elf,         hidden_states: torch.Tensor,         top_k_index: torch.Tensor,         top_k_weights: torch.Tenso...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `top_k_weights`

Occurrences: 6

Context: ...ensor,         top_k_index: torch.Tensor,         top_k_weights: torch.Tensor,     ) -> torch.Tensor:         fin...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `top_p`

Occurrences: 2

Context: ...e=True,                 top_k=50,                 top_p=0.8,                 output_hidden_states=True,  ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `torch`

Occurrences: 453

Context: ...import Optional, Union  import numpy as np import torch from torch import nn from torch.nn import Paramet...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `torch.nn`

Occurrences: 9

Context: ...umpy as np import torch from torch import nn from torch.nn import Parameter from torch.nn import functional ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `total_input_ids`

Occurrences: 2

Context: ... None or video_grid_thw is not None):             total_input_ids = input_ids             if attention_mask is not ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `total_tokens`

Occurrences: 2

Context: ...// 2)         device = freq_table.device          total_tokens = int(torch.prod(grid_thw, dim=1).sum().item())  ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `total_upsample`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.total_upsample = np.prod(config.upsample_rates + config.upsampli...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `trailing_text_hidden`

Occurrences: 13

Context: ...    Current generation step, used to track which `trailing_text_hidden` should be used.     """      generation_step: Op...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...   This file was automatically generated from src/transformers/models/qwen3_omni_moe/modular_qwen3_omni_moe.py. ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `tts_bos_embed`

Occurrences: 4

Context: ..._index, speaker_id, thinker_embed, tts_pad_embed, tts_bos_embed, tts_eos_embed     ):         assistant_hidden = ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `tts_bos_token_id`

Occurrences: 1

Context: ..._tokens = torch.tensor(             [[self.config.tts_bos_token_id, self.config.tts_eos_token_id, self.config.tts_pa...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `tts_eos_embed`

Occurrences: 4

Context: ..._id, thinker_embed, tts_pad_embed, tts_bos_embed, tts_eos_embed     ):         assistant_hidden = self.talker.tex...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `tts_eos_token_id`

Occurrences: 1

Context: ...      [[self.config.tts_bos_token_id, self.config.tts_eos_token_id, self.config.tts_pad_token_id]],             devi...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `tts_pad_embed`

Occurrences: 15

Context: ...=None,         trailing_text_hidden=None,         tts_pad_embed=None,         generation_step=None,         talke...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `tts_pad_token_id`

Occurrences: 3

Context: ...`torch.Tensor`):             Embedding tensor of `tts_pad_token_id`.         generation_step (`int`):             Ge...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Optional, Union  import numpy as np import...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `up_proj`

Occurrences: 8

Context: ... self.intermediate_size, bias=False)         self.up_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `upsample_rate`

Occurrences: 3

Context: ...onfig.decoder_dim // 2 ** (layer_idx + 1)         upsample_rate = config.upsample_rates[layer_idx]          block...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `upsample_rates`

Occurrences: 4

Context: ...** (layer_idx + 1)         upsample_rate = config.upsample_rates[layer_idx]          block = [             SnakeBe...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `upsampling_ratios`

Occurrences: 2

Context: ...upsample = np.prod(config.upsample_rates + config.upsampling_ratios)         self.pre_transformer = Qwen3OmniMoeCode2...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `urllib.request`

Occurrences: 1

Context: ...      >>> from io import BytesIO         >>> from urllib.request import urlopen         >>> import librosa        ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `urlopen`

Occurrences: 2

Context: ...rt BytesIO         >>> from urllib.request import urlopen         >>> import librosa         >>> from qwen_...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `use_audio_in_video`

Occurrences: 19

Context: ...tion_mask: Optional[torch.Tensor] = None,         use_audio_in_video: bool = False,         audio_seqlens: Optional[to...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `use_cache`

Occurrences: 39

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = False,         cache_position: ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `use_kernel_forward_from_hub`

Occurrences: 5

Context: ...mport GenerationMixin from ...integrations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask, ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `use_postshuffle_norm`

Occurrences: 7

Context: ...__(self, config: Qwen3OmniMoeVisionEncoderConfig, use_postshuffle_norm=False) -> None:         super().__init__()       ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `user_mm_mask`

Occurrences: 6

Context: ...      dtype=self.talker.dtype,         )          user_mm_mask = multimodal_mask[:, im_start_index:segment_end_i...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `user_talker_part`

Occurrences: 4

Context: ...ask, thinker_hidden, thinker_embed     ):         user_talker_part = torch.empty(             (1, segment_end_index ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `user_text_hidden`

Occurrences: 2

Context: ...t_index:segment_end_index][~user_mm_mask]         user_text_hidden = self.talker.text_projection(user_thinker_embed)...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `user_thinker_embed`

Occurrences: 2

Context: ...ser_talker_part[user_mm_mask] = mm_hidden         user_thinker_embed = thinker_embed[:, im_start_index:segment_end_ind...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `user_thinker_hidden_mm`

Occurrences: 2

Context: ...exists         if user_mm_mask.any():             user_thinker_hidden_mm = thinker_hidden[:, im_start_index:segment_end_in...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `user_token_id`

Occurrences: 1

Context: ...inputs             elif role_token == self.config.user_token_id:                 talker_user_part = self._get_tal...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `v_proj`

Occurrences: 8

Context: ...mbed_dim, self.embed_dim, bias=True)         self.v_proj = nn.Linear(self.embed_dim, self.embed_dim, bias=...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `value_states`

Occurrences: 23

Context: ...= repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_key_value_groups)  ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `variance_epsilon`

Occurrences: 12

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `vid_embed`

Occurrences: 2

Context: ...mask[visual_pos_masks]             for img_embed, vid_embed in zip(image_embeds_multiscale, video_embeds_mult...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `video_data_index`

Occurrences: 8

Context: ...                        )                         video_data_index, audio_data_index = 0, 0                         ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `video_embeds`

Occurrences: 7

Context: ...xel_values_videos.type(self.visual.dtype)         video_embeds = self.visual(pixel_values_videos, grid_thw=video...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `video_embeds_multiscale`

Occurrences: 3

Context: ...ues_videos is not None:             video_embeds, video_embeds_multiscale = self.get_video_features(pixel_values_videos, vi...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `video_features`

Occurrences: 5

Context: ...ures: Optional[torch.FloatTensor] = None,         video_features: Optional[torch.FloatTensor] = None,     ):      ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `video_grid_thw`

Occurrences: 27

Context: ...d_thw: Optional[torch.LongTensor] = None,         video_grid_thw: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `video_idx`

Occurrences: 11

Context: ..._ids.device,             )             image_idx, video_idx, audio_idx = 0, 0, 0             for i, input_ids...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `video_len`

Occurrences: 4

Context: ...                        )                         video_len = video_grid_thw[video_idx].prod() // (spatial_me...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `video_llm_pos_ids`

Occurrences: 7

Context: ...                ).float()                         video_llm_pos_ids = self.get_llm_pos_ids_for_vision(               ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `video_mask`

Occurrences: 12

Context: ...      visual_pos_masks = None         image_mask, video_mask = None, None         # 2. Merge text , audios , i...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `video_mask_joint`

Occurrences: 2

Context: ..._joint = image_mask[visual_pos_masks]             video_mask_joint = video_mask[visual_pos_masks]             for im...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `video_nums`

Occurrences: 4

Context: ...ds[attention_mask[i]]                 image_nums, video_nums, audio_nums = 0, 0, 0                 vision_star...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `video_second_per_grid`

Occurrences: 10

Context: ..._video=None,         cache_position=None,         video_second_per_grid=None,         **kwargs,     ) -> Union[tuple, Qwe...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `video_token_id`

Occurrences: 8

Context: ...age_token_id = self.config.image_token_id         video_token_id = self.config.video_token_id         audio_token_...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `vision_config`

Occurrences: 2

Context: ...l = Qwen3OmniMoeVisionEncoder._from_config(config.vision_config)         self.vocab_size = config.text_config.voc...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `vision_idx`

Occurrences: 5

Context: ...on(         self,         start_idx: int,         vision_idx: int,         spatial_merge_size: int,         t_...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `vision_start_indices`

Occurrences: 2

Context: ... video_nums, audio_nums = 0, 0, 0                 vision_start_indices = torch.argwhere(input_ids == vision_start_token_...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `vision_start_token_id`

Occurrences: 4

Context: ...dio_token_id = self.config.audio_token_id         vision_start_token_id = self.config.vision_start_token_id         audio...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `vision_tokens`

Occurrences: 4

Context: ...vision_start_token_id).squeeze(1)                 vision_tokens = input_ids[vision_start_indices + 1]            ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `visual_embeds`

Occurrences: 8

Context: ...es: torch.Tensor, visual_pos_masks: torch.Tensor, visual_embeds: torch.Tensor     ):         visual_pos_masks = v...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `visual_embeds_multiscale`

Occurrences: 5

Context: ...= self.get_input_embeddings()(input_ids)          visual_embeds_multiscale = None         visual_pos_masks = None         im...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `visual_embeds_multiscale_joint`

Occurrences: 4

Context: ...l_pos_masks = video_mask | image_mask             visual_embeds_multiscale_joint = ()             image_mask_joint = image_mask[vi...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `visual_pos_masks`

Occurrences: 25

Context: ...sor] = None,         # args for deepstack         visual_pos_masks: Optional[torch.Tensor] = None,         deepstack...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `visual_seqlen`

Occurrences: 2

Context: ...tack visual embeddings. The shape is (num_layers, visual_seqlen, embed_dim).             The feature is extracted...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `vocab_size`

Occurrences: 28

Context: ...lf.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size          self.embed_tokens = ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `w_idxs`

Occurrences: 4

Context: ...ace(0, self.num_grid_per_side - 1, h)             w_idxs = torch.linspace(0, self.num_grid_per_side - 1, w...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `w_idxs_ceil`

Occurrences: 3

Context: ....clip(max=self.num_grid_per_side - 1)             w_idxs_ceil = (w_idxs.int() + 1).clip(max=self.num_grid_per_s...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `w_idxs_floor`

Occurrences: 4

Context: ...          h_idxs_floor = h_idxs.int()             w_idxs_floor = w_idxs.int()             h_idxs_ceil = (h_idxs....

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `w_index`

Occurrences: 2

Context: ...index), -1, llm_grid_w).flatten().float()         w_index = torch.arange(llm_grid_w).view(1, 1, -1).expand(...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `wav_chunk`

Occurrences: 2

Context: ...art_index - context_size : end_index]             wav_chunk = self(codes_chunk)             wavs.append(wav_c...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `weight_list`

Occurrences: 3

Context: ...        idx_list = [[] for _ in range(4)]         weight_list = [[] for _ in range(4)]          for t, h, w in ...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `weight_tensor`

Occurrences: 2

Context: ...dx_list, dtype=torch.long, device=device)         weight_tensor = torch.tensor(weight_list, dtype=self.pos_embed....

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `window_aftercnn`

Occurrences: 4

Context: ...sk_after_cnn]         cu_chunk_lens = [0]         window_aftercnn = padded_mask_after_cnn.shape[-1] * (self.n_windo...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `window_size`

Occurrences: 1

Context: ...ttention" in self.config.layer_types         self.window_size = config.sliding_window          # Initialize wei...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

### `zeros_like`

Occurrences: 4

Context: ...torch.Tensor:         final_hidden_states = torch.zeros_like(hidden_states)         num_experts = top_k_weight...

[View in documentation](modeling_qwen3_omni_moe.py_docs.md)

