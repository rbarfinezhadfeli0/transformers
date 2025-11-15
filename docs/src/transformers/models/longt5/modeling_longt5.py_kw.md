# Keywords: modeling_longt5.py

**File**: `src/transformers/models/longt5/modeling_longt5.py`
**Keywords extracted**: 329

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, E...

[View in documentation](modeling_longt5.py_docs.md)

### `AttentionMaskConverter`

Occurrences: 3

Context: ...tionMixin from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_longt5.py_docs.md)

### `AutoTokenizer`

Occurrences: 11

Context: ...eft.              Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_longt5.py_docs.md)

### `BaseModelOutput`

Occurrences: 6

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPastAndCrossAttentions,  ...

[View in documentation](modeling_longt5.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 2

Context: ...odeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPastAndCrossAttentions,     Seq2SeqLMOutput,     Seq2SeqModelOutput, ) f...

[View in documentation](modeling_longt5.py_docs.md)

### `BlockMask`

Occurrences: 2

Context: ...    from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_attention import m...

[View in documentation](modeling_longt5.py_docs.md)

### `BoolTensor`

Occurrences: 4

Context: ...e,         decoder_attention_mask: Optional[torch.BoolTensor] = None,         encoder_outputs: Optional[tuple[...

[View in documentation](modeling_longt5.py_docs.md)

### `Cache`

Occurrences: 4

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...genera...

[View in documentation](modeling_longt5.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import CrossEntropyLoss  from ... import initialization as init from ...a...

[View in documentation](modeling_longt5.py_docs.md)

### `DenseReluDense`

Occurrences: 3

Context: ...         if config.is_gated_act:             self.DenseReluDense = LongT5DenseGatedActDense(config)         else: ...

[View in documentation](modeling_longt5.py_docs.md)

### `DynamicCache`

Occurrences: 5

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import Ge...

[View in documentation](modeling_longt5.py_docs.md)

### `EncDecAttention`

Occurrences: 4

Context: ... = None):         super().__init__()         self.EncDecAttention = LongT5Attention(config, has_relative_attention_...

[View in documentation](modeling_longt5.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 5

Context: ...N from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_longt5.py_docs.md)

### `FloatTensor`

Occurrences: 10

Context: ...r] = None,         attention_mask: Optional[torch.FloatTensor] = None,         decoder_input_ids: Optional[torc...

[View in documentation](modeling_longt5.py_docs.md)

### `FusedRMSNorm`

Occurrences: 3

Context: ..._states   try:     from apex.normalization import FusedRMSNorm      LongT5LayerNorm = FusedRMSNorm      logger.i...

[View in documentation](modeling_longt5.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...he, EncoderDecoderCache from ...generation import GenerationMixin from ...modeling_attn_mask_utils import Attention...

[View in documentation](modeling_longt5.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ntionMaskConverter from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_longt5.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... # Copyright 2022 Google LLC., LongT5 Authors and HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modeling_longt5.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...- will use it instead of LongT5LayerNorm") except ImportError:     # using the normal LongT5LayerNorm     pass ...

[View in documentation](modeling_longt5.py_docs.md)

### `LocalSelfAttention`

Occurrences: 2

Context: ... = None):         super().__init__()         self.LocalSelfAttention = LongT5LocalAttention(config, has_relative_atten...

[View in documentation](modeling_longt5.py_docs.md)

### `LongT5Attention`

Occurrences: 4

Context: ....t5.modeling_t5.T5Attention with T5->LongT5 class LongT5Attention(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_longt5.py_docs.md)

### `LongT5Block`

Occurrences: 3

Context: ... if we output them         return outputs   class LongT5Block(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_longt5.py_docs.md)

### `LongT5Config`

Occurrences: 11

Context: ...     logging, ) from .configuration_longt5 import LongT5Config   if is_torch_flex_attn_available():     from tor...

[View in documentation](modeling_longt5.py_docs.md)

### `LongT5DenseActDense`

Occurrences: 3

Context: ...modeling_t5.T5DenseActDense with T5->LongT5 class LongT5DenseActDense(nn.Module):     def __init__(self, config: LongT5...

[View in documentation](modeling_longt5.py_docs.md)

### `LongT5DenseGatedActDense`

Occurrences: 3

Context: ...dden_states)         return hidden_states   class LongT5DenseGatedActDense(nn.Module):     def __init__(self, config: LongT5...

[View in documentation](modeling_longt5.py_docs.md)

### `LongT5EncoderModel`

Occurrences: 4

Context: ...le, (LongT5Model, LongT5ForConditionalGeneration, LongT5EncoderModel)):             init.normal_(module.shared.weight,...

[View in documentation](modeling_longt5.py_docs.md)

### `LongT5ForConditionalGeneration`

Occurrences: 6

Context: ....0)         elif isinstance(module, (LongT5Model, LongT5ForConditionalGeneration, LongT5EncoderModel)):             init.normal_(m...

[View in documentation](modeling_longt5.py_docs.md)

### `LongT5LayerCrossAttention`

Occurrences: 2

Context: ...ng_t5.T5LayerCrossAttention with T5->LongT5 class LongT5LayerCrossAttention(nn.Module):     def __init__(self, config, layer_...

[View in documentation](modeling_longt5.py_docs.md)

### `LongT5LayerFF`

Occurrences: 2

Context: ...ls.t5.modeling_t5.T5LayerFF with T5->LongT5 class LongT5LayerFF(nn.Module):     def __init__(self, config: LongT5...

[View in documentation](modeling_longt5.py_docs.md)

### `LongT5LayerLocalSelfAttention`

Occurrences: 2

Context: ... if we output them         return outputs   class LongT5LayerLocalSelfAttention(nn.Module):     """Local self attention used in e...

[View in documentation](modeling_longt5.py_docs.md)

### `LongT5LayerNorm`

Occurrences: 13

Context: ....t5.modeling_t5.T5LayerNorm with T5->LongT5 class LongT5LayerNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_longt5.py_docs.md)

### `LongT5LayerSelfAttention`

Occurrences: 2

Context: ...ing_t5.T5LayerSelfAttention with T5->LongT5 class LongT5LayerSelfAttention(nn.Module):     def __init__(self, config, has_re...

[View in documentation](modeling_longt5.py_docs.md)

### `LongT5LayerTransientGlobalSelfAttention`

Occurrences: 2

Context: ... if we output them         return outputs   class LongT5LayerTransientGlobalSelfAttention(nn.Module):     """Transient-Global self attentio...

[View in documentation](modeling_longt5.py_docs.md)

### `LongT5LocalAttention`

Occurrences: 3

Context: ... + (attn_weights,)         return outputs   class LongT5LocalAttention(nn.Module):     def __init__(self, config: LongT5...

[View in documentation](modeling_longt5.py_docs.md)

### `LongT5Model`

Occurrences: 5

Context: ...t, factor * 1.0)         elif isinstance(module, (LongT5Model, LongT5ForConditionalGeneration, LongT5EncoderMod...

[View in documentation](modeling_longt5.py_docs.md)

### `LongT5PreTrainedModel`

Occurrences: 6

Context: ...(cross-attention weights)   @auto_docstring class LongT5PreTrainedModel(PreTrainedModel):     config: LongT5Config     ba...

[View in documentation](modeling_longt5.py_docs.md)

### `LongT5Stack`

Occurrences: 6

Context: ...ken_id)          return shifted_input_ids   class LongT5Stack(LongT5PreTrainedModel):     def __init__(self, co...

[View in documentation](modeling_longt5.py_docs.md)

### `LongT5TransientGlobalAttention`

Occurrences: 4

Context: ... + (attn_weights,)         return outputs   class LongT5TransientGlobalAttention(nn.Module):     def __init__(self, config: LongT5...

[View in documentation](modeling_longt5.py_docs.md)

### `LongTensor`

Occurrences: 14

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.F...

[View in documentation](modeling_longt5.py_docs.md)

### `Mesh`

Occurrences: 3

Context: ...x_distance=128):         """         Adapted from Mesh Tensorflow:         https://github.com/tensorflow...

[View in documentation](modeling_longt5.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...ion_type}."             )         self.layer = nn.ModuleList()         self.layer.append(             attentio...

[View in documentation](modeling_longt5.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...q2SeqModelOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import (     DUMMY_INPUTS,     DUMM...

[View in documentation](modeling_longt5.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 10

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_longt5.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch LongT5 model."""  import copy import math from ty...

[View in documentation](modeling_longt5.py_docs.md)

### `SelfAttention`

Occurrences: 2

Context: ... = None):         super().__init__()         self.SelfAttention = LongT5Attention(             config, has_relati...

[View in documentation](modeling_longt5.py_docs.md)

### `TransientGlobalSelfAttention`

Occurrences: 2

Context: ... = None):         super().__init__()         self.TransientGlobalSelfAttention = LongT5TransientGlobalAttention(             con...

[View in documentation](modeling_longt5.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...obalSelfAttention         else:             raise ValueError(                 "For encoder attention mechanism...

[View in documentation](modeling_longt5.py_docs.md)

### `__init__`

Occurrences: 32

Context: ...>LongT5 class LongT5LayerNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         """        ...

[View in documentation](modeling_longt5.py_docs.md)

### `_concatenate_3_blocks`

Occurrences: 6

Context: ....device)     return x.reshape(output_shape)   def _concatenate_3_blocks(x: torch.Tensor, block_dim: int, sequence_dim: in...

[View in documentation](modeling_longt5.py_docs.md)

### `_create_global_aggregates`

Occurrences: 2

Context: ...rn side_relative_position.type(torch.int64)   def _create_global_aggregates(     hidden_states: torch.Tensor, block_ids: torc...

[View in documentation](modeling_longt5.py_docs.md)

### `_get_local_attention_mask`

Occurrences: 3

Context: ...al_and(local_attention_mask, locality_mask)   def _get_local_attention_mask(attention_mask: torch.Tensor, block_len: int, dev...

[View in documentation](modeling_longt5.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...return dummy_inputs      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_longt5.py_docs.md)

### `_make_3block_relative_position_ids`

Occurrences: 2

Context: ...rn torch.cat(blocks_list, dim=sequence_dim)   def _make_3block_relative_position_ids(block_len: int) -> torch.Tensor:     """Makes 3-b...

[View in documentation](modeling_longt5.py_docs.md)

### `_make_global_fixed_block_ids`

Occurrences: 3

Context: ...ocal_attention_mask.unsqueeze(1).to(device)   def _make_global_fixed_block_ids(     attention_mask: torch.Tensor, global_block_s...

[View in documentation](modeling_longt5.py_docs.md)

### `_make_side_relative_position_ids`

Occurrences: 2

Context: ...ch.int), global_segment_ids.type(torch.int)   def _make_side_relative_position_ids(attention_mask: torch.Tensor, global_block_size: ...

[View in documentation](modeling_longt5.py_docs.md)

### `_mask_local_attention_mask`

Occurrences: 2

Context: ...squeeze(1)     return relative_position_ids   def _mask_local_attention_mask(local_attention_mask: torch.Tensor, block_len: in...

[View in documentation](modeling_longt5.py_docs.md)

### `_pad_to_multiple`

Occurrences: 2

Context: ...__name__)   # TODO: Update before the merge   def _pad_to_multiple(x: torch.Tensor, block_len: int, dim: int, pad_va...

[View in documentation](modeling_longt5.py_docs.md)

### `_prepare_4d_causal_attention_mask_with_cache_position`

Occurrences: 3

Context: ...causal mask here (4D).         causal_mask = self._prepare_4d_causal_attention_mask_with_cache_position(             attention_mask,             sequence...

[View in documentation](modeling_longt5.py_docs.md)

### `_relative_position_bucket`

Occurrences: 9

Context: ..._checkpointing = False      @staticmethod     def _relative_position_bucket(relative_position, bidirectional=True, num_bucket...

[View in documentation](modeling_longt5.py_docs.md)

### `_shift_right`

Occurrences: 4

Context: ...nsformers.models.t5.modeling_t5.T5PreTrainedModel._shift_right with T5->LongT5     def _shift_right(self, input_...

[View in documentation](modeling_longt5.py_docs.md)

### `_split_into_blocks`

Occurrences: 9

Context: ...e="constant", value=pad_value)     return x   def _split_into_blocks(x: torch.Tensor, block_len: int, dim: int) -> tor...

[View in documentation](modeling_longt5.py_docs.md)

### `_update_causal_mask`

Occurrences: 3

Context: ...f self.is_decoder:             causal_mask = self._update_causal_mask(                 attention_mask,                 ...

[View in documentation](modeling_longt5.py_docs.md)

### `all_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None         all_c...

[View in documentation](modeling_longt5.py_docs.md)

### `all_cross_attentions`

Occurrences: 5

Context: ...tions = () if output_attentions else None         all_cross_attentions = () if (output_attentions and self.is_decoder) e...

[View in documentation](modeling_longt5.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...  encoder_extended_attention_mask = None          all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_longt5.py_docs.md)

### `apex.normalization`

Occurrences: 2

Context: ...eturn self.weight * hidden_states   try:     from apex.normalization import FusedRMSNorm      LongT5LayerNorm = FusedR...

[View in documentation](modeling_longt5.py_docs.md)

### `attention_layer`

Occurrences: 4

Context: ...decoder         if config.is_decoder:             attention_layer = LongT5LayerSelfAttention         elif config.en...

[View in documentation](modeling_longt5.py_docs.md)

### `attention_mask`

Occurrences: 68

Context: ...k, locality_mask)   def _get_local_attention_mask(attention_mask: torch.Tensor, block_len: int, device: torch.devi...

[View in documentation](modeling_longt5.py_docs.md)

### `attention_output`

Occurrences: 12

Context: ...n_states = self.layer_norm(hidden_states)         attention_output = self.SelfAttention(             normed_hidden_s...

[View in documentation](modeling_longt5.py_docs.md)

### `attention_outputs`

Occurrences: 4

Context: ...hidden_states = self_attention_outputs[0]         attention_outputs = self_attention_outputs[1:]  # Keep self-attenti...

[View in documentation](modeling_longt5.py_docs.md)

### `attention_side_bias`

Occurrences: 4

Context: ...al_segment_ids[:, None, :])[:, None, ...]         attention_side_bias = torch.where(side_attention_mask > 0, 0.0, -1e10...

[View in documentation](modeling_longt5.py_docs.md)

### `attn_mask`

Occurrences: 1

Context: ... rely on its `is_causal` argument instead of its `attn_mask` argument, in         # order to dispatch on Flas...

[View in documentation](modeling_longt5.py_docs.md)

### `attn_output`

Occurrences: 20

Context: ... p=self.dropout, training=self.training)          attn_output = torch.matmul(attn_weights, value_states)       ...

[View in documentation](modeling_longt5.py_docs.md)

### `attn_weights`

Occurrences: 19

Context: ...ch_size, n_heads, seq_length, key_length)         attn_weights = nn.functional.softmax(scores.float(), dim=-1).t...

[View in documentation](modeling_longt5.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ...ls import (     DUMMY_INPUTS,     DUMMY_MASK,     auto_docstring,     is_torch_flex_attn_available,     is_torchdy...

[View in documentation](modeling_longt5.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...el(PreTrainedModel):     config: LongT5Config     base_model_prefix = "transformer"     supports_gradient_checkpointi...

[View in documentation](modeling_longt5.py_docs.md)

### `batch_size`

Occurrences: 73

Context: ...dim] = (1, 1)     pad = sum(pad[::-1], ())     # [batch_size, num_blocks, block_len] -> [batch_size, num_block...

[View in documentation](modeling_longt5.py_docs.md)

### `block_dim`

Occurrences: 9

Context: ...ape)   def _concatenate_3_blocks(x: torch.Tensor, block_dim: int, sequence_dim: int, pad_value: int = 0) -> t...

[View in documentation](modeling_longt5.py_docs.md)

### `block_ends`

Occurrences: 4

Context: ...block_ids: torch.Tensor) -> torch.Tensor:         block_ends = (torch.arange(seq_len) % global_block_size) == ...

[View in documentation](modeling_longt5.py_docs.md)

### `block_ids`

Occurrences: 21

Context: ...tion_mask.shape[:2]      def handle_orphan_tokens(block_ids: torch.Tensor) -> torch.Tensor:         block_end...

[View in documentation](modeling_longt5.py_docs.md)

### `block_len`

Occurrences: 74

Context: ...the merge   def _pad_to_multiple(x: torch.Tensor, block_len: int, dim: int, pad_value: int = 0) -> torch.Tens...

[View in documentation](modeling_longt5.py_docs.md)

### `block_length`

Occurrences: 24

Context: ...turn relative_buckets      def compute_bias(self, block_length: int):         """Compute binned relative positio...

[View in documentation](modeling_longt5.py_docs.md)

### `blocks_list`

Occurrences: 3

Context: ..., pad=pad, mode="constant", value=pad_value)      blocks_list: list[torch.Tensor] = []     for i in range(3):  ...

[View in documentation](modeling_longt5.py_docs.md)

### `cache`

Occurrences: 9

Context: ...can subsequently re-use all key/value_states from cache                 curr_past_key_values = past_key_v...

[View in documentation](modeling_longt5.py_docs.md)

### `cache_position`

Occurrences: 43

Context: ...bias(self, query_length, key_length, device=None, cache_position=None):         """Compute binned relative positio...

[View in documentation](modeling_longt5.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_longt5.py_docs.md)

### `causal_mask`

Occurrences: 25

Context: ...             if mask is not None:                 causal_mask = mask[:, :, :, : key_states.shape[-2]]          ...

[View in documentation](modeling_longt5.py_docs.md)

### `center_position_ids`

Occurrences: 2

Context: ...orch.arange(3 * block_len, dtype=torch.int32)     center_position_ids = position_ids[block_len:-block_len]     # [block...

[View in documentation](modeling_longt5.py_docs.md)

### `clamp_value`

Occurrences: 9

Context: ...and torch.isinf(hidden_states).any():             clamp_value = torch.finfo(hidden_states.dtype).max - 1000    ...

[View in documentation](modeling_longt5.py_docs.md)

### `compute_bias`

Occurrences: 6

Context: ...f_large)         return relative_buckets      def compute_bias(self, query_length, key_length, device=None, cach...

[View in documentation](modeling_longt5.py_docs.md)

### `compute_side_bias`

Occurrences: 2

Context: ...ze(0).unsqueeze(0)         return values      def compute_side_bias(self, mask: torch.Tensor, global_segment_ids: tor...

[View in documentation](modeling_longt5.py_docs.md)

### `context_position`

Occurrences: 7

Context: ...ce         if cache_position is None:             context_position = torch.arange(query_length, dtype=torch.long, de...

[View in documentation](modeling_longt5.py_docs.md)

### `copy`

Occurrences: 8

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](modeling_longt5.py_docs.md)

### `cross_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.cross_attention_cache             else:                 curr_past_key_v...

[View in documentation](modeling_longt5.py_docs.md)

### `cross_attention_outputs`

Occurrences: 3

Context: ...t None         if do_cross_attention:             cross_attention_outputs = self.layer[1](                 hidden_states,  ...

[View in documentation](modeling_longt5.py_docs.md)

### `cross_attentions`

Occurrences: 6

Context: ...not None and is_updated:             # reuse k,v, cross_attentions             key_states = curr_past_key_values.lay...

[View in documentation](modeling_longt5.py_docs.md)

### `curr_past_key_values`

Occurrences: 6

Context: ...e all key/value_states from cache                 curr_past_key_values = past_key_values.cross_attention_cache          ...

[View in documentation](modeling_longt5.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...  curr_past_key_values = past_key_values          current_states = key_value_states if is_cross_attention else hid...

[View in documentation](modeling_longt5.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...puts.attentions,         )   @auto_docstring(     custom_intro="""     LONGT5 Model with a `language modeling` h...

[View in documentation](modeling_longt5.py_docs.md)

### `d_ff`

Occurrences: 7

Context: ...       self.wi = nn.Linear(config.d_model, config.d_ff, bias=False)         self.wo = nn.Linear(config.d...

[View in documentation](modeling_longt5.py_docs.md)

### `d_kv`

Occurrences: 4

Context: ....d_model         self.key_value_proj_dim = config.d_kv         self.n_heads = config.num_heads         s...

[View in documentation](modeling_longt5.py_docs.md)

### `d_model`

Occurrences: 46

Context: ...r().__init__()         self.wi = nn.Linear(config.d_model, config.d_ff, bias=False)         self.wo = nn.Li...

[View in documentation](modeling_longt5.py_docs.md)

### `decoder_attention_mask`

Occurrences: 7

Context: ...             "input_ids": input_ids,             "decoder_attention_mask": input_mask,         }         return dummy_inpu...

[View in documentation](modeling_longt5.py_docs.md)

### `decoder_attentions`

Occurrences: 2

Context: ...states=decoder_outputs.hidden_states,             decoder_attentions=decoder_outputs.attentions,             cross_att...

[View in documentation](modeling_longt5.py_docs.md)

### `decoder_config`

Occurrences: 10

Context: ...lf.encoder = LongT5Stack(encoder_config)          decoder_config = copy.deepcopy(config)         decoder_config.is...

[View in documentation](modeling_longt5.py_docs.md)

### `decoder_hidden_states`

Occurrences: 2

Context: ...lues=decoder_outputs.past_key_values,             decoder_hidden_states=decoder_outputs.hidden_states,             decode...

[View in documentation](modeling_longt5.py_docs.md)

### `decoder_input_ids`

Occurrences: 20

Context: ...DUMMY_MASK)         dummy_inputs = {             "decoder_input_ids": input_ids,             "input_ids": input_ids, ...

[View in documentation](modeling_longt5.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 5

Context: ...ts_embeds: Optional[torch.Tensor] = None,         decoder_inputs_embeds: Optional[torch.Tensor] = None,         use_cache...

[View in documentation](modeling_longt5.py_docs.md)

### `decoder_outputs`

Occurrences: 14

Context: ...es = encoder_outputs[0]          # Decode         decoder_outputs = self.decoder(             input_ids=decoder_inp...

[View in documentation](modeling_longt5.py_docs.md)

### `decoder_start_token_id`

Occurrences: 5

Context: ...T5     def _shift_right(self, input_ids):         decoder_start_token_id = self.config.decoder_start_token_id         pad_...

[View in documentation](modeling_longt5.py_docs.md)

### `dense_act_fn`

Occurrences: 2

Context: ...ig.dropout_rate)         self.act = ACT2FN[config.dense_act_fn]      def forward(self, hidden_states):         h...

[View in documentation](modeling_longt5.py_docs.md)

### `dim_per_head`

Occurrences: 9

Context: ...value states -> (batch_size, seq_length, n_heads, dim_per_head)         query_states = shape(self.q(hidden_state...

[View in documentation](modeling_longt5.py_docs.md)

### `do_cross_attention`

Occurrences: 2

Context: ...ates, min=-clamp_value, max=clamp_value)          do_cross_attention = self.is_decoder and encoder_hidden_states is no...

[View in documentation](modeling_longt5.py_docs.md)

### `dropout_rate`

Occurrences: 11

Context: ...s=False)         self.dropout = nn.Dropout(config.dropout_rate)         self.act = ACT2FN[config.dense_act_fn]  ...

[View in documentation](modeling_longt5.py_docs.md)

### `dummy_inputs`

Occurrences: 4

Context: ...nsformers.models.t5.modeling_t5.T5PreTrainedModel.dummy_inputs     def dummy_inputs(self):         input_ids = t...

[View in documentation](modeling_longt5.py_docs.md)

### `embed_tokens`

Occurrences: 9

Context: ...):         super().__init__(config)          self.embed_tokens = nn.Embedding(config.vocab_size, config.d_model)...

[View in documentation](modeling_longt5.py_docs.md)

### `encoder_attention_mask`

Occurrences: 8

Context: ...None,         encoder_hidden_states=None,         encoder_attention_mask=None,         encoder_decoder_position_bias=None,...

[View in documentation](modeling_longt5.py_docs.md)

### `encoder_attention_type`

Occurrences: 4

Context: ...er = LongT5LayerSelfAttention         elif config.encoder_attention_type == "local":             attention_layer = LongT5L...

[View in documentation](modeling_longt5.py_docs.md)

### `encoder_attentions`

Occurrences: 2

Context: ...states=encoder_outputs.hidden_states,             encoder_attentions=encoder_outputs.attentions,         )   @auto_doc...

[View in documentation](modeling_longt5.py_docs.md)

### `encoder_batch_size`

Occurrences: 2

Context: ...nd encoder_hidden_states is not None:             encoder_batch_size, encoder_sequence_length, _ = encoder_hidden_stat...

[View in documentation](modeling_longt5.py_docs.md)

### `encoder_config`

Occurrences: 13

Context: ...dding(config.vocab_size, config.d_model)          encoder_config = copy.deepcopy(config)         encoder_config.is...

[View in documentation](modeling_longt5.py_docs.md)

### `encoder_decoder_position_bias`

Occurrences: 5

Context: ...one,         encoder_attention_mask=None,         encoder_decoder_position_bias=None,         past_key_values=None,         use_c...

[View in documentation](modeling_longt5.py_docs.md)

### `encoder_extended_attention_mask`

Occurrences: 3

Context: ...n_shape, device=inputs_embeds.device)             encoder_extended_attention_mask = self.invert_attention_mask(encoder_attention_ma...

[View in documentation](modeling_longt5.py_docs.md)

### `encoder_hidden_shape`

Occurrences: 2

Context: ...gth, _ = encoder_hidden_states.size()             encoder_hidden_shape = (encoder_batch_size, encoder_sequence_length)  ...

[View in documentation](modeling_longt5.py_docs.md)

### `encoder_hidden_states`

Occurrences: 12

Context: ...on_mask=None,         position_bias=None,         encoder_hidden_states=None,         encoder_attention_mask=None,       ...

[View in documentation](modeling_longt5.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 2

Context: ...ons=decoder_outputs.cross_attentions,             encoder_last_hidden_state=encoder_outputs.last_hidden_state,             en...

[View in documentation](modeling_longt5.py_docs.md)

### `encoder_outputs`

Occurrences: 32

Context: ..._mask: Optional[torch.BoolTensor] = None,         encoder_outputs: Optional[tuple[tuple[torch.FloatTensor]]] = None...

[View in documentation](modeling_longt5.py_docs.md)

### `encoder_sequence_length`

Occurrences: 2

Context: ...ates is not None:             encoder_batch_size, encoder_sequence_length, _ = encoder_hidden_states.size()             enc...

[View in documentation](modeling_longt5.py_docs.md)

### `err_msg_prefix`

Occurrences: 6

Context: ...t None and inputs_embeds is not None:             err_msg_prefix = "decoder_" if self.is_decoder else ""          ...

[View in documentation](modeling_longt5.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...                (sequence_length, target_length), fill_value=min_dtype, dtype=dtype, device=cache_position.dev...

[View in documentation](modeling_longt5.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ....num_layers)             ]         )         self.final_layer_norm = LongT5LayerNorm(config.d_model, eps=config.laye...

[View in documentation](modeling_longt5.py_docs.md)

### `fixed_block_mask`

Occurrences: 5

Context: ...k_ids, full_blocks)         return block_ids      fixed_block_mask = torch.ones_like(attention_mask, device=attentio...

[View in documentation](modeling_longt5.py_docs.md)

### `flex_attention`

Occurrences: 3

Context: ...lex_attn_available():     from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_a...

[View in documentation](modeling_longt5.py_docs.md)

### `forward`

Occurrences: 20

Context: ...ze))         self.variance_epsilon = eps      def forward(self, hidden_states):         # LongT5 uses a lay...

[View in documentation](modeling_longt5.py_docs.md)

### `forwarded_states`

Occurrences: 4

Context: ...e)      def forward(self, hidden_states):         forwarded_states = self.layer_norm(hidden_states)         forwarde...

[View in documentation](modeling_longt5.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...ongT5Model          >>> tokenizer = AutoTokenizer.from_pretrained("google/long-t5-local-base")         >>> model = ...

[View in documentation](modeling_longt5.py_docs.md)

### `full_blocks`

Occurrences: 3

Context: ...h.logical_and(block_ends, block_ids >= 0)         full_blocks = true_block_ends.sum(-1).unsqueeze(-1).type(bloc...

[View in documentation](modeling_longt5.py_docs.md)

### `full_like`

Occurrences: 3

Context: ...in(             relative_position_if_large, torch.full_like(relative_position_if_large, num_buckets - 1)     ...

[View in documentation](modeling_longt5.py_docs.md)

### `get_encoder`

Occurrences: 3

Context: ...der.set_input_embeddings(new_embeddings)      def get_encoder(self):         return self.encoder      @auto_doc...

[View in documentation](modeling_longt5.py_docs.md)

### `get_input_embeddings`

Occurrences: 3

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.shared      def set_in...

[View in documentation](modeling_longt5.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...rt make_flex_block_causal_mask   logger = logging.get_logger(__name__)   # TODO: Update before the merge   def...

[View in documentation](modeling_longt5.py_docs.md)

### `get_max_cache_shape`

Occurrences: 1

Context: ...ache:             target_length = past_key_values.get_max_cache_shape()         else:             target_length = (    ...

[View in documentation](modeling_longt5.py_docs.md)

### `get_seq_length`

Occurrences: 2

Context: ...         past_key_values_length = past_key_values.get_seq_length() if past_key_values is not None else 0         i...

[View in documentation](modeling_longt5.py_docs.md)

### `global_block_ids`

Occurrences: 14

Context: ...0.0, 1.0, -1000.0).type(attention_mask.dtype)     global_block_ids = torch.floor(mask + fixed_block_mask - 1.0).type...

[View in documentation](modeling_longt5.py_docs.md)

### `global_block_size`

Occurrences: 13

Context: ...ixed_block_ids(     attention_mask: torch.Tensor, global_block_size: int ) -> tuple[torch.Tensor, torch.Tensor]:     ...

[View in documentation](modeling_longt5.py_docs.md)

### `global_input_layer_norm`

Occurrences: 2

Context: ...attention_num_buckets, self.n_heads)         self.global_input_layer_norm = LongT5LayerNorm(config.d_model, eps=config.laye...

[View in documentation](modeling_longt5.py_docs.md)

### `global_inputs`

Occurrences: 5

Context: ...al_seq_len = global_segment_ids.shape[-1]         global_inputs = _create_global_aggregates(hidden_states, block_...

[View in documentation](modeling_longt5.py_docs.md)

### `global_positions`

Occurrences: 2

Context: ...global_seq_len = global_segment_ids.shape[-1]     global_positions = torch.arange(global_seq_len, device=block_ids.d...

[View in documentation](modeling_longt5.py_docs.md)

### `global_relative_attention_bias`

Occurrences: 3

Context: ...elf.has_relative_attention_bias:             self.global_relative_attention_bias = nn.Embedding(self.relative_attention_num_bucket...

[View in documentation](modeling_longt5.py_docs.md)

### `global_segment_ids`

Occurrences: 14

Context: ...ype, device=global_block_ids.device         )     global_segment_ids = torch.cumsum(torch.ones(batch_size, num_globals...

[View in documentation](modeling_longt5.py_docs.md)

### `global_seq_len`

Occurrences: 22

Context: ..._block_ids(attention_mask, global_block_size)     global_seq_len = global_segment_ids.shape[-1]     global_positio...

[View in documentation](modeling_longt5.py_docs.md)

### `gradient_checkpointing`

Occurrences: 7

Context: ...ttention_num_buckets, self.n_heads)          self.gradient_checkpointing = False      @staticmethod     def _relative_posi...

[View in documentation](modeling_longt5.py_docs.md)

### `handle_orphan_tokens`

Occurrences: 2

Context: ...size, seq_len = attention_mask.shape[:2]      def handle_orphan_tokens(block_ids: torch.Tensor) -> torch.Tensor:        ...

[View in documentation](modeling_longt5.py_docs.md)

### `has_relative_attention_bias`

Occurrences: 31

Context: ...      self,         config: LongT5Config,         has_relative_attention_bias=False,         layer_idx: Optional[int] = None,  ...

[View in documentation](modeling_longt5.py_docs.md)

### `hidden_gelu`

Occurrences: 2

Context: ...n]      def forward(self, hidden_states):         hidden_gelu = self.act(self.wi_0(hidden_states))         hidd...

[View in documentation](modeling_longt5.py_docs.md)

### `hidden_linear`

Occurrences: 2

Context: ...gelu = self.act(self.wi_0(hidden_states))         hidden_linear = self.wi_1(hidden_states)         hidden_states ...

[View in documentation](modeling_longt5.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...ongT5LayerNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         """         Construct a layer...

[View in documentation](modeling_longt5.py_docs.md)

### `hidden_states`

Occurrences: 117

Context: ...torch.int64)   def _create_global_aggregates(     hidden_states: torch.Tensor, block_ids: torch.Tensor, global_se...

[View in documentation](modeling_longt5.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...not None:             loss_fct = CrossEntropyLoss(ignore_index=-100)              labels = labels.to(lm_logits.d...

[View in documentation](modeling_longt5.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...torch.nn import CrossEntropyLoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_longt5.py_docs.md)

### `initializer_factor`

Occurrences: 1

Context: ...alize the weights"""         factor = self.config.initializer_factor  # Used for testing weights initialization       ...

[View in documentation](modeling_longt5.py_docs.md)

### `inner_dim`

Occurrences: 18

Context: ...  self.dropout = config.dropout_rate         self.inner_dim = self.n_heads * self.key_value_proj_dim         ...

[View in documentation](modeling_longt5.py_docs.md)

### `input_ids`

Occurrences: 46

Context: ....dummy_inputs     def dummy_inputs(self):         input_ids = torch.tensor(DUMMY_INPUTS)         input_mask =...

[View in documentation](modeling_longt5.py_docs.md)

### `input_mask`

Occurrences: 2

Context: ...   input_ids = torch.tensor(DUMMY_INPUTS)         input_mask = torch.tensor(DUMMY_MASK)         dummy_inputs =...

[View in documentation](modeling_longt5.py_docs.md)

### `input_shape`

Occurrences: 4

Context: ...)         elif input_ids is not None:             input_shape = input_ids.size()             input_ids = input_...

[View in documentation](modeling_longt5.py_docs.md)

### `input_tensor`

Occurrences: 5

Context: ...n_mask: Union[torch.Tensor, "BlockMask"],         input_tensor: torch.Tensor,         cache_position: torch.Tens...

[View in documentation](modeling_longt5.py_docs.md)

### `inputs_embeds`

Occurrences: 26

Context: ...one,         encoder_attention_mask=None,         inputs_embeds=None,         past_key_values=None,         use_c...

[View in documentation](modeling_longt5.py_docs.md)

### `invert_attention_mask`

Occurrences: 1

Context: ...           encoder_extended_attention_mask = self.invert_attention_mask(encoder_attention_mask)         else:            ...

[View in documentation](modeling_longt5.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...  # For SDPA, when possible, we will rely on its `is_causal` argument instead of its `attn_mask` argument, in...

[View in documentation](modeling_longt5.py_docs.md)

### `is_compileable`

Occurrences: 1

Context: ...         using_compilable_cache = past_key_values.is_compileable if past_key_values is not None else False        ...

[View in documentation](modeling_longt5.py_docs.md)

### `is_cross_attention`

Occurrences: 6

Context: ...s a cross-attention layer for the decoder         is_cross_attention = key_value_states is not None          query_sta...

[View in documentation](modeling_longt5.py_docs.md)

### `is_decoder`

Occurrences: 31

Context: ...e,     ):         super().__init__()         self.is_decoder = config.is_decoder         self.has_relative_att...

[View in documentation](modeling_longt5.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...ey_values is None:                 if self.config.is_encoder_decoder:                     past_key_values = EncoderDec...

[View in documentation](modeling_longt5.py_docs.md)

### `is_gated_act`

Occurrences: 1

Context: ...ig):         super().__init__()         if config.is_gated_act:             self.DenseReluDense = LongT5DenseGat...

[View in documentation](modeling_longt5.py_docs.md)

### `is_small`

Occurrences: 6

Context: ...ions         max_exact = num_buckets // 2         is_small = relative_position < max_exact          # The ot...

[View in documentation](modeling_longt5.py_docs.md)

### `is_torch_flex_attn_available`

Occurrences: 2

Context: ...Y_INPUTS,     DUMMY_MASK,     auto_docstring,     is_torch_flex_attn_available,     is_torchdynamo_compiling,     logging, ) fro...

[View in documentation](modeling_longt5.py_docs.md)

### `is_torchdynamo_compiling`

Occurrences: 2

Context: ..._docstring,     is_torch_flex_attn_available,     is_torchdynamo_compiling,     logging, ) from .configuration_longt5 import...

[View in documentation](modeling_longt5.py_docs.md)

### `is_training`

Occurrences: 1

Context: ...y_values_length=past_seen_tokens,                 is_training=self.training,             ):                 ret...

[View in documentation](modeling_longt5.py_docs.md)

### `is_updated`

Occurrences: 5

Context: ... used. Otherwise we'll get `DynamicCache`         is_updated = False         if isinstance(past_key_values, En...

[View in documentation](modeling_longt5.py_docs.md)

### `key_length`

Occurrences: 12

Context: ...buckets      def compute_bias(self, query_length, key_length, device=None, cache_position=None):         """Co...

[View in documentation](modeling_longt5.py_docs.md)

### `key_states`

Occurrences: 25

Context: ...        # reuse k,v, cross_attentions             key_states = curr_past_key_values.layers[self.layer_idx].key...

[View in documentation](modeling_longt5.py_docs.md)

### `key_value_length`

Occurrences: 4

Context: ...l 4D mask of shape `(batch_size, 1, query_length, key_value_length)` from a 2D mask of shape         `(batch_size, k...

[View in documentation](modeling_longt5.py_docs.md)

### `key_value_proj_dim`

Occurrences: 14

Context: ...       self.d_model = config.d_model         self.key_value_proj_dim = config.d_kv         self.n_heads = config.num_h...

[View in documentation](modeling_longt5.py_docs.md)

### `key_value_states`

Occurrences: 10

Context: ...        hidden_states,         mask=None,         key_value_states=None,         position_bias=None,         past_ke...

[View in documentation](modeling_longt5.py_docs.md)

### `last_hidden_state`

Occurrences: 9

Context: ...odelOutputWithPastAndCrossAttentions(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_longt5.py_docs.md)

### `last_hidden_states`

Occurrences: 2

Context: ... decoder_input_ids=decoder_input_ids)         >>> last_hidden_states = outputs.last_hidden_state         ```"""       ...

[View in documentation](modeling_longt5.py_docs.md)

### `layer_idx`

Occurrences: 25

Context: ...       has_relative_attention_bias=False,         layer_idx: Optional[int] = None,     ):         super().__i...

[View in documentation](modeling_longt5.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...tes = self.dropout(inputs_embeds)          for i, layer_module in enumerate(self.block):             if output_h...

[View in documentation](modeling_longt5.py_docs.md)

### `layer_norm`

Occurrences: 11

Context: ...ard(self, hidden_states):         # LongT5 uses a layer_norm which only scales and doesn't shift, which is als...

[View in documentation](modeling_longt5.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 7

Context: ...norm = LongT5LayerNorm(config.d_model, eps=config.layer_norm_epsilon)         self.dropout = nn.Dropout(config.dropout...

[View in documentation](modeling_longt5.py_docs.md)

### `layer_output`

Occurrences: 2

Context: ... cache_position=cache_position,         )         layer_output = hidden_states + self.dropout(attention_output[0...

[View in documentation](modeling_longt5.py_docs.md)

### `layer_outputs`

Occurrences: 8

Context: ...all_hidden_states + (hidden_states,)              layer_outputs = layer_module(                 hidden_states,   ...

[View in documentation](modeling_longt5.py_docs.md)

### `lm_head`

Occurrences: 5

Context: ...std=factor * 1.0)             if hasattr(module, "lm_head") and not self.config.tie_word_embeddings:       ...

[View in documentation](modeling_longt5.py_docs.md)

### `lm_logits`

Occurrences: 6

Context: ...sequence_output * (self.model_dim**-0.5)          lm_logits = self.lm_head(sequence_output)          loss = N...

[View in documentation](modeling_longt5.py_docs.md)

### `local_attention_mask`

Occurrences: 13

Context: ...ive_position_ids   def _mask_local_attention_mask(local_attention_mask: torch.Tensor, block_len: int) -> torch.Tensor:  ...

[View in documentation](modeling_longt5.py_docs.md)

### `local_radius`

Occurrences: 10

Context: ...s are not allowed to attend tokens farther than ``local_radius."""     relative_position_ids = _make_3block_rela...

[View in documentation](modeling_longt5.py_docs.md)

### `locality_mask`

Occurrences: 6

Context: ..._make_3block_relative_position_ids(block_len)     locality_mask = torch.abs(relative_position_ids) < block_len   ...

[View in documentation](modeling_longt5.py_docs.md)

### `logical_and`

Occurrences: 3

Context: ....to(local_attention_mask.device)     return torch.logical_and(local_attention_mask, locality_mask)   def _get_l...

[View in documentation](modeling_longt5.py_docs.md)

### `long_attention`

Occurrences: 1

Context: ...xformer/blob/main/flaxformer/architectures/longt5/long_attention.py.      In our scenario, as we use this strategy...

[View in documentation](modeling_longt5.py_docs.md)

### `loss_fct`

Occurrences: 2

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss(ignore_index=-100)            ...

[View in documentation](modeling_longt5.py_docs.md)

### `make_flex_block_causal_mask`

Occurrences: 2

Context: ...k      from ...integrations.flex_attention import make_flex_block_causal_mask   logger = logging.get_logger(__name__)   # TODO:...

[View in documentation](modeling_longt5.py_docs.md)

### `mask_length`

Occurrences: 4

Context: ...ntiguous memory for in-place edit                 mask_length = attention_mask.shape[-1]                 paddin...

[View in documentation](modeling_longt5.py_docs.md)

### `mask_seq_length`

Occurrences: 2

Context: ... can be calculated via length of past             mask_seq_length = past_key_values_length + seq_length            ...

[View in documentation](modeling_longt5.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...mask_length] = causal_mask[:, :, :, :mask_length].masked_fill(                     padding_mask, min_dtype     ...

[View in documentation](modeling_longt5.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...abels by `pad_token_id`         shifted_input_ids.masked_fill_(shifted_input_ids == -100, pad_token_id)         ...

[View in documentation](modeling_longt5.py_docs.md)

### `math`

Occurrences: 4

Context: .... """PyTorch LongT5 model."""  import copy import math from typing import Any, Optional, Union  import t...

[View in documentation](modeling_longt5.py_docs.md)

### `max_distance`

Occurrences: 22

Context: ...ive_position, bidirectional=True, num_buckets=32, max_distance=128):         """         Adapted from Mesh Tenso...

[View in documentation](modeling_longt5.py_docs.md)

### `max_exact`

Occurrences: 18

Context: ...ets are for exact increments in positions         max_exact = num_buckets // 2         is_small = relative_po...

[View in documentation](modeling_longt5.py_docs.md)

### `memory_position`

Occurrences: 11

Context: ...tion. The relative position is defined as         memory_position - query_position, i.e. the distance in tokens fro...

[View in documentation](modeling_longt5.py_docs.md)

### `mesh_tensorflow`

Occurrences: 3

Context: ...esh/blob/0cb87fe07da627bf0b7e60475d59f95ed6b5be3d/mesh_tensorflow/transformer/transformer_layers.py#L593          T...

[View in documentation](modeling_longt5.py_docs.md)

### `min_dtype`

Occurrences: 5

Context: ...hub.com/pytorch/pytorch/issues/110213             min_dtype = torch.finfo(dtype).min             causal_mask ...

[View in documentation](modeling_longt5.py_docs.md)

### `model_dim`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.model_dim = config.d_model          self.shared = nn.Embedd...

[View in documentation](modeling_longt5.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_la...

[View in documentation](modeling_longt5.py_docs.md)

### `modeling_gptj`

Occurrences: 2

Context: ...    )      # Copied from transformers.models.gptj.modeling_gptj.GPTJModel._update_causal_mask     def _update_cau...

[View in documentation](modeling_longt5.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ..._mask_utils import AttentionMaskConverter from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_longt5.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modeling_longt5.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...eq2SeqLMOutput,     Seq2SeqModelOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import (    ...

[View in documentation](modeling_longt5.py_docs.md)

### `n_heads`

Occurrences: 38

Context: ...elf.key_value_proj_dim = config.d_kv         self.n_heads = config.num_heads         self.dropout = config....

[View in documentation](modeling_longt5.py_docs.md)

### `new_embeddings`

Occurrences: 13

Context: ...put_embeddings     def set_input_embeddings(self, new_embeddings):         self.embed_tokens = new_embeddings     ...

[View in documentation](modeling_longt5.py_docs.md)

### `new_shape`

Occurrences: 3

Context: ...equence is given     if not all(x.shape):         new_shape = list(x.shape)         new_shape[dim] += pad_len...

[View in documentation](modeling_longt5.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ...         )          shifted_input_ids = input_ids.new_zeros(input_ids.shape)         shifted_input_ids[..., 1...

[View in documentation](modeling_longt5.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...        }         return dummy_inputs      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_longt5.py_docs.md)

### `normed_hidden_states`

Occurrences: 8

Context: ...alse,         cache_position=None,     ):         normed_hidden_states = self.layer_norm(hidden_states)         attentio...

[View in documentation](modeling_longt5.py_docs.md)

### `num_block`

Occurrences: 5

Context: ...ention_mask, block_len, dim=1)     # [batch_size, num_block, 3 * block_len]     _3blocked_attention_mask = _c...

[View in documentation](modeling_longt5.py_docs.md)

### `num_blocks`

Occurrences: 19

Context: ...d_to_multiple(x, block_len, dim, pad_value=0)     num_blocks = x.shape[dim] // block_len     output_shape = x....

[View in documentation](modeling_longt5.py_docs.md)

### `num_buckets`

Occurrences: 28

Context: ...ion_bucket(relative_position, bidirectional=True, num_buckets=32, max_distance=128):         """         Adapte...

[View in documentation](modeling_longt5.py_docs.md)

### `num_decoder_layers`

Occurrences: 2

Context: ... False         decoder_config.num_layers = config.num_decoder_layers         self.decoder = LongT5Stack(decoder_config...

[View in documentation](modeling_longt5.py_docs.md)

### `num_globals`

Occurrences: 4

Context: ..._ids = handle_orphan_tokens(global_block_ids)     num_globals = seq_len // global_block_size     # [batch_size,...

[View in documentation](modeling_longt5.py_docs.md)

### `num_heads`

Occurrences: 18

Context: ...j_dim = config.d_kv         self.n_heads = config.num_heads         self.dropout = config.dropout_rate       ...

[View in documentation](modeling_longt5.py_docs.md)

### `num_layers`

Occurrences: 3

Context: ...ayer_idx=i)                 for i in range(config.num_layers)             ]         )         self.final_layer...

[View in documentation](modeling_longt5.py_docs.md)

### `one_hot`

Occurrences: 1

Context: ...vice)     )     one_hot_block_ids = nn.functional.one_hot(block_ids.type(torch.int64), global_seq_len + 1)[...

[View in documentation](modeling_longt5.py_docs.md)

### `one_hot_block_ids`

Occurrences: 2

Context: ...ock_ids.dtype, device=block_ids.device)     )     one_hot_block_ids = nn.functional.one_hot(block_ids.type(torch.int6...

[View in documentation](modeling_longt5.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...   return block_ids      fixed_block_mask = torch.ones_like(attention_mask, device=attention_mask.device) / g...

[View in documentation](modeling_longt5.py_docs.md)

### `output_attentions`

Occurrences: 51

Context: ...ery_length=None,         use_cache=False,         output_attentions=False,         cache_position=None,     ):       ...

[View in documentation](modeling_longt5.py_docs.md)

### `output_hidden_states`

Occurrences: 21

Context: ...che=None,         output_attentions=None,         output_hidden_states=None,         return_dict=None,         cache_pos...

[View in documentation](modeling_longt5.py_docs.md)

### `output_shape`

Occurrences: 5

Context: ...0)     num_blocks = x.shape[dim] // block_len     output_shape = x.shape[:dim] + (num_blocks, block_len) + x.sha...

[View in documentation](modeling_longt5.py_docs.md)

### `pad_len`

Occurrences: 3

Context: ...e length will be a multiple of `block_len`"""     pad_len = -x.shape[dim] % block_len     # Handle cases wh...

[View in documentation](modeling_longt5.py_docs.md)

### `pad_token_id`

Occurrences: 9

Context: ...n_id = self.config.decoder_start_token_id         pad_token_id = self.config.pad_token_id          if decoder_st...

[View in documentation](modeling_longt5.py_docs.md)

### `pad_value`

Occurrences: 6

Context: ...ltiple(x: torch.Tensor, block_len: int, dim: int, pad_value: int = 0) -> torch.Tensor:     """Pad a tensor so...

[View in documentation](modeling_longt5.py_docs.md)

### `padding_mask`

Occurrences: 4

Context: ...length = attention_mask.shape[-1]                 padding_mask = causal_mask[:, :, :, :mask_length] + attention_...

[View in documentation](modeling_longt5.py_docs.md)

### `past_key_values`

Occurrences: 58

Context: ..._states=None,         position_bias=None,         past_key_values=None,         query_length=None,         use_cach...

[View in documentation](modeling_longt5.py_docs.md)

### `past_key_values_length`

Occurrences: 5

Context: ...place             past_key_values = None          past_key_values_length = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_longt5.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...il         # to infer the attention mask.         past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_longt5.py_docs.md)

### `position_bias`

Occurrences: 54

Context: ...mask=None,         key_value_states=None,         position_bias=None,         past_key_values=None,         query...

[View in documentation](modeling_longt5.py_docs.md)

### `position_bias_masked`

Occurrences: 2

Context: ...ition_bias = position_bias + causal_mask          position_bias_masked = position_bias         scores += position_bias_m...

[View in documentation](modeling_longt5.py_docs.md)

### `position_ids`

Occurrences: 3

Context: ...relative position ids for local attention."""     position_ids = torch.arange(3 * block_len, dtype=torch.int32) ...

[View in documentation](modeling_longt5.py_docs.md)

### `post_init`

Occurrences: 4

Context: ...e weights and apply final processing         self.post_init()      # Copied from transformers.models.t5.model...

[View in documentation](modeling_longt5.py_docs.md)

### `prepare_decoder_input_ids_from_labels`

Occurrences: 1

Context: ...ns=encoder_outputs.attentions,         )      def prepare_decoder_input_ids_from_labels(self, labels: torch.Tensor):         return self....

[View in documentation](modeling_longt5.py_docs.md)

### `query_length`

Occurrences: 15

Context: ...turn relative_buckets      def compute_bias(self, query_length, key_length, device=None, cache_position=None):  ...

[View in documentation](modeling_longt5.py_docs.md)

### `query_position`

Occurrences: 3

Context: ... position is defined as         memory_position - query_position, i.e. the distance in tokens from the attending p...

[View in documentation](modeling_longt5.py_docs.md)

### `query_states`

Occurrences: 13

Context: ...attention = key_value_states is not None          query_states = self.q(hidden_states)         query_states = qu...

[View in documentation](modeling_longt5.py_docs.md)

### `real_seq_length`

Occurrences: 2

Context: ...eal length of queries (aka with past)             real_seq_length = query_length if query_length is not None else c...

[View in documentation](modeling_longt5.py_docs.md)

### `relative_attention_bias`

Occurrences: 14

Context: ...elf.has_relative_attention_bias:             self.relative_attention_bias = nn.Embedding(self.relative_attention_num_bucket...

[View in documentation](modeling_longt5.py_docs.md)

### `relative_attention_max_distance`

Occurrences: 10

Context: ...onfig.relative_attention_num_buckets         self.relative_attention_max_distance = config.relative_attention_max_distance         ...

[View in documentation](modeling_longt5.py_docs.md)

### `relative_attention_num_buckets`

Occurrences: 14

Context: ...n_bias = has_relative_attention_bias         self.relative_attention_num_buckets = config.relative_attention_num_buckets         s...

[View in documentation](modeling_longt5.py_docs.md)

### `relative_buckets`

Occurrences: 12

Context: ...in the range [0, num_buckets)         """         relative_buckets = 0         if bidirectional:             num_buc...

[View in documentation](modeling_longt5.py_docs.md)

### `relative_position`

Occurrences: 48

Context: ...  @staticmethod     def _relative_position_bucket(relative_position, bidirectional=True, num_buckets=32, max_distance...

[View in documentation](modeling_longt5.py_docs.md)

### `relative_position_bucket`

Occurrences: 6

Context: ...ition  # shape (query_length, key_length)         relative_position_bucket = self._relative_position_bucket(             rel...

[View in documentation](modeling_longt5.py_docs.md)

### `relative_position_ids`

Occurrences: 4

Context: ...:-block_len]     # [block_len, 3 * block_len]     relative_position_ids = position_ids.unsqueeze(0) - center_position_ids...

[View in documentation](modeling_longt5.py_docs.md)

### `relative_position_if_large`

Occurrences: 15

Context: ...gger bins in positions up to max_distance         relative_position_if_large = max_exact + (             torch.log(relative_po...

[View in documentation](modeling_longt5.py_docs.md)

### `relative_positions`

Occurrences: 3

Context: ...e_position and larger buckets for larger absolute relative_positions. All relative         positions >=max_distance ma...

[View in documentation](modeling_longt5.py_docs.md)

### `requires_grad`

Occurrences: 3

Context: ... self.training:                     position_bias.requires_grad = True             else:                 position...

[View in documentation](modeling_longt5.py_docs.md)

### `return_dict`

Occurrences: 34

Context: ...e=False,         output_attentions=False,         return_dict=True,         cache_position=None,     ):        ...

[View in documentation](modeling_longt5.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...ve been shown that owning a dog is good for you", return_tensors="pt"         ... ).input_ids  # Batch size 1     ...

[View in documentation](modeling_longt5.py_docs.md)

### `scaled_dot_product_attention`

Occurrences: 1

Context: ...      # using left padding. This is required by F.scaled_dot_product_attention memory-efficient attention path.             # De...

[View in documentation](modeling_longt5.py_docs.md)

### `self_attention_cache`

Occurrences: 2

Context: ...           curr_past_key_values = past_key_values.self_attention_cache         else:             curr_past_key_values = ...

[View in documentation](modeling_longt5.py_docs.md)

### `self_attention_outputs`

Occurrences: 3

Context: ...True,         cache_position=None,     ):         self_attention_outputs = self.layer[0](             hidden_states,      ...

[View in documentation](modeling_longt5.py_docs.md)

### `seq_len`

Occurrences: 15

Context: ...ce are represented by -1.     """     batch_size, seq_len = attention_mask.shape[:2]      def handle_orphan...

[View in documentation](modeling_longt5.py_docs.md)

### `seq_length`

Occurrences: 18

Context: ...tes).         """         # Input is (batch_size, seq_length, dim)         # Mask is (batch_size, 1, 1, key_le...

[View in documentation](modeling_longt5.py_docs.md)

### `sequence_dim`

Occurrences: 7

Context: ...atenate_3_blocks(x: torch.Tensor, block_dim: int, sequence_dim: int, pad_value: int = 0) -> torch.Tensor:     ""...

[View in documentation](modeling_longt5.py_docs.md)

### `sequence_length`

Occurrences: 11

Context: ... None          dtype = input_tensor.dtype         sequence_length = input_tensor.shape[1]         if using_compilab...

[View in documentation](modeling_longt5.py_docs.md)

### `sequence_output`

Occurrences: 4

Context: ...cache_position=cache_position,         )          sequence_output = decoder_outputs[0]          if self.config.tie_...

[View in documentation](modeling_longt5.py_docs.md)

### `set_input_embeddings`

Occurrences: 10

Context: ...d from transformers.models.t5.modeling_t5.T5Stack.set_input_embeddings     def set_input_embeddings(self, new_embeddings...

[View in documentation](modeling_longt5.py_docs.md)

### `shape`

Occurrences: 60

Context: ... be a multiple of `block_len`"""     pad_len = -x.shape[dim] % block_len     # Handle cases when an empty...

[View in documentation](modeling_longt5.py_docs.md)

### `shifted_input_ids`

Occurrences: 6

Context: ...ocs for more information."             )          shifted_input_ids = input_ids.new_zeros(input_ids.shape)         sh...

[View in documentation](modeling_longt5.py_docs.md)

### `shifting`

Occurrences: 1

Context: ...ds is None:             # get decoder inputs from shifting lm labels to the right             decoder_input_...

[View in documentation](modeling_longt5.py_docs.md)

### `side_attention_mask`

Occurrences: 2

Context: ... (batch_size, 1, seq_len, global_seq_len)         side_attention_mask = torch.eq(mask[..., None], global_segment_ids[:,...

[View in documentation](modeling_longt5.py_docs.md)

### `side_bias`

Occurrences: 4

Context: ...size, seq_len, global_seq_len, num_heads)         side_bias = self.global_relative_attention_bias(side_relati...

[View in documentation](modeling_longt5.py_docs.md)

### `side_key_states`

Occurrences: 5

Context: ...e, global_seq_len, n_heads, dim_per_head)         side_key_states = shape(self.k(global_inputs))         side_value...

[View in documentation](modeling_longt5.py_docs.md)

### `side_position_bias`

Occurrences: 6

Context: ..., num_heads, seq_len, global_seq_len)             side_position_bias = self.compute_side_bias(mask, global_segment_ids...

[View in documentation](modeling_longt5.py_docs.md)

### `side_relative_position`

Occurrences: 4

Context: ...ange(global_seq_len, device=block_ids.device)     side_relative_position = global_positions - block_ids[..., None]     ret...

[View in documentation](modeling_longt5.py_docs.md)

### `side_relative_position_bucket`

Occurrences: 2

Context: ...osition_ids(mask, self.global_block_size)         side_relative_position_bucket = self._relative_position_bucket(             sid...

[View in documentation](modeling_longt5.py_docs.md)

### `side_value_states`

Occurrences: 4

Context: ...key_states = shape(self.k(global_inputs))         side_value_states = shape(self.v(global_inputs))          # Split i...

[View in documentation](modeling_longt5.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...s)         >>> print(tokenizer.decode(outputs[0], skip_special_tokens=True))         abstractthe aim of this article is...

[View in documentation](modeling_longt5.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...5Config     base_model_prefix = "transformer"     supports_gradient_checkpointing = True     _no_split_modules = ["LongT5Block"]   ...

[View in documentation](modeling_longt5.py_docs.md)

### `target_device`

Occurrences: 4

Context: ..."Compute binned relative position bias"""         target_device = (             self.relative_attention_bias.weig...

[View in documentation](modeling_longt5.py_docs.md)

### `target_length`

Occurrences: 8

Context: ...1]         if using_compilable_cache:             target_length = past_key_values.get_max_cache_shape()         e...

[View in documentation](modeling_longt5.py_docs.md)

### `target_sequence_length`

Occurrences: 4

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, target_sequence_length)`, *optional*):             Indices of decoder in...

[View in documentation](modeling_longt5.py_docs.md)

### `tie_encoder_decoder`

Occurrences: 4

Context: ...r_config.use_cache = False         encoder_config.tie_encoder_decoder = False         self.encoder = LongT5Stack(encode...

[View in documentation](modeling_longt5.py_docs.md)

### `tie_word_embeddings`

Occurrences: 2

Context: ...if hasattr(module, "lm_head") and not self.config.tie_word_embeddings:                 init.normal_(module.lm_head.weig...

[View in documentation](modeling_longt5.py_docs.md)

### `torch`

Occurrences: 187

Context: ...h from typing import Any, Optional, Union  import torch from torch import nn from torch.nn import CrossEn...

[View in documentation](modeling_longt5.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ...al, Union  import torch from torch import nn from torch.nn import CrossEntropyLoss  from ... import initiali...

[View in documentation](modeling_longt5.py_docs.md)

### `torch.nn.attention.flex_attention`

Occurrences: 1

Context: ...fig   if is_torch_flex_attn_available():     from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_a...

[View in documentation](modeling_longt5.py_docs.md)

### `transformer_layers`

Occurrences: 3

Context: ...e60475d59f95ed6b5be3d/mesh_tensorflow/transformer/transformer_layers.py#L593          Translate relative position to a...

[View in documentation](modeling_longt5.py_docs.md)

### `transformers`

Occurrences: 19

Context: ...ck_ids.type(hidden_states.dtype))   # Copied from transformers.models.t5.modeling_t5.T5LayerNorm with T5->LongT5...

[View in documentation](modeling_longt5.py_docs.md)

### `transformers.models.gptj.modeling_gptj.GPTJModel._prepare_4d_causal_attention_mask_with_cache_position`

Occurrences: 1

Context: ... causal_mask      @staticmethod     # Copied from transformers.models.gptj.modeling_gptj.GPTJModel._prepare_4d_causal_attention_mask_with_cache_position     def _prepare_4d_causal_attention_mask_with_ca...

[View in documentation](modeling_longt5.py_docs.md)

### `transformers.models.gptj.modeling_gptj.GPTJModel._update_causal_mask`

Occurrences: 1

Context: ...ll_cross_attentions,         )      # Copied from transformers.models.gptj.modeling_gptj.GPTJModel._update_causal_mask     def _update_causal_mask(         self,       ...

[View in documentation](modeling_longt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5Attention`

Occurrences: 3

Context: ...tes)         return hidden_states   # Copied from transformers.models.t5.modeling_t5.T5Attention with T5->LongT5 class LongT5Attention(nn.Module):...

[View in documentation](modeling_longt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5Attention._relative_position_bucket`

Occurrences: 2

Context: ...ting = False      @staticmethod     # Copied from transformers.models.t5.modeling_t5.T5Attention._relative_position_bucket     def _relative_position_bucket(relative_positi...

[View in documentation](modeling_longt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5DenseActDense`

Occurrences: 1

Context: ...falling back to LongT5LayerNorm")   # Copied from transformers.models.t5.modeling_t5.T5DenseActDense with T5->LongT5 class LongT5DenseActDense(nn.Modu...

[View in documentation](modeling_longt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5LayerCrossAttention`

Occurrences: 1

Context: ...utput them         return outputs   # Copied from transformers.models.t5.modeling_t5.T5LayerCrossAttention with T5->LongT5 class LongT5LayerCrossAttention(n...

[View in documentation](modeling_longt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5LayerFF`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.t5.modeling_t5.T5LayerFF with T5->LongT5 class LongT5LayerFF(nn.Module):  ...

[View in documentation](modeling_longt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5LayerNorm`

Occurrences: 1

Context: ...ck_ids.type(hidden_states.dtype))   # Copied from transformers.models.t5.modeling_t5.T5LayerNorm with T5->LongT5 class LongT5LayerNorm(nn.Module):...

[View in documentation](modeling_longt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5LayerSelfAttention`

Occurrences: 1

Context: ..._weights,)         return outputs   # Copied from transformers.models.t5.modeling_t5.T5LayerSelfAttention with T5->LongT5 class LongT5LayerSelfAttention(nn...

[View in documentation](modeling_longt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5PreTrainedModel._shift_right`

Occurrences: 1

Context: ...** -0.5)                     )      # Copied from transformers.models.t5.modeling_t5.T5PreTrainedModel._shift_right with T5->LongT5     def _shift_right(self, input_...

[View in documentation](modeling_longt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5PreTrainedModel.dummy_inputs`

Occurrences: 1

Context: ...ocal/global attn      @property     # Copied from transformers.models.t5.modeling_t5.T5PreTrainedModel.dummy_inputs     def dummy_inputs(self):         input_ids = t...

[View in documentation](modeling_longt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5Stack.set_input_embeddings`

Occurrences: 1

Context: ...ssing         self.post_init()      # Copied from transformers.models.t5.modeling_t5.T5Stack.set_input_embeddings     def set_input_embeddings(self, new_embeddings...

[View in documentation](modeling_longt5.py_docs.md)

### `true_block_ends`

Occurrences: 2

Context: ...ck_ends = block_ends.to(block_ids.device)         true_block_ends = torch.logical_and(block_ends, block_ids >= 0)  ...

[View in documentation](modeling_longt5.py_docs.md)

### `type_as`

Occurrences: 3

Context: ...s = nn.functional.softmax(scores.float(), dim=-1).type_as(scores)         attn_weights = nn.functional.drop...

[View in documentation](modeling_longt5.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ch LongT5 model."""  import copy import math from typing import Any, Optional, Union  import torch from to...

[View in documentation](modeling_longt5.py_docs.md)

### `unshape`

Occurrences: 4

Context: ...lf.n_heads, self.key_value_proj_dim)          def unshape(states):             """reshape"""             re...

[View in documentation](modeling_longt5.py_docs.md)

### `use_cache`

Occurrences: 43

Context: ...y_values=None,         query_length=None,         use_cache=False,         output_attentions=False,         c...

[View in documentation](modeling_longt5.py_docs.md)

### `use_return_dict`

Occurrences: 4

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if input_ids is not None and inputs_embe...

[View in documentation](modeling_longt5.py_docs.md)

### `using_compilable_cache`

Occurrences: 3

Context: ...h() if past_key_values is not None else 0         using_compilable_cache = past_key_values.is_compileable if past_key_valu...

[View in documentation](modeling_longt5.py_docs.md)

### `value_states`

Occurrences: 25

Context: ... generated id, we can subsequently re-use all key/value_states from cache                 curr_past_key_values =...

[View in documentation](modeling_longt5.py_docs.md)

### `variance_epsilon`

Occurrences: 2

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modeling_longt5.py_docs.md)

### `vocab_size`

Occurrences: 7

Context: ...          self.embed_tokens = nn.Embedding(config.vocab_size, config.d_model)         self.is_decoder = config...

[View in documentation](modeling_longt5.py_docs.md)

### `warning_once`

Occurrences: 2

Context: ...x is None and self.is_decoder:             logger.warning_once(                 f"Instantiating a decoder {self....

[View in documentation](modeling_longt5.py_docs.md)

### `zeros_like`

Occurrences: 3

Context: ...ve_position = -torch.min(relative_position, torch.zeros_like(relative_position))         # now relative_positi...

[View in documentation](modeling_longt5.py_docs.md)

