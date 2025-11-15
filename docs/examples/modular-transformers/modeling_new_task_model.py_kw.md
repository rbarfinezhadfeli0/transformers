# Keywords: modeling_new_task_model.py

**File**: `examples/modular-transformers/modeling_new_task_model.py`
**Keywords extracted**: 179

---

## Keyword Index

### `AutoModel`

Occurrences: 3

Context: ...ing, can_return_tuple, logging from ..auto import AutoModel from .configuration_new_task_model import NewTask...

[View in documentation](modeling_new_task_model.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...ort requests         >>> from transformers import AutoProcessor, NewTaskModelForConditionalGeneration          >>...

[View in documentation](modeling_new_task_model.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 2

Context: ...shAttentionKwargs from ...modeling_outputs import BaseModelOutputWithPast from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_new_task_model.py_docs.md)

### `Cache`

Occurrences: 8

Context: ... from torch import nn  from ...cache_utils import Cache from ...configuration_utils import PreTrainedConf...

[View in documentation](modeling_new_task_model.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_new_task_model.py_docs.md)

### `ClassVar`

Occurrences: 2

Context: ...m dataclasses import dataclass from typing import ClassVar, Optional, Union  import torch from torch import ...

[View in documentation](modeling_new_task_model.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...ate from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_new_task_model.py_docs.md)

### `FloatTensor`

Occurrences: 21

Context: ...thPast):     r"""     image_hidden_states (`torch.FloatTensor`, *optional*):         A `torch.FloatTensor` of s...

[View in documentation](modeling_new_task_model.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...import PreTrainedConfig from ...generation import GenerationMixin from ...masking_utils import create_masks_for_gen...

[View in documentation](modeling_new_task_model.py_docs.md)

### `Image`

Occurrences: 4

Context: ...rns:             image_features (`torch.Tensor`): Image feature tensor of shape `(num_images, image_lengt...

[View in documentation](modeling_new_task_model.py_docs.md)

### `LongTensor`

Occurrences: 12

Context: ..._placeholder_mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTensor, image_features...

[View in documentation](modeling_new_task_model.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import ModelOutput, auto_docstring, can_return_tuple, logging from ....

[View in documentation](modeling_new_task_model.py_docs.md)

### `NewTaskModel`

Occurrences: 9

Context: ...ocstring(     custom_intro="""     Base class for NewTaskModel outputs, with hidden states and attentions.     "...

[View in documentation](modeling_new_task_model.py_docs.md)

### `NewTaskModelCausalLMOutputWithPast`

Occurrences: 2

Context: ...odel (or autoregressive) outputs.     """ ) class NewTaskModelCausalLMOutputWithPast(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_new_task_model.py_docs.md)

### `NewTaskModelConfig`

Occurrences: 4

Context: ...toModel from .configuration_new_task_model import NewTaskModelConfig   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](modeling_new_task_model.py_docs.md)

### `NewTaskModelForConditionalGeneration`

Occurrences: 2

Context: ...      >>> from transformers import AutoProcessor, NewTaskModelForConditionalGeneration          >>> model = NewTaskModelForConditionalGe...

[View in documentation](modeling_new_task_model.py_docs.md)

### `NewTaskModelForNewTask`

Occurrences: 1

Context: ... without language modeling head.,     """ ) class NewTaskModelForNewTask(NewTaskModelPreTrainedModel, GenerationMixin):   ...

[View in documentation](modeling_new_task_model.py_docs.md)

### `NewTaskModelModel`

Occurrences: 2

Context: ... without language modeling head.,     """ ) class NewTaskModelModel(NewTaskModelPreTrainedModel):     _checkpoint_con...

[View in documentation](modeling_new_task_model.py_docs.md)

### `NewTaskModelModelOutputWithPast`

Occurrences: 3

Context: ...ith hidden states and attentions.     """ ) class NewTaskModelModelOutputWithPast(BaseModelOutputWithPast):     r"""     image_hidd...

[View in documentation](modeling_new_task_model.py_docs.md)

### `NewTaskModelMultiModalProjector`

Occurrences: 3

Context: ...tates: Optional[torch.FloatTensor] = None   class NewTaskModelMultiModalProjector(nn.Module):     def __init__(self, config: NewTas...

[View in documentation](modeling_new_task_model.py_docs.md)

### `NewTaskModelPreTrainedModel`

Occurrences: 3

Context: ...     return hidden_states   @auto_docstring class NewTaskModelPreTrainedModel(PreTrainedModel):     config: NewTaskModelConfig ...

[View in documentation](modeling_new_task_model.py_docs.md)

### `NewTaskModelisn`

Occurrences: 1

Context: ...ule):         # important: this ported version of NewTaskModelisn't meant for training from scratch - only         ...

[View in documentation](modeling_new_task_model.py_docs.md)

### `PreTrainedConfig`

Occurrences: 3

Context: ...s import Cache from ...configuration_utils import PreTrainedConfig from ...generation import GenerationMixin from .....

[View in documentation](modeling_new_task_model.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ModelOutputWithPast from ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_new_task_model.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...ing head (scores for each vocabulary token before SoftMax).     past_key_values (`Cache`, *optional*, retur...

[View in documentation](modeling_new_task_model.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...t PreTrainedModel from ...processing_utils import Unpack from ...utils import ModelOutput, auto_docstring,...

[View in documentation](modeling_new_task_model.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...raining and token_type_ids is None:         raise ValueError("`token_type_ids` is required as a model input wh...

[View in documentation](modeling_new_task_model.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...wTaskModelMultiModalProjector(nn.Module):     def __init__(self, config: NewTaskModelConfig):         super(...

[View in documentation](modeling_new_task_model.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...e     _supports_attention_backend = True      def _init_weights(self, module):         # important: this ported v...

[View in documentation](modeling_new_task_model.py_docs.md)

### `accepts_loss_kwargs`

Occurrences: 1

Context: ...t divide the loss based on num_items_in_batch     accepts_loss_kwargs = False      def __init__(self, config: NewTaskMo...

[View in documentation](modeling_new_task_model.py_docs.md)

### `attention_mask`

Occurrences: 17

Context: ...rainedConfig,     input_embeds: torch.Tensor,     attention_mask: Optional[torch.Tensor],     cache_position: torc...

[View in documentation](modeling_new_task_model.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ...s import Unpack from ...utils import ModelOutput, auto_docstring, can_return_tuple, logging from ..auto import Aut...

[View in documentation](modeling_new_task_model.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...TrainedModel):     config: NewTaskModelConfig     base_model_prefix = ""     supports_gradient_checkpointing = True  ...

[View in documentation](modeling_new_task_model.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...= model.generate(**inputs,)         >>> processor.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modeling_new_task_model.py_docs.md)

### `batch_idx`

Occurrences: 5

Context: ... is None:         return None      def inner_mask(batch_idx: int, head_idx: int, q_idx: int, kv_idx: int) -> ...

[View in documentation](modeling_new_task_model.py_docs.md)

### `batch_size`

Occurrences: 9

Context: ...tional*):         A `torch.FloatTensor` of size `(batch_size, num_images, sequence_length, hidden_size)`.     ...

[View in documentation](modeling_new_task_model.py_docs.md)

### `cache_position`

Occurrences: 21

Context: ...,     attention_mask: Optional[torch.Tensor],     cache_position: torch.Tensor,     past_key_values: Optional[Cach...

[View in documentation](modeling_new_task_model.py_docs.md)

### `cache_utils`

Occurrences: 2

Context: ...Union  import torch from torch import nn  from ...cache_utils import Cache from ...configuration_utils import P...

[View in documentation](modeling_new_task_model.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ...from ...utils import ModelOutput, auto_docstring, can_return_tuple, logging from ..auto import AutoModel from .confi...

[View in documentation](modeling_new_task_model.py_docs.md)

### `causal_mask_mapping`

Occurrences: 3

Context: ...ared by e.g. `generate`         if not isinstance(causal_mask_mapping := attention_mask, dict):             causal_mask...

[View in documentation](modeling_new_task_model.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "Where is the cat standing?\nsn...

[View in documentation](modeling_new_task_model.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_new_task_model.py_docs.md)

### `configuration_new_task_model`

Occurrences: 1

Context: ...tuple, logging from ..auto import AutoModel from .configuration_new_task_model import NewTaskModelConfig   logger = logging.get_...

[View in documentation](modeling_new_task_model.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...port nn  from ...cache_utils import Cache from ...configuration_utils import PreTrainedConfig from ...generation import...

[View in documentation](modeling_new_task_model.py_docs.md)

### `create_causal_mask_mapping`

Occurrences: 3

Context: ...k & same_image_block      return inner_mask   def create_causal_mask_mapping(     config: PreTrainedConfig,     input_embeds: ...

[View in documentation](modeling_new_task_model.py_docs.md)

### `create_masks_for_generate`

Occurrences: 5

Context: ...port GenerationMixin from ...masking_utils import create_masks_for_generate from ...modeling_flash_attention_utils import Fla...

[View in documentation](modeling_new_task_model.py_docs.md)

### `custom_intro`

Occurrences: 4

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Base class for NewTaskModel outputs, with...

[View in documentation](modeling_new_task_model.py_docs.md)

### `custom_text_proj`

Occurrences: 2

Context: ...ding_dim = self.config.embedding_dim         self.custom_text_proj = nn.Linear(self.config.text_config.hidden_size, ...

[View in documentation](modeling_new_task_model.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import ClassVar, Optional, Union  imp...

[View in documentation](modeling_new_task_model.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨 from collections.abc import Callable from dataclasses import dataclass from typing import ClassVar, Opt...

[View in documentation](modeling_new_task_model.py_docs.md)

### `doc_input_ids`

Occurrences: 1

Context: ...ns.weight"}     main_input_name: ClassVar[str] = "doc_input_ids"  # transformers-related      def __init__(self, ...

[View in documentation](modeling_new_task_model.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...ature tensor of shape `(num_images, image_length, embed_dim)`).         """         image_outputs = self.visi...

[View in documentation](modeling_new_task_model.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...s_keys = {"lm_head.weight": "model.language_model.embed_tokens.weight"}     main_input_name: ClassVar[str] = "do...

[View in documentation](modeling_new_task_model.py_docs.md)

### `embedding_dim`

Occurrences: 3

Context: ...text_config.vocab_size, bias=False)          self.embedding_dim = self.config.embedding_dim         self.custom_t...

[View in documentation](modeling_new_task_model.py_docs.md)

### `examples`

Occurrences: 1

Context: ...       This file was automatically generated from examples/modular-transformers/modular_new_task_model.py. #...

[View in documentation](modeling_new_task_model.py_docs.md)

### `expand_as`

Occurrences: 1

Context: ...ial_image_mask = special_image_mask.unsqueeze(-1).expand_as(inputs_embeds).to(inputs_embeds.device)         n...

[View in documentation](modeling_new_task_model.py_docs.md)

### `forward`

Occurrences: 5

Context: ...vision_config.projection_dim, bias=True)      def forward(self, image_features):         hidden_states = se...

[View in documentation](modeling_new_task_model.py_docs.md)

### `from`

Occurrences: 23

Context: ...#           This file was automatically generated from examples/modular-transformers/modular_new_task_mo...

[View in documentation](modeling_new_task_model.py_docs.md)

### `from_config`

Occurrences: 2

Context: ...t__(config)         self.vision_tower = AutoModel.from_config(config=config.vision_config)         self.multi_m...

[View in documentation](modeling_new_task_model.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ... >>> model = NewTaskModelForConditionalGeneration.from_pretrained("google/new_task_model2-3b-mix-224")         >>> ...

[View in documentation](modeling_new_task_model.py_docs.md)

### `full_like`

Occurrences: 1

Context: ...ds = torch.where(is_image, image_group_ids, torch.full_like(token_type_ids, -1))         mask_kwargs["or_mask...

[View in documentation](modeling_new_task_model.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(**inputs,)         >>> processor...

[View in documentation](modeling_new_task_model.py_docs.md)

### `get_decoder`

Occurrences: 3

Context: ...):         self.language_model = decoder      def get_decoder(self):         return self.language_model      de...

[View in documentation](modeling_new_task_model.py_docs.md)

### `get_image_features`

Occurrences: 4

Context: ...elf):         return self.language_model      def get_image_features(self, pixel_values: torch.FloatTensor):         "...

[View in documentation](modeling_new_task_model.py_docs.md)

### `get_input_embeddings`

Occurrences: 6

Context: ...e or self.dtype         self.post_init()      def get_input_embeddings(self):         return self.language_model.get_inp...

[View in documentation](modeling_new_task_model.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...odel import NewTaskModelConfig   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_new_task_model.py_docs.md)

### `get_placeholder_mask`

Occurrences: 2

Context: ...size**0.5)         return image_features      def get_placeholder_mask(         self, input_ids: torch.LongTensor, input...

[View in documentation](modeling_new_task_model.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_new_task_model.py_docs.md)

### `get_text_config`

Occurrences: 3

Context: ...ttr(self.config, "initializer_range", self.config.get_text_config().initializer_range)          if isinstance(modul...

[View in documentation](modeling_new_task_model.py_docs.md)

### `head_idx`

Occurrences: 1

Context: ...  return None      def inner_mask(batch_idx: int, head_idx: int, q_idx: int, kv_idx: int) -> bool:         #...

[View in documentation](modeling_new_task_model.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...f size `(batch_size, num_images, sequence_length, hidden_size)`.         image_hidden_states of the model produ...

[View in documentation](modeling_new_task_model.py_docs.md)

### `hidden_states`

Occurrences: 6

Context: ...e     past_key_values: Optional[Cache] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None     at...

[View in documentation](modeling_new_task_model.py_docs.md)

### `image_features`

Occurrences: 18

Context: ...projection_dim, bias=True)      def forward(self, image_features):         hidden_states = self.linear(image_featu...

[View in documentation](modeling_new_task_model.py_docs.md)

### `image_group_ids`

Occurrences: 9

Context: ...(     token_type_ids: Optional[torch.Tensor],     image_group_ids: Optional[torch.Tensor], ) -> Optional[Callable]:...

[View in documentation](modeling_new_task_model.py_docs.md)

### `image_group_ids_at_kv_idx`

Occurrences: 4

Context: ....shape[1], image_group_ids_at_q_idx, -1)          image_group_ids_at_kv_idx = image_group_ids[batch_idx, safe_kv_idx]        ...

[View in documentation](modeling_new_task_model.py_docs.md)

### `image_group_ids_at_q_idx`

Occurrences: 4

Context: ...s.shape[1], token_type_ids_at_kv_idx, 0)          image_group_ids_at_q_idx = image_group_ids[batch_idx, safe_q_idx]         ...

[View in documentation](modeling_new_task_model.py_docs.md)

### `image_hidden_states`

Occurrences: 7

Context: ...utWithPast(BaseModelOutputWithPast):     r"""     image_hidden_states (`torch.FloatTensor`, *optional*):         A `tor...

[View in documentation](modeling_new_task_model.py_docs.md)

### `image_length`

Occurrences: 1

Context: ...or`): Image feature tensor of shape `(num_images, image_length, embed_dim)`).         """         image_outputs ...

[View in documentation](modeling_new_task_model.py_docs.md)

### `image_outputs`

Occurrences: 2

Context: ..., image_length, embed_dim)`).         """         image_outputs = self.vision_tower(pixel_values)         selecte...

[View in documentation](modeling_new_task_model.py_docs.md)

### `image_token_id`

Occurrences: 4

Context: ...dings()(                 torch.tensor(self.config.image_token_id, dtype=torch.long, device=inputs_embeds.device)  ...

[View in documentation](modeling_new_task_model.py_docs.md)

### `initializer_range`

Occurrences: 2

Context: ...d fine-tuning         std = getattr(self.config, "initializer_range", self.config.get_text_config().initializer_range...

[View in documentation](modeling_new_task_model.py_docs.md)

### `inner_mask`

Occurrences: 2

Context: ...en_type_ids is None:         return None      def inner_mask(batch_idx: int, head_idx: int, q_idx: int, kv_idx...

[View in documentation](modeling_new_task_model.py_docs.md)

### `input_embeds`

Occurrences: 7

Context: ...l_mask_mapping(     config: PreTrainedConfig,     input_embeds: torch.Tensor,     attention_mask: Optional[torch...

[View in documentation](modeling_new_task_model.py_docs.md)

### `input_ids`

Occurrences: 18

Context: ...ures      def get_placeholder_mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTens...

[View in documentation](modeling_new_task_model.py_docs.md)

### `inputs_embeds`

Occurrences: 29

Context: ..._mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTensor, image_features: torch.FloatTe...

[View in documentation](modeling_new_task_model.py_docs.md)

### `is_image`

Occurrences: 4

Context: ...prev images and to itself bidirectionally         is_image = (token_type_ids == 1).to(cache_position.device)...

[View in documentation](modeling_new_task_model.py_docs.md)

### `is_image_block`

Occurrences: 2

Context: ...shape[1], image_group_ids_at_kv_idx, -1)          is_image_block = (token_type_ids_at_q_idx == 1) & (token_type_id...

[View in documentation](modeling_new_task_model.py_docs.md)

### `is_initialized`

Occurrences: 1

Context: ... = past_key_values is None or not past_key_values.is_initialized or pixel_values is not None      if maybe_is_prom...

[View in documentation](modeling_new_task_model.py_docs.md)

### `is_previous_image`

Occurrences: 2

Context: ..._type_ids == 1).to(cache_position.device)         is_previous_image = nn.functional.pad(is_image, (1, 0), value=0)[:,...

[View in documentation](modeling_new_task_model.py_docs.md)

### `is_prompt`

Occurrences: 1

Context: ...ition_ids": position_ids,     }     # NOTE: this `is_prompt` logic is not flawless, it fails when we're using...

[View in documentation](modeling_new_task_model.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...l_values: Optional[torch.FloatTensor] = None,     is_training: bool = False,     **kwargs, ) -> dict:     """  ...

[View in documentation](modeling_new_task_model.py_docs.md)

### `kv_cache`

Occurrences: 1

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidden-states (k...

[View in documentation](modeling_new_task_model.py_docs.md)

### `kv_idx`

Occurrences: 6

Context: ...tion adds the correct offsets to the `q_idx` and `kv_idx` as the torch API can only accept lengths,     no...

[View in documentation](modeling_new_task_model.py_docs.md)

### `language_model`

Occurrences: 20

Context: ...nedModel):     _checkpoint_conversion_mapping = {"language_model.model": "language_model"}     # we are filtering ...

[View in documentation](modeling_new_task_model.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...s)         selected_image_feature = image_outputs.last_hidden_state         image_features = self.multi_modal_project...

[View in documentation](modeling_new_task_model.py_docs.md)

### `last_hidden_states`

Occurrences: 2

Context: ...its_to_keep=num_logits_to_keep,         )         last_hidden_states = vlm_outputs.hidden_states[-1]  # (batch_size, s...

[View in documentation](modeling_new_task_model.py_docs.md)

### `llm_input_ids`

Occurrences: 4

Context: ...put_ids == self.config.image_token_id             llm_input_ids = input_ids.clone()             llm_input_ids[spe...

[View in documentation](modeling_new_task_model.py_docs.md)

### `lm_head`

Occurrences: 4

Context: ....multi_modal_projector",         "^language_model.lm_head": "lm_head",     }     _tied_weights_keys = {"lm_...

[View in documentation](modeling_new_task_model.py_docs.md)

### `logits_to_keep`

Occurrences: 3

Context: ...en_type_ids=None,         use_cache=True,         logits_to_keep=None,         labels=None,         **kwargs,     ...

[View in documentation](modeling_new_task_model.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...: "model.language_model.embed_tokens.weight"}     main_input_name: ClassVar[str] = "doc_input_ids"  # transformers-...

[View in documentation](modeling_new_task_model.py_docs.md)

### `mask_kwargs`

Occurrences: 3

Context: ...is required as a model input when training")      mask_kwargs = {         "config": config.get_text_config(),  ...

[View in documentation](modeling_new_task_model.py_docs.md)

### `masked_scatter`

Occurrences: 1

Context: ...      )             inputs_embeds = inputs_embeds.masked_scatter(special_image_mask, image_features)          # It...

[View in documentation](modeling_new_task_model.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...masking_utils import create_masks_for_generate from ...modeling...

[View in documentation](modeling_new_task_model.py_docs.md)

### `maybe_is_prompt`

Occurrences: 3

Context: ...data values, which is not compile-compatible.     maybe_is_prompt = past_key_values is None or not past_key_values....

[View in documentation](modeling_new_task_model.py_docs.md)

### `mean_resizing`

Occurrences: 2

Context: ...s: Optional[int] = None, pad_to_multiple_of=None, mean_resizing=True     ) -> nn.Embedding:         model_embeds ...

[View in documentation](modeling_new_task_model.py_docs.md)

### `model_embeds`

Occurrences: 5

Context: ...mean_resizing=True     ) -> nn.Embedding:         model_embeds = self.language_model.resize_token_embeddings(new...

[View in documentation](modeling_new_task_model.py_docs.md)

### `model_inputs`

Occurrences: 5

Context: ...position_ids` and `pixel_values` handling         model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modeling_new_task_model.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...ng_utils import create_masks_for_generate from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_outp...

[View in documentation](modeling_new_task_model.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_outputs import BaseModelOutputWithPast from ...modeling_u...

[View in documentation](modeling_new_task_model.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ng_outputs import BaseModelOutputWithPast from ...modeling_utils import PreTrainedModel from ...processing_utils i...

[View in documentation](modeling_new_task_model.py_docs.md)

### `modular_new_task_model`

Occurrences: 2

Context: ...ally generated from examples/modular-transformers/modular_new_task_model.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_new_task_model.py_docs.md)

### `multi_modal_projector`

Occurrences: 6

Context: ..._config(config=config.vision_config)         self.multi_modal_projector = NewTaskModelMultiModalProjector(config)        ...

[View in documentation](modeling_new_task_model.py_docs.md)

### `n_image_features`

Occurrences: 2

Context: ...s(inputs_embeds).to(inputs_embeds.device)         n_image_features = image_features.shape[0] * image_features.shape[...

[View in documentation](modeling_new_task_model.py_docs.md)

### `n_image_tokens`

Occurrences: 2

Context: ... input_ids == self.config.image_token_id          n_image_tokens = special_image_mask.sum()         special_image_...

[View in documentation](modeling_new_task_model.py_docs.md)

### `new_image_start`

Occurrences: 2

Context: ...al.pad(is_image, (1, 0), value=0)[:, :-1]         new_image_start = is_image & ~is_previous_image         image_gro...

[View in documentation](modeling_new_task_model.py_docs.md)

### `new_num_tokens`

Occurrences: 2

Context: ...)      def resize_token_embeddings(         self, new_num_tokens: Optional[int] = None, pad_to_multiple_of=None, m...

[View in documentation](modeling_new_task_model.py_docs.md)

### `num_embeddings`

Occurrences: 3

Context: ...self.config.text_config.vocab_size = model_embeds.num_embeddings         self.config.vocab_size = model_embeds.num...

[View in documentation](modeling_new_task_model.py_docs.md)

### `num_images`

Occurrences: 3

Context: ...      A `torch.FloatTensor` of size `(batch_size, num_images, sequence_length, hidden_size)`.         image_hi...

[View in documentation](modeling_new_task_model.py_docs.md)

### `num_items_in_batch`

Occurrences: 1

Context: ...s/labels so we shouldn't divide the loss based on num_items_in_batch     accepts_loss_kwargs = False      def __init__...

[View in documentation](modeling_new_task_model.py_docs.md)

### `num_logits_to_keep`

Occurrences: 3

Context: ...      return_dict: Optional[bool] = None,         num_logits_to_keep: int = 0,     ) -> Union[tuple, NewTaskModelCausa...

[View in documentation](modeling_new_task_model.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...pe[1] > 1:                 token_type_ids = torch.ones_like(input_embeds)[:, :, 0]      # Logic originally co...

[View in documentation](modeling_new_task_model.py_docs.md)

### `or_mask_function`

Occurrences: 1

Context: ...ll_like(token_type_ids, -1))         mask_kwargs["or_mask_function"] = token_type_ids_mask_function(             tok...

[View in documentation](modeling_new_task_model.py_docs.md)

### `output_attentions`

Occurrences: 10

Context: ...        use_cache: Optional[bool] = None,         output_attentions: Optional[bool] = None,         output_hidden_sta...

[View in documentation](modeling_new_task_model.py_docs.md)

### `output_hidden_states`

Occurrences: 9

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_new_task_model.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 2

Context: ...      self, new_num_tokens: Optional[int] = None, pad_to_multiple_of=None, mean_resizing=True     ) -> nn.Embedding:  ...

[View in documentation](modeling_new_task_model.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...elf.language_model = language_model          self.pad_token_id = self.config.pad_token_id if self.config.pad_tok...

[View in documentation](modeling_new_task_model.py_docs.md)

### `past_key_values`

Occurrences: 25

Context: ...es for each vocabulary token before SoftMax).     past_key_values (`Cache`, *optional*, returned when `use_cache=Tr...

[View in documentation](modeling_new_task_model.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_new_task_model.py_docs.md)

### `pixel_values`

Occurrences: 25

Context: ...oken_type_ids: Optional[torch.Tensor] = None,     pixel_values: Optional[torch.FloatTensor] = None,     is_train...

[View in documentation](modeling_new_task_model.py_docs.md)

### `position_ids`

Occurrences: 21

Context: ...Tensor,     past_key_values: Optional[Cache],     position_ids: Optional[torch.Tensor],     token_type_ids: Opti...

[View in documentation](modeling_new_task_model.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...et_text_config().dtype or self.dtype         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_new_task_model.py_docs.md)

### `prefixed_mapping`

Occurrences: 3

Context: ...     prefix = "model.language_model."             prefixed_mapping = {                 f"{prefix}{target}": f"{prefi...

[View in documentation](modeling_new_task_model.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...      return (embeddings,) + vlm_outputs      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modeling_new_task_model.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...utils import ModelOutput, a...

[View in documentation](modeling_new_task_model.py_docs.md)

### `projection_dim`

Occurrences: 1

Context: ...g.vision_config.hidden_size, config.vision_config.projection_dim, bias=True)      def forward(self, image_features...

[View in documentation](modeling_new_task_model.py_docs.md)

### `q_idx`

Occurrences: 6

Context: ...   This function adds the correct offsets to the `q_idx` and `kv_idx` as the torch API can only accept le...

[View in documentation](modeling_new_task_model.py_docs.md)

### `requests`

Occurrences: 2

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import AutoProcesso...

[View in documentation](modeling_new_task_model.py_docs.md)

### `resize_token_embeddings`

Occurrences: 2

Context: ...ems() if k != "pixel_values"},         )      def resize_token_embeddings(         self, new_num_tokens: Optional[int] = No...

[View in documentation](modeling_new_task_model.py_docs.md)

### `return_dict`

Occurrences: 7

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         **kwargs: Unpack[...

[View in documentation](modeling_new_task_model.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...>> inputs = processor(images=image, text=prompt,  return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modeling_new_task_model.py_docs.md)

### `safe_kv_idx`

Occurrences: 3

Context: ..._idx < token_type_ids.shape[1], q_idx, 0)         safe_kv_idx = torch.where(kv_idx < token_type_ids.shape[1], k...

[View in documentation](modeling_new_task_model.py_docs.md)

### `safe_q_idx`

Occurrences: 3

Context: ...ment` we workaround it with `torch.where`         safe_q_idx = torch.where(q_idx < token_type_ids.shape[1], q_...

[View in documentation](modeling_new_task_model.py_docs.md)

### `same_image_block`

Occurrences: 2

Context: ...x == 1) & (token_type_ids_at_kv_idx == 1)         same_image_block = image_group_ids_at_q_idx == image_group_ids_at_...

[View in documentation](modeling_new_task_model.py_docs.md)

### `scratch`

Occurrences: 1

Context: ...sion of NewTaskModelisn't meant for training from scratch - only         # inference and fine-tuning       ...

[View in documentation](modeling_new_task_model.py_docs.md)

### `selected_image_feature`

Occurrences: 2

Context: ...outputs = self.vision_tower(pixel_values)         selected_image_feature = image_outputs.last_hidden_state         image_f...

[View in documentation](modeling_new_task_model.py_docs.md)

### `sequence_length`

Occurrences: 8

Context: ...ch.FloatTensor` of size `(batch_size, num_images, sequence_length, hidden_size)`.         image_hidden_states of th...

[View in documentation](modeling_new_task_model.py_docs.md)

### `set_decoder`

Occurrences: 3

Context: ...nguage_model.set_input_embeddings(value)      def set_decoder(self, decoder):         self.language_model = dec...

[View in documentation](modeling_new_task_model.py_docs.md)

### `set_input_embeddings`

Occurrences: 4

Context: ...lf.language_model.get_input_embeddings()      def set_input_embeddings(self, value):         self.language_model.set_inp...

[View in documentation](modeling_new_task_model.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> processor.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_new_task_model.py_docs.md)

### `special_image_mask`

Occurrences: 13

Context: ...    """         if input_ids is None:             special_image_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modeling_new_task_model.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...NewTaskModelConfig     base_model_prefix = ""     supports_gradient_checkpointing = True     _no_split_modules = ["NewTaskModelMult...

[View in documentation](modeling_new_task_model.py_docs.md)

### `text_config`

Occurrences: 10

Context: ...r` of shape `(batch_size, sequence_length, config.text_config.vocab_size)`):         Prediction scores of the l...

[View in documentation](modeling_new_task_model.py_docs.md)

### `text_config_dtype`

Occurrences: 1

Context: ...fig.pad_token_id is not None else -1         self.text_config_dtype = self.config.get_text_config().dtype or self.dty...

[View in documentation](modeling_new_task_model.py_docs.md)

### `token_type_ids`

Occurrences: 38

Context: ...s.zero_()   def token_type_ids_mask_function(     token_type_ids: Optional[torch.Tensor],     image_group_ids: Opt...

[View in documentation](modeling_new_task_model.py_docs.md)

### `token_type_ids_at_kv_idx`

Occurrences: 4

Context: ...ds.shape[1], token_type_ids_at_q_idx, 0)          token_type_ids_at_kv_idx = token_type_ids[batch_idx, safe_kv_idx]         ...

[View in documentation](modeling_new_task_model.py_docs.md)

### `token_type_ids_at_q_idx`

Occurrences: 4

Context: ...dx < token_type_ids.shape[1], kv_idx, 0)          token_type_ids_at_q_idx = token_type_ids[batch_idx, safe_q_idx]         t...

[View in documentation](modeling_new_task_model.py_docs.md)

### `token_type_ids_mask_function`

Occurrences: 2

Context: ...t None:                 module.bias.zero_()   def token_type_ids_mask_function(     token_type_ids: Optional[torch.Tensor],     ...

[View in documentation](modeling_new_task_model.py_docs.md)

### `torch`

Occurrences: 65

Context: ...m typing import ClassVar, Optional, Union  import torch from torch import nn  from ...cache_utils import ...

[View in documentation](modeling_new_task_model.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...was automatically generated from examples/modular-transformers/modular_new_task_model.py. #               Do NOT...

[View in documentation](modeling_new_task_model.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import ClassVar, Optional, Union  import torch fr...

[View in documentation](modeling_new_task_model.py_docs.md)

### `use_cache`

Occurrences: 12

Context: ...t_key_values (`Cache`, *optional*, returned when `use_cache=True` is passed or when `config.use_cache=True`):...

[View in documentation](modeling_new_task_model.py_docs.md)

### `use_return_dict`

Occurrences: 1

Context: ..._dict if return_dict is not None else self.config.use_return_dict          # Replace image id with PAD if the image...

[View in documentation](modeling_new_task_model.py_docs.md)

### `vision_config`

Occurrences: 3

Context: ...__init__()         self.linear = nn.Linear(config.vision_config.hidden_size, config.vision_config.projection_dim,...

[View in documentation](modeling_new_task_model.py_docs.md)

### `vision_tower`

Occurrences: 6

Context: ...g):         super().__init__(config)         self.vision_tower = AutoModel.from_config(config=config.vision_conf...

[View in documentation](modeling_new_task_model.py_docs.md)

### `vlm_outputs`

Occurrences: 3

Context: ...        r"""         Returns:         """         vlm_outputs = super().forward(             input_ids=input_id...

[View in documentation](modeling_new_task_model.py_docs.md)

### `vocab_size`

Occurrences: 10

Context: ...`(batch_size, sequence_length, config.text_config.vocab_size)`):         Prediction scores of the language mod...

[View in documentation](modeling_new_task_model.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...- token_type_ids         else:             logger.warning_once(                 "The input may be the prompt, bu...

[View in documentation](modeling_new_task_model.py_docs.md)

