# Keywords: modeling_vitpose_backbone.py

**File**: `src/transformers/models/vitpose_backbone/modeling_vitpose_backbone.py`
**Keywords extracted**: 139

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...ut, BaseModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `BackboneMixin`

Occurrences: 2

Context: ...ring, logging from ...utils.backbone_utils import BackboneMixin from ...utils.generic import check_model_inputs f...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `BackboneOutput`

Occurrences: 2

Context: ...heckpointingLayer from ...modeling_outputs import BackboneOutput, BaseModelOutput from ...modeling_utils import AL...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `BaseModelOutput`

Occurrences: 4

Context: ...r from ...modeling_outputs import BackboneOutput, BaseModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...mport collections.abc from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BackboneOutput, B...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...f-8 # Copyright 2024 University of Sydney and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `LayerNorm`

Occurrences: 5

Context: ...MoeMLP(config)         self.layernorm_before = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)   ...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...         return output   class VitPoseNaiveMoe(nn.ModuleList):     def __init__(self, config):         super()...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `Optional`

Occurrences: 8

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch VitPose backbone model.  This code is the same as...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, logging from ...utils.backbone_u...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...or width != self.image_size[1]:             raise ValueError(                 f"Input image size ({height}*{wi...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `VitPose`

Occurrences: 2

Context: ...s and # limitations under the License. """PyTorch VitPose backbone model.  This code is the same as the ori...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `VitPoseBackbone`

Occurrences: 8

Context: ...odels.vit.modeling_vit.ViTSelfAttention with ViT->VitPoseBackbone class VitPoseBackboneSelfAttention(nn.Module):   ...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `VitPoseBackboneAttention`

Occurrences: 2

Context: ..._vit.ViTAttention with ViT->VitPoseBackbone class VitPoseBackboneAttention(nn.Module):     def __init__(self, config: VitPos...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `VitPoseBackboneConfig`

Occurrences: 13

Context: ...nputs from .configuration_vitpose_backbone import VitPoseBackboneConfig   logger = logging.get_logger(__name__)   class V...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `VitPoseBackboneEmbeddings`

Occurrences: 5

Context: ...transpose(1, 2)         return embeddings   class VitPoseBackboneEmbeddings(nn.Module):     """     Construct the position an...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `VitPoseBackboneEncoder`

Occurrences: 2

Context: ...ng_vit.ViTEncoder with ViT->VitPoseBackbone class VitPoseBackboneEncoder(nn.Module):     def __init__(self, config: VitPos...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `VitPoseBackboneLayer`

Occurrences: 4

Context: ...    """     The residual connection is defined in VitPoseBackboneLayer instead of here (as is the case with other models...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `VitPoseBackboneMLP`

Occurrences: 2

Context: ...te], dim=-1)          return hidden_state   class VitPoseBackboneMLP(nn.Module):     def __init__(self, config: VitPos...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `VitPoseBackboneMoeMLP`

Occurrences: 2

Context: ...state          return expert_hidden_state   class VitPoseBackboneMoeMLP(nn.Module):     def __init__(self, config: VitPos...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `VitPoseBackbonePatchEmbeddings`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class VitPoseBackbonePatchEmbeddings(nn.Module):     """Image to Patch Embedding."""  ...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `VitPoseBackbonePreTrainedModel`

Occurrences: 3

Context: ...ates else None,         )   @auto_docstring class VitPoseBackbonePreTrainedModel(PreTrainedModel):     config: VitPoseBackboneConf...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `VitPoseBackboneSelfAttention`

Occurrences: 3

Context: ....ViTSelfAttention with ViT->VitPoseBackbone class VitPoseBackboneSelfAttention(nn.Module):     def __init__(self, config: VitPos...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `VitPoseBackboneSelfOutput`

Occurrences: 2

Context: ...vit.ViTSelfOutput with ViT->VitPoseBackbone class VitPoseBackboneSelfOutput(nn.Module):     """     The residual connection i...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `VitPoseNaiveMoe`

Occurrences: 2

Context: ...put, hidden_states)         return output   class VitPoseNaiveMoe(nn.ModuleList):     def __init__(self, config):  ...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `__init__`

Occurrences: 22

Context: ...le):     """Image to Patch Embedding."""      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...elfAttention,     }      @torch.no_grad()     def _init_weights(self, module: Union[nn.Linear, nn.Conv2d, nn.Laye...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `all_head_size`

Occurrences: 5

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ...l[bool] = None,     ) -> BaseModelOutput:         all_hidden_states = [hidden_states] if output_hidden_states else No...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `attention_head_size`

Occurrences: 4

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...states).view(*new_shape).transpose(1, 2)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `attention_mask`

Occurrences: 5

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: Optional[fl...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `attention_output`

Occurrences: 2

Context: ...rm = self.layernorm_before(hidden_states)         attention_output = self.attention(hidden_states_norm)          # f...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `attention_probs`

Occurrences: 2

Context: ...fig._attn_implementation]          context_layer, attention_probs = attention_interface(             self,         ...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...tion_head_size         self.dropout_prob = config.attention_probs_dropout_prob         self.scaling = self.attention_head_size**...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `attn_output`

Occurrences: 4

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `attn_weights`

Occurrences: 9

Context: ...y" and "key" to get the raw attention scores.     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `auto_docstring`

Occurrences: 4

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, logging from ...utils.backbone_utils import Back...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...mersKwargs, auto_docstring, logging from ...utils.backbone_utils import BackboneMixin from ...utils.generic import...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...inedModel):     config: VitPoseBackboneConfig     base_model_prefix = "vit"     main_input_name = "pixel_values"     ...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...or) -> tuple[torch.Tensor, torch.Tensor]:         batch_size = hidden_states.shape[0]         new_shape = batc...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...import BackboneMixin from ...utils.generic import check_model_inputs from .configuration_vitpose_backbone import VitPo...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `collections.abc`

Occurrences: 4

Context: ...ion of a mixture-of-experts MLP layer """  import collections.abc from collections.abc import Callable from typing ...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `configuration_vitpose_backbone`

Occurrences: 1

Context: ... ...utils.generic import check_model_inputs from .configuration_vitpose_backbone import VitPoseBackboneConfig   logger = logging.g...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `context_layer`

Occurrences: 5

Context: ...CTIONS[self.config._attn_implementation]          context_layer, attention_probs = attention_interface(          ...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `current_hidden_state`

Occurrences: 2

Context: ...        selected_index = indices == i             current_hidden_state = self[i](hidden_state) * selected_index         ...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ....config.initializer_range)   @auto_docstring(     custom_intro="""     The VitPose backbone useful for downstrea...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `dataset_index`

Occurrences: 14

Context: ...elf,         hidden_states: torch.Tensor,         dataset_index: Optional[torch.Tensor] = None,     ) -> torch.Te...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `dropout_prob`

Occurrences: 2

Context: ...ion_heads * self.attention_head_size         self.dropout_prob = config.attention_probs_dropout_prob         sel...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...opied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `embed_dim`

Occurrences: 2

Context: ...       num_channels = config.num_channels         embed_dim = config.hidden_size          image_size = image_...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...tates = self.config.output_hidden_states          embedding_output = self.embeddings(pixel_values)         outputs: ...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `expert_hidden_state`

Occurrences: 6

Context: ...def forward(self, hidden_state, indices):         expert_hidden_state = torch.zeros_like(hidden_state[:, :, -self.part_...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `feature_maps`

Occurrences: 4

Context: ...   hidden_states = outputs.hidden_states          feature_maps = []         for stage, hidden_state in zip(self....

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `forward`

Occurrences: 12

Context: ...atch_size, stride=patch_size, padding=2)      def forward(self, pixel_values: torch.Tensor) -> torch.Tensor...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...e import VitPoseBackboneConfig   logger = logging.get_logger(__name__)   class VitPoseBackbonePatchEmbeddings(...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      # Ignore copy     def forward(      ...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ...hidden_features)         self.act = ACT2FN[config.hidden_act]         self.fc2 = nn.Linear(hidden_features, ou...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 2

Context: ...n_size))         self.dropout = nn.Dropout(config.hidden_dropout_prob)      def forward(self, pixel_values: torch.Tenso...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `hidden_features`

Occurrences: 8

Context: ...elf.part_features = config.part_features          hidden_features = int(config.hidden_size * config.mlp_ratio)     ...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `hidden_size`

Occurrences: 19

Context: ... = config.num_channels         embed_dim = config.hidden_size          image_size = image_size if isinstance(im...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `hidden_state`

Occurrences: 24

Context: ..._features, part_features))      def forward(self, hidden_state, indices):         expert_hidden_state = torch.ze...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `hidden_states`

Occurrences: 32

Context: ...ize, bias=config.qkv_bias)      def forward(self, hidden_states: torch.Tensor) -> tuple[torch.Tensor, torch.Tenso...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `hidden_states_norm`

Occurrences: 2

Context: ...    "to the forward pass."             )          hidden_states_norm = self.layernorm_before(hidden_states)         at...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `image_size`

Occurrences: 15

Context: ...elf, config):         super().__init__()          image_size = config.image_size         patch_size = config.p...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `in_features`

Occurrences: 4

Context: ...kboneConfig):         super().__init__()          in_features = out_features = config.hidden_size         hidde...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `initializer_range`

Occurrences: 2

Context: ..._normal_(module.weight, mean=0.0, std=self.config.initializer_range)             if module.bias is not None:         ...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ... = "vit"     main_input_name = "pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = T...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `input_tensor`

Occurrences: 1

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `is_causal`

Occurrences: 3

Context: ...ing = self.attention_head_size**-0.5         self.is_causal = False          self.query = nn.Linear(config.hi...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...f.projection = nn.Conv2d(num_channels, embed_dim, kernel_size=patch_size, stride=patch_size, padding=2)      de...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `key_layer`

Occurrences: 2

Context: ...ttention_heads, self.attention_head_size          key_layer = self.key(hidden_states).view(*new_shape).transp...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...tes)          return BaseModelOutput(             last_hidden_state=hidden_states,             hidden_states=tuple(al...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ... if output_hidden_states else None         for i, layer_module in enumerate(self.layer):             hidden_stat...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `layer_norm_eps`

Occurrences: 3

Context: ...ore = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.layernorm_after = nn.LayerNorm(conf...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `layer_output`

Occurrences: 8

Context: ...tates = attention_output + hidden_states          layer_output = self.layernorm_after(hidden_states)         if ...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ...den_size, eps=config.layer_norm_eps)         self.layernorm_after = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ...1 else VitPoseBackboneMoeMLP(config)         self.layernorm_before = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...eBackboneConfig     base_model_prefix = "vit"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `mlp_ratio`

Occurrences: 3

Context: ...hidden_features = int(config.hidden_size * config.mlp_ratio)         part_features = config.part_features    ...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `modeling_bert`

Occurrences: 1

Context: ...beddings   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forwa...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BackboneOutput, BaseModelOutput from ...mo...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ts import BackboneOutput, BaseModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `modeling_vit`

Occurrences: 4

Context: ...n_weights   # Copied from transformers.models.vit.modeling_vit.ViTSelfAttention with ViT->VitPoseBackbone class ...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...aining else self.dropout_prob,         )          new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `new_shape`

Occurrences: 4

Context: ...      batch_size = hidden_states.shape[0]         new_shape = batch_size, -1, self.num_attention_heads, self....

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...: VitPoseBackboneSelfAttention,     }      @torch.no_grad()     def _init_weights(self, module: Union[nn.Li...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `num_channels`

Occurrences: 3

Context: ...ze         patch_size = config.patch_size         num_channels = config.num_channels         embed_dim = config....

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `num_experts`

Occurrences: 15

Context: ... config):         super().__init__()         self.num_experts = config.num_experts         self.part_features =...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `num_features`

Occurrences: 1

Context: ...     super()._init_backbone(config)          self.num_features = [config.hidden_size for _ in range(config.num_h...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...itPoseBackboneLayer(config) for _ in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `num_patches`

Occurrences: 6

Context: ...c.Iterable) else (patch_size, patch_size)         num_patches = (image_size[1] // patch_size[1]) * (image_size[...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `out_features`

Occurrences: 5

Context: ...        super().__init__()          in_features = out_features = config.hidden_size         hidden_features = in...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `out_indices`

Occurrences: 1

Context: ...torch          >>> config = VitPoseBackboneConfig(out_indices=[-1])         >>> model = VitPoseBackbone(config)...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `output_hidden_states`

Occurrences: 8

Context: ...set_index: Optional[torch.Tensor] = None,         output_hidden_states: Optional[bool] = None,     ) -> BaseModelOutput:...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `part_features`

Occurrences: 11

Context: ...elf.num_experts = config.num_experts         self.part_features = config.part_features          hidden_features =...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `patch_embeddings`

Occurrences: 3

Context: ...Config):         super().__init__()          self.patch_embeddings = VitPoseBackbonePatchEmbeddings(config)         ...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `patch_size`

Occurrences: 13

Context: ...)          image_size = config.image_size         patch_size = config.patch_size         num_channels = config...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `pixel_values`

Occurrences: 10

Context: ...ide=patch_size, padding=2)      def forward(self, pixel_values: torch.Tensor) -> torch.Tensor:         height, w...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `position_embeddings`

Occurrences: 4

Context: ... = self.patch_embeddings.num_patches         self.position_embeddings = nn.Parameter(torch.zeros(1, num_patches + 1, co...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...e weights and apply final processing         self.post_init()      @check_model_inputs(tie_last_hidden_states...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `qkv_bias`

Occurrences: 3

Context: ...nfig.hidden_size, self.all_head_size, bias=config.qkv_bias)         self.key = nn.Linear(config.hidden_size,...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `query_layer`

Occurrences: 2

Context: ..._states).view(*new_shape).transpose(1, 2)         query_layer = self.query(hidden_states).view(*new_shape).tran...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `selected_index`

Occurrences: 2

Context: ...    for i in range(self.num_experts):             selected_index = indices == i             current_hidden_state =...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `self_attn_output`

Occurrences: 2

Context: ...en_states: torch.Tensor) -> torch.Tensor:         self_attn_output, _ = self.attention(hidden_states)         output...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `shared_hidden_state`

Occurrences: 2

Context: ...    hidden_state = self.act(hidden_state)         shared_hidden_state = self.fc2(hidden_state)         indices = indice...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `stage_names`

Occurrences: 1

Context: ... = []         for stage, hidden_state in zip(self.stage_names, hidden_states):             if stage in self.out...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = True     _no_split_modules = ["VitPoseBackboneE...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `tie_last_hidden_states`

Occurrences: 1

Context: ...        self.post_init()      @check_model_inputs(tie_last_hidden_states=False)     @auto_docstring     def forward(      ...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `torch`

Occurrences: 40

Context: ...llable from typing import Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...dings)          return embeddings   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `transformers.models.bert.modeling_bert.eager_attention_forward`

Occurrences: 1

Context: ...dings)          return embeddings   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTAttention`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.vit.modeling_vit.ViTAttention with ViT->VitPoseBackbone class VitPoseBackboneAt...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTEncoder`

Occurrences: 1

Context: ...ates          return layer_output   # Copied from transformers.models.vit.modeling_vit.ViTEncoder with ViT->VitPoseBackbone class VitPoseBackboneEn...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTSelfAttention`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.vit.modeling_vit.ViTSelfAttention with ViT->VitPoseBackbone class VitPoseBackboneSe...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTSelfOutput`

Occurrences: 1

Context: ...rn context_layer, attention_probs   # Copied from transformers.models.vit.modeling_vit.ViTSelfOutput with ViT->VitPoseBackbone class VitPoseBackboneSe...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `trunc_normal_`

Occurrences: 2

Context: ...module, (nn.Linear, nn.Conv2d)):             init.trunc_normal_(module.weight, mean=0.0, std=self.config.initiali...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ons.abc from collections.abc import Callable from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ..._states).view(*new_shape).transpose(1, 2)         value_layer = self.value(hidden_states).view(*new_shape).tran...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...te, indices):         expert_hidden_state = torch.zeros_like(hidden_state[:, :, -self.part_features :])       ...

[View in documentation](modeling_vitpose_backbone.py_docs.md)

