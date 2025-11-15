# Keywords: modeling_evolla.py

**File**: `src/transformers/models/evolla/modeling_evolla.py`
**Keywords extracted**: 360

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modeling_evolla.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 3

Context: ...dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_evolla.py_docs.md)

### `AttributeError`

Occurrences: 1

Context: ...tr(self, "crossattention"):                 raise AttributeError(                     f"If `encoder_hidden_states`...

[View in documentation](modeling_evolla.py_docs.md)

### `BERT`

Occurrences: 3

Context: ...ag is False then it is handled in the same was as BERT/RoBERTa. If it is set to True, however,         #...

[View in documentation](modeling_evolla.py_docs.md)

### `BaseModelOutputWithCrossAttentions`

Occurrences: 2

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutputWithCrossAttentions,     BaseModelOutputWithPast,     BaseModelOutput...

[View in documentation](modeling_evolla.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 4

Context: ...ort (     BaseModelOutputWithCrossAttentions,     BaseModelOutputWithPast,     BaseModelOutputWithPoolingAndCrossAttentions...

[View in documentation](modeling_evolla.py_docs.md)

### `BaseModelOutputWithPoolingAndCrossAttentions`

Occurrences: 3

Context: ...CrossAttentions,     BaseModelOutputWithPast,     BaseModelOutputWithPoolingAndCrossAttentions,     CausalLMOutputWithPast,     ModelOutput, ) f...

[View in documentation](modeling_evolla.py_docs.md)

### `BertEmbeddings`

Occurrences: 1

Context: ...aSaProtEmbeddings(nn.Module):     """     Same as BertEmbeddings with a tiny tweak for positional embeddings index...

[View in documentation](modeling_evolla.py_docs.md)

### `Cache`

Occurrences: 4

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modeling_evolla.py_docs.md)

### `Callable`

Occurrences: 4

Context: ...License.  import math from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_evolla.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_evolla.py_docs.md)

### `EsmEmbeddings`

Occurrences: 1

Context: ...ask_token_id         # remove the position_ids in EsmEmbeddings         self.position_ids = None      def forward...

[View in documentation](modeling_evolla.py_docs.md)

### `EvollaAttention`

Occurrences: 3

Context: ..._key_value_heads * n_rep, slen, head_dim)   class EvollaAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_evolla.py_docs.md)

### `EvollaConfig`

Occurrences: 9

Context: ...ck_model_inputs from .configuration_evolla import EvollaConfig, SaProtConfig   def create_position_ids_from_inpu...

[View in documentation](modeling_evolla.py_docs.md)

### `EvollaDecoderLayer`

Occurrences: 4

Context: ...         return attn_output, attn_weights   class EvollaDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_evolla.py_docs.md)

### `EvollaFeedForward`

Occurrences: 3

Context: ...(1), -1)          return self.to_out(out)   class EvollaFeedForward(nn.Module):     def __init__(self, dim, mult=4): ...

[View in documentation](modeling_evolla.py_docs.md)

### `EvollaForProteinText2Text`

Occurrences: 4

Context: ...y_values,         )         return output   class EvollaForProteinText2Text(EvollaPreTrainedModel, GenerationMixin):     def ...

[View in documentation](modeling_evolla.py_docs.md)

### `EvollaMLP`

Occurrences: 2

Context: ....to(dtype=x.dtype), sin.to(dtype=x.dtype)   class EvollaMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_evolla.py_docs.md)

### `EvollaModel`

Occurrences: 3

Context: ...ormal_(module.latents, mean=0.0, std=std)   class EvollaModel(EvollaPreTrainedModel):     def __init__(self, co...

[View in documentation](modeling_evolla.py_docs.md)

### `EvollaPreTrainedModel`

Occurrences: 4

Context: ...     return hidden_states   @auto_docstring class EvollaPreTrainedModel(PreTrainedModel):     config: EvollaConfig     ba...

[View in documentation](modeling_evolla.py_docs.md)

### `EvollaProcessor`

Occurrences: 2

Context: ...   ```python         >>> from transformers import EvollaProcessor, EvollaForProteinText2Text         >>> model = Ev...

[View in documentation](modeling_evolla.py_docs.md)

### `EvollaProteinEncoder`

Occurrences: 2

Context: ...nal[tuple[torch.FloatTensor, ...]] = None   class EvollaProteinEncoder(nn.Module):     def __init__(self, config: Evolla...

[View in documentation](modeling_evolla.py_docs.md)

### `EvollaProteinEncoderModelOutput`

Occurrences: 2

Context: ...ormed_feature)   @dataclass @auto_docstring class EvollaProteinEncoderModelOutput(ModelOutput):     sequence_compressor_output: Opt...

[View in documentation](modeling_evolla.py_docs.md)

### `EvollaRMSNorm`

Occurrences: 6

Context: ...f.value_msa = None          self.attention_norm = EvollaRMSNorm(self.hidden_size)          self.dropout = nn.Drop...

[View in documentation](modeling_evolla.py_docs.md)

### `EvollaRotaryEmbedding`

Occurrences: 2

Context: ...ght.shape)}, eps={self.variance_epsilon}"   class EvollaRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_evolla.py_docs.md)

### `EvollaSaProtAttention`

Occurrences: 3

Context: ...input_tensor         return hidden_states   class EvollaSaProtAttention(nn.Module):     def __init__(self, config, layer_...

[View in documentation](modeling_evolla.py_docs.md)

### `EvollaSaProtEmbeddings`

Occurrences: 2

Context: ... incremental_indices.long() + padding_idx   class EvollaSaProtEmbeddings(nn.Module):     """     Same as BertEmbeddings wi...

[View in documentation](modeling_evolla.py_docs.md)

### `EvollaSaProtEncoder`

Occurrences: 2

Context: ...ntion_output)         return layer_output   class EvollaSaProtEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_evolla.py_docs.md)

### `EvollaSaProtIntermediate`

Occurrences: 2

Context: ...5 * (1.0 + torch.erf(x / math.sqrt(2.0)))   class EvollaSaProtIntermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_evolla.py_docs.md)

### `EvollaSaProtLayer`

Occurrences: 4

Context: ...input_tensor         return hidden_states   class EvollaSaProtLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_evolla.py_docs.md)

### `EvollaSaProtOutput`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class EvollaSaProtOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_evolla.py_docs.md)

### `EvollaSaProtPooler`

Occurrences: 1

Context: ...tentions(last_hidden_state=hidden_states)   class EvollaSaProtPooler(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_evolla.py_docs.md)

### `EvollaSaProtPreTrainedModel`

Occurrences: 2

Context: ...     return pooled_output   @auto_docstring class EvollaSaProtPreTrainedModel(PreTrainedModel):     config: SaProtConfig     _n...

[View in documentation](modeling_evolla.py_docs.md)

### `EvollaSaProtProteinEncoder`

Occurrences: 2

Context: ..._name="crossattention"),         ],     }   class EvollaSaProtProteinEncoder(EvollaSaProtPreTrainedModel):     def __init__(se...

[View in documentation](modeling_evolla.py_docs.md)

### `EvollaSaProtRotaryEmbedding`

Occurrences: 2

Context: ...rn (x * cos) + (rotate_half_esm(x) * sin)   class EvollaSaProtRotaryEmbedding(nn.Module):     """     Rotary position embedding...

[View in documentation](modeling_evolla.py_docs.md)

### `EvollaSaProtSelfAttention`

Occurrences: 4

Context: ...s()      return attn_output, attn_weights   class EvollaSaProtSelfAttention(nn.Module):     def __init__(self, config, positi...

[View in documentation](modeling_evolla.py_docs.md)

### `EvollaSaProtSelfOutput`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class EvollaSaProtSelfOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_evolla.py_docs.md)

### `EvollaSequenceAlignerCrossAttention`

Occurrences: 4

Context: ...otein_output.last_hidden_state,         )   class EvollaSequenceAlignerCrossAttention(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_evolla.py_docs.md)

### `EvollaSequenceCompressorAttention`

Occurrences: 2

Context: ...coder_outputs.cross_attentions,         )   class EvollaSequenceCompressorAttention(nn.Module):     def __init__(self, dim, dim_head=...

[View in documentation](modeling_evolla.py_docs.md)

### `EvollaSequenceCompressorResampler`

Occurrences: 6

Context: ...(self.activation(self.fc1(self.norm(x))))   class EvollaSequenceCompressorResampler(nn.Module):     def __init__(self, config: Evolla...

[View in documentation](modeling_evolla.py_docs.md)

### `FloatTensor`

Occurrences: 16

Context: ...ch.Tensor,         attention_mask: Optional[torch.FloatTensor] = None,         encoder_hidden_states: Optional[...

[View in documentation](modeling_evolla.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...integrations import use_kernel_forward_fr...

[View in documentation](modeling_evolla.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 3

Context: ...create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_evolla.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...tional Learning Lab (Fajie Yuan Lab) team and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_evolla.py_docs.md)

### `LayerNorm`

Occurrences: 12

Context: ...yer_norm_before:             self.layer_norm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)   ...

[View in documentation](modeling_evolla.py_docs.md)

### `LongTensor`

Occurrences: 15

Context: ...turn_tuple     def forward(self, input_ids: torch.LongTensor, attention_mask: torch.FloatTensor, **kwargs):   ...

[View in documentation](modeling_evolla.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...dCrossAttentions,     CausalLMOutputWithPast,     ModelOutput, ) from ...modeling_rope_utils import ROPE_INIT_F...

[View in documentation](modeling_evolla.py_docs.md)

### `ModuleList`

Occurrences: 4

Context: ...     self.config = config         self.layer = nn.ModuleList([EvollaSaProtLayer(config) for _ in range(config....

[View in documentation](modeling_evolla.py_docs.md)

### `Optional`

Occurrences: 55

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_evolla.py_docs.md)

### `OutputRecorder`

Occurrences: 3

Context: ...ng, can_return_tuple from ...utils.generic import OutputRecorder, check_model_inputs from .configuration_evolla im...

[View in documentation](modeling_evolla.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_evolla.py_docs.md)

### `PreTrainedModel`

Occurrences: 3

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_evolla.py_docs.md)

### `ROPE_INIT_FUNCTIONS`

Occurrences: 2

Context: ...ModelOutput, ) from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils impor...

[View in documentation](modeling_evolla.py_docs.md)

### `RoFormer`

Occurrences: 1

Context: ...Rotary position embeddings based on those in     [RoFormer](https://huggingface.co/docs/transformers/model_d...

[View in documentation](modeling_evolla.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ...    if not self.is_decoder:                 raise RuntimeError(f"{self} should be used as a decoder model if cro...

[View in documentation](modeling_evolla.py_docs.md)

### `SaProtConfig`

Occurrences: 3

Context: ...s from .configuration_evolla import EvollaConfig, SaProtConfig   def create_position_ids_from_input_ids(input_id...

[View in documentation](modeling_evolla.py_docs.md)

### `TransformersKwargs`

Occurrences: 7

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.g...

[View in documentation](modeling_evolla.py_docs.md)

### `Unpack`

Occurrences: 7

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_evolla.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...attr(config, "embedding_size"):             raise ValueError(                 f"The hidden size ({config.hidde...

[View in documentation](modeling_evolla.py_docs.md)

### `__init__`

Occurrences: 46

Context: ... positional embeddings indexing.     """      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_evolla.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...llaAttention,     }      @torch.no_grad()     def _init_weights(self, module):         std = self.config.initiali...

[View in documentation](modeling_evolla.py_docs.md)

### `_update_cos_sin_tables`

Occurrences: 2

Context: ...d = None         self._sin_cached = None      def _update_cos_sin_tables(self, x, seq_dimension=2):         seq_len = x.sh...

[View in documentation](modeling_evolla.py_docs.md)

### `aa_seq`

Occurrences: 1

Context: ...         >>> protein_information = {             "aa_seq": "your amino acid sequence",             "foldse...

[View in documentation](modeling_evolla.py_docs.md)

### `act_fn`

Occurrences: 2

Context: ...f.hidden_size, bias=config.mlp_bias)         self.act_fn = ACT2FN[config.hidden_act]      def forward(self...

[View in documentation](modeling_evolla.py_docs.md)

### `add_cross_attention`

Occurrences: 4

Context: ... self.is_decoder = config.is_decoder         self.add_cross_attention = config.add_cross_attention         if self.add_...

[View in documentation](modeling_evolla.py_docs.md)

### `aligner_attention_probs_dropout_prob`

Occurrences: 1

Context: ...ze          attention_probs_dropout_prob = config.aligner_attention_probs_dropout_prob         enable_bias = config.aligner_enable_bias ...

[View in documentation](modeling_evolla.py_docs.md)

### `aligner_enable_bias`

Occurrences: 1

Context: ...n_probs_dropout_prob         enable_bias = config.aligner_enable_bias         ffn_mult = config.aligner_ffn_mult       ...

[View in documentation](modeling_evolla.py_docs.md)

### `aligner_ffn_mult`

Occurrences: 1

Context: ...fig.aligner_enable_bias         ffn_mult = config.aligner_ffn_mult          self.query = nn.Linear(self.hidden_size,...

[View in documentation](modeling_evolla.py_docs.md)

### `aligner_num_add_layers`

Occurrences: 1

Context: ...idx + 1) % max(config.num_hidden_layers // config.aligner_num_add_layers, 1) == 0:             self.adapter = EvollaSequen...

[View in documentation](modeling_evolla.py_docs.md)

### `all_head_size`

Occurrences: 13

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_evolla.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ... :]     return torch.cat((-x2, x1), dim=-1)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modeling_evolla.py_docs.md)

### `apply_rotary_pos_emb_esm`

Occurrences: 3

Context: ...-1)     return torch.cat((-x2, x1), dim=-1)   def apply_rotary_pos_emb_esm(x, cos, sin):     cos = cos[:, :, : x.shape[-2], ...

[View in documentation](modeling_evolla.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ....num_attention_heads * self.head_dim, bias=config.attention_bias         )         self.k_proj = nn.Linear(       ...

[View in documentation](modeling_evolla.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...  self.scaling = self.head_dim**-0.5         self.attention_dropout = config.attention_dropout         self.is_causal...

[View in documentation](modeling_evolla.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ...idden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_evolla.py_docs.md)

### `attention_head_size`

Occurrences: 10

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_evolla.py_docs.md)

### `attention_interface`

Occurrences: 6

Context: ...otary_embeddings(query_layer, key_layer)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_evolla.py_docs.md)

### `attention_mask`

Occurrences: 56

Context: ...rd(         self,         input_ids=None,         attention_mask=None,         position_ids=None,         inputs_e...

[View in documentation](modeling_evolla.py_docs.md)

### `attention_norm`

Occurrences: 3

Context: ...e             self.value_msa = None          self.attention_norm = EvollaRMSNorm(self.hidden_size)          self.d...

[View in documentation](modeling_evolla.py_docs.md)

### `attention_output`

Occurrences: 7

Context: ...wargs: Unpack[TransformersKwargs],     ):         attention_output = self.attention(             hidden_states,     ...

[View in documentation](modeling_evolla.py_docs.md)

### `attention_output_ln`

Occurrences: 2

Context: ...ed_forward_chunk(self, attention_output):         attention_output_ln = self.LayerNorm(attention_output)         interm...

[View in documentation](modeling_evolla.py_docs.md)

### `attention_probs`

Occurrences: 3

Context: ...# [bs, numheads, querylength, keylength]          attention_probs = nn.Softmax(dim=-1)(attention_scores)          #...

[View in documentation](modeling_evolla.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 3

Context: ...elf.all_head_size)          self.dropout = config.attention_probs_dropout_prob          self.rotary_embeddings = None         se...

[View in documentation](modeling_evolla.py_docs.md)

### `attention_probs_dropped`

Occurrences: 1

Context: ...= nn.Softmax(dim=-1)(attention_scores)          # attention_probs_dropped = self.dropout(attention_probs)          context_...

[View in documentation](modeling_evolla.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ..._FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = rope_init_fn(self.config, device)          self...

[View in documentation](modeling_evolla.py_docs.md)

### `attention_scores`

Occurrences: 2

Context: ...pdim=True).detach()  # To stabilize score         attention_scores = attn_weights.masked_fill(             (1 - atte...

[View in documentation](modeling_evolla.py_docs.md)

### `attn_output`

Occurrences: 18

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_evolla.py_docs.md)

### `attn_weights`

Occurrences: 19

Context: ...y" and "key" to get the raw attention scores.     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_evolla.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.generic import Ou...

[View in documentation](modeling_evolla.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...el(PreTrainedModel):     config: EvollaConfig     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modeling_evolla.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...l.generate(**inputs)          >>> print(processor.batch_decode(outputs, skip_special_tokens=True))         ```""...

[View in documentation](modeling_evolla.py_docs.md)

### `batch_size`

Occurrences: 18

Context: ...ersKwargs],     ) -> tuple[torch.Tensor]:         batch_size, seq_length = hidden_states.shape[:-1]         hi...

[View in documentation](modeling_evolla.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modeling_evolla.py_docs.md)

### `cache_position`

Occurrences: 15

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_evolla.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modeling_evolla.py_docs.md)

### `can_return_tuple`

Occurrences: 4

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.generic import OutputRecorder, chec...

[View in documentation](modeling_evolla.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...ape[0], device=protein_input_ids.device)          causal_mask = create_causal_mask(             config=self.con...

[View in documentation](modeling_evolla.py_docs.md)

### `check_model_inputs`

Occurrences: 3

Context: ...uple from ...utils.generic import OutputRecorder, check_model_inputs from .configuration_evolla import EvollaConfig, S...

[View in documentation](modeling_evolla.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 2

Context: ... config):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_evolla.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... limitations under the License.  import math from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_evolla.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modeling_evolla.py_docs.md)

### `configuration_evolla`

Occurrences: 1

Context: ...c import OutputRecorder, check_model_inputs from .configuration_evolla import EvollaConfig, SaProtConfig   def create_po...

[View in documentation](modeling_evolla.py_docs.md)

### `context_layer`

Occurrences: 9

Context: ..._dropped = self.dropout(attention_probs)          context_layer = torch.matmul(attention_probs, value_layer)  # [...

[View in documentation](modeling_evolla.py_docs.md)

### `create_bidirectional_mask`

Occurrences: 2

Context: ...nel_forward_from_hub from ...masking_utils import create_bidirectional_mask, create_causal_mask from ...modeling_layers impor...

[View in documentation](modeling_evolla.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: .....masking_utils import create_bidirectional_mask, create_causal_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_evolla.py_docs.md)

### `create_position_ids_from_input_ids`

Occurrences: 2

Context: ...on_evolla import EvollaConfig, SaProtConfig   def create_position_ids_from_input_ids(input_ids, padding_idx):     """     Replace non-...

[View in documentation](modeling_evolla.py_docs.md)

### `create_position_ids_from_inputs_embeds`

Occurrences: 2

Context: ...        else:                 position_ids = self.create_position_ids_from_inputs_embeds(inputs_embeds)          if inputs_embeds is None:...

[View in documentation](modeling_evolla.py_docs.md)

### `cross_attention`

Occurrences: 2

Context: ..._ffw = nn.Parameter(torch.tensor([0.0]))      def cross_attention(         self,         query_states,         prot...

[View in documentation](modeling_evolla.py_docs.md)

### `cross_attentions`

Occurrences: 3

Context: ...tion, index=1, layer_name="attention")],         "cross_attentions": [             OutputRecorder(EvollaSaProtSelfAt...

[View in documentation](modeling_evolla.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...ntion = encoder_hidden_states is not None         current_states = encoder_hidden_states if is_cross_attention els...

[View in documentation](modeling_evolla.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_evolla.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_evolla.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...n_states, position_ids=position_ids)          for decoder_layer in self.layers:             hidden_states = decod...

[View in documentation](modeling_evolla.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_evolla.py_docs.md)

### `dim_head`

Occurrences: 6

Context: ...Attention(nn.Module):     def __init__(self, dim, dim_head=64, heads=8):         super().__init__()         ...

[View in documentation](modeling_evolla.py_docs.md)

### `down_proj`

Occurrences: 4

Context: ...rmediate_size, bias=config.mlp_bias)         self.down_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modeling_evolla.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: .....modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_evolla.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...f._sin_cached).to(dtype=k.dtype),         )   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_evolla.py_docs.md)

### `emb_layer_norm_after`

Occurrences: 3

Context: ...in range(config.num_hidden_layers)])         self.emb_layer_norm_after = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_evolla.py_docs.md)

### `emb_layer_norm_before`

Occurrences: 1

Context: ...dding_idx=config.pad_token_id)          if config.emb_layer_norm_before:             self.layer_norm = nn.LayerNorm(confi...

[View in documentation](modeling_evolla.py_docs.md)

### `embed_tokens`

Occurrences: 4

Context: ... self.vocab_size = config.vocab_size         self.embed_tokens = nn.Embedding(self.vocab_size, config.hidden_siz...

[View in documentation](modeling_evolla.py_docs.md)

### `embedding_scale`

Occurrences: 1

Context: ...!) in future then we need to support an         # embedding_scale factor here.         embeddings = inputs_embeds  ...

[View in documentation](modeling_evolla.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_evolla.py_docs.md)

### `enable_bias`

Occurrences: 2

Context: ...nfig.aligner_attention_probs_dropout_prob         enable_bias = config.aligner_enable_bias         ffn_mult = c...

[View in documentation](modeling_evolla.py_docs.md)

### `encoder_attention_mask`

Occurrences: 11

Context: ...ates: Optional[torch.FloatTensor] = None,         encoder_attention_mask: Optional[torch.FloatTensor] = None,         **kw...

[View in documentation](modeling_evolla.py_docs.md)

### `encoder_hidden_states`

Occurrences: 14

Context: ...mask: Optional[torch.FloatTensor] = None,         encoder_hidden_states: Optional[torch.FloatTensor] = None,         enco...

[View in documentation](modeling_evolla.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ...attention_mask=attention_mask,         )          encoder_outputs = self.encoder(inputs_embeds, attention_mask=atte...

[View in documentation](modeling_evolla.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...f.weight * hidden_states.to(input_dtype)      def extra_repr(self):         return f"{tuple(self.weight.shape)...

[View in documentation](modeling_evolla.py_docs.md)

### `fairseq`

Occurrences: 1

Context: ...ng symbols     are ignored. This is modified from fairseq's `utils.make_positions`.      Args:         x: t...

[View in documentation](modeling_evolla.py_docs.md)

### `feed_forward_chunk`

Occurrences: 2

Context: ...wargs,             )          layer_output = self.feed_forward_chunk(attention_output)         return layer_output    ...

[View in documentation](modeling_evolla.py_docs.md)

### `ffn_mult`

Occurrences: 2

Context: ... enable_bias = config.aligner_enable_bias         ffn_mult = config.aligner_ffn_mult          self.query = n...

[View in documentation](modeling_evolla.py_docs.md)

### `first_token_tensor`

Occurrences: 2

Context: ...rresponding         # to the first token.         first_token_tensor = hidden_states[:, 0]         pooled_output = sel...

[View in documentation](modeling_evolla.py_docs.md)

### `forward`

Occurrences: 23

Context: ...eddings         self.position_ids = None      def forward(         self,         input_ids=None,         at...

[View in documentation](modeling_evolla.py_docs.md)

### `from`

Occurrences: 29

Context: ...#           This file was automatically generated from src/transformers/models/evolla/modular_evolla.py....

[View in documentation](modeling_evolla.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...ext         >>> model = EvollaForProteinText2Text.from_pretrained("westlake/Evolla-10B-hf")         >>> processor =...

[View in documentation](modeling_evolla.py_docs.md)

### `gate_attention`

Occurrences: 3

Context: ...dForward(self.hidden_size, ffn_mult)         self.gate_attention = nn.Parameter(torch.tensor([0.0]))         self....

[View in documentation](modeling_evolla.py_docs.md)

### `gate_ffw`

Occurrences: 3

Context: ... = nn.Parameter(torch.tensor([0.0]))         self.gate_ffw = nn.Parameter(torch.tensor([0.0]))      def cros...

[View in documentation](modeling_evolla.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...iate_size = config.intermediate_size         self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_evolla.py_docs.md)

### `gelu`

Occurrences: 4

Context: ..., hidden_states)         return attn_output   def gelu(x):     """     This is the gelu implementation f...

[View in documentation](modeling_evolla.py_docs.md)

### `get_input_embeddings`

Occurrences: 4

Context: ...lf.encoder = EvollaSaProtEncoder(config)      def get_input_embeddings(self):         return self.embeddings.word_embedd...

[View in documentation](modeling_evolla.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_evolla.py_docs.md)

### `gradient_checkpointing`

Occurrences: 3

Context: ...den_size, eps=config.layer_norm_eps)         self.gradient_checkpointing = False      @can_return_tuple     def forward(  ...

[View in documentation](modeling_evolla.py_docs.md)

### `head_dim`

Occurrences: 18

Context: ...erived from) scales attention logits down by sqrt(head_dim).         # EVOLLA_SA_PROT scales the query down ...

[View in documentation](modeling_evolla.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...fig.mlp_bias)         self.act_fn = ACT2FN[config.hidden_act]      def forward(self, x):         down_proj = s...

[View in documentation](modeling_evolla.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 3

Context: ...m = None         self.dropout = nn.Dropout(config.hidden_dropout_prob)         # position_ids (1, len position emb) is ...

[View in documentation](modeling_evolla.py_docs.md)

### `hidden_shape`

Occurrences: 8

Context: ...ze, seq_length = hidden_states.shape[:-1]         hidden_shape = (batch_size, seq_length, -1, self.attention_hea...

[View in documentation](modeling_evolla.py_docs.md)

### `hidden_size`

Occurrences: 50

Context: ...beddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)          if con...

[View in documentation](modeling_evolla.py_docs.md)

### `hidden_states`

Occurrences: 107

Context: ...attention      def forward(         self,         hidden_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modeling_evolla.py_docs.md)

### `hidden_states_ln`

Occurrences: 2

Context: ...wargs: Unpack[TransformersKwargs],     ):         hidden_states_ln = self.LayerNorm(hidden_states)         attn_outp...

[View in documentation](modeling_evolla.py_docs.md)

### `incremental_indices`

Occurrences: 2

Context: ...A.     mask = input_ids.ne(padding_idx).int()     incremental_indices = torch.cumsum(mask, dim=1).type_as(mask) * mask ...

[View in documentation](modeling_evolla.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_evolla.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ..._weights(self, module):         std = self.config.initializer_range         super()._init_weights(module)         if ...

[View in documentation](modeling_evolla.py_docs.md)

### `inner_dim`

Occurrences: 7

Context: ...dim_head**-0.5         self.heads = heads         inner_dim = dim_head * heads          self.norm_media = nn....

[View in documentation](modeling_evolla.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...ps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modeling_evolla.py_docs.md)

### `input_embeds`

Occurrences: 2

Context: ...mask(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modeling_evolla.py_docs.md)

### `input_ids`

Occurrences: 26

Context: ...otConfig   def create_position_ids_from_input_ids(input_ids, padding_idx):     """     Replace non-padding sy...

[View in documentation](modeling_evolla.py_docs.md)

### `input_key`

Occurrences: 1

Context: ...    # Apply linear transformation to input_query, input_key, and input_value         query_layer = self.query...

[View in documentation](modeling_evolla.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...        self.mlp = EvollaMLP(config)         self.input_layernorm = EvollaRMSNorm(config.hidden_size, eps=config.rm...

[View in documentation](modeling_evolla.py_docs.md)

### `input_query`

Occurrences: 2

Context: ...variable         # Apply linear transformation to input_query, input_key, and input_value         query_layer =...

[View in documentation](modeling_evolla.py_docs.md)

### `input_shape`

Occurrences: 8

Context: ...        Returns: torch.Tensor         """         input_shape = inputs_embeds.size()[:-1]         sequence_leng...

[View in documentation](modeling_evolla.py_docs.md)

### `input_tensor`

Occurrences: 4

Context: ...opout_prob)      def forward(self, hidden_states, input_tensor):         hidden_states = self.dense(hidden_state...

[View in documentation](modeling_evolla.py_docs.md)

### `input_value`

Occurrences: 1

Context: ...ear transformation to input_query, input_key, and input_value         query_layer = self.query(query_layer)  # ...

[View in documentation](modeling_evolla.py_docs.md)

### `inputs_embeds`

Occurrences: 24

Context: ...ion_mask=None,         position_ids=None,         inputs_embeds=None,     ):         if position_ids is None:    ...

[View in documentation](modeling_evolla.py_docs.md)

### `intermediate_output`

Occurrences: 2

Context: ...put_ln = self.LayerNorm(attention_output)         intermediate_output = self.intermediate(attention_output_ln)         ...

[View in documentation](modeling_evolla.py_docs.md)

### `intermediate_size`

Occurrences: 7

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)      def forward(self, hidden_states: torch.Tens...

[View in documentation](modeling_evolla.py_docs.md)

### `inv_freq`

Occurrences: 14

Context: ... depend on their relative positions.     """      inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_evolla.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modeling_evolla.py_docs.md)

### `is_causal`

Occurrences: 2

Context: ...layer_idx         self.scaling = 1.0         self.is_causal = self.is_decoder and not is_cross_attention     ...

[View in documentation](modeling_evolla.py_docs.md)

### `is_cross_attention`

Occurrences: 9

Context: ...ig, position_embedding_type=None, layer_idx=None, is_cross_attention=False):         super().__init__()         self.c...

[View in documentation](modeling_evolla.py_docs.md)

### `is_decoder`

Occurrences: 7

Context: ...dding(dim=self.attention_head_size)          self.is_decoder = config.is_decoder         self.layer_idx = laye...

[View in documentation](modeling_evolla.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return q...

[View in documentation](modeling_evolla.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.k_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_evolla.py_docs.md)

### `key_layer`

Occurrences: 13

Context: ...if is_cross_attention else attention_mask         key_layer = self.key(current_states).view(hidden_shape).tra...

[View in documentation](modeling_evolla.py_docs.md)

### `key_layer_msa`

Occurrences: 3

Context: ...msa_key_value_states.to(query_states)             key_layer_msa = self.key_msa(msa_key_value_states)  # [bs, keyl...

[View in documentation](modeling_evolla.py_docs.md)

### `key_layer_protein`

Occurrences: 3

Context: ...ein_key_value_states.to(query_states)             key_layer_protein = self.key_protein(protein_key_value_states)  # [...

[View in documentation](modeling_evolla.py_docs.md)

### `key_layer_structure`

Occurrences: 3

Context: ...ure_key_value_states.to(query_states)             key_layer_structure = self.key_structure(structure_key_value_states) ...

[View in documentation](modeling_evolla.py_docs.md)

### `key_msa`

Occurrences: 4

Context: ... if msa_encoder_dim is not None:             self.key_msa = nn.Linear(msa_encoder_dim, self.all_head_size) ...

[View in documentation](modeling_evolla.py_docs.md)

### `key_protein`

Occurrences: 4

Context: ...protein_encoder_dim is not None:             self.key_protein = nn.Linear(protein_encoder_dim, self.all_head_si...

[View in documentation](modeling_evolla.py_docs.md)

### `key_states`

Occurrences: 6

Context: ...tates).view(hidden_shape).transpose(1, 2)         key_states = self.k_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modeling_evolla.py_docs.md)

### `key_structure`

Occurrences: 4

Context: ...ructure_encoder_dim is not None:             self.key_structure = nn.Linear(structure_encoder_dim, self.all_head_...

[View in documentation](modeling_evolla.py_docs.md)

### `key_value_states`

Occurrences: 2

Context: ...):         """         query_states: text         key_value_states: protein         query_states: [bs, query_seq_len...

[View in documentation](modeling_evolla.py_docs.md)

### `kv_attn_mask`

Occurrences: 8

Context: ...     query_attn_mask: [bs, query_seq_len]         kv_attn_mask: [bs, kv_seq_len]         """          # Concaten...

[View in documentation](modeling_evolla.py_docs.md)

### `kv_input`

Occurrences: 2

Context: ...elf.heads          q = self.to_q(latents)         kv_input = torch.cat((x, latents), dim=-2)         k, v = ...

[View in documentation](modeling_evolla.py_docs.md)

### `kv_seq_len`

Occurrences: 2

Context: ...uery_seq_len, dim]         key_value_states: [bs, kv_seq_len, dim]         query_attn_mask: [bs, query_seq_len...

[View in documentation](modeling_evolla.py_docs.md)

### `last_hidden_state`

Occurrences: 8

Context: ...        return BaseModelOutputWithCrossAttentions(last_hidden_state=hidden_states)   class EvollaSaProtPooler(nn.Modu...

[View in documentation](modeling_evolla.py_docs.md)

### `latent_mask`

Occurrences: 2

Context: ... _ = mask.shape  # bs, max_protein_length         latent_mask = torch.ones(bs, self.num_latents).to(mask.device...

[View in documentation](modeling_evolla.py_docs.md)

### `layer_idx`

Occurrences: 17

Context: ...nit__(self, config, position_embedding_type=None, layer_idx=None, is_cross_attention=False):         super()....

[View in documentation](modeling_evolla.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...Unpack[TransformersKwargs],     ):         for i, layer_module in enumerate(self.layer):             hidden_stat...

[View in documentation](modeling_evolla.py_docs.md)

### `layer_name`

Occurrences: 2

Context: ...utputRecorder(EvollaSaProtSelfAttention, index=1, layer_name="attention")],         "cross_attentions": [     ...

[View in documentation](modeling_evolla.py_docs.md)

### `layer_norm`

Occurrences: 4

Context: ...if config.emb_layer_norm_before:             self.layer_norm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_evolla.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         else:             self.layer_norm = None...

[View in documentation](modeling_evolla.py_docs.md)

### `layer_output`

Occurrences: 4

Context: ...                 **kwargs,             )          layer_output = self.feed_forward_chunk(attention_output)      ...

[View in documentation](modeling_evolla.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ... self.vocab_size = config.vocab_size         self.lm_head = nn.Linear(config.hidden_size, self.vocab_size, ...

[View in documentation](modeling_evolla.py_docs.md)

### `lm_outputs`

Occurrences: 2

Context: ...s, vocab_size=self.vocab_size, **kwargs)          lm_outputs = CausalLMOutputWithPast(             loss=loss, ...

[View in documentation](modeling_evolla.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...        use_cache: Optional[bool] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modeling_evolla.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.voc...

[View in documentation](modeling_evolla.py_docs.md)

### `make_positions`

Occurrences: 1

Context: ...e ignored. This is modified from fairseq's `utils.make_positions`.      Args:         x: torch.Tensor x:      Retu...

[View in documentation](modeling_evolla.py_docs.md)

### `mask_exp`

Occurrences: 2

Context: ...ate a tensor of ones with shape (nh, skd)         mask_exp = mask[:, None, None, :]         ones_exp = ones[...

[View in documentation](modeling_evolla.py_docs.md)

### `mask_ratio_observed`

Occurrences: 2

Context: ...k is not None else input_ids.shape[1]             mask_ratio_observed = (input_ids == self.mask_token_id).sum(-1).float...

[View in documentation](modeling_evolla.py_docs.md)

### `mask_ratio_train`

Occurrences: 2

Context: ...lf.mask_token_id).unsqueeze(-1), 0.0)             mask_ratio_train = 0.15 * 0.8  # Hardcoded as the ratio used in al...

[View in documentation](modeling_evolla.py_docs.md)

### `mask_token_id`

Occurrences: 4

Context: ...token_dropout = config.token_dropout         self.mask_token_id = config.mask_token_id         # remove the posit...

[View in documentation](modeling_evolla.py_docs.md)

### `masked_fill`

Occurrences: 3

Context: ... is not None:             embeddings = embeddings.masked_fill((input_ids == self.mask_token_id).unsqueeze(-1), ...

[View in documentation](modeling_evolla.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...ations import use_kernel_forward_from_hub from ...masking_utils import create_bidirectional_mask, create_causal_m...

[View in documentation](modeling_evolla.py_docs.md)

### `math`

Occurrences: 2

Context: ...ions and # limitations under the License.  import math from collections.abc import Callable from datacla...

[View in documentation](modeling_evolla.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...(             "position_ids", torch.arange(config.max_position_embeddings).expand((1, -1)), persistent=False         )     ...

[View in documentation](modeling_evolla.py_docs.md)

### `max_protein_length`

Occurrences: 3

Context: ...         2, dim=-1         )  # each: batch_size, max_protein_length+num_latents, dim_head*num_heads          q = q.vi...

[View in documentation](modeling_evolla.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...ce=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_evolla.py_docs.md)

### `messages_list`

Occurrences: 1

Context: ...nputs = processor(proteins=[protein_information], messages_list=[message], return_tensors="pt", padding="longest"...

[View in documentation](modeling_evolla.py_docs.md)

### `mlp_bias`

Occurrences: 3

Context: ....hidden_size, self.intermediate_size, bias=config.mlp_bias)         self.up_proj = nn.Linear(self.hidden_siz...

[View in documentation](modeling_evolla.py_docs.md)

### `model_doc`

Occurrences: 1

Context: ...oFormer](https://huggingface.co/docs/transformers/model_doc/roformer). Query and keys are transformed by rota...

[View in documentation](modeling_evolla.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...te_bidirectional_mask, create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_evolla.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutputWithCrossAttentions, ...

[View in documentation](modeling_evolla.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...ausalLMOutputWithPast,     ModelOutput, ) from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update f...

[View in documentation](modeling_evolla.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_evolla.py_docs.md)

### `modular_evolla`

Occurrences: 2

Context: ...lly generated from src/transformers/models/evolla/modular_evolla.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_evolla.py_docs.md)

### `msa_batch_mask`

Occurrences: 9

Context: ...=None,         structure_batch_mask=None,         msa_batch_mask=None,         past_key_values=None,     ):       ...

[View in documentation](modeling_evolla.py_docs.md)

### `msa_encoder_dim`

Occurrences: 4

Context: ...ucture_encoder_dim: Optional[int] = None,         msa_encoder_dim: Optional[int] = None,     ):         super().__i...

[View in documentation](modeling_evolla.py_docs.md)

### `msa_feat_dim`

Occurrences: 1

Context: ... Should be of shape `(batch_size, msa_seq_length, msa_feat_dim)` and type `torch.FloatTensor`. Dummy input for n...

[View in documentation](modeling_evolla.py_docs.md)

### `msa_feats`

Occurrences: 4

Context: ...eats: Optional[torch.FloatTensor] = None,         msa_feats: Optional[torch.FloatTensor] = None,         stru...

[View in documentation](modeling_evolla.py_docs.md)

### `msa_key_value_states`

Occurrences: 6

Context: ...ates,         structure_key_value_states,         msa_key_value_states,         query_attn_mask,         protein_kv_attn...

[View in documentation](modeling_evolla.py_docs.md)

### `msa_kv_attn_mask`

Occurrences: 9

Context: ...ttn_mask,         structure_kv_attn_mask,         msa_kv_attn_mask,     ):         """         query_states: text   ...

[View in documentation](modeling_evolla.py_docs.md)

### `msa_kv_seq_len`

Occurrences: 3

Context: ...    if msa_kv_states is not None:             bs, msa_kv_seq_len, dim = msa_kv_states.shape             if msa_kv_...

[View in documentation](modeling_evolla.py_docs.md)

### `msa_kv_states`

Occurrences: 10

Context: ...n_kv_states,         structure_kv_states,         msa_kv_states,         query_attn_mask,         protein_kv_attn...

[View in documentation](modeling_evolla.py_docs.md)

### `msa_seq_length`

Occurrences: 1

Context: ...-based features. Should be of shape `(batch_size, msa_seq_length, msa_feat_dim)` and type `torch.FloatTensor`. Dum...

[View in documentation](modeling_evolla.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...mbed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_evolla.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...xt_layer.permute(0, 2, 1, 3).contiguous()         new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_evolla.py_docs.md)

### `new_key_layer_shape`

Occurrences: 2

Context: ...w_query_layer_shape).permute(0, 2, 1, 3)          new_key_layer_shape = key_layer.size()[:-1] + (             self.num_...

[View in documentation](modeling_evolla.py_docs.md)

### `new_query_layer_shape`

Occurrences: 2

Context: ...ue_layer = torch.cat(value_layer, dim=1)          new_query_layer_shape = query_layer.size()[:-1] + (             self.nu...

[View in documentation](modeling_evolla.py_docs.md)

### `new_value_layer_shape`

Occurrences: 2

Context: ...new_key_layer_shape).permute(0, 2, 1, 3)          new_value_layer_shape = value_layer.size()[:-1] + (             self.nu...

[View in documentation](modeling_evolla.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...    return inv_freq, attention_factor      @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modeling_evolla.py_docs.md)

### `norm_latents`

Occurrences: 2

Context: ... self.norm_media = nn.LayerNorm(dim)         self.norm_latents = nn.LayerNorm(dim)          self.to_q = nn.Linea...

[View in documentation](modeling_evolla.py_docs.md)

### `norm_media`

Occurrences: 2

Context: ...       inner_dim = dim_head * heads          self.norm_media = nn.LayerNorm(dim)         self.norm_latents = n...

[View in documentation](modeling_evolla.py_docs.md)

### `num_attention_heads`

Occurrences: 20

Context: ... = config          if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_evolla.py_docs.md)

### `num_heads`

Occurrences: 2

Context: ...ch_size, max_protein_length+num_latents, dim_head*num_heads          q = q.view(q.size(0), q.size(1), h, -1)....

[View in documentation](modeling_evolla.py_docs.md)

### `num_hidden_layers`

Occurrences: 3

Context: ...([EvollaSaProtLayer(config) for _ in range(config.num_hidden_layers)])         self.emb_layer_norm_after = nn.LayerNo...

[View in documentation](modeling_evolla.py_docs.md)

### `num_key_value_groups`

Occurrences: 1

Context: ..._size // config.num_attention_heads)         self.num_key_value_groups = config.num_attention_heads // config.num_key_va...

[View in documentation](modeling_evolla.py_docs.md)

### `num_key_value_heads`

Occurrences: 7

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_evolla.py_docs.md)

### `num_latents`

Occurrences: 6

Context: ...        )  # each: batch_size, max_protein_length+num_latents, dim_head*num_heads          q = q.view(q.size(0)...

[View in documentation](modeling_evolla.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.o_proj = nn.Linear(             config.num_attention_hea...

[View in documentation](modeling_evolla.py_docs.md)

### `ones_exp`

Occurrences: 2

Context: ...        mask_exp = mask[:, None, None, :]         ones_exp = ones[None, :, :, None]         mask = mask_exp ...

[View in documentation](modeling_evolla.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      @staticmethod     def compute_def...

[View in documentation](modeling_evolla.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_evolla.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...opout(attention_probs_dropout_prob)          self.out_proj = nn.Linear(self.hidden_size, self.hidden_size, b...

[View in documentation](modeling_evolla.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...ocab_size, config.hidden_size, padding_idx=config.pad_token_id)          if config.emb_layer_norm_before:       ...

[View in documentation](modeling_evolla.py_docs.md)

### `padding_idx`

Occurrences: 13

Context: ...def create_position_ids_from_input_ids(input_ids, padding_idx):     """     Replace non-padding symbols with th...

[View in documentation](modeling_evolla.py_docs.md)

### `past_key_values`

Occurrences: 21

Context: ...h_mask=None,         msa_batch_mask=None,         past_key_values=None,     ):         if protein_kv_states is not ...

[View in documentation](modeling_evolla.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_evolla.py_docs.md)

### `pooled_output`

Occurrences: 4

Context: ... first_token_tensor = hidden_states[:, 0]         pooled_output = self.dense(first_token_tensor)         pooled_o...

[View in documentation](modeling_evolla.py_docs.md)

### `position_embedding_type`

Occurrences: 10

Context: ... memory and exported when serialized         self.position_embedding_type = getattr(config, "position_embedding_type", "abs...

[View in documentation](modeling_evolla.py_docs.md)

### `position_embeddings`

Occurrences: 12

Context: ...on_embedding_type == "absolute":             self.position_embeddings = nn.Embedding(                 config.max_positi...

[View in documentation](modeling_evolla.py_docs.md)

### `position_ids`

Occurrences: 32

Context: ... nn.Dropout(config.hidden_dropout_prob)         # position_ids (1, len position emb) is contiguous in memory and...

[View in documentation](modeling_evolla.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modeling_evolla.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = EvollaRMSNorm(config.hidden_size, eps=config.rm...

[View in documentation](modeling_evolla.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...EvollaRotaryEmbedding(config=config)         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_evolla.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_evolla.py_docs.md)

### `protein_attention_mask`

Occurrences: 8

Context: ...t_ids: Optional[torch.LongTensor] = None,         protein_attention_mask: Optional[torch.Tensor] = None,         structure...

[View in documentation](modeling_evolla.py_docs.md)

### `protein_batch_mask`

Occurrences: 12

Context: ...mask=None,         msa_kv_attn_mask=None,         protein_batch_mask=None,         structure_batch_mask=None,         ...

[View in documentation](modeling_evolla.py_docs.md)

### `protein_embeds`

Occurrences: 2

Context: ...input_ids, attention_mask=attention_mask)         protein_embeds = protein_output.last_hidden_state         sequen...

[View in documentation](modeling_evolla.py_docs.md)

### `protein_encoder`

Occurrences: 2

Context: ...onfig.hidden_size, self.padding_idx)         self.protein_encoder = EvollaProteinEncoder(config=config)         sel...

[View in documentation](modeling_evolla.py_docs.md)

### `protein_encoder_config`

Occurrences: 2

Context: ...er().__init__()         protein_repr_dim = config.protein_encoder_config.hidden_size         self.num_latents = config.res...

[View in documentation](modeling_evolla.py_docs.md)

### `protein_encoder_dim`

Occurrences: 5

Context: ...f __init__(         self,         config,         protein_encoder_dim: Optional[int] = None,         structure_encoder_...

[View in documentation](modeling_evolla.py_docs.md)

### `protein_feats`

Occurrences: 3

Context: ...sition_ids = cache_position.unsqueeze(0)          protein_feats = None         protein_batch_mask = None         ...

[View in documentation](modeling_evolla.py_docs.md)

### `protein_information`

Occurrences: 2

Context: ...pretrained("westlake/Evolla-10B-hf")          >>> protein_information = {             "aa_seq": "your amino acid sequen...

[View in documentation](modeling_evolla.py_docs.md)

### `protein_input_ids`

Occurrences: 10

Context: ...ition: Optional[torch.LongTensor] = None,         protein_input_ids: Optional[torch.LongTensor] = None,         prote...

[View in documentation](modeling_evolla.py_docs.md)

### `protein_key_value_states`

Occurrences: 6

Context: ...tion(         self,         query_states,         protein_key_value_states,         structure_key_value_states,         msa_...

[View in documentation](modeling_evolla.py_docs.md)

### `protein_kv_attn_mask`

Occurrences: 9

Context: ...ey_value_states,         query_attn_mask,         protein_kv_attn_mask,         structure_kv_attn_mask,         msa_kv_a...

[View in documentation](modeling_evolla.py_docs.md)

### `protein_kv_seq_len`

Occurrences: 3

Context: ...if protein_kv_states is not None:             bs, protein_kv_seq_len, dim = protein_kv_states.shape             if pro...

[View in documentation](modeling_evolla.py_docs.md)

### `protein_kv_states`

Occurrences: 10

Context: ...ward(         self,         query_states,         protein_kv_states,         structure_kv_states,         msa_kv_stat...

[View in documentation](modeling_evolla.py_docs.md)

### `protein_output`

Occurrences: 3

Context: ...ntion_mask: torch.FloatTensor, **kwargs):         protein_output = self.model(input_ids=input_ids, attention_mask=...

[View in documentation](modeling_evolla.py_docs.md)

### `protein_outputs`

Occurrences: 2

Context: ...d protein_attention_mask is not None:             protein_outputs = self.protein_encoder(                 input_ids...

[View in documentation](modeling_evolla.py_docs.md)

### `protein_projector`

Occurrences: 2

Context: ...m = nn.LayerNorm(config.hidden_size)         self.protein_projector = nn.Linear(protein_repr_dim, config.hidden_size)...

[View in documentation](modeling_evolla.py_docs.md)

### `protein_repr_dim`

Occurrences: 5

Context: ...EvollaConfig):         super().__init__()         protein_repr_dim = config.protein_encoder_config.hidden_size      ...

[View in documentation](modeling_evolla.py_docs.md)

### `protein_seq_length`

Occurrences: 4

Context: ...re-aware tokens. Should be of shape `(batch_size, protein_seq_length)` and type `torch.LongTensor`.         protein_at...

[View in documentation](modeling_evolla.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...e_dim)     sin = sin.unsqueeze(unsqueeze_dim)     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_evolla.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...opout         self.is_causal = True          self.q_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_evolla.py_docs.md)

### `query_attn_mask`

Occurrences: 12

Context: ...lue_states,         msa_key_value_states,         query_attn_mask,         protein_kv_attn_mask,         structure_...

[View in documentation](modeling_evolla.py_docs.md)

### `query_layer`

Occurrences: 15

Context: ...eq_length, -1, self.attention_head_size)          query_layer = self.query(hidden_states).view(hidden_shape).tr...

[View in documentation](modeling_evolla.py_docs.md)

### `query_seq_len`

Occurrences: 3

Context: ..._value_states: protein         query_states: [bs, query_seq_len, dim]         key_value_states: [bs, kv_seq_len, ...

[View in documentation](modeling_evolla.py_docs.md)

### `query_states`

Occurrences: 18

Context: ...)      def cross_attention(         self,         query_states,         protein_key_value_states,         struct...

[View in documentation](modeling_evolla.py_docs.md)

### `register_buffer`

Occurrences: 5

Context: ...osition_embedding_type", "absolute")         self.register_buffer(             "position_ids", torch.arange(config....

[View in documentation](modeling_evolla.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_evolla.py_docs.md)

### `repeat_kv`

Occurrences: 1

Context: ..._half(k) * sin)     return q_embed, k_embed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](modeling_evolla.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ...(torch.randn(self.num_latents, protein_repr_dim), requires_grad=True)         self.layers = nn.ModuleList([])    ...

[View in documentation](modeling_evolla.py_docs.md)

### `resampler_depth`

Occurrences: 1

Context: ...= nn.ModuleList([])         for _ in range(config.resampler_depth):             self.layers.append(                ...

[View in documentation](modeling_evolla.py_docs.md)

### `resampler_dim_head`

Occurrences: 1

Context: ...            dim=protein_repr_dim, dim_head=config.resampler_dim_head, heads=config.resampler_heads                    ...

[View in documentation](modeling_evolla.py_docs.md)

### `resampler_ff_mult`

Occurrences: 1

Context: ...ollaFeedForward(dim=protein_repr_dim, mult=config.resampler_ff_mult),                     ]                 )        ...

[View in documentation](modeling_evolla.py_docs.md)

### `resampler_heads`

Occurrences: 1

Context: ... dim_head=config.resampler_dim_head, heads=config.resampler_heads                         ),                       ...

[View in documentation](modeling_evolla.py_docs.md)

### `resampler_num_latents`

Occurrences: 1

Context: ...fig.hidden_size         self.num_latents = config.resampler_num_latents         self.latents = nn.Parameter(torch.randn(s...

[View in documentation](modeling_evolla.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...s=[protein_information], messages_list=[message], return_tensors="pt", padding="longest")         >>> outputs = mo...

[View in documentation](modeling_evolla.py_docs.md)

### `rms_norm_eps`

Occurrences: 3

Context: ...rm = EvollaRMSNorm(config.hidden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = EvollaRM...

[View in documentation](modeling_evolla.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ... self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_evolla.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = sel...

[View in documentation](modeling_evolla.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       """         base = config.rope_parameters["rope_theta"]         dim = getattr(config, "head_dim", None)...

[View in documentation](modeling_evolla.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_evolla.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...ig, "gradient_checkpointing", False)         self.rotary_emb = EvollaRotaryEmbedding(config=config)         se...

[View in documentation](modeling_evolla.py_docs.md)

### `rotary_embeddings`

Occurrences: 3

Context: ...config.attention_probs_dropout_prob          self.rotary_embeddings = None         self.position_embedding_type = pos...

[View in documentation](modeling_evolla.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...* self.up_proj(x))         return down_proj   def rotate_half(x):     """Rotates half the hidden dims of the in...

[View in documentation](modeling_evolla.py_docs.md)

### `rotate_half_esm`

Occurrences: 2

Context: ...sition_ids.unsqueeze(0).expand(input_shape)   def rotate_half_esm(x):     x1, x2 = x.chunk(2, dim=-1)     return to...

[View in documentation](modeling_evolla.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...lf.hidden_size = config.hidden_size          self.self_attn = EvollaAttention(config=config, layer_idx=layer_...

[View in documentation](modeling_evolla.py_docs.md)

### `seq_dimension`

Occurrences: 4

Context: ...d = None      def _update_cos_sin_tables(self, x, seq_dimension=2):         seq_len = x.shape[seq_dimension]     ...

[View in documentation](modeling_evolla.py_docs.md)

### `seq_len`

Occurrences: 8

Context: ...cos_sin_tables(self, x, seq_dimension=2):         seq_len = x.shape[seq_dimension]          # Reset the tab...

[View in documentation](modeling_evolla.py_docs.md)

### `seq_len_dim`

Occurrences: 1

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = EvollaSaProtAttentio...

[View in documentation](modeling_evolla.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ...    ) -> tuple[torch.Tensor]:         batch_size, seq_length = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modeling_evolla.py_docs.md)

### `sequence_compressor_output`

Occurrences: 3

Context: ...EvollaProteinEncoderModelOutput(ModelOutput):     sequence_compressor_output: Optional[torch.FloatTensor] = None     last_hidd...

[View in documentation](modeling_evolla.py_docs.md)

### `sequence_compressor_resampler`

Occurrences: 2

Context: ...onfig=config.protein_encoder_config)         self.sequence_compressor_resampler = EvollaSequenceCompressorResampler(config=config...

[View in documentation](modeling_evolla.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ...  input_shape = inputs_embeds.size()[:-1]         sequence_length = input_shape[1]          position_ids = torch.ar...

[View in documentation](modeling_evolla.py_docs.md)

### `sequence_output`

Occurrences: 2

Context: ... attention_mask=attention_mask, **kwargs)         sequence_output = encoder_outputs[0]          return BaseModelOut...

[View in documentation](modeling_evolla.py_docs.md)

### `sequence_repr`

Occurrences: 2

Context: ...embeds = protein_output.last_hidden_state         sequence_repr = self.sequence_compressor_resampler(protein_embe...

[View in documentation](modeling_evolla.py_docs.md)

### `set_input_embeddings`

Occurrences: 4

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, value):         self.embeddings.word_embedd...

[View in documentation](modeling_evolla.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...        >>> print(processor.batch_decode(outputs, skip_special_tokens=True))         ```"""         outputs: BaseModelO...

[View in documentation](modeling_evolla.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_evolla.py_docs.md)

### `src_lengths`

Occurrences: 2

Context: ...ll EVOLLA_SA_PROT model training runs             src_lengths = attention_mask.sum(-1) if attention_mask is not...

[View in documentation](modeling_evolla.py_docs.md)

### `structure_batch_mask`

Occurrences: 9

Context: ...sk=None,         protein_batch_mask=None,         structure_batch_mask=None,         msa_batch_mask=None,         past_k...

[View in documentation](modeling_evolla.py_docs.md)

### `structure_encoder_dim`

Occurrences: 4

Context: ...rotein_encoder_dim: Optional[int] = None,         structure_encoder_dim: Optional[int] = None,         msa_encoder_dim: O...

[View in documentation](modeling_evolla.py_docs.md)

### `structure_feat_dim`

Occurrences: 1

Context: ...d be of shape `(batch_size, structure_seq_length, structure_feat_dim)` and type `torch.FloatTensor`. Dummy input for n...

[View in documentation](modeling_evolla.py_docs.md)

### `structure_feats`

Occurrences: 4

Context: ...tion_mask: Optional[torch.Tensor] = None,         structure_feats: Optional[torch.FloatTensor] = None,         msa_...

[View in documentation](modeling_evolla.py_docs.md)

### `structure_key_value_states`

Occurrences: 6

Context: ...states,         protein_key_value_states,         structure_key_value_states,         msa_key_value_states,         query_attn...

[View in documentation](modeling_evolla.py_docs.md)

### `structure_kv_attn_mask`

Occurrences: 9

Context: ..._attn_mask,         protein_kv_attn_mask,         structure_kv_attn_mask,         msa_kv_attn_mask,     ):         """    ...

[View in documentation](modeling_evolla.py_docs.md)

### `structure_kv_seq_len`

Occurrences: 3

Context: ... structure_kv_states is not None:             bs, structure_kv_seq_len, dim = structure_kv_states.shape             if s...

[View in documentation](modeling_evolla.py_docs.md)

### `structure_kv_states`

Occurrences: 10

Context: ... query_states,         protein_kv_states,         structure_kv_states,         msa_kv_states,         query_attn_mask, ...

[View in documentation](modeling_evolla.py_docs.md)

### `structure_seq_length`

Occurrences: 1

Context: ...-based features. Should be of shape `(batch_size, structure_seq_length, structure_feat_dim)` and type `torch.FloatTensor...

[View in documentation](modeling_evolla.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ... EvollaConfig     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = [         "EvollaD...

[View in documentation](modeling_evolla.py_docs.md)

### `to_kv`

Occurrences: 2

Context: ...n.Linear(dim, inner_dim, bias=False)         self.to_kv = nn.Linear(dim, inner_dim * 2, bias=False)      ...

[View in documentation](modeling_evolla.py_docs.md)

### `to_out`

Occurrences: 2

Context: ...near(dim, inner_dim * 2, bias=False)         self.to_out = nn.Linear(inner_dim, dim, bias=False)      def ...

[View in documentation](modeling_evolla.py_docs.md)

### `to_q`

Occurrences: 2

Context: ...lf.norm_latents = nn.LayerNorm(dim)          self.to_q = nn.Linear(dim, inner_dim, bias=False)         s...

[View in documentation](modeling_evolla.py_docs.md)

### `token_dropout`

Occurrences: 4

Context: ...g_idx=self.padding_idx             )         self.token_dropout = config.token_dropout         self.mask_token_id...

[View in documentation](modeling_evolla.py_docs.md)

### `torch`

Occurrences: 154

Context: ...aclass from typing import Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_evolla.py_docs.md)

### `transformed_feature`

Occurrences: 2

Context: ...         latents = ff(latents) + latents          transformed_feature = self.protein_projector(latents)          return...

[View in documentation](modeling_evolla.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...   This file was automatically generated from src/transformers/models/evolla/modular_evolla.py. #               ...

[View in documentation](modeling_evolla.py_docs.md)

### `type_as`

Occurrences: 2

Context: ...  incremental_indices = torch.cumsum(mask, dim=1).type_as(mask) * mask     return incremental_indices.long(...

[View in documentation](modeling_evolla.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_evolla.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_evolla.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ...rmediate_size, bias=config.mlp_bias)         self.up_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_evolla.py_docs.md)

### `use_cache`

Occurrences: 10

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = False,         cache_position: ...

[View in documentation](modeling_evolla.py_docs.md)

### `use_kernel_forward_from_hub`

Occurrences: 2

Context: ...mport GenerationMixin from ...integrations import use_kernel_forward_from_hub from ...masking_utils import create_bidirectional...

[View in documentation](modeling_evolla.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.v_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_evolla.py_docs.md)

### `value_layer`

Occurrences: 11

Context: ...tates).view(hidden_shape).transpose(1, 2)         value_layer = self.value(current_states).view(hidden_shape).t...

[View in documentation](modeling_evolla.py_docs.md)

### `value_layer_msa`

Occurrences: 3

Context: ...value_states)  # [bs, keylength, dim]             value_layer_msa = self.value_msa(msa_key_value_states)  # [bs, ke...

[View in documentation](modeling_evolla.py_docs.md)

### `value_layer_protein`

Occurrences: 3

Context: ...value_states)  # [bs, keylength, dim]             value_layer_protein = self.value_protein(protein_key_value_states)  #...

[View in documentation](modeling_evolla.py_docs.md)

### `value_layer_structure`

Occurrences: 3

Context: ...value_states)  # [bs, keylength, dim]             value_layer_structure = self.value_structure(structure_key_value_states...

[View in documentation](modeling_evolla.py_docs.md)

### `value_msa`

Occurrences: 4

Context: ...encoder_dim, self.all_head_size)             self.value_msa = nn.Linear(msa_encoder_dim, self.all_head_size) ...

[View in documentation](modeling_evolla.py_docs.md)

### `value_protein`

Occurrences: 4

Context: ...encoder_dim, self.all_head_size)             self.value_protein = nn.Linear(protein_encoder_dim, self.all_head_si...

[View in documentation](modeling_evolla.py_docs.md)

### `value_states`

Occurrences: 4

Context: ...tates).view(hidden_shape).transpose(1, 2)         value_states = self.v_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modeling_evolla.py_docs.md)

### `value_structure`

Occurrences: 4

Context: ...encoder_dim, self.all_head_size)             self.value_structure = nn.Linear(structure_encoder_dim, self.all_head_...

[View in documentation](modeling_evolla.py_docs.md)

### `variance_epsilon`

Occurrences: 3

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modeling_evolla.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token...

[View in documentation](modeling_evolla.py_docs.md)

### `word_embeddings`

Occurrences: 4

Context: ... config):         super().__init__()         self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_evolla.py_docs.md)

