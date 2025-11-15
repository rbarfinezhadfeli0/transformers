# Keywords: modular_cohere.py

**File**: `src/transformers/models/cohere/modular_cohere.py`
**Keywords extracted**: 140

---

## Keyword Index

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_cohere.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...    ```python         >> from transformers import AutoTokenizer, CohereForCausalLM          >> model = CohereForC...

[View in documentation](modular_cohere.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 2

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWithPast from ...modeling_rope_uti...

[View in documentation](modular_cohere.py_docs.md)

### `Cache`

Occurrences: 5

Context: ... from torch import nn  from ...cache_utils import Cache from ...modeling_flash_attention_utils import Fla...

[View in documentation](modular_cohere.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...rch Cohere model."""  from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modular_cohere.py_docs.md)

### `CohereAttention`

Occurrences: 2

Context: ...diate_size, self.hidden_size, bias=False)   class CohereAttention(LlamaAttention):     """Multi-headed attention fr...

[View in documentation](modular_cohere.py_docs.md)

### `CohereConfig`

Occurrences: 4

Context: ...tion_forward, ) from .configuration_cohere import CohereConfig   logger = logging.get_logger(__name__)   class C...

[View in documentation](modular_cohere.py_docs.md)

### `CohereDecoderLayer`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class CohereDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modular_cohere.py_docs.md)

### `CohereForCausalLM`

Occurrences: 4

Context: ....hidden_size), eps=config.layer_norm_eps)   class CohereForCausalLM(LlamaForCausalLM):     def __init__(self, config)...

[View in documentation](modular_cohere.py_docs.md)

### `CohereLayerNorm`

Occurrences: 5

Context: ...g   logger = logging.get_logger(__name__)   class CohereLayerNorm(nn.Module):     def __init__(self, hidden_size=No...

[View in documentation](modular_cohere.py_docs.md)

### `CohereMLP`

Occurrences: 2

Context: ....to(dtype=dtype), k_embed.to(dtype=dtype)   class CohereMLP(LlamaMLP):     def __init__(self, config):       ...

[View in documentation](modular_cohere.py_docs.md)

### `CohereModel`

Occurrences: 3

Context: ...n_states_mlp         return hidden_states   class CohereModel(LlamaModel):     def __init__(self, config: Coher...

[View in documentation](modular_cohere.py_docs.md)

### `CoherePreTrainedModel`

Occurrences: 1

Context: ...     "CohereForCausalLM",     "CohereModel",     "CoherePreTrainedModel",  # noqa: F822 ] ...

[View in documentation](modular_cohere.py_docs.md)

### `CohereRotaryEmbedding`

Occurrences: 1

Context: ...     return hidden_states.to(input_dtype)   class CohereRotaryEmbedding(LlamaRotaryEmbedding):     @torch.no_grad()     @...

[View in documentation](modular_cohere.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 3

Context: ...che from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpoint...

[View in documentation](modular_cohere.py_docs.md)

### `FloatTensor`

Occurrences: 8

Context: ...npack[FlashAttentionKwargs],     ) -> tuple[torch.FloatTensor, Optional[tuple[torch.FloatTensor, torch.FloatTen...

[View in documentation](modular_cohere.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modular_cohere.py_docs.md)

### `Llama`

Occurrences: 4

Context: ....repeat_interleave(freqs, 2, dim=-1)  # diff from Llama: we interleave() instead of cat()             cos...

[View in documentation](modular_cohere.py_docs.md)

### `LlamaAttention`

Occurrences: 2

Context: ... logging from ..llama.modeling_llama import (     LlamaAttention,     LlamaForCausalLM,     LlamaMLP,     LlamaMod...

[View in documentation](modular_cohere.py_docs.md)

### `LlamaModel`

Occurrences: 2

Context: ...ttention,     LlamaForCausalLM,     LlamaMLP,     LlamaModel,     LlamaRotaryEmbedding,     eager_attention_fo...

[View in documentation](modular_cohere.py_docs.md)

### `LlamaRotaryEmbedding`

Occurrences: 2

Context: ...amaForCausalLM,     LlamaMLP,     LlamaModel,     LlamaRotaryEmbedding,     eager_attention_forward, ) from .configurati...

[View in documentation](modular_cohere.py_docs.md)

### `LongTensor`

Occurrences: 9

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[FlashAttentionK...

[View in documentation](modular_cohere.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...super().__init__(config)         self.layers = nn.ModuleList(             [CohereDecoderLayer(config, layer_id...

[View in documentation](modular_cohere.py_docs.md)

### `Optional`

Occurrences: 23

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modular_cohere.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...e LLama model definition file in transformers  """PyTorch Cohere model."""  from collections.abc import Cal...

[View in documentation](modular_cohere.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, logging from ..llama.modeling_llama import (    ...

[View in documentation](modular_cohere.py_docs.md)

### `Unpack`

Occurrences: 4

Context: ...TENTION_FUNCTIONS from ...processing_utils import Unpack from ...utils import TransformersKwargs, logging ...

[View in documentation](modular_cohere.py_docs.md)

### `__init__`

Occurrences: 12

Context: ...me__)   class CohereLayerNorm(nn.Module):     def __init__(self, hidden_size=None, eps=1e-5, bias=False):   ...

[View in documentation](modular_cohere.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ..., x1], dim=-1).flatten(-2)     return rot_x   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modular_cohere.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...       dropout=0.0 if not self.training else self.attention_dropout,             scaling=self.scaling,             **...

[View in documentation](modular_cohere.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_cohere.py_docs.md)

### `attention_mask`

Occurrences: 9

Context: ...dings: tuple[torch.Tensor, torch.Tensor],         attention_mask: Optional[torch.Tensor],         past_key_values:...

[View in documentation](modular_cohere.py_docs.md)

### `attention_scaling`

Occurrences: 2

Context: ...stead of cat()             cos = emb.cos() * self.attention_scaling             sin = emb.sin() * self.attention_scal...

[View in documentation](modular_cohere.py_docs.md)

### `attn_output`

Occurrences: 6

Context: ...CTIONS[self.config._attn_implementation]          attn_output, attn_weights = attention_interface(             ...

[View in documentation](modular_cohere.py_docs.md)

### `attn_weights`

Occurrences: 2

Context: ...onfig._attn_implementation]          attn_output, attn_weights = attention_interface(             self,         ...

[View in documentation](modular_cohere.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...ts.input_ids, max_length=30)         >> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modular_cohere.py_docs.md)

### `batch_size`

Occurrences: 7

Context: ...sition_ids] and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k...

[View in documentation](modular_cohere.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ...ition_ids needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modular_cohere.py_docs.md)

### `cache_position`

Occurrences: 10

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_cohere.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...Union  import torch from torch import nn  from ...cache_utils import Cache from ...modeling_flash_attention_uti...

[View in documentation](modular_cohere.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "Hey, are you conscious? Can yo...

[View in documentation](modular_cohere.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...n transformers  """PyTorch Cohere model."""  from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modular_cohere.py_docs.md)

### `configuration_cohere`

Occurrences: 1

Context: ...ryEmbedding,     eager_attention_forward, ) from .configuration_cohere import CohereConfig   logger = logging.get_logger...

[View in documentation](modular_cohere.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...nsists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: BaseModelOutputWithPast = self....

[View in documentation](modular_cohere.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...        )          # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outpu...

[View in documentation](modular_cohere.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...r outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: BaseModelOutputWithPa...

[View in documentation](modular_cohere.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modular_cohere.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ... self.intermediate_size, bias=False)         self.down_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modular_cohere.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: ...OutputWithPast from ...modeling_rope_utils import dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modular_cohere.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...LP,     LlamaModel,     LlamaRotaryEmbedding,     eager_attention_forward, ) from .configuration_cohere import CohereConfig...

[View in documentation](modular_cohere.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...`): input to the layer of shape `(batch, seq_len, embed_dim)`             attention_mask (`torch.FloatTensor`...

[View in documentation](modular_cohere.py_docs.md)

### `forward`

Occurrences: 5

Context: ...ze))         self.variance_epsilon = eps      def forward(self, hidden_states):         input_dtype = hidde...

[View in documentation](modular_cohere.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...ForCausalLM          >> model = CohereForCausalLM.from_pretrained("CohereForAI/c4ai-command-r-v01")         >> toke...

[View in documentation](modular_cohere.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...g):         super().__init__(config)         self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modular_cohere.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...n_tensors="pt")          >> # Generate         >> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modular_cohere.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ion_cohere import CohereConfig   logger = logging.get_logger(__name__)   class CohereLayerNorm(nn.Module):    ...

[View in documentation](modular_cohere.py_docs.md)

### `head_dim`

Occurrences: 9

Context: ... The tuple is used for QKNorm to normalize across head_dim"""         super().__init__()         self.weight...

[View in documentation](modular_cohere.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modular_cohere.py_docs.md)

### `hidden_size`

Occurrences: 13

Context: ...ohereLayerNorm(nn.Module):     def __init__(self, hidden_size=None, eps=1e-5, bias=False):         """The hidde...

[View in documentation](modular_cohere.py_docs.md)

### `hidden_states`

Occurrences: 30

Context: ...elf.variance_epsilon = eps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype      ...

[View in documentation](modular_cohere.py_docs.md)

### `hidden_states_attention`

Occurrences: 2

Context: ...es = self.input_layernorm(hidden_states)          hidden_states_attention, _ = self.self_attn(             hidden_states=hi...

[View in documentation](modular_cohere.py_docs.md)

### `hidden_states_mlp`

Occurrences: 2

Context: ...eddings,             **kwargs,         )          hidden_states_mlp = self.mlp(hidden_states)         hidden_states =...

[View in documentation](modular_cohere.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...ps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modular_cohere.py_docs.md)

### `input_ids`

Occurrences: 5

Context: ...mbeddings      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modular_cohere.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...        self.mlp = CohereMLP(config)         self.input_layernorm = CohereLayerNorm(hidden_size=(config.hidden_size...

[View in documentation](modular_cohere.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...le[torch.Tensor, Optional[torch.Tensor]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modular_cohere.py_docs.md)

### `inputs_embeds`

Occurrences: 3

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         labe...

[View in documentation](modular_cohere.py_docs.md)

### `intermediate_size`

Occurrences: 3

Context: ...self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_size, bias=False)         self.up_proj = nn.Linear(sel...

[View in documentation](modular_cohere.py_docs.md)

### `inv_freq`

Occurrences: 1

Context: ..., position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(position_ids.shape[...

[View in documentation](modular_cohere.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modular_cohere.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return q...

[View in documentation](modular_cohere.py_docs.md)

### `k_norm`

Occurrences: 2

Context: ...fig.layer_norm_eps             )             self.k_norm = CohereLayerNorm(                 hidden_size=(c...

[View in documentation](modular_cohere.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...tes).view(hidden_shape)         key_states = self.k_proj(hidden_states).view(hidden_shape)         value_s...

[View in documentation](modular_cohere.py_docs.md)

### `key_sequence_length`

Occurrences: 1

Context: ...h_size, 1,                 query_sequence_length, key_sequence_length)` if default attention is used.             past_...

[View in documentation](modular_cohere.py_docs.md)

### `key_states`

Occurrences: 10

Context: ....q_proj(hidden_states).view(hidden_shape)         key_states = self.k_proj(hidden_states).view(hidden_shape)  ...

[View in documentation](modular_cohere.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...wargs,         )          hidden_states = outputs.last_hidden_state         # Only compute necessary logits, and do n...

[View in documentation](modular_cohere.py_docs.md)

### `layer_idx`

Occurrences: 8

Context: ..."""      def __init__(self, config: CohereConfig, layer_idx: Optional[int] = None):         super().__init__(...

[View in documentation](modular_cohere.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...g.num_attention_heads, self.head_dim), eps=config.layer_norm_eps             )             self.k_norm = CohereLay...

[View in documentation](modular_cohere.py_docs.md)

### `layer_state`

Occurrences: 1

Context: ...     # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: BaseModel...

[View in documentation](modular_cohere.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...p, int) else logits_to_keep         logits = self.lm_head(hidden_states[:, slice_indices, :])         logit...

[View in documentation](modular_cohere.py_docs.md)

### `logit_scale`

Occurrences: 3

Context: ...    self.model = CohereModel(config)         self.logit_scale = config.logit_scale         self.tie_word_embedd...

[View in documentation](modular_cohere.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modular_cohere.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modular_cohere.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)         >> tokenizer.batch_decode(generate_id...

[View in documentation](modular_cohere.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...port nn  from ...cache_utils import Cache from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modular_cohere.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modular_cohere.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ...s import TransformersKwargs, logging from ..llama.modeling_llama import (     LlamaAttention,     LlamaForCausalLM...

[View in documentation](modular_cohere.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWit...

[View in documentation](modular_cohere.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...delOutputWithPast, CausalLMOutputWithPast from ...modeling_rope_utils import dynamic_rope_update from ...modeling_utils...

[View in documentation](modular_cohere.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ing_rope_utils import dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing...

[View in documentation](modular_cohere.py_docs.md)

### `n_local_heads`

Occurrences: 1

Context: ...ing Tensor Parallelism, need to be careful to use n_local_heads             self.q_norm = CohereLayerNorm(       ...

[View in documentation](modular_cohere.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...RotaryEmbedding(LlamaRotaryEmbedding):     @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modular_cohere.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...ereLayerNorm(                 hidden_size=(config.num_attention_heads, self.head_dim), eps=config.layer_norm_eps       ...

[View in documentation](modular_cohere.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )         self.norm = CohereLayerNorm(h...

[View in documentation](modular_cohere.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...ereLayerNorm(                 hidden_size=(config.num_key_value_heads, self.head_dim), eps=config.layer_norm_eps       ...

[View in documentation](modular_cohere.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...hape, -1).contiguous()         attn_output = self.o_proj(attn_output)         return attn_output, attn_wei...

[View in documentation](modular_cohere.py_docs.md)

### `output_attentions`

Occurrences: 8

Context: ... past key and value projection states             output_attentions (`bool`, *optional*):                 Whether or ...

[View in documentation](modular_cohere.py_docs.md)

### `output_hidden_states`

Occurrences: 7

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         cache_position: O...

[View in documentation](modular_cohere.py_docs.md)

### `past_key_values`

Occurrences: 14

Context: ...  attention_mask: Optional[torch.Tensor],         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modular_cohere.py_docs.md)

### `position_embeddings`

Occurrences: 6

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modular_cohere.py_docs.md)

### `position_ids`

Occurrences: 18

Context: ...ypes (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None,...

[View in documentation](modular_cohere.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...at().expand(position_ids.shape[0], -1, 1)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modular_cohere.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_cohere.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...e_dim)     sin = sin.unsqueeze(unsqueeze_dim)     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modular_cohere.py_docs.md)

### `q_norm`

Occurrences: 2

Context: ... be careful to use n_local_heads             self.q_norm = CohereLayerNorm(                 hidden_size=(c...

[View in documentation](modular_cohere.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ..., -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape)         key_sta...

[View in documentation](modular_cohere.py_docs.md)

### `query_sequence_length`

Occurrences: 1

Context: ...ntion is used or `(batch_size, 1,                 query_sequence_length, key_sequence_length)` if default attention is us...

[View in documentation](modular_cohere.py_docs.md)

### `query_states`

Occurrences: 8

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape)  ...

[View in documentation](modular_cohere.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ....float()).transpose(1, 2)             emb = torch.repeat_interleave(freqs, 2, dim=-1)  # diff from Llama: we interlea...

[View in documentation](modular_cohere.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...alk to me?"         >> inputs = tokenizer(prompt, return_tensors="pt")          >> # Generate         >> generate_...

[View in documentation](modular_cohere.py_docs.md)

### `rot_x`

Occurrences: 2

Context: ...a.     x1 = x[..., ::2]     x2 = x[..., 1::2]     rot_x = torch.stack([-x2, x1], dim=-1).flatten(-2)     ...

[View in documentation](modular_cohere.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...os.to(dtype=x.dtype), sin.to(dtype=x.dtype)   def rotate_half(x):     # Split and rotate. Note that this functi...

[View in documentation](modular_cohere.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...elf.hidden_size = config.hidden_size         self.self_attn = CohereAttention(config=config, layer_idx=layer_...

[View in documentation](modular_cohere.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ...and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k have the...

[View in documentation](modular_cohere.py_docs.md)

### `sequence_length`

Occurrences: 3

Context: ...             attention mask of size `(batch_size, sequence_length)` if flash attention is used or `(batch_size, 1, ...

[View in documentation](modular_cohere.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...)         >> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modular_cohere.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modular_cohere.py_docs.md)

### `tie_word_embeddings`

Occurrences: 2

Context: ...elf.logit_scale = config.logit_scale         self.tie_word_embeddings = config.tie_word_embeddings      def forward(   ...

[View in documentation](modular_cohere.py_docs.md)

### `torch`

Occurrences: 45

Context: ...llable from typing import Optional, Union  import torch from torch import nn  from ...cache_utils import ...

[View in documentation](modular_cohere.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...le is based on the LLama model definition file in transformers  """PyTorch Cohere model."""  from collections.ab...

[View in documentation](modular_cohere.py_docs.md)

### `typing`

Occurrences: 1

Context: ...el."""  from collections.abc import Callable from typing import Optional, Union  import torch from torch i...

[View in documentation](modular_cohere.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modular_cohere.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ... self.intermediate_size, bias=False)         self.up_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modular_cohere.py_docs.md)

### `use_cache`

Occurrences: 7

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = False,         cache_position: ...

[View in documentation](modular_cohere.py_docs.md)

### `use_qk_norm`

Occurrences: 4

Context: ... super().__init__(config, layer_idx)         self.use_qk_norm = config.use_qk_norm         if self.use_qk_norm:...

[View in documentation](modular_cohere.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...s).view(hidden_shape)         value_states = self.v_proj(hidden_states).view(hidden_shape)          if sel...

[View in documentation](modular_cohere.py_docs.md)

### `value_states`

Occurrences: 6

Context: ....k_proj(hidden_states).view(hidden_shape)         value_states = self.v_proj(hidden_states).view(hidden_shape)  ...

[View in documentation](modular_cohere.py_docs.md)

### `variance_epsilon`

Occurrences: 2

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modular_cohere.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ... should either be in `[0, ...,             config.vocab_size]` or -100 (see `input_ids` docstring). Tokens wit...

[View in documentation](modular_cohere.py_docs.md)

