# Keywords: modeling_vit_msn.py

**File**: `src/transformers/models/vit_msn/modeling_vit_msn.py`
**Keywords extracted**: 159

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_vit_msn.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...ageClassifierOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_vit_msn.py_docs.md)

### `AutoImageProcessor`

Occurrences: 4

Context: ...   ```python         >>> from transformers import AutoImageProcessor, ViTMSNModel         >>> import torch         >>>...

[View in documentation](modeling_vit_msn.py_docs.md)

### `BaseModelOutput`

Occurrences: 7

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, ImageClassifierOutput from ...modeling_utils imp...

[View in documentation](modeling_vit_msn.py_docs.md)

### `BoolTensor`

Occurrences: 3

Context: ...h.Tensor,         bool_masked_pos: Optional[torch.BoolTensor] = None,         interpolate_pos_encoding: bool =...

[View in documentation](modeling_vit_msn.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...mport collections.abc from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_vit_msn.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_vit_msn.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...coding=utf-8 # Copyright 2022 Facebook AI and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_vit_msn.py_docs.md)

### `Image`

Occurrences: 4

Context: ...     >>> import torch         >>> from PIL import Image         >>> import requests          >>> url = "h...

[View in documentation](modeling_vit_msn.py_docs.md)

### `ImageClassifierOutput`

Occurrences: 3

Context: ... from ...modeling_outputs import BaseModelOutput, ImageClassifierOutput from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_vit_msn.py_docs.md)

### `ImageNet`

Occurrences: 1

Context: ...gits         >>> # model predicts one of the 1000 ImageNet classes         >>> predicted_label = logits.argm...

[View in documentation](modeling_vit_msn.py_docs.md)

### `LayerNorm`

Occurrences: 5

Context: ...Output(config)         self.layernorm_before = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)   ...

[View in documentation](modeling_vit_msn.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...     self.config = config         self.layer = nn.ModuleList([ViTMSNLayer(config) for _ in range(config.num_hi...

[View in documentation](modeling_vit_msn.py_docs.md)

### `Optional`

Occurrences: 10

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_vit_msn.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_vit_msn.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch ViT MSN (masked siamese network) model."""  impor...

[View in documentation](modeling_vit_msn.py_docs.md)

### `TransformersKwargs`

Occurrences: 4

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, logging, torch_int from ...utils...

[View in documentation](modeling_vit_msn.py_docs.md)

### `Unpack`

Occurrences: 4

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_vit_msn.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ..._channels != self.num_channels:             raise ValueError(                 "Make sure that the channel dime...

[View in documentation](modeling_vit_msn.py_docs.md)

### `ViTMSNAttention`

Occurrences: 3

Context: ....modeling_vit.ViTAttention with ViT->ViTMSN class ViTMSNAttention(nn.Module):     def __init__(self, config: ViTMSN...

[View in documentation](modeling_vit_msn.py_docs.md)

### `ViTMSNConfig`

Occurrences: 13

Context: ...k_model_inputs from .configuration_vit_msn import ViTMSNConfig   logger = logging.get_logger(__name__)   class V...

[View in documentation](modeling_vit_msn.py_docs.md)

### `ViTMSNEmbeddings`

Occurrences: 3

Context: ...g   logger = logging.get_logger(__name__)   class ViTMSNEmbeddings(nn.Module):     """     Construct the CLS token, ...

[View in documentation](modeling_vit_msn.py_docs.md)

### `ViTMSNEncoder`

Occurrences: 2

Context: ...it.modeling_vit.ViTEncoder with ViT->ViTMSN class ViTMSNEncoder(nn.Module):     def __init__(self, config: ViTMSN...

[View in documentation](modeling_vit_msn.py_docs.md)

### `ViTMSNForImageClassification`

Occurrences: 4

Context: ...e base model (ViTMSNModel). @auto_docstring class ViTMSNForImageClassification(ViTMSNPreTrainedModel):     def __init__(self, co...

[View in documentation](modeling_vit_msn.py_docs.md)

### `ViTMSNIntermediate`

Occurrences: 2

Context: ...deling_vit.ViTIntermediate with ViT->ViTMSN class ViTMSNIntermediate(nn.Module):     def __init__(self, config: ViTMSN...

[View in documentation](modeling_vit_msn.py_docs.md)

### `ViTMSNLayer`

Occurrences: 4

Context: ...    """     The residual connection is defined in ViTMSNLayer instead of here (as is the case with other models...

[View in documentation](modeling_vit_msn.py_docs.md)

### `ViTMSNModel`

Occurrences: 6

Context: ...zeros_(module.mask_token)   @auto_docstring class ViTMSNModel(ViTMSNPreTrainedModel):     def __init__(self, co...

[View in documentation](modeling_vit_msn.py_docs.md)

### `ViTMSNOutput`

Occurrences: 2

Context: ...vit.modeling_vit.ViTOutput with ViT->ViTMSN class ViTMSNOutput(nn.Module):     def __init__(self, config: ViTMSN...

[View in documentation](modeling_vit_msn.py_docs.md)

### `ViTMSNPatchEmbeddings`

Occurrences: 3

Context: ...k_token else None         self.patch_embeddings = ViTMSNPatchEmbeddings(config)         num_patches = self.patch_embeddin...

[View in documentation](modeling_vit_msn.py_docs.md)

### `ViTMSNPreTrainedModel`

Occurrences: 4

Context: ...dden_state=hidden_states)   @auto_docstring class ViTMSNPreTrainedModel(PreTrainedModel):     config: ViTMSNConfig     ba...

[View in documentation](modeling_vit_msn.py_docs.md)

### `ViTMSNSelfAttention`

Occurrences: 3

Context: ...eling_vit.ViTSelfAttention with ViT->ViTMSN class ViTMSNSelfAttention(nn.Module):     def __init__(self, config: ViTMSN...

[View in documentation](modeling_vit_msn.py_docs.md)

### `ViTMSNSelfOutput`

Occurrences: 2

Context: ...modeling_vit.ViTSelfOutput with ViT->ViTMSN class ViTMSNSelfOutput(nn.Module):     """     The residual connection i...

[View in documentation](modeling_vit_msn.py_docs.md)

### `__init__`

Occurrences: 22

Context: ...Optionally, also the mask token.     """      def __init__(self, config: ViTMSNConfig, use_mask_token: bool ...

[View in documentation](modeling_vit_msn.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...re-training scripts.     @torch.no_grad()     def _init_weights(self, module: Union[nn.Linear, nn.Conv2d, nn.Laye...

[View in documentation](modeling_vit_msn.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...w_width),             mode="bicubic",             align_corners=False,         )          patch_pos_embed = patch...

[View in documentation](modeling_vit_msn.py_docs.md)

### `all_head_size`

Occurrences: 5

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_vit_msn.py_docs.md)

### `attention_head_size`

Occurrences: 4

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_vit_msn.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...states).view(*new_shape).transpose(1, 2)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_vit_msn.py_docs.md)

### `attention_mask`

Occurrences: 5

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: Optional[fl...

[View in documentation](modeling_vit_msn.py_docs.md)

### `attention_output`

Occurrences: 2

Context: ...rm = self.layernorm_before(hidden_states)         attention_output = self.attention(hidden_states_norm)          # f...

[View in documentation](modeling_vit_msn.py_docs.md)

### `attention_probs`

Occurrences: 2

Context: ...fig._attn_implementation]          context_layer, attention_probs = attention_interface(             self,         ...

[View in documentation](modeling_vit_msn.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...tion_head_size         self.dropout_prob = config.attention_probs_dropout_prob         self.scaling = self.attention_head_size**...

[View in documentation](modeling_vit_msn.py_docs.md)

### `attn_output`

Occurrences: 4

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_vit_msn.py_docs.md)

### `attn_weights`

Occurrences: 9

Context: ...y" and "key" to get the raw attention scores.     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_vit_msn.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, logging, torch_int from ...utils.generic import ...

[View in documentation](modeling_vit_msn.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...el(PreTrainedModel):     config: ViTMSNConfig     base_model_prefix = "vit"     main_input_name = "pixel_values"     ...

[View in documentation](modeling_vit_msn.py_docs.md)

### `batch_size`

Occurrences: 9

Context: ...ing: bool = False,     ) -> torch.Tensor:         batch_size, num_channels, height, width = pixel_values.shape...

[View in documentation](modeling_vit_msn.py_docs.md)

### `bool_masked_pos`

Occurrences: 7

Context: ...self,         pixel_values: torch.Tensor,         bool_masked_pos: Optional[torch.BoolTensor] = None,         inter...

[View in documentation](modeling_vit_msn.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ..., logging, torch_int from ...utils.generic import can_return_tuple, check_model_inputs from .configuration_vit_msn i...

[View in documentation](modeling_vit_msn.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...nt from ...utils.generic import can_return_tuple, check_model_inputs from .configuration_vit_msn import ViTMSNConfig  ...

[View in documentation](modeling_vit_msn.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 2

Context: ...NConfig):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_vit_msn.py_docs.md)

### `class_pos_embed`

Occurrences: 2

Context: ...         return self.position_embeddings          class_pos_embed = self.position_embeddings[:, :1]         patch_p...

[View in documentation](modeling_vit_msn.py_docs.md)

### `cls_token`

Occurrences: 3

Context: ...-> None:         super().__init__()          self.cls_token = nn.Parameter(torch.zeros(1, 1, config.hidden_si...

[View in documentation](modeling_vit_msn.py_docs.md)

### `cls_tokens`

Occurrences: 2

Context: ... [CLS] token to the embedded patch tokens         cls_tokens = self.cls_token.expand(batch_size, -1, -1)      ...

[View in documentation](modeling_vit_msn.py_docs.md)

### `collections.abc`

Occurrences: 4

Context: ...iT MSN (masked siamese network) model."""  import collections.abc from collections.abc import Callable from typing ...

[View in documentation](modeling_vit_msn.py_docs.md)

### `configuration_vit_msn`

Occurrences: 1

Context: ...import can_return_tuple, check_model_inputs from .configuration_vit_msn import ViTMSNConfig   logger = logging.get_logger...

[View in documentation](modeling_vit_msn.py_docs.md)

### `context_layer`

Occurrences: 5

Context: ...CTIONS[self.config._attn_implementation]          context_layer, attention_probs = attention_interface(          ...

[View in documentation](modeling_vit_msn.py_docs.md)

### `dropout_prob`

Occurrences: 2

Context: ...ion_heads * self.attention_head_size         self.dropout_prob = config.attention_probs_dropout_prob         sel...

[View in documentation](modeling_vit_msn.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...opied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_vit_msn.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...rror("You have to specify pixel_values")          embedding_output = self.embeddings(             pixel_values, bool...

[View in documentation](modeling_vit_msn.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_vit_msn.py_docs.md)

### `encoder_outputs`

Occurrences: 2

Context: ...coding=interpolate_pos_encoding         )         encoder_outputs: BaseModelOutput = self.encoder(embedding_output)...

[View in documentation](modeling_vit_msn.py_docs.md)

### `forward`

Occurrences: 11

Context: ...lass_pos_embed, patch_pos_embed), dim=1)      def forward(         self,         pixel_values: torch.Tensor...

[View in documentation](modeling_vit_msn.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...         >>> image_processor = AutoImageProcessor.from_pretrained("facebook/vit-msn-small")         >>> model = ViT...

[View in documentation](modeling_vit_msn.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self) -> ViTMSNPatchEmbeddings:         return se...

[View in documentation](modeling_vit_msn.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...on_vit_msn import ViTMSNConfig   logger = logging.get_logger(__name__)   class ViTMSNEmbeddings(nn.Module):   ...

[View in documentation](modeling_vit_msn.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      def forward(self, hidden_states: tor...

[View in documentation](modeling_vit_msn.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_vit_msn.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 3

Context: ...n_size))         self.dropout = nn.Dropout(config.hidden_dropout_prob)         self.patch_size = config.patch_size     ...

[View in documentation](modeling_vit_msn.py_docs.md)

### `hidden_size`

Occurrences: 21

Context: ...cls_token = nn.Parameter(torch.zeros(1, 1, config.hidden_size))         self.mask_token = nn.Parameter(torch.ze...

[View in documentation](modeling_vit_msn.py_docs.md)

### `hidden_states`

Occurrences: 42

Context: ...m_channels, height, width)` into the initial     `hidden_states` (patch embeddings) of shape `(batch_size, seq_le...

[View in documentation](modeling_vit_msn.py_docs.md)

### `hidden_states_norm`

Occurrences: 2

Context: ...en_states: torch.Tensor) -> torch.Tensor:         hidden_states_norm = self.layernorm_before(hidden_states)         at...

[View in documentation](modeling_vit_msn.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...(requests.get(url, stream=True).raw)          >>> image_processor = AutoImageProcessor.from_pretrained("facebook/vi...

[View in documentation](modeling_vit_msn.py_docs.md)

### `image_size`

Occurrences: 15

Context: ...ViTMSNConfig):         super().__init__()         image_size, patch_size = config.image_size, config.patch_siz...

[View in documentation](modeling_vit_msn.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_vit_msn.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ....normal_(module.weight, mean=0.0, std=self.config.initializer_range)             if module.bias is not None:         ...

[View in documentation](modeling_vit_msn.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ... = "vit"     main_input_name = "pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = T...

[View in documentation](modeling_vit_msn.py_docs.md)

### `input_tensor`

Occurrences: 3

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_vit_msn.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_vit_msn.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_vit_msn.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 15

Context: ...ransformers.models.vit.modeling_vit.ViTEmbeddings.interpolate_pos_encoding     def interpolate_pos_encoding(self, embeddings...

[View in documentation](modeling_vit_msn.py_docs.md)

### `is_causal`

Occurrences: 3

Context: ...ing = self.attention_head_size**-0.5         self.is_causal = False          self.query = nn.Linear(config.hi...

[View in documentation](modeling_vit_msn.py_docs.md)

### `is_tracing`

Occurrences: 1

Context: ...for dynamic input shapes         if not torch.jit.is_tracing() and num_patches == num_positions and height == ...

[View in documentation](modeling_vit_msn.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...projection = nn.Conv2d(num_channels, hidden_size, kernel_size=patch_size, stride=patch_size)      def forward(s...

[View in documentation](modeling_vit_msn.py_docs.md)

### `key_layer`

Occurrences: 2

Context: ...ttention_heads, self.attention_head_size          key_layer = self.key(hidden_states).view(*new_shape).transp...

[View in documentation](modeling_vit_msn.py_docs.md)

### `last_hidden_state`

Occurrences: 5

Context: ...le(hidden_states)          return BaseModelOutput(last_hidden_state=hidden_states)   @auto_docstring class ViTMSNPreT...

[View in documentation](modeling_vit_msn.py_docs.md)

### `last_hidden_states`

Occurrences: 1

Context: ...    ...     outputs = model(**inputs)         >>> last_hidden_states = outputs.last_hidden_state         ```"""       ...

[View in documentation](modeling_vit_msn.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ... torch.Tensor) -> BaseModelOutput:         for i, layer_module in enumerate(self.layer):             hidden_stat...

[View in documentation](modeling_vit_msn.py_docs.md)

### `layer_norm_eps`

Occurrences: 3

Context: ...ore = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.layernorm_after = nn.LayerNorm(conf...

[View in documentation](modeling_vit_msn.py_docs.md)

### `layer_output`

Occurrences: 6

Context: ...norm is also applied after self-attention         layer_output = self.layernorm_after(hidden_states)         lay...

[View in documentation](modeling_vit_msn.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ...den_size, eps=config.layer_norm_eps)         self.layernorm_after = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_vit_msn.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ...  self.output = ViTMSNOutput(config)         self.layernorm_before = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_vit_msn.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(labels, logits, self.config, **kwargs)          r...

[View in documentation](modeling_vit_msn.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...g: ViTMSNConfig     base_model_prefix = "vit"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_vit_msn.py_docs.md)

### `manual_seed`

Occurrences: 1

Context: ...ge         >>> import requests          >>> torch.manual_seed(2)  # doctest: +IGNORE_RESULT          >>> url = ...

[View in documentation](modeling_vit_msn.py_docs.md)

### `mask_token`

Occurrences: 4

Context: ...rch.zeros(1, 1, config.hidden_size))         self.mask_token = nn.Parameter(torch.zeros(1, 1, config.hidden_si...

[View in documentation](modeling_vit_msn.py_docs.md)

### `mask_tokens`

Occurrences: 4

Context: ...     seq_length = embeddings.shape[1]             mask_tokens = self.mask_token.expand(batch_size, seq_length, ...

[View in documentation](modeling_vit_msn.py_docs.md)

### `modeling_bert`

Occurrences: 1

Context: ...beddings   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forwa...

[View in documentation](modeling_vit_msn.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_vit_msn.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ImageClassifierOutput fro...

[View in documentation](modeling_vit_msn.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...rt BaseModelOutput, ImageClassifierOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_vit_msn.py_docs.md)

### `modeling_vit`

Occurrences: 9

Context: ...config      # Copied from transformers.models.vit.modeling_vit.ViTEmbeddings.interpolate_pos_encoding     def in...

[View in documentation](modeling_vit_msn.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...aining else self.dropout_prob,         )          new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_vit_msn.py_docs.md)

### `new_height`

Occurrences: 2

Context: ... 1:]          dim = embeddings.shape[-1]          new_height = height // self.patch_size         new_width = w...

[View in documentation](modeling_vit_msn.py_docs.md)

### `new_shape`

Occurrences: 4

Context: ...      batch_size = hidden_states.shape[0]         new_shape = batch_size, -1, self.num_attention_heads, self....

[View in documentation](modeling_vit_msn.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...   new_height = height // self.patch_size         new_width = width // self.patch_size          sqrt_num_posi...

[View in documentation](modeling_vit_msn.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ... # when creating pre-training scripts.     @torch.no_grad()     def _init_weights(self, module: Union[nn.Li...

[View in documentation](modeling_vit_msn.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_vit_msn.py_docs.md)

### `num_channels`

Occurrences: 12

Context: ...False,     ) -> torch.Tensor:         batch_size, num_channels, height, width = pixel_values.shape         embed...

[View in documentation](modeling_vit_msn.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...leList([ViTMSNLayer(config) for _ in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modeling_vit_msn.py_docs.md)

### `num_labels`

Occurrences: 4

Context: ...e:         super().__init__(config)          self.num_labels = config.num_labels         self.vit = ViTMSNMode...

[View in documentation](modeling_vit_msn.py_docs.md)

### `num_patches`

Occurrences: 9

Context: ...mbeddings = ViTMSNPatchEmbeddings(config)         num_patches = self.patch_embeddings.num_patches         self....

[View in documentation](modeling_vit_msn.py_docs.md)

### `num_positions`

Occurrences: 3

Context: ...    num_patches = embeddings.shape[1] - 1         num_positions = self.position_embeddings.shape[1] - 1          ...

[View in documentation](modeling_vit_msn.py_docs.md)

### `patch_embeddings`

Occurrences: 4

Context: ...n_size)) if use_mask_token else None         self.patch_embeddings = ViTMSNPatchEmbeddings(config)         num_patch...

[View in documentation](modeling_vit_msn.py_docs.md)

### `patch_pos_embed`

Occurrences: 10

Context: ...s_embed = self.position_embeddings[:, :1]         patch_pos_embed = self.position_embeddings[:, 1:]          dim = ...

[View in documentation](modeling_vit_msn.py_docs.md)

### `patch_size`

Occurrences: 17

Context: ....Dropout(config.hidden_dropout_prob)         self.patch_size = config.patch_size         self.config = config ...

[View in documentation](modeling_vit_msn.py_docs.md)

### `pixel_values`

Occurrences: 14

Context: ...), dim=1)      def forward(         self,         pixel_values: torch.Tensor,         bool_masked_pos: Optional[...

[View in documentation](modeling_vit_msn.py_docs.md)

### `position_embeddings`

Occurrences: 7

Context: ... = self.patch_embeddings.num_patches         self.position_embeddings = nn.Parameter(torch.zeros(1, num_patches + 1, co...

[View in documentation](modeling_vit_msn.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self) -> ViTMSNPa...

[View in documentation](modeling_vit_msn.py_docs.md)

### `predicted_label`

Occurrences: 2

Context: ...icts one of the 1000 ImageNet classes         >>> predicted_label = logits.argmax(-1).item()         >>> print(mode...

[View in documentation](modeling_vit_msn.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_vit_msn.py_docs.md)

### `qkv_bias`

Occurrences: 3

Context: ...nfig.hidden_size, self.all_head_size, bias=config.qkv_bias)         self.key = nn.Linear(config.hidden_size,...

[View in documentation](modeling_vit_msn.py_docs.md)

### `query_layer`

Occurrences: 2

Context: ..._states).view(*new_shape).transpose(1, 2)         query_layer = self.query(hidden_states).view(*new_shape).tran...

[View in documentation](modeling_vit_msn.py_docs.md)

### `requests`

Occurrences: 4

Context: ...     >>> from PIL import Image         >>> import requests          >>> url = "http://images.cocodataset.org...

[View in documentation](modeling_vit_msn.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...       >>> inputs = image_processor(images=image, return_tensors="pt")         >>> with torch.no_grad():         ....

[View in documentation](modeling_vit_msn.py_docs.md)

### `self_attn_output`

Occurrences: 2

Context: ...en_states: torch.Tensor) -> torch.Tensor:         self_attn_output, _ = self.attention(hidden_states)         output...

[View in documentation](modeling_vit_msn.py_docs.md)

### `seq_len_dim`

Occurrences: 1

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = ViTMSNAttention(conf...

[View in documentation](modeling_vit_msn.py_docs.md)

### `seq_length`

Occurrences: 3

Context: ...      if bool_masked_pos is not None:             seq_length = embeddings.shape[1]             mask_tokens = s...

[View in documentation](modeling_vit_msn.py_docs.md)

### `sequence_output`

Occurrences: 6

Context: ...elOutput = self.encoder(embedding_output)         sequence_output = encoder_outputs.last_hidden_state         seque...

[View in documentation](modeling_vit_msn.py_docs.md)

### `sqrt_num_positions`

Occurrences: 3

Context: ...    new_width = width // self.patch_size          sqrt_num_positions = torch_int(num_positions**0.5)         patch_pos...

[View in documentation](modeling_vit_msn.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = True     _no_split_modules = ["ViTMSNAttention"...

[View in documentation](modeling_vit_msn.py_docs.md)

### `tie_last_hidden_states`

Occurrences: 1

Context: ...eddings.patch_embeddings      @check_model_inputs(tie_last_hidden_states=False)     @auto_docstring     def forward(      ...

[View in documentation](modeling_vit_msn.py_docs.md)

### `torch`

Occurrences: 49

Context: ...llable from typing import Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_vit_msn.py_docs.md)

### `torch_int`

Occurrences: 2

Context: ...port TransformersKwargs, auto_docstring, logging, torch_int from ...utils.generic import can_return_tuple, ch...

[View in documentation](modeling_vit_msn.py_docs.md)

### `transformers`

Occurrences: 12

Context: ...e         self.config = config      # Copied from transformers.models.vit.modeling_vit.ViTEmbeddings.interpolate...

[View in documentation](modeling_vit_msn.py_docs.md)

### `transformers.models.bert.modeling_bert.eager_attention_forward`

Occurrences: 1

Context: ...e(1, 2)         return embeddings   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_vit_msn.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTAttention`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.vit.modeling_vit.ViTAttention with ViT->ViTMSN class ViTMSNAttention(nn.Module)...

[View in documentation](modeling_vit_msn.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTEmbeddings.interpolate_pos_encoding`

Occurrences: 1

Context: ...e         self.config = config      # Copied from transformers.models.vit.modeling_vit.ViTEmbeddings.interpolate_pos_encoding     def interpolate_pos_encoding(self, embeddings...

[View in documentation](modeling_vit_msn.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTEncoder`

Occurrences: 1

Context: ...tes)          return layer_output   # Copied from transformers.models.vit.modeling_vit.ViTEncoder with ViT->ViTMSN class ViTMSNEncoder(nn.Module): ...

[View in documentation](modeling_vit_msn.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTIntermediate`

Occurrences: 1

Context: ...den_states)         return output   # Copied from transformers.models.vit.modeling_vit.ViTIntermediate with ViT->ViTMSN class ViTMSNIntermediate(nn.Modu...

[View in documentation](modeling_vit_msn.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTLayer`

Occurrences: 1

Context: ...nsor         return hidden_states   # Copied from transformers.models.vit.modeling_vit.ViTLayer with ViT->ViTMSN, VIT->VITMSN class ViTMSNLayer(G...

[View in documentation](modeling_vit_msn.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTOutput`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.vit.modeling_vit.ViTOutput with ViT->ViTMSN class ViTMSNOutput(nn.Module):  ...

[View in documentation](modeling_vit_msn.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTPatchEmbeddings`

Occurrences: 1

Context: ...dings)          return embeddings   # Copied from transformers.models.vit.modeling_vit.ViTPatchEmbeddings with ViT->ViTMSN class ViTMSNPatchEmbeddings(nn.M...

[View in documentation](modeling_vit_msn.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTSelfAttention`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.vit.modeling_vit.ViTSelfAttention with ViT->ViTMSN class ViTMSNSelfAttention(nn.Mod...

[View in documentation](modeling_vit_msn.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTSelfOutput`

Occurrences: 1

Context: ...rn context_layer, attention_probs   # Copied from transformers.models.vit.modeling_vit.ViTSelfOutput with ViT->ViTMSN class ViTMSNSelfOutput(nn.Module...

[View in documentation](modeling_vit_msn.py_docs.md)

### `turns`

Occurrences: 1

Context: ...atchEmbeddings(nn.Module):     """     This class turns `pixel_values` of shape `(batch_size, num_channel...

[View in documentation](modeling_vit_msn.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...             mask = bool_masked_pos.unsqueeze(-1).type_as(mask_tokens)             embeddings = embeddings ...

[View in documentation](modeling_vit_msn.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ons.abc from collections.abc import Callable from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_vit_msn.py_docs.md)

### `use_mask_token`

Occurrences: 6

Context: ..."""      def __init__(self, config: ViTMSNConfig, use_mask_token: bool = False) -> None:         super().__init__(...

[View in documentation](modeling_vit_msn.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ..._states).view(*new_shape).transpose(1, 2)         value_layer = self.value(hidden_states).view(*new_shape).tran...

[View in documentation](modeling_vit_msn.py_docs.md)

### `vision_transformer`

Occurrences: 2

Context: ...ino/blob/de9ee3df6cf39fac952ab558447af1fa1365362a/vision_transformer.py#L174-L194, and         - https://github.com/fa...

[View in documentation](modeling_vit_msn.py_docs.md)

