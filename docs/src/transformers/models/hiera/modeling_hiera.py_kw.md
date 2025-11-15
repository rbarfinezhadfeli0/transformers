# Keywords: modeling_hiera.py

**File**: `src/transformers/models/hiera/modeling_hiera.py`
**Keywords extracted**: 249

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_hiera.py_docs.md)

### `AutoBackbone`

Occurrences: 2

Context: ... >>> from transformers import AutoImageProcessor, AutoBackbone         >>> import torch         >>> from PIL imp...

[View in documentation](modeling_hiera.py_docs.md)

### `AutoImageProcessor`

Occurrences: 4

Context: ...   ```python         >>> from transformers import AutoImageProcessor, HieraForPreTraining         >>> import torch    ...

[View in documentation](modeling_hiera.py_docs.md)

### `BackboneMixin`

Occurrences: 2

Context: ...ng, torch_int from ...utils.backbone_utils import BackboneMixin from .configuration_hiera import HieraConfig   lo...

[View in documentation](modeling_hiera.py_docs.md)

### `BackboneOutput`

Occurrences: 3

Context: ...intingLayer from ...modeling_outputs import (     BackboneOutput,     BaseModelOutput,     BaseModelOutputWithPool...

[View in documentation](modeling_hiera.py_docs.md)

### `BaseModelOutput`

Occurrences: 2

Context: ...modeling_outputs import (     BackboneOutput,     BaseModelOutput,     BaseModelOutputWithPooling,     ImageClassif...

[View in documentation](modeling_hiera.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 2

Context: ...rt (     BackboneOutput,     BaseModelOutput,     BaseModelOutputWithPooling,     ImageClassifierOutput,     ModelOutput, ) fr...

[View in documentation](modeling_hiera.py_docs.md)

### `BeitDropPath`

Occurrences: 1

Context: ...opied from transformers.models.beit.modeling_beit.BeitDropPath with Beit->Hiera class HieraDropPath(nn.Module): ...

[View in documentation](modeling_hiera.py_docs.md)

### `BoolTensor`

Occurrences: 14

Context: ...t layer hidden-state.     bool_masked_pos (`torch.BoolTensor` of shape `(batch_size, sequence_length)`):      ...

[View in documentation](modeling_hiera.py_docs.md)

### `ConvNets`

Occurrences: 1

Context: ...m - 1)  # work with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape,...

[View in documentation](modeling_hiera.py_docs.md)

### `FloatTensor`

Occurrences: 50

Context: ...    r"""     reshaped_hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned when `output_hidden_state...

[View in documentation](modeling_hiera.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BackboneOut...

[View in documentation](modeling_hiera.py_docs.md)

### `HieraBackbone`

Occurrences: 2

Context: ...meworks like DETR and MaskFormer.     """ ) class HieraBackbone(HieraPreTrainedModel, BackboneMixin):     def __i...

[View in documentation](modeling_hiera.py_docs.md)

### `HieraConfig`

Occurrences: 11

Context: ...rt BackboneMixin from .configuration_hiera import HieraConfig   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](modeling_hiera.py_docs.md)

### `HieraDecoder`

Occurrences: 3

Context: ...ddings, std=std)          elif isinstance(module, HieraDecoder):             init.trunc_normal_(module.mask_toke...

[View in documentation](modeling_hiera.py_docs.md)

### `HieraDropPath`

Occurrences: 2

Context: ...modeling_beit.BeitDropPath with Beit->Hiera class HieraDropPath(nn.Module):     """Drop paths (Stochastic Depth) ...

[View in documentation](modeling_hiera.py_docs.md)

### `HieraEmbeddings`

Occurrences: 4

Context: ... embeddings, bool_masked_pos, ids_restore   class HieraEmbeddings(nn.Module):     """     Construct position and pa...

[View in documentation](modeling_hiera.py_docs.md)

### `HieraEncoder`

Occurrences: 3

Context: ...e, hidden_size)      return hidden_states   class HieraEncoder(nn.Module):     def __init__(self, config: HieraC...

[View in documentation](modeling_hiera.py_docs.md)

### `HieraEncoderOutput`

Occurrences: 2

Context: ...ial hidden states and attentions.     """ ) class HieraEncoderOutput(ModelOutput):     r"""     reshaped_hidden_states...

[View in documentation](modeling_hiera.py_docs.md)

### `HieraForImageClassification`

Occurrences: 2

Context: ...he higher resolution.      </Tip>     """ ) class HieraForImageClassification(HieraPreTrainedModel):     def __init__(self, con...

[View in documentation](modeling_hiera.py_docs.md)

### `HieraForImageClassificationOutput`

Occurrences: 3

Context: ...era image classification outputs.     """ ) class HieraForImageClassificationOutput(ImageClassifierOutput):     r"""     loss (`torch...

[View in documentation](modeling_hiera.py_docs.md)

### `HieraForPreTraining`

Occurrences: 5

Context: ...uto_docstring(     custom_intro="""     Class for HieraForPreTraining's outputs, with potential hidden states and atten...

[View in documentation](modeling_hiera.py_docs.md)

### `HieraForPreTrainingOutput`

Occurrences: 3

Context: ...ial hidden states and attentions.     """ ) class HieraForPreTrainingOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_hiera.py_docs.md)

### `HieraLayer`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class HieraLayer(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_hiera.py_docs.md)

### `HieraMaskUnitAttention`

Occurrences: 2

Context: ... embeddings, bool_masked_pos, ids_restore   class HieraMaskUnitAttention(nn.Module):     """     Computes either Mask Unit...

[View in documentation](modeling_hiera.py_docs.md)

### `HieraMlp`

Occurrences: 2

Context: ...str:         return f"p={self.drop_prob}"   class HieraMlp(nn.Module):     def __init__(self, config, dim: i...

[View in documentation](modeling_hiera.py_docs.md)

### `HieraModel`

Occurrences: 4

Context: ...     return pooled_output   @auto_docstring class HieraModel(HieraPreTrainedModel):     def __init__(self, con...

[View in documentation](modeling_hiera.py_docs.md)

### `HieraModelOutput`

Occurrences: 2

Context: ...ooling of the last hidden states.     """ ) class HieraModelOutput(ModelOutput):     r"""     pooler_output (`torch....

[View in documentation](modeling_hiera.py_docs.md)

### `HieraMultiScaleHead`

Occurrences: 2

Context: ...    return hidden_states, bool_masked_pos   class HieraMultiScaleHead(nn.Module):     def __init__(self, config: HieraC...

[View in documentation](modeling_hiera.py_docs.md)

### `HieraPatchEmbeddings`

Occurrences: 3

Context: ...Optional[tuple[torch.FloatTensor]] = None   class HieraPatchEmbeddings(nn.Module):     """     This class turns `pixel_v...

[View in documentation](modeling_hiera.py_docs.md)

### `HieraPooler`

Occurrences: 2

Context: ...dule.weight, self.config.layer_norm_init)   class HieraPooler(nn.Module):     def __init__(self, config: HieraC...

[View in documentation](modeling_hiera.py_docs.md)

### `HieraPreTrainedModel`

Occurrences: 6

Context: ...     return hidden_states   @auto_docstring class HieraPreTrainedModel(PreTrainedModel):     config: HieraConfig     bas...

[View in documentation](modeling_hiera.py_docs.md)

### `HieraStage`

Occurrences: 3

Context: ...     return (hidden_states, attn_weights)   class HieraStage(GradientCheckpointingLayer):     def __init__(   ...

[View in documentation](modeling_hiera.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 Meta and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_hiera.py_docs.md)

### `Image`

Occurrences: 4

Context: ...     >>> import torch         >>> from PIL import Image         >>> import requests          >>> url = "h...

[View in documentation](modeling_hiera.py_docs.md)

### `ImageClassifierOutput`

Occurrences: 2

Context: ...eModelOutput,     BaseModelOutputWithPooling,     ImageClassifierOutput,     ModelOutput, ) from ...modeling_utils import...

[View in documentation](modeling_hiera.py_docs.md)

### `ImageNet`

Occurrences: 1

Context: ...l hidden state with     average pooling) e.g. for ImageNet.      <Tip>          Note that it's possible to f...

[View in documentation](modeling_hiera.py_docs.md)

### `LayerNorm`

Occurrences: 7

Context: ... query_stride          self.layernorm_before = nn.LayerNorm(hidden_size, eps=config.layer_norm_eps)         s...

[View in documentation](modeling_hiera.py_docs.md)

### `LongTensor`

Occurrences: 8

Context: ...0) and which are not (1).     ids_restore (`torch.LongTensor` of shape `(batch_size, sequence_length)`):      ...

[View in documentation](modeling_hiera.py_docs.md)

### `MaskFormer`

Occurrences: 1

Context: ...ackbone, to be used with frameworks like DETR and MaskFormer.     """ ) class HieraBackbone(HieraPreTrainedMod...

[View in documentation](modeling_hiera.py_docs.md)

### `ModelOutput`

Occurrences: 4

Context: ...OutputWithPooling,     ImageClassifierOutput,     ModelOutput, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modeling_hiera.py_docs.md)

### `ModuleDict`

Occurrences: 1

Context: ...m_channels)         self.hidden_states_norms = nn.ModuleDict(hidden_states_norms)          # Initialize weight...

[View in documentation](modeling_hiera.py_docs.md)

### `ModuleList`

Occurrences: 3

Context: ...if stage_num > 0 else 0]         self.layers = nn.ModuleList(             [                 HieraLayer(       ...

[View in documentation](modeling_hiera.py_docs.md)

### `Optional`

Occurrences: 59

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_hiera.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...     ModelOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, logging, tor...

[View in documentation](modeling_hiera.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Hiera model."""  import math from dataclasses imp...

[View in documentation](modeling_hiera.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...     if self.spatial_dims != 2:             raise ValueError(f"The number of dimensions of the input image sho...

[View in documentation](modeling_hiera.py_docs.md)

### `__init__`

Occurrences: 30

Context: ...e consumed by a     Transformer.     """      def __init__(self, config, is_mae: bool = False):         supe...

[View in documentation](modeling_hiera.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...heckpointing = True      @torch.no_grad()     def _init_weights(self, module) -> None:         """Initialize the ...

[View in documentation](modeling_hiera.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ... -> None:         super().__init__()         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn...

[View in documentation](modeling_hiera.py_docs.md)

### `add_pooling_layer`

Occurrences: 6

Context: ...h_size, hidden_size)`, *optional*, returned when `add_pooling_layer=True` is passed):         Average pooling of the ...

[View in documentation](modeling_hiera.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...w_width),             mode="bicubic",             align_corners=False,         )          pos_embeds = pos_embeds...

[View in documentation](modeling_hiera.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...,     ) -> Union[tuple, BaseModelOutput]:         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_hiera.py_docs.md)

### `all_reshaped_hidden_states`

Occurrences: 7

Context: ...es = () if output_hidden_states else None         all_reshaped_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_hiera.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          if o...

[View in documentation](modeling_hiera.py_docs.md)

### `apply_fusion_head`

Occurrences: 2

Context: ...scale_fusion_heads.append(nn.Identity())      def apply_fusion_head(self, head: nn.Module, hidden_states: torch.Tenso...

[View in documentation](modeling_hiera.py_docs.md)

### `attn_output`

Occurrences: 7

Context: ...n_weights = attn_weights.softmax(dim=-1)          attn_output = attn_weights @ value         attn_output = attn...

[View in documentation](modeling_hiera.py_docs.md)

### `attn_weights`

Occurrences: 10

Context: ...         query = query.max(dim=3).values          attn_weights = (query * self.scale) @ key.transpose(-1, -2)   ...

[View in documentation](modeling_hiera.py_docs.md)

### `auto_docstring`

Occurrences: 13

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, logging, torch_int from ...utils.backbone_utils ...

[View in documentation](modeling_hiera.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ... auto_docstring, logging, torch_int from ...utils.backbone_utils import BackboneMixin from .configuration_hiera im...

[View in documentation](modeling_hiera.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...del(PreTrainedModel):     config: HieraConfig     base_model_prefix = "hiera"     main_input_name = "pixel_values"   ...

[View in documentation](modeling_hiera.py_docs.md)

### `batch_size`

Occurrences: 76

Context: ... for the output of each stage) of         shape `(batch_size, height, width, hidden_size)`. These are the resh...

[View in documentation](modeling_hiera.py_docs.md)

### `bool_masked_pos`

Occurrences: 76

Context: ...erage pooling of the last layer hidden-state.     bool_masked_pos (`torch.BoolTensor` of shape `(batch_size, sequen...

[View in documentation](modeling_hiera.py_docs.md)

### `configuration_hiera`

Occurrences: 1

Context: .....utils.backbone_utils import BackboneMixin from .configuration_hiera import HieraConfig   logger = logging.get_logger(...

[View in documentation](modeling_hiera.py_docs.md)

### `cumulative_depths`

Occurrences: 3

Context: ...vice="cpu")]         # query strides rule         cumulative_depths = torch.tensor(config.depths, device="cpu").cumsu...

[View in documentation](modeling_hiera.py_docs.md)

### `current_masked_unit_size`

Occurrences: 4

Context: ... i in range(len(config.depths))         ]         current_masked_unit_size = config.masked_unit_size         self.multi_scal...

[View in documentation](modeling_hiera.py_docs.md)

### `current_size`

Occurrences: 5

Context: ... for i, s in zip(image_shape, patch_stride)]      current_size = size     hidden_states = hidden_states.view(*([...

[View in documentation](modeling_hiera.py_docs.md)

### `custom_intro`

Occurrences: 7

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Hiera encoder's outputs, with potential h...

[View in documentation](modeling_hiera.py_docs.md)

### `dataclass`

Occurrences: 5

Context: ...ra model."""  import math from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_hiera.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...nse. """PyTorch Hiera model."""  import math from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_hiera.py_docs.md)

### `decoder_block`

Occurrences: 2

Context: ...nfig.decoder_hidden_size)         )          self.decoder_block = HieraStage(             config=config,         ...

[View in documentation](modeling_hiera.py_docs.md)

### `decoder_depth`

Occurrences: 3

Context: ...onfig.decoder_num_heads,             depth=config.decoder_depth,             use_mask_unit_attn=False,           ...

[View in documentation](modeling_hiera.py_docs.md)

### `decoder_embeddings`

Occurrences: 2

Context: ...ize, config.query_stride)         ]          self.decoder_embeddings = nn.Linear(num_features, config.decoder_hidden_s...

[View in documentation](modeling_hiera.py_docs.md)

### `decoder_hidden_size`

Occurrences: 11

Context: ...coder_embeddings = nn.Linear(num_features, config.decoder_hidden_size)          self.mask_token = nn.Parameter(torch.ze...

[View in documentation](modeling_hiera.py_docs.md)

### `decoder_hidden_states`

Occurrences: 5

Context: ..., num_mask_units = bool_masked_pos.shape          decoder_hidden_states = torch.zeros(             batch_size,           ...

[View in documentation](modeling_hiera.py_docs.md)

### `decoder_norm`

Occurrences: 2

Context: ...           window_size=0,         )          self.decoder_norm = nn.LayerNorm(config.decoder_hidden_size, eps=co...

[View in documentation](modeling_hiera.py_docs.md)

### `decoder_num_heads`

Occurrences: 1

Context: ...decoder_hidden_size,             num_heads=config.decoder_num_heads,             depth=config.decoder_depth,         ...

[View in documentation](modeling_hiera.py_docs.md)

### `decoder_position_embeddings`

Occurrences: 3

Context: ...n, std=std)             init.trunc_normal_(module.decoder_position_embeddings, std=std)          elif isinstance(module, (nn.Li...

[View in documentation](modeling_hiera.py_docs.md)

### `decoder_pred`

Occurrences: 2

Context: ...uery_stride)) * config.num_channels          self.decoder_pred = nn.Linear(config.decoder_hidden_size, pred_dim)...

[View in documentation](modeling_hiera.py_docs.md)

### `drop_path`

Occurrences: 14

Context: ...opied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_hiera.py_docs.md)

### `drop_path_rate`

Occurrences: 1

Context: ...dpr = [x.item() for x in torch.linspace(0, config.drop_path_rate, total_depth, device="cpu")]         # query stri...

[View in documentation](modeling_hiera.py_docs.md)

### `drop_prob`

Occurrences: 8

Context: ...beit.drop_path def drop_path(input: torch.Tensor, drop_prob: float = 0.0, training: bool = False) -> torch.Te...

[View in documentation](modeling_hiera.py_docs.md)

### `embed_dim`

Occurrences: 10

Context: ...            self.num_channels,             config.embed_dim,             kernel_size=config.patch_size,      ...

[View in documentation](modeling_hiera.py_docs.md)

### `embed_dim_multiplier`

Occurrences: 6

Context: ...idden_size_output = int(config.embed_dim * config.embed_dim_multiplier**idx_stage)              stage = HieraStage(     ...

[View in documentation](modeling_hiera.py_docs.md)

### `embedding_output`

Occurrences: 4

Context: ...rror("You have to specify pixel_values")          embedding_output, bool_masked_pos, ids_restore = self.embeddings( ...

[View in documentation](modeling_hiera.py_docs.md)

### `embeddings`

Occurrences: 29

Context: ...of `torch.FloatTensor` (one for the output of the embeddings + one for the output of each stage) of         sh...

[View in documentation](modeling_hiera.py_docs.md)

### `encoder_hidden_states`

Occurrences: 2

Context: ...pred_dim)      def forward(         self,         encoder_hidden_states: torch.Tensor,         bool_masked_pos: torch.Boo...

[View in documentation](modeling_hiera.py_docs.md)

### `encoder_norm`

Occurrences: 2

Context: ...dd_pooling_layer=False, is_mae=True)         self.encoder_norm = nn.LayerNorm(self.hiera.num_features, eps=confi...

[View in documentation](modeling_hiera.py_docs.md)

### `encoder_outputs`

Occurrences: 6

Context: ...states.view(batch_size, -1, hidden_size)          encoder_outputs = self.encoder(             hidden_states,       ...

[View in documentation](modeling_hiera.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...n_states, self.drop_prob, self.training)      def extra_repr(self) -> str:         return f"p={self.drop_prob}...

[View in documentation](modeling_hiera.py_docs.md)

### `feature_map`

Occurrences: 2

Context: ...ion         hidden_states = 0.0         for head, feature_map in zip(self.multi_scale_fusion_heads, feature_map...

[View in documentation](modeling_hiera.py_docs.md)

### `feature_maps`

Occurrences: 15

Context: ...      return hidden_states      def forward(self, feature_maps: list[torch.Tensor]) -> torch.Tensor:         # M...

[View in documentation](modeling_hiera.py_docs.md)

### `forward`

Occurrences: 16

Context: ...     return bool_masked_pos, ids_restore      def forward(         self,         pixel_values: torch.FloatT...

[View in documentation](modeling_hiera.py_docs.md)

### `forward_loss`

Occurrences: 2

Context: ...r + 1.0e-6) ** 0.5          return label      def forward_loss(self, pixel_values: torch.Tensor, logits: torch.T...

[View in documentation](modeling_hiera.py_docs.md)

### `from`

Occurrences: 20

Context: ... License. """PyTorch Hiera model."""  import math from dataclasses import dataclass from typing import O...

[View in documentation](modeling_hiera.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...         >>> image_processor = AutoImageProcessor.from_pretrained("facebook/hiera-tiny-224-mae-hf")         >>> mod...

[View in documentation](modeling_hiera.py_docs.md)

### `fused_hidden_states`

Occurrences: 4

Context: ...num_query_pool + 1] + (feature_maps[-1],)         fused_hidden_states = self.multiscale_fusion(feature_maps)         fu...

[View in documentation](modeling_hiera.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...inal processing         self.post_init()      def get_input_embeddings(self) -> HieraPatchEmbeddings:         return sel...

[View in documentation](modeling_hiera.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ation_hiera import HieraConfig   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_hiera.py_docs.md)

### `get_pixel_label_2d`

Occurrences: 2

Context: ...inal processing         self.post_init()      def get_pixel_label_2d(self, pixel_values: torch.Tensor, bool_masked_pos...

[View in documentation](modeling_hiera.py_docs.md)

### `get_position_embedding`

Occurrences: 2

Context: ...ew(1, -1, dim)         return pos_embeds      def get_position_embedding(         self, embeddings: torch.Tensor, height: ...

[View in documentation](modeling_hiera.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...roll_schedule = unroll_schedule[1:]          self.gradient_checkpointing = False      def reroll(         self, hidden_sta...

[View in documentation](modeling_hiera.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...en_size_output = hidden_size_output          self.head_dim = hidden_size_output // num_heads         self.sc...

[View in documentation](modeling_hiera.py_docs.md)

### `head_outputs`

Occurrences: 5

Context: ..._output)          if not return_dict:             head_outputs = (sequence_output, pooled_output) if pooled_outp...

[View in documentation](modeling_hiera.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...it__()         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn.Linear(dim, int(dim * conf...

[View in documentation](modeling_hiera.py_docs.md)

### `hidden_size`

Occurrences: 65

Context: ...ge) of         shape `(batch_size, height, width, hidden_size)`. These are the reshaped and re-rolled hidden st...

[View in documentation](modeling_hiera.py_docs.md)

### `hidden_size_output`

Occurrences: 28

Context: ...(         self,         hidden_size: int,         hidden_size_output: int,         num_heads: int,         query_strid...

[View in documentation](modeling_hiera.py_docs.md)

### `hidden_state`

Occurrences: 11

Context: ...-1]          feature_maps = ()         for stage, hidden_state in zip(self.stage_names, hidden_states):         ...

[View in documentation](modeling_hiera.py_docs.md)

### `hidden_states`

Occurrences: 148

Context: ...den_state: Optional[torch.FloatTensor] = None     hidden_states: Optional[tuple[torch.FloatTensor, ...]] = None  ...

[View in documentation](modeling_hiera.py_docs.md)

### `hidden_states_norm`

Occurrences: 5

Context: ...tes.shape         # Attention + Q Pooling         hidden_states_norm = self.layernorm_before(hidden_states)         if...

[View in documentation](modeling_hiera.py_docs.md)

### `hidden_states_norms`

Occurrences: 5

Context: ...er norms to hidden states of out_features         hidden_states_norms = {}         for stage, num_channels in zip(self....

[View in documentation](modeling_hiera.py_docs.md)

### `ids_restore`

Occurrences: 16

Context: ...patches are masked (0) and which are not (1).     ids_restore (`torch.LongTensor` of shape `(batch_size, sequen...

[View in documentation](modeling_hiera.py_docs.md)

### `ids_shuffle`

Occurrences: 2

Context: ...ce)          # Sort noise for each sample         ids_shuffle = torch.argsort(noise, dim=1)         # ascend: s...

[View in documentation](modeling_hiera.py_docs.md)

### `ids_to_restore`

Occurrences: 3

Context: ...[-1]         bool_masked_pos = outputs[1]         ids_to_restore = outputs[2]         # Take only the query pooled...

[View in documentation](modeling_hiera.py_docs.md)

### `idx_stage`

Occurrences: 13

Context: ...area = math.prod(config.query_stride)         for idx_stage, depth in enumerate(config.depths):             h...

[View in documentation](modeling_hiera.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...(requests.get(url, stream=True).raw)          >>> image_processor = AutoImageProcessor.from_pretrained("facebook/hi...

[View in documentation](modeling_hiera.py_docs.md)

### `image_shape`

Occurrences: 5

Context: ... )   def unroll(     hidden_states: torch.Tensor, image_shape: tuple[int, int], patch_stride: tuple[int, int], ...

[View in documentation](modeling_hiera.py_docs.md)

### `image_size`

Occurrences: 6

Context: ...f.num_channels = config.num_channels         self.image_size = config.image_size[-2:]         self.tokens_spat...

[View in documentation](modeling_hiera.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_hiera.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...itialize the weights"""         std = self.config.initializer_range          if isinstance(module, HieraEmbeddings): ...

[View in documentation](modeling_hiera.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ... "hiera"     main_input_name = "pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = T...

[View in documentation](modeling_hiera.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 16

Context: ...s(1, self.num_tokens, config.embed_dim))      def interpolate_pos_encoding(         self, embeddings: torch.Tensor, pos_embe...

[View in documentation](modeling_hiera.py_docs.md)

### `is_mae`

Occurrences: 16

Context: ...nsformer.     """      def __init__(self, config, is_mae: bool = False):         super().__init__()       ...

[View in documentation](modeling_hiera.py_docs.md)

### `is_tracing`

Occurrences: 1

Context: ...for dynamic input shapes         if not torch.jit.is_tracing() and num_patches == num_positions and height == ...

[View in documentation](modeling_hiera.py_docs.md)

### `keep_prob`

Occurrences: 3

Context: ... == 0.0 or not training:         return input     keep_prob = 1 - drop_prob     shape = (input.shape[0],) + (...

[View in documentation](modeling_hiera.py_docs.md)

### `kernel_size`

Occurrences: 2

Context: ...annels,             config.embed_dim,             kernel_size=config.patch_size,             stride=config.patc...

[View in documentation](modeling_hiera.py_docs.md)

### `last_hidden_state`

Occurrences: 4

Context: ...     include the spatial dimensions.     """      last_hidden_state: Optional[torch.FloatTensor] = None     hidden_st...

[View in documentation](modeling_hiera.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...h.Tensor, Optional[torch.Tensor]]:         for i, layer_module in enumerate(self.layers):             (hidden_st...

[View in documentation](modeling_hiera.py_docs.md)

### `layer_norm_eps`

Occurrences: 5

Context: ...orm_before = nn.LayerNorm(hidden_size, eps=config.layer_norm_eps)         self.attn = HieraMaskUnitAttention(     ...

[View in documentation](modeling_hiera.py_docs.md)

### `layer_norm_init`

Occurrences: 1

Context: ...        init.constant_(module.weight, self.config.layer_norm_init)   class HieraPooler(nn.Module):     def __init__...

[View in documentation](modeling_hiera.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...age_module in enumerate(self.stages):             layer_outputs = stage_module(hidden_states, output_attentions) ...

[View in documentation](modeling_hiera.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ..._attn=use_mask_unit_attn,         )          self.layernorm_after = nn.LayerNorm(hidden_size_output, eps=config.lay...

[View in documentation](modeling_hiera.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ...   self.query_stride = query_stride          self.layernorm_before = nn.LayerNorm(hidden_size, eps=config.layer_norm...

[View in documentation](modeling_hiera.py_docs.md)

### `len_keep`

Occurrences: 2

Context: ...dows = math.prod(self.mask_spatial_shape)         len_keep = int(num_windows * (1 - self.mask_ratio))       ...

[View in documentation](modeling_hiera.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(labels, logits, self.config)          if not retu...

[View in documentation](modeling_hiera.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...: HieraConfig     base_model_prefix = "hiera"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_hiera.py_docs.md)

### `mask_ratio`

Occurrences: 3

Context: ...ial_shape, config.masked_unit_size)]         self.mask_ratio = config.mask_ratio         self.is_mae = is_mae ...

[View in documentation](modeling_hiera.py_docs.md)

### `mask_spatial_shape`

Occurrences: 4

Context: ...ig.image_size, config.patch_stride)]         self.mask_spatial_shape = [i // s for i, s in zip(self.tokens_spatial_sha...

[View in documentation](modeling_hiera.py_docs.md)

### `mask_token`

Occurrences: 3

Context: ...raDecoder):             init.trunc_normal_(module.mask_token, std=std)             init.trunc_normal_(module.d...

[View in documentation](modeling_hiera.py_docs.md)

### `mask_tokens`

Occurrences: 2

Context: ...     dtype=hidden_states.dtype,         )         mask_tokens = self.mask_token.view(1, 1, 1, 1, -1)         bo...

[View in documentation](modeling_hiera.py_docs.md)

### `mask_unit_area`

Occurrences: 2

Context: ...      if bool_masked_pos is not None:             mask_unit_area = math.prod(self.config.masked_unit_size)        ...

[View in documentation](modeling_hiera.py_docs.md)

### `mask_unit_height`

Occurrences: 17

Context: ...     # Reshape bool_masked_pos to (batch_size, 1, mask_unit_height, mask_unit_width)         bool_masked_pos = bool_...

[View in documentation](modeling_hiera.py_docs.md)

### `mask_unit_height_final`

Occurrences: 2

Context: ...tates = hidden_states.permute(0, 2, 3, 1)         mask_unit_height_final, mask_unit_width_final, hidden_size = hidden_stat...

[View in documentation](modeling_hiera.py_docs.md)

### `mask_unit_shape`

Occurrences: 10

Context: ...ng(hidden_states: torch.Tensor, shape: list[int], mask_unit_shape: list[int]) -> torch.Tensor:     """     Restore ...

[View in documentation](modeling_hiera.py_docs.md)

### `mask_unit_spatial_shape_final`

Occurrences: 6

Context: ...hape, config.query_stride)         ]         self.mask_unit_spatial_shape_final = [             i // s ** (config.num_query_pool)...

[View in documentation](modeling_hiera.py_docs.md)

### `mask_unit_width`

Occurrences: 17

Context: ...l_masked_pos to (batch_size, 1, mask_unit_height, mask_unit_width)         bool_masked_pos = bool_masked_pos.view(p...

[View in documentation](modeling_hiera.py_docs.md)

### `mask_unit_width_final`

Occurrences: 2

Context: ...rmute(0, 2, 3, 1)         mask_unit_height_final, mask_unit_width_final, hidden_size = hidden_states.shape[1:]         hi...

[View in documentation](modeling_hiera.py_docs.md)

### `mask_units`

Occurrences: 1

Context: ...eshape to [batch_size, seq_len//(stride*stride), *mask_units, hidden_size]             for i in range(num_dim)...

[View in documentation](modeling_hiera.py_docs.md)

### `masked_conv`

Occurrences: 2

Context: ... padding=config.patch_padding,         )      def masked_conv(         self, pixel_values: torch.FloatTensor, b...

[View in documentation](modeling_hiera.py_docs.md)

### `masked_unit_area`

Occurrences: 2

Context: ...     stage_ends = [0] + cumulative_depths         masked_unit_area = math.prod(config.masked_unit_size)         quer...

[View in documentation](modeling_hiera.py_docs.md)

### `masked_unit_attention`

Occurrences: 2

Context: ...    previous_stage_used_masked_attention = config.masked_unit_attention[stage_num - 1 if stage_num > 0 else 0]         se...

[View in documentation](modeling_hiera.py_docs.md)

### `masked_unit_size`

Occurrences: 7

Context: ...for i, s in zip(self.tokens_spatial_shape, config.masked_unit_size)]         self.mask_ratio = config.mask_ratio    ...

[View in documentation](modeling_hiera.py_docs.md)

### `math`

Occurrences: 11

Context: ...r the License. """PyTorch Hiera model."""  import math from dataclasses import dataclass from typing imp...

[View in documentation](modeling_hiera.py_docs.md)

### `mlp_ratio`

Occurrences: 2

Context: ...       self.fc1 = nn.Linear(dim, int(dim * config.mlp_ratio))         self.fc2 = nn.Linear(int(dim * config.m...

[View in documentation](modeling_hiera.py_docs.md)

### `modeling_beit`

Occurrences: 2

Context: ...t, None)   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop...

[View in documentation](modeling_hiera.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_hiera.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BackboneOutput,     BaseModelOutput,...

[View in documentation](modeling_hiera.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ImageClassifierOutput,     ModelOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_hiera.py_docs.md)

### `multi_scale_fusion_heads`

Occurrences: 4

Context: ..._unit_size = config.masked_unit_size         self.multi_scale_fusion_heads = nn.ModuleList()          for idx in range(confi...

[View in documentation](modeling_hiera.py_docs.md)

### `multiscale_fusion`

Occurrences: 2

Context: ...)         # Multi-scale fusion heads         self.multiscale_fusion = HieraMultiScaleHead(config)         # Decoder  ...

[View in documentation](modeling_hiera.py_docs.md)

### `new_height`

Occurrences: 2

Context: ...beds          dim = embeddings.shape[-1]          new_height = height // self.patch_stride[0]         new_widt...

[View in documentation](modeling_hiera.py_docs.md)

### `new_shape`

Occurrences: 7

Context: ... zip(current_size, strides)]         # initialize new_shape with [height // stride, stride, width // stride, ...

[View in documentation](modeling_hiera.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...w_height = height // self.patch_stride[0]         new_width = width // self.patch_stride[1]          sqrt_num...

[View in documentation](modeling_hiera.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...upports_gradient_checkpointing = True      @torch.no_grad()     def _init_weights(self, module) -> None:   ...

[View in documentation](modeling_hiera.py_docs.md)

### `normalize_pixel_loss`

Occurrences: 1

Context: ...l = label[bool_masked_pos]         if self.config.normalize_pixel_loss:             mean = label.mean(dim=-1, keepdim=Tr...

[View in documentation](modeling_hiera.py_docs.md)

### `num_channels`

Occurrences: 12

Context: ... `(batch_size, sequence_length, patch_size ** 2 * num_channels)`):         Pixel reconstruction logits.     bool...

[View in documentation](modeling_hiera.py_docs.md)

### `num_dim`

Occurrences: 3

Context: ...q_len, hidden_size = hidden_states.shape          num_dim = len(size)         mask_unit_shape = [1] * num_d...

[View in documentation](modeling_hiera.py_docs.md)

### `num_dims`

Occurrences: 4

Context: ... // stride, width // stride, hidden_size]         num_dims = len(new_shape)         permute = [0] + list(ran...

[View in documentation](modeling_hiera.py_docs.md)

### `num_features`

Occurrences: 8

Context: ... HieraConfig):         super().__init__()         num_features = int(config.embed_dim * config.embed_dim_multipl...

[View in documentation](modeling_hiera.py_docs.md)

### `num_heads`

Occurrences: 16

Context: ...nsor` (one for each stage) of shape `(batch_size, num_heads, sequence_length,         sequence_length)`.     ...

[View in documentation](modeling_hiera.py_docs.md)

### `num_labels`

Occurrences: 8

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, num_labels)`):         Prediction scores of the classificati...

[View in documentation](modeling_hiera.py_docs.md)

### `num_mask_unit_height`

Occurrences: 6

Context: ...: The hidden states tensor of shape `[batch_size, num_mask_unit_height*num_mask_unit_width, hidden_size]`.         shape...

[View in documentation](modeling_hiera.py_docs.md)

### `num_mask_unit_width`

Occurrences: 6

Context: ...ensor of shape `[batch_size, num_mask_unit_height*num_mask_unit_width, hidden_size]`.         shape (`list[int]`): The ...

[View in documentation](modeling_hiera.py_docs.md)

### `num_mask_units`

Occurrences: 16

Context: ...noise (`torch.FloatTensor` of shape `(batch_size, num_mask_units)`, *optional*) which is                 mainly us...

[View in documentation](modeling_hiera.py_docs.md)

### `num_mask_units_height`

Occurrences: 1

Context: ...         # Current shape (e.g., 2d: [batch_size, #num_mask_units_height*#num_mask_units_width, mask_unit_height, mask_uni...

[View in documentation](modeling_hiera.py_docs.md)

### `num_mask_units_visible`

Occurrences: 1

Context: ...os tokens          # hidden_states : [batch_size, num_mask_units_visible, *mask_unit_spatial_shape_final, decoder_hidden_s...

[View in documentation](modeling_hiera.py_docs.md)

### `num_mask_units_width`

Occurrences: 1

Context: ...e (e.g., 2d: [batch_size, #num_mask_units_height*#num_mask_units_width, mask_unit_height, mask_unit_width, hidden_size])...

[View in documentation](modeling_hiera.py_docs.md)

### `num_patches`

Occurrences: 2

Context: ...ion_transformer.py#L179-L211         """          num_patches = embeddings.shape[1]         num_positions = pos...

[View in documentation](modeling_hiera.py_docs.md)

### `num_positions`

Occurrences: 3

Context: ...        num_patches = embeddings.shape[1]         num_positions = pos_embeds.shape[1]          # always interpola...

[View in documentation](modeling_hiera.py_docs.md)

### `num_query_pool`

Occurrences: 8

Context: ...    query_pool_layer = cumulative_depths[: config.num_query_pool]         query_strides = [math.prod(config.query_...

[View in documentation](modeling_hiera.py_docs.md)

### `num_tokens`

Occurrences: 2

Context: ...ial_shape, config.masked_unit_size)]         self.num_tokens = math.prod(tokens_spatial_shape)         self.is...

[View in documentation](modeling_hiera.py_docs.md)

### `num_windows`

Occurrences: 8

Context: ...s selected for masking at mask unit level         num_windows = math.prod(self.mask_spatial_shape)         len_...

[View in documentation](modeling_hiera.py_docs.md)

### `out_features`

Occurrences: 3

Context: ...g)          # Add layer norms to hidden states of out_features         hidden_states_norms = {}         for stag...

[View in documentation](modeling_hiera.py_docs.md)

### `output_attentions`

Occurrences: 48

Context: ...elf,         hidden_states: torch.Tensor,         output_attentions: bool = False,     ) -> tuple[torch.Tensor, Optio...

[View in documentation](modeling_hiera.py_docs.md)

### `output_hidden_states`

Occurrences: 43

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_hidden_states=True` is passed or when `config.output_hidden_sta...

[View in documentation](modeling_hiera.py_docs.md)

### `patch_embeddings`

Occurrences: 4

Context: ...shape)         self.is_mae = is_mae          self.patch_embeddings = HieraPatchEmbeddings(config, is_mae=is_mae)    ...

[View in documentation](modeling_hiera.py_docs.md)

### `patch_padding`

Occurrences: 1

Context: ...e=config.patch_stride,             padding=config.patch_padding,         )      def masked_conv(         self, pi...

[View in documentation](modeling_hiera.py_docs.md)

### `patch_size`

Occurrences: 3

Context: ...atTensor` of shape `(batch_size, sequence_length, patch_size ** 2 * num_channels)`):         Pixel reconstruct...

[View in documentation](modeling_hiera.py_docs.md)

### `patch_stride`

Occurrences: 14

Context: ...[i // s for i, s in zip(config.image_size, config.patch_stride)]         self.mask_spatial_shape = [i // s for i...

[View in documentation](modeling_hiera.py_docs.md)

### `pixel_values`

Occurrences: 38

Context: ...eddings(nn.Module):     """     This class turns `pixel_values` of shape `(batch_size, num_channels, height, wid...

[View in documentation](modeling_hiera.py_docs.md)

### `pooled_output`

Occurrences: 13

Context: ...en_states = hidden_states.transpose(1, 2)         pooled_output = self.pooler(hidden_states)         pooled_outpu...

[View in documentation](modeling_hiera.py_docs.md)

### `pooler_output`

Occurrences: 3

Context: ...class HieraModelOutput(ModelOutput):     r"""     pooler_output (`torch.FloatTensor` of shape `(batch_size, hidde...

[View in documentation](modeling_hiera.py_docs.md)

### `pos_embeds`

Occurrences: 12

Context: ...encoding(         self, embeddings: torch.Tensor, pos_embeds: torch.Tensor, height: int, width: int     ) -> t...

[View in documentation](modeling_hiera.py_docs.md)

### `position_embeddings`

Occurrences: 4

Context: ...chEmbeddings(config, is_mae=is_mae)          self.position_embeddings = nn.Parameter(torch.zeros(1, self.num_tokens, co...

[View in documentation](modeling_hiera.py_docs.md)

### `post_init`

Occurrences: 4

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self) -> HieraPat...

[View in documentation](modeling_hiera.py_docs.md)

### `pred_dim`

Occurrences: 2

Context: ...uery_stride[-1] ** config.num_query_pool)         pred_dim = (self.pred_stride ** len(config.query_stride)) ...

[View in documentation](modeling_hiera.py_docs.md)

### `pred_stride`

Occurrences: 5

Context: ...        # patch stride of prediction         self.pred_stride = config.patch_stride[-1] * (config.query_stride[...

[View in documentation](modeling_hiera.py_docs.md)

### `previous_stage_used_masked_attention`

Occurrences: 3

Context: ... applied post pooling on lower resolution         previous_stage_used_masked_attention = False         if stage_num is not None:        ...

[View in documentation](modeling_hiera.py_docs.md)

### `query_pool_layer`

Occurrences: 2

Context: ....depths, device="cpu").cumsum(0).tolist()         query_pool_layer = cumulative_depths[: config.num_query_pool]     ...

[View in documentation](modeling_hiera.py_docs.md)

### `query_stride`

Occurrences: 28

Context: ...size_output: int,         num_heads: int,         query_stride: int = 1,         window_size: int = 0,         u...

[View in documentation](modeling_hiera.py_docs.md)

### `query_stride_area`

Occurrences: 2

Context: ...area = math.prod(config.masked_unit_size)         query_stride_area = math.prod(config.query_stride)         for idx_...

[View in documentation](modeling_hiera.py_docs.md)

### `query_strides`

Occurrences: 2

Context: ...umulative_depths[: config.num_query_pool]         query_strides = [math.prod(config.query_stride) if i in query_p...

[View in documentation](modeling_hiera.py_docs.md)

### `random_masking`

Occurrences: 2

Context: ...ojection(pixel_values * bool_masked_pos)      def random_masking(         self, pixel_values: torch.FloatTensor, n...

[View in documentation](modeling_hiera.py_docs.md)

### `random_tensor`

Occurrences: 3

Context: ...k with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape, dtype=input.dtype...

[View in documentation](modeling_hiera.py_docs.md)

### `requests`

Occurrences: 4

Context: ...     >>> from PIL import Image         >>> import requests          >>> url = "http://images.cocodataset.org...

[View in documentation](modeling_hiera.py_docs.md)

### `reroll`

Occurrences: 4

Context: ...     self.stages.append(stage)          # Setting reroll schedule         # The first stage has to reverse...

[View in documentation](modeling_hiera.py_docs.md)

### `reshaped_hidden_states`

Occurrences: 19

Context: ...ass HieraEncoderOutput(ModelOutput):     r"""     reshaped_hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_hiera.py_docs.md)

### `return_dict`

Occurrences: 30

Context: ...      output_hidden_states: bool = False,         return_dict: bool = True,     ) -> Union[tuple, BaseModelOutp...

[View in documentation](modeling_hiera.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...       >>> inputs = image_processor(images=image, return_tensors="pt")          >>> outputs = model(**inputs)     ...

[View in documentation](modeling_hiera.py_docs.md)

### `seq_len`

Occurrences: 11

Context: ...[batch, tokens, channels]."""         batch_size, seq_len, _ = hidden_states.shape          num_windows = 1...

[View in documentation](modeling_hiera.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ...states` (patch embeddings) of shape `(batch_size, seq_length, hidden_size)` to be consumed by a     Transforme...

[View in documentation](modeling_hiera.py_docs.md)

### `sequence_length`

Occurrences: 8

Context: ...ed_pos (`torch.BoolTensor` of shape `(batch_size, sequence_length)`):         Tensor indicating which patches are m...

[View in documentation](modeling_hiera.py_docs.md)

### `sequence_output`

Occurrences: 5

Context: ...       return_dict=return_dict,         )         sequence_output = encoder_outputs[0]         pooled_output = None...

[View in documentation](modeling_hiera.py_docs.md)

### `spatial_dims`

Occurrences: 3

Context: ...ort any number of spatial dimensions         self.spatial_dims = len(config.patch_size)         if self.spatial_...

[View in documentation](modeling_hiera.py_docs.md)

### `sqrt_num_positions`

Occurrences: 3

Context: ...ew_width = width // self.patch_stride[1]          sqrt_num_positions = torch_int(num_positions**0.5)         pos_embed...

[View in documentation](modeling_hiera.py_docs.md)

### `stage_dimensions`

Occurrences: 3

Context: ...size, config.query_stride)         ]         self.stage_dimensions = [             int(config.embed_dim * config.emb...

[View in documentation](modeling_hiera.py_docs.md)

### `stage_ends`

Occurrences: 5

Context: ...()         hidden_size = config.embed_dim         stage_ends = [0] + cumulative_depths         masked_unit_are...

[View in documentation](modeling_hiera.py_docs.md)

### `stage_idx`

Occurrences: 4

Context: ...eroll(         self, hidden_states: torch.Tensor, stage_idx: int, bool_masked_pos: Optional[torch.BoolTensor]...

[View in documentation](modeling_hiera.py_docs.md)

### `stage_module`

Occurrences: 2

Context: ...tates + (reshaped_hidden_states,)          for i, stage_module in enumerate(self.stages):             layer_outp...

[View in documentation](modeling_hiera.py_docs.md)

### `stage_names`

Occurrences: 1

Context: ... = ()         for stage, hidden_state in zip(self.stage_names, hidden_states):             if stage in self.out...

[View in documentation](modeling_hiera.py_docs.md)

### `stage_num`

Occurrences: 5

Context: ...e: int,         use_mask_unit_attn: bool,         stage_num: Optional[int] = None,     ) -> None:         sup...

[View in documentation](modeling_hiera.py_docs.md)

### `stage_size`

Occurrences: 4

Context: ...to reverse all but the first unroll, etc.         stage_size = [i // s for i, s in zip(config.image_size, conf...

[View in documentation](modeling_hiera.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = True      @torch.no_grad()     def _init_weight...

[View in documentation](modeling_hiera.py_docs.md)

### `target_size`

Occurrences: 2

Context: ...    return self.projection(pixel_values)          target_size = pixel_values.shape[2:]         # Reshape bool_m...

[View in documentation](modeling_hiera.py_docs.md)

### `tokens_spatial_shape`

Occurrences: 7

Context: ....image_size = config.image_size[-2:]         self.tokens_spatial_shape = [i // s for i, s in zip(config.image_size, conf...

[View in documentation](modeling_hiera.py_docs.md)

### `tokens_spatial_shape_final`

Occurrences: 4

Context: ...ig.image_size, config.patch_stride)]         self.tokens_spatial_shape_final = [             i // s ** (config.num_query_pool)...

[View in documentation](modeling_hiera.py_docs.md)

### `torch`

Occurrences: 139

Context: ...aclass from typing import Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_hiera.py_docs.md)

### `torch_int`

Occurrences: 2

Context: ...del from ...utils import auto_docstring, logging, torch_int from ...utils.backbone_utils import BackboneMixin...

[View in documentation](modeling_hiera.py_docs.md)

### `total_depth`

Occurrences: 3

Context: ...nfig) -> None:         super().__init__()         total_depth = sum(config.depths)         # stochastic depth d...

[View in documentation](modeling_hiera.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...tentions else (attn_output, None)   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path...

[View in documentation](modeling_hiera.py_docs.md)

### `transformers.models.beit.modeling_beit.BeitDropPath`

Occurrences: 1

Context: ...* random_tensor     return output   # Copied from transformers.models.beit.modeling_beit.BeitDropPath with Beit->Hiera class HieraDropPath(nn.Module): ...

[View in documentation](modeling_hiera.py_docs.md)

### `transformers.models.beit.modeling_beit.drop_path`

Occurrences: 1

Context: ...tentions else (attn_output, None)   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_hiera.py_docs.md)

### `trunc_normal_`

Occurrences: 4

Context: ...stance(module, HieraEmbeddings):             init.trunc_normal_(module.position_embeddings, std=std)          eli...

[View in documentation](modeling_hiera.py_docs.md)

### `turns`

Occurrences: 1

Context: ...atchEmbeddings(nn.Module):     """     This class turns `pixel_values` of shape `(batch_size, num_channel...

[View in documentation](modeling_hiera.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport math from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_hiera.py_docs.md)

### `undo_windowing`

Occurrences: 4

Context: ...         return hidden_states, attn_weights   def undo_windowing(hidden_states: torch.Tensor, shape: list[int], ma...

[View in documentation](modeling_hiera.py_docs.md)

### `unroll`

Occurrences: 5

Context: ... if self.query_stride > 1:             # Refer to unroll to see how this performs a maxpool-Nd            ...

[View in documentation](modeling_hiera.py_docs.md)

### `unroll_schedule`

Occurrences: 6

Context: ...(config.image_size, config.patch_stride)]         unroll_schedule = [config.query_stride] * len(config.depths[:-1])...

[View in documentation](modeling_hiera.py_docs.md)

### `use_mask_unit_attn`

Occurrences: 12

Context: ...e: int = 1,         window_size: int = 0,         use_mask_unit_attn: bool = False,     ) -> None:         super().__i...

[View in documentation](modeling_hiera.py_docs.md)

### `use_return_dict`

Occurrences: 4

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if pixel_values is None:             rai...

[View in documentation](modeling_hiera.py_docs.md)

### `vision_transformer`

Occurrences: 2

Context: ...ino/blob/de9ee3df6cf39fac952ab558447af1fa1365362a/vision_transformer.py#L174-L194, and         - https://github.com/fa...

[View in documentation](modeling_hiera.py_docs.md)

### `window_size`

Occurrences: 12

Context: ...eads: int,         query_stride: int = 1,         window_size: int = 0,         use_mask_unit_attn: bool = Fals...

[View in documentation](modeling_hiera.py_docs.md)

