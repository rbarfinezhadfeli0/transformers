# Keywords: modeling_mlcd.py

**File**: `src/transformers/models/mlcd/modeling_mlcd.py`
**Keywords extracted**: 170

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_mlcd.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...elOutputWithPooling from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_mlcd.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...import Image         >>> from transformers import AutoProcessor, MLCDVisionModel         >>> model = MLCDVisionMo...

[View in documentation](modeling_mlcd.py_docs.md)

### `BaseModelOutput`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling from ...modeling_util...

[View in documentation](modeling_mlcd.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 4

Context: ... from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_mlcd.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...ns under the License. from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_mlcd.py_docs.md)

### `DeepGlint`

Occurrences: 2

Context: ...     >>> model = MLCDVisionModel.from_pretrained("DeepGlint-AI/mlcd-vit-bigG-patch14-448")         >>> proces...

[View in documentation](modeling_mlcd.py_docs.md)

### `FloatTensor`

Occurrences: 8

Context: ...dim=1)      def forward(self, pixel_values: torch.FloatTensor) -> torch.Tensor:         batch_size = pixel_valu...

[View in documentation](modeling_mlcd.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_mlcd.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modeling_mlcd.py_docs.md)

### `Image`

Occurrences: 2

Context: ...  >>> import requests         >>> from PIL import Image         >>> from transformers import AutoProcesso...

[View in documentation](modeling_mlcd.py_docs.md)

### `LayerNorm`

Occurrences: 5

Context: ...CDAttention(config)         self.layer_norm1 = nn.LayerNorm(self.embed_dim, eps=config.layer_norm_eps)       ...

[View in documentation](modeling_mlcd.py_docs.md)

### `MLCDAttention`

Occurrences: 4

Context: ...orig_k_dtype)     return q_embed, k_embed   class MLCDAttention(nn.Module):     """Multi-headed attention with Ro...

[View in documentation](modeling_mlcd.py_docs.md)

### `MLCDEncoder`

Occurrences: 2

Context: ...dden_states          return hidden_states   class MLCDEncoder(nn.Module):     """     Transformer encoder consi...

[View in documentation](modeling_mlcd.py_docs.md)

### `MLCDEncoderLayer`

Occurrences: 5

Context: ...         return attn_output, attn_weights   class MLCDEncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_mlcd.py_docs.md)

### `MLCDMLP`

Occurrences: 3

Context: ...onfiguration_mlcd import MLCDVisionConfig   class MLCDMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_mlcd.py_docs.md)

### `MLCDPreTrainedModel`

Occurrences: 3

Context: ...=hidden_states,         )   @auto_docstring class MLCDPreTrainedModel(PreTrainedModel):     config: MLCDVisionConfig   ...

[View in documentation](modeling_mlcd.py_docs.md)

### `MLCDRotaryEmbedding`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class MLCDRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_mlcd.py_docs.md)

### `MLCDVisionConfig`

Occurrences: 11

Context: ...heck_model_inputs from .configuration_mlcd import MLCDVisionConfig   class MLCDMLP(nn.Module):     def __init__(self...

[View in documentation](modeling_mlcd.py_docs.md)

### `MLCDVisionEmbeddings`

Occurrences: 3

Context: ...flatten(1)          return rotary_pos_emb   class MLCDVisionEmbeddings(nn.Module):     def __init__(self, config: MLCDVi...

[View in documentation](modeling_mlcd.py_docs.md)

### `MLCDVisionModel`

Occurrences: 5

Context: ...alculate the Rotary Position Embedding (RoPE) for MLCDVisionModel based on the grid size.          Args:           ...

[View in documentation](modeling_mlcd.py_docs.md)

### `MLCDVisionTransformer`

Occurrences: 3

Context: ... std=in_proj_std)         elif isinstance(module, MLCDVisionTransformer):             factor = self.config.initializer_fa...

[View in documentation](modeling_mlcd.py_docs.md)

### `M_L_C_D`

Occurrences: 1

Context: ...g(     custom_intro="""     The vision model from M_L_C_D without any head or projection on top.     """ ) ...

[View in documentation](modeling_mlcd.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...    self.config = config         self.layers = nn.ModuleList([MLCDEncoderLayer(config) for _ in range(config.n...

[View in documentation](modeling_mlcd.py_docs.md)

### `Optional`

Occurrences: 8

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch import torch.nn as nn  from ...

[View in documentation](modeling_mlcd.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_mlcd.py_docs.md)

### `RoFormer`

Occurrences: 1

Context: ...   https://huggingface.co/papers/1706.03762     - RoFormer: Enhanced Transformer with Rotary Position Embedd...

[View in documentation](modeling_mlcd.py_docs.md)

### `TransformersKwargs`

Occurrences: 7

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, torch_int from ...utils.generic ...

[View in documentation](modeling_mlcd.py_docs.md)

### `Unpack`

Occurrences: 7

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_mlcd.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...lf.num_heads != self.embed_dim:             raise ValueError(                 f"embed_dim must be divisible by...

[View in documentation](modeling_mlcd.py_docs.md)

### `__init__`

Occurrences: 16

Context: ...DVisionConfig   class MLCDMLP(nn.Module):     def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_mlcd.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...LCDAttention,     }      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_mlcd.py_docs.md)

### `accepts_loss_kwargs`

Occurrences: 1

Context: ...d"     supports_gradient_checkpointing = True     accepts_loss_kwargs = False     _supports_flash_attn = True     _supp...

[View in documentation](modeling_mlcd.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...nit__()         self.config = config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn...

[View in documentation](modeling_mlcd.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...w_width),             mode="bicubic",             align_corners=False,         )          patch_pos_embed = patch...

[View in documentation](modeling_mlcd.py_docs.md)

### `apply_rotary_pos_emb_vision`

Occurrences: 2

Context: ...um_key_value_heads * n_rep, slen, head_dim)   def apply_rotary_pos_emb_vision(     q: torch.Tensor, k: torch.Tensor, cos: torch...

[View in documentation](modeling_mlcd.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...self.head_dim**-0.5         self.dropout = config.attention_dropout         self.is_causal = False          self.k_pr...

[View in documentation](modeling_mlcd.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ..._states.permute(0, 2, 1, 3).contiguous()          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_mlcd.py_docs.md)

### `attention_mask`

Occurrences: 12

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_mlcd.py_docs.md)

### `attn_output`

Occurrences: 14

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_mlcd.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_mlcd.py_docs.md)

### `auto_docstring`

Occurrences: 5

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, torch_int from ...utils.generic import check_mod...

[View in documentation](modeling_mlcd.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...reTrainedModel):     config: MLCDVisionConfig     base_model_prefix = "mlcd"     supports_gradient_checkpointing = Tr...

[View in documentation](modeling_mlcd.py_docs.md)

### `batch_size`

Occurrences: 14

Context: ...lues: torch.FloatTensor) -> torch.Tensor:         batch_size = pixel_values.shape[0]         target_dtype = se...

[View in documentation](modeling_mlcd.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_mlcd.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...docstring, torch_int from ...utils.generic import check_model_inputs from .configuration_mlcd import MLCDVisionConfig ...

[View in documentation](modeling_mlcd.py_docs.md)

### `class_embedding`

Occurrences: 3

Context: ...self.patch_size = config.patch_size          self.class_embedding = nn.Parameter(torch.randn(self.embed_dim))      ...

[View in documentation](modeling_mlcd.py_docs.md)

### `class_embeds`

Occurrences: 2

Context: ... patch_embeds.flatten(2).transpose(1, 2)          class_embeds = self.class_embedding.expand(batch_size, 1, -1) ...

[View in documentation](modeling_mlcd.py_docs.md)

### `class_pos_emb`

Occurrences: 4

Context: ... ** -0.5 * factor             init.normal_(module.class_pos_emb, mean=0.0, std=pos_emb_std)         elif isinstan...

[View in documentation](modeling_mlcd.py_docs.md)

### `class_pos_embed`

Occurrences: 2

Context: ...lf.position_embedding(self.position_ids)          class_pos_embed = position_embedding[:, :1]         patch_pos_emb...

[View in documentation](modeling_mlcd.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...issions and # limitations under the License. from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_mlcd.py_docs.md)

### `configuration_mlcd`

Occurrences: 1

Context: ... ...utils.generic import check_model_inputs from .configuration_mlcd import MLCDVisionConfig   class MLCDMLP(nn.Module...

[View in documentation](modeling_mlcd.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...t=pooled_output,         )   @auto_docstring(     custom_intro="""     The vision model from M_L_C_D without any...

[View in documentation](modeling_mlcd.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ..._embeds], dim=1)          return embeddings   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_mlcd.py_docs.md)

### `embed_dim`

Occurrences: 29

Context: ...nit__()         self.config = config         self.embed_dim = config.hidden_size         self.image_size = co...

[View in documentation](modeling_mlcd.py_docs.md)

### `embedding_dim`

Occurrences: 2

Context: ...ngth, batch_size, -1)  # [seq_length, batch_size, embedding_dim]         attn_output = self.out_proj(attn_output)...

[View in documentation](modeling_mlcd.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ...        hidden_states = inputs_embeds         for encoder_layer in self.layers:             hidden_states = encod...

[View in documentation](modeling_mlcd.py_docs.md)

### `encoder_outputs`

Occurrences: 2

Context: ...tates = self.pre_layrnorm(hidden_states)          encoder_outputs = self.encoder(             inputs_embeds=hidden_...

[View in documentation](modeling_mlcd.py_docs.md)

### `fc_std`

Occurrences: 2

Context: ....num_hidden_layers) ** -0.5) * factor             fc_std = (2 * module.config.hidden_size) ** -0.5 * facto...

[View in documentation](modeling_mlcd.py_docs.md)

### `forward`

Occurrences: 8

Context: ...g.intermediate_size, config.hidden_size)      def forward(self, hidden_states: torch.Tensor) -> torch.Tenso...

[View in documentation](modeling_mlcd.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...CDVisionModel         >>> model = MLCDVisionModel.from_pretrained("DeepGlint-AI/mlcd-vit-bigG-patch14-448")        ...

[View in documentation](modeling_mlcd.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self) -> nn.Module:         return self.vision_mo...

[View in documentation](modeling_mlcd.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      def forward(         self,         i...

[View in documentation](modeling_mlcd.py_docs.md)

### `head_dim`

Occurrences: 14

Context: ... go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim...

[View in documentation](modeling_mlcd.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn.Linear(config.hidden_size,...

[View in documentation](modeling_mlcd.py_docs.md)

### `hidden_size`

Occurrences: 12

Context: ...g.hidden_act]         self.fc1 = nn.Linear(config.hidden_size, config.intermediate_size)         self.fc2 = nn....

[View in documentation](modeling_mlcd.py_docs.md)

### `hidden_states`

Occurrences: 46

Context: ..._size, config.hidden_size)      def forward(self, hidden_states: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_mlcd.py_docs.md)

### `hpos_ids`

Occurrences: 2

Context: ...ition IDs for height and width dimensions         hpos_ids = (             torch.arange(num_patches_height, ...

[View in documentation](modeling_mlcd.py_docs.md)

### `image_size`

Occurrences: 3

Context: ... self.embed_dim = config.hidden_size         self.image_size = config.image_size         self.patch_size = con...

[View in documentation](modeling_mlcd.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...    self.patch_embedding = nn.Conv2d(             in_channels=config.num_channels,             out_channels=sel...

[View in documentation](modeling_mlcd.py_docs.md)

### `in_proj_std`

Occurrences: 6

Context: ...ctor = self.config.initializer_factor             in_proj_std = (module.embed_dim**-0.5) * ((2 * module.config....

[View in documentation](modeling_mlcd.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...port torch import torch.nn as nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_mlcd.py_docs.md)

### `initializer_factor`

Occurrences: 5

Context: ...alize the weights"""         factor = self.config.initializer_factor         if isinstance(module, MLCDVisionEmbedding...

[View in documentation](modeling_mlcd.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...(module.patch_embedding.weight, std=module.config.initializer_range * factor)         elif isinstance(module, MLCDAtt...

[View in documentation](modeling_mlcd.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...:                 Optionally, instead of passing `input_ids` you can choose to directly pass an embedded repr...

[View in documentation](modeling_mlcd.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...onConfig     main_input_name = "pixel_values"     input_modalities = "image"     _no_split_modules = ["MLCDEncoderLa...

[View in documentation](modeling_mlcd.py_docs.md)

### `inputs_embeds`

Occurrences: 4

Context: ...g = False      def forward(         self,         inputs_embeds: torch.FloatTensor,         position_embeddings: ...

[View in documentation](modeling_mlcd.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...  self.fc1 = nn.Linear(config.hidden_size, config.intermediate_size)         self.fc2 = nn.Linear(config.intermediate...

[View in documentation](modeling_mlcd.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 1

Context: ...ions).expand((1, -1)), persistent=False)      def interpolate_pos_encoding(self, embeddings: torch.Tensor, height: int, widt...

[View in documentation](modeling_mlcd.py_docs.md)

### `inv_freq`

Occurrences: 9

Context: ...tates   class MLCDRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_mlcd.py_docs.md)

### `is_causal`

Occurrences: 3

Context: ...f.dropout = config.attention_dropout         self.is_causal = False          self.k_proj = nn.Linear(self.emb...

[View in documentation](modeling_mlcd.py_docs.md)

### `is_tracing`

Occurrences: 1

Context: ...for dynamic input shapes         if not torch.jit.is_tracing() and num_patches == num_positions and height == ...

[View in documentation](modeling_mlcd.py_docs.md)

### `k_embed`

Occurrences: 4

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     q_embed ...

[View in documentation](modeling_mlcd.py_docs.md)

### `k_proj`

Occurrences: 3

Context: ...pout         self.is_causal = False          self.k_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_mlcd.py_docs.md)

### `k_v_seq_len`

Occurrences: 1

Context: ...       Attention mask of shape `(batch, 1, q_len, k_v_seq_len)` where padding elements are indicated by very la...

[View in documentation](modeling_mlcd.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...         out_channels=self.embed_dim,             kernel_size=self.patch_size,             stride=self.patch_si...

[View in documentation](modeling_mlcd.py_docs.md)

### `key_states`

Occurrences: 9

Context: ...     **kwargs: Unpack[TransformersKwargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)    ...

[View in documentation](modeling_mlcd.py_docs.md)

### `last_hidden_state`

Occurrences: 6

Context: ...   )          return BaseModelOutput(             last_hidden_state=hidden_states,         )   @auto_docstring class ...

[View in documentation](modeling_mlcd.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...r_norm1 = nn.LayerNorm(self.embed_dim, eps=config.layer_norm_eps)         self.mlp = MLCDMLP(config)         self....

[View in documentation](modeling_mlcd.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...reTrainedModel):     config: MLCDVisionConfig     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_mlcd.py_docs.md)

### `max_grid_size`

Occurrences: 2

Context: ...onal embeddings for the maximum grid size         max_grid_size = max(num_patches_height, num_patches_width)     ...

[View in documentation](modeling_mlcd.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_mlcd.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPoolin...

[View in documentation](modeling_mlcd.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...seModelOutput, BaseModelOutputWithPooling from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_mlcd.py_docs.md)

### `modular_mlcd`

Occurrences: 2

Context: ...cally generated from src/transformers/models/mlcd/modular_mlcd.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_mlcd.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...=-1)   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_mlcd.py_docs.md)

### `new_height`

Occurrences: 2

Context: ... 1:]          dim = embeddings.shape[-1]          new_height = height // self.patch_size         new_width = w...

[View in documentation](modeling_mlcd.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...   new_height = height // self.patch_size         new_width = width // self.patch_size          sqrt_num_posi...

[View in documentation](modeling_mlcd.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...   "attentions": MLCDAttention,     }      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_mlcd.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim)     """     batch, num_key_val...

[View in documentation](modeling_mlcd.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...dding = nn.Conv2d(             in_channels=config.num_channels,             out_channels=self.embed_dim,        ...

[View in documentation](modeling_mlcd.py_docs.md)

### `num_heads`

Occurrences: 12

Context: ... self.embed_dim = config.hidden_size         self.num_heads = config.num_attention_heads         self.head_di...

[View in documentation](modeling_mlcd.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ..."""     Transformer encoder consisting of `config.num_hidden_layers` self attention layers. Each layer is a     [`MLC...

[View in documentation](modeling_mlcd.py_docs.md)

### `num_key_value_groups`

Occurrences: 4

Context: ...wargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_mlcd.py_docs.md)

### `num_key_value_heads`

Occurrences: 4

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_mlcd.py_docs.md)

### `num_patches`

Occurrences: 4

Context: ...,             bias=False,         )          self.num_patches = (self.image_size // self.patch_size) ** 2      ...

[View in documentation](modeling_mlcd.py_docs.md)

### `num_patches_height`

Occurrences: 7

Context: ...nv_freq, persistent=False)      def forward(self, num_patches_height: int, num_patches_width: int) -> torch.Tensor:   ...

[View in documentation](modeling_mlcd.py_docs.md)

### `num_patches_width`

Occurrences: 7

Context: ...)      def forward(self, num_patches_height: int, num_patches_width: int) -> torch.Tensor:         """         Calcul...

[View in documentation](modeling_mlcd.py_docs.md)

### `num_positions`

Occurrences: 5

Context: ....image_size // self.patch_size) ** 2         self.num_positions = self.num_patches + 1         self.register_buff...

[View in documentation](modeling_mlcd.py_docs.md)

### `orig_k_dtype`

Occurrences: 2

Context: ...or, torch.Tensor]:     orig_q_dtype = q.dtype     orig_k_dtype = k.dtype     q, k = q.float(), k.float()     cos...

[View in documentation](modeling_mlcd.py_docs.md)

### `orig_q_dtype`

Occurrences: 2

Context: ...ensor ) -> tuple[torch.Tensor, torch.Tensor]:     orig_q_dtype = q.dtype     orig_k_dtype = k.dtype     q, k = q...

[View in documentation](modeling_mlcd.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...     in_channels=config.num_channels,             out_channels=self.embed_dim,             kernel_size=self.patc...

[View in documentation](modeling_mlcd.py_docs.md)

### `out_proj`

Occurrences: 3

Context: ...near(self.embed_dim, self.embed_dim)         self.out_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_mlcd.py_docs.md)

### `out_proj_std`

Occurrences: 2

Context: ....num_hidden_layers) ** -0.5) * factor             out_proj_std = (module.embed_dim**-0.5) * factor             i...

[View in documentation](modeling_mlcd.py_docs.md)

### `output_attentions`

Occurrences: 1

Context: ...grad():         ...     outputs = model(**inputs, output_attentions=True)          >>> features = outputs.last_hidden...

[View in documentation](modeling_mlcd.py_docs.md)

### `patch_embedding`

Occurrences: 5

Context: ...ameter(torch.randn(self.embed_dim))          self.patch_embedding = nn.Conv2d(             in_channels=config.num_c...

[View in documentation](modeling_mlcd.py_docs.md)

### `patch_embeds`

Occurrences: 5

Context: ...ype = self.patch_embedding.weight.dtype         # patch_embeds -> shape = [batch, width, grid, grid]         pat...

[View in documentation](modeling_mlcd.py_docs.md)

### `patch_pos_embed`

Occurrences: 10

Context: ...ass_pos_embed = position_embedding[:, :1]         patch_pos_embed = position_embedding[:, 1:]          dim = embedd...

[View in documentation](modeling_mlcd.py_docs.md)

### `patch_size`

Occurrences: 9

Context: ... self.image_size = config.image_size         self.patch_size = config.patch_size          self.class_embedding...

[View in documentation](modeling_mlcd.py_docs.md)

### `pixel_values`

Occurrences: 13

Context: ..., patch_pos_embed), dim=1)      def forward(self, pixel_values: torch.FloatTensor) -> torch.Tensor:         batc...

[View in documentation](modeling_mlcd.py_docs.md)

### `pooled_output`

Occurrences: 4

Context: ...   last_hidden_state = encoder_outputs[0]         pooled_output = last_hidden_state[:, 0, :]         pooled_outpu...

[View in documentation](modeling_mlcd.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ... last_hidden_state=last_hidden_state,             pooler_output=pooled_output,         )   @auto_docstring(     c...

[View in documentation](modeling_mlcd.py_docs.md)

### `pos_emb_std`

Occurrences: 2

Context: ...ctor = self.config.initializer_factor             pos_emb_std = (module.config.hidden_size // module.config.num...

[View in documentation](modeling_mlcd.py_docs.md)

### `pos_ids`

Occurrences: 2

Context: ...     # Flatten and stack the position IDs         pos_ids = torch.stack([hpos_ids.flatten(), wpos_ids.flatt...

[View in documentation](modeling_mlcd.py_docs.md)

### `position_embedding`

Occurrences: 6

Context: ...    num_patches = embeddings.shape[1] - 1         position_embedding = self.position_embedding.weight.unsqueeze(0)    ...

[View in documentation](modeling_mlcd.py_docs.md)

### `position_embeddings`

Occurrences: 13

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modeling_mlcd.py_docs.md)

### `position_ids`

Occurrences: 2

Context: ...elf.num_patches + 1         self.register_buffer("position_ids", torch.arange(self.num_positions).expand((1, -1)...

[View in documentation](modeling_mlcd.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self) -> nn.Modul...

[View in documentation](modeling_mlcd.py_docs.md)

### `post_layernorm`

Occurrences: 2

Context: ...  self.encoder = MLCDEncoder(config)         self.post_layernorm = nn.LayerNorm(embed_dim, eps=config.layer_norm_e...

[View in documentation](modeling_mlcd.py_docs.md)

### `pre_layrnorm`

Occurrences: 2

Context: ...dings = MLCDVisionEmbeddings(config)         self.pre_layrnorm = nn.LayerNorm(embed_dim, eps=config.layer_norm_e...

[View in documentation](modeling_mlcd.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_mlcd.py_docs.md)

### `q_embed`

Occurrences: 4

Context: ...queeze(-2).float(), sin.unsqueeze(-2).float()     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_mlcd.py_docs.md)

### `q_len`

Occurrences: 1

Context: ...              Attention mask of shape `(batch, 1, q_len, k_v_seq_len)` where padding elements are indicat...

[View in documentation](modeling_mlcd.py_docs.md)

### `q_proj`

Occurrences: 3

Context: ...near(self.embed_dim, self.embed_dim)         self.q_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_mlcd.py_docs.md)

### `query_states`

Occurrences: 6

Context: ...ch_size, seq_length, num_heads, head_dim]         query_states = self.q_proj(hidden_states).reshape((batch_size,...

[View in documentation](modeling_mlcd.py_docs.md)

### `register_buffer`

Occurrences: 3

Context: ...):     inv_freq: torch.Tensor  # fix linting for `register_buffer`      def __init__(self, dim: int, theta: float =...

[View in documentation](modeling_mlcd.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_mlcd.py_docs.md)

### `repeat_kv`

Occurrences: 3

Context: ...: Unpack[TransformersKwargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_state...

[View in documentation](modeling_mlcd.py_docs.md)

### `requests`

Occurrences: 2

Context: ...   Example:          ```python         >>> import requests         >>> from PIL import Image         >>> fro...

[View in documentation](modeling_mlcd.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...raw)         >>> inputs = processor(images=image, return_tensors="pt")          >>> with torch.no_grad():         ...

[View in documentation](modeling_mlcd.py_docs.md)

### `rotary_pos_emb`

Occurrences: 9

Context: ... the embeddings based on the position IDs         rotary_pos_emb = rotary_pos_emb_full[pos_ids].flatten(1)        ...

[View in documentation](modeling_mlcd.py_docs.md)

### `rotary_pos_emb_full`

Occurrences: 2

Context: ...v_freq.device, dtype=self.inv_freq.dtype)         rotary_pos_emb_full = torch.outer(seq, self.inv_freq)          # Sele...

[View in documentation](modeling_mlcd.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...ous()      return attn_output, attn_weights   def rotate_half(x):     """Rotates half the hidden dims of the in...

[View in documentation](modeling_mlcd.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ... self.embed_dim = config.hidden_size         self.self_attn = MLCDAttention(config)         self.layer_norm1 ...

[View in documentation](modeling_mlcd.py_docs.md)

### `seq_len`

Occurrences: 3

Context: ...             Input to the layer of shape `(batch, seq_len, embed_dim)`.                 Represents the hidd...

[View in documentation](modeling_mlcd.py_docs.md)

### `seq_length`

Occurrences: 10

Context: ...pe: Batch x Time x Channel"""         batch_size, seq_length = hidden_states.shape[:-1]          # Each of sha...

[View in documentation](modeling_mlcd.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ...mbeds (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):                 Optionally, inst...

[View in documentation](modeling_mlcd.py_docs.md)

### `sqrt_num_positions`

Occurrences: 3

Context: ...    new_width = width // self.patch_size          sqrt_num_positions = torch_int(num_positions**0.5)         patch_pos...

[View in documentation](modeling_mlcd.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...CDVisionConfig     base_model_prefix = "mlcd"     supports_gradient_checkpointing = True     accepts_loss_kwargs = False     _suppo...

[View in documentation](modeling_mlcd.py_docs.md)

### `target_dtype`

Occurrences: 2

Context: ...       batch_size = pixel_values.shape[0]         target_dtype = self.patch_embedding.weight.dtype         # pat...

[View in documentation](modeling_mlcd.py_docs.md)

### `tie_last_hidden_states`

Occurrences: 1

Context: ...beddings.patch_embedding      @check_model_inputs(tie_last_hidden_states=False)     @auto_docstring     def forward(      ...

[View in documentation](modeling_mlcd.py_docs.md)

### `torch`

Occurrences: 71

Context: ...llable from typing import Optional, Union  import torch import torch.nn as nn  from ... import initializa...

[View in documentation](modeling_mlcd.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...yping import Optional, Union  import torch import torch.nn as nn  from ... import initialization as init fro...

[View in documentation](modeling_mlcd.py_docs.md)

### `torch_int`

Occurrences: 2

Context: ....utils import TransformersKwargs, auto_docstring, torch_int from ...utils.generic import check_model_inputs f...

[View in documentation](modeling_mlcd.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...   This file was automatically generated from src/transformers/models/mlcd/modular_mlcd.py. #               Do N...

[View in documentation](modeling_mlcd.py_docs.md)

### `typing`

Occurrences: 1

Context: ...icense. from collections.abc import Callable from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_mlcd.py_docs.md)

### `v_proj`

Occurrences: 3

Context: ...near(self.embed_dim, self.embed_dim)         self.v_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_mlcd.py_docs.md)

### `value_states`

Occurrences: 6

Context: ...= repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_key_value_groups)  ...

[View in documentation](modeling_mlcd.py_docs.md)

### `vision_model`

Occurrences: 3

Context: ...g):         super().__init__(config)         self.vision_model = MLCDVisionTransformer(config)         # Initial...

[View in documentation](modeling_mlcd.py_docs.md)

### `vision_rotary_embedding`

Occurrences: 2

Context: ...mbed_dim, eps=config.layer_norm_eps)         self.vision_rotary_embedding = MLCDRotaryEmbedding(config.hidden_size // confi...

[View in documentation](modeling_mlcd.py_docs.md)

### `vision_transformer`

Occurrences: 2

Context: ...ino/blob/de9ee3df6cf39fac952ab558447af1fa1365362a/vision_transformer.py#L174-L194, and         - https://github.com/fa...

[View in documentation](modeling_mlcd.py_docs.md)

### `wpos_ids`

Occurrences: 2

Context: ...).expand(-1, num_patches_width)         )         wpos_ids = (             torch.arange(num_patches_width, d...

[View in documentation](modeling_mlcd.py_docs.md)

