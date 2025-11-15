# Keywords: modular_mistral3.py

**File**: `src/transformers/models/mistral3/modular_mistral3.py`
**Keywords extracted**: 111

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ... from torch import nn  from ...activations import ACT2FN from ...cache_utils import Cache from ...processi...

[View in documentation](modular_mistral3.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...ort requests         >>> from transformers import AutoProcessor, Mistral3ForConditionalGeneration          >>> mo...

[View in documentation](modular_mistral3.py_docs.md)

### `Cache`

Occurrences: 3

Context: ...ivations import ACT2FN from ...cache_utils import Cache from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_mistral3.py_docs.md)

### `FloatTensor`

Occurrences: 7

Context: ...atures(         self,         pixel_values: torch.FloatTensor,         image_sizes: torch.Tensor,         visio...

[View in documentation](modular_mistral3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](modular_mistral3.py_docs.md)

### `Image`

Occurrences: 3

Context: ...rns:             image_features (`torch.Tensor`): Image feature tensor of shape `(num_images, image_lengt...

[View in documentation](modular_mistral3.py_docs.md)

### `LlavaForConditionalGeneration`

Occurrences: 2

Context: ...ava import (     LlavaCausalLMOutputWithPast,     LlavaForConditionalGeneration,     LlavaModel,     LlavaModelOutputWithPast,   ...

[View in documentation](modular_mistral3.py_docs.md)

### `LlavaModel`

Occurrences: 2

Context: ...tWithPast,     LlavaForConditionalGeneration,     LlavaModel,     LlavaModelOutputWithPast,     LlavaPreTraine...

[View in documentation](modular_mistral3.py_docs.md)

### `LlavaModelOutputWithPast`

Occurrences: 2

Context: ...lavaForConditionalGeneration,     LlavaModel,     LlavaModelOutputWithPast,     LlavaPreTrainedModel,     TransformersKwargs...

[View in documentation](modular_mistral3.py_docs.md)

### `LlavaPreTrainedModel`

Occurrences: 2

Context: ...    LlavaModel,     LlavaModelOutputWithPast,     LlavaPreTrainedModel,     TransformersKwargs, ) from ..mistral.modelin...

[View in documentation](modular_mistral3.py_docs.md)

### `LongTensor`

Occurrences: 8

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         pixel_values: Optional[torch.Flo...

[View in documentation](modular_mistral3.py_docs.md)

### `Mistral3CausalLMOutputWithPast`

Occurrences: 3

Context: ...dden_states)         return hidden_states   class Mistral3CausalLMOutputWithPast(LlavaCausalLMOutputWithPast):     pass   class Mi...

[View in documentation](modular_mistral3.py_docs.md)

### `Mistral3Config`

Occurrences: 3

Context: ...istralRMSNorm from .configuration_mistral3 import Mistral3Config   logger = logging.get_logger(__name__)   class M...

[View in documentation](modular_mistral3.py_docs.md)

### `Mistral3ForConditionalGeneration`

Occurrences: 4

Context: ...l_values is not None else None,         )   class Mistral3ForConditionalGeneration(LlavaForConditionalGeneration):     def get_image...

[View in documentation](modular_mistral3.py_docs.md)

### `Mistral3Model`

Occurrences: 2

Context: ...inedModel(LlavaPreTrainedModel):     pass   class Mistral3Model(LlavaModel):     def get_image_features(         ...

[View in documentation](modular_mistral3.py_docs.md)

### `Mistral3ModelOutputWithPast`

Occurrences: 3

Context: ...st(LlavaCausalLMOutputWithPast):     pass   class Mistral3ModelOutputWithPast(LlavaModelOutputWithPast):     pass   class Mistr...

[View in documentation](modular_mistral3.py_docs.md)

### `Mistral3MultiModalProjector`

Occurrences: 1

Context: ...e_features)         return image_features   class Mistral3MultiModalProjector(nn.Module):     def __init__(self, config: Mistra...

[View in documentation](modular_mistral3.py_docs.md)

### `Mistral3PatchMerger`

Occurrences: 2

Context: ...Mistral3RMSNorm(MistralRMSNorm):     pass   class Mistral3PatchMerger(nn.Module):     """     Learned merging of spatia...

[View in documentation](modular_mistral3.py_docs.md)

### `Mistral3PreTrainedModel`

Occurrences: 2

Context: ...hPast(LlavaModelOutputWithPast):     pass   class Mistral3PreTrainedModel(LlavaPreTrainedModel):     pass   class Mistral3M...

[View in documentation](modular_mistral3.py_docs.md)

### `Mistral3RMSNorm`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class Mistral3RMSNorm(MistralRMSNorm):     pass   class Mistral3PatchMe...

[View in documentation](modular_mistral3.py_docs.md)

### `MistralRMSNorm`

Occurrences: 2

Context: ...sKwargs, ) from ..mistral.modeling_mistral import MistralRMSNorm from .configuration_mistral3 import Mistral3Confi...

[View in documentation](modular_mistral3.py_docs.md)

### `Optional`

Occurrences: 29

Context: ...limitations under the License. from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modular_mistral3.py_docs.md)

### `TransformersKwargs`

Occurrences: 3

Context: ...odelOutputWithPast,     LlavaPreTrainedModel,     TransformersKwargs, ) from ..mistral.modeling_mistral import Mistral...

[View in documentation](modular_mistral3.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...tils import Cache from ...processing_utils import Unpack from ...utils import logging from ..llava.modelin...

[View in documentation](modular_mistral3.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modular_mistral3.py_docs.md)

### `__init__`

Occurrences: 4

Context: ... spatial_merge_size ** 2 patches     """      def __init__(self, config: Mistral3Config):         super().__...

[View in documentation](modular_mistral3.py_docs.md)

### `attention_mask`

Occurrences: 6

Context: ...lues: Optional[torch.FloatTensor] = None,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modular_mistral3.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...*inputs, max_new_tokens=15)         >>> processor.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modular_mistral3.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...    pixel_values (`torch.FloatTensor]` of shape `(batch_size, channels, height, width)`):                The t...

[View in documentation](modular_mistral3.py_docs.md)

### `cache_position`

Occurrences: 6

Context: ...      return_dict: Optional[bool] = None,         cache_position: Optional[torch.LongTensor] = None,         image...

[View in documentation](modular_mistral3.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...ort nn  from ...activations import ACT2FN from ...cache_utils import Cache from ...processing_utils import Unpa...

[View in documentation](modular_mistral3.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "What is the image?The image de...

[View in documentation](modular_mistral3.py_docs.md)

### `downsample_ratio`

Occurrences: 3

Context: ...ed_image_feature.squeeze(0), image_sizes)         downsample_ratio = self.vision_tower.patch_size * self.config.spat...

[View in documentation](modular_mistral3.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...ature tensor of shape `(num_images, image_length, embed_dim)`).         """         vision_feature_layer = ( ...

[View in documentation](modular_mistral3.py_docs.md)

### `forward`

Occurrences: 4

Context: ..._merge_size**2, hidden_size, bias=False)      def forward(self, image_features: torch.Tensor, image_sizes: ...

[View in documentation](modular_mistral3.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...     >>> model = Mistral3ForConditionalGeneration.from_pretrained("mistralai/Mistral-Small-3.1-24B-Instruct-2503") ...

[View in documentation](modular_mistral3.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(**inputs, max_new_tokens=15)    ...

[View in documentation](modular_mistral3.py_docs.md)

### `get_image_features`

Occurrences: 4

Context: ...  pass   class Mistral3Model(LlavaModel):     def get_image_features(         self,         pixel_values: torch.FloatT...

[View in documentation](modular_mistral3.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ..._embeds is None:             inputs_embeds = self.get_input_embeddings()(input_ids)          if pixel_values is not None...

[View in documentation](modular_mistral3.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...mistral3 import Mistral3Config   logger = logging.get_logger(__name__)   class Mistral3RMSNorm(MistralRMSNorm)...

[View in documentation](modular_mistral3.py_docs.md)

### `get_placeholder_mask`

Occurrences: 1

Context: ...beds.dtype)             special_image_mask = self.get_placeholder_mask(                 input_ids, inputs_embeds=inputs_...

[View in documentation](modular_mistral3.py_docs.md)

### `hidden_size`

Occurrences: 10

Context: ....__init__()         self.config = config          hidden_size = config.vision_config.hidden_size         self.s...

[View in documentation](modular_mistral3.py_docs.md)

### `hidden_states`

Occurrences: 14

Context: ...patch_merger(image_features, image_sizes)         hidden_states = self.linear_1(image_features)         hidden_st...

[View in documentation](modular_mistral3.py_docs.md)

### `hs_pool`

Occurrences: 2

Context: ...s[vision_feature_layer]         else:             hs_pool = [image_outputs.hidden_states[layer_idx] for lay...

[View in documentation](modular_mistral3.py_docs.md)

### `image_features`

Occurrences: 25

Context: ..., hidden_size, bias=False)      def forward(self, image_features: torch.Tensor, image_sizes: torch.Tensor) -> torc...

[View in documentation](modular_mistral3.py_docs.md)

### `image_grid`

Occurrences: 2

Context: ...      h, w = image_sizes[image_index]             image_grid = image_tokens.view(h, w, d).permute(2, 0, 1).uns...

[View in documentation](modular_mistral3.py_docs.md)

### `image_hidden_states`

Occurrences: 3

Context: ...       attentions=outputs.attentions,             image_hidden_states=image_features if pixel_values is not None else N...

[View in documentation](modular_mistral3.py_docs.md)

### `image_index`

Occurrences: 2

Context: ...ape[-1]          permuted_tensor = []         for image_index, image_tokens in enumerate(image_features.split(t...

[View in documentation](modular_mistral3.py_docs.md)

### `image_length`

Occurrences: 1

Context: ...or`): Image feature tensor of shape `(num_images, image_length, embed_dim)`).         """         vision_feature...

[View in documentation](modular_mistral3.py_docs.md)

### `image_outputs`

Occurrences: 3

Context: ...es=True) will save all the hidden states.         image_outputs = self.vision_tower(pixel_values, image_sizes=ima...

[View in documentation](modular_mistral3.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...orch.Tensor:         image_sizes = [             (image_size[0] // self.patch_size, image_size[1] // self.patc...

[View in documentation](modular_mistral3.py_docs.md)

### `image_sizes`

Occurrences: 22

Context: ...  def forward(self, image_features: torch.Tensor, image_sizes: torch.Tensor) -> torch.Tensor:         image_siz...

[View in documentation](modular_mistral3.py_docs.md)

### `image_tokens`

Occurrences: 3

Context: ...    permuted_tensor = []         for image_index, image_tokens in enumerate(image_features.split(tokens_per_imag...

[View in documentation](modular_mistral3.py_docs.md)

### `input_ids`

Occurrences: 9

Context: ..._features      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         pixel...

[View in documentation](modular_mistral3.py_docs.md)

### `inputs_embeds`

Occurrences: 16

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         visi...

[View in documentation](modular_mistral3.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...nn.functional.unfold(                 image_grid, kernel_size=self.spatial_merge_size, stride=self.spatial_merg...

[View in documentation](modular_mistral3.py_docs.md)

### `language_model`

Occurrences: 1

Context: ...age_mask, image_features)          outputs = self.language_model(             attention_mask=attention_mask,      ...

[View in documentation](modular_mistral3.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...  return Mistral3ModelOutputWithPast(             last_hidden_state=outputs.last_hidden_state,             past_key_v...

[View in documentation](modular_mistral3.py_docs.md)

### `layer_idx`

Occurrences: 2

Context: ...           hs_pool = [image_outputs.hidden_states[layer_idx] for layer_idx in vision_feature_layer]          ...

[View in documentation](modular_mistral3.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...p, int) else logits_to_keep         logits = self.lm_head(hidden_states[:, slice_indices, :])          loss...

[View in documentation](modular_mistral3.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import logging from ..llava.modeling_llava import (     LlavaCau...

[View in documentation](modular_mistral3.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         image_size...

[View in documentation](modular_mistral3.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(                 logits=logits, labels=labels, vo...

[View in documentation](modular_mistral3.py_docs.md)

### `masked_scatter`

Occurrences: 1

Context: ...      )             inputs_embeds = inputs_embeds.masked_scatter(special_image_mask, image_features)          outp...

[View in documentation](modular_mistral3.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...      >>> generate_ids = model.generate(**inputs, max_new_tokens=15)         >>> processor.batch_decode(generate_i...

[View in documentation](modular_mistral3.py_docs.md)

### `merging_layer`

Occurrences: 2

Context: ...self.config.vision_config.patch_size         self.merging_layer = nn.Linear(hidden_size * self.spatial_merge_size...

[View in documentation](modular_mistral3.py_docs.md)

### `modeling_llava`

Occurrences: 1

Context: ... Unpack from ...utils import logging from ..llava.modeling_llava import (     LlavaCausalLMOutputWithPast,     Lla...

[View in documentation](modular_mistral3.py_docs.md)

### `modeling_mistral`

Occurrences: 1

Context: ...edModel,     TransformersKwargs, ) from ..mistral.modeling_mistral import MistralRMSNorm from .configuration_mistral...

[View in documentation](modular_mistral3.py_docs.md)

### `multi_modal_projector`

Occurrences: 1

Context: ...t(hs_pool, dim=-1)          image_features = self.multi_modal_projector(selected_image_feature.squeeze(0), image_sizes)  ...

[View in documentation](modular_mistral3.py_docs.md)

### `multimodal_projector_bias`

Occurrences: 2

Context: ....text_config.hidden_size,             bias=config.multimodal_projector_bias,         )         self.act = ACT2FN[config.proje...

[View in documentation](modular_mistral3.py_docs.md)

### `num_feature_layers`

Occurrences: 2

Context: ...ize * the number of vision feature layers         num_feature_layers = 1 if isinstance(config.vision_feature_layer, in...

[View in documentation](modular_mistral3.py_docs.md)

### `num_images`

Occurrences: 1

Context: ...(`torch.Tensor`): Image feature tensor of shape `(num_images, image_length, embed_dim)`).         """         ...

[View in documentation](modular_mistral3.py_docs.md)

### `output_attentions`

Occurrences: 14

Context: ...        use_cache: Optional[bool] = None,         output_attentions: Optional[bool] = None,         output_hidden_sta...

[View in documentation](modular_mistral3.py_docs.md)

### `output_hidden_states`

Occurrences: 16

Context: ...e}         # this is not memory efficient at all (output_hidden_states=True) will save all the hidden states.         im...

[View in documentation](modular_mistral3.py_docs.md)

### `past_key_values`

Occurrences: 10

Context: ...n_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache] = None,         inputs_embeds: O...

[View in documentation](modular_mistral3.py_docs.md)

### `patch_merger`

Occurrences: 2

Context: ...eps=config.text_config.rms_norm_eps)         self.patch_merger = Mistral3PatchMerger(config)         # We have h...

[View in documentation](modular_mistral3.py_docs.md)

### `patch_size`

Occurrences: 5

Context: ...rge_size = config.spatial_merge_size         self.patch_size = self.config.vision_config.patch_size         se...

[View in documentation](modular_mistral3.py_docs.md)

### `permuted_tensor`

Occurrences: 3

Context: ...es]         d = image_features.shape[-1]          permuted_tensor = []         for image_index, image_tokens in enu...

[View in documentation](modular_mistral3.py_docs.md)

### `pixel_values`

Occurrences: 14

Context: ...    def get_image_features(         self,         pixel_values: torch.FloatTensor,         image_sizes: torch.Te...

[View in documentation](modular_mistral3.py_docs.md)

### `position_ids`

Occurrences: 6

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_mistral3.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...t ACT2FN from ...cache_utils import Cache from ...processing_utils import Unpack from ...utils import logging from ....

[View in documentation](modular_mistral3.py_docs.md)

### `projector_hidden_act`

Occurrences: 1

Context: ..._bias,         )         self.act = ACT2FN[config.projector_hidden_act]         self.linear_2 = nn.Linear(             c...

[View in documentation](modular_mistral3.py_docs.md)

### `requests`

Occurrences: 2

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import AutoProcesso...

[View in documentation](modular_mistral3.py_docs.md)

### `return_dict`

Occurrences: 10

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         cache_position: O...

[View in documentation](modular_mistral3.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...>>> inputs = processor(images=image, text=prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modular_mistral3.py_docs.md)

### `rms_norm_eps`

Occurrences: 1

Context: ...vision_config.hidden_size, eps=config.text_config.rms_norm_eps)         self.patch_merger = Mistral3PatchMerger(...

[View in documentation](modular_mistral3.py_docs.md)

### `selected_image_feature`

Occurrences: 3

Context: ...sinstance(vision_feature_layer, int):             selected_image_feature = image_outputs.hidden_states[vision_feature_laye...

[View in documentation](modular_mistral3.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modular_mistral3.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> processor.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modular_mistral3.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modular_mistral3.py_docs.md)

### `spatial_merge_size`

Occurrences: 8

Context: ...Merger(nn.Module):     """     Learned merging of spatial_merge_size ** 2 patches     """      def __init__(self, conf...

[View in documentation](modular_mistral3.py_docs.md)

### `special_image_mask`

Occurrences: 2

Context: ...s_embeds.device, inputs_embeds.dtype)             special_image_mask = self.get_placeholder_mask(                 inpu...

[View in documentation](modular_mistral3.py_docs.md)

### `split_sizes`

Occurrences: 2

Context: ...tch_size * self.config.spatial_merge_size         split_sizes = [(height // downsample_ratio) * (width // downs...

[View in documentation](modular_mistral3.py_docs.md)

### `text_config`

Occurrences: 5

Context: ...Norm(config.vision_config.hidden_size, eps=config.text_config.rms_norm_eps)         self.patch_merger = Mistral...

[View in documentation](modular_mistral3.py_docs.md)

### `tokens_per_image`

Occurrences: 2

Context: ... for image_size in image_sizes         ]          tokens_per_image = [h * w for h, w in image_sizes]         d = ima...

[View in documentation](modular_mistral3.py_docs.md)

### `torch`

Occurrences: 36

Context: ...cense. from typing import Optional, Union  import torch from torch import nn  from ...activations import ...

[View in documentation](modular_mistral3.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...mage         >>> import requests         >>> from transformers import AutoProcessor, Mistral3ForConditionalGener...

[View in documentation](modular_mistral3.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import Optional, Union  import torch from torch i...

[View in documentation](modular_mistral3.py_docs.md)

### `use_cache`

Occurrences: 6

Context: ...: Optional[Union[int, list[int]]] = None,         use_cache: Optional[bool] = None,         output_attentions...

[View in documentation](modular_mistral3.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict         vision_feature_layer = (             visi...

[View in documentation](modular_mistral3.py_docs.md)

### `vision_config`

Occurrences: 4

Context: ...elf.config = config          hidden_size = config.vision_config.hidden_size         self.spatial_merge_size = con...

[View in documentation](modular_mistral3.py_docs.md)

### `vision_feature_layer`

Occurrences: 21

Context: ...      num_feature_layers = 1 if isinstance(config.vision_feature_layer, int) else len(config.vision_feature_layer)      ...

[View in documentation](modular_mistral3.py_docs.md)

### `vision_tower`

Occurrences: 2

Context: ...l the hidden states.         image_outputs = self.vision_tower(pixel_values, image_sizes=image_sizes, output_hid...

[View in documentation](modular_mistral3.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ... should either be in `[0, ...,             config.vocab_size]` or -100 (see `input_ids` docstring). Tokens wit...

[View in documentation](modular_mistral3.py_docs.md)

