# Keywords: modeling_deit.py

**File**: `src/transformers/models/deit/modeling_deit.py`
**Keywords extracted**: 197

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_deit.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...geModelingOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_deit.py_docs.md)

### `AutoImageProcessor`

Occurrences: 4

Context: ...   ```python         >>> from transformers import AutoImageProcessor, DeiTForMaskedImageModeling         >>> import to...

[View in documentation](modeling_deit.py_docs.md)

### `BaseModelOutput`

Occurrences: 4

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPooling,     ImageClassif...

[View in documentation](modeling_deit.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 6

Context: ...odeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPooling,     ImageClassifierOutput,     MaskedImageModeli...

[View in documentation](modeling_deit.py_docs.md)

### `BoolTensor`

Occurrences: 5

Context: ...h.Tensor,         bool_masked_pos: Optional[torch.BoolTensor] = None,         interpolate_pos_encoding: bool =...

[View in documentation](modeling_deit.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...mport collections.abc from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_deit.py_docs.md)

### `DeiTAttention`

Occurrences: 2

Context: ...it.modeling_vit.ViTAttention with ViT->DeiT class DeiTAttention(nn.Module):     def __init__(self, config: DeiTCo...

[View in documentation](modeling_deit.py_docs.md)

### `DeiTConfig`

Occurrences: 15

Context: ...heck_model_inputs from .configuration_deit import DeiTConfig   logger = logging.get_logger(__name__)   class D...

[View in documentation](modeling_deit.py_docs.md)

### `DeiTEmbeddings`

Occurrences: 3

Context: ...g   logger = logging.get_logger(__name__)   class DeiTEmbeddings(nn.Module):     """     Construct the CLS token, ...

[View in documentation](modeling_deit.py_docs.md)

### `DeiTEncoder`

Occurrences: 2

Context: ....vit.modeling_vit.ViTEncoder with ViT->DeiT class DeiTEncoder(nn.Module):     def __init__(self, config: DeiTCo...

[View in documentation](modeling_deit.py_docs.md)

### `DeiTForImageClassification`

Occurrences: 4

Context: ...e [CLS] token) e.g. for ImageNet.     """ ) class DeiTForImageClassification(DeiTPreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_deit.py_docs.md)

### `DeiTForImageClassificationWithTeacher`

Occurrences: 4

Context: ...=True).raw)          >>> # note: we are loading a DeiTForImageClassificationWithTeacher from the hub here,         >>> # so the head will...

[View in documentation](modeling_deit.py_docs.md)

### `DeiTForImageClassificationWithTeacherOutput`

Occurrences: 3

Context: ...ImageClassificationWithTeacher`].     """ ) class DeiTForImageClassificationWithTeacherOutput(ModelOutput):     r"""     logits (`torch.FloatTe...

[View in documentation](modeling_deit.py_docs.md)

### `DeiTForMaskedImageModeling`

Occurrences: 4

Context: ...h/image-pretraining).      </Tip>     """ ) class DeiTForMaskedImageModeling(DeiTPreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_deit.py_docs.md)

### `DeiTIntermediate`

Occurrences: 2

Context: ...modeling_vit.ViTIntermediate with ViT->DeiT class DeiTIntermediate(nn.Module):     def __init__(self, config: DeiTCo...

[View in documentation](modeling_deit.py_docs.md)

### `DeiTLayer`

Occurrences: 5

Context: ...    """     The residual connection is defined in DeiTLayer instead of here (as is the case with other models...

[View in documentation](modeling_deit.py_docs.md)

### `DeiTModel`

Occurrences: 5

Context: ...zeros_(module.mask_token)   @auto_docstring class DeiTModel(DeiTPreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_deit.py_docs.md)

### `DeiTOutput`

Occurrences: 2

Context: ...s.vit.modeling_vit.ViTOutput with ViT->DeiT class DeiTOutput(nn.Module):     def __init__(self, config: DeiTCo...

[View in documentation](modeling_deit.py_docs.md)

### `DeiTPatchEmbeddings`

Occurrences: 3

Context: ...k_token else None         self.patch_embeddings = DeiTPatchEmbeddings(config)         num_patches = self.patch_embeddin...

[View in documentation](modeling_deit.py_docs.md)

### `DeiTPooler`

Occurrences: 2

Context: ... eps=config.layer_norm_eps)         self.pooler = DeiTPooler(config) if add_pooling_layer else None          #...

[View in documentation](modeling_deit.py_docs.md)

### `DeiTPreTrainedModel`

Occurrences: 6

Context: ...dden_state=hidden_states)   @auto_docstring class DeiTPreTrainedModel(PreTrainedModel):     config: DeiTConfig     base...

[View in documentation](modeling_deit.py_docs.md)

### `DeiTSelfAttention`

Occurrences: 3

Context: ...odeling_vit.ViTSelfAttention with ViT->DeiT class DeiTSelfAttention(nn.Module):     def __init__(self, config: DeiTCo...

[View in documentation](modeling_deit.py_docs.md)

### `DeiTSelfOutput`

Occurrences: 2

Context: ...t.modeling_vit.ViTSelfOutput with ViT->DeiT class DeiTSelfOutput(nn.Module):     """     The residual connection i...

[View in documentation](modeling_deit.py_docs.md)

### `FloatTensor`

Occurrences: 8

Context: ...rOutput(ModelOutput):     r"""     logits (`torch.FloatTensor` of shape `(batch_size, config.num_labels)`):    ...

[View in documentation](modeling_deit.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_deit.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...1 Facebook AI Research (FAIR), Ross Wightman, The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_deit.py_docs.md)

### `Image`

Occurrences: 4

Context: ...     >>> import torch         >>> from PIL import Image         >>> import requests          >>> url = "h...

[View in documentation](modeling_deit.py_docs.md)

### `ImageClassifierOutput`

Occurrences: 3

Context: ...eModelOutput,     BaseModelOutputWithPooling,     ImageClassifierOutput,     MaskedImageModelingOutput, ) from ...modelin...

[View in documentation](modeling_deit.py_docs.md)

### `ImageNet`

Occurrences: 3

Context: ...nal hidden state of     the [CLS] token) e.g. for ImageNet.     """ ) class DeiTForImageClassification(DeiTP...

[View in documentation](modeling_deit.py_docs.md)

### `ImageProcessor`

Occurrences: 1

Context: ...maybe have a cleaner way to cast the input (from `ImageProcessor` side?)         expected_dtype = self.embeddings....

[View in documentation](modeling_deit.py_docs.md)

### `LayerNorm`

Occurrences: 5

Context: ...Output(config)         self.layernorm_before = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)   ...

[View in documentation](modeling_deit.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ...sifierOutput:         r"""         labels (`torch.LongTensor` of shape `(batch_size,)`, *optional*):          ...

[View in documentation](modeling_deit.py_docs.md)

### `MaskedImageModelingOutput`

Occurrences: 3

Context: ...OutputWithPooling,     ImageClassifierOutput,     MaskedImageModelingOutput, ) from ...modeling_utils import ALL_ATTENTION_FU...

[View in documentation](modeling_deit.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import ModelOutput, TransformersKwargs, auto_docstring, logging, tor...

[View in documentation](modeling_deit.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...     self.config = config         self.layer = nn.ModuleList([DeiTLayer(config) for _ in range(config.num_hidd...

[View in documentation](modeling_deit.py_docs.md)

### `Optional`

Occurrences: 16

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_deit.py_docs.md)

### `PixelShuffle`

Occurrences: 1

Context: ...     kernel_size=1,             ),             nn.PixelShuffle(config.encoder_stride),         )          # Init...

[View in documentation](modeling_deit.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_deit.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch DeiT model."""  import collections.abc from colle...

[View in documentation](modeling_deit.py_docs.md)

### `TransformersKwargs`

Occurrences: 6

Context: ...s import Unpack from ...utils import ModelOutput, TransformersKwargs, auto_docstring, logging, torch_int from ...utils...

[View in documentation](modeling_deit.py_docs.md)

### `Unpack`

Occurrences: 6

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import ModelOutput, TransformersKwa...

[View in documentation](modeling_deit.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ..._channels != self.num_channels:             raise ValueError(                 "Make sure that the channel dime...

[View in documentation](modeling_deit.py_docs.md)

### `__init__`

Occurrences: 28

Context: ...Optionally, also the mask token.     """      def __init__(self, config: DeiTConfig, use_mask_token: bool = ...

[View in documentation](modeling_deit.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...elfAttention,     }      @torch.no_grad()     def _init_weights(self, module: Union[nn.Linear, nn.Conv2d, nn.Laye...

[View in documentation](modeling_deit.py_docs.md)

### `add_pooling_layer`

Occurrences: 6

Context: ...odel):     def __init__(self, config: DeiTConfig, add_pooling_layer: bool = True, use_mask_token: bool = False) -> No...

[View in documentation](modeling_deit.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...w_width),             mode="bicubic",             align_corners=False,         )          patch_pos_embed = patch...

[View in documentation](modeling_deit.py_docs.md)

### `all_head_size`

Occurrences: 5

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_deit.py_docs.md)

### `attention_head_size`

Occurrences: 4

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_deit.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...states).view(*new_shape).transpose(1, 2)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_deit.py_docs.md)

### `attention_mask`

Occurrences: 5

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: Optional[fl...

[View in documentation](modeling_deit.py_docs.md)

### `attention_output`

Occurrences: 2

Context: ...rm = self.layernorm_before(hidden_states)         attention_output = self.attention(hidden_states_norm)          # f...

[View in documentation](modeling_deit.py_docs.md)

### `attention_probs`

Occurrences: 2

Context: ...fig._attn_implementation]          context_layer, attention_probs = attention_interface(             self,         ...

[View in documentation](modeling_deit.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...tion_head_size         self.dropout_prob = config.attention_probs_dropout_prob         self.scaling = self.attention_head_size**...

[View in documentation](modeling_deit.py_docs.md)

### `attn_output`

Occurrences: 4

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_deit.py_docs.md)

### `attn_weights`

Occurrences: 9

Context: ...y" and "key" to get the raw attention scores.     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_deit.py_docs.md)

### `auto_docstring`

Occurrences: 11

Context: ... ...utils import ModelOutput, TransformersKwargs, auto_docstring, logging, torch_int from ...utils.generic import ...

[View in documentation](modeling_deit.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...odel(PreTrainedModel):     config: DeiTConfig     base_model_prefix = "deit"     main_input_name = "pixel_values"    ...

[View in documentation](modeling_deit.py_docs.md)

### `batch_size`

Occurrences: 19

Context: ...gs = self.patch_embeddings(pixel_values)          batch_size, seq_length, _ = embeddings.size()          if bo...

[View in documentation](modeling_deit.py_docs.md)

### `bool_masked_pos`

Occurrences: 18

Context: ...self,         pixel_values: torch.Tensor,         bool_masked_pos: Optional[torch.BoolTensor] = None,         inter...

[View in documentation](modeling_deit.py_docs.md)

### `can_return_tuple`

Occurrences: 4

Context: ..., logging, torch_int from ...utils.generic import can_return_tuple, check_model_inputs from .configuration_deit impo...

[View in documentation](modeling_deit.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...nt from ...utils.generic import can_return_tuple, check_model_inputs from .configuration_deit import DeiTConfig   logg...

[View in documentation](modeling_deit.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 2

Context: ...TConfig):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_deit.py_docs.md)

### `class_and_dist_pos_embed`

Occurrences: 2

Context: ...         return self.position_embeddings          class_and_dist_pos_embed = self.position_embeddings[:, :2]         patch_p...

[View in documentation](modeling_deit.py_docs.md)

### `cls_classifier`

Occurrences: 2

Context: ...r=False)          # Classifier heads         self.cls_classifier = (             nn.Linear(config.hidden_size, con...

[View in documentation](modeling_deit.py_docs.md)

### `cls_logits`

Occurrences: 7

Context: ...:         Prediction scores as the average of the cls_logits and distillation logits.     cls_logits (`torch.F...

[View in documentation](modeling_deit.py_docs.md)

### `cls_token`

Occurrences: 3

Context: ...-> None:         super().__init__()          self.cls_token = nn.Parameter(torch.zeros(1, 1, config.hidden_si...

[View in documentation](modeling_deit.py_docs.md)

### `cls_tokens`

Occurrences: 2

Context: ...ings * (1.0 - mask) + mask_tokens * mask          cls_tokens = self.cls_token.expand(batch_size, -1, -1)      ...

[View in documentation](modeling_deit.py_docs.md)

### `collections.abc`

Occurrences: 4

Context: ...er the License. """PyTorch DeiT model."""  import collections.abc from collections.abc import Callable from datacla...

[View in documentation](modeling_deit.py_docs.md)

### `configuration_deit`

Occurrences: 1

Context: ...import can_return_tuple, check_model_inputs from .configuration_deit import DeiTConfig   logger = logging.get_logger(_...

[View in documentation](modeling_deit.py_docs.md)

### `context_layer`

Occurrences: 5

Context: ...CTIONS[self.config._attn_implementation]          context_layer, attention_probs = attention_interface(          ...

[View in documentation](modeling_deit.py_docs.md)

### `custom_intro`

Occurrences: 4

Context: ...      return pooled_output   @auto_docstring(     custom_intro="""     DeiT Model with a decoder on top for mask...

[View in documentation](modeling_deit.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_deit.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...ons.abc from collections.abc import Callable from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_deit.py_docs.md)

### `distillation_classifier`

Occurrences: 2

Context: ...els > 0 else nn.Identity()         )         self.distillation_classifier = (             nn.Linear(config.hidden_size, con...

[View in documentation](modeling_deit.py_docs.md)

### `distillation_logits`

Occurrences: 6

Context: ...nal hidden state of the         class token).     distillation_logits (`torch.FloatTensor` of shape `(batch_size, confi...

[View in documentation](modeling_deit.py_docs.md)

### `distillation_token`

Occurrences: 3

Context: ...rch.zeros(1, 1, config.hidden_size))         self.distillation_token = nn.Parameter(torch.zeros(1, 1, config.hidden_si...

[View in documentation](modeling_deit.py_docs.md)

### `distillation_tokens`

Occurrences: 2

Context: ...elf.cls_token.expand(batch_size, -1, -1)          distillation_tokens = self.distillation_token.expand(batch_size, -1, ...

[View in documentation](modeling_deit.py_docs.md)

### `dropout_prob`

Occurrences: 2

Context: ...ion_heads * self.attention_head_size         self.dropout_prob = config.attention_probs_dropout_prob         sel...

[View in documentation](modeling_deit.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...opied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_deit.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...values = pixel_values.to(expected_dtype)          embedding_output = self.embeddings(             pixel_values, bool...

[View in documentation](modeling_deit.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_deit.py_docs.md)

### `embeddings`

Occurrences: 22

Context: ...CLS token, distillation token, position and patch embeddings. Optionally, also the mask token.     """      de...

[View in documentation](modeling_deit.py_docs.md)

### `encoder_outputs`

Occurrences: 2

Context: ...oding=interpolate_pos_encoding         )          encoder_outputs: BaseModelOutput = self.encoder(embedding_output)...

[View in documentation](modeling_deit.py_docs.md)

### `encoder_stride`

Occurrences: 2

Context: ....hidden_size,                 out_channels=config.encoder_stride**2 * config.num_channels,                 kernel_...

[View in documentation](modeling_deit.py_docs.md)

### `expected_dtype`

Occurrences: 3

Context: ...t the input (from `ImageProcessor` side?)         expected_dtype = self.embeddings.patch_embeddings.projection.wei...

[View in documentation](modeling_deit.py_docs.md)

### `first_token_tensor`

Occurrences: 2

Context: ...rresponding         # to the first token.         first_token_tensor = hidden_states[:, 0]         pooled_output = sel...

[View in documentation](modeling_deit.py_docs.md)

### `forward`

Occurrences: 14

Context: ...dist_pos_embed, patch_pos_embed), dim=1)      def forward(         self,         pixel_values: torch.Tensor...

[View in documentation](modeling_deit.py_docs.md)

### `from`

Occurrences: 29

Context: ..."""PyTorch DeiT model."""  import collections.abc from collections.abc import Callable from dataclasses ...

[View in documentation](modeling_deit.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...         >>> image_processor = AutoImageProcessor.from_pretrained("facebook/deit-base-distilled-patch16-224")      ...

[View in documentation](modeling_deit.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self) -> DeiTPatchEmbeddings:         return self...

[View in documentation](modeling_deit.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...uration_deit import DeiTConfig   logger = logging.get_logger(__name__)   class DeiTEmbeddings(nn.Module):     ...

[View in documentation](modeling_deit.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      def forward(self, hidden_states: tor...

[View in documentation](modeling_deit.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_deit.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 3

Context: ...n_size))         self.dropout = nn.Dropout(config.hidden_dropout_prob)         self.patch_size = config.patch_size     ...

[View in documentation](modeling_deit.py_docs.md)

### `hidden_size`

Occurrences: 26

Context: ...cls_token = nn.Parameter(torch.zeros(1, 1, config.hidden_size))         self.distillation_token = nn.Parameter(...

[View in documentation](modeling_deit.py_docs.md)

### `hidden_states`

Occurrences: 49

Context: ...m_channels, height, width)` into the initial     `hidden_states` (patch embeddings) of shape `(batch_size, seq_le...

[View in documentation](modeling_deit.py_docs.md)

### `hidden_states_norm`

Occurrences: 2

Context: ...en_states: torch.Tensor) -> torch.Tensor:         hidden_states_norm = self.layernorm_before(hidden_states)         at...

[View in documentation](modeling_deit.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...(requests.get(url, stream=True).raw)          >>> image_processor = AutoImageProcessor.from_pretrained("facebook/de...

[View in documentation](modeling_deit.py_docs.md)

### `image_size`

Occurrences: 13

Context: ...self, config):         super().__init__()         image_size, patch_size = config.image_size, config.patch_siz...

[View in documentation](modeling_deit.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...equential(             nn.Conv2d(                 in_channels=config.hidden_size,                 out_channels=...

[View in documentation](modeling_deit.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_deit.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ..._normal_(module.weight, mean=0.0, std=self.config.initializer_range)             if module.bias is not None:         ...

[View in documentation](modeling_deit.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...= "deit"     main_input_name = "pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = T...

[View in documentation](modeling_deit.py_docs.md)

### `input_tensor`

Occurrences: 3

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_deit.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_deit.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_deit.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 16

Context: ...     self.patch_size = config.patch_size      def interpolate_pos_encoding(self, embeddings: torch.Tensor, height: int, widt...

[View in documentation](modeling_deit.py_docs.md)

### `is_causal`

Occurrences: 3

Context: ...ing = self.attention_head_size**-0.5         self.is_causal = False          self.query = nn.Linear(config.hi...

[View in documentation](modeling_deit.py_docs.md)

### `is_tracing`

Occurrences: 1

Context: ...for dynamic input shapes         if not torch.jit.is_tracing() and num_patches == num_positions and height == ...

[View in documentation](modeling_deit.py_docs.md)

### `kernel_size`

Occurrences: 2

Context: ...projection = nn.Conv2d(num_channels, hidden_size, kernel_size=patch_size, stride=patch_size)      def forward(s...

[View in documentation](modeling_deit.py_docs.md)

### `key_layer`

Occurrences: 2

Context: ...ttention_heads, self.attention_head_size          key_layer = self.key(hidden_states).view(*new_shape).transp...

[View in documentation](modeling_deit.py_docs.md)

### `last_hidden_state`

Occurrences: 6

Context: ...le(hidden_states)          return BaseModelOutput(last_hidden_state=hidden_states)   @auto_docstring class DeiTPreTra...

[View in documentation](modeling_deit.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ... torch.Tensor) -> BaseModelOutput:         for i, layer_module in enumerate(self.layer):             hidden_stat...

[View in documentation](modeling_deit.py_docs.md)

### `layer_norm_eps`

Occurrences: 3

Context: ...ore = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.layernorm_after = nn.LayerNorm(conf...

[View in documentation](modeling_deit.py_docs.md)

### `layer_output`

Occurrences: 6

Context: ...norm is also applied after self-attention         layer_output = self.layernorm_after(hidden_states)         lay...

[View in documentation](modeling_deit.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ...den_size, eps=config.layer_norm_eps)         self.layernorm_after = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_deit.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ...    self.output = DeiTOutput(config)         self.layernorm_before = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_deit.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(labels, logits, self.config, **kwargs)          r...

[View in documentation](modeling_deit.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...ig: DeiTConfig     base_model_prefix = "deit"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_deit.py_docs.md)

### `manual_seed`

Occurrences: 1

Context: ...ge         >>> import requests          >>> torch.manual_seed(3)  # doctest: +IGNORE_RESULT         >>> url = "...

[View in documentation](modeling_deit.py_docs.md)

### `mask_token`

Occurrences: 4

Context: ...rch.zeros(1, 1, config.hidden_size))         self.mask_token = nn.Parameter(torch.zeros(1, 1, config.hidden_si...

[View in documentation](modeling_deit.py_docs.md)

### `mask_tokens`

Occurrences: 4

Context: ...      if bool_masked_pos is not None:             mask_tokens = self.mask_token.expand(batch_size, seq_length, ...

[View in documentation](modeling_deit.py_docs.md)

### `masked_im_loss`

Occurrences: 3

Context: ...l_values = self.decoder(sequence_output)          masked_im_loss = None         if bool_masked_pos is not None:   ...

[View in documentation](modeling_deit.py_docs.md)

### `modeling_bert`

Occurrences: 1

Context: ...return x   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forwa...

[View in documentation](modeling_deit.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_deit.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modeling_deit.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...rOutput,     MaskedImageModelingOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_deit.py_docs.md)

### `modeling_vit`

Occurrences: 8

Context: ...n_weights   # Copied from transformers.models.vit.modeling_vit.ViTSelfAttention with ViT->DeiT class DeiTSelfAtt...

[View in documentation](modeling_deit.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...aining else self.dropout_prob,         )          new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_deit.py_docs.md)

### `new_height`

Occurrences: 2

Context: ... 2:]          dim = embeddings.shape[-1]          new_height = height // self.patch_size         new_width = w...

[View in documentation](modeling_deit.py_docs.md)

### `new_shape`

Occurrences: 4

Context: ...      batch_size = hidden_states.shape[0]         new_shape = batch_size, -1, self.num_attention_heads, self....

[View in documentation](modeling_deit.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...   new_height = height // self.patch_size         new_width = width // self.patch_size          sqrt_num_posi...

[View in documentation](modeling_deit.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...attentions": DeiTSelfAttention,     }      @torch.no_grad()     def _init_weights(self, module: Union[nn.Li...

[View in documentation](modeling_deit.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_deit.py_docs.md)

### `num_channels`

Occurrences: 14

Context: ...class turns `pixel_values` of shape `(batch_size, num_channels, height, width)` into the initial     `hidden_sta...

[View in documentation](modeling_deit.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...duleList([DeiTLayer(config) for _ in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modeling_deit.py_docs.md)

### `num_labels`

Occurrences: 16

Context: ...e:         super().__init__(config)          self.num_labels = config.num_labels         self.deit = DeiTModel...

[View in documentation](modeling_deit.py_docs.md)

### `num_patches`

Occurrences: 13

Context: ..._embeddings = DeiTPatchEmbeddings(config)         num_patches = self.patch_embeddings.num_patches         self....

[View in documentation](modeling_deit.py_docs.md)

### `num_positions`

Occurrences: 3

Context: ...    num_patches = embeddings.shape[1] - 2         num_positions = self.position_embeddings.shape[1] - 2          ...

[View in documentation](modeling_deit.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...  in_channels=config.hidden_size,                 out_channels=config.encoder_stride**2 * config.num_channels,  ...

[View in documentation](modeling_deit.py_docs.md)

### `patch_embeddings`

Occurrences: 5

Context: ...n_size)) if use_mask_token else None         self.patch_embeddings = DeiTPatchEmbeddings(config)         num_patches...

[View in documentation](modeling_deit.py_docs.md)

### `patch_pos_embed`

Occurrences: 10

Context: ...s_embed = self.position_embeddings[:, :2]         patch_pos_embed = self.position_embeddings[:, 2:]          dim = ...

[View in documentation](modeling_deit.py_docs.md)

### `patch_size`

Occurrences: 21

Context: ....Dropout(config.hidden_dropout_prob)         self.patch_size = config.patch_size      def interpolate_pos_enco...

[View in documentation](modeling_deit.py_docs.md)

### `pixel_values`

Occurrences: 25

Context: ...), dim=1)      def forward(         self,         pixel_values: torch.Tensor,         bool_masked_pos: Optional[...

[View in documentation](modeling_deit.py_docs.md)

### `pooled_output`

Occurrences: 6

Context: ..._output = self.layernorm(sequence_output)         pooled_output = self.pooler(sequence_output) if self.pooler is ...

[View in documentation](modeling_deit.py_docs.md)

### `pooler_act`

Occurrences: 1

Context: ...put_size)         self.activation = ACT2FN[config.pooler_act]      def forward(self, hidden_states: torch.Tens...

[View in documentation](modeling_deit.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...   last_hidden_state=sequence_output,             pooler_output=pooled_output,         )   # Copied from transfor...

[View in documentation](modeling_deit.py_docs.md)

### `pooler_output_size`

Occurrences: 1

Context: ...self.dense = nn.Linear(config.hidden_size, config.pooler_output_size)         self.activation = ACT2FN[config.pooler_a...

[View in documentation](modeling_deit.py_docs.md)

### `position_embedding`

Occurrences: 3

Context: ... distillation_tokens, embeddings), dim=1)         position_embedding = self.position_embeddings          if interpolat...

[View in documentation](modeling_deit.py_docs.md)

### `position_embeddings`

Occurrences: 7

Context: ... = self.patch_embeddings.num_patches         self.position_embeddings = nn.Parameter(torch.zeros(1, num_patches + 2, co...

[View in documentation](modeling_deit.py_docs.md)

### `post_init`

Occurrences: 4

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self) -> DeiTPatc...

[View in documentation](modeling_deit.py_docs.md)

### `predicted_class_idx`

Occurrences: 2

Context: ...icts one of the 1000 ImageNet classes         >>> predicted_class_idx = logits.argmax(-1).item()         >>> print("Pre...

[View in documentation](modeling_deit.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import ModelOutput, T...

[View in documentation](modeling_deit.py_docs.md)

### `qkv_bias`

Occurrences: 3

Context: ...nfig.hidden_size, self.all_head_size, bias=config.qkv_bias)         self.key = nn.Linear(config.hidden_size,...

[View in documentation](modeling_deit.py_docs.md)

### `query_layer`

Occurrences: 2

Context: ..._states).view(*new_shape).transpose(1, 2)         query_layer = self.query(hidden_states).view(*new_shape).tran...

[View in documentation](modeling_deit.py_docs.md)

### `reconstructed_pixel_values`

Occurrences: 5

Context: ...ool_masked_pos=bool_masked_pos)         >>> loss, reconstructed_pixel_values = outputs.loss, outputs.reconstruction         >>...

[View in documentation](modeling_deit.py_docs.md)

### `reconstruction_loss`

Occurrences: 2

Context: ...          .contiguous()             )             reconstruction_loss = nn.functional.l1_loss(pixel_values, reconstruct...

[View in documentation](modeling_deit.py_docs.md)

### `repeat_interleave`

Occurrences: 2

Context: ...         mask = (                 bool_masked_pos.repeat_interleave(self.config.patch_size, 1)                 .repea...

[View in documentation](modeling_deit.py_docs.md)

### `requests`

Occurrences: 4

Context: ...     >>> from PIL import Image         >>> import requests          >>> url = "http://images.cocodataset.org...

[View in documentation](modeling_deit.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ... >>> pixel_values = image_processor(images=image, return_tensors="pt").pixel_values         >>> # create random bo...

[View in documentation](modeling_deit.py_docs.md)

### `self_attn_output`

Occurrences: 2

Context: ...en_states: torch.Tensor) -> torch.Tensor:         self_attn_output, _ = self.attention(hidden_states)         output...

[View in documentation](modeling_deit.py_docs.md)

### `seq_len_dim`

Occurrences: 1

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = DeiTAttention(config...

[View in documentation](modeling_deit.py_docs.md)

### `seq_length`

Occurrences: 3

Context: ...tch_embeddings(pixel_values)          batch_size, seq_length, _ = embeddings.size()          if bool_masked_po...

[View in documentation](modeling_deit.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ...ut = sequence_output[:, 1:-1]         batch_size, sequence_length, num_channels = sequence_output.shape         hei...

[View in documentation](modeling_deit.py_docs.md)

### `sequence_output`

Occurrences: 17

Context: ...elOutput = self.encoder(embedding_output)         sequence_output = encoder_outputs.last_hidden_state         seque...

[View in documentation](modeling_deit.py_docs.md)

### `sqrt_num_positions`

Occurrences: 3

Context: ...    new_width = width // self.patch_size          sqrt_num_positions = torch_int(num_positions**0.5)         patch_pos...

[View in documentation](modeling_deit.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = True     _no_split_modules = ["DeiTLayer"]     ...

[View in documentation](modeling_deit.py_docs.md)

### `tie_last_hidden_states`

Occurrences: 1

Context: ...eddings.patch_embeddings      @check_model_inputs(tie_last_hidden_states=False)     @auto_docstring     def forward(      ...

[View in documentation](modeling_deit.py_docs.md)

### `token`

Occurrences: 11

Context: ...eddings(nn.Module):     """     Construct the CLS token, distillation token, position and patch embedding...

[View in documentation](modeling_deit.py_docs.md)

### `torch`

Occurrences: 64

Context: ...aclass from typing import Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_deit.py_docs.md)

### `torch_int`

Occurrences: 2

Context: ...put, TransformersKwargs, auto_docstring, logging, torch_int from ...utils.generic import can_return_tuple, ch...

[View in documentation](modeling_deit.py_docs.md)

### `transformers`

Occurrences: 12

Context: ....transpose(1, 2)         return x   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward...

[View in documentation](modeling_deit.py_docs.md)

### `transformers.models.bert.modeling_bert.eager_attention_forward`

Occurrences: 1

Context: ....transpose(1, 2)         return x   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_deit.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTAttention`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.vit.modeling_vit.ViTAttention with ViT->DeiT class DeiTAttention(nn.Module):   ...

[View in documentation](modeling_deit.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTEncoder`

Occurrences: 1

Context: ...tes)          return layer_output   # Copied from transformers.models.vit.modeling_vit.ViTEncoder with ViT->DeiT class DeiTEncoder(nn.Module):     ...

[View in documentation](modeling_deit.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTIntermediate`

Occurrences: 1

Context: ...den_states)         return output   # Copied from transformers.models.vit.modeling_vit.ViTIntermediate with ViT->DeiT class DeiTIntermediate(nn.Module):...

[View in documentation](modeling_deit.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTLayer`

Occurrences: 1

Context: ...nsor         return hidden_states   # Copied from transformers.models.vit.modeling_vit.ViTLayer with ViT->DeiT,VIT->DEIT class DeiTLayer(Gradient...

[View in documentation](modeling_deit.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTOutput`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.vit.modeling_vit.ViTOutput with ViT->DeiT class DeiTOutput(nn.Module):     d...

[View in documentation](modeling_deit.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTPooler`

Occurrences: 1

Context: ...r_output=pooled_output,         )   # Copied from transformers.models.vit.modeling_vit.ViTPooler with ViT->DeiT class DeiTPooler(nn.Module):     d...

[View in documentation](modeling_deit.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTSelfAttention`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.vit.modeling_vit.ViTSelfAttention with ViT->DeiT class DeiTSelfAttention(nn.Module)...

[View in documentation](modeling_deit.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTSelfOutput`

Occurrences: 1

Context: ...rn context_layer, attention_probs   # Copied from transformers.models.vit.modeling_vit.ViTSelfOutput with ViT->DeiT class DeiTSelfOutput(nn.Module):  ...

[View in documentation](modeling_deit.py_docs.md)

### `trunc_normal_`

Occurrences: 1

Context: ...module, (nn.Linear, nn.Conv2d)):             init.trunc_normal_(module.weight, mean=0.0, std=self.config.initiali...

[View in documentation](modeling_deit.py_docs.md)

### `turns`

Occurrences: 1

Context: ...atchEmbeddings(nn.Module):     """     This class turns `pixel_values` of shape `(batch_size, num_channel...

[View in documentation](modeling_deit.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...             mask = bool_masked_pos.unsqueeze(-1).type_as(mask_tokens)             embeddings = embeddings ...

[View in documentation](modeling_deit.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_deit.py_docs.md)

### `use_mask_token`

Occurrences: 7

Context: ...  """      def __init__(self, config: DeiTConfig, use_mask_token: bool = False) -> None:         super().__init__(...

[View in documentation](modeling_deit.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ..._states).view(*new_shape).transpose(1, 2)         value_layer = self.value(hidden_states).view(*new_shape).tran...

[View in documentation](modeling_deit.py_docs.md)

### `vision_transformer`

Occurrences: 2

Context: ...ino/blob/de9ee3df6cf39fac952ab558447af1fa1365362a/vision_transformer.py#L174-L194, and         - https://github.com/fa...

[View in documentation](modeling_deit.py_docs.md)

