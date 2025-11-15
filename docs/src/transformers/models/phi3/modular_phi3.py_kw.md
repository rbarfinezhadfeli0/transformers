# Keywords: modular_phi3.py

**File**: `src/transformers/models/phi3/modular_phi3.py`
**Keywords extracted**: 111

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ... from torch import nn  from ...activations import ACT2FN from ...cache_utils import Cache from ...generati...

[View in documentation](modular_phi3.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...lashAttentionKwargs from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_phi3.py_docs.md)

### `Cache`

Occurrences: 3

Context: ...ivations import ACT2FN from ...cache_utils import Cache from ...generation import GenerationMixin from .....

[View in documentation](modular_phi3.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...orch Phi-3 model."""  from collections.abc import Callable from typing import Optional  import torch from to...

[View in documentation](modular_phi3.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 3

Context: ...xin from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modular_phi3.py_docs.md)

### `FloatTensor`

Occurrences: 5

Context: ..._act]      def forward(self, hidden_states: torch.FloatTensor) -> torch.FloatTensor:         up_states = self.g...

[View in documentation](modular_phi3.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ache_utils import Cache from ...generation import GenerationMixin from ...modeling_flash_attention_utils import Fla...

[View in documentation](modular_phi3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 Microsoft and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modular_phi3.py_docs.md)

### `LongTensor`

Occurrences: 3

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[FlashAttentionK...

[View in documentation](modular_phi3.py_docs.md)

### `MistralDecoderLayer`

Occurrences: 2

Context: ...ging from ..mistral.modeling_mistral import (     MistralDecoderLayer,     MistralForCausalLM,     MistralForSequenceCl...

[View in documentation](modular_phi3.py_docs.md)

### `MistralForSequenceClassification`

Occurrences: 2

Context: ... MistralDecoderLayer,     MistralForCausalLM,     MistralForSequenceClassification,     MistralForTokenClassification,     MistralPr...

[View in documentation](modular_phi3.py_docs.md)

### `MistralForTokenClassification`

Occurrences: 2

Context: ...usalLM,     MistralForSequenceClassification,     MistralForTokenClassification,     MistralPreTrainedModel,     eager_attention_...

[View in documentation](modular_phi3.py_docs.md)

### `MistralPreTrainedModel`

Occurrences: 2

Context: ...ification,     MistralForTokenClassification,     MistralPreTrainedModel,     eager_attention_forward,     rotate_half, ) ...

[View in documentation](modular_phi3.py_docs.md)

### `Optional`

Occurrences: 14

Context: ...ollections.abc import Callable from typing import Optional  import torch from torch import nn  from ...activ...

[View in documentation](modular_phi3.py_docs.md)

### `Phi3Attention`

Occurrences: 2

Context: ...ass], dim=-1)     return q_embed, k_embed   class Phi3Attention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modular_phi3.py_docs.md)

### `Phi3Config`

Occurrences: 4

Context: ...hiRotaryEmbedding from .configuration_phi3 import Phi3Config   logger = logging.get_logger(__name__)  _CHECKPO...

[View in documentation](modular_phi3.py_docs.md)

### `Phi3DecoderLayer`

Occurrences: 1

Context: ...         return attn_output, attn_weights   class Phi3DecoderLayer(MistralDecoderLayer):     def __init__(self, conf...

[View in documentation](modular_phi3.py_docs.md)

### `Phi3ForCausalLM`

Occurrences: 2

Context: ...lPreTrainedModel):     _version = "0.0.5"   class Phi3ForCausalLM(MistralForCausalLM):     def prepare_inputs_for_g...

[View in documentation](modular_phi3.py_docs.md)

### `Phi3ForSequenceClassification`

Occurrences: 2

Context: ...gs,         )         return model_inputs   class Phi3ForSequenceClassification(MistralForSequenceClassification):     pass   cla...

[View in documentation](modular_phi3.py_docs.md)

### `Phi3ForTokenClassification`

Occurrences: 2

Context: ...stralForSequenceClassification):     pass   class Phi3ForTokenClassification(MistralForTokenClassification):     pass   __all_...

[View in documentation](modular_phi3.py_docs.md)

### `Phi3MLP`

Occurrences: 2

Context: ...-instruct" _CONFIG_FOR_DOC = "Phi3Config"   class Phi3MLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modular_phi3.py_docs.md)

### `Phi3PreTrainedModel`

Occurrences: 2

Context: ...f with Llama         return hidden_states   class Phi3PreTrainedModel(MistralPreTrainedModel):     _version = "0.0.5"  ...

[View in documentation](modular_phi3.py_docs.md)

### `Phi3RotaryEmbedding`

Occurrences: 1

Context: ...         return self.down_proj(up_states)   class Phi3RotaryEmbedding(PhiRotaryEmbedding):     pass   def apply_rotary_...

[View in documentation](modular_phi3.py_docs.md)

### `PhiRotaryEmbedding`

Occurrences: 2

Context: ...    rotate_half, ) from ..phi.modeling_phi import PhiRotaryEmbedding from .configuration_phi3 import Phi3Config   logg...

[View in documentation](modular_phi3.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...missions and # limitations under the License.  """PyTorch Phi-3 model."""  from collections.abc import Call...

[View in documentation](modular_phi3.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...TENTION_FUNCTIONS from ...processing_utils import Unpack from ...utils import logging from ..mistral.model...

[View in documentation](modular_phi3.py_docs.md)

### `__init__`

Occurrences: 6

Context: ... "Phi3Config"   class Phi3MLP(nn.Module):     def __init__(self, config):         super().__init__()        ...

[View in documentation](modular_phi3.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...ize, config.hidden_size, bias=False)         self.activation_fn = ACT2FN[config.hidden_act]      def forward(self...

[View in documentation](modular_phi3.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ...taryEmbedding(PhiRotaryEmbedding):     pass   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modular_phi3.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...  self.scaling = self.head_dim**-0.5         self.attention_dropout = config.attention_dropout         self.is_causal...

[View in documentation](modular_phi3.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_phi3.py_docs.md)

### `attention_mask`

Occurrences: 8

Context: ...dings: tuple[torch.Tensor, torch.Tensor],         attention_mask: Optional[torch.Tensor],         past_key_values:...

[View in documentation](modular_phi3.py_docs.md)

### `attn_output`

Occurrences: 6

Context: ...CTIONS[self.config._attn_implementation]          attn_output, attn_weights = attention_interface(             ...

[View in documentation](modular_phi3.py_docs.md)

### `attn_weights`

Occurrences: 2

Context: ...onfig._attn_implementation]          attn_output, attn_weights = attention_interface(             self,         ...

[View in documentation](modular_phi3.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...sition_ids] and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k...

[View in documentation](modular_phi3.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modular_phi3.py_docs.md)

### `cache_position`

Occurrences: 11

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_phi3.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...ort nn  from ...activations import ACT2FN from ...cache_utils import Cache from ...generation import Generation...

[View in documentation](modular_phi3.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...er the License.  """PyTorch Phi-3 model."""  from collections.abc import Callable from typing import Optional  impo...

[View in documentation](modular_phi3.py_docs.md)

### `down_proj`

Occurrences: 2

Context: ...onfig.intermediate_size, bias=False)         self.down_proj = nn.Linear(config.intermediate_size, config.hidd...

[View in documentation](modular_phi3.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...enClassification,     MistralPreTrainedModel,     eager_attention_forward,     rotate_half, ) from ..phi.modeling_phi impor...

[View in documentation](modular_phi3.py_docs.md)

### `forward`

Occurrences: 3

Context: ...ctivation_fn = ACT2FN[config.hidden_act]      def forward(self, hidden_states: torch.FloatTensor) -> torch....

[View in documentation](modular_phi3.py_docs.md)

### `gate_up_proj`

Occurrences: 2

Context: ...it__()          self.config = config         self.gate_up_proj = nn.Linear(config.hidden_size, 2 * config.interm...

[View in documentation](modular_phi3.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...uration_phi3 import Phi3Config   logger = logging.get_logger(__name__)  _CHECKPOINT_FOR_DOC = "microsoft/Phi-3...

[View in documentation](modular_phi3.py_docs.md)

### `head_dim`

Occurrences: 13

Context: ...osition_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k have the shape [ba...

[View in documentation](modular_phi3.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...False)         self.activation_fn = ACT2FN[config.hidden_act]      def forward(self, hidden_states: torch.Floa...

[View in documentation](modular_phi3.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          qkv ...

[View in documentation](modular_phi3.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...nfig         self.gate_up_proj = nn.Linear(config.hidden_size, 2 * config.intermediate_size, bias=False)       ...

[View in documentation](modular_phi3.py_docs.md)

### `hidden_states`

Occurrences: 22

Context: ... ACT2FN[config.hidden_act]      def forward(self, hidden_states: torch.FloatTensor) -> torch.FloatTensor:        ...

[View in documentation](modular_phi3.py_docs.md)

### `input_ids`

Occurrences: 4

Context: ...pare_inputs_for_generation(         self,         input_ids,         past_key_values=None,         attention_...

[View in documentation](modular_phi3.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ...dual = hidden_states         hidden_states = self.input_layernorm(hidden_states)          hidden_states, self_attn_...

[View in documentation](modular_phi3.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ....Tensor], Optional[tuple[torch.Tensor]]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modular_phi3.py_docs.md)

### `inputs_embeds`

Occurrences: 3

Context: ...values=None,         attention_mask=None,         inputs_embeds=None,         cache_position=None,         positi...

[View in documentation](modular_phi3.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...p_proj = nn.Linear(config.hidden_size, 2 * config.intermediate_size, bias=False)         self.down_proj = nn.Linear(c...

[View in documentation](modular_phi3.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...n_dropout = config.attention_dropout         self.is_causal = True          op_size = config.num_attention_he...

[View in documentation](modular_phi3.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... (rotate_half(q_rot) * sin), q_pass], dim=-1)     k_embed = torch.cat([(k_rot * cos) + (rotate_half(k_rot) ...

[View in documentation](modular_phi3.py_docs.md)

### `k_pass`

Occurrences: 2

Context: ......, :rotary_dim], q[..., rotary_dim:]     k_rot, k_pass = k[..., :rotary_dim], k[..., rotary_dim:]      q...

[View in documentation](modular_phi3.py_docs.md)

### `k_rot`

Occurrences: 3

Context: ...ss = q[..., :rotary_dim], q[..., rotary_dim:]     k_rot, k_pass = k[..., :rotary_dim], k[..., rotary_dim:...

[View in documentation](modular_phi3.py_docs.md)

### `key_states`

Occurrences: 8

Context: ...      query_states = qkv[..., :query_pos]         key_states = qkv[..., query_pos : query_pos + self.num_key_v...

[View in documentation](modular_phi3.py_docs.md)

### `layer_idx`

Occurrences: 8

Context: ...er"""      def __init__(self, config: Phi3Config, layer_idx: Optional[int] = None):         super().__init__(...

[View in documentation](modular_phi3.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import logging from ..mistral.modeling_mistral import (     Mist...

[View in documentation](modular_phi3.py_docs.md)

### `logits_to_keep`

Occurrences: 3

Context: ...osition_ids=None,         use_cache=True,         logits_to_keep=None,         **kwargs,     ):         # Overwrit...

[View in documentation](modular_phi3.py_docs.md)

### `model_inputs`

Occurrences: 2

Context: ...:                 past_key_values = None          model_inputs = GenerationMixin.prepare_inputs_for_generation( ...

[View in documentation](modular_phi3.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_util...

[View in documentation](modular_phi3.py_docs.md)

### `modeling_mistral`

Occurrences: 1

Context: ...npack from ...utils import logging from ..mistral.modeling_mistral import (     MistralDecoderLayer,     MistralForC...

[View in documentation](modular_phi3.py_docs.md)

### `modeling_phi`

Occurrences: 1

Context: ..._attention_forward,     rotate_half, ) from ..phi.modeling_phi import PhiRotaryEmbedding from .configuration_phi...

[View in documentation](modular_phi3.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing...

[View in documentation](modular_phi3.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...(config, "head_dim", config.hidden_size // config.num_attention_heads)         self.num_key_value_groups = config.num_a...

[View in documentation](modular_phi3.py_docs.md)

### `num_key_value_groups`

Occurrences: 1

Context: ..._size // config.num_attention_heads)         self.num_key_value_groups = config.num_attention_heads // config.num_key_va...

[View in documentation](modular_phi3.py_docs.md)

### `num_key_value_heads`

Occurrences: 6

Context: ...lue_groups = config.num_attention_heads // config.num_key_value_heads         self.num_key_value_heads = config.num_key...

[View in documentation](modular_phi3.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...num_key_value_heads * self.head_dim)         self.o_proj = nn.Linear(config.num_attention_heads * self.hea...

[View in documentation](modular_phi3.py_docs.md)

### `op_size`

Occurrences: 2

Context: ...on_dropout         self.is_causal = True          op_size = config.num_attention_heads * self.head_dim + 2 ...

[View in documentation](modular_phi3.py_docs.md)

### `original_max_position_embeddings`

Occurrences: 3

Context: ..._key_values             and hasattr(self.config, "original_max_position_embeddings")             and input_ids.shape[1] >= self.conf...

[View in documentation](modular_phi3.py_docs.md)

### `past_key_values`

Occurrences: 11

Context: ...  attention_mask: Optional[torch.Tensor],         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modular_phi3.py_docs.md)

### `past_length`

Occurrences: 2

Context: ...ax_position_embeddings + 1         ):             past_length = cache_position[0]             if past_length <=...

[View in documentation](modular_phi3.py_docs.md)

### `position_embeddings`

Occurrences: 5

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modular_phi3.py_docs.md)

### `position_ids`

Occurrences: 14

Context: ...  pass   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Pos...

[View in documentation](modular_phi3.py_docs.md)

### `post_attention_layernorm`

Occurrences: 1

Context: ...dual = hidden_states         hidden_states = self.post_attention_layernorm(hidden_states)         hidden_states = self.mlp(h...

[View in documentation](modular_phi3.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...lass Phi3ForCausalLM(MistralForCausalLM):     def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modular_phi3.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...utils import logging from ....

[View in documentation](modular_phi3.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...s = k[..., :rotary_dim], k[..., rotary_dim:]      q_embed = torch.cat([(q_rot * cos) + (rotate_half(q_rot) ...

[View in documentation](modular_phi3.py_docs.md)

### `q_pass`

Occurrences: 2

Context: ...e_dim)      rotary_dim = cos.shape[-1]     q_rot, q_pass = q[..., :rotary_dim], q[..., rotary_dim:]     k_...

[View in documentation](modular_phi3.py_docs.md)

### `q_rot`

Occurrences: 3

Context: ...nsqueeze_dim)      rotary_dim = cos.shape[-1]     q_rot, q_pass = q[..., :rotary_dim], q[..., rotary_dim:...

[View in documentation](modular_phi3.py_docs.md)

### `qkv_proj`

Occurrences: 2

Context: ...dim, config.hidden_size, bias=False)         self.qkv_proj = nn.Linear(config.hidden_size, op_size, bias=Fal...

[View in documentation](modular_phi3.py_docs.md)

### `query_pos`

Occurrences: 5

Context: ...       qkv = self.qkv_proj(hidden_states)         query_pos = self.config.num_attention_heads * self.head_dim...

[View in documentation](modular_phi3.py_docs.md)

### `query_states`

Occurrences: 6

Context: ...onfig.num_attention_heads * self.head_dim         query_states = qkv[..., :query_pos]         key_states = qkv[....

[View in documentation](modular_phi3.py_docs.md)

### `resid_attn_dropout`

Occurrences: 2

Context: ...)         self.mlp = Phi3MLP(config)         self.resid_attn_dropout = nn.Dropout(config.resid_pdrop)         self.res...

[View in documentation](modular_phi3.py_docs.md)

### `resid_mlp_dropout`

Occurrences: 2

Context: ...out = nn.Dropout(config.resid_pdrop)         self.resid_mlp_dropout = nn.Dropout(config.resid_pdrop)      def forward...

[View in documentation](modular_phi3.py_docs.md)

### `resid_pdrop`

Occurrences: 2

Context: ...      self.resid_attn_dropout = nn.Dropout(config.resid_pdrop)         self.resid_mlp_dropout = nn.Dropout(conf...

[View in documentation](modular_phi3.py_docs.md)

### `rotary_dim`

Occurrences: 5

Context: ..._dim)     sin = sin.unsqueeze(unsqueeze_dim)      rotary_dim = cos.shape[-1]     q_rot, q_pass = q[..., :rotar...

[View in documentation](modular_phi3.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...PreTrainedModel,     eager_attention_forward,     rotate_half, ) from ..phi.modeling_phi import PhiRotaryEmbedd...

[View in documentation](modular_phi3.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...er_idx)         self.config = config         self.self_attn = Phi3Attention(config=config, layer_idx=layer_id...

[View in documentation](modular_phi3.py_docs.md)

### `self_attn_weights`

Occurrences: 1

Context: ..._layernorm(hidden_states)          hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modular_phi3.py_docs.md)

### `seq_len`

Occurrences: 3

Context: ...and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k have the...

[View in documentation](modular_phi3.py_docs.md)

### `sliding_window`

Occurrences: 2

Context: ...ut,             scaling=self.scaling,             sliding_window=getattr(self.config, "sliding_window", None),    ...

[View in documentation](modular_phi3.py_docs.md)

### `torch`

Occurrences: 29

Context: ...port Callable from typing import Optional  import torch from torch import nn  from ...activations import ...

[View in documentation](modular_phi3.py_docs.md)

### `typing`

Occurrences: 1

Context: ...el."""  from collections.abc import Callable from typing import Optional  import torch from torch import n...

[View in documentation](modular_phi3.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modular_phi3.py_docs.md)

### `up_states`

Occurrences: 6

Context: ... torch.FloatTensor) -> torch.FloatTensor:         up_states = self.gate_up_proj(hidden_states)          gate,...

[View in documentation](modular_phi3.py_docs.md)

### `use_cache`

Occurrences: 6

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = False,         cache_position: ...

[View in documentation](modular_phi3.py_docs.md)

### `value_states`

Occurrences: 6

Context: ...self.num_key_value_heads * self.head_dim]         value_states = qkv[..., query_pos + self.num_key_value_heads *...

[View in documentation](modular_phi3.py_docs.md)

