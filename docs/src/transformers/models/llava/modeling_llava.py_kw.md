# Keywords: modeling_llava.py

**File**: `src/transformers/models/llava/modeling_llava.py`
**Keywords extracted**: 122

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ... from torch import nn  from ...activations import ACT2FN from ...cache_utils import Cache from ...generati...

[View in documentation](modeling_llava.py_docs.md)

### `AutoModel`

Occurrences: 3

Context: ...ing, can_return_tuple, logging from ..auto import AutoModel from .configuration_llava import LlavaConfig   lo...

[View in documentation](modeling_llava.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...ort requests         >>> from transformers import AutoProcessor, LlavaForConditionalGeneration          >>> model...

[View in documentation](modeling_llava.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 2

Context: ...t GenerationMixin from ...modeling_outputs import BaseModelOutputWithPast, ModelOutput from ...modeling_utils import PreTra...

[View in documentation](modeling_llava.py_docs.md)

### `Cache`

Occurrences: 8

Context: ...ivations import ACT2FN from ...cache_utils import Cache from ...generation import GenerationMixin from .....

[View in documentation](modeling_llava.py_docs.md)

### `FloatTensor`

Occurrences: 21

Context: ...uential decoding.     image_hidden_states (`torch.FloatTensor`, *optional*):         A `torch.FloatTensor` of s...

[View in documentation](modeling_llava.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ache_utils import Cache from ...generation import GenerationMixin from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_llava.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_llava.py_docs.md)

### `Image`

Occurrences: 4

Context: ...rns:             image_features (`torch.Tensor`): Image feature tensor of shape `(num_images, image_lengt...

[View in documentation](modeling_llava.py_docs.md)

### `LlavaCausalLMOutputWithPast`

Occurrences: 3

Context: ...odel (or autoregressive) outputs.     """ ) class LlavaCausalLMOutputWithPast(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_llava.py_docs.md)

### `LlavaConfig`

Occurrences: 5

Context: ...import AutoModel from .configuration_llava import LlavaConfig   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](modeling_llava.py_docs.md)

### `LlavaForConditionalGeneration`

Occurrences: 4

Context: ...on backbone and a language model.     """ ) class LlavaForConditionalGeneration(LlavaPreTrainedModel, GenerationMixin):     _chec...

[View in documentation](modeling_llava.py_docs.md)

### `LlavaModel`

Occurrences: 3

Context: ...without a language modeling head.     """ ) class LlavaModel(LlavaPreTrainedModel):     def __init__(self, con...

[View in documentation](modeling_llava.py_docs.md)

### `LlavaModelOutputWithPast`

Occurrences: 3

Context: ...ith hidden states and attentions.     """ ) class LlavaModelOutputWithPast(BaseModelOutputWithPast):     r"""     past_key_v...

[View in documentation](modeling_llava.py_docs.md)

### `LlavaMultiModalProjector`

Occurrences: 2

Context: ...tates: Optional[torch.FloatTensor] = None   class LlavaMultiModalProjector(nn.Module):     def __init__(self, config: LlavaC...

[View in documentation](modeling_llava.py_docs.md)

### `LlavaPreTrainedModel`

Occurrences: 4

Context: ...     return hidden_states   @auto_docstring class LlavaPreTrainedModel(PreTrainedModel):     config: LlavaConfig     inp...

[View in documentation](modeling_llava.py_docs.md)

### `LongTensor`

Occurrences: 9

Context: ..._placeholder_mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTensor, image_features...

[View in documentation](modeling_llava.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ....modeling_outputs import BaseModelOutputWithPast, ModelOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_llava.py_docs.md)

### `Optional`

Occurrences: 33

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_llava.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...thPast, ModelOutput from ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_llava.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Llava model."""  from dataclasses import dataclas...

[View in documentation](modeling_llava.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...ing head (scores for each vocabulary token before SoftMax).     past_key_values (`Cache`, *optional*, retur...

[View in documentation](modeling_llava.py_docs.md)

### `TransformersKwargs`

Occurrences: 3

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ....

[View in documentation](modeling_llava.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...t PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_llava.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...egy not in ["default", "full"]:             raise ValueError(f"Unexpected select feature strategy: {self.confi...

[View in documentation](modeling_llava.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...lass LlavaMultiModalProjector(nn.Module):     def __init__(self, config: LlavaConfig):         super().__ini...

[View in documentation](modeling_llava.py_docs.md)

### `attention_mask`

Occurrences: 9

Context: ...lues: Optional[torch.FloatTensor] = None,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modeling_llava.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ..auto import Aut...

[View in documentation](modeling_llava.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...*inputs, max_new_tokens=15)         >>> processor.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modeling_llava.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...tional*):         A `torch.FloatTensor` of size `(batch_size, num_images, sequence_length, hidden_size)`.     ...

[View in documentation](modeling_llava.py_docs.md)

### `cache_position`

Occurrences: 10

Context: ...re_select_strategy: Optional[str] = None,         cache_position: Optional[torch.LongTensor] = None,         image...

[View in documentation](modeling_llava.py_docs.md)

### `cache_utils`

Occurrences: 3

Context: ...ort nn  from ...activations import ACT2FN from ...cache_utils import Cache from ...generation import Generation...

[View in documentation](modeling_llava.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ..auto import AutoModel from .confi...

[View in documentation](modeling_llava.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "USER:  \nWhat's the content of...

[View in documentation](modeling_llava.py_docs.md)

### `configuration_llava`

Occurrences: 1

Context: ...tuple, logging from ..auto import AutoModel from .configuration_llava import LlavaConfig   logger = logging.get_logger(...

[View in documentation](modeling_llava.py_docs.md)

### `custom_intro`

Occurrences: 4

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Base class for Llava outputs, with hidden...

[View in documentation](modeling_llava.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ..."PyTorch Llava model."""  from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_llava.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...der the License. """PyTorch Llava model."""  from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_llava.py_docs.md)

### `each`

Occurrences: 3

Context: ... scores of the language modeling head (scores for each vocabulary token before SoftMax).     past_key_va...

[View in documentation](modeling_llava.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...ature tensor of shape `(num_images, image_length, embed_dim)`).         """         vision_feature_layer = ( ...

[View in documentation](modeling_llava.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...s_keys = {"lm_head.weight": "model.language_model.embed_tokens.weight"}      def __init__(self, config: LlavaCon...

[View in documentation](modeling_llava.py_docs.md)

### `expand_as`

Occurrences: 1

Context: ...ial_image_mask = special_image_mask.unsqueeze(-1).expand_as(inputs_embeds).to(inputs_embeds.device)         n...

[View in documentation](modeling_llava.py_docs.md)

### `forward`

Occurrences: 4

Context: ...nfig.multimodal_projector_bias         )      def forward(self, image_features):         hidden_states = se...

[View in documentation](modeling_llava.py_docs.md)

### `from`

Occurrences: 18

Context: ...ns under the License. """PyTorch Llava model."""  from dataclasses import dataclass from typing import O...

[View in documentation](modeling_llava.py_docs.md)

### `from_config`

Occurrences: 2

Context: ...t__(config)         self.vision_tower = AutoModel.from_config(config.vision_config)          self.multi_modal_p...

[View in documentation](modeling_llava.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...        >>> model = LlavaForConditionalGeneration.from_pretrained("llava-hf/llava-1.5-7b-hf")         >>> processor...

[View in documentation](modeling_llava.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(**inputs, max_new_tokens=15)    ...

[View in documentation](modeling_llava.py_docs.md)

### `get_decoder`

Occurrences: 3

Context: ...):         self.language_model = decoder      def get_decoder(self):         return self.language_model      de...

[View in documentation](modeling_llava.py_docs.md)

### `get_image_features`

Occurrences: 4

Context: ...elf):         return self.language_model      def get_image_features(         self,         pixel_values: torch.FloatT...

[View in documentation](modeling_llava.py_docs.md)

### `get_input_embeddings`

Occurrences: 6

Context: ...ig.text_config)         self.post_init()      def get_input_embeddings(self):         return self.language_model.get_inp...

[View in documentation](modeling_llava.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ation_llava import LlavaConfig   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_llava.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...  self.model.set_input_embeddings(value)      def get_output_embeddings(self) -> nn.Module:         return self.lm_head  ...

[View in documentation](modeling_llava.py_docs.md)

### `get_placeholder_mask`

Occurrences: 2

Context: ..._features)         return image_features      def get_placeholder_mask(         self, input_ids: torch.LongTensor, input...

[View in documentation](modeling_llava.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...f size `(batch_size, num_images, sequence_length, hidden_size)`.         image_hidden_states of the model produ...

[View in documentation](modeling_llava.py_docs.md)

### `hidden_states`

Occurrences: 15

Context: ...e     past_key_values: Optional[Cache] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None     at...

[View in documentation](modeling_llava.py_docs.md)

### `hs_pool`

Occurrences: 4

Context: ...ed_image_feature[:, 1:]         else:             hs_pool = [image_outputs.hidden_states[layer_idx] for lay...

[View in documentation](modeling_llava.py_docs.md)

### `image_features`

Occurrences: 20

Context: ...l_projector_bias         )      def forward(self, image_features):         hidden_states = self.linear_1(image_fea...

[View in documentation](modeling_llava.py_docs.md)

### `image_hidden_states`

Occurrences: 9

Context: ...lues` input) to speed up sequential decoding.     image_hidden_states (`torch.FloatTensor`, *optional*):         A `tor...

[View in documentation](modeling_llava.py_docs.md)

### `image_length`

Occurrences: 1

Context: ...or`): Image feature tensor of shape `(num_images, image_length, embed_dim)`).         """         vision_feature...

[View in documentation](modeling_llava.py_docs.md)

### `image_outputs`

Occurrences: 3

Context: ...es=True) will save all the hidden states.         image_outputs = self.vision_tower(pixel_values, output_hidden_s...

[View in documentation](modeling_llava.py_docs.md)

### `image_sizes`

Occurrences: 8

Context: ...al_projector(selected_image_feature)          if "image_sizes" in kwargs:             split_sizes = [          ...

[View in documentation](modeling_llava.py_docs.md)

### `image_token_id`

Occurrences: 2

Context: ...dings()(                 torch.tensor(self.config.image_token_id, dtype=torch.long, device=inputs_embeds.device)  ...

[View in documentation](modeling_llava.py_docs.md)

### `input_ids`

Occurrences: 15

Context: ...ures      def get_placeholder_mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTens...

[View in documentation](modeling_llava.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...del(PreTrainedModel):     config: LlavaConfig     input_modalities = ["image", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_llava.py_docs.md)

### `inputs_embeds`

Occurrences: 26

Context: ..._mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTensor, image_features: torch.FloatTe...

[View in documentation](modeling_llava.py_docs.md)

### `kv_cache`

Occurrences: 2

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidden-states (k...

[View in documentation](modeling_llava.py_docs.md)

### `language_model`

Occurrences: 12

Context: ...r = LlavaMultiModalProjector(config)         self.language_model = AutoModel.from_config(config.text_config)      ...

[View in documentation](modeling_llava.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...     return LlavaModelOutputWithPast(             last_hidden_state=outputs.last_hidden_state,             past_key_v...

[View in documentation](modeling_llava.py_docs.md)

### `layer_idx`

Occurrences: 2

Context: ...           hs_pool = [image_outputs.hidden_states[layer_idx] for layer_idx in vision_feature_layer]          ...

[View in documentation](modeling_llava.py_docs.md)

### `lm_head`

Occurrences: 6

Context: ...multi_modal_projector",         r"^language_model.lm_head": "lm_head",     }     _tied_weights_keys = {"lm_...

[View in documentation](modeling_llava.py_docs.md)

### `logits_to_keep`

Occurrences: 7

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         image_size...

[View in documentation](modeling_llava.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(                 logits=logits, labels=labels, vo...

[View in documentation](modeling_llava.py_docs.md)

### `masked_scatter`

Occurrences: 1

Context: ...      )             inputs_embeds = inputs_embeds.masked_scatter(special_image_mask, image_features)          outp...

[View in documentation](modeling_llava.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...      >>> generate_ids = model.generate(**inputs, max_new_tokens=15)         >>> processor.batch_decode(generate_i...

[View in documentation](modeling_llava.py_docs.md)

### `model_inputs`

Occurrences: 3

Context: ...ant to forward image inputs to the model          model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modeling_llava.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_outputs import BaseModelOutputWithPast, ModelOutput from ...

[View in documentation](modeling_llava.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...port BaseModelOutputWithPast, ModelOutput from ...modeling_utils import PreTrainedModel from ...processing_utils i...

[View in documentation](modeling_llava.py_docs.md)

### `multi_modal_projector`

Occurrences: 6

Context: ...l.from_config(config.vision_config)          self.multi_modal_projector = LlavaMultiModalProjector(config)         self.l...

[View in documentation](modeling_llava.py_docs.md)

### `multimodal_projector_bias`

Occurrences: 2

Context: ....text_config.hidden_size,             bias=config.multimodal_projector_bias,         )         self.act = ACT2FN[config.proje...

[View in documentation](modeling_llava.py_docs.md)

### `n_image_features`

Occurrences: 2

Context: ...s(inputs_embeds).to(inputs_embeds.device)         n_image_features = image_features.shape[0] * image_features.shape[...

[View in documentation](modeling_llava.py_docs.md)

### `n_image_tokens`

Occurrences: 2

Context: ... input_ids == self.config.image_token_id          n_image_tokens = special_image_mask.sum()         special_image_...

[View in documentation](modeling_llava.py_docs.md)

### `num_feature_layers`

Occurrences: 2

Context: ...ize * the number of vision feature layers         num_feature_layers = 1 if isinstance(config.vision_feature_layer, in...

[View in documentation](modeling_llava.py_docs.md)

### `num_images`

Occurrences: 3

Context: ...      A `torch.FloatTensor` of size `(batch_size, num_images, sequence_length, hidden_size)`.         image_hi...

[View in documentation](modeling_llava.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ...e}         # this is not memory efficient at all (output_hidden_states=True) will save all the hidden states.         im...

[View in documentation](modeling_llava.py_docs.md)

### `past_key_values`

Occurrences: 19

Context: ...utWithPast(BaseModelOutputWithPast):     r"""     past_key_values (`Cache`, *optional*, returned when `use_cache=Tr...

[View in documentation](modeling_llava.py_docs.md)

### `patch_size`

Occurrences: 2

Context: ... = [                 (height // self.vision_tower.patch_size) * (width // self.vision_tower.patch_size)       ...

[View in documentation](modeling_llava.py_docs.md)

### `pixel_values`

Occurrences: 17

Context: ...    def get_image_features(         self,         pixel_values: torch.FloatTensor,         vision_feature_layer:...

[View in documentation](modeling_llava.py_docs.md)

### `position_ids`

Occurrences: 6

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modeling_llava.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...odel.from_config(config.text_config)         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_llava.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...s=outputs.image_hidden_states,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modeling_llava.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_llava.py_docs.md)

### `projector_hidden_act`

Occurrences: 1

Context: ..._bias,         )         self.act = ACT2FN[config.projector_hidden_act]         self.linear_2 = nn.Linear(             c...

[View in documentation](modeling_llava.py_docs.md)

### `requests`

Occurrences: 2

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import AutoProcesso...

[View in documentation](modeling_llava.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...>>> inputs = processor(images=image, text=prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modeling_llava.py_docs.md)

### `selected_image_feature`

Occurrences: 5

Context: ...sinstance(vision_feature_layer, int):             selected_image_feature = image_outputs.hidden_states[vision_feature_laye...

[View in documentation](modeling_llava.py_docs.md)

### `sequence_length`

Occurrences: 4

Context: ...ch.FloatTensor` of size `(batch_size, num_images, sequence_length, hidden_size)`.         image_hidden_states of th...

[View in documentation](modeling_llava.py_docs.md)

### `set_decoder`

Occurrences: 3

Context: ...nguage_model.set_input_embeddings(value)      def set_decoder(self, decoder):         self.language_model = dec...

[View in documentation](modeling_llava.py_docs.md)

### `set_input_embeddings`

Occurrences: 4

Context: ...lf.language_model.get_input_embeddings()      def set_input_embeddings(self, value):         self.language_model.set_inp...

[View in documentation](modeling_llava.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> processor.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_llava.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_llava.py_docs.md)

### `special_image_mask`

Occurrences: 11

Context: ...    """         if input_ids is None:             special_image_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modeling_llava.py_docs.md)

### `split_sizes`

Occurrences: 2

Context: ...          if "image_sizes" in kwargs:             split_sizes = [                 (height // self.vision_tower....

[View in documentation](modeling_llava.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...nfig     input_modalities = ["image", "text"]     supports_gradient_checkpointing = True     _skip_keys_device_placement = "past_ke...

[View in documentation](modeling_llava.py_docs.md)

### `text_config`

Occurrences: 7

Context: ...den_size * num_feature_layers,             config.text_config.hidden_size,             bias=config.multimodal_p...

[View in documentation](modeling_llava.py_docs.md)

### `torch`

Occurrences: 43

Context: ...aclass from typing import Optional, Union  import torch from torch import nn  from ...activations import ...

[View in documentation](modeling_llava.py_docs.md)

### `transformers`

Occurrences: 3

Context: ... our [kv cache guide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidd...

[View in documentation](modeling_llava.py_docs.md)

### `typing`

Occurrences: 1

Context: ...model."""  from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_llava.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...t_key_values (`Cache`, *optional*, returned when `use_cache=True` is passed or when `config.use_cache=True`):...

[View in documentation](modeling_llava.py_docs.md)

### `vision_config`

Occurrences: 2

Context: ...    self.linear_1 = nn.Linear(             config.vision_config.hidden_size * num_feature_layers,             con...

[View in documentation](modeling_llava.py_docs.md)

### `vision_feature_layer`

Occurrences: 28

Context: ...      num_feature_layers = 1 if isinstance(config.vision_feature_layer, int) else len(config.vision_feature_layer)      ...

[View in documentation](modeling_llava.py_docs.md)

### `vision_feature_select_strategy`

Occurrences: 27

Context: ...: Optional[Union[int, list[int]]] = None,         vision_feature_select_strategy: Optional[str] = None,         **kwargs,     ):  ...

[View in documentation](modeling_llava.py_docs.md)

### `vision_tower`

Occurrences: 8

Context: ...g):         super().__init__(config)         self.vision_tower = AutoModel.from_config(config.vision_config)    ...

[View in documentation](modeling_llava.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...r` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores of the language mod...

[View in documentation](modeling_llava.py_docs.md)

