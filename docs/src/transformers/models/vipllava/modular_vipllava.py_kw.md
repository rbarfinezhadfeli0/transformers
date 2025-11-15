# Keywords: modular_vipllava.py

**File**: `src/transformers/models/vipllava/modular_vipllava.py`
**Keywords extracted**: 89

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...avaPreTrainedModel, )  from ...activations import ACT2FN from ...cache_utils import Cache from ...utils im...

[View in documentation](modular_vipllava.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...ort requests         >>> from transformers import AutoProcessor, VipLlavaForConditionalGeneration          >>> mo...

[View in documentation](modular_vipllava.py_docs.md)

### `Cache`

Occurrences: 3

Context: ...ivations import ACT2FN from ...cache_utils import Cache from ...utils import auto_docstring, logging from...

[View in documentation](modular_vipllava.py_docs.md)

### `FloatTensor`

Occurrences: 7

Context: ...image_features(         self, pixel_values: torch.FloatTensor, vision_feature_layers: Optional[Union[int, list[...

[View in documentation](modular_vipllava.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modular_vipllava.py_docs.md)

### `Image`

Occurrences: 3

Context: ...rns:             image_features (`torch.Tensor`): Image feature tensor of shape `(num_images, image_lengt...

[View in documentation](modular_vipllava.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ...ure_layers)         self.projector_layernorm = nn.LayerNorm(             num_feature_layers * config.vision_c...

[View in documentation](modular_vipllava.py_docs.md)

### `LlavaForConditionalGeneration`

Occurrences: 2

Context: ...ava import (     LlavaCausalLMOutputWithPast,     LlavaForConditionalGeneration,     LlavaModel,     LlavaModelOutputWithPast,   ...

[View in documentation](modular_vipllava.py_docs.md)

### `LlavaModel`

Occurrences: 2

Context: ...tWithPast,     LlavaForConditionalGeneration,     LlavaModel,     LlavaModelOutputWithPast,     LlavaPreTraine...

[View in documentation](modular_vipllava.py_docs.md)

### `LlavaModelOutputWithPast`

Occurrences: 2

Context: ...lavaForConditionalGeneration,     LlavaModel,     LlavaModelOutputWithPast,     LlavaPreTrainedModel, )  from ...activations...

[View in documentation](modular_vipllava.py_docs.md)

### `LlavaPreTrainedModel`

Occurrences: 2

Context: ...    LlavaModel,     LlavaModelOutputWithPast,     LlavaPreTrainedModel, )  from ...activations import ACT2FN from ...cac...

[View in documentation](modular_vipllava.py_docs.md)

### `LongTensor`

Occurrences: 8

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         pixel_values: Optional[torch.Flo...

[View in documentation](modular_vipllava.py_docs.md)

### `Optional`

Occurrences: 28

Context: ...imitations under the License.  from typing import Optional, Union  import torch from torch import nn  from t...

[View in documentation](modular_vipllava.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modular_vipllava.py_docs.md)

### `VipLlavaCausalLMOutputWithPast`

Occurrences: 3

Context: ...hPast(LlavaModelOutputWithPast):     pass   class VipLlavaCausalLMOutputWithPast(LlavaCausalLMOutputWithPast):     pass   class Vi...

[View in documentation](modular_vipllava.py_docs.md)

### `VipLlavaConfig`

Occurrences: 2

Context: ...ring, logging from .configuration_vipllava import VipLlavaConfig   logger = logging.get_logger(__name__)   class V...

[View in documentation](modular_vipllava.py_docs.md)

### `VipLlavaForConditionalGeneration`

Occurrences: 4

Context: ...put if return_dict else output.to_tuple()   class VipLlavaForConditionalGeneration(LlavaForConditionalGeneration):     def get_image...

[View in documentation](modular_vipllava.py_docs.md)

### `VipLlavaModel`

Occurrences: 2

Context: ...inedModel(LlavaPreTrainedModel):     pass   class VipLlavaModel(LlavaModel):     def get_image_features(         ...

[View in documentation](modular_vipllava.py_docs.md)

### `VipLlavaModelOutputWithPast`

Occurrences: 3

Context: ...g   logger = logging.get_logger(__name__)   class VipLlavaModelOutputWithPast(LlavaModelOutputWithPast):     pass   class VipLl...

[View in documentation](modular_vipllava.py_docs.md)

### `VipLlavaMultiModalProjector`

Occurrences: 1

Context: ...st(LlavaCausalLMOutputWithPast):     pass   class VipLlavaMultiModalProjector(nn.Module):     def __init__(self, config: VipLla...

[View in documentation](modular_vipllava.py_docs.md)

### `VipLlavaPreTrainedModel`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class VipLlavaPreTrainedModel(LlavaPreTrainedModel):     pass   class VipLlavaM...

[View in documentation](modular_vipllava.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...s VipLlavaMultiModalProjector(nn.Module):     def __init__(self, config: VipLlavaConfig):         super().__...

[View in documentation](modular_vipllava.py_docs.md)

### `attention_mask`

Occurrences: 6

Context: ...lues: Optional[torch.FloatTensor] = None,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modular_vipllava.py_docs.md)

### `auto_docstring`

Occurrences: 2

Context: ... ...cache_utils import Cache from ...utils import auto_docstring, logging from .configuration_vipllava import VipL...

[View in documentation](modular_vipllava.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...    pixel_values (`torch.FloatTensor]` of shape `(batch_size, channels, height, width)`)                The te...

[View in documentation](modular_vipllava.py_docs.md)

### `cache_position`

Occurrences: 6

Context: ...      return_dict: Optional[bool] = None,         cache_position: Optional[torch.LongTensor] = None,         **lm_...

[View in documentation](modular_vipllava.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...del, )  from ...activations import ACT2FN from ...cache_utils import Cache from ...utils import auto_docstring,...

[View in documentation](modular_vipllava.py_docs.md)

### `configuration_vipllava`

Occurrences: 1

Context: ...rom ...utils import auto_docstring, logging from .configuration_vipllava import VipLlavaConfig   logger = logging.get_logg...

[View in documentation](modular_vipllava.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...ation.from_pretrained("llava-hf/vip-llava-7b-hf", device_map="auto", dtype=torch.float16)         >>> processo...

[View in documentation](modular_vipllava.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...ature tensor of shape `(num_images, image_length, embed_dim)`).         """         vision_feature_layers = (...

[View in documentation](modular_vipllava.py_docs.md)

### `forward`

Occurrences: 3

Context: ...nfig.text_config.hidden_size, bias=True)      def forward(self, hidden_states):         hidden_states = sel...

[View in documentation](modular_vipllava.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...     >>> model = VipLlavaForConditionalGeneration.from_pretrained("llava-hf/vip-llava-7b-hf", device_map="auto", dt...

[View in documentation](modular_vipllava.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...orch.float16)          >>> # Generate         >>> generate_ids = model.generate(**inputs, max_new_tokens=20)    ...

[View in documentation](modular_vipllava.py_docs.md)

### `get_image_features`

Occurrences: 4

Context: ...  pass   class VipLlavaModel(LlavaModel):     def get_image_features(         self, pixel_values: torch.FloatTensor, v...

[View in documentation](modular_vipllava.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ..._embeds is None:             inputs_embeds = self.get_input_embeddings()(input_ids)          if pixel_values is not None...

[View in documentation](modular_vipllava.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...vipllava import VipLlavaConfig   logger = logging.get_logger(__name__)   class VipLlavaModelOutputWithPast(Lla...

[View in documentation](modular_vipllava.py_docs.md)

### `get_placeholder_mask`

Occurrences: 1

Context: ...beds.dtype)             special_image_mask = self.get_placeholder_mask(                 input_ids, inputs_embeds=inputs_...

[View in documentation](modular_vipllava.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...        num_feature_layers * config.vision_config.hidden_size, eps=config.projector_layernorm_eps         )    ...

[View in documentation](modular_vipllava.py_docs.md)

### `hidden_states`

Occurrences: 18

Context: ...ig.hidden_size, bias=True)      def forward(self, hidden_states):         hidden_states = self.projector_layernor...

[View in documentation](modular_vipllava.py_docs.md)

### `image_features`

Occurrences: 15

Context: ... the vision feature.         Returns:             image_features (`torch.Tensor`): Image feature tensor of shape `...

[View in documentation](modular_vipllava.py_docs.md)

### `image_hidden_states`

Occurrences: 3

Context: ...       attentions=outputs.attentions,             image_hidden_states=image_features if pixel_values is not None else N...

[View in documentation](modular_vipllava.py_docs.md)

### `image_length`

Occurrences: 1

Context: ...or`): Image feature tensor of shape `(num_images, image_length, embed_dim)`).         """         vision_feature...

[View in documentation](modular_vipllava.py_docs.md)

### `image_outputs`

Occurrences: 3

Context: ...lf.config.vision_feature_layers         )         image_outputs = self.vision_tower(pixel_values, output_hidden_s...

[View in documentation](modular_vipllava.py_docs.md)

### `index`

Occurrences: 3

Context: ...           # Usually, we select the features from index 1: the layers -2, -5, -8, -11 and 6             i...

[View in documentation](modular_vipllava.py_docs.md)

### `input_ids`

Occurrences: 10

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         pixel...

[View in documentation](modular_vipllava.py_docs.md)

### `inputs_embeds`

Occurrences: 16

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         visi...

[View in documentation](modular_vipllava.py_docs.md)

### `language_model`

Occurrences: 1

Context: ...age_mask, image_features)          outputs = self.language_model(             attention_mask=attention_mask,      ...

[View in documentation](modular_vipllava.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...output = VipLlavaModelOutputWithPast(             last_hidden_state=outputs.last_hidden_state,             past_key_v...

[View in documentation](modular_vipllava.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...p, int) else logits_to_keep         logits = self.lm_head(hidden_states[:, slice_indices, :])          loss...

[View in documentation](modular_vipllava.py_docs.md)

### `lm_kwargs`

Occurrences: 4

Context: ...ion: Optional[torch.LongTensor] = None,         **lm_kwargs,     ) -> Union[tuple, VipLlavaModelOutputWithPas...

[View in documentation](modular_vipllava.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **lm_kwarg...

[View in documentation](modular_vipllava.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modular_vipllava.py_docs.md)

### `masked_scatter`

Occurrences: 1

Context: ...      )             inputs_embeds = inputs_embeds.masked_scatter(special_image_mask, image_features)          outp...

[View in documentation](modular_vipllava.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...      >>> generate_ids = model.generate(**inputs, max_new_tokens=20)         >>> processor.decode(generate_ids[0][...

[View in documentation](modular_vipllava.py_docs.md)

### `modeling_llava`

Occurrences: 1

Context: ...m torch import nn  from transformers.models.llava.modeling_llava import (     LlavaCausalLMOutputWithPast,     Lla...

[View in documentation](modular_vipllava.py_docs.md)

### `multi_modal_projector`

Occurrences: 1

Context: ...e_features, dim=-1)         image_features = self.multi_modal_projector(image_features)         return image_features    ...

[View in documentation](modular_vipllava.py_docs.md)

### `num_feature_layers`

Occurrences: 3

Context: ...pLlavaConfig):         super().__init__()         num_feature_layers = 1 if isinstance(config.vision_feature_layers, i...

[View in documentation](modular_vipllava.py_docs.md)

### `num_images`

Occurrences: 1

Context: ...(`torch.Tensor`): Image feature tensor of shape `(num_images, image_length, embed_dim)`).         """         ...

[View in documentation](modular_vipllava.py_docs.md)

### `output_attentions`

Occurrences: 14

Context: ...        use_cache: Optional[bool] = None,         output_attentions: Optional[bool] = None,         output_hidden_sta...

[View in documentation](modular_vipllava.py_docs.md)

### `output_hidden_states`

Occurrences: 15

Context: ...  image_outputs = self.vision_tower(pixel_values, output_hidden_states=True)          # If multiple feature layers are p...

[View in documentation](modular_vipllava.py_docs.md)

### `past_key_values`

Occurrences: 10

Context: ...n_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache] = None,         inputs_embeds: O...

[View in documentation](modular_vipllava.py_docs.md)

### `pixel_values`

Occurrences: 14

Context: ...Model):     def get_image_features(         self, pixel_values: torch.FloatTensor, vision_feature_layers: Option...

[View in documentation](modular_vipllava.py_docs.md)

### `position_ids`

Occurrences: 6

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_vipllava.py_docs.md)

### `projector_hidden_act`

Occurrences: 1

Context: ...=True,         )         self.act = ACT2FN[config.projector_hidden_act]         self.linear_2 = nn.Linear(config.text_co...

[View in documentation](modular_vipllava.py_docs.md)

### `projector_layernorm`

Occurrences: 2

Context: ...se len(config.vision_feature_layers)         self.projector_layernorm = nn.LayerNorm(             num_feature_layers * ...

[View in documentation](modular_vipllava.py_docs.md)

### `projector_layernorm_eps`

Occurrences: 1

Context: ...rs * config.vision_config.hidden_size, eps=config.projector_layernorm_eps         )          self.linear_1 = nn.Linear(    ...

[View in documentation](modular_vipllava.py_docs.md)

### `requests`

Occurrences: 2

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import AutoProcesso...

[View in documentation](modular_vipllava.py_docs.md)

### `return_dict`

Occurrences: 11

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         cache_position: O...

[View in documentation](modular_vipllava.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...  >>> inputs = processor(text=text, images=image, return_tensors="pt").to(0, torch.float16)          >>> # Generat...

[View in documentation](modular_vipllava.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modular_vipllava.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...de(generate_ids[0][len(inputs["input_ids"][0]):], skip_special_tokens=True)         The image features a brown and whit...

[View in documentation](modular_vipllava.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modular_vipllava.py_docs.md)

### `special_image_mask`

Occurrences: 2

Context: ...s_embeds.device, inputs_embeds.dtype)             special_image_mask = self.get_placeholder_mask(                 inpu...

[View in documentation](modular_vipllava.py_docs.md)

### `text_config`

Occurrences: 4

Context: ...fig.vision_config.hidden_size,             config.text_config.hidden_size,             bias=True,         )    ...

[View in documentation](modular_vipllava.py_docs.md)

### `to_tuple`

Occurrences: 1

Context: ...         return output if return_dict else output.to_tuple()   class VipLlavaForConditionalGeneration(LlavaF...

[View in documentation](modular_vipllava.py_docs.md)

### `torch`

Occurrences: 25

Context: ...ense.  from typing import Optional, Union  import torch from torch import nn  from transformers.models.ll...

[View in documentation](modular_vipllava.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...l, Union  import torch from torch import nn  from transformers.models.llava.modeling_llava import (     LlavaCau...

[View in documentation](modular_vipllava.py_docs.md)

### `transformers.models.llava.modeling_llava`

Occurrences: 1

Context: ...l, Union  import torch from torch import nn  from transformers.models.llava.modeling_llava import (     LlavaCausalLMOutputWithPast,     Lla...

[View in documentation](modular_vipllava.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from typing import Optional, Union  import torch from torch i...

[View in documentation](modular_vipllava.py_docs.md)

### `use_cache`

Occurrences: 6

Context: ...: Optional[Union[int, list[int]]] = None,         use_cache: Optional[bool] = None,         output_attentions...

[View in documentation](modular_vipllava.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict         vision_feature_layers = (             vis...

[View in documentation](modular_vipllava.py_docs.md)

### `vision_config`

Occurrences: 2

Context: ...ayerNorm(             num_feature_layers * config.vision_config.hidden_size, eps=config.projector_layernorm_eps  ...

[View in documentation](modular_vipllava.py_docs.md)

### `vision_feature_layers`

Occurrences: 30

Context: ...      num_feature_layers = 1 if isinstance(config.vision_feature_layers, int) else len(config.vision_feature_layers)     ...

[View in documentation](modular_vipllava.py_docs.md)

### `vision_tower`

Occurrences: 1

Context: ...ure_layers         )         image_outputs = self.vision_tower(pixel_values, output_hidden_states=True)         ...

[View in documentation](modular_vipllava.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ... should either be in `[0, ...,             config.vocab_size]` or -100 (see `input_ids` docstring). Tokens wit...

[View in documentation](modular_vipllava.py_docs.md)

