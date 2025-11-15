# Keywords: modeling_gptsan_japanese.py

**File**: `src/transformers/models/deprecated/gptsan_japanese/modeling_gptsan_japanese.py`
**Keywords extracted**: 238

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...nitialization as init from ....activations import ACT2FN from ....cache_utils import Cache from ....modeli...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `AutoModel`

Occurrences: 6

Context: ...   ```python         >>> from transformers import AutoModel, AutoTokenizer, trainer_utils          >>> device...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `AutoTokenizer`

Occurrences: 6

Context: ...n         >>> from transformers import AutoModel, AutoTokenizer, trainer_utils          >>> device = "cuda"      ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `Cache`

Occurrences: 7

Context: ...vations import ACT2FN from ....cache_utils import Cache from ....modeling_outputs import MoECausalLMOutpu...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 1

Context: ...s.to(lm_logits.device)              loss_fct = nn.CrossEntropyLoss(ignore_index=-100)              if output_router_...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `DUMMY_INPUTS`

Occurrences: 2

Context: ...tils import PreTrainedModel from ....utils import DUMMY_INPUTS, DUMMY_MASK from .configuration_gptsan_japanese i...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `FloatTensor`

Occurrences: 25

Context: ...self,         hidden_states: Optional[tuple[torch.FloatTensor]],         past_key_values: Optional[Cache] = Non...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `GPTSanExperts`

Occurrences: 2

Context: ...router_probs, expert_index, router_logits   class GPTSanExperts(nn.ModuleDict):     def __init__(self, config: GP...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `GPTSanJapaneseAttention`

Occurrences: 3

Context: ...m(forwarded_states)         return output   class GPTSanJapaneseAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `GPTSanJapaneseBlock`

Occurrences: 4

Context: ...s)          return outputs + attn_weights   class GPTSanJapaneseBlock(nn.Module):     """     Self Attention and FFN Un...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `GPTSanJapaneseConfig`

Occurrences: 13

Context: ...Y_MASK from .configuration_gptsan_japanese import GPTSanJapaneseConfig   class GPTSanJapaneseDenseActDense(nn.Module):  ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `GPTSanJapaneseDenseActDense`

Occurrences: 4

Context: ...tsan_japanese import GPTSanJapaneseConfig   class GPTSanJapaneseDenseActDense(nn.Module):     """     FFN Layer for Switch Tran...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `GPTSanJapaneseForConditionalGeneration`

Occurrences: 3

Context: ...    elif isinstance(module, (GPTSanJapaneseModel, GPTSanJapaneseForConditionalGeneration)):             # Mesh TensorFlow embeddings initi...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `GPTSanJapaneseLayerDenseFF`

Occurrences: 2

Context: ...e         else:             return output   class GPTSanJapaneseLayerDenseFF(nn.Module):     r"""     Extra Transformers Feed ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `GPTSanJapaneseLayerSelfAttention`

Occurrences: 2

Context: ...t, attn_weights_reshaped, past_key_values   class GPTSanJapaneseLayerSelfAttention(nn.Module):     """     Self Attention and Normal...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `GPTSanJapaneseLayerSparseFF`

Occurrences: 4

Context: ... hidden_dim)         return hidden_states   class GPTSanJapaneseLayerSparseFF(nn.Module):     r"""     Switch Transformers Feed...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `GPTSanJapaneseModel`

Occurrences: 6

Context: ...std=factor * 1.0)         elif isinstance(module, GPTSanJapaneseModel):             # Mesh TensorFlow embeddings initia...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `GPTSanJapanesePreTrainedModel`

Occurrences: 4

Context: ...= (router_tuple,)          return outputs   class GPTSanJapanesePreTrainedModel(PreTrainedModel):     """     An abstract class t...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `GPTSanJapaneseSparseMLP`

Occurrences: 3

Context: ...x}", GPTSanJapaneseDenseActDense(config))   class GPTSanJapaneseSparseMLP(nn.Module):     def __init__(self, config: GPTSan...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `GPTSanJapaneseTop1Router`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class GPTSanJapaneseTop1Router(nn.Module):     """     Router using tokens choos...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...Copyright 2023 Toshiyuki Sakamoto(tanreinama) and HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `LayerNorm`

Occurrences: 4

Context: ...onfig.d_model, bias=False)         self.norm = nn.LayerNorm(config.d_model, eps=config.layer_norm_epsilon)   ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `LongTensor`

Occurrences: 7

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.F...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `MoECausalLMOutputWithPast`

Occurrences: 5

Context: ...ils import Cache from ....modeling_outputs import MoECausalLMOutputWithPast, MoEModelOutputWithPastAndCrossAttentions from .....

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `ModuleDict`

Occurrences: 1

Context: ...ert_index, router_logits   class GPTSanExperts(nn.ModuleDict):     def __init__(self, config: GPTSanJapaneseCo...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...= ACT2FN["swish"]          self.blocks = torch.nn.ModuleList([])         for _ in range(config.num_switch_laye...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...  if inputs_embeds is not None:             raise NotImplementedError(                 "GPTSanJapaneseModel does not us...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `Optional`

Occurrences: 48

Context: ...imitations under the License.  from typing import Optional, Union  import torch import torch.nn as nn  from ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `PreTrainedModel`

Occurrences: 4

Context: ...AndCrossAttentions from ....modeling_utils import PreTrainedModel from ....utils import DUMMY_INPUTS, DUMMY_MASK fr...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...r"""     Compute the router z-loss implemented in PyTorch.      The router z-loss was introduced in [Design...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `TensorFlow`

Occurrences: 4

Context: ...(module, GPTSanJapaneseModel):             # Mesh TensorFlow embeddings initialization             # See https...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `ValueError`

Occurrences: 7

Context: ...* num_heads) != self.embed_dim:             raise ValueError(                 f"embed_dim must be divisible by...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `__init__`

Occurrences: 22

Context: ... which is used in the argument.      """      def __init__(self, config: GPTSanJapaneseConfig, ext_layer=Fal...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...return dummy_inputs      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `_resize_final_logits_bias`

Occurrences: 2

Context: ..., pad_to_multiple_of, mean_resizing)         self._resize_final_logits_bias(new_embeddings.weight.shape[0])         return ne...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `_shape`

Occurrences: 8

Context: ....Linear(embed_dim, embed_dim, bias=bias)      def _shape(self, tensor: torch.Tensor, seq_len: int, bsz: in...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `_shift_right`

Occurrences: 2

Context: ... mean=0.0, std=factor * (d_model**-0.5))      def _shift_right(self, input_ids):         decoder_start_token_id ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `_unpack_router_logits`

Occurrences: 2

Context: ...             router_logits, expert_indexes = self._unpack_router_logits(outputs.router_probs)                 z_loss = ro...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `add_module`

Occurrences: 1

Context: ...dx in range(config.num_experts):             self.add_module(f"expert_{idx}", GPTSanJapaneseDenseActDense(conf...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `atten_out`

Occurrences: 7

Context: ... positions 1,2 of present_key_value tuple         atten_out = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `attention_mask`

Occurrences: 36

Context: ... past_key_values: Optional[Cache] = None,         attention_mask: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `attention_mask_with_spout`

Occurrences: 3

Context: ... None and attention_mask is not None:             attention_mask_with_spout = torch.ones(num_batch, attention_mask.shape[1] +...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `attention_output`

Occurrences: 5

Context: ...     else:             attn_weights = ()          attention_output = atten_out[0]          hidden = hidden_states + ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `attn_output`

Occurrences: 14

Context: ... p=self.dropout, training=self.training)          attn_output = torch.bmm(attn_probs, value_states)          if...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `attn_probs`

Occurrences: 2

Context: ...            attn_weights_reshaped = None          attn_probs = nn.functional.dropout(attn_weights, p=self.drop...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `attn_weights`

Occurrences: 17

Context: ...pe)          src_len = key_states.size(1)         attn_weights = torch.bmm(query_states, key_states.transpose(1,...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `attn_weights_reshaped`

Occurrences: 4

Context: ...nd have to be reused in the following             attn_weights_reshaped = attn_weights.view(bsz, self.num_heads, tgt_len,...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `aux_loss`

Occurrences: 4

Context: ...z_loss = None         router_probs = None         aux_loss = None         if labels is not None:            ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...ls.     """      config: GPTSanJapaneseConfig     base_model_prefix = "gptsan_japanese"     supports_gradient_checkpo...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `batch_size`

Occurrences: 20

Context: ... hidden_states (`torch.Tensor`):                 (batch_size, sequence_length, hidden_dim) from which router p...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ... init from ....activations import ACT2FN from ....cache_utils import Cache from ....modeling_outputs import MoE...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...prefix Input length of Prefix-LM variable         causal_mask = (             torch.tril(torch.ones((num_output...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `configuration_gptsan_japanese`

Occurrences: 1

Context: ...m ....utils import DUMMY_INPUTS, DUMMY_MASK from .configuration_gptsan_japanese import GPTSanJapaneseConfig   class GPTSanJapanes...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `convert_gptsan_tf_checkpoint_to_pytorch`

Occurrences: 1

Context: ...y that location.                     # Therefore, convert_gptsan_tf_checkpoint_to_pytorch.py is used when converting and loading models cre...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `cross_attention`

Occurrences: 2

Context: ...sz)          if self.is_decoder:             # if cross_attention save Tuple(torch.Tensor, torch.Tensor) of all cro...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `cross_attentions`

Occurrences: 2

Context: ...ates.shape[1]         ):             # reuse k,v, cross_attentions             key_states = past_key_values[0]      ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `d_ext`

Occurrences: 1

Context: ...      super().__init__()         d_inter = config.d_ext if ext_layer else config.d_ff         self.wi = n...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `d_ff`

Occurrences: 2

Context: ...  d_inter = config.d_ext if ext_layer else config.d_ff         self.wi = nn.Linear(config.d_model, d_int...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `d_inter`

Occurrences: 3

Context: ..._layer=False):         super().__init__()         d_inter = config.d_ext if ext_layer else config.d_ff     ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `d_model`

Occurrences: 30

Context: ...se config.d_ff         self.wi = nn.Linear(config.d_model, d_inter, bias=ext_layer)         self.wo = nn.Li...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `d_spout`

Occurrences: 7

Context: ...on_embeddings, config.d_model)          if config.d_spout:             spouts = []             for _ in ran...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `decoder_input_ids`

Occurrences: 4

Context: ...n optionally input only the last                 `decoder_input_ids` (those that don't have their past key value stat...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 3

Context: ...beds: Optional[torch.FloatTensor] = None,         decoder_inputs_embeds: Optional[torch.FloatTensor] = None,         outp...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `decoder_start_token_id`

Occurrences: 5

Context: ...)      def _shift_right(self, input_ids):         decoder_start_token_id = self.config.decoder_start_token_id         pad_...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `dropout_rate`

Occurrences: 1

Context: ...nn.Identity() if ext_layer else nn.Dropout(config.dropout_rate)         self.act = ACT2FN["swish" if ext_layer e...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `dummy_inputs`

Occurrences: 3

Context: ...cement = "past_key_values"      @property     def dummy_inputs(self):         input_ids = torch.tensor(DUMMY_INP...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `embed_dim`

Occurrences: 19

Context: ...paper"""      def __init__(         self,         embed_dim: int,         num_heads: int,         dropout: fl...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `embed_size_per_head`

Occurrences: 2

Context: ...ape `(batch_size, num_heads, sequence_length - 1, embed_size_per_head)`):                 Contains precomputed key and ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `embed_tokens`

Occurrences: 6

Context: ...w/layers.py#L1624             init.normal_(module.embed_tokens.weight, mean=0.0, std=factor * 1.0)             i...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `empty_like`

Occurrences: 1

Context: ...ing some noise             hidden_states *= torch.empty_like(hidden_states).uniform_(1.0 - self.jitter_noise, ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `expert_capacity`

Occurrences: 4

Context: ...uted to their choice of expert until the expert's expert_capacity is reached. **There is no guarantee that each    ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `expert_capacity_mask`

Occurrences: 2

Context: ...ken routed to to the expert will overflow         expert_capacity_mask = token_priority <= self.expert_capacity         ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `expert_index`

Occurrences: 7

Context: ...type).to(self.input_dtype)         router_logits, expert_index = torch.max(router_probs, dim=-1, keepdim=True)  ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `expert_indexes`

Occurrences: 4

Context: ...ncoder and decoder                 router_logits, expert_indexes = self._unpack_router_logits(outputs.router_probs...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `expert_indices`

Occurrences: 9

Context: ...d_balancing_loss_func(router_probs: torch.Tensor, expert_indices: torch.Tensor) -> float:     r"""     Computes au...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `expert_mask`

Occurrences: 6

Context: ...expert_indices = expert_indices.unsqueeze(2)      expert_mask = torch.nn.functional.one_hot(expert_indices, num...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `ext_layer`

Occurrences: 10

Context: ... def __init__(self, config: GPTSanJapaneseConfig, ext_layer=False):         super().__init__()         d_inte...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `extended_attention_mask`

Occurrences: 2

Context: ...# Merge prefix_lm_mask and attention_mask         extended_attention_mask = prefix_lm_mask * attention_mask.unsqueeze(1).un...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `extra_bias`

Occurrences: 2

Context: ...ias[:, :new_num_tokens]         else:             extra_bias = torch.zeros((1, new_num_tokens - old_num_tokens...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `extra_position_embeddings`

Occurrences: 6

Context: ...std=factor * 1.0)             if hasattr(module, "extra_position_embeddings") and module.extra_position_embeddings is not Non...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `feed_forward`

Occurrences: 5

Context: ...anJapaneseLayerSelfAttention(config)         self.feed_forward = GPTSanJapaneseLayerDenseFF(config) if ext_layer...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `final_logits_bias`

Occurrences: 9

Context: ...w/layers.py#L1624             init.normal_(module.final_logits_bias, mean=0.0, std=factor * 1.0)             if hasat...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `forward`

Occurrences: 10

Context: ...ACT2FN["swish" if ext_layer else "relu"]      def forward(self, hidden_states):         r"""         Args: ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `forwarded_states`

Occurrences: 5

Context: ...okens_per_group, hidden_dim]          """         forwarded_states, router_tuple = self.mlp(hidden_states)         f...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `from`

Occurrences: 18

Context: ...permissions and # limitations under the License.  from typing import Optional, Union  import torch impor...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...  configuration. Check out the [`~PreTrainedModel.from_pretrained`] method to load the model weights.     """      ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `gather_position`

Occurrences: 6

Context: ...  # positions for get position_embeddings         gather_position = (             (                 torch.zeros((nu...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `gen_token`

Occurrences: 4

Context: ...ut_ids = x_token.input_ids.to(device)         >>> gen_token = model.generate(input_ids, max_new_tokens=50)   ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...er_buffer("final_logits_bias", new_bias)      def get_input_embeddings(self):         return self.model.get_input_embedd...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...             num_pasts_contexts = past_key_values.get_seq_length()         elif self.config.d_spout and spout is n...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `gptsan_japanese`

Occurrences: 1

Context: ...ig: GPTSanJapaneseConfig     base_model_prefix = "gptsan_japanese"     supports_gradient_checkpointing = False     ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `has_relative_attention_bias`

Occurrences: 2

Context: ...tion Unit     """      def __init__(self, config, has_relative_attention_bias=False):         super().__init__()         self.s...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `head_dim`

Occurrences: 8

Context: ...heads         self.dropout = dropout         self.head_dim = embed_dim // num_heads         self.config = co...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `hidden_dim`

Occurrences: 12

Context: ... :                 [num_groups, tokens_per_group, hidden_dim] inputs to send to experts.         Returns:     ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `hidden_size`

Occurrences: 3

Context: ...pacity         self.classifier = nn.Linear(config.hidden_size, self.num_experts, bias=config.router_bias)      ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `hidden_state`

Occurrences: 1

Context: ...rom the config (stored in the class) rather than `hidden_state` because `attn_output` can be         # partition...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `hidden_states`

Occurrences: 68

Context: ... if ext_layer else "relu"]      def forward(self, hidden_states):         r"""         Args:             hidden_s...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...vice)              loss_fct = nn.CrossEntropyLoss(ignore_index=-100)              if output_router_logits:      ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `ignore_padding_tokens`

Occurrences: 1

Context: ...r_noise = config.router_jitter_noise         self.ignore_padding_tokens = config.router_ignore_padding_tokens         sel...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `initialization`

Occurrences: 7

Context: ...ort torch import torch.nn as nn  from .... import initialization as init from ....activations import ACT2FN from ....

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `initializer_factor`

Occurrences: 1

Context: ...alize the weights"""         factor = self.config.initializer_factor  # Used for testing weights initialization       ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `input`

Occurrences: 8

Context: ...  r"""         Computes router probabilities from input hidden states.          Args:             hidden_...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...ack the output to the previous dtype         self.input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `input_ids`

Occurrences: 40

Context: ...    @property     def dummy_inputs(self):         input_ids = torch.tensor(DUMMY_INPUTS)         input_mask =...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `input_mask`

Occurrences: 2

Context: ...   input_ids = torch.tensor(DUMMY_INPUTS)         input_mask = torch.tensor(DUMMY_MASK)         dummy_inputs =...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `inputs_embeds`

Occurrences: 5

Context: ...       use_cache: Optional[bool] = False,         inputs_embeds: Optional[torch.FloatTensor] = None,         deco...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `is_causal`

Occurrences: 3

Context: ... bool = False,         bias: bool = True,         is_causal: bool = False,         config: Optional[GPTSanJap...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `is_cross_attention`

Occurrences: 3

Context: ...attention layer         # for the decoder         is_cross_attention = key_value_states is not None          bsz, tgt_...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `is_decoder`

Occurrences: 5

Context: ...heads: int,         dropout: float = 0.0,         is_decoder: bool = False,         bias: bool = True,        ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `jitter_noise`

Occurrences: 4

Context: ...um_experts, bias=config.router_bias)         self.jitter_noise = config.router_jitter_noise         self.ignore_...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `k_proj`

Occurrences: 5

Context: ...         self.is_causal = is_causal          self.k_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `key_states`

Occurrences: 11

Context: ...        # reuse k,v, cross_attentions             key_states = past_key_values[0]             value_states = p...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `key_value_proj_dim`

Occurrences: 6

Context: ...        d_model = self.config.d_model             key_value_proj_dim = self.config.d_model             n_heads = self....

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `key_value_states`

Occurrences: 8

Context: ...elf,         hidden_states: torch.Tensor,         key_value_states: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...  return MoEModelOutputWithPastAndCrossAttentions(last_hidden_state=hidden_states)   ################################...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `last_project`

Occurrences: 2

Context: ...g(config.vocab_size, config.d_model)         self.last_project = nn.Linear(config.d_model, config.d_model, bias=...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 3

Context: ...lf.norm = nn.LayerNorm(config.d_model, eps=config.layer_norm_epsilon)      def forward(self, hidden_states, output_rou...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `lm_head`

Occurrences: 6

Context: ...std=factor * 1.0)             if hasattr(module, "lm_head") and not self.config.tie_word_embeddings:       ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `lm_logits`

Occurrences: 8

Context: ...s,             num_precontext,         )          lm_logits = self.lm_head(outputs[0])         if lm_logits.s...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `load_balancing_loss_func`

Occurrences: 2

Context: ...m(z_loss) / (num_groups * tokens_per_group)   def load_balancing_loss_func(router_probs: torch.Tensor, expert_indices: torch...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `log_z`

Occurrences: 2

Context: ...ps, tokens_per_group, _ = router_logits.shape     log_z = torch.logsumexp(router_logits, dim=-1)     z_lo...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `loss_fct`

Occurrences: 2

Context: ...labels = labels.to(lm_logits.device)              loss_fct = nn.CrossEntropyLoss(ignore_index=-100)         ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...abels by `pad_token_id`         shifted_input_ids.masked_fill_(shifted_input_ids == -100, pad_token_id)         ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `masked_sentence`

Occurrences: 2

Context: ..._pretrained("Tanrei/GPTSAN-japanese")         >>> masked_sentence = "武田信玄は、<|inputmask|>時代ファンならぜひ押さえ<|inputmask|>きた...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `max_new_tokens`

Occurrences: 3

Context: ...        >>> gen_token = model.generate(input_ids, max_new_tokens=50)         >>> tokenizer.decode(gen_token[0])   ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `max_position_embeddings`

Occurrences: 3

Context: ...   self.position_embeddings = nn.Embedding(config.max_position_embeddings, config.d_model)         self.embed_tokens = nn.E...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `mean_resizing`

Occurrences: 2

Context: ...s: int, pad_to_multiple_of: Optional[int] = None, mean_resizing: bool = True     ) -> nn.Embedding:         new_e...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `mesh_tensorflow`

Occurrences: 5

Context: ...esh/blob/fa19d69eafc9a482aff0b59ddd96b025c0cb207d/mesh_tensorflow/layers.py#L1624             init.normal_(module.e...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `model_return_dict`

Occurrences: 2

Context: ...not None else self.config.use_return_dict         model_return_dict = True         num_precontext = None         if i...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...ACT2FN from ....cache_utils import Cache from ....modeling_outputs import MoECausalLMOutputWithPast, MoEModelOutputW...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...MoEModelOutputWithPastAndCrossAttentions from ....modeling_utils import PreTrainedModel from ....utils import DUMM...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `n_heads`

Occurrences: 3

Context: ..._value_proj_dim = self.config.d_model             n_heads = self.config.num_heads             init.normal_(...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `n_layers`

Occurrences: 2

Context: ...uple(tuple(torch.FloatTensor))` of length `config.n_layers` with each tuple having 4 tensors of shape `(batc...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `new_bias`

Occurrences: 3

Context: ... if new_num_tokens <= old_num_tokens:             new_bias = self.final_logits_bias[:, :new_num_tokens]     ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `new_embeddings`

Occurrences: 7

Context: ...f.post_init()      def set_input_embeddings(self, new_embeddings):         self.embed_tokens = new_embeddings     ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `new_num_tokens`

Occurrences: 6

Context: ...)      def resize_token_embeddings(         self, new_num_tokens: int, pad_to_multiple_of: Optional[int] = None, m...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ...         )          shifted_input_ids = input_ids.new_zeros(input_ids.shape)         shifted_input_ids[..., 1...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...        }         return dummy_inputs      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `num_batch`

Occurrences: 10

Context: ...         )         num_pasts_contexts = 0         num_batch = input_ids.shape[0]         pasts_or_spout_value...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `num_classes`

Occurrences: 1

Context: ...index = torch.nn.functional.one_hot(expert_index, num_classes=self.num_experts)         token_priority = torch....

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `num_experts`

Occurrences: 13

Context: ...eConfig):         super().__init__()         self.num_experts = config.num_experts         self.expert_capacity...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `num_ext_layers`

Occurrences: 3

Context: ...aneseBlock(config))         for _ in range(config.num_ext_layers):             self.blocks.append(GPTSanJapaneseBl...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `num_groups`

Occurrences: 10

Context: ...hidden_states (`torch.Tensor`) :                 [num_groups, tokens_per_group, hidden_dim] inputs to send to ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `num_heads`

Occurrences: 27

Context: ...__(         self,         embed_dim: int,         num_heads: int,         dropout: float = 0.0,         is_de...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `num_input_contexts`

Occurrences: 6

Context: ...orch.zeros([num_batch]).int().to(device)          num_input_contexts = input_ids.shape[1]         num_output_contexts ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `num_layers`

Occurrences: 4

Context: ...   spouts.append(nn.Linear(config.d_spout, config.num_layers * 2 * config.d_model, bias=False))             se...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `num_output_contexts`

Occurrences: 5

Context: ...  num_input_contexts = input_ids.shape[1]         num_output_contexts = num_input_contexts + num_pasts_contexts        ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `num_pasts_contexts`

Occurrences: 7

Context: ...ss in `input_ids` instead."             )         num_pasts_contexts = 0         num_batch = input_ids.shape[0]       ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `num_precontext`

Occurrences: 18

Context: ...put_router_logits: Optional[bool] = None,         num_precontext: Optional[torch.LongTensor] = None,     ) -> Unio...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `num_switch_layers`

Occurrences: 2

Context: ...h.nn.ModuleList([])         for _ in range(config.num_switch_layers):             self.blocks.append(GPTSanJapaneseBl...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `old_num_tokens`

Occurrences: 3

Context: ..._bias(self, new_num_tokens: int) -> None:         old_num_tokens = self.final_logits_bias.shape[-1]         if new...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `one_hot`

Occurrences: 2

Context: ...=True)         expert_index = torch.nn.functional.one_hot(expert_index, num_classes=self.num_experts)      ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `out_lm_token`

Occurrences: 2

Context: ...s = x_token.token_type_ids.to(device)         >>> out_lm_token = model.generate(input_ids, token_type_ids=token_...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `out_mlm_token`

Occurrences: 2

Context: ...ds=token_type_ids, max_new_tokens=50)         >>> out_mlm_token = model(input_ids, token_type_ids=token_type_ids)...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `out_proj`

Occurrences: 3

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.out_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `output_attentions`

Occurrences: 14

Context: ...tion_mask: Optional[torch.Tensor] = None,         output_attentions: bool = False,     ) -> tuple[torch.Tensor, Optio...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `output_hidden_states`

Occurrences: 3

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `output_router_logits`

Occurrences: 7

Context: ...rm_epsilon)      def forward(self, hidden_states, output_router_logits):         r"""         Args:             hidden_s...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `output_router_tuple`

Occurrences: 5

Context: ...utput_attentions: Optional[bool] = False,         output_router_tuple: Optional[bool] = False,     ) -> tuple[Union[tor...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 2

Context: ...en_embeddings(         self, new_num_tokens: int, pad_to_multiple_of: Optional[int] = None, mean_resizing: bool = True...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `pad_token_id`

Occurrences: 7

Context: ...n_id = self.config.decoder_start_token_id         pad_token_id = self.config.pad_token_id          if decoder_st...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...    .long()         )         # When padding with padding_side="left", zeros line up on the left side of attenti...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `past_key_values`

Occurrences: 47

Context: ...ue_states: Optional[torch.Tensor] = None,         past_key_values: Optional[Cache] = None,         attention_mask: ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `pasts_or_spout_value`

Occurrences: 11

Context: ... 0         num_batch = input_ids.shape[0]         pasts_or_spout_value = None         if past_key_values is not None:   ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `position_embeddings`

Occurrences: 6

Context: ...std=factor * 1.0)             init.normal_(module.position_embeddings.weight, mean=0.0, std=factor * 1.0)             i...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...self.spout = nn.Sequential(*spouts)          self.post_init()      def set_input_embeddings(self, new_embeddi...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `prefix_lm_mask`

Occurrences: 5

Context: ...ntexts)             .to(device)         )         prefix_lm_mask = causal_mask[:, :, -num_input_contexts:, :]     ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `prefix_text`

Occurrences: 2

Context: ...AN-japanese")         >>> x_token = tokenizer("", prefix_text="織田信長は、", return_tensors="pt")         >>> traine...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `prepare_decoder_input_ids_from_labels`

Occurrences: 1

Context: ...      "past_key_values": None,         }      def prepare_decoder_input_ids_from_labels(self, labels: torch.Tensor):         return self....

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 1

Context: ...            aux_loss=aux_loss,         )      def prepare_inputs_for_generation(         self,         input_ids: torch.LongTenso...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `present_key_value`

Occurrences: 1

Context: ...# add present self-attn cache to positions 1,2 of present_key_value tuple         atten_out = self.self_attn(        ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `proj_shape`

Occurrences: 4

Context: ..._key_values = (key_states, value_states)          proj_shape = (bsz * self.num_heads, -1, self.head_dim)      ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `q_proj`

Occurrences: 3

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.q_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...n_states.size()          # get query proj         query_states = self.q_proj(hidden_states) * self.scaling      ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ....model = GPTSanJapaneseModel(config)         self.register_buffer("final_logits_bias", torch.zeros([1, config.vocab...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `resize_token_embeddings`

Occurrences: 2

Context: ...        return self._shift_right(labels)      def resize_token_embeddings(         self, new_num_tokens: int, pad_to_multip...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `return_dict`

Occurrences: 10

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         output_router_log...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...anese")         >>> x_token = tokenizer("織田信長は、", return_tensors="pt")         >>> trainer_utils.set_seed(30)     ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `router_bias`

Occurrences: 1

Context: ...config.hidden_size, self.num_experts, bias=config.router_bias)         self.jitter_noise = config.router_jitter...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `router_dtype`

Occurrences: 1

Context: ...tokens         self.dtype = getattr(torch, config.router_dtype)      def forward(self, hidden_states: torch.Tens...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `router_ignore_padding_tokens`

Occurrences: 1

Context: ...noise         self.ignore_padding_tokens = config.router_ignore_padding_tokens         self.dtype = getattr(torch, config.router...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `router_jitter_noise`

Occurrences: 1

Context: ...g.router_bias)         self.jitter_noise = config.router_jitter_noise         self.ignore_padding_tokens = config.route...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `router_logits`

Occurrences: 15

Context: .... Used for routing tokens to experts.             router_logits (`torch.Tensor`):                 Logits tensor o...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `router_output`

Occurrences: 3

Context: ... []         total_expert_indexes = []         for router_output in router_outputs:             if len(router_outp...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `router_outputs`

Occurrences: 2

Context: ..._embeddings)      def _unpack_router_logits(self, router_outputs):         total_router_logits = []         total_...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `router_prob_per_group_and_expert`

Occurrences: 2

Context: ...nd_expert = torch.mean(expert_mask, axis=-2)      router_prob_per_group_and_expert = torch.mean(router_probs, axis=-2)     return to...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `router_probabilities`

Occurrences: 1

Context: ...lities are computed.         Returns:             router_probabilities (`torch.Tensor`):                 Tensor of shape...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `router_probs`

Occurrences: 15

Context: ...ens choose their top experts. Items are sorted by router_probs and then     routed to their choice of expert unt...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `router_tuple`

Occurrences: 5

Context: ...idden_dim]          """         forwarded_states, router_tuple = self.mlp(hidden_states)         forwarded_state...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `router_z_loss_func`

Occurrences: 2

Context: ...#################   # TODO import from switch def router_z_loss_func(router_logits: torch.Tensor) -> float:     r"""  ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `routing_weights`

Occurrences: 2

Context: ...view(-1, hidden_dim)         _, selected_experts, routing_weights = self.router(hidden_states)         hidden_state...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `selected_experts`

Occurrences: 2

Context: ...s = hidden_states.view(-1, hidden_dim)         _, selected_experts, routing_weights = self.router(hidden_states)    ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `self_attention`

Occurrences: 2

Context: ...key_values is not None:             # reuse k, v, self_attention             key_states = self._shape(self.k_proj(...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...s=False):         super().__init__()         self.self_attn = GPTSanJapaneseAttention(             embed_dim=...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `self_attn_past_key_values`

Occurrences: 2

Context: ...ched key/values tuple is at positions 1,2         self_attn_past_key_values = past_key_values[:2] if past_key_values is not N...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `separator_token_id`

Occurrences: 1

Context: ...."         ```"""         SEG_TOKEN = self.config.separator_token_id         use_cache = use_cache or self.config.use_...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ...bias)      def _shape(self, tensor: torch.Tensor, seq_len: int, bsz: int):         return tensor.view(bsz, ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `sequence_length`

Occurrences: 17

Context: ...es (`torch.Tensor`):                 (batch_size, sequence_length, hidden_dim) from which router probabilities are ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `set_input_embeddings`

Occurrences: 3

Context: ...ntial(*spouts)          self.post_init()      def set_input_embeddings(self, new_embeddings):         self.embed_tokens ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `set_seed`

Occurrences: 3

Context: ...", return_tensors="pt")         >>> trainer_utils.set_seed(30)         >>> input_ids = x_token.input_ids.to(...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `shifted_input_ids`

Occurrences: 6

Context: ...ocs for more information."             )          shifted_input_ids = input_ids.new_zeros(input_ids.shape)         sh...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `soft_bypass_mlp`

Occurrences: 2

Context: ...lp = GPTSanJapaneseSparseMLP(config)         self.soft_bypass_mlp = nn.Linear(config.d_model, config.d_model, bias=...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `sparse_out`

Occurrences: 3

Context: ...orward, GPTSanJapaneseLayerSparseFF):             sparse_out = self.feed_forward(attention_output, output_rout...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `src_len`

Occurrences: 9

Context: ...ates = value_states.reshape(*proj_shape)          src_len = key_states.size(1)         attn_weights = torch...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...fig     base_model_prefix = "gptsan_japanese"     supports_gradient_checkpointing = False     _no_split_modules = ["GPTSanJapaneseB...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `switch`

Occurrences: 1

Context: ...############################   # TODO import from switch def router_z_loss_func(router_logits: torch.Tenso...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `tgt_len`

Occurrences: 14

Context: ...tion = key_value_states is not None          bsz, tgt_len, _ = hidden_states.size()          # get query pr...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...if hasattr(module, "lm_head") and not self.config.tie_word_embeddings:                 init.normal_(module.lm_head.weig...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `token_position`

Occurrences: 2

Context: ...oken position considering spout and pasts         token_position = torch.arange(num_input_contexts).to(device) + n...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `token_priority`

Occurrences: 2

Context: ...pert_index, num_classes=self.num_experts)         token_priority = torch.cumsum(expert_index, dim=-2)         # ma...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `token_type_ids`

Occurrences: 23

Context: ...mask: Optional[torch.FloatTensor] = None,         token_type_ids: Optional[torch.FloatTensor] = None,         spou...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `tokens_per_group`

Occurrences: 10

Context: ...s (`torch.Tensor`) :                 [num_groups, tokens_per_group, hidden_dim] inputs to send to experts.         R...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `tokens_per_group_and_expert`

Occurrences: 2

Context: ...  expert_mask = expert_mask.to(torch.float32)     tokens_per_group_and_expert = torch.mean(expert_mask, axis=-2)      router_pr...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `torch`

Occurrences: 122

Context: ...ense.  from typing import Optional, Union  import torch import torch.nn as nn  from .... import initializ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `torch.nn`

Occurrences: 4

Context: ...yping import Optional, Union  import torch import torch.nn as nn  from .... import initialization as init fr...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `total_expert_indexes`

Occurrences: 3

Context: ...utputs):         total_router_logits = []         total_expert_indexes = []         for router_output in router_outputs:...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `total_router_logits`

Occurrences: 3

Context: ...pack_router_logits(self, router_outputs):         total_router_logits = []         total_expert_indexes = []         fo...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `trainer_utils`

Occurrences: 6

Context: ...rom transformers import AutoModel, AutoTokenizer, trainer_utils          >>> device = "cuda"         >>> model = ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `transformer_layers`

Occurrences: 1

Context: ...flow/mesh/blob/master/mesh_tensorflow/transformer/transformer_layers.py#L56             # and https://github.com/tenso...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...gular LM Model         ```python         >>> from transformers import AutoModel, AutoTokenizer, trainer_utils   ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `use_cache`

Occurrences: 13

Context: ...mask: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = False,         output_attention...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict         device = self.position_embeddings.weight....

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `v_proj`

Occurrences: 5

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.v_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `value_states`

Occurrences: 15

Context: ...      key_states = past_key_values[0]             value_states = past_key_values[1]         elif is_cross_attent...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...)         self.embed_tokens = nn.Embedding(config.vocab_size, config.d_model)         self.last_project = nn.L...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `where_separators`

Occurrences: 3

Context: ...um_batch]).int().to(input_ids.device)             where_separators = torch.where(input_ids == SEG_TOKEN)            ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `which`

Occurrences: 2

Context: ...normal Transformer layer, so there is a choice of which is used in the argument.      """      def __init...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `with`

Occurrences: 14

Context: ... # you may not use this file except in compliance with the License. # You may obtain a copy of the Licen...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `x_token`

Occurrences: 8

Context: ..._pretrained("Tanrei/GPTSAN-japanese")         >>> x_token = tokenizer("織田信長は、", return_tensors="pt")       ...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

### `z_loss`

Occurrences: 7

Context: ...og_z = torch.logsumexp(router_logits, dim=-1)     z_loss = log_z**2     return torch.sum(z_loss) / (num_gr...

[View in documentation](modeling_gptsan_japanese.py_docs.md)

