# Keywords: modeling_bloom.py

**File**: `src/transformers/models/bloom/modeling_bloom.py`
**Keywords extracted**: 221

---

## Keyword Index

### `AttentionMaskConverter`

Occurrences: 3

Context: ...tionMixin from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_bloom.py_docs.md)

### `AutoTokenizer`

Occurrences: 5

Context: ...ds`.              Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_bloom.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, LayerNorm, MSELoss from torch....

[View in documentation](modeling_bloom.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 3

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutputWithPastAndCrossAttentions,     CausalLMOutputWithCrossAttentions,     Quest...

[View in documentation](modeling_bloom.py_docs.md)

### `BigScience`

Occurrences: 1

Context: ...=utf-8 # Copyright 2022 HuggingFace Inc. team and BigScience workshop. # # Licensed under the Apache License, ...

[View in documentation](modeling_bloom.py_docs.md)

### `BlockMask`

Occurrences: 2

Context: ...    from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_attention import m...

[View in documentation](modeling_bloom.py_docs.md)

### `BloomAttention`

Occurrences: 2

Context: ...sor:         return GeLUFunction.apply(x)   class BloomAttention(nn.Module):     def __init__(self, config: BloomC...

[View in documentation](modeling_bloom.py_docs.md)

### `BloomBlock`

Occurrences: 3

Context: ...ut, self.training)          return output   class BloomBlock(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_bloom.py_docs.md)

### `BloomConfig`

Occurrences: 9

Context: ...,     logging, ) from .configuration_bloom import BloomConfig   if is_torch_flex_attn_available():     from tor...

[View in documentation](modeling_bloom.py_docs.md)

### `BloomForCausalLM`

Occurrences: 2

Context: ...ied to the input     embeddings).     """ ) class BloomForCausalLM(BloomPreTrainedModel, GenerationMixin):     _tied...

[View in documentation](modeling_bloom.py_docs.md)

### `BloomForQuestionAnswering`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class BloomForQuestionAnswering(BloomPreTrainedModel):     def __init__(self, con...

[View in documentation](modeling_bloom.py_docs.md)

### `BloomForSequenceClassification`

Occurrences: 3

Context: ...classification head on top (linear layer).      [`BloomForSequenceClassification`] uses the last token in order to do the classifi...

[View in documentation](modeling_bloom.py_docs.md)

### `BloomForTokenClassification`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class BloomForTokenClassification(BloomPreTrainedModel):     def __init__(self, con...

[View in documentation](modeling_bloom.py_docs.md)

### `BloomGelu`

Occurrences: 2

Context: ...ck(grad_output, input)         return tmp   class BloomGelu(nn.Module):     """     Partly copied from Megatr...

[View in documentation](modeling_bloom.py_docs.md)

### `BloomMLP`

Occurrences: 2

Context: ...    return output_tensor, attention_probs   class BloomMLP(nn.Module):     def __init__(self, config: BloomC...

[View in documentation](modeling_bloom.py_docs.md)

### `BloomModel`

Occurrences: 6

Context: ..._compile_fullgraph = True   @auto_docstring class BloomModel(BloomPreTrainedModel):     def __init__(self, con...

[View in documentation](modeling_bloom.py_docs.md)

### `BloomPreTrainedModel`

Occurrences: 7

Context: ...hidden_states, attentions   @auto_docstring class BloomPreTrainedModel(PreTrainedModel):     config: BloomConfig     bas...

[View in documentation](modeling_bloom.py_docs.md)

### `Cache`

Occurrences: 8

Context: ...mport functional as F  from ...cache_utils import Cache, DynamicCache, StaticCache from ...generation imp...

[View in documentation](modeling_bloom.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 4

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, LayerNorm, MSELoss from torch.nn import function...

[View in documentation](modeling_bloom.py_docs.md)

### `DeepSpeed`

Occurrences: 2

Context: ... Custom bias GELU function. Adapted from Megatron-DeepSpeed code. Here we use a simple implementation (infere...

[View in documentation](modeling_bloom.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...unctional as F  from ...cache_utils import Cache, DynamicCache, StaticCache from ...generation import Generation...

[View in documentation](modeling_bloom.py_docs.md)

### `FloatTensor`

Occurrences: 2

Context: ...r] = None,         attention_mask: Optional[torch.FloatTensor] = None,         inputs_embeds: Optional[torch.Fl...

[View in documentation](modeling_bloom.py_docs.md)

### `GeLUFunction`

Occurrences: 2

Context: ... + 0.5 * (1 + tanh_out)     return ff * g   class GeLUFunction(torch.autograd.Function):     @staticmethod     d...

[View in documentation](modeling_bloom.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...namicCache, StaticCache from ...generation import GenerationMixin from ...modeling_attn_mask_utils import Attention...

[View in documentation](modeling_bloom.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ntionMaskConverter from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_bloom.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 HuggingFace Inc. team and BigScience workshop. # # Licensed u...

[View in documentation](modeling_bloom.py_docs.md)

### `LayerNorm`

Occurrences: 5

Context: ...ch.nn import BCEWithLogitsLoss, CrossEntropyLoss, LayerNorm, MSELoss from torch.nn import functional as F  fr...

[View in documentation](modeling_bloom.py_docs.md)

### `LongTensor`

Occurrences: 20

Context: ...l = False,         cache_position: Optional[torch.LongTensor] = None,     ):         batch_size, q_length, _ =...

[View in documentation](modeling_bloom.py_docs.md)

### `Megatron`

Occurrences: 2

Context: ...  """     Custom bias GELU function. Adapted from Megatron-DeepSpeed code. Here we use a simple implementati...

[View in documentation](modeling_bloom.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...         # Transformer blocks         self.h = nn.ModuleList([BloomBlock(config, layer_idx=i) for i in range(c...

[View in documentation](modeling_bloom.py_docs.md)

### `Optional`

Occurrences: 52

Context: ...h BLOOM model."""  import math from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_bloom.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import (     auto_docstring,     is...

[View in documentation](modeling_bloom.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 10

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_bloom.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch BLOOM model."""  import math from typing import O...

[View in documentation](modeling_bloom.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 3

Context: ...tions,     CausalLMOutputWithCrossAttentions,     QuestionAnsweringModelOutput,     SequenceClassifierOutputWithPast,     TokenC...

[View in documentation](modeling_bloom.py_docs.md)

### `SequenceClassifierOutputWithPast`

Occurrences: 3

Context: ...Attentions,     QuestionAnsweringModelOutput,     SequenceClassifierOutputWithPast,     TokenClassifierOutput, ) from ...modeling_ut...

[View in documentation](modeling_bloom.py_docs.md)

### `StaticCache`

Occurrences: 2

Context: ...  from ...cache_utils import Cache, DynamicCache, StaticCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_bloom.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...Output,     SequenceClassifierOutputWithPast,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modeling_bloom.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ....num_heads != self.hidden_size:             raise ValueError(                 f"`hidden_size` must be divisibl...

[View in documentation](modeling_bloom.py_docs.md)

### `__init__`

Occurrences: 18

Context: ...d code and adapted for our needs     """      def __init__(self):         super().__init__()      def forwar...

[View in documentation](modeling_bloom.py_docs.md)

### `_merge_heads`

Occurrences: 2

Context: ...turn query_layer, key_layer, value_layer      def _merge_heads(self, x: torch.Tensor) -> torch.Tensor:         "...

[View in documentation](modeling_bloom.py_docs.md)

### `_prepare_4d_causal_attention_mask_with_cache_position`

Occurrences: 3

Context: ...causal mask here (4D).         causal_mask = self._prepare_4d_causal_attention_mask_with_cache_position(             attention_mask,             sequence...

[View in documentation](modeling_bloom.py_docs.md)

### `_reshape`

Occurrences: 2

Context: ...t = nn.Dropout(config.attention_dropout)      def _reshape(self, fused_qkv: torch.Tensor) -> tuple[torch.Ten...

[View in documentation](modeling_bloom.py_docs.md)

### `_update_causal_mask`

Occurrences: 3

Context: ...e=hidden_states.dtype)         causal_mask = self._update_causal_mask(             attention_mask, inputs_embeds, cache...

[View in documentation](modeling_bloom.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...tions = () if output_attentions else None         all_hidden_states = () if output_hidden_states else None          #...

[View in documentation](modeling_bloom.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...word_embeddings_layernorm(inputs_embeds)          all_self_attentions = () if output_attentions else None         all_h...

[View in documentation](modeling_bloom.py_docs.md)

### `apply_residual_connection_post_layernorm`

Occurrences: 4

Context: ...        self.mlp = BloomMLP(config)          self.apply_residual_connection_post_layernorm = config.apply_residual_connection_post_layernorm...

[View in documentation](modeling_bloom.py_docs.md)

### `arange_tensor`

Occurrences: 2

Context: ...rc/transformers/models/t5/modeling_t5.py#L527     arange_tensor = ((attention_mask.cumsum(dim=-1) - 1) * attentio...

[View in documentation](modeling_bloom.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...(self.hidden_size, self.hidden_size)         self.attention_dropout = nn.Dropout(config.attention_dropout)      def _...

[View in documentation](modeling_bloom.py_docs.md)

### `attention_mask`

Occurrences: 69

Context: ...ing.get_logger(__name__)   def build_alibi_tensor(attention_mask: torch.Tensor, num_heads: int, dtype: torch.dtype...

[View in documentation](modeling_bloom.py_docs.md)

### `attention_output`

Occurrences: 3

Context: ... hidden_states          # Self attention.         attention_output, attn_weights = self.self_attention(             ...

[View in documentation](modeling_bloom.py_docs.md)

### `attention_probs`

Occurrences: 5

Context: ...ed softmax and cast back to initial dtype         attention_probs = F.softmax(attn_weights, dim=-1, dtype=torch.flo...

[View in documentation](modeling_bloom.py_docs.md)

### `attention_probs_reshaped`

Occurrences: 2

Context: ...ch_size x num_heads, q_length, kv_length]         attention_probs_reshaped = attention_probs.view(batch_size * self.num_head...

[View in documentation](modeling_bloom.py_docs.md)

### `attention_scores`

Occurrences: 2

Context: ...ch_size * num_heads, q_length, kv_length]         attention_scores = alibi.baddbmm(             batch1=query_layer, ...

[View in documentation](modeling_bloom.py_docs.md)

### `attention_with_linear_biases`

Occurrences: 1

Context: ...ax(l)`. Based on     https://github.com/ofirpress/attention_with_linear_biases/blob/a35aaca144e0eb6b789dfcb46784c4b8e31b7983/fai...

[View in documentation](modeling_bloom.py_docs.md)

### `attn_mask`

Occurrences: 1

Context: ... rely on its `is_causal` argument instead of its `attn_mask` argument, in         # order to dispatch on Flas...

[View in documentation](modeling_bloom.py_docs.md)

### `attn_weights`

Occurrences: 6

Context: ...tch_size, num_heads, q_length, kv_length]         attn_weights = attention_scores.view(batch_size, self.num_head...

[View in documentation](modeling_bloom.py_docs.md)

### `auto_docstring`

Occurrences: 12

Context: ...import PreTrainedModel from ...utils import (     auto_docstring,     is_torch_flex_attn_available,     logging, )...

[View in documentation](modeling_bloom.py_docs.md)

### `backward`

Occurrences: 1

Context: ...om_gelu_forward(input)      @staticmethod     def backward(ctx, grad_output: torch.Tensor) -> torch.Tensor: ...

[View in documentation](modeling_bloom.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...del(PreTrainedModel):     config: BloomConfig     base_model_prefix = "transformer"     supports_gradient_checkpointi...

[View in documentation](modeling_bloom.py_docs.md)

### `batch_size`

Occurrences: 67

Context: ...s slightly.      Args:     Returns tensor shaped (batch_size * num_heads, 1, max_seq_len)         attention_ma...

[View in documentation](modeling_bloom.py_docs.md)

### `batch_size_and_num_heads`

Occurrences: 2

Context: ...ch_size, seq_length, num_heads * head_dim         batch_size_and_num_heads, seq_length, _ = x.shape         batch_size = bat...

[View in documentation](modeling_bloom.py_docs.md)

### `bloom_gelu_back`

Occurrences: 2

Context: ...h(0.79788456 * x * (1 + 0.044715 * x * x)))   def bloom_gelu_back(g: torch.Tensor, x: torch.Tensor) -> torch.Tensor...

[View in documentation](modeling_bloom.py_docs.md)

### `bloom_gelu_forward`

Occurrences: 2

Context: ...ng)     out = residual + out     return out   def bloom_gelu_forward(x: torch.Tensor) -> torch.Tensor:     """     Cus...

[View in documentation](modeling_bloom.py_docs.md)

### `build_alibi_tensor`

Occurrences: 5

Context: ...ask   logger = logging.get_logger(__name__)   def build_alibi_tensor(attention_mask: torch.Tensor, num_heads: int, dty...

[View in documentation](modeling_bloom.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ...)          if layer_past is not None:             cache_kwargs = {"cache_position": cache_position}             ...

[View in documentation](modeling_bloom.py_docs.md)

### `cache_position`

Occurrences: 35

Context: ...         output_attentions: bool = False,         cache_position: Optional[torch.LongTensor] = None,     ):       ...

[View in documentation](modeling_bloom.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...oss from torch.nn import functional as F  from ...cache_utils import Cache, DynamicCache, StaticCache from ...g...

[View in documentation](modeling_bloom.py_docs.md)

### `causal_mask`

Occurrences: 23

Context: ...o matter the length, we just slice it             causal_mask = attention_mask[:, :, :, : key_layer.shape[-1]] ...

[View in documentation](modeling_bloom.py_docs.md)

### `classifier_dropout`

Occurrences: 7

Context: ... = BloomModel(config)         if hasattr(config, "classifier_dropout") and config.classifier_dropout is not None:     ...

[View in documentation](modeling_bloom.py_docs.md)

### `configuration_bloom`

Occurrences: 1

Context: ...s_torch_flex_attn_available,     logging, ) from .configuration_bloom import BloomConfig   if is_torch_flex_attn_availa...

[View in documentation](modeling_bloom.py_docs.md)

### `context_layer`

Occurrences: 6

Context: ...tch_size * num_heads, q_length, head_dim]         context_layer = torch.bmm(attention_probs_reshaped, value_layer...

[View in documentation](modeling_bloom.py_docs.md)

### `contiguous_format`

Occurrences: 1

Context: ...{"input_ids": input_ids.clone(memory_format=torch.contiguous_format), "inputs_embeds": None}          # This part dif...

[View in documentation](modeling_bloom.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...        return causal_mask   @auto_docstring(     custom_intro="""     The Bloom Model transformer with a langua...

[View in documentation](modeling_bloom.py_docs.md)

### `dropout_add`

Occurrences: 3

Context: ..._size * num_heads, 1, seq_length).to(dtype)   def dropout_add(x: torch.Tensor, residual: torch.Tensor, prob: fl...

[View in documentation](modeling_bloom.py_docs.md)

### `embed_dim`

Occurrences: 4

Context: ...):         super().__init__(config)          self.embed_dim = config.hidden_size         self.num_heads = con...

[View in documentation](modeling_bloom.py_docs.md)

### `end_logits`

Occurrences: 7

Context: ...qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         start_logits = ...

[View in documentation](modeling_bloom.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_bloom.py_docs.md)

### `end_positions`

Occurrences: 8

Context: ...tions: Optional[torch.LongTensor] = None,         end_positions: Optional[torch.LongTensor] = None,         outpu...

[View in documentation](modeling_bloom.py_docs.md)

### `extra_base`

Occurrences: 2

Context: ...      if closest_power_of_2 != num_heads:         extra_base = torch.tensor(             2 ** (-(2 ** -(math.l...

[View in documentation](modeling_bloom.py_docs.md)

### `extra_powers`

Occurrences: 2

Context: ...wer_of_2, num_heads - closest_power_of_2)         extra_powers = torch.arange(1, 1 + 2 * num_remaining_heads, 2,...

[View in documentation](modeling_bloom.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...                (sequence_length, target_length), fill_value=min_dtype, dtype=dtype, device=cache_position.dev...

[View in documentation](modeling_bloom.py_docs.md)

### `flex_attention`

Occurrences: 3

Context: ...lex_attn_available():     from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_a...

[View in documentation](modeling_bloom.py_docs.md)

### `forward`

Occurrences: 13

Context: ...rch.autograd.Function):     @staticmethod     def forward(ctx, input: torch.Tensor) -> torch.Tensor:       ...

[View in documentation](modeling_bloom.py_docs.md)

### `functional`

Occurrences: 1

Context: ...ropyLoss, LayerNorm, MSELoss from torch.nn import functional as F  from ...cache_utils import Cache, DynamicCa...

[View in documentation](modeling_bloom.py_docs.md)

### `fused_qkv`

Occurrences: 11

Context: ...config.attention_dropout)      def _reshape(self, fused_qkv: torch.Tensor) -> tuple[torch.Tensor, torch.Tenso...

[View in documentation](modeling_bloom.py_docs.md)

### `gelu_impl`

Occurrences: 2

Context: ...Linear(hidden_size, 4 * hidden_size)         self.gelu_impl = BloomGelu()         self.dense_4h_to_h = nn.Lin...

[View in documentation](modeling_bloom.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...tensor(attention_mask, num_heads, dtype)      def get_input_embeddings(self):         return self.word_embeddings      d...

[View in documentation](modeling_bloom.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...rt make_flex_block_causal_mask   logger = logging.get_logger(__name__)   def build_alibi_tensor(attention_mask...

[View in documentation](modeling_bloom.py_docs.md)

### `get_max_cache_shape`

Occurrences: 2

Context: ...ache:             target_length = past_key_values.get_max_cache_shape()         else:             target_length = (    ...

[View in documentation](modeling_bloom.py_docs.md)

### `get_seq_length`

Occurrences: 7

Context: ...`past_key_values` is `None` else `past_key_values.get_seq_length()`             (`sequence_length` of input past k...

[View in documentation](modeling_bloom.py_docs.md)

### `grad_output`

Occurrences: 2

Context: ...d(input)      @staticmethod     def backward(ctx, grad_output: torch.Tensor) -> torch.Tensor:         input = c...

[View in documentation](modeling_bloom.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...dim, eps=config.layer_norm_epsilon)          self.gradient_checkpointing = False          # Initialize weights and apply f...

[View in documentation](modeling_bloom.py_docs.md)

### `head_dim`

Occurrences: 27

Context: ...      self.num_heads = config.n_head         self.head_dim = self.hidden_size // self.num_heads         self...

[View in documentation](modeling_bloom.py_docs.md)

### `hidden_dropout`

Occurrences: 11

Context: ...  self.split_size = self.hidden_size         self.hidden_dropout = config.hidden_dropout          if self.head_dim...

[View in documentation](modeling_bloom.py_docs.md)

### `hidden_size`

Occurrences: 30

Context: ...w_but_exact = config.slow_but_exact          self.hidden_size = config.hidden_size         self.num_heads = con...

[View in documentation](modeling_bloom.py_docs.md)

### `hidden_states`

Occurrences: 42

Context: ...head_dim)      def forward(         self,         hidden_states: torch.Tensor,         residual: torch.Tensor,   ...

[View in documentation](modeling_bloom.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modeling_bloom.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_bloom.py_docs.md)

### `input_embeds`

Occurrences: 2

Context: ...cessed tokens         # Exception 1: when passing input_embeds, input_ids may be missing entries         # Excep...

[View in documentation](modeling_bloom.py_docs.md)

### `input_ids`

Occurrences: 48

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modeling_bloom.py_docs.md)

### `input_ids_length`

Occurrences: 10

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, input_ids_length)`):             `input_ids_length` = `sequence_le...

[View in documentation](modeling_bloom.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...   hidden_size = config.hidden_size          self.input_layernorm = LayerNorm(hidden_size, eps=config.layer_norm_ep...

[View in documentation](modeling_bloom.py_docs.md)

### `input_tensor`

Occurrences: 5

Context: ...n_mask: Union[torch.Tensor, "BlockMask"],         input_tensor: torch.Tensor,         cache_position: torch.Tens...

[View in documentation](modeling_bloom.py_docs.md)

### `inputs_embeds`

Occurrences: 37

Context: ...tion_mask: Optional[torch.Tensor] = None,         inputs_embeds: Optional[torch.LongTensor] = None,         use_c...

[View in documentation](modeling_bloom.py_docs.md)

### `intermediate_output`

Occurrences: 5

Context: ...ining_tp > 1 and self.slow_but_exact:             intermediate_output = torch.zeros_like(residual)             slices =...

[View in documentation](modeling_bloom.py_docs.md)

### `inv_norm_factor`

Occurrences: 2

Context: ...      # Layer-wise attention scaling         self.inv_norm_factor = 1.0 / math.sqrt(self.head_dim)         self.bet...

[View in documentation](modeling_bloom.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...  # For SDPA, when possible, we will rely on its `is_causal` argument instead of its `attn_mask` argument, in...

[View in documentation](modeling_bloom.py_docs.md)

### `is_compileable`

Occurrences: 1

Context: ...         using_compilable_cache = past_key_values.is_compileable if past_key_values is not None else False        ...

[View in documentation](modeling_bloom.py_docs.md)

### `is_torch_flex_attn_available`

Occurrences: 2

Context: ...el from ...utils import (     auto_docstring,     is_torch_flex_attn_available,     logging, ) from .configuration_bloom import ...

[View in documentation](modeling_bloom.py_docs.md)

### `is_training`

Occurrences: 1

Context: ...y_values_length=past_seen_tokens,                 is_training=self.training,             ):                 ret...

[View in documentation](modeling_bloom.py_docs.md)

### `key_layer`

Occurrences: 9

Context: ...er = fused_qkv[..., 0, :].transpose(1, 2)         key_layer = fused_qkv[..., 1, :].transpose(1, 2)         va...

[View in documentation](modeling_bloom.py_docs.md)

### `key_length`

Occurrences: 2

Context: ...be of shape (batch_size, num_heads, query_length, key_length)     # => here we set (batch_size=1, num_heads=nu...

[View in documentation](modeling_bloom.py_docs.md)

### `key_value_length`

Occurrences: 4

Context: ...l 4D mask of shape `(batch_size, 1, query_length, key_value_length)` from a 2D mask of shape         `(batch_size, k...

[View in documentation](modeling_bloom.py_docs.md)

### `kv_length`

Occurrences: 4

Context: ...im)          # [batch_size * num_heads, q_length, kv_length]         attention_scores = alibi.baddbmm(       ...

[View in documentation](modeling_bloom.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...odelOutputWithPastAndCrossAttentions(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_bloom.py_docs.md)

### `last_non_pad_token`

Occurrences: 4

Context: ... if self.config.pad_token_id is None:             last_non_pad_token = -1         elif input_ids is not None:         ...

[View in documentation](modeling_bloom.py_docs.md)

### `layer_idx`

Occurrences: 10

Context: ...ule):     def __init__(self, config: BloomConfig, layer_idx: Optional[int] = None):         super().__init__(...

[View in documentation](modeling_bloom.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 4

Context: ...put_layernorm = LayerNorm(hidden_size, eps=config.layer_norm_epsilon)         self.num_heads = config.n_head         s...

[View in documentation](modeling_bloom.py_docs.md)

### `layer_past`

Occurrences: 7

Context: ...or,         attention_mask: torch.Tensor,         layer_past: Optional[Cache] = None,         use_cache: bool ...

[View in documentation](modeling_bloom.py_docs.md)

### `layernorm_output`

Occurrences: 6

Context: ...t the beginning of the transformer layer.         layernorm_output = self.input_layernorm(hidden_states)          # ...

[View in documentation](modeling_bloom.py_docs.md)

### `lm_head`

Occurrences: 4

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "transformer.word_embeddings.weight"}   ...

[View in documentation](modeling_bloom.py_docs.md)

### `ln_f`

Occurrences: 2

Context: ...ayers)])          # Final Layer Norm         self.ln_f = LayerNorm(self.embed_dim, eps=config.layer_norm...

[View in documentation](modeling_bloom.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modeling_bloom.py_docs.md)

### `loss_fct`

Occurrences: 12

Context: ...fig.problem_type == "regression":                 loss_fct = MSELoss()                 if self.num_labels ==...

[View in documentation](modeling_bloom.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(                 logits,                 labels, ...

[View in documentation](modeling_bloom.py_docs.md)

### `make_flex_block_causal_mask`

Occurrences: 2

Context: ...k      from ...integrations.flex_attention import make_flex_block_causal_mask   logger = logging.get_logger(__name__)   def bui...

[View in documentation](modeling_bloom.py_docs.md)

### `mask_length`

Occurrences: 4

Context: ...ntiguous memory for in-place edit                 mask_length = attention_mask.shape[-1]                 paddin...

[View in documentation](modeling_bloom.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...mask_length] = causal_mask[:, :, :, :mask_length].masked_fill(                     padding_mask, min_dtype     ...

[View in documentation](modeling_bloom.py_docs.md)

### `math`

Occurrences: 6

Context: ...r the License. """PyTorch BLOOM model."""  import math from typing import Optional, Union  import torch ...

[View in documentation](modeling_bloom.py_docs.md)

### `max_length`

Occurrences: 1

Context: ..., num_heads=num_heads, query_length=1, key_length=max_length)     # => the query_length dimension will then be...

[View in documentation](modeling_bloom.py_docs.md)

### `max_seq_len`

Occurrences: 2

Context: ...Returns tensor shaped (batch_size * num_heads, 1, max_seq_len)         attention_mask (`torch.Tensor`):        ...

[View in documentation](modeling_bloom.py_docs.md)

### `memory_format`

Occurrences: 1

Context: ...     model_inputs = {"input_ids": input_ids.clone(memory_format=torch.contiguous_format), "inputs_embeds": None} ...

[View in documentation](modeling_bloom.py_docs.md)

### `min_dtype`

Occurrences: 5

Context: ...hub.com/pytorch/pytorch/issues/110213             min_dtype = torch.finfo(dtype).min             causal_mask ...

[View in documentation](modeling_bloom.py_docs.md)

### `model_inputs`

Occurrences: 6

Context: ..._position) == inputs_embeds.shape[1]:             model_inputs = {"inputs_embeds": inputs_embeds, "input_ids": N...

[View in documentation](modeling_bloom.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_la...

[View in documentation](modeling_bloom.py_docs.md)

### `modeling_gptj`

Occurrences: 2

Context: ...    )      # Copied from transformers.models.gptj.modeling_gptj.GPTJModel._update_causal_mask     def _update_cau...

[View in documentation](modeling_bloom.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ..._mask_utils import AttentionMaskConverter from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_bloom.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutputWithPastAndCrossAtten...

[View in documentation](modeling_bloom.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...putWithPast,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import (    ...

[View in documentation](modeling_bloom.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_bloom.py_docs.md)

### `n_head`

Occurrences: 3

Context: ...onfig.hidden_size         self.num_heads = config.n_head         self.head_dim = self.hidden_size // self....

[View in documentation](modeling_bloom.py_docs.md)

### `new_attn_mask`

Occurrences: 2

Context: ...   diff = target_length - seq_length              new_attn_mask = torch.zeros(batch_size, diff, device=attention_...

[View in documentation](modeling_bloom.py_docs.md)

### `new_embeddings`

Occurrences: 4

Context: ...rd_embeddings      def set_input_embeddings(self, new_embeddings: torch.Tensor):         self.word_embeddings = ne...

[View in documentation](modeling_bloom.py_docs.md)

### `non_pad_mask`

Occurrences: 2

Context: ...ken that is not equal to pad_token_id             non_pad_mask = (input_ids != self.config.pad_token_id).to(logi...

[View in documentation](modeling_bloom.py_docs.md)

### `num_heads`

Occurrences: 52

Context: ... build_alibi_tensor(attention_mask: torch.Tensor, num_heads: int, dtype: torch.dtype) -> torch.Tensor:     ""...

[View in documentation](modeling_bloom.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...mBlock(config, layer_idx=i) for i in range(config.num_hidden_layers)])          # Final Layer Norm         self.ln_f ...

[View in documentation](modeling_bloom.py_docs.md)

### `num_items_in_batch`

Occurrences: 2

Context: ...ocab_size=self.config.vocab_size,                 num_items_in_batch=kwargs.get("num_items_in_batch"),             )  ...

[View in documentation](modeling_bloom.py_docs.md)

### `num_labels`

Occurrences: 16

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels         self.transformer = Bl...

[View in documentation](modeling_bloom.py_docs.md)

### `num_remaining_heads`

Occurrences: 2

Context: ...ask.device, dtype=torch.float32         )         num_remaining_heads = min(closest_power_of_2, num_heads - closest_pow...

[View in documentation](modeling_bloom.py_docs.md)

### `other`

Occurrences: 2

Context: ..._embeds": None}          # This part differs from other models because BLOOM needs a 2D mask to construct...

[View in documentation](modeling_bloom.py_docs.md)

### `output_attentions`

Occurrences: 29

Context: ... = None,         use_cache: bool = False,         output_attentions: bool = False,         cache_position: Optional[t...

[View in documentation](modeling_bloom.py_docs.md)

### `output_hidden_states`

Occurrences: 20

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_bloom.py_docs.md)

### `output_tensor`

Occurrences: 7

Context: ...elf.hidden_size / self.pretraining_tp             output_tensor = torch.zeros_like(context_layer)             for...

[View in documentation](modeling_bloom.py_docs.md)

### `pad_token_id`

Occurrences: 6

Context: ...to know the position of the last token. If a     `pad_token_id` is defined in the configuration, it finds the la...

[View in documentation](modeling_bloom.py_docs.md)

### `padding_mask`

Occurrences: 4

Context: ...length = attention_mask.shape[-1]                 padding_mask = causal_mask[:, :, :, :mask_length] + attention_...

[View in documentation](modeling_bloom.py_docs.md)

### `past_key_values`

Occurrences: 51

Context: ...["BloomBlock"]     _skip_keys_device_placement = "past_key_values"     _can_compile_fullgraph = True   @auto_docstr...

[View in documentation](modeling_bloom.py_docs.md)

### `past_key_values_length`

Occurrences: 1

Context: ...      inputs_embeds=input_tensor,                 past_key_values_length=past_seen_tokens,                 is_training=sel...

[View in documentation](modeling_bloom.py_docs.md)

### `past_length`

Occurrences: 4

Context: ...size, seq_length, _ = inputs_embeds.shape         past_length = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_bloom.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...il         # to infer the attention mask.         past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_bloom.py_docs.md)

### `pooled_logits`

Occurrences: 7

Context: ...ion with `inputs_embeds.`"             )          pooled_logits = logits[torch.arange(batch_size, device=logits.d...

[View in documentation](modeling_bloom.py_docs.md)

### `position_ids`

Occurrences: 2

Context: ...-overhead`, as otherwise the             # input `position_ids` would have various stride during the decoding. H...

[View in documentation](modeling_bloom.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ... = BloomAttention(config, layer_idx)         self.post_attention_layernorm = LayerNorm(hidden_size, eps=config.layer_norm_ep...

[View in documentation](modeling_bloom.py_docs.md)

### `post_init`

Occurrences: 5

Context: ...e weights and apply final processing         self.post_init()      def build_alibi_tensor(self, attention_mas...

[View in documentation](modeling_bloom.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 1

Context: ...):         self.lm_head = new_embeddings      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modeling_bloom.py_docs.md)

### `pretraining_tp`

Occurrences: 10

Context: ...= None):         super().__init__()          self.pretraining_tp = config.pretraining_tp         self.slow_but_exa...

[View in documentation](modeling_bloom.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_bloom.py_docs.md)

### `q_length`

Occurrences: 9

Context: ...ch.LongTensor] = None,     ):         batch_size, q_length, _ = hidden_states.shape         fused_qkv = self...

[View in documentation](modeling_bloom.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ...elf.transformer = BloomModel(config)         self.qa_outputs = nn.Linear(config.hidden_size, 2)          # Ini...

[View in documentation](modeling_bloom.py_docs.md)

### `query_key_value`

Occurrences: 2

Context: ...creating this class."             )          self.query_key_value = nn.Linear(self.hidden_size, 3 * self.hidden_siz...

[View in documentation](modeling_bloom.py_docs.md)

### `query_layer`

Occurrences: 7

Context: ...length, self.num_heads, 3, self.head_dim)         query_layer = fused_qkv[..., 0, :].transpose(1, 2)         ke...

[View in documentation](modeling_bloom.py_docs.md)

### `query_length`

Occurrences: 5

Context: ... will have to be of shape (batch_size, num_heads, query_length, key_length)     # => here we set (batch_size=1, ...

[View in documentation](modeling_bloom.py_docs.md)

### `return_dict`

Occurrences: 33

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_bloom.py_docs.md)

### `save_for_backward`

Occurrences: 1

Context: ...input: torch.Tensor) -> torch.Tensor:         ctx.save_for_backward(input)         return bloom_gelu_forward(input)  ...

[View in documentation](modeling_bloom.py_docs.md)

### `saved_tensors`

Occurrences: 1

Context: ...orch.Tensor) -> torch.Tensor:         input = ctx.saved_tensors         tmp = bloom_gelu_back(grad_output, input)...

[View in documentation](modeling_bloom.py_docs.md)

### `scaled_dot_product_attention`

Occurrences: 1

Context: ...      # using left padding. This is required by F.scaled_dot_product_attention memory-efficient attention path.             # De...

[View in documentation](modeling_bloom.py_docs.md)

### `self_attention`

Occurrences: 2

Context: ...      self.num_heads = config.n_head         self.self_attention = BloomAttention(config, layer_idx)         self....

[View in documentation](modeling_bloom.py_docs.md)

### `seq_length`

Occurrences: 32

Context: ...type of the output tensor     """     batch_size, seq_length = attention_mask.shape     closest_power_of_2 = 2...

[View in documentation](modeling_bloom.py_docs.md)

### `seq_length_with_past`

Occurrences: 2

Context: ...h() if past_key_values is not None else 0         seq_length_with_past = seq_length + past_length         if cache_posit...

[View in documentation](modeling_bloom.py_docs.md)

### `sequence_length`

Occurrences: 19

Context: ..._ids_length)`):             `input_ids_length` = `sequence_length` if `past_key_values` is `None` else `past_key_va...

[View in documentation](modeling_bloom.py_docs.md)

### `sequence_output`

Occurrences: 2

Context: ...      return_dict=return_dict,         )          sequence_output = outputs[0]          logits = self.qa_outputs(se...

[View in documentation](modeling_bloom.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...lf):         return self.word_embeddings      def set_input_embeddings(self, new_embeddings: torch.Tensor):         self...

[View in documentation](modeling_bloom.py_docs.md)

### `set_output_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def set_output_embeddings(self, new_embeddings: torch.Tensor):         self...

[View in documentation](modeling_bloom.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_bloom.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_bloom.py_docs.md)

### `slow_but_exact`

Occurrences: 6

Context: ...etraining_tp = config.pretraining_tp         self.slow_but_exact = config.slow_but_exact          self.hidden_size...

[View in documentation](modeling_bloom.py_docs.md)

### `split_size`

Occurrences: 1

Context: ...= self.hidden_size // self.num_heads         self.split_size = self.hidden_size         self.hidden_dropout = ...

[View in documentation](modeling_bloom.py_docs.md)

### `start_logits`

Occurrences: 8

Context: ...logits = self.qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         sta...

[View in documentation](modeling_bloom.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_bloom.py_docs.md)

### `start_positions`

Occurrences: 8

Context: ...beds: Optional[torch.FloatTensor] = None,         start_positions: Optional[torch.LongTensor] = None,         end_p...

[View in documentation](modeling_bloom.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...mConfig     base_model_prefix = "transformer"     supports_gradient_checkpointing = True     _no_split_modules = ["BloomBlock"]    ...

[View in documentation](modeling_bloom.py_docs.md)

### `tanh_out`

Occurrences: 4

Context: ... tuple of 1 element, needs to unpack it first     tanh_out = torch.tanh(0.79788456 * x * (1 + 0.044715 * x *...

[View in documentation](modeling_bloom.py_docs.md)

### `target_length`

Occurrences: 10

Context: ...1]         if using_compilable_cache:             target_length = past_key_values.get_max_cache_shape()         e...

[View in documentation](modeling_bloom.py_docs.md)

### `three_times_hidden_size`

Occurrences: 1

Context: ..._dim]         """         batch_size, seq_length, three_times_hidden_size = fused_qkv.shape         fused_qkv = fused_qkv.v...

[View in documentation](modeling_bloom.py_docs.md)

### `token_indices`

Occurrences: 2

Context: ...en_id).to(logits.device, torch.int32)             token_indices = torch.arange(input_ids.shape[-1], device=logits...

[View in documentation](modeling_bloom.py_docs.md)

### `torch`

Occurrences: 140

Context: ...t math from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_bloom.py_docs.md)

### `torch.nn`

Occurrences: 3

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, Layer...

[View in documentation](modeling_bloom.py_docs.md)

### `torch.nn.attention.flex_attention`

Occurrences: 1

Context: ...fig   if is_torch_flex_attn_available():     from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_a...

[View in documentation](modeling_bloom.py_docs.md)

### `total_loss`

Occurrences: 5

Context: ...ts = end_logits.squeeze(-1).contiguous()          total_loss = None         if start_positions is not None and...

[View in documentation](modeling_bloom.py_docs.md)

### `transformer_outputs`

Occurrences: 17

Context: ...ot None else self.config.use_return_dict          transformer_outputs = self.transformer(             input_ids,       ...

[View in documentation](modeling_bloom.py_docs.md)

### `transformers.models.gptj.modeling_gptj.GPTJModel._prepare_4d_causal_attention_mask_with_cache_position`

Occurrences: 1

Context: ... causal_mask      @staticmethod     # Copied from transformers.models.gptj.modeling_gptj.GPTJModel._prepare_4d_causal_attention_mask_with_cache_position     def _prepare_4d_causal_attention_mask_with_ca...

[View in documentation](modeling_bloom.py_docs.md)

### `transformers.models.gptj.modeling_gptj.GPTJModel._update_causal_mask`

Occurrences: 1

Context: ...all_self_attentions,         )      # Copied from transformers.models.gptj.modeling_gptj.GPTJModel._update_causal_mask     def _update_causal_mask(         self,       ...

[View in documentation](modeling_bloom.py_docs.md)

### `typing`

Occurrences: 1

Context: ...nse. """PyTorch BLOOM model."""  import math from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_bloom.py_docs.md)

### `use_cache`

Occurrences: 29

Context: ...      layer_past: Optional[Cache] = None,         use_cache: bool = False,         output_attentions: bool = ...

[View in documentation](modeling_bloom.py_docs.md)

### `use_return_dict`

Occurrences: 5

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if (input_ids is None) ^ (inputs_embeds ...

[View in documentation](modeling_bloom.py_docs.md)

### `using_compilable_cache`

Occurrences: 3

Context: ...h() if past_key_values is not None else 0         using_compilable_cache = past_key_values.is_compileable if past_key_valu...

[View in documentation](modeling_bloom.py_docs.md)

### `value_layer`

Occurrences: 8

Context: ...er = fused_qkv[..., 1, :].transpose(1, 2)         value_layer = fused_qkv[..., 2, :].transpose(1, 2)         re...

[View in documentation](modeling_bloom.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, self.embed_dim)         self.word_embeddings_lay...

[View in documentation](modeling_bloom.py_docs.md)

### `warning_once`

Occurrences: 3

Context: ...         if layer_idx is None:             logger.warning_once(                 f"Instantiating {self.__class__....

[View in documentation](modeling_bloom.py_docs.md)

### `word_embeddings`

Occurrences: 5

Context: ...          # Embedding + LN Embedding         self.word_embeddings = nn.Embedding(config.vocab_size, self.embed_dim)...

[View in documentation](modeling_bloom.py_docs.md)

### `word_embeddings_layernorm`

Occurrences: 2

Context: ...g(config.vocab_size, self.embed_dim)         self.word_embeddings_layernorm = LayerNorm(self.embed_dim, eps=config.layer_norm...

[View in documentation](modeling_bloom.py_docs.md)

### `zeros_like`

Occurrences: 2

Context: ....pretraining_tp             output_tensor = torch.zeros_like(context_layer)             for i in range(self.pr...

[View in documentation](modeling_bloom.py_docs.md)

