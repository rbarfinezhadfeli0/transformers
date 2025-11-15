# Keywords: modeling_siglip2.py

**File**: `src/transformers/models/siglip2/modeling_siglip2.py`
**Keywords extracted**: 226

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_attn_mask_utils import _prepare_...

[View in documentation](modeling_siglip2.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...ageClassifierOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_siglip2.py_docs.md)

### `AutoImageProcessor`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoImageProcessor, Siglip2ForImageClassification         >>> import...

[View in documentation](modeling_siglip2.py_docs.md)

### `AutoModel`

Occurrences: 6

Context: ...      >>> from transformers import AutoTokenizer, AutoModel         >>> import torch          >>> model = Aut...

[View in documentation](modeling_siglip2.py_docs.md)

### `AutoProcessor`

Occurrences: 6

Context: ...ort requests         >>> from transformers import AutoProcessor, Siglip2VisionModel          >>> model = Siglip2V...

[View in documentation](modeling_siglip2.py_docs.md)

### `AutoTokenizer`

Occurrences: 4

Context: ...   ```python         >>> from transformers import AutoTokenizer, Siglip2TextModel          >>> model = Siglip2Tex...

[View in documentation](modeling_siglip2.py_docs.md)

### `BaseModelOutput`

Occurrences: 5

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling, ImageClassifierOutpu...

[View in documentation](modeling_siglip2.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 16

Context: ... from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling, ImageClassifierOutput from ...modeling_utils imp...

[View in documentation](modeling_siglip2.py_docs.md)

### `Callable`

Occurrences: 2

Context: ... License. import math from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_siglip2.py_docs.md)

### `FloatTensor`

Occurrences: 32

Context: ...t(ModelOutput):     r"""     image_embeds (`torch.FloatTensor` of shape `(batch_size, output_dim)` *optional* r...

[View in documentation](modeling_siglip2.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ..._4d_attention_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_siglip2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modeling_siglip2.py_docs.md)

### `Image`

Occurrences: 6

Context: ...s:          ```python         >>> from PIL import Image         >>> import requests         >>> from tran...

[View in documentation](modeling_siglip2.py_docs.md)

### `ImageClassifierOutput`

Occurrences: 3

Context: ...port BaseModelOutput, BaseModelOutputWithPooling, ImageClassifierOutput from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_siglip2.py_docs.md)

### `ImageNet`

Occurrences: 1

Context: ...l hidden states of     the patch tokens) e.g. for ImageNet.     """ ) class Siglip2ForImageClassification(Si...

[View in documentation](modeling_siglip2.py_docs.md)

### `LayerNorm`

Occurrences: 6

Context: ... config.hidden_size         self.layer_norm1 = nn.LayerNorm(self.embed_dim, eps=config.layer_norm_eps)       ...

[View in documentation](modeling_siglip2.py_docs.md)

### `LongTensor`

Occurrences: 18

Context: ...ings: torch.Tensor,         spatial_shapes: torch.LongTensor,         max_length: int,     ) -> torch.Tensor: ...

[View in documentation](modeling_siglip2.py_docs.md)

### `ModelOutput`

Occurrences: 4

Context: ...ocessing_utils import Unpack from ...utils import ModelOutput, TransformersKwargs, auto_docstring, can_return_t...

[View in documentation](modeling_siglip2.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...    self.config = config         self.layers = nn.ModuleList([Siglip2EncoderLayer(config) for _ in range(confi...

[View in documentation](modeling_siglip2.py_docs.md)

### `MultiheadAttention`

Occurrences: 1

Context: ...g.hidden_size))         self.attention = torch.nn.MultiheadAttention(config.hidden_size, config.num_attention_heads, b...

[View in documentation](modeling_siglip2.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_siglip2.py_docs.md)

### `Siglip2`

Occurrences: 5

Context: ..._ids, position_ids=position_ids)          # note: Siglip2's text model does not use a causal mask, unlike t...

[View in documentation](modeling_siglip2.py_docs.md)

### `Siglip2Attention`

Occurrences: 5

Context: ...s()      return attn_output, attn_weights   class Siglip2Attention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_siglip2.py_docs.md)

### `Siglip2Config`

Occurrences: 8

Context: ...k_model_inputs from .configuration_siglip2 import Siglip2Config, Siglip2TextConfig, Siglip2VisionConfig   @datacl...

[View in documentation](modeling_siglip2.py_docs.md)

### `Siglip2Encoder`

Occurrences: 3

Context: ...as)             init.ones_(module.weight)   class Siglip2Encoder(nn.Module):     """     Transformer encoder consi...

[View in documentation](modeling_siglip2.py_docs.md)

### `Siglip2EncoderLayer`

Occurrences: 6

Context: ...dden_states)         return hidden_states   class Siglip2EncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_siglip2.py_docs.md)

### `Siglip2ForImageClassification`

Occurrences: 5

Context: ...odule.logit_bias)         elif isinstance(module, Siglip2ForImageClassification):             init.normal_(                 modul...

[View in documentation](modeling_siglip2.py_docs.md)

### `Siglip2MLP`

Occurrences: 4

Context: ...         return attn_output, attn_weights   class Siglip2MLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_siglip2.py_docs.md)

### `Siglip2Model`

Occurrences: 5

Context: ...ion.in_proj_bias)         elif isinstance(module, Siglip2Model):             init.zeros_(module.logit_scale)    ...

[View in documentation](modeling_siglip2.py_docs.md)

### `Siglip2MultiheadAttentionPoolingHead`

Occurrences: 4

Context: ...eddings",         "Siglip2EncoderLayer",         "Siglip2MultiheadAttentionPoolingHead",     ]     _supports_flash_attn = True     _supp...

[View in documentation](modeling_siglip2.py_docs.md)

### `Siglip2Output`

Occurrences: 3

Context: ..., ...]] = None   @dataclass @auto_docstring class Siglip2Output(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_siglip2.py_docs.md)

### `Siglip2PreTrainedModel`

Occurrences: 7

Context: ...", distribution="normal")   @auto_docstring class Siglip2PreTrainedModel(PreTrainedModel):     config: Siglip2Config     b...

[View in documentation](modeling_siglip2.py_docs.md)

### `Siglip2TextEmbeddings`

Occurrences: 3

Context: ...inting = True      _no_split_modules = [         "Siglip2TextEmbeddings",         "Siglip2VisionEmbeddings",         "Sig...

[View in documentation](modeling_siglip2.py_docs.md)

### `Siglip2TextModel`

Occurrences: 8

Context: ...ng the projection layer to the pooled output of [`Siglip2TextModel`].     image_embeds (`torch.FloatTensor` of shape...

[View in documentation](modeling_siglip2.py_docs.md)

### `Siglip2TextOutput`

Occurrences: 1

Context: ...ooling of the last hidden states.     """ ) class Siglip2TextOutput(ModelOutput):     r"""     text_embeds (`torch.Fl...

[View in documentation](modeling_siglip2.py_docs.md)

### `Siglip2TextTransformer`

Occurrences: 2

Context: ...ion_embeddings          return embeddings   class Siglip2TextTransformer(nn.Module):     def __init__(self, config: Siglip...

[View in documentation](modeling_siglip2.py_docs.md)

### `Siglip2VisionEmbeddings`

Occurrences: 4

Context: ...           for k in self.keys()         )   class Siglip2VisionEmbeddings(nn.Module):     def __init__(self, config: Siglip...

[View in documentation](modeling_siglip2.py_docs.md)

### `Siglip2VisionModel`

Occurrences: 9

Context: ...ng the projection layer to the pooled output of [`Siglip2VisionModel`].     text_model_output (`BaseModelOutputWithPoo...

[View in documentation](modeling_siglip2.py_docs.md)

### `Siglip2VisionOutput`

Occurrences: 1

Context: ...ooling of the last hidden states.     """ ) class Siglip2VisionOutput(ModelOutput):     r"""     image_embeds (`torch.F...

[View in documentation](modeling_siglip2.py_docs.md)

### `Siglip2VisionTransformer`

Occurrences: 2

Context: ...elOutput(last_hidden_state=hidden_states)   class Siglip2VisionTransformer(Siglip2PreTrainedModel):     _can_record_outputs ...

[View in documentation](modeling_siglip2.py_docs.md)

### `TransformersKwargs`

Occurrences: 5

Context: ...s import Unpack from ...utils import ModelOutput, TransformersKwargs, auto_docstring, can_return_tuple, filter_out_non...

[View in documentation](modeling_siglip2.py_docs.md)

### `TypeError`

Occurrences: 2

Context: ...ext_config, Siglip2TextConfig):             raise TypeError(                 "config.text_config is expected ...

[View in documentation](modeling_siglip2.py_docs.md)

### `Unpack`

Occurrences: 5

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import ModelOutput, TransformersKwa...

[View in documentation](modeling_siglip2.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...lf.num_heads != self.embed_dim:             raise ValueError(                 f"embed_dim must be divisible by...

[View in documentation](modeling_siglip2.py_docs.md)

### `__init__`

Occurrences: 26

Context: ...class Siglip2VisionEmbeddings(nn.Module):     def __init__(self, config: Siglip2VisionConfig):         super...

[View in documentation](modeling_siglip2.py_docs.md)

### `_calculate_fan_in_and_fan_out`

Occurrences: 2

Context: ...orch.nn.functional as F from torch.nn.init import _calculate_fan_in_and_fan_out  from ... import initialization as init from ...a...

[View in documentation](modeling_siglip2.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...ip2Attention,     }      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_siglip2.py_docs.md)

### `_prepare_4d_attention_mask`

Occurrences: 4

Context: ...rt ACT2FN from ...modeling_attn_mask_utils import _prepare_4d_attention_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_siglip2.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...nit__()         self.config = config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn...

[View in documentation](modeling_siglip2.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...                 mode="bilinear",                 align_corners=False,                 antialias=True,           ...

[View in documentation](modeling_siglip2.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...self.head_dim**-0.5         self.dropout = config.attention_dropout         self.is_causal = False          self.k_pr...

[View in documentation](modeling_siglip2.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...um_heads, self.head_dim).transpose(1, 2)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_siglip2.py_docs.md)

### `attention_mask`

Occurrences: 46

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_siglip2.py_docs.md)

### `attn_mask`

Occurrences: 1

Context: ...self.attention(probe, hidden_state, hidden_state, attn_mask=attention_mask)[0]          residual = hidden_sta...

[View in documentation](modeling_siglip2.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_siglip2.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...t,     dropout: float = 0.0,     **kwargs, ):     attn_weights = torch.matmul(query, key.transpose(-1, -2)) * sc...

[View in documentation](modeling_siglip2.py_docs.md)

### `auto_docstring`

Occurrences: 19

Context: ... ...utils import ModelOutput, TransformersKwargs, auto_docstring, can_return_tuple, filter_out_non_signature_kwarg...

[View in documentation](modeling_siglip2.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...l(PreTrainedModel):     config: Siglip2Config     base_model_prefix = "siglip2"     input_modalities = ["image", "tex...

[View in documentation](modeling_siglip2.py_docs.md)

### `batch_first`

Occurrences: 1

Context: ...n(config.hidden_size, config.num_attention_heads, batch_first=True)         self.layernorm = nn.LayerNorm(confi...

[View in documentation](modeling_siglip2.py_docs.md)

### `batch_size`

Occurrences: 34

Context: ...     image_embeds (`torch.FloatTensor` of shape `(batch_size, output_dim)` *optional* returned when model is i...

[View in documentation](modeling_siglip2.py_docs.md)

### `big_vision`

Occurrences: 2

Context: ...# Adapted from https://github.com/google-research/big_vision/blob/01edb81a4716f93a48be43b3a4af14e29cdb3a7f/big...

[View in documentation](modeling_siglip2.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ... ModelOutput, TransformersKwargs, auto_docstring, can_return_tuple, filter_out_non_signature_kwargs from ...utils.ge...

[View in documentation](modeling_siglip2.py_docs.md)

### `check_model_inputs`

Occurrences: 6

Context: ...non_signature_kwargs from ...utils.generic import check_model_inputs from .configuration_siglip2 import Siglip2Config,...

[View in documentation](modeling_siglip2.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...# limitations under the License. import math from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_siglip2.py_docs.md)

### `custom_intro`

Occurrences: 5

Context: ...ip2VisionConfig   @dataclass @auto_docstring(     custom_intro="""     Base class for vision model's outputs tha...

[View in documentation](modeling_siglip2.py_docs.md)

### `dataclass`

Occurrences: 4

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Any, Optional, Union  import n...

[View in documentation](modeling_siglip2.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from dataclasses import dataclass from typing import Any, Optional...

[View in documentation](modeling_siglip2.py_docs.md)

### `default_flax_embed_init`

Occurrences: 2

Context: ...="fan_in", distribution="truncated_normal")   def default_flax_embed_init(tensor):     variance_scaling_(tensor, mode="fan_...

[View in documentation](modeling_siglip2.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...tional_embeddings         return embeddings   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_siglip2.py_docs.md)

### `embed_dim`

Occurrences: 37

Context: ...nit__()         self.config = config         self.embed_dim = config.hidden_size         self.patch_size = co...

[View in documentation](modeling_siglip2.py_docs.md)

### `encoder_attention_mask`

Occurrences: 3

Context: ...ch_size, 1, tgt_seq_len, src_seq_len]             encoder_attention_mask = _prepare_4d_attention_mask(attention_mask, hidd...

[View in documentation](modeling_siglip2.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ...        hidden_states = inputs_embeds         for encoder_layer in self.layers:             hidden_states = encod...

[View in documentation](modeling_siglip2.py_docs.md)

### `encoder_outputs`

Occurrences: 6

Context: ... encoder_attention_mask = attention_mask          encoder_outputs: BaseModelOutput = self.encoder(             inpu...

[View in documentation](modeling_siglip2.py_docs.md)

### `fan_avg`

Occurrences: 1

Context: ...n_out":         denom = fan_out     elif mode == "fan_avg":         denom = (fan_in + fan_out) / 2      var...

[View in documentation](modeling_siglip2.py_docs.md)

### `fan_in`

Occurrences: 7

Context: ...dden_states   def variance_scaling_(tensor, mode="fan_in", distribution="normal"):     fan_in, fan_out = _...

[View in documentation](modeling_siglip2.py_docs.md)

### `fan_out`

Occurrences: 4

Context: ...ode="fan_in", distribution="normal"):     fan_in, fan_out = _calculate_fan_in_and_fan_out(tensor)     if mo...

[View in documentation](modeling_siglip2.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 3

Context: ...sformersKwargs, auto_docstring, can_return_tuple, filter_out_non_signature_kwargs from ...utils.generic import check_model_inputs f...

[View in documentation](modeling_siglip2.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...elf.encoder = Siglip2Encoder(config)         self.final_layer_norm = nn.LayerNorm(embed_dim, eps=config.layer_norm_e...

[View in documentation](modeling_siglip2.py_docs.md)

### `forward`

Occurrences: 13

Context: ...   return resulted_positional_embeddings      def forward(self, pixel_values: torch.FloatTensor, spatial_sh...

[View in documentation](modeling_siglip2.py_docs.md)

### `from`

Occurrences: 31

Context: ...#           This file was automatically generated from src/transformers/models/siglip2/modular_siglip2.p...

[View in documentation](modeling_siglip2.py_docs.md)

### `from_pretrained`

Occurrences: 12

Context: ...p2TextModel          >>> model = Siglip2TextModel.from_pretrained("google/siglip2-base-patch16-224")         >>> to...

[View in documentation](modeling_siglip2.py_docs.md)

### `get_image_features`

Occurrences: 2

Context: ...on_signature_kwargs()     @auto_docstring     def get_image_features(         self,         pixel_values: Optional[tor...

[View in documentation](modeling_siglip2.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...inal processing         self.post_init()      def get_input_embeddings(self) -> nn.Module:         return self.text_mode...

[View in documentation](modeling_siglip2.py_docs.md)

### `get_text_features`

Occurrences: 2

Context: ...on_signature_kwargs()     @auto_docstring     def get_text_features(         self,         input_ids: torch.Tensor,  ...

[View in documentation](modeling_siglip2.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      # Ignore copy     @auto_docstring   ...

[View in documentation](modeling_siglip2.py_docs.md)

### `head_dim`

Occurrences: 6

Context: ...m_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.num_heads         if sel...

[View in documentation](modeling_siglip2.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn.Linear(config.hidden_size,...

[View in documentation](modeling_siglip2.py_docs.md)

### `hidden_size`

Occurrences: 15

Context: ...f.config = config         self.embed_dim = config.hidden_size         self.patch_size = config.patch_size      ...

[View in documentation](modeling_siglip2.py_docs.md)

### `hidden_state`

Occurrences: 13

Context: ...config.num_attention_heads      def forward(self, hidden_state: torch.Tensor, attention_mask: Optional[torch.Ten...

[View in documentation](modeling_siglip2.py_docs.md)

### `hidden_states`

Occurrences: 48

Context: ...den_state: Optional[torch.FloatTensor] = None     hidden_states: Optional[tuple[torch.FloatTensor, ...]] = None  ...

[View in documentation](modeling_siglip2.py_docs.md)

### `https`

Occurrences: 1

Context: ...       if return_loss:             # Adapted from https://github.com/google-research/big_vision/blob/01ed...

[View in documentation](modeling_siglip2.py_docs.md)

### `image_batch_size`

Occurrences: 2

Context: ... logits_per_image (`torch.FloatTensor` of shape `(image_batch_size, text_batch_size)`):         The scaled dot produ...

[View in documentation](modeling_siglip2.py_docs.md)

### `image_embeds`

Occurrences: 13

Context: ...ss Siglip2VisionOutput(ModelOutput):     r"""     image_embeds (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_siglip2.py_docs.md)

### `image_features`

Occurrences: 2

Context: ...f the input images.          Returns:             image_features (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_siglip2.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...l be random if seed is not set above.         >>> image_processor = AutoImageProcessor.from_pretrained("google/sigl...

[View in documentation](modeling_siglip2.py_docs.md)

### `image_size`

Occurrences: 8

Context: ...ntion_mask (`torch.Tensor` of shape `(batch_size, image_size, image_size)`, *optional*):             Mask to a...

[View in documentation](modeling_siglip2.py_docs.md)

### `image_text`

Occurrences: 1

Context: ...48be43b3a4af14e29cdb3a7f/big_vision/trainers/proj/image_text/siglip2.py#L287             eye = torch.eye(logit...

[View in documentation](modeling_siglip2.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...rocessor, AutoModel         >>> from transformers.image_utils import load_image          >>> url = "http://imag...

[View in documentation](modeling_siglip2.py_docs.md)

### `in_features`

Occurrences: 1

Context: ...    self.patch_embedding = nn.Linear(             in_features=config.num_channels * self.patch_size * self.patc...

[View in documentation](modeling_siglip2.py_docs.md)

### `in_proj_bias`

Occurrences: 1

Context: ..._weight)             init.zeros_(module.attention.in_proj_bias)         elif isinstance(module, Siglip2Model):  ...

[View in documentation](modeling_siglip2.py_docs.md)

### `in_proj_weight`

Occurrences: 1

Context: ...            init.xavier_uniform_(module.attention.in_proj_weight)             init.zeros_(module.attention.in_proj...

[View in documentation](modeling_siglip2.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...rt _calculate_fan_in_and_fan_out  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_siglip2.py_docs.md)

### `initializer_factor`

Occurrences: 1

Context: ...fig.vision_config.hidden_size**-0.5 * self.config.initializer_factor,             )         elif isinstance(module, (n...

[View in documentation](modeling_siglip2.py_docs.md)

### `input_ids`

Occurrences: 21

Context: ...        )      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modeling_siglip2.py_docs.md)

### `input_modalities`

Occurrences: 4

Context: ...glip2Config     base_model_prefix = "siglip2"     input_modalities = ["image", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_siglip2.py_docs.md)

### `input_shape`

Occurrences: 2

Context: ...ueError("You have to specify input_ids")          input_shape = input_ids.size()         input_ids = input_ids....

[View in documentation](modeling_siglip2.py_docs.md)

### `inputs_embeds`

Occurrences: 9

Context: ..._docstring     def forward(         self,         inputs_embeds,         attention_mask: Optional[torch.Tensor] =...

[View in documentation](modeling_siglip2.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...  self.fc1 = nn.Linear(config.hidden_size, config.intermediate_size)         self.fc2 = nn.Linear(config.intermediate...

[View in documentation](modeling_siglip2.py_docs.md)

### `is_causal`

Occurrences: 3

Context: ...f.dropout = config.attention_dropout         self.is_causal = False          self.k_proj = nn.Linear(self.emb...

[View in documentation](modeling_siglip2.py_docs.md)

### `k_proj`

Occurrences: 4

Context: ...pout         self.is_causal = False          self.k_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_siglip2.py_docs.md)

### `last_hidden_state`

Occurrences: 22

Context: ...ge_embeds: Optional[torch.FloatTensor] = None     last_hidden_state: Optional[torch.FloatTensor] = None     hidden_st...

[View in documentation](modeling_siglip2.py_docs.md)

### `layer_norm_eps`

Occurrences: 5

Context: ...r_norm1 = nn.LayerNorm(self.embed_dim, eps=config.layer_norm_eps)         self.self_attn = Siglip2Attention(config...

[View in documentation](modeling_siglip2.py_docs.md)

### `lecun_normal_`

Occurrences: 2

Context: ...ror(f"invalid distribution {distribution}")   def lecun_normal_(tensor):     variance_scaling_(tensor, mode="fan_...

[View in documentation](modeling_siglip2.py_docs.md)

### `load_image`

Occurrences: 2

Context: ...         >>> from transformers.image_utils import load_image          >>> url = "http://images.cocodataset.org...

[View in documentation](modeling_siglip2.py_docs.md)

### `logit_bias`

Occurrences: 5

Context: ...odule.logit_scale)             init.zeros_(module.logit_bias)         elif isinstance(module, Siglip2ForImageC...

[View in documentation](modeling_siglip2.py_docs.md)

### `logit_scale`

Occurrences: 5

Context: ...le, Siglip2Model):             init.zeros_(module.logit_scale)             init.zeros_(module.logit_bias)      ...

[View in documentation](modeling_siglip2.py_docs.md)

### `logits_per_image`

Occurrences: 8

Context: ...  Contrastive loss for image-text similarity.     logits_per_image (`torch.FloatTensor` of shape `(image_batch_size,...

[View in documentation](modeling_siglip2.py_docs.md)

### `logits_per_text`

Occurrences: 12

Context: ...nts the image-text         similarity scores.     logits_per_text (`torch.FloatTensor` of shape `(text_batch_size, ...

[View in documentation](modeling_siglip2.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(labels, logits, self.config)          return Imag...

[View in documentation](modeling_siglip2.py_docs.md)

### `main_input_name`

Occurrences: 2

Context: ...rainedModel):     config: Siglip2VisionConfig     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_siglip2.py_docs.md)

### `manual_seed`

Occurrences: 1

Context: ...ge         >>> import requests          >>> torch.manual_seed(3)  # doctest: +IGNORE_RESULT         >>> url = "...

[View in documentation](modeling_siglip2.py_docs.md)

### `math`

Occurrences: 4

Context: ...sions and # limitations under the License. import math from collections.abc import Callable from datacla...

[View in documentation](modeling_siglip2.py_docs.md)

### `max_length`

Occurrences: 11

Context: ...        spatial_shapes: torch.LongTensor,         max_length: int,     ) -> torch.Tensor:         """         ...

[View in documentation](modeling_siglip2.py_docs.md)

### `max_num_patches`

Occurrences: 1

Context: ...               Pixel values of shape (batch_size, max_num_patches, num_channels * patch_size * patch_size)         ...

[View in documentation](modeling_siglip2.py_docs.md)

### `max_position_embedding`

Occurrences: 3

Context: ... is not None else inputs_embeds.shape[-2]         max_position_embedding = self.position_embedding.weight.shape[0]        ...

[View in documentation](modeling_siglip2.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...    self.position_embedding = nn.Embedding(config.max_position_embeddings, embed_dim)          # position_ids (1, len posit...

[View in documentation](modeling_siglip2.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_attn_mask_utils import _prepare_4d_attention_mask from ...modelin...

[View in documentation](modeling_siglip2.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...k_utils import _prepare_4d_attention_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_siglip2.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPoolin...

[View in documentation](modeling_siglip2.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...lOutputWithPooling, ImageClassifierOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_siglip2.py_docs.md)

### `no_grad`

Occurrences: 4

Context: ..."attentions": Siglip2Attention,     }      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_siglip2.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ...onfig.hidden_size         self.num_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.nu...

[View in documentation](modeling_siglip2.py_docs.md)

### `num_channels`

Occurrences: 2

Context: ...dding = nn.Linear(             in_features=config.num_channels * self.patch_size * self.patch_size,             ...

[View in documentation](modeling_siglip2.py_docs.md)

### `num_heads`

Occurrences: 11

Context: ... self.embed_dim = config.hidden_size         self.num_heads = config.num_attention_heads         self.head_di...

[View in documentation](modeling_siglip2.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ..."""     Transformer encoder consisting of `config.num_hidden_layers` self attention layers. Each layer is a     [`Sig...

[View in documentation](modeling_siglip2.py_docs.md)

### `num_labels`

Occurrences: 7

Context: ...e:         super().__init__(config)          self.num_labels = config.num_labels          # Create the vision ...

[View in documentation](modeling_siglip2.py_docs.md)

### `num_patches`

Occurrences: 4

Context: ..._features=self.embed_dim,         )          self.num_patches = config.num_patches         self.position_embedd...

[View in documentation](modeling_siglip2.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...s from typing import Any, Optional, Union  import numpy as np import torch import torch.nn as nn import t...

[View in documentation](modeling_siglip2.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...ts_per_text.device)             m1_diag1 = -torch.ones_like(logits_per_text) + 2 * eye             loglik = t...

[View in documentation](modeling_siglip2.py_docs.md)

### `out_features`

Occurrences: 1

Context: ... * self.patch_size * self.patch_size,             out_features=self.embed_dim,         )          self.num_patch...

[View in documentation](modeling_siglip2.py_docs.md)

### `out_proj`

Occurrences: 4

Context: ...near(self.embed_dim, self.embed_dim)         self.out_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_siglip2.py_docs.md)

### `output_attentions`

Occurrences: 26

Context: ...        spatial_shapes: torch.LongTensor,         output_attentions: Optional[bool] = None,         output_hidden_sta...

[View in documentation](modeling_siglip2.py_docs.md)

### `output_dim`

Occurrences: 6

Context: ...mbeds (`torch.FloatTensor` of shape `(batch_size, output_dim)` *optional* returned when model is initialized w...

[View in documentation](modeling_siglip2.py_docs.md)

### `output_hidden_states`

Occurrences: 26

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,     ) -> BaseModelOutputW...

[View in documentation](modeling_siglip2.py_docs.md)

### `patch_embedding`

Occurrences: 4

Context: ...self.patch_size = config.patch_size          self.patch_embedding = nn.Linear(             in_features=config.num_c...

[View in documentation](modeling_siglip2.py_docs.md)

### `patch_embeds`

Occurrences: 2

Context: ...dtype = self.patch_embedding.weight.dtype         patch_embeds = self.patch_embedding(pixel_values.to(dtype=targ...

[View in documentation](modeling_siglip2.py_docs.md)

### `patch_size`

Occurrences: 6

Context: ... self.embed_dim = config.hidden_size         self.patch_size = config.patch_size          self.patch_embedding...

[View in documentation](modeling_siglip2.py_docs.md)

### `pixel_attention_mask`

Occurrences: 14

Context: ...         pixel_values: torch.FloatTensor,         pixel_attention_mask: torch.Tensor,         spatial_shapes: torch.Long...

[View in documentation](modeling_siglip2.py_docs.md)

### `pixel_values`

Occurrences: 19

Context: ...lted_positional_embeddings      def forward(self, pixel_values: torch.FloatTensor, spatial_shapes: torch.LongTen...

[View in documentation](modeling_siglip2.py_docs.md)

### `pool_mask`

Occurrences: 3

Context: ... if pixel_attention_mask is not None:             pool_mask = pixel_attention_mask[..., None].to(sequence_out...

[View in documentation](modeling_siglip2.py_docs.md)

### `pooled_output`

Occurrences: 10

Context: ...ken's hidden state, which may be padding.         pooled_output = last_hidden_state[:, -1, :]         pooled_outp...

[View in documentation](modeling_siglip2.py_docs.md)

### `pooler_output`

Occurrences: 12

Context: ... obtained by applying the projection layer to the pooler_output.     """      image_embeds: Optional[torch.FloatT...

[View in documentation](modeling_siglip2.py_docs.md)

### `position_embedding`

Occurrences: 6

Context: ...ng_size = int(self.num_patches**0.5)         self.position_embedding = nn.Embedding(self.num_patches, self.embed_dim) ...

[View in documentation](modeling_siglip2.py_docs.md)

### `position_embedding_size`

Occurrences: 3

Context: ...elf.num_patches = config.num_patches         self.position_embedding_size = int(self.num_patches**0.5)         self.positio...

[View in documentation](modeling_siglip2.py_docs.md)

### `position_embeddings`

Occurrences: 2

Context: ...embeds = self.token_embedding(input_ids)          position_embeddings = self.position_embedding(position_ids)         e...

[View in documentation](modeling_siglip2.py_docs.md)

### `position_ids`

Occurrences: 19

Context: ...ig.max_position_embeddings, embed_dim)          # position_ids (1, len position emb) is contiguous in memory and...

[View in documentation](modeling_siglip2.py_docs.md)

### `positional_embeddings`

Occurrences: 13

Context: ...hod     def resize_positional_embeddings(         positional_embeddings: torch.Tensor,         spatial_shapes: torch.Long...

[View in documentation](modeling_siglip2.py_docs.md)

### `post_init`

Occurrences: 4

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self) -> nn.Modul...

[View in documentation](modeling_siglip2.py_docs.md)

### `post_layernorm`

Occurrences: 2

Context: ...elf.encoder = Siglip2Encoder(config)         self.post_layernorm = nn.LayerNorm(embed_dim, eps=config.layer_norm_e...

[View in documentation](modeling_siglip2.py_docs.md)

### `predicted_class_idx`

Occurrences: 2

Context: ...model predicts one of the two classes         >>> predicted_class_idx = logits.argmax(-1).item()         >>> print("Pre...

[View in documentation](modeling_siglip2.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import ModelOutput, T...

[View in documentation](modeling_siglip2.py_docs.md)

### `projection_size`

Occurrences: 1

Context: ...          self.head = nn.Linear(embed_dim, config.projection_size)      @can_return_tuple     @auto_docstring     d...

[View in documentation](modeling_siglip2.py_docs.md)

### `q_proj`

Occurrences: 4

Context: ...near(self.embed_dim, self.embed_dim)         self.q_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_siglip2.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ... memory and exported when serialized         self.register_buffer(             "position_ids", torch.arange(config....

[View in documentation](modeling_siglip2.py_docs.md)

### `requests`

Occurrences: 6

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import AutoProcesso...

[View in documentation](modeling_siglip2.py_docs.md)

### `resize_positional_embeddings`

Occurrences: 2

Context: ...tches, self.embed_dim)      @staticmethod     def resize_positional_embeddings(         positional_embeddings: torch.Tensor,    ...

[View in documentation](modeling_siglip2.py_docs.md)

### `resized_embeddings`

Occurrences: 7

Context: ...    height, width = spatial_shapes[i]             resized_embeddings = F.interpolate(                 positional_embed...

[View in documentation](modeling_siglip2.py_docs.md)

### `resized_positional_embeddings`

Occurrences: 2

Context: ...elf.position_embedding_size, -1         )         resized_positional_embeddings = self.resize_positional_embeddings(             ...

[View in documentation](modeling_siglip2.py_docs.md)

### `resulted_positional_embeddings`

Occurrences: 4

Context: ...urce_dtype = positional_embeddings.dtype          resulted_positional_embeddings = torch.empty(             (batch_size, max_lengt...

[View in documentation](modeling_siglip2.py_docs.md)

### `return_loss`

Occurrences: 4

Context: ...nsor` of shape `(1,)`, *optional*, returned when `return_loss` is `True`):         Contrastive loss for image-t...

[View in documentation](modeling_siglip2.py_docs.md)

### `return_tensors`

Occurrences: 6

Context: ... cat", "a photo of a dog"], padding="max_length", return_tensors="pt")          >>> outputs = model(**inputs)     ...

[View in documentation](modeling_siglip2.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...mbed_dim, eps=config.layer_norm_eps)         self.self_attn = Siglip2Attention(config)         self.layer_nor...

[View in documentation](modeling_siglip2.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ...= "flash_attention_2":             # [batch_size, seq_len] -> [batch_size, 1, tgt_seq_len, src_seq_len]    ...

[View in documentation](modeling_siglip2.py_docs.md)

### `seq_length`

Occurrences: 9

Context: ...e: Batch x Time x Channel"""          batch_size, seq_length, embed_dim = hidden_states.shape          queries...

[View in documentation](modeling_siglip2.py_docs.md)

### `sequence_output`

Occurrences: 7

Context: ...n_states=output_hidden_states,         )          sequence_output = outputs.last_hidden_state          # average po...

[View in documentation](modeling_siglip2.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...lf.text_model.embeddings.token_embedding      def set_input_embeddings(self, value):         self.text_model.embeddings....

[View in documentation](modeling_siglip2.py_docs.md)

### `source_dtype`

Occurrences: 3

Context: ...bed_dim = positional_embeddings.shape[-1]         source_dtype = positional_embeddings.dtype          resulted_p...

[View in documentation](modeling_siglip2.py_docs.md)

### `source_len`

Occurrences: 2

Context: ...tention_mask is not None:             target_len, source_len = probe.shape[1], hidden_state.shape[1]          ...

[View in documentation](modeling_siglip2.py_docs.md)

### `spatial_shapes`

Occurrences: 26

Context: ...     positional_embeddings: torch.Tensor,         spatial_shapes: torch.LongTensor,         max_length: int,     )...

[View in documentation](modeling_siglip2.py_docs.md)

### `src_seq_len`

Occurrences: 2

Context: ...ch_size, seq_len] -> [batch_size, 1, tgt_seq_len, src_seq_len]             encoder_attention_mask = _prepare_4d...

[View in documentation](modeling_siglip2.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...ip2"     input_modalities = ["image", "text"]     supports_gradient_checkpointing = True      _no_split_modules = [         "Siglip...

[View in documentation](modeling_siglip2.py_docs.md)

### `target_dtype`

Occurrences: 2

Context: ...ddings to already patchified pixel values         target_dtype = self.patch_embedding.weight.dtype         patch...

[View in documentation](modeling_siglip2.py_docs.md)

### `target_height`

Occurrences: 3

Context: ...            # (1, dim, height, width) -> (1, dim, target_height, target_width)             height, width = spatia...

[View in documentation](modeling_siglip2.py_docs.md)

### `target_len`

Occurrences: 4

Context: ...       if attention_mask is not None:             target_len, source_len = probe.shape[1], hidden_state.shape[...

[View in documentation](modeling_siglip2.py_docs.md)

### `target_width`

Occurrences: 3

Context: ...1, dim, height, width) -> (1, dim, target_height, target_width)             height, width = spatial_shapes[i]   ...

[View in documentation](modeling_siglip2.py_docs.md)

### `text_batch_size`

Occurrences: 2

Context: ...(`torch.FloatTensor` of shape `(image_batch_size, text_batch_size)`):         The scaled dot product scores between...

[View in documentation](modeling_siglip2.py_docs.md)

### `text_config`

Occurrences: 6

Context: ..._init__(config)          if not isinstance(config.text_config, Siglip2TextConfig):             raise TypeError(...

[View in documentation](modeling_siglip2.py_docs.md)

### `text_embeds`

Occurrences: 16

Context: ...lass Siglip2TextOutput(ModelOutput):     r"""     text_embeds (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_siglip2.py_docs.md)

### `text_features`

Occurrences: 2

Context: ...Tensor:         r"""         Returns:             text_features (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_siglip2.py_docs.md)

### `text_model`

Occurrences: 10

Context: ...g):         super().__init__(config)         self.text_model = Siglip2TextTransformer(config)         # Initia...

[View in documentation](modeling_siglip2.py_docs.md)

### `text_model_output`

Occurrences: 4

Context: ... the pooled output of [`Siglip2VisionModel`].     text_model_output (`BaseModelOutputWithPooling`):         The outpu...

[View in documentation](modeling_siglip2.py_docs.md)

### `text_outputs`

Occurrences: 5

Context: ...et_text_features(**inputs)         ```"""         text_outputs: BaseModelOutputWithPooling = self.text_model(   ...

[View in documentation](modeling_siglip2.py_docs.md)

### `tgt_seq_len`

Occurrences: 2

Context: ...       # [batch_size, seq_len] -> [batch_size, 1, tgt_seq_len, src_seq_len]             encoder_attention_mask ...

[View in documentation](modeling_siglip2.py_docs.md)

### `tie_last_hidden_states`

Occurrences: 3

Context: ...ntionPoolingHead(config)      @check_model_inputs(tie_last_hidden_states=False)     @auto_docstring     def forward(      ...

[View in documentation](modeling_siglip2.py_docs.md)

### `to_tuple`

Occurrences: 2

Context: ...utput: BaseModelOutputWithPooling = None      def to_tuple(self) -> tuple[Any]:         return tuple(       ...

[View in documentation](modeling_siglip2.py_docs.md)

### `token_embedding`

Occurrences: 4

Context: ...     embed_dim = config.hidden_size          self.token_embedding = nn.Embedding(config.vocab_size, embed_dim)     ...

[View in documentation](modeling_siglip2.py_docs.md)

### `torch`

Occurrences: 125

Context: ...t Any, Optional, Union  import numpy as np import torch import torch.nn as nn import torch.nn.functional ...

[View in documentation](modeling_siglip2.py_docs.md)

### `torch.nn`

Occurrences: 5

Context: ...al, Union  import numpy as np import torch import torch.nn as nn import torch.nn.functional as F from torch....

[View in documentation](modeling_siglip2.py_docs.md)

### `torch.nn.functional`

Occurrences: 2

Context: ...y as np import torch import torch.nn as nn import torch.nn.functional as F from torch.nn.init import _calculate_fan_in_...

[View in documentation](modeling_siglip2.py_docs.md)

### `torch.nn.init`

Occurrences: 1

Context: ...rch.nn as nn import torch.nn.functional as F from torch.nn.init import _calculate_fan_in_and_fan_out  from ... im...

[View in documentation](modeling_siglip2.py_docs.md)

### `transformers`

Occurrences: 8

Context: ...   This file was automatically generated from src/transformers/models/siglip2/modular_siglip2.py. #             ...

[View in documentation](modeling_siglip2.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ... import AutoProcessor, AutoModel         >>> from transformers.image_utils import load_image          >>> url = "http://imag...

[View in documentation](modeling_siglip2.py_docs.md)

### `trunc_normal_`

Occurrences: 1

Context: ... distribution == "truncated_normal":         init.trunc_normal_(tensor, std=math.sqrt(variance) / 0.8796256610342...

[View in documentation](modeling_siglip2.py_docs.md)

### `truncated_normal`

Occurrences: 2

Context: ...  variance = 1.0 / denom      if distribution == "truncated_normal":         init.trunc_normal_(tensor, std=math.sqr...

[View in documentation](modeling_siglip2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Any, Optional, Union  import numpy as np i...

[View in documentation](modeling_siglip2.py_docs.md)

### `use_head`

Occurrences: 3

Context: ...mbed_dim, eps=config.layer_norm_eps)         self.use_head = True if not hasattr(config, "vision_use_head") ...

[View in documentation](modeling_siglip2.py_docs.md)

### `uses_flash_attention`

Occurrences: 3

Context: ...IP model.         # expand attention_mask         uses_flash_attention = "flash" in self.config._attn_implementation    ...

[View in documentation](modeling_siglip2.py_docs.md)

### `v_proj`

Occurrences: 4

Context: ...near(self.embed_dim, self.embed_dim)         self.v_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_siglip2.py_docs.md)

### `variance_scaling_`

Occurrences: 3

Context: ...hidden_states          return hidden_states   def variance_scaling_(tensor, mode="fan_in", distribution="normal"):   ...

[View in documentation](modeling_siglip2.py_docs.md)

### `vision_config`

Occurrences: 10

Context: ...            width = (                 self.config.vision_config.hidden_size                 if isinstance(self.co...

[View in documentation](modeling_siglip2.py_docs.md)

### `vision_model`

Occurrences: 15

Context: ...):         super().__init__(config)          self.vision_model = Siglip2VisionTransformer(config)          # Ini...

[View in documentation](modeling_siglip2.py_docs.md)

### `vision_model_output`

Occurrences: 4

Context: ...      The output of the [`Siglip2TextModel`].     vision_model_output (`BaseModelOutputWithPooling`):         The outpu...

[View in documentation](modeling_siglip2.py_docs.md)

### `vision_outputs`

Occurrences: 5

Context: ...eatures(**inputs)         ```         """         vision_outputs: BaseModelOutputWithPooling = self.vision_model( ...

[View in documentation](modeling_siglip2.py_docs.md)

### `vision_use_head`

Occurrences: 2

Context: ...     self.use_head = True if not hasattr(config, "vision_use_head") else config.vision_use_head         if self.use...

[View in documentation](modeling_siglip2.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...       self.token_embedding = nn.Embedding(config.vocab_size, embed_dim)         self.position_embedding = nn....

[View in documentation](modeling_siglip2.py_docs.md)

### `with_projection`

Occurrences: 2

Context: ...ptional* returned when model is initialized with `with_projection=True`):         The image embeddings obtained by ...

[View in documentation](modeling_siglip2.py_docs.md)

### `xavier_uniform_`

Occurrences: 8

Context: ...tance(module, Siglip2Attention):             init.xavier_uniform_(module.q_proj.weight)             init.xavier_uni...

[View in documentation](modeling_siglip2.py_docs.md)

