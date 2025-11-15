# Keywords: modeling_vit.py

**File**: `src/transformers/models/vit/modeling_vit.py`
**Keywords extracted**: 171

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_vit.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...geModelingOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_vit.py_docs.md)

### `AutoImageProcessor`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoImageProcessor, ViTForMaskedImageModeling         >>> import tor...

[View in documentation](modeling_vit.py_docs.md)

### `BaseModelOutput`

Occurrences: 4

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPooling,     ImageClassif...

[View in documentation](modeling_vit.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 5

Context: ...odeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPooling,     ImageClassifierOutput,     MaskedImageModeli...

[View in documentation](modeling_vit.py_docs.md)

### `BoolTensor`

Occurrences: 5

Context: ...h.Tensor,         bool_masked_pos: Optional[torch.BoolTensor] = None,         interpolate_pos_encoding: bool =...

[View in documentation](modeling_vit.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...tions.abc import math from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_vit.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_vit.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...-8 # Copyright 2021 Google AI, Ross Wightman, The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_vit.py_docs.md)

### `Image`

Occurrences: 2

Context: ...     >>> import torch         >>> from PIL import Image         >>> import requests          >>> url = "h...

[View in documentation](modeling_vit.py_docs.md)

### `ImageClassifierOutput`

Occurrences: 3

Context: ...eModelOutput,     BaseModelOutputWithPooling,     ImageClassifierOutput,     MaskedImageModelingOutput, ) from ...modelin...

[View in documentation](modeling_vit.py_docs.md)

### `ImageNet`

Occurrences: 1

Context: ...nal hidden state of     the [CLS] token) e.g. for ImageNet.      <Tip>          Note that it's possible to f...

[View in documentation](modeling_vit.py_docs.md)

### `ImageProcessor`

Occurrences: 1

Context: ...maybe have a cleaner way to cast the input (from `ImageProcessor` side?)         expected_dtype = self.embeddings....

[View in documentation](modeling_vit.py_docs.md)

### `LayerNorm`

Occurrences: 5

Context: ...Output(config)         self.layernorm_before = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)   ...

[View in documentation](modeling_vit.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ...sifierOutput:         r"""         labels (`torch.LongTensor` of shape `(batch_size,)`, *optional*):          ...

[View in documentation](modeling_vit.py_docs.md)

### `MaskedImageModelingOutput`

Occurrences: 3

Context: ...OutputWithPooling,     ImageClassifierOutput,     MaskedImageModelingOutput, ) from ...modeling_utils import ALL_ATTENTION_FU...

[View in documentation](modeling_vit.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...     self.config = config         self.layer = nn.ModuleList([ViTLayer(config) for _ in range(config.num_hidde...

[View in documentation](modeling_vit.py_docs.md)

### `Optional`

Occurrences: 13

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_vit.py_docs.md)

### `PixelShuffle`

Occurrences: 1

Context: ...     kernel_size=1,             ),             nn.PixelShuffle(config.encoder_stride),         )          # Init...

[View in documentation](modeling_vit.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_vit.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch ViT model."""  import collections.abc import math...

[View in documentation](modeling_vit.py_docs.md)

### `TransformersKwargs`

Occurrences: 5

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, logging, torch_int from ...utils...

[View in documentation](modeling_vit.py_docs.md)

### `Unpack`

Occurrences: 5

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_vit.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ..._channels != self.num_channels:             raise ValueError(                 "Make sure that the channel dime...

[View in documentation](modeling_vit.py_docs.md)

### `ViTAttention`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class ViTAttention(nn.Module):     def __init__(self, config: ViTCon...

[View in documentation](modeling_vit.py_docs.md)

### `ViTConfig`

Occurrences: 15

Context: ...check_model_inputs from .configuration_vit import ViTConfig   logger = logging.get_logger(__name__)   class V...

[View in documentation](modeling_vit.py_docs.md)

### `ViTEmbeddings`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class ViTEmbeddings(nn.Module):     """     Construct the CLS token, ...

[View in documentation](modeling_vit.py_docs.md)

### `ViTEncoder`

Occurrences: 2

Context: ...dden_states)          return layer_output   class ViTEncoder(nn.Module):     def __init__(self, config: ViTCon...

[View in documentation](modeling_vit.py_docs.md)

### `ViTForImageClassification`

Occurrences: 2

Context: ...he higher resolution.      </Tip>     """ ) class ViTForImageClassification(ViTPreTrainedModel):     def __init__(self, confi...

[View in documentation](modeling_vit.py_docs.md)

### `ViTForMaskedImageModeling`

Occurrences: 4

Context: ...h/image-pretraining).      </Tip>     """ ) class ViTForMaskedImageModeling(ViTPreTrainedModel):     def __init__(self, confi...

[View in documentation](modeling_vit.py_docs.md)

### `ViTIntermediate`

Occurrences: 2

Context: ...put, hidden_states)         return output   class ViTIntermediate(nn.Module):     def __init__(self, config: ViTCon...

[View in documentation](modeling_vit.py_docs.md)

### `ViTLayer`

Occurrences: 5

Context: ...    """     The residual connection is defined in ViTLayer instead of here (as is the case with other models...

[View in documentation](modeling_vit.py_docs.md)

### `ViTModel`

Occurrences: 4

Context: ...zeros_(module.mask_token)   @auto_docstring class ViTModel(ViTPreTrainedModel):     def __init__(self, confi...

[View in documentation](modeling_vit.py_docs.md)

### `ViTOutput`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class ViTOutput(nn.Module):     def __init__(self, config: ViTCon...

[View in documentation](modeling_vit.py_docs.md)

### `ViTPatchEmbeddings`

Occurrences: 3

Context: ...k_token else None         self.patch_embeddings = ViTPatchEmbeddings(config)         num_patches = self.patch_embeddin...

[View in documentation](modeling_vit.py_docs.md)

### `ViTPooler`

Occurrences: 2

Context: ... eps=config.layer_norm_eps)         self.pooler = ViTPooler(config) if add_pooling_layer else None          #...

[View in documentation](modeling_vit.py_docs.md)

### `ViTPreTrainedModel`

Occurrences: 5

Context: ...dden_state=hidden_states)   @auto_docstring class ViTPreTrainedModel(PreTrainedModel):     config: ViTConfig     base_...

[View in documentation](modeling_vit.py_docs.md)

### `ViTSelfAttention`

Occurrences: 3

Context: ...s()      return attn_output, attn_weights   class ViTSelfAttention(nn.Module):     def __init__(self, config: ViTCon...

[View in documentation](modeling_vit.py_docs.md)

### `ViTSelfOutput`

Occurrences: 2

Context: ...    return context_layer, attention_probs   class ViTSelfOutput(nn.Module):     """     The residual connection i...

[View in documentation](modeling_vit.py_docs.md)

### `__init__`

Occurrences: 26

Context: ...Optionally, also the mask token.     """      def __init__(self, config: ViTConfig, use_mask_token: bool = F...

[View in documentation](modeling_vit.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...elfAttention,     }      @torch.no_grad()     def _init_weights(self, module: Union[nn.Linear, nn.Conv2d, nn.Laye...

[View in documentation](modeling_vit.py_docs.md)

### `add_pooling_layer`

Occurrences: 5

Context: ...Model):     def __init__(self, config: ViTConfig, add_pooling_layer: bool = True, use_mask_token: bool = False):     ...

[View in documentation](modeling_vit.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...w_width),             mode="bicubic",             align_corners=False,         )          patch_pos_embed = patch...

[View in documentation](modeling_vit.py_docs.md)

### `all_head_size`

Occurrences: 5

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_vit.py_docs.md)

### `attention_head_size`

Occurrences: 4

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_vit.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...states).view(*new_shape).transpose(1, 2)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_vit.py_docs.md)

### `attention_mask`

Occurrences: 5

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: Optional[fl...

[View in documentation](modeling_vit.py_docs.md)

### `attention_output`

Occurrences: 2

Context: ...rm = self.layernorm_before(hidden_states)         attention_output = self.attention(hidden_states_norm)          # f...

[View in documentation](modeling_vit.py_docs.md)

### `attention_probs`

Occurrences: 2

Context: ...fig._attn_implementation]          context_layer, attention_probs = attention_interface(             self,         ...

[View in documentation](modeling_vit.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...tion_head_size         self.dropout_prob = config.attention_probs_dropout_prob         self.scaling = self.attention_head_size**...

[View in documentation](modeling_vit.py_docs.md)

### `attn_output`

Occurrences: 4

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_vit.py_docs.md)

### `attn_weights`

Occurrences: 9

Context: ...y" and "key" to get the raw attention scores.     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_vit.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, logging, torch_int from ...utils.generic import ...

[View in documentation](modeling_vit.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...Model(PreTrainedModel):     config: ViTConfig     base_model_prefix = "vit"     main_input_name = "pixel_values"     ...

[View in documentation](modeling_vit.py_docs.md)

### `batch_size`

Occurrences: 15

Context: ...ing: bool = False,     ) -> torch.Tensor:         batch_size, num_channels, height, width = pixel_values.shape...

[View in documentation](modeling_vit.py_docs.md)

### `bool_masked_pos`

Occurrences: 20

Context: ...self,         pixel_values: torch.Tensor,         bool_masked_pos: Optional[torch.BoolTensor] = None,         inter...

[View in documentation](modeling_vit.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ..., logging, torch_int from ...utils.generic import can_return_tuple, check_model_inputs from .configuration_vit impor...

[View in documentation](modeling_vit.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...nt from ...utils.generic import can_return_tuple, check_model_inputs from .configuration_vit import ViTConfig   logger...

[View in documentation](modeling_vit.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 2

Context: ...TConfig):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_vit.py_docs.md)

### `class_pos_embed`

Occurrences: 2

Context: ...         return self.position_embeddings          class_pos_embed = self.position_embeddings[:, :1]         patch_p...

[View in documentation](modeling_vit.py_docs.md)

### `cls_token`

Occurrences: 3

Context: ... False):         super().__init__()          self.cls_token = nn.Parameter(torch.randn(1, 1, config.hidden_si...

[View in documentation](modeling_vit.py_docs.md)

### `cls_tokens`

Occurrences: 2

Context: ... [CLS] token to the embedded patch tokens         cls_tokens = self.cls_token.expand(batch_size, -1, -1)      ...

[View in documentation](modeling_vit.py_docs.md)

### `collections.abc`

Occurrences: 4

Context: ...der the License. """PyTorch ViT model."""  import collections.abc import math from collections.abc import Callable ...

[View in documentation](modeling_vit.py_docs.md)

### `configuration_vit`

Occurrences: 1

Context: ...import can_return_tuple, check_model_inputs from .configuration_vit import ViTConfig   logger = logging.get_logger(__...

[View in documentation](modeling_vit.py_docs.md)

### `context_layer`

Occurrences: 5

Context: ...CTIONS[self.config._attn_implementation]          context_layer, attention_probs = attention_interface(          ...

[View in documentation](modeling_vit.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...      return pooled_output   @auto_docstring(     custom_intro="""     ViT Model with a decoder on top for maske...

[View in documentation](modeling_vit.py_docs.md)

### `dropout_prob`

Occurrences: 2

Context: ...ion_heads * self.attention_head_size         self.dropout_prob = config.attention_probs_dropout_prob         sel...

[View in documentation](modeling_vit.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...opied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_vit.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...values = pixel_values.to(expected_dtype)          embedding_output = self.embeddings(             pixel_values, bool...

[View in documentation](modeling_vit.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_vit.py_docs.md)

### `encoder_outputs`

Occurrences: 2

Context: ...oding=interpolate_pos_encoding         )          encoder_outputs: BaseModelOutput = self.encoder(embedding_output)...

[View in documentation](modeling_vit.py_docs.md)

### `encoder_stride`

Occurrences: 6

Context: ....hidden_size,                 out_channels=config.encoder_stride**2 * config.num_channels,                 kernel_...

[View in documentation](modeling_vit.py_docs.md)

### `expected_dtype`

Occurrences: 3

Context: ...t the input (from `ImageProcessor` side?)         expected_dtype = self.embeddings.patch_embeddings.projection.wei...

[View in documentation](modeling_vit.py_docs.md)

### `first_token_tensor`

Occurrences: 2

Context: ...rresponding         # to the first token.         first_token_tensor = hidden_states[:, 0]         pooled_output = sel...

[View in documentation](modeling_vit.py_docs.md)

### `forward`

Occurrences: 14

Context: ...lass_pos_embed, patch_pos_embed), dim=1)      def forward(         self,         pixel_values: torch.Tensor...

[View in documentation](modeling_vit.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...         >>> image_processor = AutoImageProcessor.from_pretrained("google/vit-base-patch16-224-in21k")         >>> ...

[View in documentation](modeling_vit.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self) -> ViTPatchEmbeddings:         return self....

[View in documentation](modeling_vit.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...iguration_vit import ViTConfig   logger = logging.get_logger(__name__)   class ViTEmbeddings(nn.Module):     "...

[View in documentation](modeling_vit.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      def forward(self, hidden_states: tor...

[View in documentation](modeling_vit.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_vit.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 3

Context: ...n_size))         self.dropout = nn.Dropout(config.hidden_dropout_prob)         self.patch_size = config.patch_size     ...

[View in documentation](modeling_vit.py_docs.md)

### `hidden_size`

Occurrences: 23

Context: ...cls_token = nn.Parameter(torch.randn(1, 1, config.hidden_size))         self.mask_token = nn.Parameter(torch.ze...

[View in documentation](modeling_vit.py_docs.md)

### `hidden_states`

Occurrences: 46

Context: ...m_channels, height, width)` into the initial     `hidden_states` (patch embeddings) of shape `(batch_size, seq_le...

[View in documentation](modeling_vit.py_docs.md)

### `hidden_states_norm`

Occurrences: 2

Context: ...en_states: torch.Tensor) -> torch.Tensor:         hidden_states_norm = self.layernorm_before(hidden_states)         at...

[View in documentation](modeling_vit.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...(requests.get(url, stream=True).raw)          >>> image_processor = AutoImageProcessor.from_pretrained("google/vit-...

[View in documentation](modeling_vit.py_docs.md)

### `image_size`

Occurrences: 17

Context: ...g: ViTConfig):         super().__init__()         image_size, patch_size = config.image_size, config.patch_siz...

[View in documentation](modeling_vit.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...equential(             nn.Conv2d(                 in_channels=config.hidden_size,                 out_channels=...

[View in documentation](modeling_vit.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_vit.py_docs.md)

### `initializer_range`

Occurrences: 3

Context: ..._normal_(module.weight, mean=0.0, std=self.config.initializer_range)             if module.bias is not None:         ...

[View in documentation](modeling_vit.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ... = "vit"     main_input_name = "pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = T...

[View in documentation](modeling_vit.py_docs.md)

### `input_tensor`

Occurrences: 3

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_vit.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_vit.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_vit.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 18

Context: ....patch_size         self.config = config      def interpolate_pos_encoding(self, embeddings: torch.Tensor, height: int, widt...

[View in documentation](modeling_vit.py_docs.md)

### `is_causal`

Occurrences: 3

Context: ...ing = self.attention_head_size**-0.5         self.is_causal = False          self.query = nn.Linear(config.hi...

[View in documentation](modeling_vit.py_docs.md)

### `is_tracing`

Occurrences: 1

Context: ...for dynamic input shapes         if not torch.jit.is_tracing() and num_patches == num_positions and height == ...

[View in documentation](modeling_vit.py_docs.md)

### `kernel_size`

Occurrences: 2

Context: ...projection = nn.Conv2d(num_channels, hidden_size, kernel_size=patch_size, stride=patch_size)      def forward(s...

[View in documentation](modeling_vit.py_docs.md)

### `key_layer`

Occurrences: 2

Context: ...ttention_heads, self.attention_head_size          key_layer = self.key(hidden_states).view(*new_shape).transp...

[View in documentation](modeling_vit.py_docs.md)

### `last_hidden_state`

Occurrences: 5

Context: ...le(hidden_states)          return BaseModelOutput(last_hidden_state=hidden_states)   @auto_docstring class ViTPreTrai...

[View in documentation](modeling_vit.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ... torch.Tensor) -> BaseModelOutput:         for i, layer_module in enumerate(self.layer):             hidden_stat...

[View in documentation](modeling_vit.py_docs.md)

### `layer_norm_eps`

Occurrences: 3

Context: ...ore = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.layernorm_after = nn.LayerNorm(conf...

[View in documentation](modeling_vit.py_docs.md)

### `layer_output`

Occurrences: 6

Context: ...norm is also applied after self-attention         layer_output = self.layernorm_after(hidden_states)         lay...

[View in documentation](modeling_vit.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ...den_size, eps=config.layer_norm_eps)         self.layernorm_after = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_vit.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ...     self.output = ViTOutput(config)         self.layernorm_before = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_vit.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(labels, logits, self.config, **kwargs)          r...

[View in documentation](modeling_vit.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...nfig: ViTConfig     base_model_prefix = "vit"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_vit.py_docs.md)

### `mask_token`

Occurrences: 4

Context: ...rch.randn(1, 1, config.hidden_size))         self.mask_token = nn.Parameter(torch.zeros(1, 1, config.hidden_si...

[View in documentation](modeling_vit.py_docs.md)

### `mask_tokens`

Occurrences: 4

Context: ...     seq_length = embeddings.shape[1]             mask_tokens = self.mask_token.expand(batch_size, seq_length, ...

[View in documentation](modeling_vit.py_docs.md)

### `masked_im_loss`

Occurrences: 3

Context: ...l_values = self.decoder(sequence_output)          masked_im_loss = None         if bool_masked_pos is not None:   ...

[View in documentation](modeling_vit.py_docs.md)

### `math`

Occurrences: 2

Context: ...orch ViT model."""  import collections.abc import math from collections.abc import Callable from typing ...

[View in documentation](modeling_vit.py_docs.md)

### `modeling_bert`

Occurrences: 1

Context: ...beddings   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forwa...

[View in documentation](modeling_vit.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_vit.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modeling_vit.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...rOutput,     MaskedImageModelingOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_vit.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...aining else self.dropout_prob,         )          new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_vit.py_docs.md)

### `new_height`

Occurrences: 2

Context: ... 1:]          dim = embeddings.shape[-1]          new_height = height // self.patch_size         new_width = w...

[View in documentation](modeling_vit.py_docs.md)

### `new_shape`

Occurrences: 4

Context: ...      batch_size = hidden_states.shape[0]         new_shape = batch_size, -1, self.num_attention_heads, self....

[View in documentation](modeling_vit.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...   new_height = height // self.patch_size         new_width = width // self.patch_size          sqrt_num_posi...

[View in documentation](modeling_vit.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ..."attentions": ViTSelfAttention,     }      @torch.no_grad()     def _init_weights(self, module: Union[nn.Li...

[View in documentation](modeling_vit.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_vit.py_docs.md)

### `num_channels`

Occurrences: 17

Context: ...False,     ) -> torch.Tensor:         batch_size, num_channels, height, width = pixel_values.shape         embed...

[View in documentation](modeling_vit.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...oduleList([ViTLayer(config) for _ in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modeling_vit.py_docs.md)

### `num_labels`

Occurrences: 7

Context: ...):         super().__init__(config)          self.num_labels = config.num_labels         self.vit = ViTModel(c...

[View in documentation](modeling_vit.py_docs.md)

### `num_patches`

Occurrences: 13

Context: ...h_embeddings = ViTPatchEmbeddings(config)         num_patches = self.patch_embeddings.num_patches         self....

[View in documentation](modeling_vit.py_docs.md)

### `num_positions`

Occurrences: 3

Context: ...    num_patches = embeddings.shape[1] - 1         num_positions = self.position_embeddings.shape[1] - 1          ...

[View in documentation](modeling_vit.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...  in_channels=config.hidden_size,                 out_channels=config.encoder_stride**2 * config.num_channels,  ...

[View in documentation](modeling_vit.py_docs.md)

### `patch_embeddings`

Occurrences: 5

Context: ...n_size)) if use_mask_token else None         self.patch_embeddings = ViTPatchEmbeddings(config)         num_patches ...

[View in documentation](modeling_vit.py_docs.md)

### `patch_pos_embed`

Occurrences: 10

Context: ...s_embed = self.position_embeddings[:, :1]         patch_pos_embed = self.position_embeddings[:, 1:]          dim = ...

[View in documentation](modeling_vit.py_docs.md)

### `patch_size`

Occurrences: 25

Context: ....Dropout(config.hidden_dropout_prob)         self.patch_size = config.patch_size         self.config = config ...

[View in documentation](modeling_vit.py_docs.md)

### `pixel_values`

Occurrences: 23

Context: ...), dim=1)      def forward(         self,         pixel_values: torch.Tensor,         bool_masked_pos: Optional[...

[View in documentation](modeling_vit.py_docs.md)

### `pooled_output`

Occurrences: 8

Context: ..._output = self.layernorm(sequence_output)         pooled_output = self.pooler(sequence_output) if self.pooler is ...

[View in documentation](modeling_vit.py_docs.md)

### `pooler_act`

Occurrences: 1

Context: ...put_size)         self.activation = ACT2FN[config.pooler_act]      def forward(self, hidden_states: torch.Tens...

[View in documentation](modeling_vit.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...putWithPooling(last_hidden_state=sequence_output, pooler_output=pooled_output)   class ViTPooler(nn.Module):     ...

[View in documentation](modeling_vit.py_docs.md)

### `pooler_output_size`

Occurrences: 1

Context: ...self.dense = nn.Linear(config.hidden_size, config.pooler_output_size)         self.activation = ACT2FN[config.pooler_a...

[View in documentation](modeling_vit.py_docs.md)

### `position_embeddings`

Occurrences: 7

Context: ... = self.patch_embeddings.num_patches         self.position_embeddings = nn.Parameter(torch.randn(1, num_patches + 1, co...

[View in documentation](modeling_vit.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self) -> ViTPatch...

[View in documentation](modeling_vit.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_vit.py_docs.md)

### `qkv_bias`

Occurrences: 3

Context: ...nfig.hidden_size, self.all_head_size, bias=config.qkv_bias)         self.key = nn.Linear(config.hidden_size,...

[View in documentation](modeling_vit.py_docs.md)

### `query_layer`

Occurrences: 2

Context: ..._states).view(*new_shape).transpose(1, 2)         query_layer = self.query(hidden_states).view(*new_shape).tran...

[View in documentation](modeling_vit.py_docs.md)

### `reconstructed_pixel_values`

Occurrences: 5

Context: ...ool_masked_pos=bool_masked_pos)         >>> loss, reconstructed_pixel_values = outputs.loss, outputs.reconstruction         >>...

[View in documentation](modeling_vit.py_docs.md)

### `reconstruction_loss`

Occurrences: 2

Context: ...          .contiguous()             )             reconstruction_loss = nn.functional.l1_loss(pixel_values, reconstruct...

[View in documentation](modeling_vit.py_docs.md)

### `repeat_interleave`

Occurrences: 2

Context: ...         mask = (                 bool_masked_pos.repeat_interleave(self.config.patch_size, 1)                 .repea...

[View in documentation](modeling_vit.py_docs.md)

### `requests`

Occurrences: 2

Context: ...     >>> from PIL import Image         >>> import requests          >>> url = "http://images.cocodataset.org...

[View in documentation](modeling_vit.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ... >>> pixel_values = image_processor(images=image, return_tensors="pt").pixel_values         >>> # create random bo...

[View in documentation](modeling_vit.py_docs.md)

### `self_attn_output`

Occurrences: 2

Context: ...en_states: torch.Tensor) -> torch.Tensor:         self_attn_output, _ = self.attention(hidden_states)         output...

[View in documentation](modeling_vit.py_docs.md)

### `seq_len_dim`

Occurrences: 1

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = ViTAttention(config)...

[View in documentation](modeling_vit.py_docs.md)

### `seq_length`

Occurrences: 3

Context: ...      if bool_masked_pos is not None:             seq_length = embeddings.shape[1]             mask_tokens = s...

[View in documentation](modeling_vit.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ...tput = sequence_output[:, 1:]         batch_size, sequence_length, num_channels = sequence_output.shape         hei...

[View in documentation](modeling_vit.py_docs.md)

### `sequence_output`

Occurrences: 14

Context: ...lOutput = self.encoder(embedding_output)          sequence_output = encoder_outputs.last_hidden_state         seque...

[View in documentation](modeling_vit.py_docs.md)

### `sqrt_num_positions`

Occurrences: 3

Context: ...    new_width = width // self.patch_size          sqrt_num_positions = torch_int(num_positions**0.5)         patch_pos...

[View in documentation](modeling_vit.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = True     _no_split_modules = ["ViTEmbeddings", ...

[View in documentation](modeling_vit.py_docs.md)

### `tie_last_hidden_states`

Occurrences: 1

Context: ...eddings.patch_embeddings      @check_model_inputs(tie_last_hidden_states=False)     @auto_docstring     def forward(      ...

[View in documentation](modeling_vit.py_docs.md)

### `torch`

Occurrences: 52

Context: ...llable from typing import Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_vit.py_docs.md)

### `torch_int`

Occurrences: 2

Context: ...port TransformersKwargs, auto_docstring, logging, torch_int from ...utils.generic import can_return_tuple, ch...

[View in documentation](modeling_vit.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...e(1, 2)         return embeddings   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward...

[View in documentation](modeling_vit.py_docs.md)

### `transformers.models.bert.modeling_bert.eager_attention_forward`

Occurrences: 1

Context: ...e(1, 2)         return embeddings   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_vit.py_docs.md)

### `trunc_normal_`

Occurrences: 3

Context: ...module, (nn.Linear, nn.Conv2d)):             init.trunc_normal_(module.weight, mean=0.0, std=self.config.initiali...

[View in documentation](modeling_vit.py_docs.md)

### `turns`

Occurrences: 1

Context: ...atchEmbeddings(nn.Module):     """     This class turns `pixel_values` of shape `(batch_size, num_channel...

[View in documentation](modeling_vit.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...             mask = bool_masked_pos.unsqueeze(-1).type_as(mask_tokens)             embeddings = embeddings ...

[View in documentation](modeling_vit.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_vit.py_docs.md)

### `use_mask_token`

Occurrences: 7

Context: ...   """      def __init__(self, config: ViTConfig, use_mask_token: bool = False):         super().__init__()       ...

[View in documentation](modeling_vit.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ..._states).view(*new_shape).transpose(1, 2)         value_layer = self.value(hidden_states).view(*new_shape).tran...

[View in documentation](modeling_vit.py_docs.md)

### `vision_transformer`

Occurrences: 2

Context: ...ino/blob/de9ee3df6cf39fac952ab558447af1fa1365362a/vision_transformer.py#L174-L194, and         - https://github.com/fa...

[View in documentation](modeling_vit.py_docs.md)

