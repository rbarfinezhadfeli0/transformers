# Keywords: modeling_siglip.py

**File**: `src/transformers/models/siglip/modeling_siglip.py`
**Keywords extracted**: 228

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_attn_mask_utils import _prepare_...

[View in documentation](modeling_siglip.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...ageClassifierOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_siglip.py_docs.md)

### `AutoImageProcessor`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoImageProcessor, SiglipForImageClassification         >>> import ...

[View in documentation](modeling_siglip.py_docs.md)

### `AutoModel`

Occurrences: 6

Context: ...      >>> from transformers import AutoTokenizer, AutoModel         >>> import torch          >>> model = Aut...

[View in documentation](modeling_siglip.py_docs.md)

### `AutoProcessor`

Occurrences: 6

Context: ...ort requests         >>> from transformers import AutoProcessor, SiglipVisionModel          >>> model = SiglipVis...

[View in documentation](modeling_siglip.py_docs.md)

### `AutoTokenizer`

Occurrences: 4

Context: ...   ```python         >>> from transformers import AutoTokenizer, SiglipTextModel          >>> model = SiglipTextM...

[View in documentation](modeling_siglip.py_docs.md)

### `BaseModelOutput`

Occurrences: 5

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling, ImageClassifierOutpu...

[View in documentation](modeling_siglip.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 16

Context: ... from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling, ImageClassifierOutput from ...modeling_utils imp...

[View in documentation](modeling_siglip.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...odel."""  import math from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_siglip.py_docs.md)

### `FloatTensor`

Occurrences: 29

Context: ...t(ModelOutput):     r"""     image_embeds (`torch.FloatTensor` of shape `(batch_size, output_dim)` *optional* r...

[View in documentation](modeling_siglip.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ..._4d_attention_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_siglip.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 Google AI and The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modeling_siglip.py_docs.md)

### `Image`

Occurrences: 6

Context: ...s:          ```python         >>> from PIL import Image         >>> import requests         >>> from tran...

[View in documentation](modeling_siglip.py_docs.md)

### `ImageClassifierOutput`

Occurrences: 3

Context: ...port BaseModelOutput, BaseModelOutputWithPooling, ImageClassifierOutput from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_siglip.py_docs.md)

### `ImageNet`

Occurrences: 1

Context: ...l hidden states of     the patch tokens) e.g. for ImageNet.     """ ) class SiglipForImageClassification(Sig...

[View in documentation](modeling_siglip.py_docs.md)

### `LayerNorm`

Occurrences: 6

Context: ... config.hidden_size         self.layer_norm1 = nn.LayerNorm(self.embed_dim, eps=config.layer_norm_eps)       ...

[View in documentation](modeling_siglip.py_docs.md)

### `LongTensor`

Occurrences: 5

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         position_ids: Optional[torch.Lon...

[View in documentation](modeling_siglip.py_docs.md)

### `ModelOutput`

Occurrences: 4

Context: ...ng_utils import Unpack from ...utils import (     ModelOutput,     TransformersKwargs,     auto_docstring,     ...

[View in documentation](modeling_siglip.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...    self.config = config         self.layers = nn.ModuleList([SiglipEncoderLayer(config) for _ in range(config...

[View in documentation](modeling_siglip.py_docs.md)

### `MultiheadAttention`

Occurrences: 1

Context: ...g.hidden_size))         self.attention = torch.nn.MultiheadAttention(config.hidden_size, config.num_attention_heads, b...

[View in documentation](modeling_siglip.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_siglip.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Siglip model."""  import math from collections.ab...

[View in documentation](modeling_siglip.py_docs.md)

### `SigLIP`

Occurrences: 4

Context: ..._ids, position_ids=position_ids)          # note: SigLIP's text model does not use a causal mask, unlike t...

[View in documentation](modeling_siglip.py_docs.md)

### `SiglipAttention`

Occurrences: 5

Context: ...s()      return attn_output, attn_weights   class SiglipAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_siglip.py_docs.md)

### `SiglipConfig`

Occurrences: 8

Context: ...ck_model_inputs from .configuration_siglip import SiglipConfig, SiglipTextConfig, SiglipVisionConfig   def varia...

[View in documentation](modeling_siglip.py_docs.md)

### `SiglipEncoder`

Occurrences: 3

Context: ...altclip.AltCLIPEncoder with AltCLIP->Siglip class SiglipEncoder(nn.Module):     """     Transformer encoder consi...

[View in documentation](modeling_siglip.py_docs.md)

### `SiglipEncoderLayer`

Occurrences: 6

Context: ...dden_states)         return hidden_states   class SiglipEncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_siglip.py_docs.md)

### `SiglipForImageClassification`

Occurrences: 5

Context: ...odule.logit_bias)         elif isinstance(module, SiglipForImageClassification):             init.normal_(                 modul...

[View in documentation](modeling_siglip.py_docs.md)

### `SiglipMLP`

Occurrences: 4

Context: ...lip.modeling_clip.CLIPMLP with CLIP->Siglip class SiglipMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_siglip.py_docs.md)

### `SiglipModel`

Occurrences: 5

Context: ...ion.in_proj_bias)         elif isinstance(module, SiglipModel):             init.zeros_(module.logit_scale)    ...

[View in documentation](modeling_siglip.py_docs.md)

### `SiglipMultiheadAttentionPoolingHead`

Occurrences: 4

Context: ...beddings",         "SiglipEncoderLayer",         "SiglipMultiheadAttentionPoolingHead",     ]     _supports_flash_attn = True     _supp...

[View in documentation](modeling_siglip.py_docs.md)

### `SiglipOutput`

Occurrences: 3

Context: ....modeling_clip.CLIPOutput with CLIP->Siglip class SiglipOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_siglip.py_docs.md)

### `SiglipPreTrainedModel`

Occurrences: 7

Context: ...     return hidden_states   @auto_docstring class SiglipPreTrainedModel(PreTrainedModel):     config: SiglipConfig     ba...

[View in documentation](modeling_siglip.py_docs.md)

### `SiglipTextConfig`

Occurrences: 8

Context: ...s from .configuration_siglip import SiglipConfig, SiglipTextConfig, SiglipVisionConfig   def variance_scaling_(tenso...

[View in documentation](modeling_siglip.py_docs.md)

### `SiglipTextEmbeddings`

Occurrences: 3

Context: ...g_clip.CLIPTextEmbeddings with CLIP->Siglip class SiglipTextEmbeddings(nn.Module):     def __init__(self, config: Siglip...

[View in documentation](modeling_siglip.py_docs.md)

### `SiglipTextModel`

Occurrences: 8

Context: ...ng the projection layer to the pooled output of [`SiglipTextModel`].     image_embeds (`torch.FloatTensor` of shape...

[View in documentation](modeling_siglip.py_docs.md)

### `SiglipTextModelOutput`

Occurrences: 1

Context: ..._clip.CLIPTextModelOutput with CLIP->Siglip class SiglipTextModelOutput(ModelOutput):     r"""     text_embeds (`torch.Fl...

[View in documentation](modeling_siglip.py_docs.md)

### `SiglipTextTransformer`

Occurrences: 2

Context: ...elOutput(last_hidden_state=hidden_states)   class SiglipTextTransformer(nn.Module):     def __init__(self, config: Siglip...

[View in documentation](modeling_siglip.py_docs.md)

### `SiglipVisionConfig`

Occurrences: 9

Context: ...ion_siglip import SiglipConfig, SiglipTextConfig, SiglipVisionConfig   def variance_scaling_(tensor, mode="fan_in", di...

[View in documentation](modeling_siglip.py_docs.md)

### `SiglipVisionEmbeddings`

Occurrences: 4

Context: ...           for k in self.keys()         )   class SiglipVisionEmbeddings(nn.Module):     def __init__(self, config: Siglip...

[View in documentation](modeling_siglip.py_docs.md)

### `SiglipVisionModel`

Occurrences: 9

Context: ...ng the projection layer to the pooled output of [`SiglipVisionModel`].     text_model_output (`BaseModelOutputWithPoo...

[View in documentation](modeling_siglip.py_docs.md)

### `SiglipVisionModelOutput`

Occurrences: 1

Context: ...lip.CLIPVisionModelOutput with CLIP->Siglip class SiglipVisionModelOutput(ModelOutput):     r"""     image_embeds (`torch.F...

[View in documentation](modeling_siglip.py_docs.md)

### `SiglipVisionTransformer`

Occurrences: 2

Context: ...tion_ids,             **kwargs,         )   class SiglipVisionTransformer(SiglipPreTrainedModel):     _can_record_outputs =...

[View in documentation](modeling_siglip.py_docs.md)

### `TransformersKwargs`

Occurrences: 10

Context: ...npack from ...utils import (     ModelOutput,     TransformersKwargs,     auto_docstring,     can_return_tuple,     fi...

[View in documentation](modeling_siglip.py_docs.md)

### `TypeError`

Occurrences: 2

Context: ...text_config, SiglipTextConfig):             raise TypeError(                 "config.text_config is expected ...

[View in documentation](modeling_siglip.py_docs.md)

### `Unpack`

Occurrences: 10

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import (     ModelOutput,     Trans...

[View in documentation](modeling_siglip.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...m_(tensor, -bound, bound)     else:         raise ValueError(f"invalid distribution {distribution}")   def lec...

[View in documentation](modeling_siglip.py_docs.md)

### `__init__`

Occurrences: 26

Context: ... class SiglipVisionEmbeddings(nn.Module):     def __init__(self, config: SiglipVisionConfig):         super(...

[View in documentation](modeling_siglip.py_docs.md)

### `_calculate_fan_in_and_fan_out`

Occurrences: 2

Context: ...ch from torch import nn from torch.nn.init import _calculate_fan_in_and_fan_out  from ... import initialization as init from ...a...

[View in documentation](modeling_siglip.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...lipAttention,     }      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_siglip.py_docs.md)

### `_prepare_4d_attention_mask`

Occurrences: 2

Context: ...rt ACT2FN from ...modeling_attn_mask_utils import _prepare_4d_attention_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_siglip.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...nit__()         self.config = config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn...

[View in documentation](modeling_siglip.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...w_width),             mode="bicubic",             align_corners=False,         )          patch_pos_embed = patch...

[View in documentation](modeling_siglip.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...self.head_dim**-0.5         self.dropout = config.attention_dropout         self.is_causal = False          self.k_pr...

[View in documentation](modeling_siglip.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...um_heads, self.head_dim).transpose(1, 2)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_siglip.py_docs.md)

### `attention_mask`

Occurrences: 27

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_siglip.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_siglip.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...t,     dropout: float = 0.0,     **kwargs, ):     attn_weights = torch.matmul(query, key.transpose(-1, -2)) * sc...

[View in documentation](modeling_siglip.py_docs.md)

### `auto_docstring`

Occurrences: 19

Context: ...rt (     ModelOutput,     TransformersKwargs,     auto_docstring,     can_return_tuple,     filter_out_non_signatu...

[View in documentation](modeling_siglip.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...el(PreTrainedModel):     config: SiglipConfig     base_model_prefix = "siglip"     input_modalities = ["image", "text...

[View in documentation](modeling_siglip.py_docs.md)

### `batch_first`

Occurrences: 1

Context: ...n(config.hidden_size, config.num_attention_heads, batch_first=True)         self.layernorm = nn.LayerNorm(confi...

[View in documentation](modeling_siglip.py_docs.md)

### `batch_size`

Occurrences: 16

Context: ...     image_embeds (`torch.FloatTensor` of shape `(batch_size, output_dim)` *optional* returned when model is i...

[View in documentation](modeling_siglip.py_docs.md)

### `big_vision`

Occurrences: 2

Context: ...# Adapted from https://github.com/google-research/big_vision/blob/01edb81a4716f93a48be43b3a4af14e29cdb3a7f/big...

[View in documentation](modeling_siglip.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ...,     TransformersKwargs,     auto_docstring,     can_return_tuple,     filter_out_non_signature_kwargs,     torch_i...

[View in documentation](modeling_siglip.py_docs.md)

### `check_model_inputs`

Occurrences: 6

Context: ...gs,     torch_int, ) from ...utils.generic import check_model_inputs from .configuration_siglip import SiglipConfig, S...

[View in documentation](modeling_siglip.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...se. """PyTorch Siglip model."""  import math from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_siglip.py_docs.md)

### `configuration_siglip`

Occurrences: 1

Context: ... ...utils.generic import check_model_inputs from .configuration_siglip import SiglipConfig, SiglipTextConfig, SiglipVisi...

[View in documentation](modeling_siglip.py_docs.md)

### `custom_intro`

Occurrences: 5

Context: ...ution="normal")   @dataclass @auto_docstring(     custom_intro="""     Base class for vision model's outputs tha...

[View in documentation](modeling_siglip.py_docs.md)

### `dataclass`

Occurrences: 4

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Any, Optional, Union  import n...

[View in documentation](modeling_siglip.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from dataclasses import dataclass from typing import Any, Optional...

[View in documentation](modeling_siglip.py_docs.md)

### `default_flax_embed_init`

Occurrences: 2

Context: ...="fan_in", distribution="truncated_normal")   def default_flax_embed_init(tensor):     variance_scaling_(tensor, mode="fan_...

[View in documentation](modeling_siglip.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...ition_embeddings          return embeddings   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_siglip.py_docs.md)

### `embed_dim`

Occurrences: 30

Context: ...nit__()         self.config = config         self.embed_dim = config.hidden_size         self.image_size = co...

[View in documentation](modeling_siglip.py_docs.md)

### `embeddings`

Occurrences: 27

Context: ...r vision model's outputs that also contains image embeddings of the pooling of the last hidden states.     """...

[View in documentation](modeling_siglip.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ...        hidden_states = inputs_embeds         for encoder_layer in self.layers:             hidden_states = encod...

[View in documentation](modeling_siglip.py_docs.md)

### `encoder_outputs`

Occurrences: 4

Context: ...ask(attention_mask, hidden_states.dtype)          encoder_outputs: BaseModelOutput = self.encoder(             inpu...

[View in documentation](modeling_siglip.py_docs.md)

### `fan_avg`

Occurrences: 1

Context: ...n_out":         denom = fan_out     elif mode == "fan_avg":         denom = (fan_in + fan_out) / 2      var...

[View in documentation](modeling_siglip.py_docs.md)

### `fan_in`

Occurrences: 7

Context: ...isionConfig   def variance_scaling_(tensor, mode="fan_in", distribution="normal"):     fan_in, fan_out = _...

[View in documentation](modeling_siglip.py_docs.md)

### `fan_out`

Occurrences: 4

Context: ...ode="fan_in", distribution="normal"):     fan_in, fan_out = _calculate_fan_in_and_fan_out(tensor)     if mo...

[View in documentation](modeling_siglip.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 3

Context: ...gs,     auto_docstring,     can_return_tuple,     filter_out_non_signature_kwargs,     torch_int, ) from ...utils.generic import ch...

[View in documentation](modeling_siglip.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...self.encoder = SiglipEncoder(config)         self.final_layer_norm = nn.LayerNorm(embed_dim, eps=config.layer_norm_e...

[View in documentation](modeling_siglip.py_docs.md)

### `forward`

Occurrences: 13

Context: ... -1, dim)         return patch_pos_embed      def forward(self, pixel_values: torch.FloatTensor, interpolat...

[View in documentation](modeling_siglip.py_docs.md)

### `from`

Occurrences: 37

Context: ...License. """PyTorch Siglip model."""  import math from collections.abc import Callable from dataclasses ...

[View in documentation](modeling_siglip.py_docs.md)

### `from_pretrained`

Occurrences: 12

Context: ...lipTextModel          >>> model = SiglipTextModel.from_pretrained("google/siglip-base-patch16-224")         >>> tok...

[View in documentation](modeling_siglip.py_docs.md)

### `get_image_features`

Occurrences: 2

Context: ...on_signature_kwargs()     @auto_docstring     def get_image_features(         self,         pixel_values: torch.FloatT...

[View in documentation](modeling_siglip.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...inal processing         self.post_init()      def get_input_embeddings(self) -> nn.Module:         return self.text_mode...

[View in documentation](modeling_siglip.py_docs.md)

### `get_text_features`

Occurrences: 2

Context: ...on_signature_kwargs()     @auto_docstring     def get_text_features(         self,         input_ids: torch.Tensor,  ...

[View in documentation](modeling_siglip.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      # Ignore copy     @auto_docstring   ...

[View in documentation](modeling_siglip.py_docs.md)

### `head_dim`

Occurrences: 6

Context: ...m_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.num_heads         if sel...

[View in documentation](modeling_siglip.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn.Linear(config.hidden_size,...

[View in documentation](modeling_siglip.py_docs.md)

### `hidden_size`

Occurrences: 15

Context: ...f.config = config         self.embed_dim = config.hidden_size         self.image_size = config.image_size      ...

[View in documentation](modeling_siglip.py_docs.md)

### `hidden_state`

Occurrences: 11

Context: ...lf.mlp = SiglipMLP(config)      def forward(self, hidden_state):         batch_size = hidden_state.shape[0]     ...

[View in documentation](modeling_siglip.py_docs.md)

### `hidden_states`

Occurrences: 43

Context: ...den_state: Optional[torch.FloatTensor] = None     hidden_states: Optional[tuple[torch.FloatTensor, ...]] = None  ...

[View in documentation](modeling_siglip.py_docs.md)

### `https`

Occurrences: 3

Context: ...lass embeddings.          Adapted from:         - https://github.com/facebookresearch/dino/blob/de9ee3df6...

[View in documentation](modeling_siglip.py_docs.md)

### `image_batch_size`

Occurrences: 2

Context: ... logits_per_image (`torch.FloatTensor` of shape `(image_batch_size, text_batch_size)`):         The scaled dot produ...

[View in documentation](modeling_siglip.py_docs.md)

### `image_embeds`

Occurrences: 13

Context: ...iglipVisionModelOutput(ModelOutput):     r"""     image_embeds (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_siglip.py_docs.md)

### `image_features`

Occurrences: 2

Context: ...Tensor:         r"""         Returns:             image_features (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_siglip.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...l be random if seed is not set above.         >>> image_processor = AutoImageProcessor.from_pretrained("google/sigl...

[View in documentation](modeling_siglip.py_docs.md)

### `image_size`

Occurrences: 3

Context: ... self.embed_dim = config.hidden_size         self.image_size = config.image_size         self.patch_size = con...

[View in documentation](modeling_siglip.py_docs.md)

### `image_text`

Occurrences: 1

Context: ...48be43b3a4af14e29cdb3a7f/big_vision/trainers/proj/image_text/siglip.py#L287             eye = torch.eye(logits...

[View in documentation](modeling_siglip.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...rocessor, AutoModel         >>> from transformers.image_utils import load_image          >>> model = AutoModel....

[View in documentation](modeling_siglip.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...    self.patch_embedding = nn.Conv2d(             in_channels=config.num_channels,             out_channels=sel...

[View in documentation](modeling_siglip.py_docs.md)

### `in_proj_bias`

Occurrences: 1

Context: ..._weight)             init.zeros_(module.attention.in_proj_bias)         elif isinstance(module, SiglipModel):   ...

[View in documentation](modeling_siglip.py_docs.md)

### `in_proj_weight`

Occurrences: 1

Context: ...            init.xavier_uniform_(module.attention.in_proj_weight)             init.zeros_(module.attention.in_proj...

[View in documentation](modeling_siglip.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...rt _calculate_fan_in_and_fan_out  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_siglip.py_docs.md)

### `initializer_factor`

Occurrences: 1

Context: ...fig.vision_config.hidden_size**-0.5 * self.config.initializer_factor,             )         elif isinstance(module, (n...

[View in documentation](modeling_siglip.py_docs.md)

### `input_ids`

Occurrences: 21

Context: ...        )      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modeling_siglip.py_docs.md)

### `input_modalities`

Occurrences: 4

Context: ...SiglipConfig     base_model_prefix = "siglip"     input_modalities = ["image", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_siglip.py_docs.md)

### `input_shape`

Occurrences: 2

Context: ...ueError("You have to specify input_ids")          input_shape = input_ids.size()         input_ids = input_ids....

[View in documentation](modeling_siglip.py_docs.md)

### `inputs_embeds`

Occurrences: 9

Context: ...n_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,     ) -> tor...

[View in documentation](modeling_siglip.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...  self.fc1 = nn.Linear(config.hidden_size, config.intermediate_size)         self.fc2 = nn.Linear(config.intermediate...

[View in documentation](modeling_siglip.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 19

Context: ...ions).expand((1, -1)), persistent=False)      def interpolate_pos_encoding(self, embeddings: torch.Tensor, height: int, widt...

[View in documentation](modeling_siglip.py_docs.md)

### `is_causal`

Occurrences: 3

Context: ...f.dropout = config.attention_dropout         self.is_causal = False          self.k_proj = nn.Linear(self.emb...

[View in documentation](modeling_siglip.py_docs.md)

### `is_tracing`

Occurrences: 1

Context: ...for dynamic input shapes         if not torch.jit.is_tracing() and num_patches == num_positions and height == ...

[View in documentation](modeling_siglip.py_docs.md)

### `k_proj`

Occurrences: 4

Context: ...pout         self.is_causal = False          self.k_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_siglip.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...         out_channels=self.embed_dim,             kernel_size=self.patch_size,             stride=self.patch_si...

[View in documentation](modeling_siglip.py_docs.md)

### `last_hidden_state`

Occurrences: 22

Context: ...ge_embeds: Optional[torch.FloatTensor] = None     last_hidden_state: Optional[torch.FloatTensor] = None     hidden_st...

[View in documentation](modeling_siglip.py_docs.md)

### `layer_norm_eps`

Occurrences: 5

Context: ...r_norm1 = nn.LayerNorm(self.embed_dim, eps=config.layer_norm_eps)         self.self_attn = SiglipAttention(config)...

[View in documentation](modeling_siglip.py_docs.md)

### `lecun_normal_`

Occurrences: 2

Context: ...ror(f"invalid distribution {distribution}")   def lecun_normal_(tensor):     variance_scaling_(tensor, mode="fan_...

[View in documentation](modeling_siglip.py_docs.md)

### `load_image`

Occurrences: 2

Context: ...         >>> from transformers.image_utils import load_image          >>> model = AutoModel.from_pretrained("g...

[View in documentation](modeling_siglip.py_docs.md)

### `logit_bias`

Occurrences: 5

Context: ...odule.logit_scale)             init.zeros_(module.logit_bias)         elif isinstance(module, SiglipForImageCl...

[View in documentation](modeling_siglip.py_docs.md)

### `logit_scale`

Occurrences: 5

Context: ...ule, SiglipModel):             init.zeros_(module.logit_scale)             init.zeros_(module.logit_bias)      ...

[View in documentation](modeling_siglip.py_docs.md)

### `logits_per_image`

Occurrences: 8

Context: ...  Contrastive loss for image-text similarity.     logits_per_image (`torch.FloatTensor` of shape `(image_batch_size,...

[View in documentation](modeling_siglip.py_docs.md)

### `logits_per_text`

Occurrences: 12

Context: ...nts the image-text         similarity scores.     logits_per_text (`torch.FloatTensor` of shape `(text_batch_size, ...

[View in documentation](modeling_siglip.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(labels, logits, self.config)          return Imag...

[View in documentation](modeling_siglip.py_docs.md)

### `main_input_name`

Occurrences: 2

Context: ...TrainedModel):     config: SiglipVisionConfig     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_siglip.py_docs.md)

### `manual_seed`

Occurrences: 1

Context: ...ge         >>> import requests          >>> torch.manual_seed(3)  # doctest: +IGNORE_RESULT         >>> url = "...

[View in documentation](modeling_siglip.py_docs.md)

### `math`

Occurrences: 4

Context: ... the License. """PyTorch Siglip model."""  import math from collections.abc import Callable from datacla...

[View in documentation](modeling_siglip.py_docs.md)

### `max_length`

Occurrences: 6

Context: ...       >>> # important: make sure to set padding="max_length" as that's how the model was trained         >>> ...

[View in documentation](modeling_siglip.py_docs.md)

### `max_position_embedding`

Occurrences: 3

Context: ... is not None else inputs_embeds.shape[-2]         max_position_embedding = self.position_embedding.weight.shape[0]        ...

[View in documentation](modeling_siglip.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...    self.position_embedding = nn.Embedding(config.max_position_embeddings, embed_dim)          # position_ids (1, len posit...

[View in documentation](modeling_siglip.py_docs.md)

### `modeling_altclip`

Occurrences: 1

Context: ...ight)   # Copied from transformers.models.altclip.modeling_altclip.AltCLIPEncoder with AltCLIP->Siglip class SiglipE...

[View in documentation](modeling_siglip.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_attn_mask_utils import _prepare_4d_attention_mask from ...modelin...

[View in documentation](modeling_siglip.py_docs.md)

### `modeling_clip`

Occurrences: 5

Context: ...     """ ) # Copied from transformers.models.clip.modeling_clip.CLIPVisionModelOutput with CLIP->Siglip class Sig...

[View in documentation](modeling_siglip.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...k_utils import _prepare_4d_attention_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_siglip.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPoolin...

[View in documentation](modeling_siglip.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...lOutputWithPooling, ImageClassifierOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_siglip.py_docs.md)

### `new_height`

Occurrences: 2

Context: ...e(0)          dim = embeddings.shape[-1]          new_height = height // self.patch_size         new_width = w...

[View in documentation](modeling_siglip.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...   new_height = height // self.patch_size         new_width = width // self.patch_size          sqrt_num_posi...

[View in documentation](modeling_siglip.py_docs.md)

### `no_grad`

Occurrences: 4

Context: ... "attentions": SiglipAttention,     }      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_siglip.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ...onfig.hidden_size         self.num_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.nu...

[View in documentation](modeling_siglip.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...dding = nn.Conv2d(             in_channels=config.num_channels,             out_channels=self.embed_dim,        ...

[View in documentation](modeling_siglip.py_docs.md)

### `num_heads`

Occurrences: 9

Context: ... self.embed_dim = config.hidden_size         self.num_heads = config.num_attention_heads         self.head_di...

[View in documentation](modeling_siglip.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ..."""     Transformer encoder consisting of `config.num_hidden_layers` self attention layers. Each layer is a     [`Sig...

[View in documentation](modeling_siglip.py_docs.md)

### `num_labels`

Occurrences: 7

Context: ...e:         super().__init__(config)          self.num_labels = config.num_labels          # Create the vision ...

[View in documentation](modeling_siglip.py_docs.md)

### `num_patches`

Occurrences: 4

Context: ...         padding="valid",         )          self.num_patches = (self.image_size // self.patch_size) ** 2      ...

[View in documentation](modeling_siglip.py_docs.md)

### `num_positions`

Occurrences: 6

Context: ....image_size // self.patch_size) ** 2         self.num_positions = self.num_patches         self.position_embeddin...

[View in documentation](modeling_siglip.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...s from typing import Any, Optional, Union  import numpy as np import torch from torch import nn from torc...

[View in documentation](modeling_siglip.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...ts_per_text.device)             m1_diag1 = -torch.ones_like(logits_per_text) + 2 * eye             loglik = t...

[View in documentation](modeling_siglip.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...     in_channels=config.num_channels,             out_channels=self.embed_dim,             kernel_size=self.patc...

[View in documentation](modeling_siglip.py_docs.md)

### `out_proj`

Occurrences: 4

Context: ...near(self.embed_dim, self.embed_dim)         self.out_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_siglip.py_docs.md)

### `output_dim`

Occurrences: 6

Context: ...mbeds (`torch.FloatTensor` of shape `(batch_size, output_dim)` *optional* returned when model is initialized w...

[View in documentation](modeling_siglip.py_docs.md)

### `patch_embedding`

Occurrences: 4

Context: ...self.patch_size = config.patch_size          self.patch_embedding = nn.Conv2d(             in_channels=config.num_c...

[View in documentation](modeling_siglip.py_docs.md)

### `patch_embeds`

Occurrences: 2

Context: ...dtype = self.patch_embedding.weight.dtype         patch_embeds = self.patch_embedding(pixel_values.to(dtype=targ...

[View in documentation](modeling_siglip.py_docs.md)

### `patch_pos_embed`

Occurrences: 10

Context: ...lf.position_embedding(self.position_ids)          patch_pos_embed = self.position_embedding.weight.unsqueeze(0)    ...

[View in documentation](modeling_siglip.py_docs.md)

### `patch_size`

Occurrences: 7

Context: ... self.image_size = config.image_size         self.patch_size = config.patch_size          self.patch_embedding...

[View in documentation](modeling_siglip.py_docs.md)

### `pixel_values`

Occurrences: 18

Context: ...    return patch_pos_embed      def forward(self, pixel_values: torch.FloatTensor, interpolate_pos_encoding=Fals...

[View in documentation](modeling_siglip.py_docs.md)

### `pooled_output`

Occurrences: 10

Context: ...ken's hidden state, which may be padding.         pooled_output = last_hidden_state[:, -1, :]         pooled_outp...

[View in documentation](modeling_siglip.py_docs.md)

### `pooler_output`

Occurrences: 12

Context: ... obtained by applying the projection layer to the pooler_output.     """      image_embeds: Optional[torch.FloatT...

[View in documentation](modeling_siglip.py_docs.md)

### `position_embedding`

Occurrences: 9

Context: ...elf.num_positions = self.num_patches         self.position_embedding = nn.Embedding(self.num_positions, self.embed_dim...

[View in documentation](modeling_siglip.py_docs.md)

### `position_embeddings`

Occurrences: 2

Context: ...embeds = self.token_embedding(input_ids)          position_embeddings = self.position_embedding(position_ids)         e...

[View in documentation](modeling_siglip.py_docs.md)

### `position_ids`

Occurrences: 22

Context: ...ns, self.embed_dim)         self.register_buffer("position_ids", torch.arange(self.num_positions).expand((1, -1)...

[View in documentation](modeling_siglip.py_docs.md)

### `post_init`

Occurrences: 4

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self) -> nn.Modul...

[View in documentation](modeling_siglip.py_docs.md)

### `post_layernorm`

Occurrences: 2

Context: ...self.encoder = SiglipEncoder(config)         self.post_layernorm = nn.LayerNorm(embed_dim, eps=config.layer_norm_e...

[View in documentation](modeling_siglip.py_docs.md)

### `predicted_class_idx`

Occurrences: 2

Context: ...model predicts one of the two classes         >>> predicted_class_idx = logits.argmax(-1).item()         >>> print("Pre...

[View in documentation](modeling_siglip.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import (     ModelOut...

[View in documentation](modeling_siglip.py_docs.md)

### `projection_size`

Occurrences: 1

Context: ...          self.head = nn.Linear(embed_dim, config.projection_size)      @can_return_tuple     @auto_docstring     d...

[View in documentation](modeling_siglip.py_docs.md)

### `q_proj`

Occurrences: 4

Context: ...near(self.embed_dim, self.embed_dim)         self.q_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_siglip.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...(self.num_positions, self.embed_dim)         self.register_buffer("position_ids", torch.arange(self.num_positions)....

[View in documentation](modeling_siglip.py_docs.md)

### `requests`

Occurrences: 6

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import AutoProcesso...

[View in documentation](modeling_siglip.py_docs.md)

### `return_loss`

Occurrences: 4

Context: ...nsor` of shape `(1,)`, *optional*, returned when `return_loss` is `True`):         Contrastive loss for image-t...

[View in documentation](modeling_siglip.py_docs.md)

### `return_tensors`

Occurrences: 6

Context: ... cat", "a photo of a dog"], padding="max_length", return_tensors="pt")          >>> outputs = model(**inputs)     ...

[View in documentation](modeling_siglip.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...mbed_dim, eps=config.layer_norm_eps)         self.self_attn = SiglipAttention(config)         self.layer_norm...

[View in documentation](modeling_siglip.py_docs.md)

### `seq_len`

Occurrences: 1

Context: ... uses_flash_attention:             # [batch_size, seq_len] -> [batch_size, 1, tgt_seq_len, src_seq_len]    ...

[View in documentation](modeling_siglip.py_docs.md)

### `seq_length`

Occurrences: 9

Context: ...oatTensor] = None,     ) -> torch.Tensor:         seq_length = input_ids.shape[-1] if input_ids is not None el...

[View in documentation](modeling_siglip.py_docs.md)

### `sequence_output`

Occurrences: 4

Context: ...ncoding,             **kwargs,         )          sequence_output = outputs.last_hidden_state          # average po...

[View in documentation](modeling_siglip.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...lf.text_model.embeddings.token_embedding      def set_input_embeddings(self, value):         self.text_model.embeddings....

[View in documentation](modeling_siglip.py_docs.md)

### `sqrt_num_positions`

Occurrences: 3

Context: ...    new_width = width // self.patch_size          sqrt_num_positions = torch_int(num_positions**0.5)         patch_pos...

[View in documentation](modeling_siglip.py_docs.md)

### `src_seq_len`

Occurrences: 1

Context: ...ch_size, seq_len] -> [batch_size, 1, tgt_seq_len, src_seq_len]             attention_mask = _prepare_4d_attenti...

[View in documentation](modeling_siglip.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...lip"     input_modalities = ["image", "text"]     supports_gradient_checkpointing = True      _no_split_modules = [         "Siglip...

[View in documentation](modeling_siglip.py_docs.md)

### `target_dtype`

Occurrences: 2

Context: ... _, _, height, width = pixel_values.shape         target_dtype = self.patch_embedding.weight.dtype         patch...

[View in documentation](modeling_siglip.py_docs.md)

### `text_batch_size`

Occurrences: 2

Context: ...(`torch.FloatTensor` of shape `(image_batch_size, text_batch_size)`):         The scaled dot product scores between...

[View in documentation](modeling_siglip.py_docs.md)

### `text_config`

Occurrences: 6

Context: ..._init__(config)          if not isinstance(config.text_config, SiglipTextConfig):             raise TypeError( ...

[View in documentation](modeling_siglip.py_docs.md)

### `text_embeds`

Occurrences: 16

Context: ... SiglipTextModelOutput(ModelOutput):     r"""     text_embeds (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_siglip.py_docs.md)

### `text_features`

Occurrences: 2

Context: ...Tensor:         r"""         Returns:             text_features (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_siglip.py_docs.md)

### `text_model`

Occurrences: 10

Context: ...g):         super().__init__(config)         self.text_model = SiglipTextTransformer(config)         # Initial...

[View in documentation](modeling_siglip.py_docs.md)

### `text_model_output`

Occurrences: 4

Context: ...o the pooled output of [`SiglipVisionModel`].     text_model_output (`BaseModelOutputWithPooling`):         The outpu...

[View in documentation](modeling_siglip.py_docs.md)

### `text_outputs`

Occurrences: 5

Context: ...et_text_features(**inputs)         ```"""         text_outputs: BaseModelOutputWithPooling = self.text_model(   ...

[View in documentation](modeling_siglip.py_docs.md)

### `tgt_seq_len`

Occurrences: 1

Context: ...       # [batch_size, seq_len] -> [batch_size, 1, tgt_seq_len, src_seq_len]             attention_mask = _prepa...

[View in documentation](modeling_siglip.py_docs.md)

### `tie_last_hidden_states`

Occurrences: 3

Context: ....token_embedding = value      @check_model_inputs(tie_last_hidden_states=False)     @auto_docstring     def forward(      ...

[View in documentation](modeling_siglip.py_docs.md)

### `to_tuple`

Occurrences: 2

Context: ...utput: BaseModelOutputWithPooling = None      def to_tuple(self) -> tuple[Any]:         return tuple(       ...

[View in documentation](modeling_siglip.py_docs.md)

### `token_embedding`

Occurrences: 4

Context: ...     embed_dim = config.hidden_size          self.token_embedding = nn.Embedding(config.vocab_size, embed_dim)     ...

[View in documentation](modeling_siglip.py_docs.md)

### `torch`

Occurrences: 93

Context: ...t Any, Optional, Union  import numpy as np import torch from torch import nn from torch.nn.init import _c...

[View in documentation](modeling_siglip.py_docs.md)

### `torch.nn.init`

Occurrences: 1

Context: ...umpy as np import torch from torch import nn from torch.nn.init import _calculate_fan_in_and_fan_out  from ... im...

[View in documentation](modeling_siglip.py_docs.md)

### `torch_int`

Occurrences: 2

Context: ...n_tuple,     filter_out_non_signature_kwargs,     torch_int, ) from ...utils.generic import check_model_input...

[View in documentation](modeling_siglip.py_docs.md)

### `transformers`

Occurrences: 13

Context: ...f the last hidden states.     """ ) # Copied from transformers.models.clip.modeling_clip.CLIPVisionModelOutput w...

[View in documentation](modeling_siglip.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ... import AutoProcessor, AutoModel         >>> from transformers.image_utils import load_image          >>> model = AutoModel....

[View in documentation](modeling_siglip.py_docs.md)

### `transformers.models.altclip.modeling_altclip.AltCLIPEncoder`

Occurrences: 1

Context: ...        init.ones_(module.weight)   # Copied from transformers.models.altclip.modeling_altclip.AltCLIPEncoder with AltCLIP->Siglip class SiglipEncoder(nn.Modul...

[View in documentation](modeling_siglip.py_docs.md)

### `transformers.models.clip.modeling_clip.CLIPMLP`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.clip.modeling_clip.CLIPMLP with CLIP->Siglip class SiglipMLP(nn.Module):    ...

[View in documentation](modeling_siglip.py_docs.md)

### `transformers.models.clip.modeling_clip.CLIPOutput`

Occurrences: 1

Context: ...= None   @dataclass @auto_docstring # Copied from transformers.models.clip.modeling_clip.CLIPOutput with CLIP->Siglip class SiglipOutput(ModelOutput)...

[View in documentation](modeling_siglip.py_docs.md)

### `transformers.models.clip.modeling_clip.CLIPTextEmbeddings`

Occurrences: 1

Context: ...on_ids)         return embeddings   # Copied from transformers.models.clip.modeling_clip.CLIPTextEmbeddings with CLIP->Siglip class SiglipTextEmbeddings(nn.M...

[View in documentation](modeling_siglip.py_docs.md)

### `transformers.models.clip.modeling_clip.CLIPTextModelOutput`

Occurrences: 1

Context: ...f the last hidden states.     """ ) # Copied from transformers.models.clip.modeling_clip.CLIPTextModelOutput with CLIP->Siglip class SiglipTextModelOutput(Mod...

[View in documentation](modeling_siglip.py_docs.md)

### `transformers.models.clip.modeling_clip.CLIPVisionModelOutput`

Occurrences: 1

Context: ...f the last hidden states.     """ ) # Copied from transformers.models.clip.modeling_clip.CLIPVisionModelOutput with CLIP->Siglip class SiglipVisionModelOutput(M...

[View in documentation](modeling_siglip.py_docs.md)

### `trunc_normal_`

Occurrences: 1

Context: ... distribution == "truncated_normal":         init.trunc_normal_(tensor, std=math.sqrt(variance) / 0.8796256610342...

[View in documentation](modeling_siglip.py_docs.md)

### `truncated_normal`

Occurrences: 2

Context: ...  variance = 1.0 / denom      if distribution == "truncated_normal":         init.trunc_normal_(tensor, std=math.sqr...

[View in documentation](modeling_siglip.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Any, Optional, Union  import numpy as np i...

[View in documentation](modeling_siglip.py_docs.md)

### `use_head`

Occurrences: 3

Context: ...mbed_dim, eps=config.layer_norm_eps)         self.use_head = True if not hasattr(config, "vision_use_head") ...

[View in documentation](modeling_siglip.py_docs.md)

### `uses_flash_attention`

Occurrences: 3

Context: ...IP model.         # expand attention_mask         uses_flash_attention = "flash" in self.config._attn_implementation    ...

[View in documentation](modeling_siglip.py_docs.md)

### `v_proj`

Occurrences: 4

Context: ...near(self.embed_dim, self.embed_dim)         self.v_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_siglip.py_docs.md)

### `variance_scaling_`

Occurrences: 3

Context: ...onfig, SiglipTextConfig, SiglipVisionConfig   def variance_scaling_(tensor, mode="fan_in", distribution="normal"):   ...

[View in documentation](modeling_siglip.py_docs.md)

### `vision_config`

Occurrences: 10

Context: ...            width = (                 self.config.vision_config.hidden_size                 if isinstance(self.co...

[View in documentation](modeling_siglip.py_docs.md)

### `vision_model`

Occurrences: 15

Context: ...):         super().__init__(config)          self.vision_model = SiglipVisionTransformer(config)          # Init...

[View in documentation](modeling_siglip.py_docs.md)

### `vision_model_output`

Occurrences: 4

Context: ...       The output of the [`SiglipTextModel`].     vision_model_output (`BaseModelOutputWithPooling`):         The outpu...

[View in documentation](modeling_siglip.py_docs.md)

### `vision_outputs`

Occurrences: 5

Context: ...t_image_features(**inputs)         ```"""         vision_outputs: BaseModelOutputWithPooling = self.vision_model( ...

[View in documentation](modeling_siglip.py_docs.md)

### `vision_transformer`

Occurrences: 2

Context: ...ino/blob/de9ee3df6cf39fac952ab558447af1fa1365362a/vision_transformer.py#L174-L194, and         - https://github.com/fa...

[View in documentation](modeling_siglip.py_docs.md)

### `vision_use_head`

Occurrences: 2

Context: ...     self.use_head = True if not hasattr(config, "vision_use_head") else config.vision_use_head         if self.use...

[View in documentation](modeling_siglip.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...       self.token_embedding = nn.Embedding(config.vocab_size, embed_dim)         self.position_embedding = nn....

[View in documentation](modeling_siglip.py_docs.md)

### `with_projection`

Occurrences: 2

Context: ...ptional* returned when model is initialized with `with_projection=True`):         The image embeddings obtained by ...

[View in documentation](modeling_siglip.py_docs.md)

### `xavier_uniform_`

Occurrences: 8

Context: ...stance(module, SiglipAttention):             init.xavier_uniform_(module.q_proj.weight)             init.xavier_uni...

[View in documentation](modeling_siglip.py_docs.md)

