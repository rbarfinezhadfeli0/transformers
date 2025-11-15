# Keywords: modeling_lfm2_vl.py

**File**: `src/transformers/models/lfm2_vl/modeling_lfm2_vl.py`
**Keywords extracted**: 127

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ... from torch import nn  from ...activations import ACT2FN from ...cache_utils import Cache from ...generati...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `AutoModel`

Occurrences: 3

Context: ...to_docstring, can_return_tuple from ..auto import AutoModel from .configuration_lfm2_vl import Lfm2VlConfig  ...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `AutoModelForImageTextToText`

Occurrences: 2

Context: ...      >>> from transformers import AutoProcessor, AutoModelForImageTextToText         >>> from transformers.image_utils import ...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...ort requests         >>> from transformers import AutoProcessor, AutoModelForImageTextToText         >>> from tra...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 2

Context: ...t GenerationMixin from ...modeling_outputs import BaseModelOutputWithPast, ModelOutput from ...modeling_utils import PreTra...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `Cache`

Occurrences: 8

Context: ...ivations import ACT2FN from ...cache_utils import Cache from ...generation import GenerationMixin from .....

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `FloatTensor`

Occurrences: 22

Context: ...tWithPast(ModelOutput):     r"""     loss (`torch.FloatTensor` of shape `(1,)`, *optional*, returned when `labe...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ache_utils import Cache from ...generation import GenerationMixin from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # coding=utf-8 # Copyright 2025 the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `Image`

Occurrences: 3

Context: ...           image_features (`list[torch.Tensor]`): Image feature tensor of shape `(num_images, image_lengt...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ...ig.downsample_factor         self.layer_norm = nn.LayerNorm(in_channels)         self.linear_1 = nn.Linear(  ...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `Lfm2VlCausalLMOutputWithPast`

Occurrences: 3

Context: ...odel (or autoregressive) outputs.     """ ) class Lfm2VlCausalLMOutputWithPast(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `Lfm2VlConfig`

Occurrences: 5

Context: ...port AutoModel from .configuration_lfm2_vl import Lfm2VlConfig   class Lfm2VlMultiModalProjector(nn.Module):    ...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `Lfm2VlForConditionalGeneration`

Occurrences: 2

Context: ...on backbone and a language model.     """ ) class Lfm2VlForConditionalGeneration(Lfm2VlPreTrainedModel, GenerationMixin):     _che...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `Lfm2VlModel`

Occurrences: 3

Context: ...without a language modeling head.     """ ) class Lfm2VlModel(Lfm2VlPreTrainedModel):     _checkpoint_conversio...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `Lfm2VlModelOutputWithPast`

Occurrences: 3

Context: ...ith hidden states and attentions.     """ ) class Lfm2VlModelOutputWithPast(BaseModelOutputWithPast):     r"""     past_key_v...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `Lfm2VlMultiModalProjector`

Occurrences: 2

Context: ...configuration_lfm2_vl import Lfm2VlConfig   class Lfm2VlMultiModalProjector(nn.Module):     def __init__(self, config: Lfm2Vl...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `Lfm2VlPreTrainedModel`

Occurrences: 4

Context: ...     return hidden_states   @auto_docstring class Lfm2VlPreTrainedModel(PreTrainedModel):     config: Lfm2VlConfig     in...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `LongTensor`

Occurrences: 9

Context: ..._placeholder_mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTensor, image_features...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ....modeling_outputs import BaseModelOutputWithPast, ModelOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `Optional`

Occurrences: 29

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...thPast, ModelOutput from ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...ing head (scores for each vocabulary token before SoftMax).     past_key_values (`Cache`, *optional*, retur...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `TransformersKwargs`

Occurrences: 3

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from ..auto imp...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...t PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...el() != image_features.numel():             raise ValueError(                 f"Image features and image token...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...ass Lfm2VlMultiModalProjector(nn.Module):     def __init__(self, config: Lfm2VlConfig):         super().__in...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...te(         ...     conversation,         ...     add_generation_prompt=True,         ...     tokenize=True,         ... ...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ... },         ... ]          >>> inputs = processor.apply_chat_template(         ...     conversation,         ...     ad...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `attention_mask`

Occurrences: 9

Context: ...t_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `auto_docstring`

Occurrences: 7

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from ..auto import AutoModel fr...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...= True     _supports_attention_backend = True     base_model_prefix = "model"   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...*inputs, max_new_tokens=45)         >>> processor.batch_decode(outputs, skip_special_tokens=True)[0]         'Th...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `batch_size`

Occurrences: 15

Context: ...uffle(self, hidden_states: torch.Tensor):         batch_size, width, height, channels = hidden_states.size()  ...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `cache_position`

Occurrences: 10

Context: ...        use_cache: Optional[bool] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `cache_utils`

Occurrences: 3

Context: ...ort nn  from ...activations import ACT2FN from ...cache_utils import Cache from ...generation import Generation...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple from ..auto import AutoModel from .configuration_...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `custom_intro`

Occurrences: 4

Context: ...refix = "model"   @dataclass @auto_docstring(     custom_intro="""     Base class for Lfm2Vl causal language mod...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...tions under the License.  from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `downsample_factor`

Occurrences: 2

Context: ...nels = config.vision_config.hidden_size * (config.downsample_factor**2)         self.factor = config.downsample_facto...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...ature tensor of shape `(num_images, image_length, embed_dim)`).         """         image_outputs = self.visi...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...s_keys = {"lm_head.weight": "model.language_model.embed_tokens.weight"}      def __init__(self, config: Lfm2VlCo...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `expand_as`

Occurrences: 1

Context: ...ial_image_mask = special_image_mask.unsqueeze(-1).expand_as(inputs_embeds).to(inputs_embeds.device)         n...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `feature_org_h`

Occurrences: 2

Context: ... reshape to original height and width             feature_org_h, feature_org_w = spatial_shapes[img_idx]         ...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `feature_org_w`

Occurrences: 2

Context: ...ginal height and width             feature_org_h, feature_org_w = spatial_shapes[img_idx]             feature = f...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `forward`

Occurrences: 4

Context: ...   bias=config.projector_bias,         )      def forward(self, image_features: torch.Tensor):         imag...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `from`

Occurrences: 19

Context: ...#           This file was automatically generated from src/transformers/models/lfm2_vl/modular_lfm2_vl.p...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `from_config`

Occurrences: 2

Context: ...t__(config)         self.vision_tower = AutoModel.from_config(config.vision_config)          self.multi_modal_p...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...          >>> model = AutoModelForImageTextToText.from_pretrained(         ...     "LiquidAI/LFM2-VL-1.6B",        ...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `get_decoder`

Occurrences: 3

Context: ...):         self.language_model = decoder      def get_decoder(self):         return self.language_model      de...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `get_image_features`

Occurrences: 4

Context: ...elf):         return self.language_model      def get_image_features(         self,         pixel_values: torch.FloatT...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `get_input_embeddings`

Occurrences: 6

Context: ...ig.text_config)         self.post_init()      def get_input_embeddings(self):         return self.language_model.get_inp...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...  self.model.set_input_embeddings(value)      def get_output_embeddings(self) -> nn.Module:         return self.lm_head  ...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `get_placeholder_mask`

Occurrences: 2

Context: ...mbedding)          return image_features      def get_placeholder_mask(         self, input_ids: torch.LongTensor, input...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...it__()         in_channels = config.vision_config.hidden_size * (config.downsample_factor**2)         self.fact...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `hidden_states`

Occurrences: 24

Context: ...eatures = self.layer_norm(image_features)         hidden_states = self.linear_1(image_features)         hidden_st...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `image_features`

Occurrences: 20

Context: ....projector_bias,         )      def forward(self, image_features: torch.Tensor):         image_features = self.pix...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `image_hidden_states`

Occurrences: 9

Context: ...lues` input) to speed up sequential decoding.     image_hidden_states (`torch.FloatTensor`, *optional*):         A `tor...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `image_length`

Occurrences: 1

Context: ...r]`): Image feature tensor of shape `(num_images, image_length, embed_dim)`).         """         image_outputs ...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `image_outputs`

Occurrences: 3

Context: ..., image_length, embed_dim)`).         """         image_outputs = self.vision_tower(             pixel_values=pix...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `image_token_id`

Occurrences: 2

Context: ...dings()(                 torch.tensor(self.config.image_token_id, dtype=torch.long, device=inputs_embeds.device)  ...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...lForImageTextToText         >>> from transformers.image_utils import load_image          >>> model = AutoModelF...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `img_embedding`

Occurrences: 5

Context: ...   # project the image representation             img_embedding = self.multi_modal_projector(feature)            ...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `img_feature_lengths`

Occurrences: 2

Context: ...ention_mask,         ).last_hidden_state          img_feature_lengths = pixel_attention_mask.sum(dim=1)         image_f...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `img_idx`

Occurrences: 4

Context: ...m(dim=1)         image_features = []          for img_idx in range(image_outputs.size(0)):             feat...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `in_channels`

Occurrences: 3

Context: ...Lfm2VlConfig):         super().__init__()         in_channels = config.vision_config.hidden_size * (config.down...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `input_ids`

Occurrences: 16

Context: ...ures      def get_placeholder_mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTens...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...el(PreTrainedModel):     config: Lfm2VlConfig     input_modalities = ["image", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `inputs_embeds`

Occurrences: 26

Context: ..._mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTensor, image_features: torch.FloatTe...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `kv_cache`

Occurrences: 2

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidden-states (k...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `language_model`

Occurrences: 9

Context: ... = Lfm2VlMultiModalProjector(config)         self.language_model = AutoModel.from_config(config.text_config)      ...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...el_attention_mask=pixel_attention_mask,         ).last_hidden_state          img_feature_lengths = pixel_attention_ma...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ...lf.factor = config.downsample_factor         self.layer_norm = nn.LayerNorm(in_channels)         self.linear_1...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `lm_head`

Occurrences: 4

Context: ...onversion_mapping = {}     _tied_weights_keys = {"lm_head.weight": "model.language_model.embed_tokens.weigh...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `load_image`

Occurrences: 2

Context: ...         >>> from transformers.image_utils import load_image          >>> model = AutoModelForImageTextToText....

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `logits_to_keep`

Occurrences: 7

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(                 logits=logits,                 l...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `masked_scatter`

Occurrences: 1

Context: ...      )             inputs_embeds = inputs_embeds.masked_scatter(special_image_mask, image_features)          outp...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...te         >>> outputs = model.generate(**inputs, max_new_tokens=45)         >>> processor.batch_decode(outputs, s...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `model_inputs`

Occurrences: 3

Context: ...ant to forward image inputs to the model          model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_outputs import BaseModelOutputWithPast, ModelOutput from ...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...port BaseModelOutputWithPast, ModelOutput from ...modeling_utils import PreTrainedModel from ...processing_utils i...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `multi_modal_projector`

Occurrences: 4

Context: ...l.from_config(config.vision_config)          self.multi_modal_projector = Lfm2VlMultiModalProjector(config)         self....

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `n_image_features`

Occurrences: 2

Context: ...s(inputs_embeds).to(inputs_embeds.device)         n_image_features = image_features.shape[0]         if inputs_embed...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `n_image_tokens`

Occurrences: 2

Context: ... input_ids == self.config.image_token_id          n_image_tokens = special_image_mask.sum()         special_image_...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `num_images`

Occurrences: 3

Context: ...      A `torch.FloatTensor` of size `(batch_size, num_images, sequence_length, hidden_size)`.         image_hi...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `past_key_values`

Occurrences: 19

Context: ...ointing = True     _skip_keys_device_placement = "past_key_values"      _supports_flash_attn = True     _supports_s...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `pixel_attention_mask`

Occurrences: 16

Context: ...or,         spatial_shapes: torch.Tensor,         pixel_attention_mask: torch.Tensor,         **kwargs,     ) -> list[to...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `pixel_unshuffle`

Occurrences: 2

Context: ...res: torch.Tensor):         image_features = self.pixel_unshuffle(image_features)         image_features = self.lay...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `pixel_values`

Occurrences: 19

Context: ...    def get_image_features(         self,         pixel_values: torch.FloatTensor,         spatial_shapes: torch...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `position_ids`

Occurrences: 6

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         pixel...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...odel.from_config(config.text_config)         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...s=outputs.image_hidden_states,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `projector_bias`

Occurrences: 2

Context: ...ig.projector_hidden_size,             bias=config.projector_bias,         )         self.act = ACT2FN[config.proje...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `projector_hidden_act`

Occurrences: 1

Context: ..._bias,         )         self.act = ACT2FN[config.projector_hidden_act]         self.linear_2 = nn.Linear(             c...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `projector_hidden_size`

Occurrences: 2

Context: ...near(             in_channels,             config.projector_hidden_size,             bias=config.projector_bias,         ...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `requests`

Occurrences: 1

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import AutoProcesso...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...e,         ...     tokenize=True,         ...     return_dict=True,         ...     return_tensors="pt"        ...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...        ...     return_dict=True,         ...     return_tensors="pt"         ... )          >>> # Generate       ...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `sequence_length`

Occurrences: 4

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores ...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `set_decoder`

Occurrences: 3

Context: ...nguage_model.set_input_embeddings(value)      def set_decoder(self, decoder):         self.language_model = dec...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `set_input_embeddings`

Occurrences: 4

Context: ...lf.language_model.get_input_embeddings()      def set_input_embeddings(self, value):         self.language_model.set_inp...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...s=45)         >>> processor.batch_decode(outputs, skip_special_tokens=True)[0]         'This image depicts a vibrant st...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `spatial_shapes`

Occurrences: 16

Context: ...         pixel_values: torch.FloatTensor,         spatial_shapes: torch.Tensor,         pixel_attention_mask: torc...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `special_image_mask`

Occurrences: 11

Context: ...    """         if input_ids is None:             special_image_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...nfig     input_modalities = ["image", "text"]     supports_gradient_checkpointing = True     _skip_keys_device_placement = "past_ke...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `text_config`

Occurrences: 5

Context: ... config.projector_hidden_size,             config.text_config.hidden_size,             bias=config.projector_bi...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `torch`

Occurrences: 57

Context: ...aclass from typing import Optional, Union  import torch from torch import nn  from ...activations import ...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...   This file was automatically generated from src/transformers/models/lfm2_vl/modular_lfm2_vl.py. #             ...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...sor, AutoModelForImageTextToText         >>> from transformers.image_utils import load_image          >>> model = AutoModelF...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `typing`

Occurrences: 1

Context: ... License.  from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `use_cache`

Occurrences: 10

Context: ...t_key_values (`Cache`, *optional*, returned when `use_cache=True` is passed or when `config.use_cache=True`):...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `vision_config`

Occurrences: 2

Context: ...  super().__init__()         in_channels = config.vision_config.hidden_size * (config.downsample_factor**2)      ...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `vision_tower`

Occurrences: 4

Context: ...g):         super().__init__(config)         self.vision_tower = AutoModel.from_config(config.vision_config)    ...

[View in documentation](modeling_lfm2_vl.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...r` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores of the language mod...

[View in documentation](modeling_lfm2_vl.py_docs.md)

