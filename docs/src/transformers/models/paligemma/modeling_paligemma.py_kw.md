# Keywords: modeling_paligemma.py

**File**: `src/transformers/models/paligemma/modeling_paligemma.py`
**Keywords extracted**: 169

---

## Keyword Index

### `AutoModel`

Occurrences: 3

Context: ...n_return_tuple,     logging, ) from ..auto import AutoModel from .configuration_paligemma import PaliGemmaCon...

[View in documentation](modeling_paligemma.py_docs.md)

### `AutoProcessor`

Occurrences: 4

Context: ...ort requests         >>> from transformers import AutoProcessor, PaliGemmaForConditionalGeneration          >>> m...

[View in documentation](modeling_paligemma.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 2

Context: ...shAttentionKwargs from ...modeling_outputs import BaseModelOutputWithPast from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_paligemma.py_docs.md)

### `Cache`

Occurrences: 8

Context: ... from torch import nn  from ...cache_utils import Cache from ...configuration_utils import PreTrainedConf...

[View in documentation](modeling_paligemma.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...h PaliGemmamodel."""  from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_paligemma.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...ate from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_paligemma.py_docs.md)

### `FloatTensor`

Occurrences: 21

Context: ...thPast):     r"""     image_hidden_states (`torch.FloatTensor`, *optional*):         A `torch.FloatTensor` of s...

[View in documentation](modeling_paligemma.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...import PreTrainedConfig from ...generation import GenerationMixin from ...masking_utils import create_masks_for_gen...

[View in documentation](modeling_paligemma.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_paligemma.py_docs.md)

### `Image`

Occurrences: 6

Context: ...rns:             image_features (`torch.Tensor`): Image feature tensor of shape `(num_images, image_lengt...

[View in documentation](modeling_paligemma.py_docs.md)

### `LlavaModel`

Occurrences: 2

Context: ...ied from transformers.models.llava.modeling_llava.LlavaModel.get_input_embeddings with Llava->PaliGemma     de...

[View in documentation](modeling_paligemma.py_docs.md)

### `LongTensor`

Occurrences: 13

Context: ..._placeholder_mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTensor, image_features...

[View in documentation](modeling_paligemma.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...ng_utils import Unpack from ...utils import (     ModelOutput,     TransformersKwargs,     auto_docstring,     ...

[View in documentation](modeling_paligemma.py_docs.md)

### `Optional`

Occurrences: 46

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_paligemma.py_docs.md)

### `PaliGemma`

Occurrences: 3

Context: ...ocstring(     custom_intro="""     Base class for PaliGemma causal language model (or autoregressive) outputs...

[View in documentation](modeling_paligemma.py_docs.md)

### `PaliGemmaCausalLMOutputWithPast`

Occurrences: 3

Context: ...odel (or autoregressive) outputs.     """ ) class PaliGemmaCausalLMOutputWithPast(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_paligemma.py_docs.md)

### `PaliGemmaConfig`

Occurrences: 5

Context: ...rt AutoModel from .configuration_paligemma import PaliGemmaConfig   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](modeling_paligemma.py_docs.md)

### `PaliGemmaForConditionalGeneration`

Occurrences: 6

Context: ...      >>> from transformers import AutoProcessor, PaliGemmaForConditionalGeneration          >>> model = PaliGemmaForConditionalGener...

[View in documentation](modeling_paligemma.py_docs.md)

### `PaliGemmaModel`

Occurrences: 3

Context: ... without language modeling head.,     """ ) class PaliGemmaModel(PaliGemmaPreTrainedModel):     _checkpoint_conver...

[View in documentation](modeling_paligemma.py_docs.md)

### `PaliGemmaMultiModalProjector`

Occurrences: 3

Context: ...tates: Optional[torch.FloatTensor] = None   class PaliGemmaMultiModalProjector(nn.Module):     def __init__(self, config: PaliGe...

[View in documentation](modeling_paligemma.py_docs.md)

### `PaliGemmaPreTrainedModel`

Occurrences: 4

Context: ...r_generate(**mask_kwargs)   @auto_docstring class PaliGemmaPreTrainedModel(PreTrainedModel):     config: PaliGemmaConfig    ...

[View in documentation](modeling_paligemma.py_docs.md)

### `PaliGemmamodel`

Occurrences: 1

Context: ...s and # limitations under the License. """PyTorch PaliGemmamodel."""  from collections.abc import Callable from da...

[View in documentation](modeling_paligemma.py_docs.md)

### `PaligemmaModelOutputWithPast`

Occurrences: 3

Context: ...ith hidden states and attentions.     """ ) class PaligemmaModelOutputWithPast(BaseModelOutputWithPast):     r"""     image_hidd...

[View in documentation](modeling_paligemma.py_docs.md)

### `PreTrainedConfig`

Occurrences: 3

Context: ...s import Cache from ...configuration_utils import PreTrainedConfig from ...generation import GenerationMixin from .....

[View in documentation](modeling_paligemma.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ModelOutputWithPast from ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_paligemma.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch PaliGemmamodel."""  from collections.abc import C...

[View in documentation](modeling_paligemma.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...ing head (scores for each vocabulary token before SoftMax).     past_key_values (`Cache`, *optional*, retur...

[View in documentation](modeling_paligemma.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...npack from ...utils import (     ModelOutput,     TransformersKwargs,     auto_docstring,     can_return_tuple,     lo...

[View in documentation](modeling_paligemma.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...t PreTrainedModel from ...processing_utils import Unpack from ...utils import (     ModelOutput,     Trans...

[View in documentation](modeling_paligemma.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...raining and token_type_ids is None:         raise ValueError("`token_type_ids` is required as a model input wh...

[View in documentation](modeling_paligemma.py_docs.md)

### `__init__`

Occurrences: 6

Context: ... PaliGemmaMultiModalProjector(nn.Module):     def __init__(self, config: PaliGemmaConfig):         super()._...

[View in documentation](modeling_paligemma.py_docs.md)

### `accepts_loss_kwargs`

Occurrences: 1

Context: ...t divide the loss based on num_items_in_batch     accepts_loss_kwargs = False      def __init__(self, config: PaliGemma...

[View in documentation](modeling_paligemma.py_docs.md)

### `attention_mask`

Occurrences: 15

Context: ...rainedConfig,     input_embeds: torch.Tensor,     attention_mask: Optional[torch.Tensor],     cache_position: torc...

[View in documentation](modeling_paligemma.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ...rt (     ModelOutput,     TransformersKwargs,     auto_docstring,     can_return_tuple,     logging, ) from ..auto...

[View in documentation](modeling_paligemma.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...PreTrainedModel):     config: PaliGemmaConfig     base_model_prefix = ""     input_modalities = ["image", "text"]    ...

[View in documentation](modeling_paligemma.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ...= model.generate(**inputs,)         >>> processor.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modeling_paligemma.py_docs.md)

### `batch_idx`

Occurrences: 5

Context: ... is None:         return None      def inner_mask(batch_idx: int, head_idx: int, q_idx: int, kv_idx: int) -> ...

[View in documentation](modeling_paligemma.py_docs.md)

### `batch_size`

Occurrences: 6

Context: ...tional*):         A `torch.FloatTensor` of size `(batch_size, num_images, sequence_length, hidden_size)`.     ...

[View in documentation](modeling_paligemma.py_docs.md)

### `cache_position`

Occurrences: 21

Context: ...,     attention_mask: Optional[torch.Tensor],     cache_position: torch.Tensor,     past_key_values: Optional[Cach...

[View in documentation](modeling_paligemma.py_docs.md)

### `cache_utils`

Occurrences: 2

Context: ...Union  import torch from torch import nn  from ...cache_utils import Cache from ...configuration_utils import P...

[View in documentation](modeling_paligemma.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ...,     TransformersKwargs,     auto_docstring,     can_return_tuple,     logging, ) from ..auto import AutoModel from...

[View in documentation](modeling_paligemma.py_docs.md)

### `causal_mask_mapping`

Occurrences: 3

Context: ...ared by e.g. `generate`         if not isinstance(causal_mask_mapping := attention_mask, dict):             causal_mask...

[View in documentation](modeling_paligemma.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 2

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "Where is the cat standing?\nsn...

[View in documentation](modeling_paligemma.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... the License. """PyTorch PaliGemmamodel."""  from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_paligemma.py_docs.md)

### `configuration_paligemma`

Occurrences: 1

Context: ...    logging, ) from ..auto import AutoModel from .configuration_paligemma import PaliGemmaConfig   logger = logging.get_log...

[View in documentation](modeling_paligemma.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...port nn  from ...cache_utils import Cache from ...configuration_utils import PreTrainedConfig from ...generation import...

[View in documentation](modeling_paligemma.py_docs.md)

### `create_causal_mask_mapping`

Occurrences: 3

Context: ...k & same_image_block      return inner_mask   def create_causal_mask_mapping(     config: PreTrainedConfig,     input_embeds: ...

[View in documentation](modeling_paligemma.py_docs.md)

### `create_masks_for_generate`

Occurrences: 5

Context: ...port GenerationMixin from ...masking_utils import create_masks_for_generate from ...modeling_flash_attention_utils import Fla...

[View in documentation](modeling_paligemma.py_docs.md)

### `custom_intro`

Occurrences: 4

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Base class for Paligemma outputs, with hi...

[View in documentation](modeling_paligemma.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_paligemma.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...el."""  from collections.abc import Callable from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_paligemma.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...ature tensor of shape `(num_images, image_length, embed_dim)`).         """         image_outputs = self.visi...

[View in documentation](modeling_paligemma.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...s_keys = {"lm_head.weight": "model.language_model.embed_tokens.weight"}      def __init__(self, config: PaliGemm...

[View in documentation](modeling_paligemma.py_docs.md)

### `expand_as`

Occurrences: 1

Context: ...ial_image_mask = special_image_mask.unsqueeze(-1).expand_as(inputs_embeds).to(inputs_embeds.device)         n...

[View in documentation](modeling_paligemma.py_docs.md)

### `forward`

Occurrences: 4

Context: ...vision_config.projection_dim, bias=True)      def forward(self, image_features):         hidden_states = se...

[View in documentation](modeling_paligemma.py_docs.md)

### `from`

Occurrences: 24

Context: ...under the License. """PyTorch PaliGemmamodel."""  from collections.abc import Callable from dataclasses ...

[View in documentation](modeling_paligemma.py_docs.md)

### `from_config`

Occurrences: 2

Context: ...t__(config)         self.vision_tower = AutoModel.from_config(config=config.vision_config)         self.multi_m...

[View in documentation](modeling_paligemma.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...    >>> model = PaliGemmaForConditionalGeneration.from_pretrained("google/paligemma2-3b-mix-224")         >>> proce...

[View in documentation](modeling_paligemma.py_docs.md)

### `full_like`

Occurrences: 1

Context: ...ds = torch.where(is_image, image_group_ids, torch.full_like(token_type_ids, -1))         mask_kwargs["or_mask...

[View in documentation](modeling_paligemma.py_docs.md)

### `generate_ids`

Occurrences: 4

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(**inputs,)         >>> processor...

[View in documentation](modeling_paligemma.py_docs.md)

### `get_decoder`

Occurrences: 3

Context: ...):         self.language_model = decoder      def get_decoder(self):         return self.language_model      de...

[View in documentation](modeling_paligemma.py_docs.md)

### `get_image_features`

Occurrences: 4

Context: ...elf):         return self.language_model      def get_image_features(self, pixel_values: torch.FloatTensor):         "...

[View in documentation](modeling_paligemma.py_docs.md)

### `get_input_embeddings`

Occurrences: 7

Context: ...ansformers.models.llava.modeling_llava.LlavaModel.get_input_embeddings with Llava->PaliGemma     def get_input_embedding...

[View in documentation](modeling_paligemma.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ligemma import PaliGemmaConfig   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_paligemma.py_docs.md)

### `get_placeholder_mask`

Occurrences: 2

Context: ...size**0.5)         return image_features      def get_placeholder_mask(         self, input_ids: torch.LongTensor, input...

[View in documentation](modeling_paligemma.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_paligemma.py_docs.md)

### `get_text_config`

Occurrences: 2

Context: ...g")      mask_kwargs = {         "config": config.get_text_config(),         "input_embeds": input_embeds,         ...

[View in documentation](modeling_paligemma.py_docs.md)

### `head_idx`

Occurrences: 1

Context: ...  return None      def inner_mask(batch_idx: int, head_idx: int, q_idx: int, kv_idx: int) -> bool:         #...

[View in documentation](modeling_paligemma.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...f size `(batch_size, num_images, sequence_length, hidden_size)`.         image_hidden_states of the model produ...

[View in documentation](modeling_paligemma.py_docs.md)

### `hidden_states`

Occurrences: 9

Context: ...e     past_key_values: Optional[Cache] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None     at...

[View in documentation](modeling_paligemma.py_docs.md)

### `image_features`

Occurrences: 18

Context: ...projection_dim, bias=True)      def forward(self, image_features):         hidden_states = self.linear(image_featu...

[View in documentation](modeling_paligemma.py_docs.md)

### `image_group_ids`

Occurrences: 9

Context: ...(     token_type_ids: Optional[torch.Tensor],     image_group_ids: Optional[torch.Tensor], ) -> Optional[Callable]:...

[View in documentation](modeling_paligemma.py_docs.md)

### `image_group_ids_at_kv_idx`

Occurrences: 4

Context: ....shape[1], image_group_ids_at_q_idx, -1)          image_group_ids_at_kv_idx = image_group_ids[batch_idx, safe_kv_idx]        ...

[View in documentation](modeling_paligemma.py_docs.md)

### `image_group_ids_at_q_idx`

Occurrences: 4

Context: ...s.shape[1], token_type_ids_at_kv_idx, 0)          image_group_ids_at_q_idx = image_group_ids[batch_idx, safe_q_idx]         ...

[View in documentation](modeling_paligemma.py_docs.md)

### `image_hidden_states`

Occurrences: 9

Context: ...utWithPast(BaseModelOutputWithPast):     r"""     image_hidden_states (`torch.FloatTensor`, *optional*):         A `tor...

[View in documentation](modeling_paligemma.py_docs.md)

### `image_length`

Occurrences: 1

Context: ...or`): Image feature tensor of shape `(num_images, image_length, embed_dim)`).         """         image_outputs ...

[View in documentation](modeling_paligemma.py_docs.md)

### `image_outputs`

Occurrences: 2

Context: ..., image_length, embed_dim)`).         """         image_outputs = self.vision_tower(pixel_values)         selecte...

[View in documentation](modeling_paligemma.py_docs.md)

### `image_token_id`

Occurrences: 4

Context: ...dings()(                 torch.tensor(self.config.image_token_id, dtype=torch.long, device=inputs_embeds.device)  ...

[View in documentation](modeling_paligemma.py_docs.md)

### `inner_mask`

Occurrences: 2

Context: ...en_type_ids is None:         return None      def inner_mask(batch_idx: int, head_idx: int, q_idx: int, kv_idx...

[View in documentation](modeling_paligemma.py_docs.md)

### `input_embeds`

Occurrences: 7

Context: ...l_mask_mapping(     config: PreTrainedConfig,     input_embeds: torch.Tensor,     attention_mask: Optional[torch...

[View in documentation](modeling_paligemma.py_docs.md)

### `input_ids`

Occurrences: 19

Context: ...ures      def get_placeholder_mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTens...

[View in documentation](modeling_paligemma.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...g: PaliGemmaConfig     base_model_prefix = ""     input_modalities = ["image", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_paligemma.py_docs.md)

### `inputs_embeds`

Occurrences: 29

Context: ..._mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTensor, image_features: torch.FloatTe...

[View in documentation](modeling_paligemma.py_docs.md)

### `is_image`

Occurrences: 4

Context: ...prev images and to itself bidirectionally         is_image = (token_type_ids == 1).to(cache_position.device)...

[View in documentation](modeling_paligemma.py_docs.md)

### `is_image_block`

Occurrences: 2

Context: ...shape[1], image_group_ids_at_kv_idx, -1)          is_image_block = (token_type_ids_at_q_idx == 1) & (token_type_id...

[View in documentation](modeling_paligemma.py_docs.md)

### `is_initialized`

Occurrences: 1

Context: ... = past_key_values is None or not past_key_values.is_initialized or pixel_values is not None      if maybe_is_prom...

[View in documentation](modeling_paligemma.py_docs.md)

### `is_previous_image`

Occurrences: 2

Context: ..._type_ids == 1).to(cache_position.device)         is_previous_image = nn.functional.pad(is_image, (1, 0), value=0)[:,...

[View in documentation](modeling_paligemma.py_docs.md)

### `is_prompt`

Occurrences: 1

Context: ...ition_ids": position_ids,     }     # NOTE: this `is_prompt` logic is not flawless, it fails when we're using...

[View in documentation](modeling_paligemma.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...l_values: Optional[torch.FloatTensor] = None,     is_training: bool = False,     **kwargs, ) -> dict:     """  ...

[View in documentation](modeling_paligemma.py_docs.md)

### `kv_cache`

Occurrences: 1

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidden-states (k...

[View in documentation](modeling_paligemma.py_docs.md)

### `kv_idx`

Occurrences: 6

Context: ...tion adds the correct offsets to the `q_idx` and `kv_idx` as the torch API can only accept lengths,     no...

[View in documentation](modeling_paligemma.py_docs.md)

### `language_model`

Occurrences: 16

Context: ...nedModel):     _checkpoint_conversion_mapping = {"language_model.model": "language_model"}     # we are filtering ...

[View in documentation](modeling_paligemma.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...s)         selected_image_feature = image_outputs.last_hidden_state         image_features = self.multi_modal_project...

[View in documentation](modeling_paligemma.py_docs.md)

### `llm_input_ids`

Occurrences: 4

Context: ...put_ids == self.config.image_token_id             llm_input_ids = input_ids.clone()             llm_input_ids[spe...

[View in documentation](modeling_paligemma.py_docs.md)

### `lm_head`

Occurrences: 5

Context: ....multi_modal_projector",         "^language_model.lm_head": "lm_head",     }     _tied_weights_keys = {"lm_...

[View in documentation](modeling_paligemma.py_docs.md)

### `logits_to_keep`

Occurrences: 7

Context: ...      return_dict: Optional[bool] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_paligemma.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(                 logits=logits, labels=labels, vo...

[View in documentation](modeling_paligemma.py_docs.md)

### `mask_kwargs`

Occurrences: 3

Context: ...is required as a model input when training")      mask_kwargs = {         "config": config.get_text_config(),  ...

[View in documentation](modeling_paligemma.py_docs.md)

### `masked_scatter`

Occurrences: 1

Context: ...      )             inputs_embeds = inputs_embeds.masked_scatter(special_image_mask, image_features)          # It...

[View in documentation](modeling_paligemma.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...masking_utils import create_masks_for_generate from ...modeling...

[View in documentation](modeling_paligemma.py_docs.md)

### `maybe_is_prompt`

Occurrences: 3

Context: ...data values, which is not compile-compatible.     maybe_is_prompt = past_key_values is None or not past_key_values....

[View in documentation](modeling_paligemma.py_docs.md)

### `model_inputs`

Occurrences: 5

Context: ...position_ids` and `pixel_values` handling         model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modeling_paligemma.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...ng_utils import create_masks_for_generate from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_outp...

[View in documentation](modeling_paligemma.py_docs.md)

### `modeling_llava`

Occurrences: 2

Context: ...it()      # Copied from transformers.models.llava.modeling_llava.LlavaModel.get_input_embeddings with Llava->PaliG...

[View in documentation](modeling_paligemma.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_outputs import BaseModelOutputWithPast from ...modeling_u...

[View in documentation](modeling_paligemma.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ng_outputs import BaseModelOutputWithPast from ...modeling_utils import PreTrainedModel from ...processing_utils i...

[View in documentation](modeling_paligemma.py_docs.md)

### `multi_modal_projector`

Occurrences: 6

Context: ..._config(config=config.vision_config)         self.multi_modal_projector = PaliGemmaMultiModalProjector(config)         se...

[View in documentation](modeling_paligemma.py_docs.md)

### `n_image_features`

Occurrences: 2

Context: ...s(inputs_embeds).to(inputs_embeds.device)         n_image_features = image_features.shape[0] * image_features.shape[...

[View in documentation](modeling_paligemma.py_docs.md)

### `n_image_tokens`

Occurrences: 2

Context: ... input_ids == self.config.image_token_id          n_image_tokens = special_image_mask.sum()         special_image_...

[View in documentation](modeling_paligemma.py_docs.md)

### `new_image_start`

Occurrences: 2

Context: ...al.pad(is_image, (1, 0), value=0)[:, :-1]         new_image_start = is_image & ~is_previous_image         image_gro...

[View in documentation](modeling_paligemma.py_docs.md)

### `num_images`

Occurrences: 3

Context: ...      A `torch.FloatTensor` of size `(batch_size, num_images, sequence_length, hidden_size)`.         image_hi...

[View in documentation](modeling_paligemma.py_docs.md)

### `num_items_in_batch`

Occurrences: 1

Context: ...s/labels so we shouldn't divide the loss based on num_items_in_batch     accepts_loss_kwargs = False      def __init__...

[View in documentation](modeling_paligemma.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...pe[1] > 1:                 token_type_ids = torch.ones_like(input_embeds)[:, :, 0]      # Logic originally co...

[View in documentation](modeling_paligemma.py_docs.md)

### `or_mask_function`

Occurrences: 1

Context: ...ll_like(token_type_ids, -1))         mask_kwargs["or_mask_function"] = token_type_ids_mask_function(             tok...

[View in documentation](modeling_paligemma.py_docs.md)

### `output_attentions`

Occurrences: 14

Context: ...        use_cache: Optional[bool] = None,         output_attentions: Optional[bool] = None,         output_hidden_sta...

[View in documentation](modeling_paligemma.py_docs.md)

### `output_hidden_states`

Occurrences: 14

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_paligemma.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...elf.language_model = language_model          self.pad_token_id = self.config.pad_token_id if self.config.pad_tok...

[View in documentation](modeling_paligemma.py_docs.md)

### `past_key_values`

Occurrences: 27

Context: ...es for each vocabulary token before SoftMax).     past_key_values (`Cache`, *optional*, returned when `use_cache=Tr...

[View in documentation](modeling_paligemma.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_paligemma.py_docs.md)

### `pixel_values`

Occurrences: 25

Context: ...oken_type_ids: Optional[torch.Tensor] = None,     pixel_values: Optional[torch.FloatTensor] = None,     is_train...

[View in documentation](modeling_paligemma.py_docs.md)

### `position_ids`

Occurrences: 21

Context: ...Tensor,     past_key_values: Optional[Cache],     position_ids: Optional[torch.Tensor],     token_type_ids: Opti...

[View in documentation](modeling_paligemma.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...et_text_config().dtype or self.dtype         self.post_init()      # Copied from transformers.models.llava.mo...

[View in documentation](modeling_paligemma.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...s=outputs.image_hidden_states,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modeling_paligemma.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...utils import (     ModelOut...

[View in documentation](modeling_paligemma.py_docs.md)

### `projection_dim`

Occurrences: 1

Context: ...g.vision_config.hidden_size, config.vision_config.projection_dim, bias=True)      def forward(self, image_features...

[View in documentation](modeling_paligemma.py_docs.md)

### `q_idx`

Occurrences: 6

Context: ...   This function adds the correct offsets to the `q_idx` and `kv_idx` as the torch API can only accept le...

[View in documentation](modeling_paligemma.py_docs.md)

### `requests`

Occurrences: 4

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import AutoProcesso...

[View in documentation](modeling_paligemma.py_docs.md)

### `return_dict`

Occurrences: 10

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         **kwargs: Unpack[...

[View in documentation](modeling_paligemma.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...>> inputs = processor(images=image, text=prompt,  return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modeling_paligemma.py_docs.md)

### `safe_kv_idx`

Occurrences: 3

Context: ..._idx < token_type_ids.shape[1], q_idx, 0)         safe_kv_idx = torch.where(kv_idx < token_type_ids.shape[1], k...

[View in documentation](modeling_paligemma.py_docs.md)

### `safe_q_idx`

Occurrences: 3

Context: ...ment` we workaround it with `torch.where`         safe_q_idx = torch.where(q_idx < token_type_ids.shape[1], q_...

[View in documentation](modeling_paligemma.py_docs.md)

### `same_image_block`

Occurrences: 2

Context: ...x == 1) & (token_type_ids_at_kv_idx == 1)         same_image_block = image_group_ids_at_q_idx == image_group_ids_at_...

[View in documentation](modeling_paligemma.py_docs.md)

### `selected_image_feature`

Occurrences: 2

Context: ...outputs = self.vision_tower(pixel_values)         selected_image_feature = image_outputs.last_hidden_state         image_f...

[View in documentation](modeling_paligemma.py_docs.md)

### `sequence_length`

Occurrences: 5

Context: ...ch.FloatTensor` of size `(batch_size, num_images, sequence_length, hidden_size)`.         image_hidden_states of th...

[View in documentation](modeling_paligemma.py_docs.md)

### `set_decoder`

Occurrences: 3

Context: ...nguage_model.set_input_embeddings(value)      def set_decoder(self, decoder):         self.language_model = dec...

[View in documentation](modeling_paligemma.py_docs.md)

### `set_input_embeddings`

Occurrences: 5

Context: ...ansformers.models.llava.modeling_llava.LlavaModel.set_input_embeddings with Llava->PaliGemma     def set_input_embedding...

[View in documentation](modeling_paligemma.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...         >>> processor.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_paligemma.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_paligemma.py_docs.md)

### `special_image_mask`

Occurrences: 13

Context: ...    """         if input_ids is None:             special_image_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modeling_paligemma.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...= ""     input_modalities = ["image", "text"]     supports_gradient_checkpointing = True     _no_split_modules = ["PaliGemmaMultiMo...

[View in documentation](modeling_paligemma.py_docs.md)

### `text_config`

Occurrences: 11

Context: ...r` of shape `(batch_size, sequence_length, config.text_config.vocab_size)`):         Prediction scores of the l...

[View in documentation](modeling_paligemma.py_docs.md)

### `text_config_dtype`

Occurrences: 1

Context: ...fig.pad_token_id is not None else -1         self.text_config_dtype = self.config.get_text_config().dtype or self.dty...

[View in documentation](modeling_paligemma.py_docs.md)

### `token_type_ids`

Occurrences: 38

Context: ...en_states   def token_type_ids_mask_function(     token_type_ids: Optional[torch.Tensor],     image_group_ids: Opt...

[View in documentation](modeling_paligemma.py_docs.md)

### `token_type_ids_at_kv_idx`

Occurrences: 4

Context: ...ds.shape[1], token_type_ids_at_q_idx, 0)          token_type_ids_at_kv_idx = token_type_ids[batch_idx, safe_kv_idx]         ...

[View in documentation](modeling_paligemma.py_docs.md)

### `token_type_ids_at_q_idx`

Occurrences: 4

Context: ...dx < token_type_ids.shape[1], kv_idx, 0)          token_type_ids_at_q_idx = token_type_ids[batch_idx, safe_q_idx]         t...

[View in documentation](modeling_paligemma.py_docs.md)

### `token_type_ids_mask_function`

Occurrences: 2

Context: ...age_features)          return hidden_states   def token_type_ids_mask_function(     token_type_ids: Optional[torch.Tensor],     ...

[View in documentation](modeling_paligemma.py_docs.md)

### `torch`

Occurrences: 67

Context: ...aclass from typing import Optional, Union  import torch from torch import nn  from ...cache_utils import ...

[View in documentation](modeling_paligemma.py_docs.md)

### `transformers`

Occurrences: 5

Context: ... our [kv cache guide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidd...

[View in documentation](modeling_paligemma.py_docs.md)

### `transformers.models.llava.modeling_llava.LlavaModel.get_input_embeddings`

Occurrences: 1

Context: ...dtype         self.post_init()      # Copied from transformers.models.llava.modeling_llava.LlavaModel.get_input_embeddings with Llava->PaliGemma     def get_input_embedding...

[View in documentation](modeling_paligemma.py_docs.md)

### `transformers.models.llava.modeling_llava.LlavaModel.set_input_embeddings`

Occurrences: 1

Context: ...e_model.get_input_embeddings()      # Copied from transformers.models.llava.modeling_llava.LlavaModel.set_input_embeddings with Llava->PaliGemma     def set_input_embedding...

[View in documentation](modeling_paligemma.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_paligemma.py_docs.md)

### `use_cache`

Occurrences: 12

Context: ...t_key_values (`Cache`, *optional*, returned when `use_cache=True` is passed or when `config.use_cache=True`):...

[View in documentation](modeling_paligemma.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          # Replace image id with PAD if the image...

[View in documentation](modeling_paligemma.py_docs.md)

### `vision_config`

Occurrences: 3

Context: ...__init__()         self.linear = nn.Linear(config.vision_config.hidden_size, config.vision_config.projection_dim,...

[View in documentation](modeling_paligemma.py_docs.md)

### `vision_tower`

Occurrences: 6

Context: ...g):         super().__init__(config)         self.vision_tower = AutoModel.from_config(config=config.vision_conf...

[View in documentation](modeling_paligemma.py_docs.md)

### `vocab_size`

Occurrences: 11

Context: ...`(batch_size, sequence_length, config.text_config.vocab_size)`):         Prediction scores of the language mod...

[View in documentation](modeling_paligemma.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...- token_type_ids         else:             logger.warning_once(                 "The input may be the prompt, bu...

[View in documentation](modeling_paligemma.py_docs.md)

