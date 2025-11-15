# Keywords: modeling_vipllava.py

**File**: `src/transformers/models/vipllava/modeling_vipllava.py`
**Keywords extracted**: 117

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ... from torch import nn  from ...activations import ACT2FN from ...cache_utils import Cache from ...generati...

[View in documentation](modeling_vipllava.py_docs.md)

### `AutoModel`

Occurrences: 3

Context: ...to_docstring, can_return_tuple from ..auto import AutoModel from .configuration_vipllava import VipLlavaConfi...

[View in documentation](modeling_vipllava.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...ort requests         >>> from transformers import AutoProcessor, VipLlavaForConditionalGeneration          >>> mo...

[View in documentation](modeling_vipllava.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 2

Context: ...t GenerationMixin from ...modeling_outputs import BaseModelOutputWithPast, ModelOutput from ...modeling_utils import PreTra...

[View in documentation](modeling_vipllava.py_docs.md)

### `Cache`

Occurrences: 8

Context: ...ivations import ACT2FN from ...cache_utils import Cache from ...generation import GenerationMixin from .....

[View in documentation](modeling_vipllava.py_docs.md)

### `FloatTensor`

Occurrences: 21

Context: ...uential decoding.     image_hidden_states (`torch.FloatTensor`, *optional*):         A `torch.FloatTensor` of s...

[View in documentation](modeling_vipllava.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ache_utils import Cache from ...generation import GenerationMixin from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_vipllava.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # coding=utf-8 # Copyright 2023 the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_vipllava.py_docs.md)

### `Image`

Occurrences: 4

Context: ...rns:             image_features (`torch.Tensor`): Image feature tensor of shape `(num_images, image_lengt...

[View in documentation](modeling_vipllava.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ...ure_layers)         self.projector_layernorm = nn.LayerNorm(             num_feature_layers * config.vision_c...

[View in documentation](modeling_vipllava.py_docs.md)

### `LongTensor`

Occurrences: 9

Context: ..._placeholder_mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTensor, image_features...

[View in documentation](modeling_vipllava.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ....modeling_outputs import BaseModelOutputWithPast, ModelOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_vipllava.py_docs.md)

### `Optional`

Occurrences: 35

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_vipllava.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...thPast, ModelOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, can_return_t...

[View in documentation](modeling_vipllava.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...ing head (scores for each vocabulary token before SoftMax).     past_key_values (`Cache`, *optional*, retur...

[View in documentation](modeling_vipllava.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...el() != image_features.numel():             raise ValueError(                 f"Image features and image token...

[View in documentation](modeling_vipllava.py_docs.md)

### `VipLlava`

Occurrences: 3

Context: ...ocstring(     custom_intro="""     Base class for VipLlava outputs, with hidden states and attentions.     "...

[View in documentation](modeling_vipllava.py_docs.md)

### `VipLlavaCausalLMOutputWithPast`

Occurrences: 3

Context: ...odel (or autoregressive) outputs.     """ ) class VipLlavaCausalLMOutputWithPast(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_vipllava.py_docs.md)

### `VipLlavaConfig`

Occurrences: 5

Context: ...ort AutoModel from .configuration_vipllava import VipLlavaConfig   @dataclass @auto_docstring(     custom_intro=""...

[View in documentation](modeling_vipllava.py_docs.md)

### `VipLlavaForConditionalGeneration`

Occurrences: 4

Context: ...on backbone and a language model.     """ ) class VipLlavaForConditionalGeneration(VipLlavaPreTrainedModel, GenerationMixin):     _c...

[View in documentation](modeling_vipllava.py_docs.md)

### `VipLlavaModel`

Occurrences: 3

Context: ...without a language modeling head.     """ ) class VipLlavaModel(VipLlavaPreTrainedModel):     def __init__(self, ...

[View in documentation](modeling_vipllava.py_docs.md)

### `VipLlavaModelOutputWithPast`

Occurrences: 3

Context: ...ith hidden states and attentions.     """ ) class VipLlavaModelOutputWithPast(BaseModelOutputWithPast):     r"""     past_key_v...

[View in documentation](modeling_vipllava.py_docs.md)

### `VipLlavaMultiModalProjector`

Occurrences: 2

Context: ...tates: Optional[torch.FloatTensor] = None   class VipLlavaMultiModalProjector(nn.Module):     def __init__(self, config: VipLla...

[View in documentation](modeling_vipllava.py_docs.md)

### `VipLlavaPreTrainedModel`

Occurrences: 4

Context: ...     return hidden_states   @auto_docstring class VipLlavaPreTrainedModel(PreTrainedModel):     config: VipLlavaConfig     ...

[View in documentation](modeling_vipllava.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...s VipLlavaMultiModalProjector(nn.Module):     def __init__(self, config: VipLlavaConfig):         super().__...

[View in documentation](modeling_vipllava.py_docs.md)

### `attention_mask`

Occurrences: 9

Context: ...lues: Optional[torch.FloatTensor] = None,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modeling_vipllava.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, can_return_tuple from ..auto import AutoModel fr...

[View in documentation](modeling_vipllava.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...tional*):         A `torch.FloatTensor` of size `(batch_size, num_images, sequence_length, hidden_size)`.     ...

[View in documentation](modeling_vipllava.py_docs.md)

### `cache_position`

Occurrences: 10

Context: ...      return_dict: Optional[bool] = None,         cache_position: Optional[torch.LongTensor] = None,         **lm_...

[View in documentation](modeling_vipllava.py_docs.md)

### `cache_utils`

Occurrences: 3

Context: ...ort nn  from ...activations import ACT2FN from ...cache_utils import Cache from ...generation import Generation...

[View in documentation](modeling_vipllava.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ...TrainedModel from ...utils import auto_docstring, can_return_tuple from ..auto import AutoModel from .configuration_...

[View in documentation](modeling_vipllava.py_docs.md)

### `configuration_vipllava`

Occurrences: 1

Context: ...n_return_tuple from ..auto import AutoModel from .configuration_vipllava import VipLlavaConfig   @dataclass @auto_docstrin...

[View in documentation](modeling_vipllava.py_docs.md)

### `custom_intro`

Occurrences: 4

Context: ... VipLlavaConfig   @dataclass @auto_docstring(     custom_intro="""     Base class for VipLlava outputs, with hid...

[View in documentation](modeling_vipllava.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...tions under the License.  from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_vipllava.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_vipllava.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...ation.from_pretrained("llava-hf/vip-llava-7b-hf", device_map="auto", dtype=torch.float16)         >>> processo...

[View in documentation](modeling_vipllava.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...ature tensor of shape `(num_images, image_length, embed_dim)`).         """         vision_feature_layers = (...

[View in documentation](modeling_vipllava.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...s_keys = {"lm_head.weight": "model.language_model.embed_tokens.weight"}      def __init__(self, config: VipLlava...

[View in documentation](modeling_vipllava.py_docs.md)

### `expand_as`

Occurrences: 1

Context: ...ial_image_mask = special_image_mask.unsqueeze(-1).expand_as(inputs_embeds).to(inputs_embeds.device)         n...

[View in documentation](modeling_vipllava.py_docs.md)

### `forward`

Occurrences: 4

Context: ...nfig.text_config.hidden_size, bias=True)      def forward(self, hidden_states):         hidden_states = sel...

[View in documentation](modeling_vipllava.py_docs.md)

### `from`

Occurrences: 18

Context: ...#           This file was automatically generated from src/transformers/models/vipllava/modular_vipllava...

[View in documentation](modeling_vipllava.py_docs.md)

### `from_config`

Occurrences: 2

Context: ...t__(config)         self.vision_tower = AutoModel.from_config(config.vision_config)          self.multi_modal_p...

[View in documentation](modeling_vipllava.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...     >>> model = VipLlavaForConditionalGeneration.from_pretrained("llava-hf/vip-llava-7b-hf", device_map="auto", dt...

[View in documentation](modeling_vipllava.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...orch.float16)          >>> # Generate         >>> generate_ids = model.generate(**inputs, max_new_tokens=20)    ...

[View in documentation](modeling_vipllava.py_docs.md)

### `get_decoder`

Occurrences: 3

Context: ...):         self.language_model = decoder      def get_decoder(self):         return self.language_model      de...

[View in documentation](modeling_vipllava.py_docs.md)

### `get_image_features`

Occurrences: 4

Context: ...elf):         return self.language_model      def get_image_features(         self, pixel_values: torch.FloatTensor, v...

[View in documentation](modeling_vipllava.py_docs.md)

### `get_input_embeddings`

Occurrences: 6

Context: ...ig.text_config)         self.post_init()      def get_input_embeddings(self):         return self.language_model.get_inp...

[View in documentation](modeling_vipllava.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...  self.model.set_input_embeddings(value)      def get_output_embeddings(self) -> nn.Module:         return self.lm_head  ...

[View in documentation](modeling_vipllava.py_docs.md)

### `get_placeholder_mask`

Occurrences: 2

Context: ..._features)         return image_features      def get_placeholder_mask(         self, input_ids: torch.LongTensor, input...

[View in documentation](modeling_vipllava.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...f size `(batch_size, num_images, sequence_length, hidden_size)`.         image_hidden_states of the model produ...

[View in documentation](modeling_vipllava.py_docs.md)

### `hidden_states`

Occurrences: 19

Context: ...e     past_key_values: Optional[Cache] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None     at...

[View in documentation](modeling_vipllava.py_docs.md)

### `image_features`

Occurrences: 19

Context: ... the vision feature.         Returns:             image_features (`torch.Tensor`): Image feature tensor of shape `...

[View in documentation](modeling_vipllava.py_docs.md)

### `image_hidden_states`

Occurrences: 9

Context: ...lues` input) to speed up sequential decoding.     image_hidden_states (`torch.FloatTensor`, *optional*):         A `tor...

[View in documentation](modeling_vipllava.py_docs.md)

### `image_length`

Occurrences: 1

Context: ...or`): Image feature tensor of shape `(num_images, image_length, embed_dim)`).         """         vision_feature...

[View in documentation](modeling_vipllava.py_docs.md)

### `image_outputs`

Occurrences: 3

Context: ...lf.config.vision_feature_layers         )         image_outputs = self.vision_tower(pixel_values, output_hidden_s...

[View in documentation](modeling_vipllava.py_docs.md)

### `image_token_id`

Occurrences: 2

Context: ...dings()(                 torch.tensor(self.config.image_token_id, dtype=torch.long, device=inputs_embeds.device)  ...

[View in documentation](modeling_vipllava.py_docs.md)

### `index`

Occurrences: 3

Context: ...           # Usually, we select the features from index 1: the layers -2, -5, -8, -11 and 6             i...

[View in documentation](modeling_vipllava.py_docs.md)

### `input_ids`

Occurrences: 16

Context: ...ures      def get_placeholder_mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTens...

[View in documentation](modeling_vipllava.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...(PreTrainedModel):     config: VipLlavaConfig     input_modalities = ["image", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_vipllava.py_docs.md)

### `inputs_embeds`

Occurrences: 26

Context: ..._mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTensor, image_features: torch.FloatTe...

[View in documentation](modeling_vipllava.py_docs.md)

### `kv_cache`

Occurrences: 2

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidden-states (k...

[View in documentation](modeling_vipllava.py_docs.md)

### `language_model`

Occurrences: 12

Context: ... VipLlavaMultiModalProjector(config)         self.language_model = AutoModel.from_config(config.text_config)      ...

[View in documentation](modeling_vipllava.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...output = VipLlavaModelOutputWithPast(             last_hidden_state=outputs.last_hidden_state,             past_key_v...

[View in documentation](modeling_vipllava.py_docs.md)

### `lm_head`

Occurrences: 6

Context: ...multi_modal_projector",         r"^language_model.lm_head": "lm_head",     }     _tied_weights_keys = {"lm_...

[View in documentation](modeling_vipllava.py_docs.md)

### `lm_kwargs`

Occurrences: 4

Context: ...ion: Optional[torch.LongTensor] = None,         **lm_kwargs,     ) -> Union[tuple, VipLlavaModelOutputWithPas...

[View in documentation](modeling_vipllava.py_docs.md)

### `logits_to_keep`

Occurrences: 7

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **lm_kwarg...

[View in documentation](modeling_vipllava.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modeling_vipllava.py_docs.md)

### `masked_scatter`

Occurrences: 1

Context: ...      )             inputs_embeds = inputs_embeds.masked_scatter(special_image_mask, image_features)          outp...

[View in documentation](modeling_vipllava.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...      >>> generate_ids = model.generate(**inputs, max_new_tokens=20)         >>> processor.decode(generate_ids[0][...

[View in documentation](modeling_vipllava.py_docs.md)

### `model_inputs`

Occurrences: 3

Context: ...ant to forward image inputs to the model          model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modeling_vipllava.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_outputs import BaseModelOutputWithPast, ModelOutput from ...

[View in documentation](modeling_vipllava.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...port BaseModelOutputWithPast, ModelOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_vipllava.py_docs.md)

### `modular_vipllava`

Occurrences: 2

Context: ...y generated from src/transformers/models/vipllava/modular_vipllava.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_vipllava.py_docs.md)

### `multi_modal_projector`

Occurrences: 6

Context: ...l.from_config(config.vision_config)          self.multi_modal_projector = VipLlavaMultiModalProjector(config)         sel...

[View in documentation](modeling_vipllava.py_docs.md)

### `n_image_features`

Occurrences: 2

Context: ...s(inputs_embeds).to(inputs_embeds.device)         n_image_features = image_features.shape[0] * image_features.shape[...

[View in documentation](modeling_vipllava.py_docs.md)

### `n_image_tokens`

Occurrences: 2

Context: ... input_ids == self.config.image_token_id          n_image_tokens = special_image_mask.sum()         special_image_...

[View in documentation](modeling_vipllava.py_docs.md)

### `num_feature_layers`

Occurrences: 3

Context: ...pLlavaConfig):         super().__init__()         num_feature_layers = 1 if isinstance(config.vision_feature_layers, i...

[View in documentation](modeling_vipllava.py_docs.md)

### `num_images`

Occurrences: 3

Context: ...      A `torch.FloatTensor` of size `(batch_size, num_images, sequence_length, hidden_size)`.         image_hi...

[View in documentation](modeling_vipllava.py_docs.md)

### `output_attentions`

Occurrences: 14

Context: ...        use_cache: Optional[bool] = None,         output_attentions: Optional[bool] = None,         output_hidden_sta...

[View in documentation](modeling_vipllava.py_docs.md)

### `output_hidden_states`

Occurrences: 15

Context: ...  image_outputs = self.vision_tower(pixel_values, output_hidden_states=True)          # If multiple feature layers are p...

[View in documentation](modeling_vipllava.py_docs.md)

### `past_key_values`

Occurrences: 19

Context: ...utWithPast(BaseModelOutputWithPast):     r"""     past_key_values (`Cache`, *optional*, returned when `use_cache=Tr...

[View in documentation](modeling_vipllava.py_docs.md)

### `pixel_values`

Occurrences: 17

Context: ..._model      def get_image_features(         self, pixel_values: torch.FloatTensor, vision_feature_layers: Option...

[View in documentation](modeling_vipllava.py_docs.md)

### `position_ids`

Occurrences: 6

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modeling_vipllava.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...odel.from_config(config.text_config)         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_vipllava.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...s=outputs.image_hidden_states,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modeling_vipllava.py_docs.md)

### `projector_hidden_act`

Occurrences: 1

Context: ...=True,         )         self.act = ACT2FN[config.projector_hidden_act]         self.linear_2 = nn.Linear(config.text_co...

[View in documentation](modeling_vipllava.py_docs.md)

### `projector_layernorm`

Occurrences: 2

Context: ...se len(config.vision_feature_layers)         self.projector_layernorm = nn.LayerNorm(             num_feature_layers * ...

[View in documentation](modeling_vipllava.py_docs.md)

### `projector_layernorm_eps`

Occurrences: 1

Context: ...rs * config.vision_config.hidden_size, eps=config.projector_layernorm_eps         )          self.linear_1 = nn.Linear(    ...

[View in documentation](modeling_vipllava.py_docs.md)

### `requests`

Occurrences: 2

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import AutoProcesso...

[View in documentation](modeling_vipllava.py_docs.md)

### `return_dict`

Occurrences: 11

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_vipllava.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...  >>> inputs = processor(text=text, images=image, return_tensors="pt").to(0, torch.float16)          >>> # Generat...

[View in documentation](modeling_vipllava.py_docs.md)

### `sequence_length`

Occurrences: 4

Context: ...ch.FloatTensor` of size `(batch_size, num_images, sequence_length, hidden_size)`.         image_hidden_states of th...

[View in documentation](modeling_vipllava.py_docs.md)

### `set_decoder`

Occurrences: 3

Context: ...nguage_model.set_input_embeddings(value)      def set_decoder(self, decoder):         self.language_model = dec...

[View in documentation](modeling_vipllava.py_docs.md)

### `set_input_embeddings`

Occurrences: 4

Context: ...lf.language_model.get_input_embeddings()      def set_input_embeddings(self, value):         self.language_model.set_inp...

[View in documentation](modeling_vipllava.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...de(generate_ids[0][len(inputs["input_ids"][0]):], skip_special_tokens=True)         The image features a brown and whit...

[View in documentation](modeling_vipllava.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_vipllava.py_docs.md)

### `special_image_mask`

Occurrences: 11

Context: ...    """         if input_ids is None:             special_image_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modeling_vipllava.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...nfig     input_modalities = ["image", "text"]     supports_gradient_checkpointing = True     _skip_keys_device_placement = "past_ke...

[View in documentation](modeling_vipllava.py_docs.md)

### `text_config`

Occurrences: 7

Context: ...fig.vision_config.hidden_size,             config.text_config.hidden_size,             bias=True,         )    ...

[View in documentation](modeling_vipllava.py_docs.md)

### `to_tuple`

Occurrences: 1

Context: ...         return output if return_dict else output.to_tuple()   @auto_docstring(     custom_intro="""     The...

[View in documentation](modeling_vipllava.py_docs.md)

### `torch`

Occurrences: 42

Context: ...aclass from typing import Optional, Union  import torch from torch import nn  from ...activations import ...

[View in documentation](modeling_vipllava.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...   This file was automatically generated from src/transformers/models/vipllava/modular_vipllava.py. #           ...

[View in documentation](modeling_vipllava.py_docs.md)

### `typing`

Occurrences: 1

Context: ... License.  from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_vipllava.py_docs.md)

### `use_cache`

Occurrences: 10

Context: ...t_key_values (`Cache`, *optional*, returned when `use_cache=True` is passed or when `config.use_cache=True`):...

[View in documentation](modeling_vipllava.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict         vision_feature_layers = (             vis...

[View in documentation](modeling_vipllava.py_docs.md)

### `vision_config`

Occurrences: 3

Context: ...ayerNorm(             num_feature_layers * config.vision_config.hidden_size, eps=config.projector_layernorm_eps  ...

[View in documentation](modeling_vipllava.py_docs.md)

### `vision_feature_layers`

Occurrences: 30

Context: ...      num_feature_layers = 1 if isinstance(config.vision_feature_layers, int) else len(config.vision_feature_layers)     ...

[View in documentation](modeling_vipllava.py_docs.md)

### `vision_tower`

Occurrences: 6

Context: ...g):         super().__init__(config)         self.vision_tower = AutoModel.from_config(config.vision_config)    ...

[View in documentation](modeling_vipllava.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...r` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores of the language mod...

[View in documentation](modeling_vipllava.py_docs.md)

