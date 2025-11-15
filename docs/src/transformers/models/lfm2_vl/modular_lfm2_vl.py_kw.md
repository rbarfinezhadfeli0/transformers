# Keywords: modular_lfm2_vl.py

**File**: `src/transformers/models/lfm2_vl/modular_lfm2_vl.py`
**Keywords extracted**: 107

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ... from torch import nn  from ...activations import ACT2FN from ...cache_utils import Cache from ...processi...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `AutoModelForImageTextToText`

Occurrences: 2

Context: ...      >>> from transformers import AutoProcessor, AutoModelForImageTextToText         >>> from transformers.image_utils import ...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...ort requests         >>> from transformers import AutoProcessor, AutoModelForImageTextToText         >>> from tra...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `Cache`

Occurrences: 3

Context: ...ivations import ACT2FN from ...cache_utils import Cache from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `FloatTensor`

Occurrences: 10

Context: ...atures(         self,         pixel_values: torch.FloatTensor,         spatial_shapes: torch.Tensor,         pi...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `Image`

Occurrences: 3

Context: ...           image_features (`list[torch.Tensor]`): Image feature tensor of shape `(num_images, image_lengt...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ...ig.downsample_factor         self.layer_norm = nn.LayerNorm(in_channels)         self.linear_1 = nn.Linear(  ...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `Lfm2VlCausalLMOutputWithPast`

Occurrences: 3

Context: ...h = False     base_model_prefix = "model"   class Lfm2VlCausalLMOutputWithPast(LlavaCausalLMOutputWithPast):     pass   class Lf...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `Lfm2VlConfig`

Occurrences: 3

Context: ...rainedModel, ) from .configuration_lfm2_vl import Lfm2VlConfig   logger = logging.get_logger(__name__)   class L...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `Lfm2VlForConditionalGeneration`

Occurrences: 2

Context: ...l_values is not None else None,         )   class Lfm2VlForConditionalGeneration(LlavaForConditionalGeneration):     _checkpoint_c...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `Lfm2VlModel`

Occurrences: 2

Context: ...hPast(LlavaModelOutputWithPast):     pass   class Lfm2VlModel(LlavaModel):     _checkpoint_conversion_mapping =...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `Lfm2VlModelOutputWithPast`

Occurrences: 3

Context: ...st(LlavaCausalLMOutputWithPast):     pass   class Lfm2VlModelOutputWithPast(LlavaModelOutputWithPast):     pass   class Lfm2V...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `Lfm2VlMultiModalProjector`

Occurrences: 1

Context: ...g   logger = logging.get_logger(__name__)   class Lfm2VlMultiModalProjector(nn.Module):     def __init__(self, config: Lfm2Vl...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `Lfm2VlPreTrainedModel`

Occurrences: 2

Context: ...(0, 2, 1, 3)         return hidden_states   class Lfm2VlPreTrainedModel(LlavaPreTrainedModel):     _can_compile_fullgraph...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `LlavaForConditionalGeneration`

Occurrences: 2

Context: ...ava import (     LlavaCausalLMOutputWithPast,     LlavaForConditionalGeneration,     LlavaModel,     LlavaModelOutputWithPast,   ...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `LlavaModel`

Occurrences: 2

Context: ...tWithPast,     LlavaForConditionalGeneration,     LlavaModel,     LlavaModelOutputWithPast,     LlavaPreTraine...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `LlavaModelOutputWithPast`

Occurrences: 2

Context: ...lavaForConditionalGeneration,     LlavaModel,     LlavaModelOutputWithPast,     LlavaPreTrainedModel, ) from .configuration_...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `LlavaPreTrainedModel`

Occurrences: 2

Context: ...    LlavaModel,     LlavaModelOutputWithPast,     LlavaPreTrainedModel, ) from .configuration_lfm2_vl import Lfm2VlConfi...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `LongTensor`

Occurrences: 9

Context: ..._placeholder_mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTensor, image_features...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `Optional`

Occurrences: 22

Context: ... """PyTorch Lfm2-VL model."""  from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modular_lfm2_vl.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Lfm2-VL model."""  from typing import Optional, U...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `TransformersKwargs`

Occurrences: 3

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ....

[View in documentation](modular_lfm2_vl.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...tils import Cache from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...el() != image_features.numel():             raise ValueError(                 f"Image features and image token...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...ass Lfm2VlMultiModalProjector(nn.Module):     def __init__(self, config: Lfm2VlConfig):         super().__in...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...te(         ...     conversation,         ...     add_generation_prompt=True,         ...     tokenize=True,         ... ...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ... },         ... ]          >>> inputs = processor.apply_chat_template(         ...     conversation,         ...     ad...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `attention_mask`

Occurrences: 6

Context: ...t_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `auto_docstring`

Occurrences: 2

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ..llava.modeling_...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...nedModel):     _can_compile_fullgraph = False     base_model_prefix = "model"   class Lfm2VlCausalLMOutputWithPast(Ll...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...*inputs, max_new_tokens=45)         >>> processor.batch_decode(outputs, skip_special_tokens=True)[0]         'Th...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `batch_size`

Occurrences: 12

Context: ...uffle(self, hidden_states: torch.Tensor):         batch_size, width, height, channels = hidden_states.size()  ...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `cache_position`

Occurrences: 6

Context: ...        use_cache: Optional[bool] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...ort nn  from ...activations import ACT2FN from ...cache_utils import Cache from ...processing_utils import Unpa...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ..llava.modeling_llava import (    ...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `downsample_factor`

Occurrences: 2

Context: ...nels = config.vision_config.hidden_size * (config.downsample_factor**2)         self.factor = config.downsample_facto...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...ature tensor of shape `(num_images, image_length, embed_dim)`).         """         image_outputs = self.visi...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `expand_as`

Occurrences: 1

Context: ...ial_image_mask = special_image_mask.unsqueeze(-1).expand_as(inputs_embeds).to(inputs_embeds.device)         n...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `feature_org_h`

Occurrences: 2

Context: ... reshape to original height and width             feature_org_h, feature_org_w = spatial_shapes[img_idx]         ...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `feature_org_w`

Occurrences: 2

Context: ...ginal height and width             feature_org_h, feature_org_w = spatial_shapes[img_idx]             feature = f...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `forward`

Occurrences: 3

Context: ...   bias=config.projector_bias,         )      def forward(self, image_features: torch.Tensor):         imag...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...          >>> model = AutoModelForImageTextToText.from_pretrained(         ...     "LiquidAI/LFM2-VL-1.6B",        ...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `get_image_features`

Occurrences: 4

Context: ...onfig):         super().__init__(config)      def get_image_features(         self,         pixel_values: torch.FloatT...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...       special_image_mask = inputs_embeds == self.get_input_embeddings()(                 torch.tensor(self.config.image...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...on_lfm2_vl import Lfm2VlConfig   logger = logging.get_logger(__name__)   class Lfm2VlMultiModalProjector(nn.Mo...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `get_placeholder_mask`

Occurrences: 2

Context: ...mbedding)          return image_features      def get_placeholder_mask(         self, input_ids: torch.LongTensor, input...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...it__()         in_channels = config.vision_config.hidden_size * (config.downsample_factor**2)         self.fact...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `hidden_states`

Occurrences: 23

Context: ...eatures = self.layer_norm(image_features)         hidden_states = self.linear_1(image_features)         hidden_st...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `image_features`

Occurrences: 20

Context: ....projector_bias,         )      def forward(self, image_features: torch.Tensor):         image_features = self.pix...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `image_hidden_states`

Occurrences: 3

Context: ...       attentions=outputs.attentions,             image_hidden_states=image_features if pixel_values is not None else N...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `image_length`

Occurrences: 1

Context: ...r]`): Image feature tensor of shape `(num_images, image_length, embed_dim)`).         """         image_outputs ...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `image_outputs`

Occurrences: 3

Context: ..., image_length, embed_dim)`).         """         image_outputs = self.vision_tower(             pixel_values=pix...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `image_token_id`

Occurrences: 2

Context: ...dings()(                 torch.tensor(self.config.image_token_id, dtype=torch.long, device=inputs_embeds.device)  ...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...lForImageTextToText         >>> from transformers.image_utils import load_image          >>> model = AutoModelF...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `img_embedding`

Occurrences: 5

Context: ...   # project the image representation             img_embedding = self.multi_modal_projector(feature)            ...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `img_feature_lengths`

Occurrences: 2

Context: ...ention_mask,         ).last_hidden_state          img_feature_lengths = pixel_attention_mask.sum(dim=1)         image_f...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `img_idx`

Occurrences: 4

Context: ...m(dim=1)         image_features = []          for img_idx in range(image_outputs.size(0)):             feat...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `in_channels`

Occurrences: 3

Context: ...Lfm2VlConfig):         super().__init__()         in_channels = config.vision_config.hidden_size * (config.down...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `input_ids`

Occurrences: 14

Context: ...ures      def get_placeholder_mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTens...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `inputs_embeds`

Occurrences: 23

Context: ..._mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTensor, image_features: torch.FloatTe...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `language_model`

Occurrences: 1

Context: ...age_mask, image_features)          outputs = self.language_model(             attention_mask=attention_mask,      ...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...el_attention_mask=pixel_attention_mask,         ).last_hidden_state          img_feature_lengths = pixel_attention_ma...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ...lf.factor = config.downsample_factor         self.layer_norm = nn.LayerNorm(in_channels)         self.linear_1...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...p, int) else logits_to_keep         logits = self.lm_head(hidden_states[:, slice_indices, :])          loss...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `load_image`

Occurrences: 2

Context: ...         >>> from transformers.image_utils import load_image          >>> model = AutoModelForImageTextToText....

[View in documentation](modular_lfm2_vl.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(                 logits=logits,                 l...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `masked_scatter`

Occurrences: 1

Context: ...      )             inputs_embeds = inputs_embeds.masked_scatter(special_image_mask, image_features)          outp...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...te         >>> outputs = model.generate(**inputs, max_new_tokens=45)         >>> processor.batch_decode(outputs, s...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `modeling_llava`

Occurrences: 1

Context: ...docstring, can_return_tuple, logging from ..llava.modeling_llava import (     LlavaCausalLMOutputWithPast,     Lla...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `multi_modal_projector`

Occurrences: 1

Context: ...e representation             img_embedding = self.multi_modal_projector(feature)              # flatten here to handle va...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `n_image_features`

Occurrences: 2

Context: ...s(inputs_embeds).to(inputs_embeds.device)         n_image_features = image_features.shape[0]         if inputs_embed...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `n_image_tokens`

Occurrences: 2

Context: ... input_ids == self.config.image_token_id          n_image_tokens = special_image_mask.sum()         special_image_...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `num_images`

Occurrences: 1

Context: ...[torch.Tensor]`): Image feature tensor of shape `(num_images, image_length, embed_dim)`).         """         ...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `past_key_values`

Occurrences: 10

Context: ...tion_mask: Optional[torch.Tensor] = None,         past_key_values: Optional[Cache] = None,         inputs_embeds: O...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `pixel_attention_mask`

Occurrences: 16

Context: ...or,         spatial_shapes: torch.Tensor,         pixel_attention_mask: torch.Tensor,         **kwargs,     ) -> list[to...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `pixel_unshuffle`

Occurrences: 2

Context: ...res: torch.Tensor):         image_features = self.pixel_unshuffle(image_features)         image_features = self.lay...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `pixel_values`

Occurrences: 16

Context: ...    def get_image_features(         self,         pixel_values: torch.FloatTensor,         spatial_shapes: torch...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `position_ids`

Occurrences: 6

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         pixel...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...t ACT2FN from ...cache_utils import Cache from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `projector_bias`

Occurrences: 2

Context: ...ig.projector_hidden_size,             bias=config.projector_bias,         )         self.act = ACT2FN[config.proje...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `projector_hidden_act`

Occurrences: 1

Context: ..._bias,         )         self.act = ACT2FN[config.projector_hidden_act]         self.linear_2 = nn.Linear(             c...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `projector_hidden_size`

Occurrences: 2

Context: ...near(             in_channels,             config.projector_hidden_size,             bias=config.projector_bias,         ...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `requests`

Occurrences: 1

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import AutoProcesso...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...e,         ...     tokenize=True,         ...     return_dict=True,         ...     return_tensors="pt"        ...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...        ...     return_dict=True,         ...     return_tensors="pt"         ... )          >>> # Generate       ...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...s=45)         >>> processor.batch_decode(outputs, skip_special_tokens=True)[0]         'This image depicts a vibrant st...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `spatial_shapes`

Occurrences: 16

Context: ...         pixel_values: torch.FloatTensor,         spatial_shapes: torch.Tensor,         pixel_attention_mask: torc...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `special_image_mask`

Occurrences: 11

Context: ...    """         if input_ids is None:             special_image_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `text_config`

Occurrences: 2

Context: ... config.projector_hidden_size,             config.text_config.hidden_size,             bias=config.projector_bi...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `torch`

Occurrences: 45

Context: ...l."""  from typing import Optional, Union  import torch from torch import nn  from ...activations import ...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...mage         >>> import requests         >>> from transformers import AutoProcessor, AutoModelForImageTextToText...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...sor, AutoModelForImageTextToText         >>> from transformers.image_utils import load_image          >>> model = AutoModelF...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `typing`

Occurrences: 1

Context: ...r the License. """PyTorch Lfm2-VL model."""  from typing import Optional, Union  import torch from torch i...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `use_cache`

Occurrences: 6

Context: ...beds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None,         cache_position: O...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `vision_config`

Occurrences: 1

Context: ...  super().__init__()         in_channels = config.vision_config.hidden_size * (config.downsample_factor**2)      ...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `vision_tower`

Occurrences: 1

Context: ..._dim)`).         """         image_outputs = self.vision_tower(             pixel_values=pixel_values,          ...

[View in documentation](modular_lfm2_vl.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ... should either be in `[0, ...,             config.vocab_size]` or -100 (see `input_ids` docstring). Tokens wit...

[View in documentation](modular_lfm2_vl.py_docs.md)

