# Keywords: modular_aya_vision.py

**File**: `src/transformers/models/aya_vision/modular_aya_vision.py`
**Keywords extracted**: 100

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...TransformersKwargs, )  from ...activations import ACT2FN from ...cache_utils import Cache from ...processi...

[View in documentation](modular_aya_vision.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoProcessor, AyaVisionForConditionalGeneration         >>> im...

[View in documentation](modular_aya_vision.py_docs.md)

### `AyaVision`

Occurrences: 1

Context: ...s and # limitations under the License. """PyTorch AyaVision model."""  from typing import Optional, Union  im...

[View in documentation](modular_aya_vision.py_docs.md)

### `AyaVisionCausalLMOutputWithPast`

Occurrences: 2

Context: ...         "attentions": "Attention",     }   class AyaVisionCausalLMOutputWithPast(LlavaCausalLMOutputWithPast):     pass   class Ay...

[View in documentation](modular_aya_vision.py_docs.md)

### `AyaVisionConfig`

Occurrences: 2

Context: ...odel_inputs from .configuration_aya_vision import AyaVisionConfig   logger = logging.get_logger(__name__)   class A...

[View in documentation](modular_aya_vision.py_docs.md)

### `AyaVisionForConditionalGeneration`

Occurrences: 4

Context: ...l_values is not None else None,         )   class AyaVisionForConditionalGeneration(LlavaForConditionalGeneration):     def forward( ...

[View in documentation](modular_aya_vision.py_docs.md)

### `AyaVisionModel`

Occurrences: 2

Context: ...hPast(LlavaModelOutputWithPast):     pass   class AyaVisionModel(LlavaModel):     # Unlike LLaVA, the model doesn'...

[View in documentation](modular_aya_vision.py_docs.md)

### `AyaVisionModelOutputWithPast`

Occurrences: 3

Context: ...st(LlavaCausalLMOutputWithPast):     pass   class AyaVisionModelOutputWithPast(LlavaModelOutputWithPast):     pass   class AyaVi...

[View in documentation](modular_aya_vision.py_docs.md)

### `AyaVisionMultiModalProjector`

Occurrences: 1

Context: ...g   logger = logging.get_logger(__name__)   class AyaVisionMultiModalProjector(nn.Module):     def __init__(self, config: AyaVis...

[View in documentation](modular_aya_vision.py_docs.md)

### `AyaVisionPreTrainedModel`

Occurrences: 2

Context: ...0, 2, 1, 3)         return image_features   class AyaVisionPreTrainedModel(LlavaPreTrainedModel):     _can_compile_fullgraph...

[View in documentation](modular_aya_vision.py_docs.md)

### `Cache`

Occurrences: 3

Context: ...ivations import ACT2FN from ...cache_utils import Cache from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_aya_vision.py_docs.md)

### `DecoderLayer`

Occurrences: 1

Context: ..._can_record_outputs = {         "hidden_states": "DecoderLayer",         "attentions": "Attention",     }   clas...

[View in documentation](modular_aya_vision.py_docs.md)

### `FloatTensor`

Occurrences: 6

Context: ...atures(         self,         pixel_values: torch.FloatTensor,         vision_feature_layer: Optional[Union[int...

[View in documentation](modular_aya_vision.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ...hidden_size         )         self.layernorm = nn.LayerNorm(             config.vision_config.hidden_size * (...

[View in documentation](modular_aya_vision.py_docs.md)

### `LlavaForConditionalGeneration`

Occurrences: 2

Context: ...ava import (     LlavaCausalLMOutputWithPast,     LlavaForConditionalGeneration,     LlavaModel,     LlavaModelOutputWithPast,   ...

[View in documentation](modular_aya_vision.py_docs.md)

### `LlavaModel`

Occurrences: 2

Context: ...tWithPast,     LlavaForConditionalGeneration,     LlavaModel,     LlavaModelOutputWithPast,     LlavaPreTraine...

[View in documentation](modular_aya_vision.py_docs.md)

### `LlavaModelOutputWithPast`

Occurrences: 2

Context: ...lavaForConditionalGeneration,     LlavaModel,     LlavaModelOutputWithPast,     LlavaPreTrainedModel,     TransformersKwargs...

[View in documentation](modular_aya_vision.py_docs.md)

### `LlavaPreTrainedModel`

Occurrences: 2

Context: ...    LlavaModel,     LlavaModelOutputWithPast,     LlavaPreTrainedModel,     TransformersKwargs, )  from ...activations i...

[View in documentation](modular_aya_vision.py_docs.md)

### `LongTensor`

Occurrences: 8

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         pixel_values: Optional[torch.Flo...

[View in documentation](modular_aya_vision.py_docs.md)

### `Optional`

Occurrences: 24

Context: ...""PyTorch AyaVision model."""  from typing import Optional, Union  import torch from torch import nn  from t...

[View in documentation](modular_aya_vision.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch AyaVision model."""  from typing import Optional,...

[View in documentation](modular_aya_vision.py_docs.md)

### `TransformersKwargs`

Occurrences: 3

Context: ...odelOutputWithPast,     LlavaPreTrainedModel,     TransformersKwargs, )  from ...activations import ACT2FN from ...cac...

[View in documentation](modular_aya_vision.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...tils import Cache from ...processing_utils import Unpack from ...utils import auto_docstring, logging from...

[View in documentation](modular_aya_vision.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...egy not in ["default", "full"]:             raise ValueError(f"Unexpected select feature strategy: {self.confi...

[View in documentation](modular_aya_vision.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... AyaVisionMultiModalProjector(nn.Module):     def __init__(self, config: AyaVisionConfig):         super()._...

[View in documentation](modular_aya_vision.py_docs.md)

### `adapter_layer_norm_eps`

Occurrences: 1

Context: ..._size * (config.downsample_factor**2), eps=config.adapter_layer_norm_eps         )          self.linear_1 = nn.Linear(    ...

[View in documentation](modular_aya_vision.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...template(         ...     messages, padding=True, add_generation_prompt=True, tokenize=True, return_dict=True, return_ten...

[View in documentation](modular_aya_vision.py_docs.md)

### `alignment_intermediate_size`

Occurrences: 4

Context: ...le_factor = config.downsample_factor         self.alignment_intermediate_size = getattr(             config, "alignment_interme...

[View in documentation](modular_aya_vision.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ...  }         ... ]          >>> inputs = processor.apply_chat_template(         ...     messages, padding=True, add_gene...

[View in documentation](modular_aya_vision.py_docs.md)

### `attention_mask`

Occurrences: 6

Context: ...lues: Optional[torch.FloatTensor] = None,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modular_aya_vision.py_docs.md)

### `auto_docstring`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import auto_docstring, logging from ...utils.generic import check_model...

[View in documentation](modular_aya_vision.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...shuffle(self, image_features):  # B, S, D         batch_size, seq_length, feature_dim = image_features.shape  ...

[View in documentation](modular_aya_vision.py_docs.md)

### `cache_position`

Occurrences: 6

Context: ...        use_cache: Optional[bool] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_aya_vision.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...rgs, )  from ...activations import ACT2FN from ...cache_utils import Cache from ...processing_utils import Unpa...

[View in documentation](modular_aya_vision.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...o_docstring, logging from ...utils.generic import check_model_inputs from .configuration_aya_vision import AyaVisionCo...

[View in documentation](modular_aya_vision.py_docs.md)

### `configuration_aya_vision`

Occurrences: 1

Context: ... ...utils.generic import check_model_inputs from .configuration_aya_vision import AyaVisionConfig   logger = logging.get_log...

[View in documentation](modular_aya_vision.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...tion.from_pretrained("CohereForAI/aya-vision-8b", device_map=torch_device)          >>> messages = [         ....

[View in documentation](modular_aya_vision.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...ns = model.generate(**inputs, max_new_tokens=300, do_sample=True, temperature=0.3)         >>> processor.toke...

[View in documentation](modular_aya_vision.py_docs.md)

### `downsample_factor`

Occurrences: 8

Context: ...nit__()         self.config = config         self.downsample_factor = config.downsample_factor         self.alignment...

[View in documentation](modular_aya_vision.py_docs.md)

### `each`

Occurrences: 2

Context: ...         # otherwise, select the hidden states of each feature layer and concatenate them         if isi...

[View in documentation](modular_aya_vision.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...ature tensor of shape `(num_images, image_length, embed_dim)`).         """         vision_feature_layer = ( ...

[View in documentation](modular_aya_vision.py_docs.md)

### `feature_dim`

Occurrences: 1

Context: ...ures):  # B, S, D         batch_size, seq_length, feature_dim = image_features.shape         height = width = i...

[View in documentation](modular_aya_vision.py_docs.md)

### `forward`

Occurrences: 4

Context: ...nfig.text_config.hidden_size, bias=True)      def forward(self, image_features):         image_features = s...

[View in documentation](modular_aya_vision.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ... = "cuda:0"         >>> processor = AutoProcessor.from_pretrained("CohereForAI/aya-vision-8b", use_fast=True)      ...

[View in documentation](modular_aya_vision.py_docs.md)

### `gen_tokens`

Occurrences: 2

Context: ...evice         ... ).to(model.device)          >>> gen_tokens = model.generate(**inputs, max_new_tokens=300, do...

[View in documentation](modular_aya_vision.py_docs.md)

### `get_image_features`

Occurrences: 2

Context: ...e to deal with Pixtral-style image states     def get_image_features(         self,         pixel_values: torch.FloatT...

[View in documentation](modular_aya_vision.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ..._embeds is None:             inputs_embeds = self.get_input_embeddings()(input_ids)          if pixel_values is not None...

[View in documentation](modular_aya_vision.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._vision import AyaVisionConfig   logger = logging.get_logger(__name__)   class AyaVisionMultiModalProjector(nn...

[View in documentation](modular_aya_vision.py_docs.md)

### `get_placeholder_mask`

Occurrences: 1

Context: ...beds.dtype)             special_image_mask = self.get_placeholder_mask(                 input_ids, inputs_embeds=inputs_...

[View in documentation](modular_aya_vision.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ..."alignment_intermediate_size", config.text_config.hidden_size         )         self.layernorm = nn.LayerNorm( ...

[View in documentation](modular_aya_vision.py_docs.md)

### `hidden_states`

Occurrences: 11

Context: ...features = self.layernorm(image_features)         hidden_states = self.linear_1(image_features)          # Split ...

[View in documentation](modular_aya_vision.py_docs.md)

### `hs_pool`

Occurrences: 4

Context: ...ed_image_feature[:, 1:]         else:             hs_pool = [image_outputs.hidden_states[layer_idx] for lay...

[View in documentation](modular_aya_vision.py_docs.md)

### `image_features`

Occurrences: 31

Context: ...ig.hidden_size, bias=True)      def forward(self, image_features):         image_features = self.pixel_shuffle(ima...

[View in documentation](modular_aya_vision.py_docs.md)

### `image_hidden_states`

Occurrences: 1

Context: ...       attentions=outputs.attentions,             image_hidden_states=image_features if pixel_values is not None else N...

[View in documentation](modular_aya_vision.py_docs.md)

### `image_length`

Occurrences: 1

Context: ...or`): Image feature tensor of shape `(num_images, image_length, embed_dim)`).         """         vision_feature...

[View in documentation](modular_aya_vision.py_docs.md)

### `image_outputs`

Occurrences: 3

Context: ...es=True) will save all the hidden states.         image_outputs = self.vision_tower(pixel_values, output_hidden_s...

[View in documentation](modular_aya_vision.py_docs.md)

### `image_sizes`

Occurrences: 3

Context: ...ts_to_keep: Union[int, torch.Tensor] = 0,         image_sizes: Optional[torch.Tensor] = None,         **kwargs:...

[View in documentation](modular_aya_vision.py_docs.md)

### `input_ids`

Occurrences: 10

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         pixel...

[View in documentation](modular_aya_vision.py_docs.md)

### `inputs_embeds`

Occurrences: 16

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         visi...

[View in documentation](modular_aya_vision.py_docs.md)

### `language_model`

Occurrences: 1

Context: ...age_mask, image_features)          outputs = self.language_model(             attention_mask=attention_mask,      ...

[View in documentation](modular_aya_vision.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ... return AyaVisionModelOutputWithPast(             last_hidden_state=outputs.last_hidden_state,             past_key_v...

[View in documentation](modular_aya_vision.py_docs.md)

### `layer_idx`

Occurrences: 2

Context: ...           hs_pool = [image_outputs.hidden_states[layer_idx] for layer_idx in vision_feature_layer]          ...

[View in documentation](modular_aya_vision.py_docs.md)

### `logits_to_keep`

Occurrences: 3

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         image_size...

[View in documentation](modular_aya_vision.py_docs.md)

### `masked_scatter`

Occurrences: 1

Context: ...      )             inputs_embeds = inputs_embeds.masked_scatter(special_image_mask, image_features)          outp...

[View in documentation](modular_aya_vision.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...        >>> gen_tokens = model.generate(**inputs, max_new_tokens=300, do_sample=True, temperature=0.3)         >>>...

[View in documentation](modular_aya_vision.py_docs.md)

### `modeling_llava`

Occurrences: 1

Context: ...m torch import nn  from transformers.models.llava.modeling_llava import (     LlavaCausalLMOutputWithPast,     Lla...

[View in documentation](modular_aya_vision.py_docs.md)

### `multi_modal_projector`

Occurrences: 1

Context: ...t(hs_pool, dim=-1)          image_features = self.multi_modal_projector(selected_image_feature)         return image_feat...

[View in documentation](modular_aya_vision.py_docs.md)

### `num_images`

Occurrences: 1

Context: ...(`torch.Tensor`): Image feature tensor of shape `(num_images, image_length, embed_dim)`).         """         ...

[View in documentation](modular_aya_vision.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ...e}         # this is not memory efficient at all (output_hidden_states=True) will save all the hidden states.         im...

[View in documentation](modular_aya_vision.py_docs.md)

### `past_key_values`

Occurrences: 8

Context: ...n_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache] = None,         inputs_embeds: O...

[View in documentation](modular_aya_vision.py_docs.md)

### `pixel_shuffle`

Occurrences: 2

Context: ...f, image_features):         image_features = self.pixel_shuffle(image_features)         image_features = self.lay...

[View in documentation](modular_aya_vision.py_docs.md)

### `pixel_values`

Occurrences: 11

Context: ...    def get_image_features(         self,         pixel_values: torch.FloatTensor,         vision_feature_layer:...

[View in documentation](modular_aya_vision.py_docs.md)

### `position_ids`

Occurrences: 6

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_aya_vision.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...t ACT2FN from ...cache_utils import Cache from ...processing_utils import Unpack from ...utils import auto_docstring...

[View in documentation](modular_aya_vision.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...=True, add_generation_prompt=True, tokenize=True, return_dict=True, return_tensors="pt", device=torch_device   ...

[View in documentation](modular_aya_vision.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...ion_prompt=True, tokenize=True, return_dict=True, return_tensors="pt", device=torch_device         ... ).to(model....

[View in documentation](modular_aya_vision.py_docs.md)

### `selected_image_feature`

Occurrences: 5

Context: ...sinstance(vision_feature_layer, int):             selected_image_feature = image_outputs.hidden_states[vision_feature_laye...

[View in documentation](modular_aya_vision.py_docs.md)

### `seq_length`

Occurrences: 2

Context: ..., image_features):  # B, S, D         batch_size, seq_length, feature_dim = image_features.shape         heigh...

[View in documentation](modular_aya_vision.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modular_aya_vision.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...decode(gen_tokens[0][inputs.input_ids.shape[1]:], skip_special_tokens=True)         ```"""         super().forward(    ...

[View in documentation](modular_aya_vision.py_docs.md)

### `special_image_mask`

Occurrences: 2

Context: ...s_embeds.device, inputs_embeds.dtype)             special_image_mask = self.get_placeholder_mask(                 inpu...

[View in documentation](modular_aya_vision.py_docs.md)

### `text_config`

Occurrences: 2

Context: ...    config, "alignment_intermediate_size", config.text_config.hidden_size         )         self.layernorm = nn...

[View in documentation](modular_aya_vision.py_docs.md)

### `torch`

Occurrences: 23

Context: ...l."""  from typing import Optional, Union  import torch from torch import nn  from transformers.models.ll...

[View in documentation](modular_aya_vision.py_docs.md)

### `torch_device`

Occurrences: 3

Context: ...lGeneration         >>> import torch          >>> torch_device = "cuda:0"         >>> processor = AutoProcessor....

[View in documentation](modular_aya_vision.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...l, Union  import torch from torch import nn  from transformers.models.llava.modeling_llava import (     LlavaCau...

[View in documentation](modular_aya_vision.py_docs.md)

### `transformers.models.llava.modeling_llava`

Occurrences: 1

Context: ...l, Union  import torch from torch import nn  from transformers.models.llava.modeling_llava import (     LlavaCausalLMOutputWithPast,     Lla...

[View in documentation](modular_aya_vision.py_docs.md)

### `typing`

Occurrences: 1

Context: ...the License. """PyTorch AyaVision model."""  from typing import Optional, Union  import torch from torch i...

[View in documentation](modular_aya_vision.py_docs.md)

### `use_cache`

Occurrences: 3

Context: ...re_select_strategy: Optional[str] = None,         use_cache: Optional[bool] = None,         cache_position: O...

[View in documentation](modular_aya_vision.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ...ssor.from_pretrained("CohereForAI/aya-vision-8b", use_fast=True)         >>> model = AyaVisionForConditional...

[View in documentation](modular_aya_vision.py_docs.md)

### `vision_config`

Occurrences: 2

Context: ...self.layernorm = nn.LayerNorm(             config.vision_config.hidden_size * (config.downsample_factor**2), eps=...

[View in documentation](modular_aya_vision.py_docs.md)

### `vision_feature_layer`

Occurrences: 19

Context: ...         pixel_values: torch.FloatTensor,         vision_feature_layer: Optional[Union[int, list[int]]] = None,         ...

[View in documentation](modular_aya_vision.py_docs.md)

### `vision_feature_select_strategy`

Occurrences: 20

Context: ...: Optional[Union[int, list[int]]] = None,         vision_feature_select_strategy: Optional[str] = None,         **kwargs,     ):  ...

[View in documentation](modular_aya_vision.py_docs.md)

### `vision_tower`

Occurrences: 1

Context: ...l the hidden states.         image_outputs = self.vision_tower(pixel_values, output_hidden_states=True, **kwargs...

[View in documentation](modular_aya_vision.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ... should either be in `[0, ...,             config.vocab_size]` or -100 (see `input_ids` docstring). Tokens wit...

[View in documentation](modular_aya_vision.py_docs.md)

