# Keywords: modeling_pixtral.py

**File**: `src/transformers/models/pixtral/modeling_pixtral.py`
**Keywords extracted**: 163

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ... from torch import nn  from ...activations import ACT2FN from ...modeling_flash_attention_utils import Fla...

[View in documentation](modeling_pixtral.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 3

Context: ...dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_pixtral.py_docs.md)

### `BaseModelOutput`

Occurrences: 4

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput from ...modeling_rope_utils import dynamic_rope_u...

[View in documentation](modeling_pixtral.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...ch Pixtral model."""  from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_pixtral.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 5

Context: ...2FN from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_pixtral.py_docs.md)

### `FloatTensor`

Occurrences: 4

Context: ...npack[FlashAttentionKwargs],     ) -> tuple[torch.FloatTensor]:         """         Args:             hidden_st...

[View in documentation](modeling_pixtral.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput f...

[View in documentation](modeling_pixtral.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 Mistral and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_pixtral.py_docs.md)

### `Llama`

Occurrences: 2

Context: ...his type of RoPE          # Here is the diff from Llama RoPE         max_patches_per_side = config.image_...

[View in documentation](modeling_pixtral.py_docs.md)

### `ModelOutput`

Occurrences: 1

Context: ...              Whether or not to return a [`~utils.ModelOutput`] instead of a plain tuple.         """         o...

[View in documentation](modeling_pixtral.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...lf.config = config         self.layers = torch.nn.ModuleList()         for _ in range(config.num_hidden_layers...

[View in documentation](modeling_pixtral.py_docs.md)

### `Optional`

Occurrences: 20

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_pixtral.py_docs.md)

### `PixtralAttention`

Occurrences: 2

Context: ...s()      return attn_output, attn_weights   class PixtralAttention(nn.Module):     """     Multi-headed attention co...

[View in documentation](modeling_pixtral.py_docs.md)

### `PixtralAttentionLayer`

Occurrences: 3

Context: ...ght.shape)}, eps={self.variance_epsilon}"   class PixtralAttentionLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_pixtral.py_docs.md)

### `PixtralMLP`

Occurrences: 2

Context: ...ng_mistral.MistralMLP with Mistral->Pixtral class PixtralMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_pixtral.py_docs.md)

### `PixtralPreTrainedModel`

Occurrences: 3

Context: ...=all_attentions         )   @auto_docstring class PixtralPreTrainedModel(PreTrainedModel):     config: PixtralVisionConfig...

[View in documentation](modeling_pixtral.py_docs.md)

### `PixtralRMSNorm`

Occurrences: 5

Context: ...ling_llama.LlamaRMSNorm with Llama->Pixtral class PixtralRMSNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_pixtral.py_docs.md)

### `PixtralRotaryEmbedding`

Occurrences: 2

Context: ...ds[:, 0])     return torch.cat(positions)   class PixtralRotaryEmbedding(nn.Module):     """     The key with pixtral embe...

[View in documentation](modeling_pixtral.py_docs.md)

### `PixtralTransformer`

Occurrences: 2

Context: ...+= (attn_weights,)         return outputs   class PixtralTransformer(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_pixtral.py_docs.md)

### `PixtralVisionConfig`

Occurrences: 4

Context: ...tuple, logging from .configuration_pixtral import PixtralVisionConfig   logger = logging.get_logger(__name__)   def pos...

[View in documentation](modeling_pixtral.py_docs.md)

### `PixtralVisionModel`

Occurrences: 2

Context: ...1)     return causal_mask   @auto_docstring class PixtralVisionModel(PixtralPreTrainedModel):     base_model_prefix = ...

[View in documentation](modeling_pixtral.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_pixtral.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_pixtral.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Pixtral model."""  from collections.abc import Ca...

[View in documentation](modeling_pixtral.py_docs.md)

### `Unpack`

Occurrences: 5

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import auto_docstring, can_return_t...

[View in documentation](modeling_pixtral.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...if self.rope_type != "default":             raise ValueError(                 f"{self.__class__.__name__} does...

[View in documentation](modeling_pixtral.py_docs.md)

### `__init__`

Occurrences: 14

Context: ...sor  # fix linting for `register_buffer`      def __init__(self, config: PixtralVisionConfig, device=None, l...

[View in documentation](modeling_pixtral.py_docs.md)

### `act_fn`

Occurrences: 2

Context: ..._size, self.hidden_size, bias=False)         self.act_fn = ACT2FN[config.hidden_act]      def forward(self...

[View in documentation](modeling_pixtral.py_docs.md)

### `all_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None          hidd...

[View in documentation](modeling_pixtral.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ... :]     return torch.cat((-x2, x1), dim=-1)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modeling_pixtral.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ....is_causal = False          self.dropout = config.attention_dropout          self.k_proj = nn.Linear(self.embed_dim, ...

[View in documentation](modeling_pixtral.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ...idden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this type of RoPE          # H...

[View in documentation](modeling_pixtral.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ..., key_states, cos, sin, unsqueeze_dim=0)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_pixtral.py_docs.md)

### `attention_mask`

Occurrences: 16

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_pixtral.py_docs.md)

### `attention_norm`

Occurrences: 2

Context: ... config):         super().__init__()         self.attention_norm = PixtralRMSNorm(config.hidden_size, eps=1e-5)   ...

[View in documentation](modeling_pixtral.py_docs.md)

### `attention_scaling`

Occurrences: 1

Context: ...elf.rope_type}`"             )          inv_freq, attention_scaling = rope_init_fn(self.config, device)         self....

[View in documentation](modeling_pixtral.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_pixtral.py_docs.md)

### `attn_weights`

Occurrences: 14

Context: ...t,     dropout: float = 0.0,     **kwargs, ):     attn_weights = torch.matmul(query, key.transpose(-1, -2)) * sc...

[View in documentation](modeling_pixtral.py_docs.md)

### `auto_docstring`

Occurrences: 4

Context: ...ocessing_utils import Unpack from ...utils import auto_docstring, can_return_tuple, logging from .configuration_pi...

[View in documentation](modeling_pixtral.py_docs.md)

### `base_model_prefix`

Occurrences: 2

Context: ...rainedModel):     config: PixtralVisionConfig     base_model_prefix = "model"     main_input_name = "pixel_values"   ...

[View in documentation](modeling_pixtral.py_docs.md)

### `batch_size`

Occurrences: 12

Context: ...sition_ids] and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k...

[View in documentation](modeling_pixtral.py_docs.md)

### `block_end_idx`

Occurrences: 2

Context: ...ill_value=d_min, dtype=dtype, device=device)      block_end_idx = torch.tensor(patch_embeds_list).cumsum(-1)     ...

[View in documentation](modeling_pixtral.py_docs.md)

### `block_start_idx`

Occurrences: 2

Context: ... = torch.tensor(patch_embeds_list).cumsum(-1)     block_start_idx = torch.tensor([0] + patch_embeds_list[:-1]).cums...

[View in documentation](modeling_pixtral.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ...mport Unpack from ...utils import auto_docstring, can_return_tuple, logging from .configuration_pixtral import Pixtr...

[View in documentation](modeling_pixtral.py_docs.md)

### `causal_mask`

Occurrences: 5

Context: ...r.shape[1]     d_min = torch.finfo(dtype).min     causal_mask = torch.full((seq_len, seq_len), fill_value=d_min...

[View in documentation](modeling_pixtral.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...r the License. """PyTorch Pixtral model."""  from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_pixtral.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modeling_pixtral.py_docs.md)

### `configuration_pixtral`

Occurrences: 1

Context: ...t auto_docstring, can_return_tuple, logging from .configuration_pixtral import PixtralVisionConfig   logger = logging.get...

[View in documentation](modeling_pixtral.py_docs.md)

### `d_min`

Occurrences: 2

Context: ...= tensor.device     seq_len = tensor.shape[1]     d_min = torch.finfo(dtype).min     causal_mask = torch....

[View in documentation](modeling_pixtral.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...      freqs = self.inv_freq[position_ids]         device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_pixtral.py_docs.md)

### `down_proj`

Occurrences: 4

Context: ... self.intermediate_size, bias=False)         self.down_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modeling_pixtral.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: ...aseModelOutput from ...modeling_rope_utils import dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_pixtral.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...d from transformers.models.siglip.modeling_siglip.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_pixtral.py_docs.md)

### `embed_dim`

Occurrences: 11

Context: ...nit__()         self.config = config         self.embed_dim = config.hidden_size         self.num_heads = con...

[View in documentation](modeling_pixtral.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ...        hidden_states = inputs_embeds         for encoder_layer in self.layers:             if output_hidden_stat...

[View in documentation](modeling_pixtral.py_docs.md)

### `encoder_states`

Occurrences: 7

Context: ...ot None else self.config.use_return_dict          encoder_states = () if output_hidden_states else None         al...

[View in documentation](modeling_pixtral.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...f.weight * hidden_states.to(input_dtype)      def extra_repr(self):         return f"{tuple(self.weight.shape)...

[View in documentation](modeling_pixtral.py_docs.md)

### `feed_forward`

Occurrences: 2

Context: ...MSNorm(config.hidden_size, eps=1e-5)         self.feed_forward = PixtralMLP(config)         self.attention = Pix...

[View in documentation](modeling_pixtral.py_docs.md)

### `ffn_norm`

Occurrences: 2

Context: ...attention = PixtralAttention(config)         self.ffn_norm = PixtralRMSNorm(config.hidden_size, eps=1e-5)   ...

[View in documentation](modeling_pixtral.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...     causal_mask = torch.full((seq_len, seq_len), fill_value=d_min, dtype=dtype, device=device)      block_end...

[View in documentation](modeling_pixtral.py_docs.md)

### `forward`

Occurrences: 7

Context: ...h advanced RoPE types (e.g. dynamic rope)     def forward(self, x, position_ids):         freqs = self.inv_...

[View in documentation](modeling_pixtral.py_docs.md)

### `freqs_h`

Occurrences: 2

Context: ... (torch.arange(0, dim, 2).float() / dim))         freqs_h = torch.outer(h, freqs[::2]).float()         freq...

[View in documentation](modeling_pixtral.py_docs.md)

### `freqs_w`

Occurrences: 2

Context: ...qs_h = torch.outer(h, freqs[::2]).float()         freqs_w = torch.outer(w, freqs[1::2]).float()         inv...

[View in documentation](modeling_pixtral.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...iate_size = config.intermediate_size         self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_pixtral.py_docs.md)

### `generate_block_attention_mask`

Occurrences: 2

Context: ...o_split_modules = ["PixtralAttentionLayer"]   def generate_block_attention_mask(patch_embeds_list, tensor):     dtype = tensor.dt...

[View in documentation](modeling_pixtral.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...edding(config)          self.post_init()      def get_input_embeddings(self):         return self.patch_conv      @can_r...

[View in documentation](modeling_pixtral.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ral import PixtralVisionConfig   logger = logging.get_logger(__name__)   def position_ids_in_meshgrid(patch_em...

[View in documentation](modeling_pixtral.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...ppend(PixtralAttentionLayer(config))         self.gradient_checkpointing = False      def forward(         self,         i...

[View in documentation](modeling_pixtral.py_docs.md)

### `h_grid`

Occurrences: 2

Context: ...ght), torch.arange(width), indexing="ij")         h_grid, v_grid = torch.stack(mesh, dim=-1).reshape(-1, 2...

[View in documentation](modeling_pixtral.py_docs.md)

### `head_dim`

Occurrences: 9

Context: ...ters["rope_theta"]         dim = getattr(config, "head_dim", None) or config.hidden_size // config.num_atten...

[View in documentation](modeling_pixtral.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ..., bias=False)         self.act_fn = ACT2FN[config.hidden_act]      def forward(self, x):         down_proj = s...

[View in documentation](modeling_pixtral.py_docs.md)

### `hidden_size`

Occurrences: 14

Context: ...dim = getattr(config, "head_dim", None) or config.hidden_size // config.num_attention_heads          attention_...

[View in documentation](modeling_pixtral.py_docs.md)

### `hidden_states`

Occurrences: 41

Context: ...as=False)      def forward(         self,         hidden_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modeling_pixtral.py_docs.md)

### `image_size`

Occurrences: 2

Context: ... Llama RoPE         max_patches_per_side = config.image_size // config.patch_size         h = torch.arange(max...

[View in documentation](modeling_pixtral.py_docs.md)

### `image_sizes`

Occurrences: 4

Context: ...self,         pixel_values: torch.Tensor,         image_sizes: Optional[torch.Tensor] = None,         output_hi...

[View in documentation](modeling_pixtral.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...         self.patch_conv = nn.Conv2d(             in_channels=config.num_channels,             out_channels=con...

[View in documentation](modeling_pixtral.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...ps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modeling_pixtral.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ... "model"     main_input_name = "pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = T...

[View in documentation](modeling_pixtral.py_docs.md)

### `inputs_embeds`

Occurrences: 3

Context: ...g = False      def forward(         self,         inputs_embeds,         attention_mask: Optional[torch.Tensor] =...

[View in documentation](modeling_pixtral.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ...elf.hidden_size = config.hidden_size         self.intermediate_size = config.intermediate_size         self.gate_proj...

[View in documentation](modeling_pixtral.py_docs.md)

### `inv_freq`

Occurrences: 11

Context: ...ing, based on its index in the grid.     """      inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_pixtral.py_docs.md)

### `is_causal`

Occurrences: 2

Context: ...m = self.embed_dim // self.num_heads         self.is_causal = False          self.scaling = self.head_dim**-0...

[View in documentation](modeling_pixtral.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return q...

[View in documentation](modeling_pixtral.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ....dropout = config.attention_dropout          self.k_proj = nn.Linear(self.embed_dim, self.embed_dim, bias=...

[View in documentation](modeling_pixtral.py_docs.md)

### `k_v_seq_len`

Occurrences: 1

Context: ...       Attention mask of shape `(batch, 1, q_len, k_v_seq_len)` where padding elements are indicated by very la...

[View in documentation](modeling_pixtral.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...     out_channels=config.hidden_size,             kernel_size=config.patch_size,             stride=config.patc...

[View in documentation](modeling_pixtral.py_docs.md)

### `key_states`

Occurrences: 6

Context: ...query_states = self.q_proj(hidden_states)         key_states = self.k_proj(hidden_states)         value_states...

[View in documentation](modeling_pixtral.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...None)         return BaseModelOutput(             last_hidden_state=hidden_states, hidden_states=encoder_states, atte...

[View in documentation](modeling_pixtral.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...s = encoder_states + (hidden_states,)             layer_outputs = encoder_layer(                 hidden_states,  ...

[View in documentation](modeling_pixtral.py_docs.md)

### `layer_type`

Occurrences: 1

Context: ..._(self, config: PixtralVisionConfig, device=None, layer_type=None):         super().__init__()          self.c...

[View in documentation](modeling_pixtral.py_docs.md)

### `ln_pre`

Occurrences: 2

Context: ... self.patch_size = config.patch_size         self.ln_pre = PixtralRMSNorm(config.hidden_size, eps=1e-5)   ...

[View in documentation](modeling_pixtral.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...lVisionConfig     base_model_prefix = "model"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_pixtral.py_docs.md)

### `max_patches_per_side`

Occurrences: 5

Context: ...       # Here is the diff from Llama RoPE         max_patches_per_side = config.image_size // config.patch_size         ...

[View in documentation](modeling_pixtral.py_docs.md)

### `max_width`

Occurrences: 3

Context: ...  def position_ids_in_meshgrid(patch_embeds_list, max_width):     positions = []     for patch in patch_embed...

[View in documentation](modeling_pixtral.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...ort nn  from ...activations import ACT2FN from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modeling_pixtral.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_pixtral.py_docs.md)

### `modeling_llama`

Occurrences: 2

Context: ....dtype)   # Copied from transformers.models.llama.modeling_llama.rotate_half def rotate_half(x):     """Rotates ha...

[View in documentation](modeling_pixtral.py_docs.md)

### `modeling_mistral`

Occurrences: 1

Context: ...ights   # Copied from transformers.models.mistral.modeling_mistral.MistralMLP with Mistral->Pixtral class PixtralMLP...

[View in documentation](modeling_pixtral.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput from ...modeling_rope_util...

[View in documentation](modeling_pixtral.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: .....modeling_outputs import BaseModelOutput from ...modeling_rope_utils import dynamic_rope_update from ...modeling_utils...

[View in documentation](modeling_pixtral.py_docs.md)

### `modeling_siglip`

Occurrences: 1

Context: ..._embed   # Copied from transformers.models.siglip.modeling_siglip.eager_attention_forward def eager_attention_forwa...

[View in documentation](modeling_pixtral.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ing_rope_utils import dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_pixtral.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...    return inv_freq, attention_factor      @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modeling_pixtral.py_docs.md)

### `non_blocking`

Occurrences: 1

Context: ...= kwargs["position_ids"].to(hidden_states.device, non_blocking=True)          attn_output, attn_weights = attent...

[View in documentation](modeling_pixtral.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ..."head_dim", None) or config.hidden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this...

[View in documentation](modeling_pixtral.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ..._conv = nn.Conv2d(             in_channels=config.num_channels,             out_channels=config.hidden_size,    ...

[View in documentation](modeling_pixtral.py_docs.md)

### `num_heads`

Occurrences: 5

Context: ... self.embed_dim = config.hidden_size         self.num_heads = config.num_attention_heads         self.head_di...

[View in documentation](modeling_pixtral.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...rch.nn.ModuleList()         for _ in range(config.num_hidden_layers):             self.layers.append(PixtralAttention...

[View in documentation](modeling_pixtral.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...bed_dim, self.embed_dim, bias=False)         self.o_proj = nn.Linear(self.embed_dim, self.embed_dim, bias=...

[View in documentation](modeling_pixtral.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      @staticmethod     def compute_def...

[View in documentation](modeling_pixtral.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...     in_channels=config.num_channels,             out_channels=config.hidden_size,             kernel_size=confi...

[View in documentation](modeling_pixtral.py_docs.md)

### `output_attentions`

Occurrences: 20

Context: ...uple[torch.Tensor, torch.Tensor]] = None,         output_attentions: Optional[bool] = False,         **kwargs: Unpack...

[View in documentation](modeling_pixtral.py_docs.md)

### `output_hidden_states`

Occurrences: 12

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_pixtral.py_docs.md)

### `paper`

Occurrences: 1

Context: ...es, not tuple of indexes         # Different from paper, but it uses a different permutation in order to ...

[View in documentation](modeling_pixtral.py_docs.md)

### `patch_conv`

Occurrences: 3

Context: ...config)         self.config = config         self.patch_conv = nn.Conv2d(             in_channels=config.num_c...

[View in documentation](modeling_pixtral.py_docs.md)

### `patch_embeds`

Occurrences: 8

Context: ...through initial convolution independently         patch_embeds = self.patch_conv(pixel_values)         patch_emb...

[View in documentation](modeling_pixtral.py_docs.md)

### `patch_embeds_list`

Occurrences: 9

Context: ...t_logger(__name__)   def position_ids_in_meshgrid(patch_embeds_list, max_width):     positions = []     for patch in ...

[View in documentation](modeling_pixtral.py_docs.md)

### `patch_positional_embedding`

Occurrences: 2

Context: ...sformer = PixtralTransformer(config)         self.patch_positional_embedding = PixtralRotaryEmbedding(config)          self.po...

[View in documentation](modeling_pixtral.py_docs.md)

### `patch_size`

Occurrences: 8

Context: ...ax_patches_per_side = config.image_size // config.patch_size         h = torch.arange(max_patches_per_side)   ...

[View in documentation](modeling_pixtral.py_docs.md)

### `pixel_values`

Occurrences: 4

Context: ...ase_model_prefix = "model"     main_input_name = "pixel_values"     input_modalities = "image"     supports_grad...

[View in documentation](modeling_pixtral.py_docs.md)

### `position_embeddings`

Occurrences: 11

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modeling_pixtral.py_docs.md)

### `position_ids`

Occurrences: 18

Context: ...ypes (e.g. dynamic rope)     def forward(self, x, position_ids):         freqs = self.inv_freq[position_ids]    ...

[View in documentation](modeling_pixtral.py_docs.md)

### `position_ids_in_meshgrid`

Occurrences: 2

Context: ...fig   logger = logging.get_logger(__name__)   def position_ids_in_meshgrid(patch_embeds_list, max_width):     positions = []...

[View in documentation](modeling_pixtral.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...ng = PixtralRotaryEmbedding(config)          self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_pixtral.py_docs.md)

### `pre_computed`

Occurrences: 1

Context: ...quency used for ROPE     is given by indexing the pre_computed frequency on the width and height.      What you ...

[View in documentation](modeling_pixtral.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import auto_docstring...

[View in documentation](modeling_pixtral.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...e_dim)     sin = sin.unsqueeze(unsqueeze_dim)     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_pixtral.py_docs.md)

### `q_len`

Occurrences: 1

Context: ...              Attention mask of shape `(batch, 1, q_len, k_v_seq_len)` where padding elements are indicat...

[View in documentation](modeling_pixtral.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...bed_dim, self.embed_dim, bias=False)         self.q_proj = nn.Linear(self.embed_dim, self.embed_dim, bias=...

[View in documentation](modeling_pixtral.py_docs.md)

### `query_states`

Occurrences: 6

Context: ..._size, patches, _ = hidden_states.size()          query_states = self.q_proj(hidden_states)         key_states =...

[View in documentation](modeling_pixtral.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ..."      inv_freq: torch.Tensor  # fix linting for `register_buffer`      def __init__(self, config: PixtralVisionCon...

[View in documentation](modeling_pixtral.py_docs.md)

### `return_dict`

Occurrences: 8

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         **kwargs: Unpack[...

[View in documentation](modeling_pixtral.py_docs.md)

### `rope_init_fn`

Occurrences: 2

Context: ... self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_pixtral.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = sel...

[View in documentation](modeling_pixtral.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       """         base = config.rope_parameters["rope_theta"]         dim = getattr(config, "head_dim", None)...

[View in documentation](modeling_pixtral.py_docs.md)

### `rope_type`

Occurrences: 5

Context: ...t__()          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_pixtral.py_docs.md)

### `rotate_half`

Occurrences: 4

Context: ...ied from transformers.models.llama.modeling_llama.rotate_half def rotate_half(x):     """Rotates half the hidde...

[View in documentation](modeling_pixtral.py_docs.md)

### `seq_len`

Occurrences: 9

Context: ... device: Optional["torch.device"] = None,         seq_len: Optional[int] = None,     ) -> tuple["torch.Tens...

[View in documentation](modeling_pixtral.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ...mbeds (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):                 Embeddings which...

[View in documentation](modeling_pixtral.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = True     _supports_attention_backend = True    ...

[View in documentation](modeling_pixtral.py_docs.md)

### `torch`

Occurrences: 65

Context: ...llable from typing import Optional, Union  import torch from torch import nn  from ...activations import ...

[View in documentation](modeling_pixtral.py_docs.md)

### `transformers.models.llama.modeling_llama.LlamaRMSNorm`

Occurrences: 1

Context: ...proj(x))         return down_proj   # Copied from transformers.models.llama.modeling_llama.LlamaRMSNorm with Llama->Pixtral class PixtralRMSNorm(nn.Modul...

[View in documentation](modeling_pixtral.py_docs.md)

### `transformers.models.llama.modeling_llama.rotate_half`

Occurrences: 1

Context: ...e=x.dtype), sin.to(dtype=x.dtype)   # Copied from transformers.models.llama.modeling_llama.rotate_half def rotate_half(x):     """Rotates half the hidde...

[View in documentation](modeling_pixtral.py_docs.md)

### `transformers.models.mistral.modeling_mistral.MistralMLP`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.mistral.modeling_mistral.MistralMLP with Mistral->Pixtral class PixtralMLP(nn.Module)...

[View in documentation](modeling_pixtral.py_docs.md)

### `transformers.models.siglip.modeling_siglip.eager_attention_forward`

Occurrences: 1

Context: ... sin)     return q_embed, k_embed   # Copied from transformers.models.siglip.modeling_siglip.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_pixtral.py_docs.md)

### `typing`

Occurrences: 1

Context: ...el."""  from collections.abc import Callable from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_pixtral.py_docs.md)

### `unsqueeze_dim`

Occurrences: 8

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_pixtral.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ... self.intermediate_size, bias=False)         self.up_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_pixtral.py_docs.md)

### `use_return_dict`

Occurrences: 1

Context: ..._dict if return_dict is not None else self.config.use_return_dict          encoder_states = () if output_hidden_sta...

[View in documentation](modeling_pixtral.py_docs.md)

### `v_grid`

Occurrences: 2

Context: ...rch.arange(width), indexing="ij")         h_grid, v_grid = torch.stack(mesh, dim=-1).reshape(-1, 2).chunk(...

[View in documentation](modeling_pixtral.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...bed_dim, self.embed_dim, bias=False)         self.v_proj = nn.Linear(self.embed_dim, self.embed_dim, bias=...

[View in documentation](modeling_pixtral.py_docs.md)

### `value_states`

Occurrences: 4

Context: ...  key_states = self.k_proj(hidden_states)         value_states = self.v_proj(hidden_states)          query_state...

[View in documentation](modeling_pixtral.py_docs.md)

### `variance_epsilon`

Occurrences: 3

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modeling_pixtral.py_docs.md)

### `vision_encoder`

Occurrences: 1

Context: ...PixtralPreTrainedModel):     base_model_prefix = "vision_encoder"      def __init__(self, config):         super()...

[View in documentation](modeling_pixtral.py_docs.md)

