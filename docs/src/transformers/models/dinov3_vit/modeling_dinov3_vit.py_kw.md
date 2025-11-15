# Keywords: modeling_dinov3_vit.py

**File**: `src/transformers/models/dinov3_vit/modeling_dinov3_vit.py`
**Keywords extracted**: 177

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 3

Context: ...elOutputWithPooling from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `BackboneMixin`

Occurrences: 2

Context: ..._return_tuple from ...utils.backbone_utils import BackboneMixin from ...utils.generic import check_model_inputs f...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `BackboneOutput`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import BackboneOutput, BaseModelOutputWithPooling from ...modeling_util...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 3

Context: ...r from ...modeling_outputs import BackboneOutput, BaseModelOutputWithPooling from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `BoolTensor`

Occurrences: 1

Context: ...ing:         r"""         bool_masked_pos (`torch.BoolTensor` of shape `(batch_size, sequence_length)`):      ...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...License.  import math from collections.abc import Callable from typing import Optional  import numpy as np i...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `ConvNets`

Occurrences: 1

Context: ...m - 1)  # work with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape,...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `DINOv3ViTAttention`

Occurrences: 3

Context: ...ens, k_patches), dim=-2)      return q, k   class DINOv3ViTAttention(nn.Module):     """     Multi-headed attention co...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `DINOv3ViTBackbone`

Occurrences: 2

Context: ...ler_output=pooled_output)   @auto_docstring class DINOv3ViTBackbone(DINOv3ViTPreTrainedModel, BackboneMixin):     def...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `DINOv3ViTConfig`

Occurrences: 7

Context: ...odel_inputs from .configuration_dinov3_vit import DINOv3ViTConfig   class DINOv3ViTEmbeddings(nn.Module):     """  ...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `DINOv3ViTDropPath`

Occurrences: 2

Context: ...p_prob) * random_tensor     return output   class DINOv3ViTDropPath(nn.Module):     """Drop paths (Stochastic Depth) ...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `DINOv3ViTEmbeddings`

Occurrences: 4

Context: ...uration_dinov3_vit import DINOv3ViTConfig   class DINOv3ViTEmbeddings(nn.Module):     """     Construct the CLS token, ...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `DINOv3ViTGatedMLP`

Occurrences: 2

Context: ...f.down_proj(self.act_fn(self.up_proj(x)))   class DINOv3ViTGatedMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `DINOv3ViTLayer`

Occurrences: 5

Context: ...self.up_proj(x))         return down_proj   class DINOv3ViTLayer(GradientCheckpointingLayer):     """This correspo...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `DINOv3ViTLayerScale`

Occurrences: 4

Context: ...         return attn_output, attn_weights   class DINOv3ViTLayerScale(nn.Module):     def __init__(self, config) -> Non...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `DINOv3ViTMLP`

Occurrences: 2

Context: ...str:         return f"p={self.drop_prob}"   class DINOv3ViTMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `DINOv3ViTModel`

Occurrences: 2

Context: ....config.layerscale_value)   @auto_docstring class DINOv3ViTModel(DINOv3ViTPreTrainedModel):     def __init__(self,...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `DINOv3ViTPreTrainedModel`

Occurrences: 4

Context: ...     return hidden_states   @auto_docstring class DINOv3ViTPreTrainedModel(PreTrainedModel):     config: DINOv3ViTConfig    ...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `DINOv3ViTRopePositionEmbedding`

Occurrences: 3

Context: ... = coords * rescale_hw      return coords   class DINOv3ViTRopePositionEmbedding(nn.Module):     inv_freq: torch.Tensor      def _...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BackboneOutput, B...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨 # coding=utf-8 # Copyright 2025 Meta AI and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `LayerNorm`

Occurrences: 5

Context: ...      super().__init__()          self.norm1 = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)   ...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...PositionEmbedding(config)         self.layer = nn.ModuleList([DINOv3ViTLayer(config) for _ in range(config.num...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `Optional`

Occurrences: 15

Context: ...ollections.abc import Callable from typing import Optional  import numpy as np import torch from torch impor...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...py...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `TransformersKwargs`

Occurrences: 5

Context: ..._compatible_method_lru_cache from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.b...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `Unpack`

Occurrences: 5

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...pytorch_utils import compile_compatible_m...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `__init__`

Occurrences: 20

Context: ..., position and patch embeddings.     """      def __init__(self, config: DINOv3ViTConfig):         super()._...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...ViTAttention,     }      @torch.no_grad()     def _init_weights(self, module) -> None:         """Initialize the ...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `act_fn`

Occurrences: 4

Context: ...f.hidden_size, bias=config.mlp_bias)         self.act_fn = ACT2FN[config.hidden_act]      def forward(self...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `apply_layernorm`

Occurrences: 1

Context: ...utput = hidden_state             elif self.config.apply_layernorm:                 hidden_state = self.norm(hidden_...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ...ous()      return attn_output, attn_weights   def apply_rotary_pos_emb(     q: torch.Tensor, k: torch.Tensor, cos: torch...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ....is_causal = False          self.dropout = config.attention_dropout         self.k_proj = nn.Linear(self.embed_dim, s...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ..._emb(query_states, key_states, cos, sin)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `attention_mask`

Occurrences: 10

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: Optional[fl...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...y" and "key" to get the raw attention scores.     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `augment_patches_center_coordinates`

Occurrences: 2

Context: ...ords = 2.0 * coords - 1.0     return coords   def augment_patches_center_coordinates(     coords: torch.Tensor,     shift: Optional[fl...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `auto_docstring`

Occurrences: 5

Context: ...ru_cache from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.backbone_utils im...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...s, auto_docstring, can_return_tuple from ...utils.backbone_utils import BackboneMixin from ...utils.generic import...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...PreTrainedModel):     config: DINOv3ViTConfig     base_model_prefix = "dinov3_vit"     main_input_name = "pixel_value...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `batch_size`

Occurrences: 13

Context: ...al[torch.Tensor] = None) -> torch.Tensor:         batch_size = pixel_values.shape[0]         target_dtype = se...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `bool_masked_pos`

Occurrences: 7

Context: ...    def forward(self, pixel_values: torch.Tensor, bool_masked_pos: Optional[torch.Tensor] = None) -> torch.Tensor: ...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.backbone_utils import BackboneMixin...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `check_model_inputs`

Occurrences: 3

Context: ...import BackboneMixin from ...utils.generic import check_model_inputs from .configuration_dinov3_vit import DINOv3ViTCo...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `cls_token`

Occurrences: 5

Context: ...nit__()         self.config = config         self.cls_token = nn.Parameter(torch.randn(1, 1, config.hidden_si...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... limitations under the License.  import math from collections.abc import Callable from typing import Optional  impo...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `compile_compatible_method_lru_cache`

Occurrences: 2

Context: ..._utils import Unpack from ...pytorch_utils import compile_compatible_method_lru_cache from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `coords_h`

Occurrences: 4

Context: ...patch center, normalized to [-1, +1].     """     coords_h = torch.arange(0.5, num_patches_h, dtype=dtype, d...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `coords_w`

Occurrences: 4

Context: ...5, num_patches_h, dtype=dtype, device=device)     coords_w = torch.arange(0.5, num_patches_w, dtype=dtype, d...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...ize          device = pixel_values.device         device_type = device.type if isinstance(device.type, str) and...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `down_proj`

Occurrences: 6

Context: ...rmediate_size, bias=config.mlp_bias)         self.down_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `drop_path`

Occurrences: 5

Context: ...         return hidden_state * self.lambda1   def drop_path(input: torch.Tensor, drop_prob: float = 0.0, trai...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `drop_path_rate`

Occurrences: 2

Context: ...        self.drop_path = DINOv3ViTDropPath(config.drop_path_rate) if config.drop_path_rate > 0.0 else nn.Identity(...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `drop_prob`

Occurrences: 8

Context: ...self.lambda1   def drop_path(input: torch.Tensor, drop_prob: float = 0.0, training: bool = False) -> torch.Te...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ... :]     return torch.cat((-x2, x1), dim=-1)   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `embed_dim`

Occurrences: 10

Context: ...nit__()         self.config = config         self.embed_dim = config.hidden_size         self.num_heads = con...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...n_states, self.drop_prob, self.training)      def extra_repr(self) -> str:         return f"p={self.drop_prob}...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `feature_maps`

Occurrences: 4

Context: ...r(self.config, "num_register_tokens", 0)          feature_maps = []         sequence_output = None         last_...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `forward`

Occurrences: 10

Context: ...size, stride=config.patch_size         )      def forward(self, pixel_values: torch.Tensor, bool_masked_pos...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...iate_size = config.intermediate_size         self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.patch_embed...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `get_patches_center_coordinates`

Occurrences: 2

Context: ...mpile_compatible_method_lru_cache(maxsize=32) def get_patches_center_coordinates(     num_patches_h: int, num_patches_w: int, dtyp...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...den_size, eps=config.layer_norm_eps)         self.gradient_checkpointing = False         # Initialize weights and apply fi...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `head_dim`

Occurrences: 11

Context: ...       self.base = config.rope_theta         self.head_dim = config.hidden_size // config.num_attention_head...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ...fig.mlp_bias)         self.act_fn = ACT2FN[config.hidden_act]      def forward(self, x):         return self.d...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `hidden_size`

Occurrences: 22

Context: ...cls_token = nn.Parameter(torch.randn(1, 1, config.hidden_size))         self.mask_token = nn.Parameter(torch.ze...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `hidden_state`

Occurrences: 9

Context: ....ones(config.hidden_size))      def forward(self, hidden_state: torch.Tensor) -> torch.Tensor:         return hi...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `hidden_states`

Occurrences: 37

Context: ...roj_bias)      def forward(         self,         hidden_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `image_height`

Occurrences: 2

Context: ...tes.append(hidden_states)          batch_size, _, image_height, image_width = pixel_values.shape         patch_s...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...tention_heads         self.num_patches_h = config.image_size // config.patch_size         self.num_patches_w =...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `image_width`

Occurrences: 2

Context: ...den_states)          batch_size, _, image_height, image_width = pixel_values.shape         patch_size = self.co...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `initializer_range`

Occurrences: 3

Context: ..._normal_(module.weight, mean=0.0, std=self.config.initializer_range)             if module.bias is not None:         ...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...ov3_vit"     main_input_name = "pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = T...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `intermediate_size`

Occurrences: 9

Context: ...elf.hidden_size = config.hidden_size         self.intermediate_size = config.intermediate_size         self.up_proj =...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `inv_freq`

Occurrences: 5

Context: ...ss DINOv3ViTRopePositionEmbedding(nn.Module):     inv_freq: torch.Tensor      def __init__(self, config: DIN...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `is_causal`

Occurrences: 2

Context: ...m = self.embed_dim // self.num_heads         self.is_causal = False          self.scaling = self.head_dim**-0...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `jitter_hw`

Occurrences: 4

Context: ...ne:         jitter_range = np.log(jitter)         jitter_hw = torch.empty((1, 2), device=coords.device, dtype...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `jitter_range`

Occurrences: 3

Context: ...itter, jitter]     if jitter is not None:         jitter_range = np.log(jitter)         jitter_hw = torch.empty(...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `k_patches`

Occurrences: 5

Context: ...okens, num_patches), dim=-2)     k_prefix_tokens, k_patches = k.split((num_prefix_tokens, num_patches), dim=-...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `k_prefix_tokens`

Occurrences: 2

Context: ...lit((num_prefix_tokens, num_patches), dim=-2)     k_prefix_tokens, k_patches = k.split((num_prefix_tokens, num_patc...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...f.dropout = config.attention_dropout         self.k_proj = nn.Linear(self.embed_dim, self.embed_dim, bias=...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `keep_prob`

Occurrences: 3

Context: ... == 0.0 or not training:         return input     keep_prob = 1 - drop_prob     shape = (input.shape[0],) + (...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...         config.num_channels, config.hidden_size, kernel_size=config.patch_size, stride=config.patch_size      ...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `key_bias`

Occurrences: 1

Context: ...inear(self.embed_dim, self.embed_dim, bias=config.key_bias)         self.v_proj = nn.Linear(self.embed_dim, ...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `key_states`

Occurrences: 6

Context: ...query_states = self.q_proj(hidden_states)         key_states = self.k_proj(hidden_states)         value_states...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ... 0, :]          return BaseModelOutputWithPooling(last_hidden_state=sequence_output, pooler_output=pooled_output)   @...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `last_stage_idx`

Occurrences: 2

Context: ..._maps = []         sequence_output = None         last_stage_idx = len(self.stage_names) - 1         for idx, (sta...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `layer_module`

Occurrences: 4

Context: ...elf.rope_embeddings(pixel_values)          for i, layer_module in enumerate(self.layer):             hidden_stat...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...rm1 = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.attention = DINOv3ViTAttention(conf...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `layerscale_value`

Occurrences: 2

Context: ...it__()         self.lambda1 = nn.Parameter(config.layerscale_value * torch.ones(config.hidden_size))      def forwar...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `lru_cache`

Occurrences: 1

Context: ... better to compute patch_coords dynamically (with lru_cache).             patch_coords = get_patches_center_c...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...iTConfig     base_model_prefix = "dinov3_vit"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `mask_token`

Occurrences: 5

Context: ...rch.randn(1, 1, config.hidden_size))         self.mask_token = nn.Parameter(torch.zeros(1, 1, config.hidden_si...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `math`

Occurrences: 2

Context: ...ions and # limitations under the License.  import math from collections.abc import Callable from typing ...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `mlp_bias`

Occurrences: 5

Context: ....hidden_size, self.intermediate_size, bias=config.mlp_bias)         self.down_proj = nn.Linear(self.intermed...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BackboneOutput, BaseModelOutputWithPooling...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ackboneOutput, BaseModelOutputWithPooling from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...ttentions": DINOv3ViTAttention,     }      @torch.no_grad()     def _init_weights(self, module) -> None:   ...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ...     self.head_dim = config.hidden_size // config.num_attention_heads         self.num_patches_h = config.image_size //...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `num_channels`

Occurrences: 2

Context: ....patch_embeddings = nn.Conv2d(             config.num_channels, config.hidden_size, kernel_size=config.patch_siz...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `num_features`

Occurrences: 1

Context: ...self.gradient_checkpointing = False          self.num_features = [config.hidden_size for _ in range(config.num_h...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `num_heads`

Occurrences: 5

Context: ... self.embed_dim = config.hidden_size         self.num_heads = config.num_attention_heads         self.head_di...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `num_hidden_layers`

Occurrences: 3

Context: ...ist([DINOv3ViTLayer(config) for _ in range(config.num_hidden_layers)])         self.norm = nn.LayerNorm(config.hidden...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `num_patches`

Occurrences: 5

Context: ...ize, num_channels, height, width) -> (batch_size, num_patches, hidden_size)         patch_embeddings = self.pat...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `num_patches_h`

Occurrences: 7

Context: ...xsize=32) def get_patches_center_coordinates(     num_patches_h: int, num_patches_w: int, dtype: torch.dtype, dev...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `num_patches_height`

Occurrences: 2

Context: ...      patch_size = self.config.patch_size         num_patches_height = image_height // patch_size         num_patches_...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `num_patches_w`

Occurrences: 7

Context: ...tches_center_coordinates(     num_patches_h: int, num_patches_w: int, dtype: torch.dtype, device: torch.device ) ...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `num_patches_width`

Occurrences: 2

Context: ...tches_height = image_height // patch_size         num_patches_width = image_width // patch_size          num_prefix =...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `num_prefix`

Occurrences: 2

Context: ...atches_width = image_width // patch_size          num_prefix = 1 + getattr(self.config, "num_register_tokens",...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `num_prefix_tokens`

Occurrences: 3

Context: ...= q.shape[-2]     num_patches = sin.shape[-2]     num_prefix_tokens = num_tokens - num_patches  # cls token + registe...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `num_register_tokens`

Occurrences: 3

Context: ...ister_tokens = nn.Parameter(torch.empty(1, config.num_register_tokens, config.hidden_size))         self.patch_embeddin...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `num_tokens`

Occurrences: 2

Context: ...using the Rotary Position Embedding.     """      num_tokens = q.shape[-2]     num_patches = sin.shape[-2]    ...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...port Callable from typing import Optional  import numpy as np import torch from torch import nn  from ......

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...f.embed_dim, bias=config.query_bias)         self.o_proj = nn.Linear(self.embed_dim, self.embed_dim, bias=...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `out_features`

Occurrences: 1

Context: ...(hidden_state)              if stage_name in self.out_features:                 patch_tokens = hidden_state[:, n...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `output_hidden_states`

Occurrences: 1

Context: ...self,         pixel_values: torch.Tensor,         output_hidden_states: Optional[bool] = None,         **kwargs: Unpack[...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `patch_coords`

Occurrences: 6

Context: ...            # Although we could precompute static patch_coords from image_size and patch_size in the config,    ...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `patch_embeddings`

Occurrences: 14

Context: ...egister_tokens, config.hidden_size))         self.patch_embeddings = nn.Conv2d(             config.num_channels, con...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `patch_size`

Occurrences: 11

Context: ..._channels, config.hidden_size, kernel_size=config.patch_size, stride=config.patch_size         )      def forw...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `patch_tokens`

Occurrences: 4

Context: ... stage_name in self.out_features:                 patch_tokens = hidden_state[:, num_prefix:, :]                ...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `pixel_values`

Occurrences: 19

Context: ...onfig.patch_size         )      def forward(self, pixel_values: torch.Tensor, bool_masked_pos: Optional[torch.Te...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `pooled_output`

Occurrences: 2

Context: ...equence_output = self.norm(hidden_states)         pooled_output = sequence_output[:, 0, :]          return BaseMo...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...putWithPooling(last_hidden_state=sequence_output, pooler_output=pooled_output)   @auto_docstring class DINOv3ViTB...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `pos_embed_jitter`

Occurrences: 1

Context: ...bed_shift,                     jitter=self.config.pos_embed_jitter,                     rescale=self.config.pos_embe...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `pos_embed_rescale`

Occurrences: 1

Context: ...d_jitter,                     rescale=self.config.pos_embed_rescale,                 )              # (height * width...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `pos_embed_shift`

Occurrences: 1

Context: ...tch_coords,                     shift=self.config.pos_embed_shift,                     jitter=self.config.pos_embed...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `position_embeddings`

Occurrences: 11

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...pytorch_utils import compil...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `proj_bias`

Occurrences: 1

Context: ...inear(self.embed_dim, self.embed_dim, bias=config.proj_bias)      def forward(         self,         hidden_s...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ...el from ...processing_utils import Unpack from ...pytorch_utils import compile_compatible_method_lru_cache from ....

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `q_patches`

Occurrences: 5

Context: ...cls token + register tokens      q_prefix_tokens, q_patches = q.split((num_prefix_tokens, num_patches), dim=-...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `q_prefix_tokens`

Occurrences: 2

Context: ...- num_patches  # cls token + register tokens      q_prefix_tokens, q_patches = q.split((num_prefix_tokens, num_patc...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ....embed_dim, bias=config.value_bias)          self.q_proj = nn.Linear(self.embed_dim, self.embed_dim, bias=...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `query_bias`

Occurrences: 1

Context: ...inear(self.embed_dim, self.embed_dim, bias=config.query_bias)         self.o_proj = nn.Linear(self.embed_dim, ...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `query_states`

Occurrences: 6

Context: ..._size, patches, _ = hidden_states.size()          query_states = self.q_proj(hidden_states)         key_states =...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `random_scale`

Occurrences: 1

Context: ... config,             # the model was trained with random_scale, so it can process images of varying sizes.      ...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `random_tensor`

Occurrences: 3

Context: ...k with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape, dtype=input.dtype...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ...pe=torch.float32)  # (head_dim / 4,)         self.register_buffer("inv_freq", inv_freq, persistent=False)      def ...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `register_tokens`

Occurrences: 5

Context: ...rch.zeros(1, 1, config.hidden_size))         self.register_tokens = nn.Parameter(torch.empty(1, config.num_register...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `rescale_hw`

Occurrences: 4

Context: ...:         rescale_range = np.log(rescale)         rescale_hw = torch.empty(1, device=coords.device, dtype=coor...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `rescale_range`

Occurrences: 3

Context: ...ale, rescale]     if rescale is not None:         rescale_range = np.log(rescale)         rescale_hw = torch.empt...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `reshape_hidden_states`

Occurrences: 1

Context: ...:, num_prefix:, :]                 if self.config.reshape_hidden_states:                     fmap = (                    ...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `rope_embeddings`

Occurrences: 4

Context: ...ddings = DINOv3ViTEmbeddings(config)         self.rope_embeddings = DINOv3ViTRopePositionEmbedding(config)         ...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...  self.config = config         self.base = config.rope_theta         self.head_dim = config.hidden_size // con...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...rn cos.to(dtype=dtype), sin.to(dtype=dtype)   def rotate_half(x):     """Rotates half the hidden dims of the in...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...ed_pos (`torch.BoolTensor` of shape `(batch_size, sequence_length)`):             Boolean masked positions. Indicat...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `sequence_output`

Occurrences: 6

Context: ...dings=position_embeddings,             )          sequence_output = self.norm(hidden_states)         pooled_output ...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `shift_hw`

Occurrences: 4

Context: ...[-shift, shift]     if shift is not None:         shift_hw = torch.empty((1, 2), device=coords.device, dtype...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `stage_hidden_states`

Occurrences: 3

Context: ...ngs = self.rope_embeddings(pixel_values)          stage_hidden_states: list[torch.Tensor] = [hidden_states]          fo...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `stage_name`

Occurrences: 2

Context: ...idx = len(self.stage_names) - 1         for idx, (stage_name, hidden_state) in enumerate(zip(self.stage_names,...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `stage_names`

Occurrences: 2

Context: ...e_output = None         last_stage_idx = len(self.stage_names) - 1         for idx, (stage_name, hidden_state) ...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = True     _no_split_modules = ["DINOv3ViTLayer"]...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `target_dtype`

Occurrences: 2

Context: ...       batch_size = pixel_values.shape[0]         target_dtype = self.patch_embeddings.weight.dtype          # (...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `tie_last_hidden_states`

Occurrences: 1

Context: ...eddings.patch_embeddings      @check_model_inputs(tie_last_hidden_states=False)     @auto_docstring     def forward(      ...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `torch`

Occurrences: 79

Context: ...typing import Optional  import numpy as np import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `trunc_normal_`

Occurrences: 3

Context: ...module, (nn.Linear, nn.Conv2d)):             init.trunc_normal_(module.weight, mean=0.0, std=self.config.initiali...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from typing import Optional  import numpy as np import torch ...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `up_proj`

Occurrences: 4

Context: ...iate_size = config.intermediate_size         self.up_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `use_gated_mlp`

Occurrences: 1

Context: ...ze, eps=config.layer_norm_eps)          if config.use_gated_mlp:             self.mlp = DINOv3ViTGatedMLP(config)...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...elf.embed_dim, bias=config.key_bias)         self.v_proj = nn.Linear(self.embed_dim, self.embed_dim, bias=...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `value_bias`

Occurrences: 1

Context: ...inear(self.embed_dim, self.embed_dim, bias=config.value_bias)          self.q_proj = nn.Linear(self.embed_dim,...

[View in documentation](modeling_dinov3_vit.py_docs.md)

### `value_states`

Occurrences: 4

Context: ...  key_states = self.k_proj(hidden_states)         value_states = self.v_proj(hidden_states)          query_state...

[View in documentation](modeling_dinov3_vit.py_docs.md)

