# Keywords: modeling_decision_transformer.py

**File**: `src/transformers/models/decision_transformer/modeling_decision_transformer.py`
**Keywords extracted**: 211

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, E...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...tAndCrossAttentions from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...pytorch_utils import Con...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutputWithPastAndCrossAttentions from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `Cache`

Occurrences: 4

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...modeli...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...odel."""  import math from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `Conv1D`

Occurrences: 7

Context: ...ONS, PreTrainedModel from ...pytorch_utils import Conv1D from ...utils import (     ModelOutput,     auto_...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `DecisionTransformer`

Occurrences: 1

Context: ...s and # limitations under the License. """PyTorch DecisionTransformer model."""  import math from collections.abc impor...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `DecisionTransformerConfig`

Occurrences: 3

Context: ...) from .configuration_decision_transformer import DecisionTransformerConfig   logger = logging.get_logger(__name__)   # Copie...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `DecisionTransformerGPT2Attention`

Occurrences: 4

Context: ...ttention with GPT2->DecisionTransformerGPT2 class DecisionTransformerGPT2Attention(nn.Module):     def __init__(self, config, is_cro...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `DecisionTransformerGPT2Block`

Occurrences: 2

Context: ...PT2Block with GPT2->DecisionTransformerGPT2 class DecisionTransformerGPT2Block(GradientCheckpointingLayer):     # Ignore copy   ...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `DecisionTransformerGPT2MLP`

Occurrences: 2

Context: ....GPT2MLP with GPT2->DecisionTransformerGPT2 class DecisionTransformerGPT2MLP(nn.Module):     def __init__(self, intermediate_s...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `DecisionTransformerGPT2Model`

Occurrences: 3

Context: ...nge / math.sqrt(2 * self.config.n_layer))   class DecisionTransformerGPT2Model(DecisionTransformerGPT2PreTrainedModel):     def ...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `DecisionTransformerGPT2PreTrainedModel`

Occurrences: 3

Context: ...)          return outputs   @auto_docstring class DecisionTransformerGPT2PreTrainedModel(PreTrainedModel):     config: DecisionTransformer...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `DecisionTransformerModel`

Occurrences: 4

Context: ...   The Decision Transformer Model     """ ) class DecisionTransformerModel(DecisionTransformerPreTrainedModel):     """     ...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `DecisionTransformerOutput`

Occurrences: 3

Context: ...ooling of the last hidden states.     """ ) class DecisionTransformerOutput(ModelOutput):     r"""     state_preds (`torch.Fl...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `DecisionTransformerPreTrainedModel`

Occurrences: 3

Context: ...state: Optional[torch.FloatTensor] = None   class DecisionTransformerPreTrainedModel(PreTrainedModel):     """     An abstract class t...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `DynamicCache`

Occurrences: 3

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...modeling_layers impo...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 4

Context: ...N from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `FloatTensor`

Occurrences: 31

Context: ...self,         hidden_states: Optional[tuple[torch.FloatTensor]],         past_key_values: Optional[Cache] = Non...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ncoderDecoderCache from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Team The HuggingFace Inc. team. All rights reserv...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `LayerNorm`

Occurrences: 5

Context: ...None else 4 * hidden_size          self.ln_1 = nn.LayerNorm(hidden_size, eps=config.layer_norm_epsilon)      ...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `LongTensor`

Occurrences: 8

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.F...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `Megatron`

Occurrences: 3

Context: ...more efficient w/ alpha param for scaling -- from Megatron-LM)         bsz, num_heads, q_seq_len, dk = query...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...ch_utils import Conv1D from ...utils import (     ModelOutput,     auto_docstring,     logging, ) from .configu...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...nn.Dropout(config.embd_pdrop)         self.h = nn.ModuleList(             [DecisionTransformerGPT2Block(config...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `Optional`

Occurrences: 46

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_decision_transformer.py_docs.md)

### `PreTrainedModel`

Occurrences: 4

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...pytorch_utils import Conv1D from ...utils...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch DecisionTransformer model."""  import math from c...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `RuntimeError`

Occurrences: 5

Context: ...  # Need to be a tensor, otherwise we get error: `RuntimeError: expected scalar type float but found double`.   ...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...lf.num_heads != self.embed_dim:             raise ValueError(                 f"`embed_dim` must be divisible ...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `WhisperDecoder`

Occurrences: 1

Context: .../transformers/models/whisper/modeling_whisper.py::WhisperDecoder and similar addition in GPT2Model         if use_...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `__init__`

Occurrences: 12

Context: ...isionTransformerGPT2Attention(nn.Module):     def __init__(self, config, is_cross_attention=False, layer_idx...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...(*inputs, **kwargs)      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights....

[View in documentation](modeling_decision_transformer.py_docs.md)

### `_upcast_and_reordered_attn`

Occurrences: 2

Context: ... self.is_causal = not is_cross_attention      def _upcast_and_reordered_attn(self, query, key, value, attention_mask=None):   ...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `act_dim`

Occurrences: 5

Context: ...       self.embed_action = torch.nn.Linear(config.act_dim, config.hidden_size)          self.embed_ln = nn....

[View in documentation](modeling_decision_transformer.py_docs.md)

### `action_dim`

Occurrences: 1

Context: ...atTensor` of shape `(batch_size, sequence_length, action_dim)`):         Model action predictions     return_p...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `action_embeddings`

Occurrences: 4

Context: ...ate_embeddings = self.embed_state(states)         action_embeddings = self.embed_action(actions)         returns_embe...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `action_preds`

Occurrences: 7

Context: ...dim)`):         Environment state predictions     action_preds (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `action_space`

Occurrences: 1

Context: ...ervation_space.shape[0]         >>> act_dim = env.action_space.shape[0]          >>> state = env.reset()        ...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `action_tanh`

Occurrences: 1

Context: ...n_size, config.act_dim)] + ([nn.Tanh()] if config.action_tanh else []))         )         self.predict_return =...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `activation_function`

Occurrences: 1

Context: ...termediate_size)         self.act = ACT2FN[config.activation_function]         self.dropout = nn.Dropout(config.resid_p...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `add_cross_attention`

Occurrences: 6

Context: ...eps=config.layer_norm_epsilon)          if config.add_cross_attention:             self.crossattention = DecisionTransf...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `all_cross_attentions`

Occurrences: 5

Context: ...tions = () if output_attentions else None         all_cross_attentions = () if output_attentions and self.config.add_cro...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ...self.config.add_cross_attention else None         all_hidden_states = () if output_hidden_states else None         fo...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...     )                 use_cache = False          all_self_attentions = () if output_attentions else None         all_c...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...lf.config._attn_implementation == "eager"         attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `attention_mask`

Occurrences: 38

Context: ...ager_attention_forward(module, query, key, value, attention_mask, **kwargs):     attn_weights = torch.matmul(query...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `attn_dropout`

Occurrences: 4

Context: ...ights.type(value.dtype)     attn_weights = module.attn_dropout(attn_weights)      attn_output = torch.matmul(att...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `attn_output`

Occurrences: 20

Context: ..._weights = module.attn_dropout(attn_weights)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `attn_pdrop`

Occurrences: 1

Context: ...m)          self.attn_dropout = nn.Dropout(config.attn_pdrop)         self.resid_dropout = nn.Dropout(config.r...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `attn_weights`

Occurrences: 49

Context: ...query, key, value, attention_mask, **kwargs):     attn_weights = torch.matmul(query, key.transpose(-1, -2))     ...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `auto_docstring`

Occurrences: 5

Context: ...onv1D from ...utils import (     ModelOutput,     auto_docstring,     logging, ) from .configuration_decision_tran...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `base_model_prefix`

Occurrences: 2

Context: ...Model):     config: DecisionTransformerConfig     base_model_prefix = "transformer"     supports_gradient_checkpointi...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `batch_size`

Occurrences: 21

Context: ...= input_ids.view(-1, input_shape[-1])             batch_size = input_ids.shape[0]         elif inputs_embeds i...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `c_attn`

Occurrences: 4

Context: ...     if self.is_cross_attention:             self.c_attn = Conv1D(2 * self.embed_dim, self.embed_dim)     ...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `c_fc`

Occurrences: 2

Context: ...      embed_dim = config.hidden_size         self.c_fc = Conv1D(intermediate_size, embed_dim)         se...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `c_proj`

Occurrences: 5

Context: ...(3 * self.embed_dim, self.embed_dim)         self.c_proj = Conv1D(self.embed_dim, self.embed_dim)         ...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `cache`

Occurrences: 3

Context: ... can subsequently re-use all key/value_layer from cache                     curr_past_key_values = past_k...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `cache_position`

Occurrences: 13

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `causal_mask`

Occurrences: 6

Context: ...key_length = query.size(-2), key.size(-2)         causal_mask = module.bias[:, :, key_length - query_length : k...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...h DecisionTransformer model."""  import math from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `configuration_decision_transformer`

Occurrences: 1

Context: ...lOutput,     auto_docstring,     logging, ) from .configuration_decision_transformer import DecisionTransformerConfig   logger = loggi...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `cross_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.cross_attention_cache                 else:                     curr_pa...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `cross_attentions`

Occurrences: 1

Context: ...      attentions=all_self_attentions,             cross_attentions=all_cross_attentions,         )   @dataclass @aut...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `cross_attn_output`

Occurrences: 2

Context: ...s = self.ln_cross_attn(hidden_states)             cross_attn_output, cross_attn_weights = self.crossattention(       ...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `cross_attn_weights`

Occurrences: 2

Context: ...ttn(hidden_states)             cross_attn_output, cross_attn_weights = self.crossattention(                 hidden_sta...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `curr_past_key_values`

Occurrences: 6

Context: ...ll key/value_layer from cache                     curr_past_key_values = past_key_values.cross_attention_cache          ...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...ions,         )   @dataclass @auto_docstring(     custom_intro="""     Base class for model's outputs that also ...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `decision_transformer`

Occurrences: 1

Context: ...ecisionTransformerConfig     base_model_prefix = "decision_transformer"     main_input_name = "states"     supports_grad...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...opied from transformers.models.gpt2.modeling_gpt2.eager_attention_forward def eager_attention_forward(module, query, key, v...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `embd_pdrop`

Occurrences: 1

Context: ...embed_dim)          self.drop = nn.Dropout(config.embd_pdrop)         self.h = nn.ModuleList(             [Dec...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `embed_action`

Occurrences: 2

Context: ...onfig.state_dim, config.hidden_size)         self.embed_action = torch.nn.Linear(config.act_dim, config.hidden_s...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `embed_dim`

Occurrences: 22

Context: ...rch.tensor(-1e4), persistent=False)          self.embed_dim = config.hidden_size         self.num_heads = con...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `embed_ln`

Occurrences: 2

Context: ...config.act_dim, config.hidden_size)          self.embed_ln = nn.LayerNorm(config.hidden_size)          # not...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `embed_return`

Occurrences: 2

Context: ...nfig.max_ep_len, config.hidden_size)         self.embed_return = torch.nn.Linear(1, config.hidden_size)         ...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `embed_state`

Occurrences: 2

Context: ...rch.nn.Linear(1, config.hidden_size)         self.embed_state = torch.nn.Linear(config.state_dim, config.hidden...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `embed_timestep`

Occurrences: 2

Context: ...ecisionTransformerGPT2Model(config)          self.embed_timestep = nn.Embedding(config.max_ep_len, config.hidden_s...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `encoder_attention_mask`

Occurrences: 13

Context: ...en_states: Optional[torch.Tensor] = None,         encoder_attention_mask: Optional[torch.FloatTensor] = None,         outp...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `encoder_batch_size`

Occurrences: 2

Context: ...nd encoder_hidden_states is not None:             encoder_batch_size, encoder_sequence_length, _ = encoder_hidden_stat...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `encoder_hidden_shape`

Occurrences: 2

Context: ...gth, _ = encoder_hidden_states.size()             encoder_hidden_shape = (encoder_batch_size, encoder_sequence_length)  ...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `encoder_hidden_states`

Occurrences: 13

Context: ...mask: Optional[torch.FloatTensor] = None,         encoder_hidden_states: Optional[torch.Tensor] = None,         encoder_a...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ...(not word indices as in NLP) to the model         encoder_outputs = self.encoder(             inputs_embeds=stacked...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `encoder_sequence_length`

Occurrences: 2

Context: ...ates is not None:             encoder_batch_size, encoder_sequence_length, _ = encoder_hidden_states.size()             enc...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `episode_length`

Occurrences: 5

Context: ...tates (`torch.FloatTensor` of shape `(batch_size, episode_length, state_dim)`):             The states for each st...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `feed_forward_hidden_states`

Occurrences: 2

Context: ... hidden_states = self.ln_2(hidden_states)         feed_forward_hidden_states = self.mlp(hidden_states)         # residual conn...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `forward`

Occurrences: 6

Context: ...        return attn_output, attn_weights      def forward(         self,         hidden_states: Optional[tu...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `from`

Occurrences: 23

Context: ...yTorch DecisionTransformer model."""  import math from collections.abc import Callable from dataclasses ...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...>> state = env.reset()         >>> states = torch.from_numpy(state).reshape(1, 1, state_dim).to(device=device,...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...rch          >>> model = DecisionTransformerModel.from_pretrained("edbeeching/decision-transformer-gym-hopper-mediu...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `from_seq_length`

Occurrences: 1

Context: ... # So we can broadcast to [batch_size, num_heads, from_seq_length, to_seq_length]             # this attention mask...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.wte      def set_input...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...port DecisionTransformerConfig   logger = logging.get_logger(__name__)   # Copied from transformers.models.gpt...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `gpt_model`

Occurrences: 1

Context: ...b.com/NVIDIA/Megatron-LM/blob/main/megatron/model/gpt_model.py         if isinstance(module, PreTrainedModel)...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `gradient_checkpointing`

Occurrences: 3

Context: ...dim, eps=config.layer_norm_epsilon)          self.gradient_checkpointing = False          # Initialize weights and apply f...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `head_dim`

Occurrences: 5

Context: ...m_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.num_heads         self.s...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `hidden_size`

Occurrences: 21

Context: ...ersistent=False)          self.embed_dim = config.hidden_size         self.num_heads = config.num_attention_hea...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `hidden_states`

Occurrences: 49

Context: ...n_weights      def forward(         self,         hidden_states: Optional[tuple[torch.FloatTensor]],         past...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `initialization`

Occurrences: 4

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_decision_transformer.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...        init.normal_(p, mean=0.0, std=self.config.initializer_range / math.sqrt(2 * self.config.n_layer))   class Dec...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `inner_dim`

Occurrences: 2

Context: ...         hidden_size = config.hidden_size         inner_dim = config.n_inner if config.n_inner is not None el...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `input_ids`

Occurrences: 13

Context: ...mbeddings      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `input_shape`

Occurrences: 5

Context: ...ntion_mask(input_ids, attention_mask)             input_shape = input_ids.size()             input_ids = input_...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `inputs_embeds`

Occurrences: 14

Context: ...n_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         enco...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `intermediate_size`

Occurrences: 3

Context: ...sformerGPT2MLP(nn.Module):     def __init__(self, intermediate_size, config):         super().__init__()         embe...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `invert_attention_mask`

Occurrences: 1

Context: ...device)             encoder_attention_mask = self.invert_attention_mask(encoder_attention_mask)         else:            ...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...out = nn.Dropout(config.resid_pdrop)         self.is_causal = not is_cross_attention      def _upcast_and_reo...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `is_cross_attention`

Occurrences: 16

Context: ... / float(module.layer_idx + 1)      if not module.is_cross_attention:         # if only "normal" attention layer imple...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `is_updated`

Occurrences: 5

Context: ...key_values, EncoderDecoderCache):                 is_updated = past_key_values.is_updated.get(self.layer_idx) ...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `k_seq_len`

Occurrences: 4

Context: ...heads, q_seq_len, dk = query.size()         _, _, k_seq_len, _ = key.size()          # Preallocate attn_weigh...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `key_length`

Occurrences: 8

Context: ...ayer implements causal mask         query_length, key_length = query.size(-2), key.size(-2)         causal_mas...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `key_states`

Occurrences: 13

Context: ...alues is not None and is_updated:                 key_states = curr_past_key_values.layers[self.layer_idx].key...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `last_hidden_state`

Occurrences: 4

Context: ...odelOutputWithPastAndCrossAttentions(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `layer_idx`

Occurrences: 16

Context: ...       attn_weights = attn_weights / float(module.layer_idx + 1)      if not module.is_cross_attention:      ...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 4

Context: ... self.ln_1 = nn.LayerNorm(hidden_size, eps=config.layer_norm_epsilon)         self.attn = DecisionTransformerGPT2Atten...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `ln_cross_attn`

Occurrences: 2

Context: ...ayer_idx=layer_idx             )             self.ln_cross_attn = nn.LayerNorm(hidden_size, eps=config.layer_norm...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `ln_f`

Occurrences: 2

Context: ...config.num_hidden_layers)]         )         self.ln_f = nn.LayerNorm(self.embed_dim, eps=config.layer_n...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...   base_model_prefix = "decision_transformer"     main_input_name = "states"     supports_gradient_checkpointing = ...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `mask_value`

Occurrences: 8

Context: ...- query_length : key_length, :key_length]         mask_value = torch.finfo(attn_weights.dtype).min         # N...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `masked_bias`

Occurrences: 1

Context: ...nt=False,         )         self.register_buffer("masked_bias", torch.tensor(-1e4), persistent=False)          ...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `math`

Occurrences: 2

Context: ... """PyTorch DecisionTransformer model."""  import math from collections.abc import Callable from datacla...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `max_ep_len`

Occurrences: 1

Context: ...        self.embed_timestep = nn.Embedding(config.max_ep_len, config.hidden_size)         self.embed_return = ...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...lf.config = config         max_positions = config.max_position_embeddings         self.register_buffer(             "bias",...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `max_positions`

Occurrences: 5

Context: ...).__init__()         self.config = config         max_positions = config.max_position_embeddings         self.reg...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ... Cache, DynamicCache, EncoderDecoderCache from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWithPastAndCrossAttentions ...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...BaseModelOutputWithPastAndCrossAttentions from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `modeling_whisper`

Occurrences: 1

Context: ...d on pattern from src/transformers/models/whisper/modeling_whisper.py::WhisperDecoder and similar addition in GPT2Mo...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `n_inner`

Occurrences: 2

Context: ...e = config.hidden_size         inner_dim = config.n_inner if config.n_inner is not None else 4 * hidden_siz...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `n_layer`

Occurrences: 1

Context: ...fig.initializer_range / math.sqrt(2 * self.config.n_layer))   class DecisionTransformerGPT2Model(DecisionTr...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `named_parameters`

Occurrences: 1

Context: ...eTrainedModel):             for name, p in module.named_parameters():                 if "c_proj" in name and "weigh...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `new_embeddings`

Occurrences: 2

Context: ...turn self.wte      def set_input_embeddings(self, new_embeddings):         self.wte = new_embeddings      def forw...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...  super().__init__(*inputs, **kwargs)      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...onfig.hidden_size         self.num_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.nu...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `num_heads`

Occurrences: 11

Context: ... self.embed_dim = config.hidden_size         self.num_heads = config.num_attention_heads         self.head_di...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...2Block(config, layer_idx=i) for i in range(config.num_hidden_layers)]         )         self.ln_f = nn.LayerNorm(self...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `observation_space`

Occurrences: 1

Context: ...gym.make("Hopper-v3")         >>> state_dim = env.observation_space.shape[0]         >>> act_dim = env.action_space.s...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `output_attentions`

Occurrences: 24

Context: ...mask: Optional[torch.FloatTensor] = None,         output_attentions: Optional[bool] = False,         **kwargs,     ) ...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `output_hidden_states`

Occurrences: 14

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `output_shape`

Occurrences: 2

Context: ...hidden_states = self.drop(hidden_states)          output_shape = (-1,) + input_shape[1:] + (hidden_states.size(-...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `past_key_values`

Occurrences: 30

Context: ...ates: Optional[tuple[torch.FloatTensor]],         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `position_embeds`

Occurrences: 2

Context: ...      inputs_embeds = self.wte(input_ids)         position_embeds = self.wpe(position_ids)         hidden_states = ...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `position_ids`

Occurrences: 5

Context: ...e_ids: Optional[torch.LongTensor] = None,         position_ids: Optional[torch.LongTensor] = None,         input...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `predict_action`

Occurrences: 2

Context: ...onfig.hidden_size, config.state_dim)         self.predict_action = nn.Sequential(             *([nn.Linear(config....

[View in documentation](modeling_decision_transformer.py_docs.md)

### `predict_return`

Occurrences: 2

Context: ...nfig.action_tanh else []))         )         self.predict_return = torch.nn.Linear(config.hidden_size, 1)         ...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `predict_state`

Occurrences: 2

Context: ...dict states or returns for the paper         self.predict_state = torch.nn.Linear(config.hidden_size, config.stat...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...pytorch_utils import Conv1D from ...utils import (     ModelOut...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `q_attn`

Occurrences: 4

Context: ... self.embed_dim, self.embed_dim)             self.q_attn = Conv1D(self.embed_dim, self.embed_dim)         ...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `q_seq_len`

Occurrences: 4

Context: ...ling -- from Megatron-LM)         bsz, num_heads, q_seq_len, dk = query.size()         _, _, k_seq_len, _ = k...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `query_length`

Occurrences: 4

Context: ...l" attention layer implements causal mask         query_length, key_length = query.size(-2), key.size(-2)       ...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `query_states`

Occurrences: 7

Context: ..._attention=True)`."                 )             query_states = self.q_attn(hidden_states)             attentio...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...ons = config.max_position_embeddings         self.register_buffer(             "bias",             torch.tril(torch...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `reorder_and_upcast_attn`

Occurrences: 3

Context: ...x         self.layer_idx = layer_idx         self.reorder_and_upcast_attn = config.reorder_and_upcast_attn          if self...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `resid_dropout`

Occurrences: 2

Context: ...pout = nn.Dropout(config.attn_pdrop)         self.resid_dropout = nn.Dropout(config.resid_pdrop)         self.is_...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `resid_pdrop`

Occurrences: 2

Context: ...p)         self.resid_dropout = nn.Dropout(config.resid_pdrop)         self.is_causal = not is_cross_attention ...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `return_dict`

Occurrences: 13

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,     ) -> Union[tuple, Bas...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `return_preds`

Occurrences: 7

Context: ...tion_dim)`):         Model action predictions     return_preds (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `returns_embeddings`

Occurrences: 4

Context: ...n_embeddings = self.embed_action(actions)         returns_embeddings = self.embed_return(returns_to_go)         time_e...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `returns_to_go`

Occurrences: 4

Context: ...ards: Optional[torch.FloatTensor] = None,         returns_to_go: Optional[torch.FloatTensor] = None,         time...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `scale_attn_by_inverse_layer_idx`

Occurrences: 4

Context: ...     # Layer-wise attention scaling     if module.scale_attn_by_inverse_layer_idx:         attn_weights = attn_weights / float(modu...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `scale_attn_weights`

Occurrences: 4

Context: ...tmul(query, key.transpose(-1, -2))      if module.scale_attn_weights:         attn_weights = attn_weights / torch.full...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `scale_factor`

Occurrences: 4

Context: ...y.device)          # Compute Scale Factor         scale_factor = 1.0         if self.scale_attn_weights:        ...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `self_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.self_attention_cache             else:                 curr_past_key_v...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...s = self.ln_1(hidden_states)         attn_output, self_attn_weights = self.attn(             hidden_states,          ...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `seq_length`

Occurrences: 7

Context: ... to make broadcastable to [batch_size, num_heads, seq_length, seq_length]         if self.config.add_cross_att...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `sequence_length`

Occurrences: 3

Context: ...preds (`torch.FloatTensor` of shape `(batch_size, sequence_length, state_dim)`):         Environment state predicti...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...mbeddings(self):         return self.wte      def set_input_embeddings(self, new_embeddings):         self.wte = new_emb...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `shape_kv`

Occurrences: 6

Context: ...es).split(self.split_size, dim=2)                 shape_kv = (*key_states.shape[:-1], -1, self.head_dim)    ...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `shape_q`

Occurrences: 2

Context: ...ue_states.view(shape_kv).transpose(1, 2)          shape_q = (*query_states.shape[:-1], -1, self.head_dim)  ...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `split_size`

Occurrences: 3

Context: ...m = self.embed_dim // self.num_heads         self.split_size = self.embed_dim         if self.head_dim * self....

[View in documentation](modeling_decision_transformer.py_docs.md)

### `stacked_attention_mask`

Occurrences: 3

Context: ... stacked inputs, have to stack it as well         stacked_attention_mask = (             torch.stack((attention_mask, atte...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `stacked_inputs`

Occurrences: 5

Context: ...essive sense since states predict actions         stacked_inputs = (             torch.stack((returns_embeddings, ...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `state_dim`

Occurrences: 6

Context: ...atTensor` of shape `(batch_size, sequence_length, state_dim)`):         Environment state predictions     act...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `state_embeddings`

Occurrences: 4

Context: ...embed each modality with a different head         state_embeddings = self.embed_state(states)         action_embeddi...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `state_preds`

Occurrences: 7

Context: ...isionTransformerOutput(ModelOutput):     r"""     state_preds (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 2

Context: ...rConfig     base_model_prefix = "transformer"     supports_gradient_checkpointing = True      _can_compile_fullgraph = False      d...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `target_return`

Occurrences: 2

Context: ..., device=device, dtype=torch.float32)         >>> target_return = torch.tensor(TARGET_RETURN, dtype=torch.float32...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `time_embeddings`

Occurrences: 4

Context: ...ddings = self.embed_return(returns_to_go)         time_embeddings = self.embed_timestep(timesteps)          # time ...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `to_seq_length`

Occurrences: 2

Context: ... mask.             # Sizes are [batch_size, 1, 1, to_seq_length]             # So we can broadcast to [batch_size...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `token_type_embeds`

Occurrences: 2

Context: ...       if token_type_ids is not None:             token_type_embeds = self.wte(token_type_ids)             hidden_sta...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `token_type_ids`

Occurrences: 6

Context: ...mask: Optional[torch.FloatTensor] = None,         token_type_ids: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `torch`

Occurrences: 98

Context: ...aclass from typing import Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.gpt2.modeling_gpt2.eager_attention_forward...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `transformers.models.gpt2.modeling_gpt2.GPT2Attention`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.gpt2.modeling_gpt2.GPT2Attention with GPT2->DecisionTransformerGPT2 class Decision...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `transformers.models.gpt2.modeling_gpt2.GPT2Block`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.gpt2.modeling_gpt2.GPT2Block with GPT2->DecisionTransformerGPT2 class Decision...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `transformers.models.gpt2.modeling_gpt2.GPT2MLP`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.gpt2.modeling_gpt2.GPT2MLP with GPT2->DecisionTransformerGPT2 class Decision...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `transformers.models.gpt2.modeling_gpt2.eager_attention_forward`

Occurrences: 1

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.gpt2.modeling_gpt2.eager_attention_forward def eager_attention_forward(module, query, key, v...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `use_cache`

Occurrences: 16

Context: ...mask: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = False,         output_attention...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if input_ids is not None and inputs_embe...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `using_eager`

Occurrences: 2

Context: ...values.is_updated[self.layer_idx] = True          using_eager = self.config._attn_implementation == "eager"    ...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ... generated id, we can subsequently re-use all key/value_layer from cache                     curr_past_key_valu...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `value_states`

Occurrences: 11

Context: ...alues.layers[self.layer_idx].keys                 value_states = curr_past_key_values.layers[self.layer_idx].val...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...dden_size          self.wte = nn.Embedding(config.vocab_size, self.embed_dim)         self.wpe = nn.Embedding(...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...     elif input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             input_shap...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...             if use_cache:                 logger.warning_once(                     "`use_cache=True` is incompa...

[View in documentation](modeling_decision_transformer.py_docs.md)

### `with`

Occurrences: 12

Context: ... # you may not use this file except in compliance with the License. # You may obtain a copy of the Licen...

[View in documentation](modeling_decision_transformer.py_docs.md)

