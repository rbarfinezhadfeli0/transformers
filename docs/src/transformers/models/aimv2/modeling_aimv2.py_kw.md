# Keywords: modeling_aimv2.py

**File**: `src/transformers/models/aimv2/modeling_aimv2.py`
**Keywords extracted**: 197

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...integrations import use_kernel_forward_fr...

[View in documentation](modeling_aimv2.py_docs.md)

### `AIMv2`

Occurrences: 2

Context: ...g(     custom_intro="""     The Vision model from AIMv2 without any head or projection on top.     """ ) ...

[View in documentation](modeling_aimv2.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...elOutputWithPooling from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_aimv2.py_docs.md)

### `Aimv2Attention`

Occurrences: 4

Context: ...s()      return attn_output, attn_weights   class Aimv2Attention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_aimv2.py_docs.md)

### `Aimv2AttentionPoolingHead`

Occurrences: 4

Context: ...elOutput(last_hidden_state=hidden_states)   class Aimv2AttentionPoolingHead(nn.Module):     def __init__(self, config: Aimv2V...

[View in documentation](modeling_aimv2.py_docs.md)

### `Aimv2Config`

Occurrences: 6

Context: ...eck_model_inputs from .configuration_aimv2 import Aimv2Config, Aimv2TextConfig, Aimv2VisionConfig   @dataclass ...

[View in documentation](modeling_aimv2.py_docs.md)

### `Aimv2Encoder`

Occurrences: 3

Context: ...+ mlp_output         return hidden_states   class Aimv2Encoder(nn.Module):     """     Transformer encoder consi...

[View in documentation](modeling_aimv2.py_docs.md)

### `Aimv2EncoderLayer`

Occurrences: 7

Context: ...         return attn_output, attn_weights   class Aimv2EncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_aimv2.py_docs.md)

### `Aimv2MLP`

Occurrences: 2

Context: ...ght.shape)}, eps={self.variance_epsilon}"   class Aimv2MLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_aimv2.py_docs.md)

### `Aimv2Model`

Occurrences: 8

Context: ...     return normed_tensor   @auto_docstring class Aimv2Model(Aimv2PreTrainedModel):     config: Aimv2Config   ...

[View in documentation](modeling_aimv2.py_docs.md)

### `Aimv2Output`

Occurrences: 3

Context: ...v2VisionConfig   @dataclass @auto_docstring class Aimv2Output(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_aimv2.py_docs.md)

### `Aimv2PreTrainedModel`

Occurrences: 5

Context: ...ut)         return output   @auto_docstring class Aimv2PreTrainedModel(PreTrainedModel):     """     An abstract class t...

[View in documentation](modeling_aimv2.py_docs.md)

### `Aimv2RMSNorm`

Occurrences: 7

Context: ...)   @use_kernel_forward_from_hub("RMSNorm") class Aimv2RMSNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_aimv2.py_docs.md)

### `Aimv2TextEmbeddings`

Occurrences: 4

Context: ... + pos_embed         return hidden_states   class Aimv2TextEmbeddings(nn.Module):     def __init__(self, config: Aimv2T...

[View in documentation](modeling_aimv2.py_docs.md)

### `Aimv2TextModel`

Occurrences: 6

Context: ...ng the projection layer to the pooled output of [`Aimv2TextModel`].     image_embeds (`torch.FloatTensor` of shape...

[View in documentation](modeling_aimv2.py_docs.md)

### `Aimv2VisionEmbeddings`

Occurrences: 4

Context: ...self.up_proj(x))         return down_proj   class Aimv2VisionEmbeddings(nn.Module):     def __init__(self, config: Aimv2V...

[View in documentation](modeling_aimv2.py_docs.md)

### `Aimv2VisionModel`

Occurrences: 7

Context: ...ng the projection layer to the pooled output of [`Aimv2VisionModel`].     text_model_output (`BaseModelOutputWithPoo...

[View in documentation](modeling_aimv2.py_docs.md)

### `AutoProcessor`

Occurrences: 6

Context: ...ort requests         >>> from transformers import AutoProcessor, Siglip2VisionModel          >>> model = Aimv2Vis...

[View in documentation](modeling_aimv2.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...import torch         >>> from transformers import AutoTokenizer, Aimv2Model          >>> model = Aimv2Model.from_...

[View in documentation](modeling_aimv2.py_docs.md)

### `BaseModelOutput`

Occurrences: 4

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling from ...modeling_util...

[View in documentation](modeling_aimv2.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 13

Context: ... from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_aimv2.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...icense.   import math from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_aimv2.py_docs.md)

### `FloatTensor`

Occurrences: 17

Context: ...mv2Output(ModelOutput):     r"""     loss (`torch.FloatTensor` of shape `(1,)`, *optional*, returned when `retu...

[View in documentation](modeling_aimv2.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_aimv2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... coding=utf-8 # Copyright 2025 Apple Inc. and The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modeling_aimv2.py_docs.md)

### `Image`

Occurrences: 4

Context: ...s:          ```python         >>> from PIL import Image         >>> import requests         >>> from tran...

[View in documentation](modeling_aimv2.py_docs.md)

### `LongTensor`

Occurrences: 3

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         position_ids: Optional[torch.Lon...

[View in documentation](modeling_aimv2.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import ModelOutput, TransformersKwargs, auto_docstring, can_return_t...

[View in documentation](modeling_aimv2.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...    self.config = config         self.layers = nn.ModuleList([Aimv2EncoderLayer(config) for _ in range(config....

[View in documentation](modeling_aimv2.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_aimv2.py_docs.md)

### `SiglipVisionTransformer`

Occurrences: 1

Context: ...mv2Encoder(config)         # The only change from SiglipVisionTransformer is, layernorm -> rms_norm.         self.rms_norm ...

[View in documentation](modeling_aimv2.py_docs.md)

### `TransformersKwargs`

Occurrences: 6

Context: ...s import Unpack from ...utils import ModelOutput, TransformersKwargs, auto_docstring, can_return_tuple, filter_out_non...

[View in documentation](modeling_aimv2.py_docs.md)

### `Unpack`

Occurrences: 6

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import ModelOutput, TransformersKwa...

[View in documentation](modeling_aimv2.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...ength > max_position_embedding:             raise ValueError(                 f"Sequence length must be less t...

[View in documentation](modeling_aimv2.py_docs.md)

### `__init__`

Occurrences: 22

Context: ..."RMSNorm") class Aimv2RMSNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         """        ...

[View in documentation](modeling_aimv2.py_docs.md)

### `_get_vector_norm`

Occurrences: 3

Context: ...     pooler_output=pooled_output,         )   def _get_vector_norm(tensor: torch.Tensor) -> torch.Tensor:     """   ...

[View in documentation](modeling_aimv2.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...ts_flex_attn = True      @torch.no_grad()     def _init_weights(self, module):         super()._init_weights(modu...

[View in documentation](modeling_aimv2.py_docs.md)

### `act_fn`

Occurrences: 2

Context: ...f.hidden_size, bias=config.mlp_bias)         self.act_fn = ACT2FN[config.hidden_act]      def forward(self...

[View in documentation](modeling_aimv2.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...self.head_dim**-0.5         self.dropout = config.attention_dropout         self.is_causal = False         self.k_pro...

[View in documentation](modeling_aimv2.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...um_heads, self.head_dim).transpose(1, 2)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_aimv2.py_docs.md)

### `attention_mask`

Occurrences: 23

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_aimv2.py_docs.md)

### `attn_output`

Occurrences: 18

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_aimv2.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...t,     dropout: float = 0.0,     **kwargs, ):     attn_weights = torch.matmul(query, key.transpose(-1, -2)) * sc...

[View in documentation](modeling_aimv2.py_docs.md)

### `auto_docstring`

Occurrences: 12

Context: ... ...utils import ModelOutput, TransformersKwargs, auto_docstring, can_return_tuple, filter_out_non_signature_kwarg...

[View in documentation](modeling_aimv2.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ... finetuning.     """      config: Aimv2Config     base_model_prefix = "aimv2"     input_modalities = "image"     supp...

[View in documentation](modeling_aimv2.py_docs.md)

### `batch_size`

Occurrences: 17

Context: ....     text_embeds (`torch.FloatTensor` of shape `(batch_size, output_dim`):         The text embeddings obtain...

[View in documentation](modeling_aimv2.py_docs.md)

### `build_2d_sincos_position_embedding`

Occurrences: 2

Context: ...1)), persistent=False)      @staticmethod     def build_2d_sincos_position_embedding(         height, width, embed_dim=256, temperatur...

[View in documentation](modeling_aimv2.py_docs.md)

### `cache_position`

Occurrences: 4

Context: ...h_size, seq_len, _ = hidden_states.shape          cache_position = torch.arange(seq_len, dtype=torch.long, device=...

[View in documentation](modeling_aimv2.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ... ModelOutput, TransformersKwargs, auto_docstring, can_return_tuple, filter_out_non_signature_kwargs from ...utils.ge...

[View in documentation](modeling_aimv2.py_docs.md)

### `check_model_inputs`

Occurrences: 3

Context: ...non_signature_kwargs from ...utils.generic import check_model_inputs from .configuration_aimv2 import Aimv2Config, Aim...

[View in documentation](modeling_aimv2.py_docs.md)

### `cls_token`

Occurrences: 5

Context: ....hidden_size, bias=config.qkv_bias)          self.cls_token = nn.Parameter(torch.zeros(1, 1, self.hidden_size...

[View in documentation](modeling_aimv2.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...limitations under the License.   import math from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_aimv2.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...nel_forward_from_hub from ...masking_utils import create_causal_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_aimv2.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ....config.initializer_range)   @auto_docstring(     custom_intro="""     The Vision model from AIMv2 without any h...

[View in documentation](modeling_aimv2.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Any, Optional  import torch im...

[View in documentation](modeling_aimv2.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from dataclasses import dataclass from typing import Any, Optional...

[View in documentation](modeling_aimv2.py_docs.md)

### `down_proj`

Occurrences: 4

Context: ...rmediate_size, bias=config.mlp_bias)         self.down_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modeling_aimv2.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...ition_embeddings          return embeddings   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_aimv2.py_docs.md)

### `embed_dim`

Occurrences: 22

Context: ...sincos_position_embedding(         height, width, embed_dim=256, temperature=10000.0, device="cpu", dtype=tor...

[View in documentation](modeling_aimv2.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ...        hidden_states = inputs_embeds         for encoder_layer in self.layers:             hidden_states = encod...

[View in documentation](modeling_aimv2.py_docs.md)

### `encoder_outputs`

Occurrences: 4

Context: ...n_states = self.embeddings(pixel_values)          encoder_outputs: BaseModelOutput = self.encoder(             inpu...

[View in documentation](modeling_aimv2.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...g.hidden_size, config.rms_norm_eps)          self.eos_token_id = config.eos_token_id          self.post_init()  ...

[View in documentation](modeling_aimv2.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...f.weight * hidden_states.to(input_dtype)      def extra_repr(self):         return f"{tuple(self.weight.shape)...

[View in documentation](modeling_aimv2.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 3

Context: ...sformersKwargs, auto_docstring, can_return_tuple, filter_out_non_signature_kwargs from ...utils.generic import check_model_inputs f...

[View in documentation](modeling_aimv2.py_docs.md)

### `forward`

Occurrences: 11

Context: ...ze))         self.variance_epsilon = eps      def forward(self, hidden_states):         input_dtype = hidde...

[View in documentation](modeling_aimv2.py_docs.md)

### `from`

Occurrences: 28

Context: ...#           This file was automatically generated from src/transformers/models/aimv2/modular_aimv2.py. #...

[View in documentation](modeling_aimv2.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...VisionModel          >>> model = Aimv2VisionModel.from_pretrained("apple/aimv2-large-patch14-native")         >>> p...

[View in documentation](modeling_aimv2.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...iate_size = config.intermediate_size         self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_aimv2.py_docs.md)

### `get_image_features`

Occurrences: 2

Context: ...on_signature_kwargs()     @auto_docstring     def get_image_features(         self,         pixel_values: torch.FloatT...

[View in documentation](modeling_aimv2.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...ngHead(config)          self.post_init()      def get_input_embeddings(self) -> nn.Module:         return self.embedding...

[View in documentation](modeling_aimv2.py_docs.md)

### `get_text_features`

Occurrences: 2

Context: ...on_signature_kwargs()     @auto_docstring     def get_text_features(         self,         input_ids: torch.Tensor,  ...

[View in documentation](modeling_aimv2.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      # Ignore copy     @auto_docstring   ...

[View in documentation](modeling_aimv2.py_docs.md)

### `grid_h`

Occurrences: 4

Context: ...e(int(width), dtype=dtype, device=device)         grid_h = torch.arange(int(height), dtype=dtype, device=d...

[View in documentation](modeling_aimv2.py_docs.md)

### `grid_w`

Occurrences: 4

Context: ...type=torch.float32     ) -> torch.Tensor:         grid_w = torch.arange(int(width), dtype=dtype, device=de...

[View in documentation](modeling_aimv2.py_docs.md)

### `head_dim`

Occurrences: 6

Context: ...m_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.num_heads         if sel...

[View in documentation](modeling_aimv2.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...fig.mlp_bias)         self.act_fn = ACT2FN[config.hidden_act]      def forward(self, x):         down_proj = s...

[View in documentation](modeling_aimv2.py_docs.md)

### `hidden_dim`

Occurrences: 5

Context: ...or) -> torch.Tensor:         batch_size, seq_len, hidden_dim = hidden_states.shape          cls_token = self.c...

[View in documentation](modeling_aimv2.py_docs.md)

### `hidden_size`

Occurrences: 28

Context: ...s Aimv2RMSNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         """         Aimv2RMSNorm is e...

[View in documentation](modeling_aimv2.py_docs.md)

### `hidden_states`

Occurrences: 47

Context: ...elf.variance_epsilon = eps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype      ...

[View in documentation](modeling_aimv2.py_docs.md)

### `image_batch_size`

Occurrences: 2

Context: ... logits_per_image (`torch.FloatTensor` of shape `(image_batch_size, text_batch_size)`):         The scaled dot produ...

[View in documentation](modeling_aimv2.py_docs.md)

### `image_embeds`

Occurrences: 13

Context: ...):         The scaled dot product scores between `image_embeds` and `text_embeds`. This represents the image-tex...

[View in documentation](modeling_aimv2.py_docs.md)

### `image_features`

Occurrences: 4

Context: ...Tensor:         r"""         Returns:             image_features (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_aimv2.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...nfig.rms_norm_eps)          num_patches = (config.image_size // config.patch_size) ** 2         if not self.co...

[View in documentation](modeling_aimv2.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ocessor, Aimv2Model         >>> from transformers.image_utils import load_image          >>> model = Aimv2Model...

[View in documentation](modeling_aimv2.py_docs.md)

### `inference_mode`

Occurrences: 2

Context: ...rue, return_tensors="pt")          >>> with torch.inference_mode():         ...     text_features = model.get_text...

[View in documentation](modeling_aimv2.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...tional as F from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_aimv2.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...rmal_(module.cls_token, mean=0.0, std=self.config.initializer_range)   @auto_docstring(     custom_intro="""     The ...

[View in documentation](modeling_aimv2.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...ps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modeling_aimv2.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...              config=self.config,                 input_embeds=hidden_states,                 position_ids=posit...

[View in documentation](modeling_aimv2.py_docs.md)

### `input_ids`

Occurrences: 14

Context: ...        )      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modeling_aimv2.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...: Aimv2Config     base_model_prefix = "aimv2"     input_modalities = "image"     supports_gradient_checkpointing = T...

[View in documentation](modeling_aimv2.py_docs.md)

### `inputs_embeds`

Occurrences: 9

Context: ...n_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,     ) -> tor...

[View in documentation](modeling_aimv2.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ...elf.hidden_size = config.hidden_size         self.intermediate_size = config.intermediate_size         self.gate_proj...

[View in documentation](modeling_aimv2.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 3

Context: ...         pixel_values: torch.FloatTensor,         interpolate_pos_encoding: bool = False,     ) -> torch.FloatTensor:       ...

[View in documentation](modeling_aimv2.py_docs.md)

### `is_causal`

Occurrences: 3

Context: ...f.dropout = config.attention_dropout         self.is_causal = False         self.k_proj = nn.Linear(self.embe...

[View in documentation](modeling_aimv2.py_docs.md)

### `is_native`

Occurrences: 2

Context: ...onfig.patch_size) ** 2         if not self.config.is_native:             self.position_embedding = nn.Embeddi...

[View in documentation](modeling_aimv2.py_docs.md)

### `k_proj`

Occurrences: 4

Context: ...opout         self.is_causal = False         self.k_proj = nn.Linear(self.embed_dim, self.embed_dim, bias=...

[View in documentation](modeling_aimv2.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...         config.num_channels, config.hidden_size, kernel_size=config.patch_size, stride=config.patch_size      ...

[View in documentation](modeling_aimv2.py_docs.md)

### `last_hidden_state`

Occurrences: 20

Context: ...gs,             )          return BaseModelOutput(last_hidden_state=hidden_states)   class Aimv2AttentionPoolingHead(...

[View in documentation](modeling_aimv2.py_docs.md)

### `load_image`

Occurrences: 2

Context: ...         >>> from transformers.image_utils import load_image          >>> model = Aimv2Model.from_pretrained("...

[View in documentation](modeling_aimv2.py_docs.md)

### `logit_scale`

Occurrences: 7

Context: ..._init_weights(module)         if hasattr(module, "logit_scale"):             if isinstance(module.logit_scale, ...

[View in documentation](modeling_aimv2.py_docs.md)

### `logit_scale_init_value`

Occurrences: 1

Context: ...git_scale = nn.Parameter(torch.tensor(self.config.logit_scale_init_value))         self.max_log_logit_scale = math.log(con...

[View in documentation](modeling_aimv2.py_docs.md)

### `logits_per_image`

Occurrences: 8

Context: ...  Contrastive loss for image-text similarity.     logits_per_image (`torch.FloatTensor` of shape `(image_batch_size,...

[View in documentation](modeling_aimv2.py_docs.md)

### `logits_per_text`

Occurrences: 6

Context: ...nts the image-text         similarity scores.     logits_per_text (`torch.FloatTensor` of shape `(text_batch_size, ...

[View in documentation](modeling_aimv2.py_docs.md)

### `main_input_name`

Occurrences: 2

Context: ...eTrainedModel):     config: Aimv2VisionConfig     main_input_name = "pixel_values"     _can_record_outputs = {     ...

[View in documentation](modeling_aimv2.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...ations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask from ...modeling_layers...

[View in documentation](modeling_aimv2.py_docs.md)

### `math`

Occurrences: 3

Context: ...ons and # limitations under the License.   import math from collections.abc import Callable from datacla...

[View in documentation](modeling_aimv2.py_docs.md)

### `max_log_logit_scale`

Occurrences: 2

Context: ...self.config.logit_scale_init_value))         self.max_log_logit_scale = math.log(config.max_logit_scale)          self....

[View in documentation](modeling_aimv2.py_docs.md)

### `max_logit_scale`

Occurrences: 1

Context: ...       self.max_log_logit_scale = math.log(config.max_logit_scale)          self.post_init()      @filter_out_non_s...

[View in documentation](modeling_aimv2.py_docs.md)

### `max_position_embedding`

Occurrences: 3

Context: ... is not None else inputs_embeds.shape[-2]         max_position_embedding = self.position_embedding.weight.shape[0]        ...

[View in documentation](modeling_aimv2.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...    self.position_embedding = nn.Embedding(config.max_position_embeddings, embed_dim)          # position_ids (1, len posit...

[View in documentation](modeling_aimv2.py_docs.md)

### `mlp_bias`

Occurrences: 3

Context: ....hidden_size, self.intermediate_size, bias=config.mlp_bias)         self.up_proj = nn.Linear(self.hidden_siz...

[View in documentation](modeling_aimv2.py_docs.md)

### `mlp_output`

Occurrences: 2

Context: ...en_states = self.rms_norm2(hidden_states)         mlp_output = self.ffn(norm_hidden_states)          hidden_st...

[View in documentation](modeling_aimv2.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_aimv2.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPoolin...

[View in documentation](modeling_aimv2.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...seModelOutput, BaseModelOutputWithPooling from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_aimv2.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...= True     _supports_flex_attn = True      @torch.no_grad()     def _init_weights(self, module):         su...

[View in documentation](modeling_aimv2.py_docs.md)

### `norm_hidden_states`

Occurrences: 4

Context: ...ansformersKwargs],     ) -> torch.Tensor:         norm_hidden_states = self.rms_norm1(hidden_states)         attn_outp...

[View in documentation](modeling_aimv2.py_docs.md)

### `normed_tensor`

Occurrences: 2

Context: ...orch.sum(square_tensor, dim=-1, keepdim=True)     normed_tensor = torch.pow(sum_tensor, 0.5)     return normed_te...

[View in documentation](modeling_aimv2.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ...onfig.hidden_size         self.num_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.nu...

[View in documentation](modeling_aimv2.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ... self.patch_embed = nn.Conv2d(             config.num_channels, config.hidden_size, kernel_size=config.patch_siz...

[View in documentation](modeling_aimv2.py_docs.md)

### `num_heads`

Occurrences: 16

Context: ... self.embed_dim = config.hidden_size         self.num_heads = config.num_attention_heads         self.head_di...

[View in documentation](modeling_aimv2.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ..."""     Transformer encoder consisting of `config.num_hidden_layers` self attention layers. Each layer is a     [`Aim...

[View in documentation](modeling_aimv2.py_docs.md)

### `num_patches`

Occurrences: 3

Context: ...config.hidden_size, config.rms_norm_eps)          num_patches = (config.image_size // config.patch_size) ** 2  ...

[View in documentation](modeling_aimv2.py_docs.md)

### `out_h`

Occurrences: 3

Context: ...      omega = 1.0 / (temperature**omega)          out_h = grid_h.flatten()[..., None] @ omega[None, :]   ...

[View in documentation](modeling_aimv2.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...elf.embed_dim, bias=config.qkv_bias)         self.out_proj = nn.Linear(self.embed_dim, self.embed_dim, bias=...

[View in documentation](modeling_aimv2.py_docs.md)

### `out_w`

Occurrences: 3

Context: ...d_h.flatten()[..., None] @ omega[None, :]         out_w = grid_w.flatten()[..., None] @ omega[None, :]   ...

[View in documentation](modeling_aimv2.py_docs.md)

### `output_dim`

Occurrences: 4

Context: ...mbeds (`torch.FloatTensor` of shape `(batch_size, output_dim`):         The text embeddings obtained by applyi...

[View in documentation](modeling_aimv2.py_docs.md)

### `output_proj`

Occurrences: 2

Context: ...torch.zeros(1, 1, self.hidden_size))         self.output_proj = nn.Linear(self.hidden_size, self.hidden_size, b...

[View in documentation](modeling_aimv2.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...   cache_position=cache_position,                 past_key_values=None,             )          encoder_outputs = se...

[View in documentation](modeling_aimv2.py_docs.md)

### `patch_embed`

Occurrences: 3

Context: ... self.patch_size = config.patch_size         self.patch_embed = nn.Conv2d(             config.num_channels, con...

[View in documentation](modeling_aimv2.py_docs.md)

### `patch_size`

Occurrences: 7

Context: ...nit__()         self.config = config         self.patch_size = config.patch_size         self.patch_embed = nn...

[View in documentation](modeling_aimv2.py_docs.md)

### `pixel_values`

Occurrences: 12

Context: ...cos()], dim=1)[None, :, :]      def forward(self, pixel_values: torch.Tensor) -> torch.Tensor:         _, _, hei...

[View in documentation](modeling_aimv2.py_docs.md)

### `pooled_output`

Occurrences: 7

Context: ...den_state = outputs.last_hidden_state         >>> pooled_output = outputs.pooler_output  # pooled features       ...

[View in documentation](modeling_aimv2.py_docs.md)

### `pooler_output`

Occurrences: 9

Context: ..._hidden_state         >>> pooled_output = outputs.pooler_output  # pooled features         ```"""         hidden_...

[View in documentation](modeling_aimv2.py_docs.md)

### `pos_dim`

Occurrences: 3

Context: ....meshgrid(grid_w, grid_h, indexing="xy")          pos_dim = embed_dim // 4         omega = torch.arange(pos...

[View in documentation](modeling_aimv2.py_docs.md)

### `pos_embed`

Occurrences: 3

Context: ...s)          if self.config.is_native:             pos_embed = self.build_2d_sincos_position_embedding(       ...

[View in documentation](modeling_aimv2.py_docs.md)

### `position_embedding`

Occurrences: 5

Context: ...   if not self.config.is_native:             self.position_embedding = nn.Embedding(num_patches, config.hidden_size)  ...

[View in documentation](modeling_aimv2.py_docs.md)

### `position_embeddings`

Occurrences: 2

Context: ...embeds = self.token_embedding(input_ids)          position_embeddings = self.position_embedding(position_ids)         e...

[View in documentation](modeling_aimv2.py_docs.md)

### `position_ids`

Occurrences: 15

Context: ...config.hidden_size)         self.register_buffer("position_ids", torch.arange(num_patches).expand((1, -1)), pers...

[View in documentation](modeling_aimv2.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...= Aimv2AttentionPoolingHead(config)          self.post_init()      def get_input_embeddings(self) -> nn.Modul...

[View in documentation](modeling_aimv2.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import ModelOutput, T...

[View in documentation](modeling_aimv2.py_docs.md)

### `projection_dim`

Occurrences: 4

Context: ...):         super().__init__(config)          self.projection_dim = config.projection_dim         self.vision_embed...

[View in documentation](modeling_aimv2.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...elf.embed_dim, bias=config.qkv_bias)         self.q_proj = nn.Linear(self.embed_dim, self.embed_dim, bias=...

[View in documentation](modeling_aimv2.py_docs.md)

### `qkv_bias`

Occurrences: 6

Context: ...inear(self.embed_dim, self.embed_dim, bias=config.qkv_bias)         self.v_proj = nn.Linear(self.embed_dim, ...

[View in documentation](modeling_aimv2.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...ing(num_patches, config.hidden_size)         self.register_buffer("position_ids", torch.arange(num_patches).expand(...

[View in documentation](modeling_aimv2.py_docs.md)

### `requests`

Occurrences: 4

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import AutoProcesso...

[View in documentation](modeling_aimv2.py_docs.md)

### `return_loss`

Occurrences: 1

Context: ...nsor` of shape `(1,)`, *optional*, returned when `return_loss` is `True`):         Contrastive loss for image-t...

[View in documentation](modeling_aimv2.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...aw)          >>> inputs = processor(images=image, return_tensors="pt")          >>> outputs = model(**inputs)     ...

[View in documentation](modeling_aimv2.py_docs.md)

### `rms_norm`

Occurrences: 7

Context: ..., stride=config.patch_size         )         self.rms_norm = Aimv2RMSNorm(config.hidden_size, config.rms_nor...

[View in documentation](modeling_aimv2.py_docs.md)

### `rms_norm_eps`

Occurrences: 5

Context: ...ms_norm = Aimv2RMSNorm(config.hidden_size, config.rms_norm_eps)          num_patches = (config.image_size // con...

[View in documentation](modeling_aimv2.py_docs.md)

### `scaled_dot_product_attention`

Occurrences: 1

Context: ...uery.permute(0, 2, 1, 3)          attn_output = F.scaled_dot_product_attention(query, key, value)          attn_output = attn_ou...

[View in documentation](modeling_aimv2.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ...orch.Tensor) -> torch.Tensor:         batch_size, seq_len, hidden_dim = hidden_states.shape          cls_to...

[View in documentation](modeling_aimv2.py_docs.md)

### `seq_length`

Occurrences: 9

Context: ...oatTensor] = None,     ) -> torch.Tensor:         seq_length = input_ids.shape[-1] if input_ids is not None el...

[View in documentation](modeling_aimv2.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...  return self.embeddings.token_embedding      def set_input_embeddings(self, value):         self.embeddings.token_embed...

[View in documentation](modeling_aimv2.py_docs.md)

### `square_tensor`

Occurrences: 2

Context: ...ub.com/pytorch/executorch/issues/3566     """     square_tensor = torch.pow(tensor, 2)     sum_tensor = torch.sum...

[View in documentation](modeling_aimv2.py_docs.md)

### `sum_tensor`

Occurrences: 2

Context: ... """     square_tensor = torch.pow(tensor, 2)     sum_tensor = torch.sum(square_tensor, dim=-1, keepdim=True) ...

[View in documentation](modeling_aimv2.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...efix = "aimv2"     input_modalities = "image"     supports_gradient_checkpointing = True     _no_split_modules = [         "Aimv2En...

[View in documentation](modeling_aimv2.py_docs.md)

### `text_batch_size`

Occurrences: 2

Context: ...(`torch.FloatTensor` of shape `(image_batch_size, text_batch_size)`):         The scaled dot product scores between...

[View in documentation](modeling_aimv2.py_docs.md)

### `text_config`

Occurrences: 2

Context: ....hidden_size         self.text_embed_dim = config.text_config.hidden_size          self.vision_model = Aimv2Vis...

[View in documentation](modeling_aimv2.py_docs.md)

### `text_embed_dim`

Occurrences: 2

Context: ...m = config.vision_config.hidden_size         self.text_embed_dim = config.text_config.hidden_size          self.vi...

[View in documentation](modeling_aimv2.py_docs.md)

### `text_embeds`

Occurrences: 14

Context: ...ed dot product scores between `image_embeds` and `text_embeds`. This represents the image-text         similari...

[View in documentation](modeling_aimv2.py_docs.md)

### `text_features`

Occurrences: 4

Context: ...Tensor:         r"""         Returns:             text_features (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_aimv2.py_docs.md)

### `text_model`

Occurrences: 3

Context: ...l._from_config(config.vision_config)         self.text_model = Aimv2TextModel._from_config(config.text_config)...

[View in documentation](modeling_aimv2.py_docs.md)

### `text_model_output`

Occurrences: 4

Context: ...to the pooled output of [`Aimv2VisionModel`].     text_model_output (`BaseModelOutputWithPooling`):         The outpu...

[View in documentation](modeling_aimv2.py_docs.md)

### `text_outputs`

Occurrences: 5

Context: ...et_text_features(**inputs)         ```"""         text_outputs: BaseModelOutputWithPooling = self.text_model(   ...

[View in documentation](modeling_aimv2.py_docs.md)

### `text_projection`

Occurrences: 3

Context: ...im, self.projection_dim, bias=False)         self.text_projection = nn.Linear(self.text_embed_dim, self.projection_...

[View in documentation](modeling_aimv2.py_docs.md)

### `tie_last_hidden_states`

Occurrences: 2

Context: ...f.embeddings.patch_embed      @check_model_inputs(tie_last_hidden_states=False)     @auto_docstring     def forward(      ...

[View in documentation](modeling_aimv2.py_docs.md)

### `to_tuple`

Occurrences: 2

Context: ...utput: BaseModelOutputWithPooling = None      def to_tuple(self) -> tuple[Any]:         return tuple(       ...

[View in documentation](modeling_aimv2.py_docs.md)

### `token_embedding`

Occurrences: 4

Context: ...     embed_dim = config.hidden_size          self.token_embedding = nn.Embedding(config.vocab_size, embed_dim)     ...

[View in documentation](modeling_aimv2.py_docs.md)

### `torch`

Occurrences: 76

Context: ...ataclass from typing import Any, Optional  import torch import torch.nn.functional as F from torch import...

[View in documentation](modeling_aimv2.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ... typing import Any, Optional  import torch import torch.nn.functional as F from torch import nn  from ... import initia...

[View in documentation](modeling_aimv2.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...   This file was automatically generated from src/transformers/models/aimv2/modular_aimv2.py. #               Do...

[View in documentation](modeling_aimv2.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...import AutoProcessor, Aimv2Model         >>> from transformers.image_utils import load_image          >>> model = Aimv2Model...

[View in documentation](modeling_aimv2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Any, Optional  import torch import torch.n...

[View in documentation](modeling_aimv2.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ...rmediate_size, bias=config.mlp_bias)         self.up_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_aimv2.py_docs.md)

### `use_head`

Occurrences: 4

Context: ...g.hidden_size, config.rms_norm_eps)          self.use_head = config.use_head         if self.use_head:      ...

[View in documentation](modeling_aimv2.py_docs.md)

### `use_kernel_forward_from_hub`

Occurrences: 2

Context: ...vations import ACT2FN from ...integrations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask f...

[View in documentation](modeling_aimv2.py_docs.md)

### `v_proj`

Occurrences: 4

Context: ...elf.embed_dim, bias=config.qkv_bias)         self.v_proj = nn.Linear(self.embed_dim, self.embed_dim, bias=...

[View in documentation](modeling_aimv2.py_docs.md)

### `variance_epsilon`

Occurrences: 3

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modeling_aimv2.py_docs.md)

### `vision_config`

Occurrences: 2

Context: ...ection_dim         self.vision_embed_dim = config.vision_config.hidden_size         self.text_embed_dim = config....

[View in documentation](modeling_aimv2.py_docs.md)

### `vision_embed_dim`

Occurrences: 2

Context: ...ojection_dim = config.projection_dim         self.vision_embed_dim = config.vision_config.hidden_size         self.t...

[View in documentation](modeling_aimv2.py_docs.md)

### `vision_model`

Occurrences: 3

Context: ...im = config.text_config.hidden_size          self.vision_model = Aimv2VisionModel._from_config(config.vision_con...

[View in documentation](modeling_aimv2.py_docs.md)

### `vision_model_output`

Occurrences: 4

Context: ...        The output of the [`Aimv2TextModel`].     vision_model_output (`BaseModelOutputWithPooling`):         The outpu...

[View in documentation](modeling_aimv2.py_docs.md)

### `vision_outputs`

Occurrences: 5

Context: ...t_image_features(**inputs)         ```"""         vision_outputs: BaseModelOutputWithPooling = self.vision_model( ...

[View in documentation](modeling_aimv2.py_docs.md)

### `visual_projection`

Occurrences: 3

Context: ...el._from_config(config.text_config)          self.visual_projection = nn.Linear(self.vision_embed_dim, self.projectio...

[View in documentation](modeling_aimv2.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...       self.token_embedding = nn.Embedding(config.vocab_size, embed_dim)         self.position_embedding = nn....

[View in documentation](modeling_aimv2.py_docs.md)

