# Keywords: modular_gpt_neox.py

**File**: `src/transformers/models/gpt_neox/modular_gpt_neox.py`
**Keywords extracted**: 179

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ... from torch import nn  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modular_gpt_neox.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...ClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modular_gpt_neox.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, GPTNeoXForCausalLM, GPTNeoXConfig         >>> im...

[View in documentation](modular_gpt_neox.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 7

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutputWithPast,     CausalLMOutputWithPast,     QuestionAnswerin...

[View in documentation](modular_gpt_neox.py_docs.md)

### `Cache`

Occurrences: 8

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modular_gpt_neox.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modular_gpt_neox.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modular_gpt_neox.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 3

Context: ...ask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpoint...

[View in documentation](modular_gpt_neox.py_docs.md)

### `FloatTensor`

Occurrences: 14

Context: ...rward(         self,         hidden_states: torch.FloatTensor,         attention_mask: torch.FloatTensor,      ...

[View in documentation](modular_gpt_neox.py_docs.md)

### `GPTNeoXAttention`

Occurrences: 2

Context: ...s()      return attn_output, attn_weights   class GPTNeoXAttention(nn.Module):     def __init__(self, config, layer_...

[View in documentation](modular_gpt_neox.py_docs.md)

### `GPTNeoXConfig`

Occurrences: 4

Context: ..., rotate_half from .configuration_gpt_neox import GPTNeoXConfig   logger = logging.get_logger(__name__)   class G...

[View in documentation](modular_gpt_neox.py_docs.md)

### `GPTNeoXForCausalLM`

Occurrences: 4

Context: ... head on top for CLM fine-tuning.     """ ) class GPTNeoXForCausalLM(GPTNeoXPreTrainedModel, GenerationMixin):     _ti...

[View in documentation](modular_gpt_neox.py_docs.md)

### `GPTNeoXForQuestionAnswering`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class GPTNeoXForQuestionAnswering(GPTNeoXPreTrainedModel):     def __init__(self, c...

[View in documentation](modular_gpt_neox.py_docs.md)

### `GPTNeoXForSequenceClassification`

Occurrences: 3

Context: ...classification head on top (linear layer).      [`GPTNeoXForSequenceClassification`] uses the last token in order to do the classifi...

[View in documentation](modular_gpt_neox.py_docs.md)

### `GPTNeoXForTokenClassification`

Occurrences: 2

Context: ... attentions=outputs.attentions,         )   class GPTNeoXForTokenClassification(GPTNeoXPreTrainedModel):     def __init__(self, c...

[View in documentation](modular_gpt_neox.py_docs.md)

### `GPTNeoXLayer`

Occurrences: 4

Context: ...         return attn_output, attn_weights   class GPTNeoXLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modular_gpt_neox.py_docs.md)

### `GPTNeoXMLP`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class GPTNeoXMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modular_gpt_neox.py_docs.md)

### `GPTNeoXModel`

Occurrences: 6

Context: ...NG = None  # Will be picked up by modular   class GPTNeoXModel(LlamaModel):     def __init__(self, config):     ...

[View in documentation](modular_gpt_neox.py_docs.md)

### `GPTNeoXPreTrainedModel`

Occurrences: 6

Context: ...= (attn_weights,)          return outputs   class GPTNeoXPreTrainedModel(LlamaPreTrainedModel):     base_model_prefix = "g...

[View in documentation](modular_gpt_neox.py_docs.md)

### `GPTNeoXRotaryEmbedding`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class GPTNeoXRotaryEmbedding(LlamaRotaryEmbedding):     @staticmethod     def ...

[View in documentation](modular_gpt_neox.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...masking_utils import create_causal_mask f...

[View in documentation](modular_gpt_neox.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modular_gpt_neox.py_docs.md)

### `LayerNorm`

Occurrences: 3

Context: ...rallel_residual         self.input_layernorm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)   ...

[View in documentation](modular_gpt_neox.py_docs.md)

### `LlamaModel`

Occurrences: 2

Context: ...tuple, logging from ..llama.modeling_llama import LlamaModel, LlamaPreTrainedModel, LlamaRotaryEmbedding, rota...

[View in documentation](modular_gpt_neox.py_docs.md)

### `LlamaPreTrainedModel`

Occurrences: 2

Context: ...ng from ..llama.modeling_llama import LlamaModel, LlamaPreTrainedModel, LlamaRotaryEmbedding, rotate_half from .configur...

[View in documentation](modular_gpt_neox.py_docs.md)

### `LlamaRotaryEmbedding`

Occurrences: 2

Context: ...ng_llama import LlamaModel, LlamaPreTrainedModel, LlamaRotaryEmbedding, rotate_half from .configuration_gpt_neox import ...

[View in documentation](modular_gpt_neox.py_docs.md)

### `LongTensor`

Occurrences: 25

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         position_embeddings: Optional[tu...

[View in documentation](modular_gpt_neox.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...t(config.hidden_dropout)         self.layers = nn.ModuleList([GPTNeoXLayer(config, i) for i in range(config.nu...

[View in documentation](modular_gpt_neox.py_docs.md)

### `Optional`

Occurrences: 62

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modular_gpt_neox.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modular_gpt_neox.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_gpt_neox.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 3

Context: ...elOutputWithPast,     CausalLMOutputWithPast,     QuestionAnsweringModelOutput,     SequenceClassifierOutputWithPast,     TokenC...

[View in documentation](modular_gpt_neox.py_docs.md)

### `SequenceClassifierOutputWithPast`

Occurrences: 3

Context: ...utWithPast,     QuestionAnsweringModelOutput,     SequenceClassifierOutputWithPast,     TokenClassifierOutput, ) from ...modeling_ut...

[View in documentation](modular_gpt_neox.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...Output,     SequenceClassifierOutputWithPast,     TokenClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FU...

[View in documentation](modular_gpt_neox.py_docs.md)

### `TransformersKwargs`

Occurrences: 3

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ....

[View in documentation](modular_gpt_neox.py_docs.md)

### `Unpack`

Occurrences: 5

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modular_gpt_neox.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modular_gpt_neox.py_docs.md)

### `__init__`

Occurrences: 16

Context: ...(__name__)   class GPTNeoXMLP(nn.Module):     def __init__(self, config):         super().__init__()        ...

[View in documentation](modular_gpt_neox.py_docs.md)

### `all_attentions`

Occurrences: 4

Context: ...idden_states, position_ids=position_ids)          all_attentions = () if output_attentions else None         all_h...

[View in documentation](modular_gpt_neox.py_docs.md)

### `all_hidden_states`

Occurrences: 6

Context: ...tions = () if output_attentions else None         all_hidden_states = () if output_hidden_states else None         fo...

[View in documentation](modular_gpt_neox.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ...)         return inv_freq, attention_factor   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modular_gpt_neox.py_docs.md)

### `attention_bias`

Occurrences: 2

Context: ....hidden_size, 3 * config.hidden_size, bias=config.attention_bias)         self.dense = nn.Linear(config.hidden_siz...

[View in documentation](modular_gpt_neox.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...n_size // config.num_attention_heads         self.attention_dropout = config.attention_dropout         self.rotary_nd...

[View in documentation](modular_gpt_neox.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ... = int(head_dim * partial_rotary_factor)          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modular_gpt_neox.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_gpt_neox.py_docs.md)

### `attention_mask`

Occurrences: 24

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: torch.Tensor,     scaling: float,     dropout: f...

[View in documentation](modular_gpt_neox.py_docs.md)

### `attn_output`

Occurrences: 18

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value)      # Reshap...

[View in documentation](modular_gpt_neox.py_docs.md)

### `attn_weights`

Occurrences: 13

Context: ...t,     dropout: float = 0.0,     **kwargs, ):     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modular_gpt_neox.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ..llama.modeling_...

[View in documentation](modular_gpt_neox.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...GPTNeoXPreTrainedModel(LlamaPreTrainedModel):     base_model_prefix = "gpt_neox"     _no_split_modules = ["GPTNeoXLay...

[View in documentation](modular_gpt_neox.py_docs.md)

### `batch_size`

Occurrences: 9

Context: ...sition_ids] and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k...

[View in documentation](modular_gpt_neox.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ...es         if layer_past is not None:             cache_kwargs = {                 "sin": sin,                 "...

[View in documentation](modular_gpt_neox.py_docs.md)

### `cache_position`

Occurrences: 17

Context: ...      layer_past: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modular_gpt_neox.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...ort nn  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modular_gpt_neox.py_docs.md)

### `can_return_tuple`

Occurrences: 5

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ..llama.modeling_llama import Llama...

[View in documentation](modular_gpt_neox.py_docs.md)

### `causal_mask`

Occurrences: 4

Context: ... # no matter the length, we just slice it         causal_mask = attention_mask[:, :, :, : key.shape[-2]]       ...

[View in documentation](modular_gpt_neox.py_docs.md)

### `classifier_dropout`

Occurrences: 1

Context: ...(config)         self.dropout = nn.Dropout(config.classifier_dropout)         self.classifier = nn.Linear(config.hidde...

[View in documentation](modular_gpt_neox.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modular_gpt_neox.py_docs.md)

### `colwise_rep`

Occurrences: 1

Context: ...x.embed_in.weight"}     _tp_plan = {"embed_out": "colwise_rep"}     _pp_plan = {"embed_out": (["hidden_states"]...

[View in documentation](modular_gpt_neox.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 1

Context: ...(LlamaRotaryEmbedding):     @staticmethod     def compute_default_rope_parameters(         config: Optional[GPTNeoXConfig] = None, ...

[View in documentation](modular_gpt_neox.py_docs.md)

### `configuration_gpt_neox`

Occurrences: 1

Context: ...nedModel, LlamaRotaryEmbedding, rotate_half from .configuration_gpt_neox import GPTNeoXConfig   logger = logging.get_logge...

[View in documentation](modular_gpt_neox.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...port GenerationMixin from ...masking_utils import create_causal_mask from ...modeling_flash_attention_utils import Fla...

[View in documentation](modular_gpt_neox.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...=all_attentions,         )   @auto_docstring(     custom_intro="""     GPTNeoX Model with a `language modeling` ...

[View in documentation](modular_gpt_neox.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ..._pass], dim=-1)     return q_embed, k_embed   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modular_gpt_neox.py_docs.md)

### `emb_dropout`

Occurrences: 2

Context: ...nfig.vocab_size, config.hidden_size)         self.emb_dropout = nn.Dropout(config.hidden_dropout)         self....

[View in documentation](modular_gpt_neox.py_docs.md)

### `embed_in`

Occurrences: 5

Context: ...onfig)         self.config = config          self.embed_in = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modular_gpt_neox.py_docs.md)

### `embed_out`

Occurrences: 7

Context: ...del, GenerationMixin):     _tied_weights_keys = {"embed_out.weight": "gpt_neox.embed_in.weight"}     _tp_plan...

[View in documentation](modular_gpt_neox.py_docs.md)

### `end_logits`

Occurrences: 6

Context: ...qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         start_logits = ...

[View in documentation](modular_gpt_neox.py_docs.md)

### `end_positions`

Occurrences: 3

Context: ...tions: Optional[torch.LongTensor] = None,         end_positions: Optional[torch.LongTensor] = None,         outpu...

[View in documentation](modular_gpt_neox.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...in range(config.num_hidden_layers)])         self.final_layer_norm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modular_gpt_neox.py_docs.md)

### `forward`

Occurrences: 8

Context: ...    self.act = ACT2FN[config.hidden_act]      def forward(self, hidden_states):         hidden_states = sel...

[View in documentation](modular_gpt_neox.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...port torch          >>> tokenizer = AutoTokenizer.from_pretrained("EleutherAI/gpt-neox-20b")         >>> config = G...

[View in documentation](modular_gpt_neox.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embed_in      def set_...

[View in documentation](modular_gpt_neox.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._gpt_neox import GPTNeoXConfig   logger = logging.get_logger(__name__)   class GPTNeoXMLP(nn.Module):     def ...

[View in documentation](modular_gpt_neox.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_output_embeddings(self):         return self.embed_out      def set...

[View in documentation](modular_gpt_neox.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modular_gpt_neox.py_docs.md)

### `gpt_neox`

Occurrences: 10

Context: ...l(LlamaPreTrainedModel):     base_model_prefix = "gpt_neox"     _no_split_modules = ["GPTNeoXLayer"]     _ke...

[View in documentation](modular_gpt_neox.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...PTNeoXRotaryEmbedding(config=config)         self.gradient_checkpointing = False          # Initialize weights and apply f...

[View in documentation](modular_gpt_neox.py_docs.md)

### `head_dim`

Occurrences: 6

Context: ...ttr(config, "partial_rotary_factor", 1.0)         head_dim = getattr(config, "head_dim", None) or config.hid...

[View in documentation](modular_gpt_neox.py_docs.md)

### `head_size`

Occurrences: 4

Context: ...nit__()         self.config = config         self.head_size = config.hidden_size // config.num_attention_head...

[View in documentation](modular_gpt_neox.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...fig.hidden_size)         self.act = ACT2FN[config.hidden_act]      def forward(self, hidden_states):         h...

[View in documentation](modular_gpt_neox.py_docs.md)

### `hidden_dropout`

Occurrences: 3

Context: ...  self.post_attention_dropout = nn.Dropout(config.hidden_dropout)         self.post_mlp_dropout = nn.Dropout(confi...

[View in documentation](modular_gpt_neox.py_docs.md)

### `hidden_shape`

Occurrences: 2

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, 3 * self.head_size)         ...

[View in documentation](modular_gpt_neox.py_docs.md)

### `hidden_size`

Occurrences: 16

Context: ..._()         self.dense_h_to_4h = nn.Linear(config.hidden_size, config.intermediate_size)         self.dense_4h_...

[View in documentation](modular_gpt_neox.py_docs.md)

### `hidden_states`

Occurrences: 46

Context: ... ACT2FN[config.hidden_act]      def forward(self, hidden_states):         hidden_states = self.dense_h_to_4h(hidd...

[View in documentation](modular_gpt_neox.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...mask(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modular_gpt_neox.py_docs.md)

### `input_ids`

Occurrences: 17

Context: ...n = value      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modular_gpt_neox.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...idual = config.use_parallel_residual         self.input_layernorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modular_gpt_neox.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...rgs: Unpack[FlashAttentionKwargs],     ):         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modular_gpt_neox.py_docs.md)

### `inputs_embeds`

Occurrences: 24

Context: ...n_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         past...

[View in documentation](modular_gpt_neox.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...se_h_to_4h = nn.Linear(config.hidden_size, config.intermediate_size)         self.dense_4h_to_h = nn.Linear(config.in...

[View in documentation](modular_gpt_neox.py_docs.md)

### `inv_freq`

Occurrences: 2

Context: ...        # Compute the inverse frequencies         inv_freq = 1.0 / (             base ** (torch.arange(0, di...

[View in documentation](modular_gpt_neox.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ... self.scaling = self.head_size**-0.5         self.is_causal = True         self.layer_idx = layer_idx        ...

[View in documentation](modular_gpt_neox.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...ned("EleutherAI/gpt-neox-20b")         >>> config.is_decoder = True         >>> model = GPTNeoXForCausalLM.fro...

[View in documentation](modular_gpt_neox.py_docs.md)

### `k_embed`

Occurrences: 4

Context: ... = (q_rot * cos) + (rotate_half(q_rot) * sin)     k_embed = (k_rot * cos) + (rotate_half(k_rot) * sin)     ...

[View in documentation](modular_gpt_neox.py_docs.md)

### `k_pass`

Occurrences: 2

Context: ......, :rotary_dim], q[..., rotary_dim:]     k_rot, k_pass = k[..., :rotary_dim], k[..., rotary_dim:]      #...

[View in documentation](modular_gpt_neox.py_docs.md)

### `k_rot`

Occurrences: 3

Context: ...ss = q[..., :rotary_dim], q[..., rotary_dim:]     k_rot, k_pass = k[..., :rotary_dim], k[..., rotary_dim:...

[View in documentation](modular_gpt_neox.py_docs.md)

### `key_states`

Occurrences: 6

Context: ...dden_shape).transpose(1, 2)         query_states, key_states, value_states = qkv.chunk(3, dim=-1)          cos...

[View in documentation](modular_gpt_neox.py_docs.md)

### `last_hidden_state`

Occurrences: 5

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modular_gpt_neox.py_docs.md)

### `last_non_pad_token`

Occurrences: 4

Context: ... if self.config.pad_token_id is None:             last_non_pad_token = -1         elif input_ids is not None:         ...

[View in documentation](modular_gpt_neox.py_docs.md)

### `layer_idx`

Occurrences: 6

Context: ...ention(nn.Module):     def __init__(self, config, layer_idx=None):         super().__init__()         self.co...

[View in documentation](modular_gpt_neox.py_docs.md)

### `layer_norm_eps`

Occurrences: 3

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.post_attention_layernorm = nn.Layer...

[View in documentation](modular_gpt_neox.py_docs.md)

### `layer_past`

Occurrences: 7

Context: ...       attention_mask: torch.FloatTensor,         layer_past: Optional[Cache] = None,         cache_position: ...

[View in documentation](modular_gpt_neox.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modular_gpt_neox.py_docs.md)

### `loss_function`

Occurrences: 4

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modular_gpt_neox.py_docs.md)

### `masked_bias`

Occurrences: 1

Context: ...load_unexpected = [r"attention.bias", r"attention.masked_bias"]   GPT_NEOX_START_DOCSTRING = None  # Will be pi...

[View in documentation](modular_gpt_neox.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...masking_utils import create_causal_mask from ...modeling_flash_...

[View in documentation](modular_gpt_neox.py_docs.md)

### `mlp_output`

Occurrences: 8

Context: ... # x = x + attn(ln1(x)) + mlp(ln2(x))             mlp_output = self.mlp(self.post_attention_layernorm(hidden_s...

[View in documentation](modular_gpt_neox.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modular_gpt_neox.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modular_gpt_neox.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ...docstring, can_return_tuple, logging from ..llama.modeling_llama import LlamaModel, LlamaPreTrainedModel, LlamaRot...

[View in documentation](modular_gpt_neox.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutputWithPast,     CausalL...

[View in documentation](modular_gpt_neox.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...putWithPast,     TokenClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modular_gpt_neox.py_docs.md)

### `new_embeddings`

Occurrences: 2

Context: ...lf.embed_out      def set_output_embeddings(self, new_embeddings):         self.embed_out = new_embeddings      @c...

[View in documentation](modular_gpt_neox.py_docs.md)

### `non_pad_mask`

Occurrences: 2

Context: ...ken that is not equal to pad_token_id             non_pad_mask = (input_ids != self.config.pad_token_id).to(logi...

[View in documentation](modular_gpt_neox.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ..."head_dim", None) or config.hidden_size // config.num_attention_heads         dim = int(head_dim * partial_rotary_facto...

[View in documentation](modular_gpt_neox.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...st([GPTNeoXLayer(config, i) for i in range(config.num_hidden_layers)])         self.final_layer_norm = nn.LayerNorm(c...

[View in documentation](modular_gpt_neox.py_docs.md)

### `num_labels`

Occurrences: 14

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels         self.gpt_neox = GPTNe...

[View in documentation](modular_gpt_neox.py_docs.md)

### `output_attentions`

Occurrences: 23

Context: ...      layer_past: Optional[Cache] = None,         output_attentions: Optional[bool] = False,         cache_position: ...

[View in documentation](modular_gpt_neox.py_docs.md)

### `output_hidden_states`

Occurrences: 20

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         cache_position: O...

[View in documentation](modular_gpt_neox.py_docs.md)

### `pad_token_id`

Occurrences: 6

Context: ...to know the position of the last token. If a     `pad_token_id` is defined in the configuration, it finds the la...

[View in documentation](modular_gpt_neox.py_docs.md)

### `partial_rotary_factor`

Occurrences: 3

Context: ...se = config.rope_parameters["rope_theta"]         partial_rotary_factor = getattr(config, "partial_rotary_factor", 1.0)  ...

[View in documentation](modular_gpt_neox.py_docs.md)

### `partial_rotation_size`

Occurrences: 1

Context: ...sin,                 "cos": cos,                 "partial_rotation_size": self.rotary_ndims,                 "cache_posit...

[View in documentation](modular_gpt_neox.py_docs.md)

### `past_key_values`

Occurrences: 23

Context: ...beds: Optional[torch.FloatTensor] = None,         past_key_values: Optional[Cache] = None,         use_cache: Optio...

[View in documentation](modular_gpt_neox.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modular_gpt_neox.py_docs.md)

### `pooled_logits`

Occurrences: 4

Context: ...ion with `inputs_embeds.`"             )          pooled_logits = logits[torch.arange(batch_size, device=logits.d...

[View in documentation](modular_gpt_neox.py_docs.md)

### `position_embeddings`

Occurrences: 8

Context: ...ition: Optional[torch.LongTensor] = None,         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modular_gpt_neox.py_docs.md)

### `position_ids`

Occurrences: 32

Context: ...factor   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Pos...

[View in documentation](modular_gpt_neox.py_docs.md)

### `post_attention_dropout`

Occurrences: 2

Context: ...den_size, eps=config.layer_norm_eps)         self.post_attention_dropout = nn.Dropout(config.hidden_dropout)         self....

[View in documentation](modular_gpt_neox.py_docs.md)

### `post_attention_layernorm`

Occurrences: 3

Context: ...den_size, eps=config.layer_norm_eps)         self.post_attention_layernorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modular_gpt_neox.py_docs.md)

### `post_init`

Occurrences: 5

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modular_gpt_neox.py_docs.md)

### `post_mlp_dropout`

Occurrences: 3

Context: ... = nn.Dropout(config.hidden_dropout)         self.post_mlp_dropout = nn.Dropout(config.hidden_dropout)         self....

[View in documentation](modular_gpt_neox.py_docs.md)

### `prediction_logits`

Occurrences: 1

Context: ...       >>> outputs = model(**inputs)          >>> prediction_logits = outputs.logits         ```"""          outputs:...

[View in documentation](modular_gpt_neox.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_gpt_neox.py_docs.md)

### `q_embed`

Occurrences: 4

Context: ...y embeddings on the first half or full tensor     q_embed = (q_rot * cos) + (rotate_half(q_rot) * sin)     ...

[View in documentation](modular_gpt_neox.py_docs.md)

### `q_pass`

Occurrences: 2

Context: ...enation     rotary_dim = cos.shape[-1]     q_rot, q_pass = q[..., :rotary_dim], q[..., rotary_dim:]     k_...

[View in documentation](modular_gpt_neox.py_docs.md)

### `q_rot`

Occurrences: 3

Context: ... concatenation     rotary_dim = cos.shape[-1]     q_rot, q_pass = q[..., :rotary_dim], q[..., rotary_dim:...

[View in documentation](modular_gpt_neox.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ...self.gpt_neox = GPTNeoXModel(config)         self.qa_outputs = nn.Linear(config.hidden_size, 2)          # Ini...

[View in documentation](modular_gpt_neox.py_docs.md)

### `query_key_value`

Occurrences: 2

Context: ...         self.layer_idx = layer_idx          self.query_key_value = nn.Linear(config.hidden_size, 3 * config.hidden...

[View in documentation](modular_gpt_neox.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...tates).view(hidden_shape).transpose(1, 2)         query_states, key_states, value_states = qkv.chunk(3, dim=-1) ...

[View in documentation](modular_gpt_neox.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...  >>> inputs = tokenizer("Hello, my dog is cute", return_tensors="pt")         >>> outputs = model(**inputs)      ...

[View in documentation](modular_gpt_neox.py_docs.md)

### `rope_parameters`

Occurrences: 1

Context: ... type of RoPE).         """         base = config.rope_parameters["rope_theta"]         partial_rotary_factor = get...

[View in documentation](modular_gpt_neox.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       """         base = config.rope_parameters["rope_theta"]         partial_rotary_factor = getattr(config,...

[View in documentation](modular_gpt_neox.py_docs.md)

### `rotary_dim`

Occurrences: 5

Context: ...p half or full tensor for later concatenation     rotary_dim = cos.shape[-1]     q_rot, q_pass = q[..., :rotar...

[View in documentation](modular_gpt_neox.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...den_size, eps=config.layer_norm_eps)         self.rotary_emb = GPTNeoXRotaryEmbedding(config=config)         s...

[View in documentation](modular_gpt_neox.py_docs.md)

### `rotary_ndims`

Occurrences: 2

Context: ...n_dropout = config.attention_dropout         self.rotary_ndims = int(self.head_size * config.rotary_pct)        ...

[View in documentation](modular_gpt_neox.py_docs.md)

### `rotary_pct`

Occurrences: 1

Context: ...  self.rotary_ndims = int(self.head_size * config.rotary_pct)         self.scaling = self.head_size**-0.5     ...

[View in documentation](modular_gpt_neox.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...odel, LlamaPreTrainedModel, LlamaRotaryEmbedding, rotate_half from .configuration_gpt_neox import GPTNeoXConfig...

[View in documentation](modular_gpt_neox.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ... device: Optional["torch.device"] = None,         seq_len: Optional[int] = None,     ) -> tuple["torch.Tens...

[View in documentation](modular_gpt_neox.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modular_gpt_neox.py_docs.md)

### `sequence_output`

Occurrences: 2

Context: ...n_states=output_hidden_states,         )          sequence_output = outputs.last_hidden_state          logits = sel...

[View in documentation](modular_gpt_neox.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...ings(self):         return self.embed_in      def set_input_embeddings(self, value):         self.embed_in = value      ...

[View in documentation](modular_gpt_neox.py_docs.md)

### `set_output_embeddings`

Occurrences: 1

Context: ...ngs(self):         return self.embed_out      def set_output_embeddings(self, new_embeddings):         self.embed_out = n...

[View in documentation](modular_gpt_neox.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modular_gpt_neox.py_docs.md)

### `start_logits`

Occurrences: 6

Context: ...logits = self.qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         sta...

[View in documentation](modular_gpt_neox.py_docs.md)

### `start_positions`

Occurrences: 3

Context: ...beds: Optional[torch.FloatTensor] = None,         start_positions: Optional[torch.LongTensor] = None,         end_p...

[View in documentation](modular_gpt_neox.py_docs.md)

### `token_indices`

Occurrences: 2

Context: ...en_id).to(logits.device, torch.int32)             token_indices = torch.arange(input_ids.shape[-1], device=logits...

[View in documentation](modular_gpt_neox.py_docs.md)

### `token_type_ids`

Occurrences: 2

Context: ...mask: Optional[torch.FloatTensor] = None,         token_type_ids: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modular_gpt_neox.py_docs.md)

### `torch`

Occurrences: 74

Context: ...llable from typing import Optional, Union  import torch from torch import nn  from ...activations import ...

[View in documentation](modular_gpt_neox.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...plementation         Args:             config ([`~transformers.PreTrainedConfig`]):                 The model co...

[View in documentation](modular_gpt_neox.py_docs.md)

### `typing`

Occurrences: 1

Context: ...from collections.abc import Callable from typing import Optional, Union  import torch from torch i...

[View in documentation](modular_gpt_neox.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modular_gpt_neox.py_docs.md)

### `use_cache`

Occurrences: 24

Context: ...n_ids: Optional[torch.LongTensor] = None,         use_cache: Optional[bool] = False,         layer_past: Opti...

[View in documentation](modular_gpt_neox.py_docs.md)

### `use_parallel_residual`

Occurrences: 3

Context: ...yer_idx):         super().__init__()         self.use_parallel_residual = config.use_parallel_residual         self.input...

[View in documentation](modular_gpt_neox.py_docs.md)

### `value_states`

Occurrences: 4

Context: ...transpose(1, 2)         query_states, key_states, value_states = qkv.chunk(3, dim=-1)          cos, sin = positi...

[View in documentation](modular_gpt_neox.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...nfig          self.embed_in = nn.Embedding(config.vocab_size, config.hidden_size)         self.emb_dropout = n...

[View in documentation](modular_gpt_neox.py_docs.md)

### `warning_once`

Occurrences: 2

Context: ...             if use_cache:                 logger.warning_once(                     "`use_cache=True` is incompa...

[View in documentation](modular_gpt_neox.py_docs.md)

