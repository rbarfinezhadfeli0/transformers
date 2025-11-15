# Keywords: modeling_falcon.py

**File**: `src/transformers/models/falcon/modeling_falcon.py`
**Keywords extracted**: 267

---

## Keyword Index

### `AttentionMaskConverter`

Occurrences: 4

Context: ...xin from ...modeling_attn_mask_utils import (     AttentionMaskConverter, ) from ...modeling_flash_attention_utils import ...

[View in documentation](modeling_falcon.py_docs.md)

### `AutoTokenizer`

Occurrences: 5

Context: ...ds`.              Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_falcon.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, LayerNorm, MSELoss from torch....

[View in documentation](modeling_falcon.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 3

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutputWithPastAndCrossAttentions,     CausalLMOutputWithCrossAttentions,     Quest...

[View in documentation](modeling_falcon.py_docs.md)

### `BloomAttention`

Occurrences: 1

Context: ...ied from transformers.models.bloom.modeling_bloom.BloomAttention._merge_heads     def _merge_heads(self, x: torch....

[View in documentation](modeling_falcon.py_docs.md)

### `Cache`

Occurrences: 9

Context: ... import get_activation from ...cache_utils import Cache, DynamicCache, StaticCache from ...generation imp...

[View in documentation](modeling_falcon.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...odel."""  import math from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_falcon.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 4

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, LayerNorm, MSELoss from torch.nn import function...

[View in documentation](modeling_falcon.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ... get_activation from ...cache_utils import Cache, DynamicCache, StaticCache from ...generation import Generation...

[View in documentation](modeling_falcon.py_docs.md)

### `FalconAttention`

Occurrences: 6

Context: ...)     out = residual + out     return out   class FalconAttention(nn.Module):     def __init__(self, config: Falcon...

[View in documentation](modeling_falcon.py_docs.md)

### `FalconConfig`

Occurrences: 11

Context: ...     logging, ) from .configuration_falcon import FalconConfig   if is_flash_attn_available():     from ...model...

[View in documentation](modeling_falcon.py_docs.md)

### `FalconDecoderLayer`

Occurrences: 3

Context: ...sh_attention_2": FalconFlashAttention2, }   class FalconDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_falcon.py_docs.md)

### `FalconFlashAttention2`

Occurrences: 2

Context: ...      return attn_output, attention_probs   class FalconFlashAttention2(FalconAttention):     """     Falcon flash attent...

[View in documentation](modeling_falcon.py_docs.md)

### `FalconForCausalLM`

Occurrences: 2

Context: ...ts tied to the input embeddings).     """ ) class FalconForCausalLM(FalconPreTrainedModel, GenerationMixin):     _tie...

[View in documentation](modeling_falcon.py_docs.md)

### `FalconForQuestionAnswering`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class FalconForQuestionAnswering(FalconPreTrainedModel):     def __init__(self, co...

[View in documentation](modeling_falcon.py_docs.md)

### `FalconForSequenceClassification`

Occurrences: 3

Context: ...classification head on top (linear layer).      [`FalconForSequenceClassification`] uses the last token in order to do the classifi...

[View in documentation](modeling_falcon.py_docs.md)

### `FalconForTokenClassification`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class FalconForTokenClassification(FalconPreTrainedModel):     def __init__(self, co...

[View in documentation](modeling_falcon.py_docs.md)

### `FalconLinear`

Occurrences: 6

Context: ...p these characteristics in the final model. class FalconLinear(nn.Linear):     def forward(self, input: torch.Te...

[View in documentation](modeling_falcon.py_docs.md)

### `FalconMLP`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class FalconMLP(nn.Module):     def __init__(self, config: Falcon...

[View in documentation](modeling_falcon.py_docs.md)

### `FalconModel`

Occurrences: 6

Context: ...pa"         return config   @auto_docstring class FalconModel(FalconPreTrainedModel):     def __init__(self, co...

[View in documentation](modeling_falcon.py_docs.md)

### `FalconPreTrainedModel`

Occurrences: 7

Context: ...turn output, attn_weights   @auto_docstring class FalconPreTrainedModel(PreTrainedModel):     config: FalconConfig     ba...

[View in documentation](modeling_falcon.py_docs.md)

### `FalconRotaryEmbedding`

Occurrences: 2

Context: ...ama.LlamaRotaryEmbedding with Llama->Falcon class FalconRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_falcon.py_docs.md)

### `FloatTensor`

Occurrences: 2

Context: ...r] = None,         attention_mask: Optional[torch.FloatTensor] = None,         inputs_embeds: Optional[torch.Fl...

[View in documentation](modeling_falcon.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...namicCache, StaticCache from ...generation import GenerationMixin from ...modeling_attn_mask_utils import (     Att...

[View in documentation](modeling_falcon.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ash_attn_available from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_falcon.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...ing=utf-8 # Copyright 2023 the Falcon authors and HuggingFace Inc. team.  All rights reserved. # # Licensed und...

[View in documentation](modeling_falcon.py_docs.md)

### `LayerNorm`

Occurrences: 7

Context: ...ch.nn import BCEWithLogitsLoss, CrossEntropyLoss, LayerNorm, MSELoss from torch.nn import functional as F  fr...

[View in documentation](modeling_falcon.py_docs.md)

### `LlamaRotaryEmbedding`

Occurrences: 1

Context: ...ied from transformers.models.llama.modeling_llama.LlamaRotaryEmbedding with Llama->Falcon class FalconRotaryEmbedding(nn...

[View in documentation](modeling_falcon.py_docs.md)

### `LongTensor`

Occurrences: 26

Context: ...orch.Tensor,         position_ids: Optional[torch.LongTensor] = None,         layer_past: Optional[Cache] = No...

[View in documentation](modeling_falcon.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...         # Transformer blocks         self.h = nn.ModuleList([FalconDecoderLayer(config, layer_idx=i) for i in...

[View in documentation](modeling_falcon.py_docs.md)

### `Optional`

Occurrences: 66

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_falcon.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_falcon.py_docs.md)

### `PreTrainedModel`

Occurrences: 3

Context: ...amic_rope_update, ) from ...modeling_utils import PreTrainedModel from ...utils import (     auto_docstring,     lo...

[View in documentation](modeling_falcon.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 10

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_falcon.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Falcon model."""  import math from collections.ab...

[View in documentation](modeling_falcon.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 3

Context: ...tions,     CausalLMOutputWithCrossAttentions,     QuestionAnsweringModelOutput,     SequenceClassifierOutputWithPast,     TokenC...

[View in documentation](modeling_falcon.py_docs.md)

### `RoCm`

Occurrences: 1

Context: ... TODO: Should be removed once Flash Attention for RoCm is bumped to 2.1.         # flash_attn<2.1 genera...

[View in documentation](modeling_falcon.py_docs.md)

### `SequenceClassifierOutputWithPast`

Occurrences: 3

Context: ...Attentions,     QuestionAnsweringModelOutput,     SequenceClassifierOutputWithPast,     TokenClassifierOutput, ) from ...modeling_ro...

[View in documentation](modeling_falcon.py_docs.md)

### `StaticCache`

Occurrences: 2

Context: ...n from ...cache_utils import Cache, DynamicCache, StaticCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_falcon.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...Output,     SequenceClassifierOutputWithPast,     TokenClassifierOutput, ) from ...modeling_rope_utils import (     ROPE_...

[View in documentation](modeling_falcon.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ....num_heads != self.hidden_size:             raise ValueError(                 f"`hidden_size` must be divisibl...

[View in documentation](modeling_falcon.py_docs.md)

### `__init__`

Occurrences: 20

Context: ...sor  # fix linting for `register_buffer`      def __init__(self, config: FalconConfig, device=None):        ...

[View in documentation](modeling_falcon.py_docs.md)

### `_check_and_enable_sdpa`

Occurrences: 2

Context: ... from transformers.modeling_utils.PreTrainedModel._check_and_enable_sdpa     @classmethod     def _check_and_enable_sdpa(c...

[View in documentation](modeling_falcon.py_docs.md)

### `_flash_attention_forward`

Occurrences: 2

Context: ...    from ...modeling_flash_attention_utils import _flash_attention_forward  logger = logging.get_logger(__name__)   # NOTE(H...

[View in documentation](modeling_falcon.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...le_fullgraph = True      @torch.no_grad()     def _init_weights(self, module: nn.Module):         """Initialize t...

[View in documentation](modeling_falcon.py_docs.md)

### `_merge_heads`

Occurrences: 3

Context: ...ormers.models.bloom.modeling_bloom.BloomAttention._merge_heads     def _merge_heads(self, x: torch.Tensor) -> to...

[View in documentation](modeling_falcon.py_docs.md)

### `_prepare_4d_causal_attention_mask_with_cache_position`

Occurrences: 3

Context: ...causal mask here (4D).         causal_mask = self._prepare_4d_causal_attention_mask_with_cache_position(             attention_mask,             sequence...

[View in documentation](modeling_falcon.py_docs.md)

### `_split_heads`

Occurrences: 3

Context: ...itecture or not self.multi_query) else 1      def _split_heads(self, fused_qkv: torch.Tensor) -> tuple[torch.Ten...

[View in documentation](modeling_falcon.py_docs.md)

### `_update_causal_mask`

Occurrences: 2

Context: ...position.unsqueeze(0)          causal_mask = self._update_causal_mask(             attention_mask, inputs_embeds, cache...

[View in documentation](modeling_falcon.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...tions = () if output_attentions else None         all_hidden_states = () if output_hidden_states else None          f...

[View in documentation](modeling_falcon.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...idden_states, position_ids=position_ids)          all_self_attentions = () if output_attentions else None         all_h...

[View in documentation](modeling_falcon.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 4

Context: ...ied from transformers.models.llama.modeling_llama.apply_rotary_pos_emb def apply_rotary_pos_emb(q, k, cos, sin, position...

[View in documentation](modeling_falcon.py_docs.md)

### `arange_tensor`

Occurrences: 2

Context: ...rc/transformers/models/t5/modeling_t5.py#L527     arange_tensor = ((attention_mask.cumsum(dim=-1) - 1) * attentio...

[View in documentation](modeling_falcon.py_docs.md)

### `attention_dropout`

Occurrences: 6

Context: ... self.hidden_size, bias=config.bias)         self.attention_dropout = nn.Dropout(config.attention_dropout)         se...

[View in documentation](modeling_falcon.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ...idden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_falcon.py_docs.md)

### `attention_layernorm_out`

Occurrences: 5

Context: ....config.num_ln_in_parallel_attn == 2:             attention_layernorm_out = self.ln_attn(hidden_states)             mlp_lay...

[View in documentation](modeling_falcon.py_docs.md)

### `attention_logits`

Occurrences: 3

Context: ...tention_scores.to(torch.float32)                  attention_logits = attention_scores + alibi.view(batch_size, self....

[View in documentation](modeling_falcon.py_docs.md)

### `attention_mask`

Occurrences: 61

Context: ...), sin.to(dtype=x.dtype)   def build_alibi_tensor(attention_mask: torch.Tensor, num_heads: int, dtype: torch.dtype...

[View in documentation](modeling_falcon.py_docs.md)

### `attention_output`

Occurrences: 3

Context: ...hidden_states)          # Self attention.         attention_output, attn_weights = self.self_attention(             ...

[View in documentation](modeling_falcon.py_docs.md)

### `attention_probs`

Occurrences: 6

Context: ...usal=is_causal,                 )                 attention_probs = None                 attn_output = attn_output....

[View in documentation](modeling_falcon.py_docs.md)

### `attention_probs_reshaped`

Occurrences: 2

Context: ..., num_heads, q_length, kv_length]                 attention_probs_reshaped = attention_probs.view(batch_size, self.num_heads...

[View in documentation](modeling_falcon.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ..._FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = rope_init_fn(self.config, device)          self...

[View in documentation](modeling_falcon.py_docs.md)

### `attention_scores`

Occurrences: 12

Context: ...usal=is_causal,                 )                 attention_scores = None             else:                 attentio...

[View in documentation](modeling_falcon.py_docs.md)

### `attn_dropout`

Occurrences: 2

Context: ...upported when `use_flash_attn` is True")          attn_dropout = self.config.attention_dropout if self.training ...

[View in documentation](modeling_falcon.py_docs.md)

### `attn_mask`

Occurrences: 4

Context: ... is bugged with non-contiguous inputs with custom attn_mask,             # Reference: https://github.com/pyto...

[View in documentation](modeling_falcon.py_docs.md)

### `attn_output`

Occurrences: 28

Context: ...mask is None and query_length > 1                 attn_output = torch.nn.functional.scaled_dot_product_attentio...

[View in documentation](modeling_falcon.py_docs.md)

### `attn_weights`

Occurrences: 6

Context: ...flash_attn_uses_top_left_mask,         )          attn_weights = attn_output.reshape(batch_size, query_length, s...

[View in documentation](modeling_falcon.py_docs.md)

### `auto_docstring`

Occurrences: 12

Context: ...import PreTrainedModel from ...utils import (     auto_docstring,     logging, ) from .configuration_falcon import...

[View in documentation](modeling_falcon.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...el(PreTrainedModel):     config: FalconConfig     base_model_prefix = "transformer"     supports_gradient_checkpointi...

[View in documentation](modeling_falcon.py_docs.md)

### `batch_size`

Occurrences: 81

Context: ...sition_ids] and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k...

[View in documentation](modeling_falcon.py_docs.md)

### `batch_size_and_num_heads`

Occurrences: 2

Context: ...ch_size, seq_length, num_heads * head_dim         batch_size_and_num_heads, seq_length, _ = x.shape         batch_size = bat...

[View in documentation](modeling_falcon.py_docs.md)

### `broadcast_to`

Occurrences: 2

Context: ...alue = qkv[:, :, :, [-1]]             key = torch.broadcast_to(key, query.shape)             value = torch.broad...

[View in documentation](modeling_falcon.py_docs.md)

### `build_alibi_tensor`

Occurrences: 3

Context: ...os.to(dtype=x.dtype), sin.to(dtype=x.dtype)   def build_alibi_tensor(attention_mask: torch.Tensor, num_heads: int, dty...

[View in documentation](modeling_falcon.py_docs.md)

### `cache_kwargs`

Occurrences: 6

Context: ...)          if layer_past is not None:             cache_kwargs = {"cache_position": cache_position}             ...

[View in documentation](modeling_falcon.py_docs.md)

### `cache_position`

Occurrences: 27

Context: ...         output_attentions: bool = False,         cache_position: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modeling_falcon.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...from ...activations import get_activation from ...cache_utils import Cache, DynamicCache, StaticCache from ...g...

[View in documentation](modeling_falcon.py_docs.md)

### `causal_mask`

Occurrences: 24

Context: ...sition_ids = cache_position.unsqueeze(0)          causal_mask = self._update_causal_mask(             attention...

[View in documentation](modeling_falcon.py_docs.md)

### `classifier_dropout`

Occurrences: 6

Context: ...= FalconModel(config)         if getattr(config, "classifier_dropout", None) is not None:             classifier_dropo...

[View in documentation](modeling_falcon.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...se. """PyTorch Falcon model."""  import math from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_falcon.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modeling_falcon.py_docs.md)

### `configuration_falcon`

Occurrences: 1

Context: ...import (     auto_docstring,     logging, ) from .configuration_falcon import FalconConfig   if is_flash_attn_available(...

[View in documentation](modeling_falcon.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...        return causal_mask   @auto_docstring(     custom_intro="""     The Falcon Model transformer with a langu...

[View in documentation](modeling_falcon.py_docs.md)

### `device_type`

Occurrences: 5

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_falcon.py_docs.md)

### `dropout_add`

Occurrences: 4

Context: ...ied from transformers.models.bloom.modeling_bloom.dropout_add def dropout_add(x: torch.Tensor, residual: torch....

[View in documentation](modeling_falcon.py_docs.md)

### `dropout_p`

Occurrences: 2

Context: ...    attn_mask=attention_mask,                     dropout_p=0.0,                     is_causal=is_causal,    ...

[View in documentation](modeling_falcon.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: ..._rope_utils import (     ROPE_INIT_FUNCTIONS,     dynamic_rope_update, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modeling_falcon.py_docs.md)

### `embed_dim`

Occurrences: 3

Context: ...):         super().__init__(config)          self.embed_dim = config.hidden_size         self.num_heads = con...

[View in documentation](modeling_falcon.py_docs.md)

### `end_logits`

Occurrences: 7

Context: ...qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         start_logits = ...

[View in documentation](modeling_falcon.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_falcon.py_docs.md)

### `end_positions`

Occurrences: 8

Context: ...tions: Optional[torch.LongTensor] = None,         end_positions: Optional[torch.LongTensor] = None,         outpu...

[View in documentation](modeling_falcon.py_docs.md)

### `extra_base`

Occurrences: 2

Context: ...      if closest_power_of_2 != num_heads:         extra_base = torch.tensor(             2 ** (-(2 ** -(math.l...

[View in documentation](modeling_falcon.py_docs.md)

### `extra_powers`

Occurrences: 2

Context: ...wer_of_2, num_heads - closest_power_of_2)         extra_powers = torch.arange(1, 1 + 2 * num_remaining_heads, 2,...

[View in documentation](modeling_falcon.py_docs.md)

### `ffn_hidden_size`

Occurrences: 2

Context: ....dense_h_to_4h = FalconLinear(hidden_size, config.ffn_hidden_size, bias=config.bias)         self.act = get_activat...

[View in documentation](modeling_falcon.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...                (sequence_length, target_length), fill_value=min_dtype, dtype=dtype, device=cache_position.dev...

[View in documentation](modeling_falcon.py_docs.md)

### `flash_attn`

Occurrences: 3

Context: ...sh Attention for RoCm is bumped to 2.1.         # flash_attn<2.1 generates top-left aligned causal mask, while...

[View in documentation](modeling_falcon.py_docs.md)

### `flash_attn_supports_top_left_mask`

Occurrences: 2

Context: ..., ) from ...modeling_flash_attention_utils import flash_attn_supports_top_left_mask, is_flash_attn_available from ...modeling_layers ...

[View in documentation](modeling_falcon.py_docs.md)

### `forward`

Occurrences: 16

Context: ...nal model. class FalconLinear(nn.Linear):     def forward(self, input: torch.Tensor) -> torch.Tensor:      ...

[View in documentation](modeling_falcon.py_docs.md)

### `functional`

Occurrences: 3

Context: ...ropyLoss, LayerNorm, MSELoss from torch.nn import functional as F  from ... import initialization as init from...

[View in documentation](modeling_falcon.py_docs.md)

### `fused_qkv`

Occurrences: 21

Context: ...f.multi_query) else 1      def _split_heads(self, fused_qkv: torch.Tensor) -> tuple[torch.Tensor, torch.Tenso...

[View in documentation](modeling_falcon.py_docs.md)

### `get_activation`

Occurrences: 2

Context: ...initialization as init from ...activations import get_activation from ...cache_utils import Cache, DynamicCache, S...

[View in documentation](modeling_falcon.py_docs.md)

### `get_autocast_dtype`

Occurrences: 2

Context: ...       target_dtype = (                     torch.get_autocast_dtype(device_type)                     if hasattr(torch...

[View in documentation](modeling_falcon.py_docs.md)

### `get_autocast_gpu_dtype`

Occurrences: 1

Context: ...t_autocast_dtype")                     else torch.get_autocast_gpu_dtype()                 )             # Handle the case...

[View in documentation](modeling_falcon.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.word_embeddings      d...

[View in documentation](modeling_falcon.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...import _flash_attention_forward  logger = logging.get_logger(__name__)   # NOTE(Hesslow): Unfortunately we did...

[View in documentation](modeling_falcon.py_docs.md)

### `get_max_cache_shape`

Occurrences: 1

Context: ...ache:             target_length = past_key_values.get_max_cache_shape()         else:             target_length = (    ...

[View in documentation](modeling_falcon.py_docs.md)

### `get_seq_length`

Occurrences: 7

Context: ...`past_key_values` is `None` else `past_key_values.get_seq_length()`             (`sequence_length` of input past k...

[View in documentation](modeling_falcon.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ..._dim, eps=config.layer_norm_epsilon)         self.gradient_checkpointing = False         self.rotary_emb = FalconRotaryEmb...

[View in documentation](modeling_falcon.py_docs.md)

### `hard_check_only`

Occurrences: 2

Context: ...ethod     def _check_and_enable_sdpa(cls, config, hard_check_only: bool = False):         _is_bettertransformer = g...

[View in documentation](modeling_falcon.py_docs.md)

### `head_dim`

Occurrences: 45

Context: ...osition_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k have the shape [ba...

[View in documentation](modeling_falcon.py_docs.md)

### `hidden_dropout`

Occurrences: 9

Context: ...  self.split_size = self.hidden_size         self.hidden_dropout = config.hidden_dropout         self.max_position...

[View in documentation](modeling_falcon.py_docs.md)

### `hidden_size`

Occurrences: 33

Context: ...dim = getattr(config, "head_dim", None) or config.hidden_size // config.num_attention_heads          attention_...

[View in documentation](modeling_falcon.py_docs.md)

### `hidden_states`

Occurrences: 41

Context: ...lf, input: torch.Tensor) -> torch.Tensor:         hidden_states = input @ self.weight.T         if self.bias is N...

[View in documentation](modeling_falcon.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modeling_falcon.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_falcon.py_docs.md)

### `initialization`

Occurrences: 2

Context: ... torch.nn import functional as F  from ... import initialization as init from ...activations import get_activation...

[View in documentation](modeling_falcon.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ....normal_(module.weight, mean=0.0, std=self.config.initializer_range)             if module.bias is not None:         ...

[View in documentation](modeling_falcon.py_docs.md)

### `input_dtype`

Occurrences: 5

Context: ..., num_heads, q_length, kv_length]                 input_dtype = attention_scores.dtype                 # `float...

[View in documentation](modeling_falcon.py_docs.md)

### `input_ids`

Occurrences: 34

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modeling_falcon.py_docs.md)

### `input_ids_length`

Occurrences: 10

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, input_ids_length)`):             `input_ids_length` = `sequence_le...

[View in documentation](modeling_falcon.py_docs.md)

### `input_layernorm`

Occurrences: 3

Context: ..., eps=config.layer_norm_epsilon)             self.input_layernorm = LayerNorm(hidden_size, eps=config.layer_norm_ep...

[View in documentation](modeling_falcon.py_docs.md)

### `input_tensor`

Occurrences: 6

Context: ...lf,         attention_mask: torch.Tensor,         input_tensor: torch.Tensor,         cache_position: torch.Tens...

[View in documentation](modeling_falcon.py_docs.md)

### `inputs_embeds`

Occurrences: 28

Context: ...n_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.LongTensor] = None,         use_c...

[View in documentation](modeling_falcon.py_docs.md)

### `inv_freq`

Occurrences: 8

Context: ...alcon class FalconRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_falcon.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modeling_falcon.py_docs.md)

### `inv_norm_factor`

Occurrences: 3

Context: ...      # Layer-wise attention scaling         self.inv_norm_factor = 1.0 / math.sqrt(self.head_dim)         self.bet...

[View in documentation](modeling_falcon.py_docs.md)

### `is_autocast_enabled`

Occurrences: 1

Context: ...nput_dtype == torch.float32:             if torch.is_autocast_enabled():                 target_dtype = (              ...

[View in documentation](modeling_falcon.py_docs.md)

### `is_causal`

Occurrences: 12

Context: ...gs = config.max_position_embeddings          self.is_causal = True         self.layer_idx = layer_idx        ...

[View in documentation](modeling_falcon.py_docs.md)

### `is_flash_attn_available`

Occurrences: 2

Context: ...n_utils import flash_attn_supports_top_left_mask, is_flash_attn_available from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_falcon.py_docs.md)

### `is_training`

Occurrences: 1

Context: ...y_values_length=past_seen_tokens,                 is_training=self.training,             ):                 ret...

[View in documentation](modeling_falcon.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return q...

[View in documentation](modeling_falcon.py_docs.md)

### `k_seqlen`

Occurrences: 1

Context: ...eware that with flash_attn<2.1, using q_seqlen != k_seqlen (except for the case q_seqlen == 1) produces a wr...

[View in documentation](modeling_falcon.py_docs.md)

### `key_layer`

Occurrences: 27

Context: ...ength, num_heads, head_dim]         (query_layer, key_layer, value_layer) = self._split_heads(fused_qkv)     ...

[View in documentation](modeling_falcon.py_docs.md)

### `key_length`

Occurrences: 2

Context: ...be of shape (batch_size, num_heads, query_length, key_length)     # => here we set (batch_size=1, num_heads=nu...

[View in documentation](modeling_falcon.py_docs.md)

### `key_value_length`

Occurrences: 4

Context: ...l 4D mask of shape `(batch_size, 1, query_length, key_value_length)` from a 2D mask of shape         `(batch_size, k...

[View in documentation](modeling_falcon.py_docs.md)

### `kv_length`

Occurrences: 7

Context: ...lue_layer, self.layer_idx, cache_kwargs)          kv_length = key_layer.shape[-2]         if (             se...

[View in documentation](modeling_falcon.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...odelOutputWithPastAndCrossAttentions(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_falcon.py_docs.md)

### `last_non_pad_token`

Occurrences: 4

Context: ... if self.config.pad_token_id is None:             last_non_pad_token = -1         elif input_ids is not None:         ...

[View in documentation](modeling_falcon.py_docs.md)

### `layer_idx`

Occurrences: 11

Context: ...le):     def __init__(self, config: FalconConfig, layer_idx=None):         super().__init__()          self.c...

[View in documentation](modeling_falcon.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 6

Context: ...ion_layernorm = LayerNorm(hidden_size, eps=config.layer_norm_epsilon)             self.input_layernorm = LayerNorm(hid...

[View in documentation](modeling_falcon.py_docs.md)

### `layer_past`

Occurrences: 10

Context: ...n_ids: Optional[torch.LongTensor] = None,         layer_past: Optional[Cache] = None,         use_cache: bool ...

[View in documentation](modeling_falcon.py_docs.md)

### `lm_head`

Occurrences: 4

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "transformer.word_embeddings.weight"}   ...

[View in documentation](modeling_falcon.py_docs.md)

### `lm_logits`

Occurrences: 4

Context: ...(logits_to_keep, int) else logits_to_keep         lm_logits = self.lm_head(hidden_states[:, slice_indices, :]...

[View in documentation](modeling_falcon.py_docs.md)

### `ln_attn`

Occurrences: 2

Context: ...r norm before self-attention                 self.ln_attn = LayerNorm(hidden_size, eps=config.layer_norm_ep...

[View in documentation](modeling_falcon.py_docs.md)

### `ln_f`

Occurrences: 2

Context: ...ayers)])          # Final Layer Norm         self.ln_f = LayerNorm(self.embed_dim, eps=config.layer_norm...

[View in documentation](modeling_falcon.py_docs.md)

### `ln_mlp`

Occurrences: 2

Context: ...he layer norm before the MLP                 self.ln_mlp = LayerNorm(hidden_size, eps=config.layer_norm_ep...

[View in documentation](modeling_falcon.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modeling_falcon.py_docs.md)

### `loss_fct`

Occurrences: 12

Context: ...fig.problem_type == "regression":                 loss_fct = MSELoss()                 if self.num_labels ==...

[View in documentation](modeling_falcon.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(                 lm_logits,                 label...

[View in documentation](modeling_falcon.py_docs.md)

### `mask_length`

Occurrences: 4

Context: ...ntiguous memory for in-place edit                 mask_length = attention_mask.shape[-1]                 paddin...

[View in documentation](modeling_falcon.py_docs.md)

### `masked_fill`

Occurrences: 2

Context: ...*alibi.shape[1:])             causal_mask = torch.masked_fill(                 alibi / math.sqrt(self.config.hi...

[View in documentation](modeling_falcon.py_docs.md)

### `math`

Occurrences: 8

Context: ... the License. """PyTorch Falcon model."""  import math from collections.abc import Callable from typing ...

[View in documentation](modeling_falcon.py_docs.md)

### `matmul_result`

Occurrences: 2

Context: ...se(attn_output)             else:                 matmul_result = query_layer @ key_layer.transpose(-1, -2)      ...

[View in documentation](modeling_falcon.py_docs.md)

### `max_length`

Occurrences: 1

Context: ..., num_heads=num_heads, query_length=1, key_length=max_length)     # => the query_length dimension will then be...

[View in documentation](modeling_falcon.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_falcon.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...ce=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_falcon.py_docs.md)

### `min_dtype`

Occurrences: 6

Context: ...= input_tensor.dtype, input_tensor.device         min_dtype = torch.finfo(dtype).min         batch_size, sequ...

[View in documentation](modeling_falcon.py_docs.md)

### `mlp_layernorm_out`

Occurrences: 5

Context: ...orm_out = self.ln_attn(hidden_states)             mlp_layernorm_out = self.ln_mlp(hidden_states)         else:       ...

[View in documentation](modeling_falcon.py_docs.md)

### `mlp_output`

Occurrences: 3

Context: ...= attention_layernorm_out          # MLP.         mlp_output = self.mlp(mlp_layernorm_out)          if self.co...

[View in documentation](modeling_falcon.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_attn_mask_utils import (     AttentionMaskConverter, ) from ...mo...

[View in documentation](modeling_falcon.py_docs.md)

### `modeling_bloom`

Occurrences: 2

Context: ...(dtype)   # Copied from transformers.models.bloom.modeling_bloom.dropout_add def dropout_add(x: torch.Tensor, resi...

[View in documentation](modeling_falcon.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 2

Context: ...ls import (     AttentionMaskConverter, ) from ...modeling_flash_attention_utils import flash_attn_supports_top_left_mask, is_flas...

[View in documentation](modeling_falcon.py_docs.md)

### `modeling_gptj`

Occurrences: 1

Context: ...method     # Copied from transformers.models.gptj.modeling_gptj.GPTJModel._prepare_4d_causal_attention_mask_with_...

[View in documentation](modeling_falcon.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...ts_top_left_mask, is_flash_attn_available from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_falcon.py_docs.md)

### `modeling_llama`

Occurrences: 3

Context: ...lf.bias   # Copied from transformers.models.llama.modeling_llama.rotate_half def rotate_half(x):     """Rotates ha...

[View in documentation](modeling_falcon.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutputWithPastAndCrossAtten...

[View in documentation](modeling_falcon.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...putWithPast,     TokenClassifierOutput, ) from ...modeling_rope_utils import (     ROPE_INIT_FUNCTIONS,     dynamic_rop...

[View in documentation](modeling_falcon.py_docs.md)

### `modeling_utils`

Occurrences: 2

Context: ...NIT_FUNCTIONS,     dynamic_rope_update, ) from ...modeling_utils import PreTrainedModel from ...utils import (    ...

[View in documentation](modeling_falcon.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_falcon.py_docs.md)

### `multi_query`

Occurrences: 5

Context: ...ention_heads) * self.head_dim         elif config.multi_query:             qkv_out_dim = self.hidden_size + 2 *...

[View in documentation](modeling_falcon.py_docs.md)

### `new_decoder_architecture`

Occurrences: 12

Context: ...elf.beta = self.inv_norm_factor         if config.new_decoder_architecture:             qkv_out_dim = (config.num_kv_heads *...

[View in documentation](modeling_falcon.py_docs.md)

### `new_embeddings`

Occurrences: 4

Context: ...rd_embeddings      def set_input_embeddings(self, new_embeddings: torch.Tensor):         self.word_embeddings = ne...

[View in documentation](modeling_falcon.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...    return inv_freq, attention_factor      @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modeling_falcon.py_docs.md)

### `non_pad_mask`

Occurrences: 2

Context: ...ken that is not equal to pad_token_id             non_pad_mask = (input_ids != self.config.pad_token_id).to(logi...

[View in documentation](modeling_falcon.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ..."head_dim", None) or config.hidden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this...

[View in documentation](modeling_falcon.py_docs.md)

### `num_heads`

Occurrences: 59

Context: ... build_alibi_tensor(attention_mask: torch.Tensor, num_heads: int, dtype: torch.dtype) -> torch.Tensor:     ba...

[View in documentation](modeling_falcon.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...rLayer(config, layer_idx=i) for i in range(config.num_hidden_layers)])          # Final Layer Norm         self.ln_f ...

[View in documentation](modeling_falcon.py_docs.md)

### `num_kv_heads`

Occurrences: 12

Context: ...r_architecture:             qkv_out_dim = (config.num_kv_heads * 2 + config.num_attention_heads) * self.head_dim...

[View in documentation](modeling_falcon.py_docs.md)

### `num_labels`

Occurrences: 16

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels         self.transformer = Fa...

[View in documentation](modeling_falcon.py_docs.md)

### `num_ln_in_parallel_attn`

Occurrences: 5

Context: ...t         self.config = config          if config.num_ln_in_parallel_attn is None and config.new_decoder_architecture:     ...

[View in documentation](modeling_falcon.py_docs.md)

### `num_remaining_heads`

Occurrences: 2

Context: ...ask.device, dtype=torch.float32         )         num_remaining_heads = min(closest_power_of_2, num_heads - closest_pow...

[View in documentation](modeling_falcon.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      @staticmethod     def compute_def...

[View in documentation](modeling_falcon.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_falcon.py_docs.md)

### `output_attentions`

Occurrences: 33

Context: ... = None,         use_cache: bool = False,         output_attentions: bool = False,         cache_position: Optional[t...

[View in documentation](modeling_falcon.py_docs.md)

### `output_hidden_states`

Occurrences: 20

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_falcon.py_docs.md)

### `pad_token_id`

Occurrences: 6

Context: ...to know the position of the last token. If a     `pad_token_id` is defined in the configuration, it finds the la...

[View in documentation](modeling_falcon.py_docs.md)

### `padding_mask`

Occurrences: 4

Context: ...length = attention_mask.shape[-1]                 padding_mask = causal_mask[:, :, :, :mask_length] + attention_...

[View in documentation](modeling_falcon.py_docs.md)

### `parallel_attn`

Occurrences: 4

Context: ...um_ln_in_parallel_attn = 2          if not config.parallel_attn:             self.post_attention_layernorm = Laye...

[View in documentation](modeling_falcon.py_docs.md)

### `past_key_values`

Occurrences: 43

Context: ...t_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache] = None,         attention_mask: ...

[View in documentation](modeling_falcon.py_docs.md)

### `past_key_values_length`

Occurrences: 5

Context: ...tensor documentation         alibi = None         past_key_values_length = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_falcon.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...il         # to infer the attention mask.         past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_falcon.py_docs.md)

### `pooled_logits`

Occurrences: 7

Context: ...ion with `inputs_embeds.`"             )          pooled_logits = logits[torch.arange(batch_size, device=logits.d...

[View in documentation](modeling_falcon.py_docs.md)

### `position_embeddings`

Occurrences: 10

Context: ...ition: Optional[torch.LongTensor] = None,         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modeling_falcon.py_docs.md)

### `position_ids`

Occurrences: 28

Context: ..._pos_emb def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Pos...

[View in documentation](modeling_falcon.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modeling_falcon.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...    if not config.parallel_attn:             self.post_attention_layernorm = LayerNorm(hidden_size, eps=config.layer_norm_ep...

[View in documentation](modeling_falcon.py_docs.md)

### `post_init`

Occurrences: 5

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_falcon.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_falcon.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...e_dim)     sin = sin.unsqueeze(unsqueeze_dim)     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_falcon.py_docs.md)

### `q_length`

Occurrences: 6

Context: ...         # change view to [batch_size, num_heads, q_length, kv_length]                 attention_scores = ma...

[View in documentation](modeling_falcon.py_docs.md)

### `q_seqlen`

Occurrences: 2

Context: ...         # Beware that with flash_attn<2.1, using q_seqlen != k_seqlen (except for the case q_seqlen == 1) p...

[View in documentation](modeling_falcon.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ...lf.transformer = FalconModel(config)         self.qa_outputs = nn.Linear(config.hidden_size, 2)          # Ini...

[View in documentation](modeling_falcon.py_docs.md)

### `qkv_out_dim`

Occurrences: 4

Context: ...  if config.new_decoder_architecture:             qkv_out_dim = (config.num_kv_heads * 2 + config.num_attention...

[View in documentation](modeling_falcon.py_docs.md)

### `query_key_value`

Occurrences: 4

Context: ...  qkv_out_dim = 3 * self.hidden_size         self.query_key_value = FalconLinear(self.hidden_size, qkv_out_dim, bia...

[View in documentation](modeling_falcon.py_docs.md)

### `query_layer`

Occurrences: 27

Context: ...h_size, seq_length, num_heads, head_dim]         (query_layer, key_layer, value_layer) = self._split_heads(fuse...

[View in documentation](modeling_falcon.py_docs.md)

### `query_length`

Occurrences: 24

Context: ... will have to be of shape (batch_size, num_heads, query_length, key_length)     # => here we set (batch_size=1, ...

[View in documentation](modeling_falcon.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...):     inv_freq: torch.Tensor  # fix linting for `register_buffer`      def __init__(self, config: FalconConfig, de...

[View in documentation](modeling_falcon.py_docs.md)

### `return_dict`

Occurrences: 33

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_falcon.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ... self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_falcon.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = sel...

[View in documentation](modeling_falcon.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       """         base = config.rope_parameters["rope_theta"]         dim = getattr(config, "head_dim", None)...

[View in documentation](modeling_falcon.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_falcon.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ... self.gradient_checkpointing = False         self.rotary_emb = FalconRotaryEmbedding(config=config)          #...

[View in documentation](modeling_falcon.py_docs.md)

### `rotate_half`

Occurrences: 4

Context: ...ied from transformers.models.llama.modeling_llama.rotate_half def rotate_half(x):     """Rotates half the hidde...

[View in documentation](modeling_falcon.py_docs.md)

### `scaled_dot_product_attention`

Occurrences: 3

Context: ...                attn_output = torch.nn.functional.scaled_dot_product_attention(                     query_layer,                ...

[View in documentation](modeling_falcon.py_docs.md)

### `self_attention`

Occurrences: 2

Context: ..._heads = config.num_attention_heads          self.self_attention = FALCON_ATTENTION_CLASSES[config._attn_implement...

[View in documentation](modeling_falcon.py_docs.md)

### `seq_len`

Occurrences: 7

Context: ...and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k have the...

[View in documentation](modeling_falcon.py_docs.md)

### `seq_length`

Occurrences: 33

Context: ...pe: torch.dtype) -> torch.Tensor:     batch_size, seq_length = attention_mask.shape     closest_power_of_2 = 2...

[View in documentation](modeling_falcon.py_docs.md)

### `sequence_length`

Occurrences: 20

Context: ... Flash Attention requires the layout [batch_size, sequence_length, num_heads, head_dim]. We would need to refactor ...

[View in documentation](modeling_falcon.py_docs.md)

### `sequence_output`

Occurrences: 2

Context: ...      return_dict=return_dict,         )          sequence_output = outputs[0]          logits = self.qa_outputs(se...

[View in documentation](modeling_falcon.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...lf):         return self.word_embeddings      def set_input_embeddings(self, new_embeddings: torch.Tensor):         self...

[View in documentation](modeling_falcon.py_docs.md)

### `set_output_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def set_output_embeddings(self, new_embeddings: torch.Tensor):         self...

[View in documentation](modeling_falcon.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_falcon.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...  hidden_states = transformer_outputs[0]          slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_falcon.py_docs.md)

### `split_size`

Occurrences: 1

Context: ...= self.hidden_size // self.num_heads         self.split_size = self.hidden_size         self.hidden_dropout = ...

[View in documentation](modeling_falcon.py_docs.md)

### `start_logits`

Occurrences: 8

Context: ...logits = self.qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         sta...

[View in documentation](modeling_falcon.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_falcon.py_docs.md)

### `start_positions`

Occurrences: 8

Context: ...beds: Optional[torch.FloatTensor] = None,         start_positions: Optional[torch.LongTensor] = None,         end_p...

[View in documentation](modeling_falcon.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...nConfig     base_model_prefix = "transformer"     supports_gradient_checkpointing = True     _no_split_modules = ["FalconDecoderLay...

[View in documentation](modeling_falcon.py_docs.md)

### `target_dtype`

Occurrences: 7

Context: ...  if torch.is_autocast_enabled():                 target_dtype = (                     torch.get_autocast_dtype(...

[View in documentation](modeling_falcon.py_docs.md)

### `target_length`

Occurrences: 8

Context: ....shape         if using_static_cache:             target_length = past_key_values.get_max_cache_shape()         e...

[View in documentation](modeling_falcon.py_docs.md)

### `three_times_hidden_size`

Occurrences: 2

Context: ....multi_query:             batch_size, seq_length, three_times_hidden_size = fused_qkv.shape             fused_qkv = fused_q...

[View in documentation](modeling_falcon.py_docs.md)

### `token_indices`

Occurrences: 2

Context: ...en_id).to(logits.device, torch.int32)             token_indices = torch.arange(input_ids.shape[-1], device=logits...

[View in documentation](modeling_falcon.py_docs.md)

### `torch`

Occurrences: 162

Context: ...llable from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_falcon.py_docs.md)

### `torch.nn`

Occurrences: 4

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, Layer...

[View in documentation](modeling_falcon.py_docs.md)

### `total_loss`

Occurrences: 5

Context: ...ts = end_logits.squeeze(-1).contiguous()          total_loss = None         if start_positions is not None and...

[View in documentation](modeling_falcon.py_docs.md)

### `transformer_outputs`

Occurrences: 17

Context: ...ot None else self.config.use_return_dict          transformer_outputs = self.transformer(             input_ids,       ...

[View in documentation](modeling_falcon.py_docs.md)

### `transformers.modeling_utils.PreTrainedModel._check_and_enable_sdpa`

Occurrences: 1

Context: ...     init.zeros_(module.bias)      # Adapted from transformers.modeling_utils.PreTrainedModel._check_and_enable_sdpa     @classmethod     def _check_and_enable_sdpa(c...

[View in documentation](modeling_falcon.py_docs.md)

### `transformers.models.bloom.modeling_bloom.BloomAttention._merge_heads`

Occurrences: 1

Context: ...], :], fused_qkv[..., [-1], :]      # Copied from transformers.models.bloom.modeling_bloom.BloomAttention._merge_heads     def _merge_heads(self, x: torch.Tensor) -> to...

[View in documentation](modeling_falcon.py_docs.md)

### `transformers.models.bloom.modeling_bloom.dropout_add`

Occurrences: 1

Context: ...m_heads, 1, seq_length).to(dtype)   # Copied from transformers.models.bloom.modeling_bloom.dropout_add def dropout_add(x: torch.Tensor, residual: torch....

[View in documentation](modeling_falcon.py_docs.md)

### `transformers.models.gptj.modeling_gptj.GPTJModel._prepare_4d_causal_attention_mask_with_cache_position`

Occurrences: 1

Context: ... causal_mask      @staticmethod     # Copied from transformers.models.gptj.modeling_gptj.GPTJModel._prepare_4d_causal_attention_mask_with_cache_position     def _prepare_4d_causal_attention_mask_with_ca...

[View in documentation](modeling_falcon.py_docs.md)

### `transformers.models.llama.modeling_llama.LlamaRotaryEmbedding`

Occurrences: 1

Context: ... sin)     return q_embed, k_embed   # Copied from transformers.models.llama.modeling_llama.LlamaRotaryEmbedding with Llama->Falcon class FalconRotaryEmbedding(nn...

[View in documentation](modeling_falcon.py_docs.md)

### `transformers.models.llama.modeling_llama.apply_rotary_pos_emb`

Occurrences: 1

Context: ...turn torch.cat((-x2, x1), dim=-1)   # Copied from transformers.models.llama.modeling_llama.apply_rotary_pos_emb def apply_rotary_pos_emb(q, k, cos, sin, position...

[View in documentation](modeling_falcon.py_docs.md)

### `transformers.models.llama.modeling_llama.rotate_half`

Occurrences: 1

Context: ... return hidden_states + self.bias   # Copied from transformers.models.llama.modeling_llama.rotate_half def rotate_half(x):     """Rotates half the hidde...

[View in documentation](modeling_falcon.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_falcon.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_falcon.py_docs.md)

### `use_alibi`

Occurrences: 2

Context: ...m_heads = config.num_attention_heads         self.use_alibi = config.alibi          # Embedding + LN Embeddin...

[View in documentation](modeling_falcon.py_docs.md)

### `use_bettertransformer`

Occurrences: 1

Context: ...e):         _is_bettertransformer = getattr(cls, "use_bettertransformer", False)         if _is_bettertransformer:       ...

[View in documentation](modeling_falcon.py_docs.md)

### `use_cache`

Occurrences: 26

Context: ...      layer_past: Optional[Cache] = None,         use_cache: bool = False,         output_attentions: bool = ...

[View in documentation](modeling_falcon.py_docs.md)

### `use_flash_attn`

Occurrences: 1

Context: ... raise ValueError("`alibi` is not supported when `use_flash_attn` is True")          attn_dropout = self.config.at...

[View in documentation](modeling_falcon.py_docs.md)

### `use_return_dict`

Occurrences: 5

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if (input_ids is None) ^ (inputs_embeds ...

[View in documentation](modeling_falcon.py_docs.md)

### `use_top_left_mask`

Occurrences: 1

Context: ...            is_causal=self.is_causal,             use_top_left_mask=self._flash_attn_uses_top_left_mask,         )   ...

[View in documentation](modeling_falcon.py_docs.md)

### `using_static_cache`

Occurrences: 3

Context: ...h() if past_key_values is not None else 0         using_static_cache = isinstance(past_key_values, StaticCache)       ...

[View in documentation](modeling_falcon.py_docs.md)

### `value_layer`

Occurrences: 21

Context: ...heads, head_dim]         (query_layer, key_layer, value_layer) = self._split_heads(fused_qkv)          batch_si...

[View in documentation](modeling_falcon.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, self.embed_dim)          # Transformer blocks   ...

[View in documentation](modeling_falcon.py_docs.md)

### `warning_once`

Occurrences: 4

Context: ...         if layer_idx is None:             logger.warning_once(                 f"Instantiating {self.__class__....

[View in documentation](modeling_falcon.py_docs.md)

### `word_embeddings`

Occurrences: 5

Context: ...          # Embedding + LN Embedding         self.word_embeddings = nn.Embedding(config.vocab_size, self.embed_dim)...

[View in documentation](modeling_falcon.py_docs.md)

