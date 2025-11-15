# Keywords: modeling_perception_lm.py

**File**: `src/transformers/models/perception_lm/modeling_perception_lm.py`
**Keywords extracted**: 136

---

## Keyword Index

### `AutoModel`

Occurrences: 3

Context: ...to_docstring, can_return_tuple from ..auto import AutoModel from .configuration_perception_lm import Percepti...

[View in documentation](modeling_perception_lm.py_docs.md)

### `AutoModelForImageTextToText`

Occurrences: 2

Context: ...n         from transformers import AutoProcessor, AutoModelForImageTextToText         from huggingface_hub import hf_hub_downlo...

[View in documentation](modeling_perception_lm.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...       ```python         from transformers import AutoProcessor, AutoModelForImageTextToText         from hugging...

[View in documentation](modeling_perception_lm.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 2

Context: ...t GenerationMixin from ...modeling_outputs import BaseModelOutputWithPast, ModelOutput from ...modeling_utils import PreTra...

[View in documentation](modeling_perception_lm.py_docs.md)

### `Cache`

Occurrences: 8

Context: ... from torch import nn  from ...cache_utils import Cache from ...generation import GenerationMixin from .....

[View in documentation](modeling_perception_lm.py_docs.md)

### `FloatTensor`

Occurrences: 29

Context: ...uential decoding.     image_hidden_states (`torch.FloatTensor`, *optional*):         A `torch.FloatTensor` of s...

[View in documentation](modeling_perception_lm.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ache_utils import Cache from ...generation import GenerationMixin from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_perception_lm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...f-8 # Copyright 2025 Meta Platforms, Inc. and the HuggingFace Inc. team. All rights reserved. # Licensed under ...

[View in documentation](modeling_perception_lm.py_docs.md)

### `LongTensor`

Occurrences: 9

Context: ...lder_mask(         self,         input_ids: torch.LongTensor,         inputs_embeds: torch.FloatTensor,       ...

[View in documentation](modeling_perception_lm.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ....modeling_outputs import BaseModelOutputWithPast, ModelOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_perception_lm.py_docs.md)

### `Optional`

Occurrences: 35

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch import torch.nn.functional a...

[View in documentation](modeling_perception_lm.py_docs.md)

### `PerceptionLMAdaptiveAvgPooling`

Occurrences: 2

Context: ...n_perception_lm import PerceptionLMConfig   class PerceptionLMAdaptiveAvgPooling(nn.Module):     def __init__(self, pooling_ratio=...

[View in documentation](modeling_perception_lm.py_docs.md)

### `PerceptionLMCausalLMOutputWithPast`

Occurrences: 3

Context: ...odel (or autoregressive) outputs.     """ ) class PerceptionLMCausalLMOutputWithPast(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_perception_lm.py_docs.md)

### `PerceptionLMConfig`

Occurrences: 5

Context: ...utoModel from .configuration_perception_lm import PerceptionLMConfig   class PerceptionLMAdaptiveAvgPooling(nn.Module)...

[View in documentation](modeling_perception_lm.py_docs.md)

### `PerceptionLMForConditionalGeneration`

Occurrences: 2

Context: ...one else None),         )   @auto_docstring class PerceptionLMForConditionalGeneration(PerceptionLMPreTrainedModel, GenerationMixin):   ...

[View in documentation](modeling_perception_lm.py_docs.md)

### `PerceptionLMModel`

Occurrences: 3

Context: ...torch.FloatTensor] = None   @auto_docstring class PerceptionLMModel(PerceptionLMPreTrainedModel):     _checkpoint_con...

[View in documentation](modeling_perception_lm.py_docs.md)

### `PerceptionLMModelOutputWithPast`

Occurrences: 3

Context: ...ith hidden states and attentions.     """ ) class PerceptionLMModelOutputWithPast(BaseModelOutputWithPast):     r"""     past_key_v...

[View in documentation](modeling_perception_lm.py_docs.md)

### `PerceptionLMMultiModalProjector`

Occurrences: 2

Context: ...spose(1, 2)          return hidden_states   class PerceptionLMMultiModalProjector(nn.Module):     def __init__(self, config: Percep...

[View in documentation](modeling_perception_lm.py_docs.md)

### `PerceptionLMPreTrainedModel`

Occurrences: 4

Context: ...)         return features   @auto_docstring class PerceptionLMPreTrainedModel(PreTrainedModel):     config: PerceptionLMConfig ...

[View in documentation](modeling_perception_lm.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...thPast, ModelOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, can_return_t...

[View in documentation](modeling_perception_lm.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...ing head (scores for each vocabulary token before SoftMax).     past_key_values (`Cache`, *optional*, retur...

[View in documentation](modeling_perception_lm.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...        if h * h != num_tokens:             raise ValueError(f"num_tokens {num_tokens} is expected to be a squ...

[View in documentation](modeling_perception_lm.py_docs.md)

### `__init__`

Occurrences: 8

Context: ...erceptionLMAdaptiveAvgPooling(nn.Module):     def __init__(self, pooling_ratio=2):         super().__init__(...

[View in documentation](modeling_perception_lm.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...template(             [conversation],             add_generation_prompt=True,             tokenize=True,             retu...

[View in documentation](modeling_perception_lm.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ...          }         ]          inputs = processor.apply_chat_template(             [conversation],             add_gene...

[View in documentation](modeling_perception_lm.py_docs.md)

### `attention_mask`

Occurrences: 9

Context: ...deos: Optional[torch.FloatTensor] = None,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modeling_perception_lm.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, can_return_tuple from ..auto import AutoModel fr...

[View in documentation](modeling_perception_lm.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...= True     _supports_attention_backend = True     base_model_prefix = "model"   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_perception_lm.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ..., input_length:]          for output in processor.batch_decode(generate_ids_without_inputs, skip_special_tokens=...

[View in documentation](modeling_perception_lm.py_docs.md)

### `batch_size`

Occurrences: 7

Context: ...tional*):         A `torch.FloatTensor` of size `(batch_size, num_images, sequence_length, hidden_size)`.     ...

[View in documentation](modeling_perception_lm.py_docs.md)

### `cache_position`

Occurrences: 10

Context: ...put_hidden_states: Optional[bool] = None,         cache_position: Optional[torch.LongTensor] = None,         logit...

[View in documentation](modeling_perception_lm.py_docs.md)

### `cache_utils`

Occurrences: 3

Context: ....nn.functional as F from torch import nn  from ...cache_utils import Cache from ...generation import Generation...

[View in documentation](modeling_perception_lm.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ...TrainedModel from ...utils import auto_docstring, can_return_tuple from ..auto import AutoModel from .configuration_...

[View in documentation](modeling_perception_lm.py_docs.md)

### `configuration_perception_lm`

Occurrences: 1

Context: ...n_return_tuple from ..auto import AutoModel from .configuration_perception_lm import PerceptionLMConfig   class PerceptionLMAda...

[View in documentation](modeling_perception_lm.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...refix = "model"   @dataclass @auto_docstring(     custom_intro="""     Base class for PerceptionLM outputs, with...

[View in documentation](modeling_perception_lm.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...the License.  import math from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_perception_lm.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ... limitations under the License.  import math from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_perception_lm.py_docs.md)

### `embed_dim`

Occurrences: 2

Context: ...    input_size = config.vision_config.model_args["embed_dim"]         output_size = config.text_config.hidden...

[View in documentation](modeling_perception_lm.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...s_keys = {"lm_head.weight": "model.language_model.embed_tokens.weight"}      def __init__(self, config: Percepti...

[View in documentation](modeling_perception_lm.py_docs.md)

### `expand_as`

Occurrences: 2

Context: ...ial_image_mask = special_image_mask.unsqueeze(-1).expand_as(inputs_embeds).to(inputs_embeds.device)         i...

[View in documentation](modeling_perception_lm.py_docs.md)

### `forward`

Occurrences: 5

Context: ...      self.pooling_ratio = pooling_ratio      def forward(self, hidden_states):         b, num_tokens, c = ...

[View in documentation](modeling_perception_lm.py_docs.md)

### `from`

Occurrences: 16

Context: ...#           This file was automatically generated from src/transformers/models/perception_lm/modular_per...

[View in documentation](modeling_perception_lm.py_docs.md)

### `from_config`

Occurrences: 2

Context: ...t__(config)         self.vision_tower = AutoModel.from_config(config.vision_config)         self.multi_modal_pr...

[View in documentation](modeling_perception_lm.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...rception-LM-1B"         processor = AutoProcessor.from_pretrained(MODEL_PATH, use_fast=True)         model = AutoMo...

[View in documentation](modeling_perception_lm.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...         inputs = inputs.to(model.device)         generate_ids = model.generate(**inputs, max_new_tokens=256)   ...

[View in documentation](modeling_perception_lm.py_docs.md)

### `generate_ids_without_inputs`

Occurrences: 2

Context: ...put_length = inputs["input_ids"].shape[1]         generate_ids_without_inputs = generate_ids[:, input_length:]          for out...

[View in documentation](modeling_perception_lm.py_docs.md)

### `get_decoder`

Occurrences: 3

Context: ...):         self.language_model = decoder      def get_decoder(self):         return self.language_model      de...

[View in documentation](modeling_perception_lm.py_docs.md)

### `get_image_features`

Occurrences: 3

Context: ...elf):         return self.language_model      def get_image_features(         self,         pixel_values: torch.FloatT...

[View in documentation](modeling_perception_lm.py_docs.md)

### `get_input_embeddings`

Occurrences: 7

Context: ...ig.text_config)         self.post_init()      def get_input_embeddings(self):         return self.language_model.get_inp...

[View in documentation](modeling_perception_lm.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...  self.model.set_input_embeddings(value)      def get_output_embeddings(self) -> nn.Module:         return self.lm_head  ...

[View in documentation](modeling_perception_lm.py_docs.md)

### `get_placeholder_mask`

Occurrences: 3

Context: ...e_outputs)         return image_features      def get_placeholder_mask(         self,         input_ids: torch.LongTenso...

[View in documentation](modeling_perception_lm.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...ageTextToText         from huggingface_hub import hf_hub_download          MODEL_PATH = "facebook/Perception-LM-1B"...

[View in documentation](modeling_perception_lm.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ...ed_dim"]         output_size = config.text_config.hidden_size         self.linear_1 = nn.Linear(             in...

[View in documentation](modeling_perception_lm.py_docs.md)

### `hidden_states`

Occurrences: 20

Context: ...ling_ratio = pooling_ratio      def forward(self, hidden_states):         b, num_tokens, c = hidden_states.shape ...

[View in documentation](modeling_perception_lm.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ocessor, AutoModelForImageTextToText         from huggingface_hub import hf_hub_download          MODEL_PATH = "fac...

[View in documentation](modeling_perception_lm.py_docs.md)

### `image_features`

Occurrences: 15

Context: ...to the input images.         Returns:             image_features (`torch.Tensor`): Image feature tensor of shape `...

[View in documentation](modeling_perception_lm.py_docs.md)

### `image_hidden_states`

Occurrences: 7

Context: ...lues` input) to speed up sequential decoding.     image_hidden_states (`torch.FloatTensor`, *optional*):         A `tor...

[View in documentation](modeling_perception_lm.py_docs.md)

### `image_outputs`

Occurrences: 6

Context: ...s, num_patches, embed_dim)`).         """         image_outputs = self.vision_tower(pixel_values.flatten(0, 1))  ...

[View in documentation](modeling_perception_lm.py_docs.md)

### `image_token_id`

Occurrences: 2

Context: ...dings()(                 torch.tensor(self.config.image_token_id, dtype=torch.long, device=inputs_embeds.device)  ...

[View in documentation](modeling_perception_lm.py_docs.md)

### `in_features`

Occurrences: 2

Context: ...ze         self.linear_1 = nn.Linear(             in_features=input_size,             out_features=output_size,...

[View in documentation](modeling_perception_lm.py_docs.md)

### `input_ids`

Occurrences: 18

Context: ...  def get_placeholder_mask(         self,         input_ids: torch.LongTensor,         inputs_embeds: torch.F...

[View in documentation](modeling_perception_lm.py_docs.md)

### `input_length`

Occurrences: 2

Context: ...el.generate(**inputs, max_new_tokens=256)         input_length = inputs["input_ids"].shape[1]         generate_i...

[View in documentation](modeling_perception_lm.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...TrainedModel):     config: PerceptionLMConfig     input_modalities = ["image", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_perception_lm.py_docs.md)

### `input_size`

Occurrences: 2

Context: ...tionLMConfig):         super().__init__()         input_size = config.vision_config.model_args["embed_dim"]   ...

[View in documentation](modeling_perception_lm.py_docs.md)

### `inputs_embeds`

Occurrences: 39

Context: ...elf,         input_ids: torch.LongTensor,         inputs_embeds: torch.FloatTensor,         image_features: Optio...

[View in documentation](modeling_perception_lm.py_docs.md)

### `kv_cache`

Occurrences: 2

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidden-states (k...

[View in documentation](modeling_perception_lm.py_docs.md)

### `language_model`

Occurrences: 7

Context: ...ceptionLMMultiModalProjector(config)         self.language_model = AutoModel.from_config(config.text_config)      ...

[View in documentation](modeling_perception_lm.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...tten(0, 1))         image_outputs = image_outputs.last_hidden_state         if self.config.vision_use_cls_token:     ...

[View in documentation](modeling_perception_lm.py_docs.md)

### `lm_head`

Occurrences: 4

Context: ...onversion_mapping = {}     _tied_weights_keys = {"lm_head.weight": "model.language_model.embed_tokens.weigh...

[View in documentation](modeling_perception_lm.py_docs.md)

### `lm_kwargs`

Occurrences: 5

Context: ..._to_keep: Union[int, torch.Tensor] = 0,         **lm_kwargs,     ) -> Union[tuple, PerceptionLMModelOutputWit...

[View in documentation](modeling_perception_lm.py_docs.md)

### `logits_to_keep`

Occurrences: 12

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **lm_kwarg...

[View in documentation](modeling_perception_lm.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(                 logits=logits,                 l...

[View in documentation](modeling_perception_lm.py_docs.md)

### `masked_scatter`

Occurrences: 2

Context: ...      )             inputs_embeds = inputs_embeds.masked_scatter(special_image_mask, image_features)          vide...

[View in documentation](modeling_perception_lm.py_docs.md)

### `math`

Occurrences: 2

Context: ...ions and # limitations under the License.  import math from dataclasses import dataclass from typing imp...

[View in documentation](modeling_perception_lm.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...)         generate_ids = model.generate(**inputs, max_new_tokens=256)         input_length = inputs["input_ids"].s...

[View in documentation](modeling_perception_lm.py_docs.md)

### `model_args`

Occurrences: 1

Context: ...nit__()         input_size = config.vision_config.model_args["embed_dim"]         output_size = config.text_co...

[View in documentation](modeling_perception_lm.py_docs.md)

### `model_inputs`

Occurrences: 4

Context: ...ant to forward image inputs to the model          model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modeling_perception_lm.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_outputs import BaseModelOutputWithPast, ModelOutput from ...

[View in documentation](modeling_perception_lm.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...port BaseModelOutputWithPast, ModelOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_perception_lm.py_docs.md)

### `modular_perception_lm`

Occurrences: 2

Context: ...erated from src/transformers/models/perception_lm/modular_perception_lm.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_perception_lm.py_docs.md)

### `multi_modal_projector`

Occurrences: 2

Context: ...el.from_config(config.vision_config)         self.multi_modal_projector = PerceptionLMMultiModalProjector(config)        ...

[View in documentation](modeling_perception_lm.py_docs.md)

### `n_image_tokens`

Occurrences: 2

Context: ... input_ids == self.config.video_token_id          n_image_tokens = special_image_mask.sum()         special_image_...

[View in documentation](modeling_perception_lm.py_docs.md)

### `n_video_tokens`

Occurrences: 2

Context: ...ures.size()[:-1].numel()}"             )          n_video_tokens = special_video_mask.sum()         special_video_...

[View in documentation](modeling_perception_lm.py_docs.md)

### `num_images`

Occurrences: 2

Context: ...      A `torch.FloatTensor` of size `(batch_size, num_images, sequence_length, hidden_size)`.         Image hi...

[View in documentation](modeling_perception_lm.py_docs.md)

### `num_patches`

Occurrences: 1

Context: ...sor`): Image feature tensor of shape `(num_tiles, num_patches, embed_dim)`).         """         image_outputs ...

[View in documentation](modeling_perception_lm.py_docs.md)

### `num_tiles`

Occurrences: 2

Context: ...lues (`torch.FloatTensor]` of shape `(batch_size, num_tiles, channels, height, width)`)                The te...

[View in documentation](modeling_perception_lm.py_docs.md)

### `num_tokens`

Occurrences: 5

Context: ...     def forward(self, hidden_states):         b, num_tokens, c = hidden_states.shape         h = int(math.sqr...

[View in documentation](modeling_perception_lm.py_docs.md)

### `num_videos`

Occurrences: 2

Context: ...      A `torch.FloatTensor` of size `(batch_size, num_videos, sequence_length, hidden_size)`.         Video hi...

[View in documentation](modeling_perception_lm.py_docs.md)

### `out_features`

Occurrences: 2

Context: ...(             in_features=input_size,             out_features=output_size,             bias=True,         )    ...

[View in documentation](modeling_perception_lm.py_docs.md)

### `output_attentions`

Occurrences: 10

Context: ...        use_cache: Optional[bool] = None,         output_attentions: Optional[bool] = None,         output_hidden_sta...

[View in documentation](modeling_perception_lm.py_docs.md)

### `output_hidden_states`

Occurrences: 10

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_perception_lm.py_docs.md)

### `output_size`

Occurrences: 4

Context: ...fig.vision_config.model_args["embed_dim"]         output_size = config.text_config.hidden_size         self.lin...

[View in documentation](modeling_perception_lm.py_docs.md)

### `past_key_values`

Occurrences: 19

Context: ...ointing = True     _skip_keys_device_placement = "past_key_values"      _supports_flash_attn = True     _supports_s...

[View in documentation](modeling_perception_lm.py_docs.md)

### `perception_lm`

Occurrences: 1

Context: ...omatically generated from src/transformers/models/perception_lm/modular_perception_lm.py. #               Do NOT ...

[View in documentation](modeling_perception_lm.py_docs.md)

### `perception_lm_test_images`

Occurrences: 1

Context: ...b_download(                     repo_id="shumingh/perception_lm_test_images",                     filename="14496_0.PNG",    ...

[View in documentation](modeling_perception_lm.py_docs.md)

### `pixel_values`

Occurrences: 17

Context: ...    def get_image_features(         self,         pixel_values: torch.FloatTensor,         **kwargs,     ):     ...

[View in documentation](modeling_perception_lm.py_docs.md)

### `pixel_values_videos`

Occurrences: 12

Context: ...lues: Optional[torch.FloatTensor] = None,         pixel_values_videos: Optional[torch.FloatTensor] = None,         atte...

[View in documentation](modeling_perception_lm.py_docs.md)

### `pooling_ratio`

Occurrences: 5

Context: ...tiveAvgPooling(nn.Module):     def __init__(self, pooling_ratio=2):         super().__init__()         self.pooli...

[View in documentation](modeling_perception_lm.py_docs.md)

### `position_ids`

Occurrences: 6

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modeling_perception_lm.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...odel.from_config(config.text_config)         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_perception_lm.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...s=outputs.video_hidden_states,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modeling_perception_lm.py_docs.md)

### `projector_pooling_ratio`

Occurrences: 2

Context: ...            PerceptionLMAdaptiveAvgPooling(config.projector_pooling_ratio)             if config.projector_pooling_ratio > ...

[View in documentation](modeling_perception_lm.py_docs.md)

### `repo_id`

Occurrences: 1

Context: ...image_file = hf_hub_download(                     repo_id="shumingh/perception_lm_test_images",            ...

[View in documentation](modeling_perception_lm.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...      filename="14496_0.PNG",                     repo_type="dataset",         )         conversation = [    ...

[View in documentation](modeling_perception_lm.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...t_hidden_states=output_hidden_states,             return_dict=True,             cache_position=cache_position, ...

[View in documentation](modeling_perception_lm.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...e=True,             return_dict=True,             return_tensors="pt",         )         inputs = inputs.to(model....

[View in documentation](modeling_perception_lm.py_docs.md)

### `sequence_length`

Occurrences: 6

Context: ...ch.FloatTensor` of size `(batch_size, num_images, sequence_length, hidden_size)`.         Image hidden_states of th...

[View in documentation](modeling_perception_lm.py_docs.md)

### `set_decoder`

Occurrences: 3

Context: ...nguage_model.set_input_embeddings(value)      def set_decoder(self, decoder):         self.language_model = dec...

[View in documentation](modeling_perception_lm.py_docs.md)

### `set_input_embeddings`

Occurrences: 4

Context: ...lf.language_model.get_input_embeddings()      def set_input_embeddings(self, value):         self.language_model.set_inp...

[View in documentation](modeling_perception_lm.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...ocessor.batch_decode(generate_ids_without_inputs, skip_special_tokens=True):             print(output)         ```"""  ...

[View in documentation](modeling_perception_lm.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_perception_lm.py_docs.md)

### `special_image_mask`

Occurrences: 11

Context: ...    """         if input_ids is None:             special_image_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modeling_perception_lm.py_docs.md)

### `special_video_mask`

Occurrences: 11

Context: ...age_mask = special_image_mask.all(-1)             special_video_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modeling_perception_lm.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...nfig     input_modalities = ["image", "text"]     supports_gradient_checkpointing = True     _skip_keys_device_placement = "past_ke...

[View in documentation](modeling_perception_lm.py_docs.md)

### `test_image_file`

Occurrences: 2

Context: ...xt.from_pretrained(MODEL_PATH).to("cuda")         test_image_file = hf_hub_download(                     repo_id="s...

[View in documentation](modeling_perception_lm.py_docs.md)

### `text_config`

Occurrences: 5

Context: ...el_args["embed_dim"]         output_size = config.text_config.hidden_size         self.linear_1 = nn.Linear(   ...

[View in documentation](modeling_perception_lm.py_docs.md)

### `torch`

Occurrences: 50

Context: ...aclass from typing import Optional, Union  import torch import torch.nn.functional as F from torch import...

[View in documentation](modeling_perception_lm.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ...yping import Optional, Union  import torch import torch.nn.functional as F from torch import nn  from ...cache_utils im...

[View in documentation](modeling_perception_lm.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...   This file was automatically generated from src/transformers/models/perception_lm/modular_perception_lm.py. # ...

[View in documentation](modeling_perception_lm.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport math from dataclasses import dataclass from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_perception_lm.py_docs.md)

### `use_cache`

Occurrences: 10

Context: ...t_key_values (`Cache`, *optional*, returned when `use_cache=True` is passed or when `config.use_cache=True`):...

[View in documentation](modeling_perception_lm.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ...essor = AutoProcessor.from_pretrained(MODEL_PATH, use_fast=True)         model = AutoModelForImageTextToText...

[View in documentation](modeling_perception_lm.py_docs.md)

### `video_features`

Occurrences: 12

Context: ...ures: Optional[torch.FloatTensor] = None,         video_features: Optional[torch.FloatTensor] = None,     ):      ...

[View in documentation](modeling_perception_lm.py_docs.md)

### `video_hidden_states`

Occurrences: 7

Context: ...r and after projecting the last hidden state.     video_hidden_states (`torch.FloatTensor`, *optional*):         A `tor...

[View in documentation](modeling_perception_lm.py_docs.md)

### `video_token_id`

Occurrences: 2

Context: ...dings()(                 torch.tensor(self.config.video_token_id, dtype=torch.long, device=inputs_embeds.device)  ...

[View in documentation](modeling_perception_lm.py_docs.md)

### `vision_config`

Occurrences: 2

Context: ...   super().__init__()         input_size = config.vision_config.model_args["embed_dim"]         output_size = con...

[View in documentation](modeling_perception_lm.py_docs.md)

### `vision_tower`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.vision_tower = AutoModel.from_config(config.vision_config)    ...

[View in documentation](modeling_perception_lm.py_docs.md)

### `vision_use_cls_token`

Occurrences: 1

Context: ..._outputs.last_hidden_state         if self.config.vision_use_cls_token:             image_outputs = image_outputs[:, 1:,...

[View in documentation](modeling_perception_lm.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...r` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores of the language mod...

[View in documentation](modeling_perception_lm.py_docs.md)

