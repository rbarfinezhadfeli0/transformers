# Keywords: modeling_fuyu.py

**File**: `src/transformers/models/fuyu/modeling_fuyu.py`
**Keywords extracted**: 118

---

## Keyword Index

### `AutoModel`

Occurrences: 2

Context: ...nedModel from ...models.auto.modeling_auto import AutoModel from ...utils import auto_docstring, can_return_t...

[View in documentation](modeling_fuyu.py_docs.md)

### `Cache`

Occurrences: 3

Context: ... from torch import nn  from ...cache_utils import Cache from ...generation import GenerationMixin from .....

[View in documentation](modeling_fuyu.py_docs.md)

### `CausalLMOutputWithPast`

Occurrences: 4

Context: ...t GenerationMixin from ...modeling_outputs import CausalLMOutputWithPast from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_fuyu.py_docs.md)

### `FloatTensor`

Occurrences: 10

Context: ...        Args:             word_embeddings (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_s...

[View in documentation](modeling_fuyu.py_docs.md)

### `FuyuConfig`

Occurrences: 4

Context: ...rn_tuple, logging from .configuration_fuyu import FuyuConfig   logger = logging.get_logger(__name__)   @auto_d...

[View in documentation](modeling_fuyu.py_docs.md)

### `FuyuForCausalLM`

Occurrences: 4

Context: ...tioned on image patches and text.     """ ) class FuyuForCausalLM(FuyuPreTrainedModel, GenerationMixin):     _check...

[View in documentation](modeling_fuyu.py_docs.md)

### `FuyuModel`

Occurrences: 3

Context: ...without a language modeling head.     """ ) class FuyuModel(FuyuPreTrainedModel):     _checkpoint_conversion_...

[View in documentation](modeling_fuyu.py_docs.md)

### `FuyuPreTrainedModel`

Occurrences: 4

Context: ...ging.get_logger(__name__)   @auto_docstring class FuyuPreTrainedModel(PreTrainedModel):     config: FuyuConfig     base...

[View in documentation](modeling_fuyu.py_docs.md)

### `FuyuProcessor`

Occurrences: 2

Context: ...   ```python         >>> from transformers import FuyuProcessor, FuyuForCausalLM         >>> from PIL import Imag...

[View in documentation](modeling_fuyu.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ache_utils import Cache from ...generation import GenerationMixin from ...modeling_outputs import CausalLMOutputWit...

[View in documentation](modeling_fuyu.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_fuyu.py_docs.md)

### `Image`

Occurrences: 5

Context: ...:             raise ValueError(                 f"Image features and image tokens do not match: tokens: {...

[View in documentation](modeling_fuyu.py_docs.md)

### `LongTensor`

Occurrences: 9

Context: ...nt.             image_patch_input_indices (`torch.LongTensor` of shape `(batch_size, sequence_length)`):      ...

[View in documentation](modeling_fuyu.py_docs.md)

### `Optional`

Occurrences: 25

Context: ...se. """PyTorch Fuyu model."""  from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_fuyu.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...salLMOutputWithPast from ...modeling_utils import PreTrainedModel from ...models.auto.modeling_auto import AutoMode...

[View in documentation](modeling_fuyu.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Fuyu model."""  from typing import Optional, Unio...

[View in documentation](modeling_fuyu.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...== len(continuous_embeddings)):             raise ValueError(                 f"Batch sizes must match! Got {l...

[View in documentation](modeling_fuyu.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...language_model.model": "language_model"}      def __init__(self, config: FuyuConfig):         super().__init...

[View in documentation](modeling_fuyu.py_docs.md)

### `as_tuple`

Occurrences: 1

Context: ...onzero(image_patch_input_indices[batch_idx] >= 0, as_tuple=True)[0]             # Next look up those indices...

[View in documentation](modeling_fuyu.py_docs.md)

### `attention_mask`

Occurrences: 9

Context: ...s_indices: Optional[torch.Tensor] = None,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modeling_fuyu.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...deling_auto import AutoModel from ...utils import auto_docstring, can_return_tuple, logging from .configuration_fu...

[View in documentation](modeling_fuyu.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...odel(PreTrainedModel):     config: FuyuConfig     base_model_prefix = "fuyu"     input_modalities = ["image", "text"]...

[View in documentation](modeling_fuyu.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...tokens=7)         >>> generation_text = processor.batch_decode(generated_ids[:, -7:], skip_special_tokens=True) ...

[View in documentation](modeling_fuyu.py_docs.md)

### `batch_idx`

Occurrences: 8

Context: ..._embeddings = word_embeddings.clone()         for batch_idx in range(word_embeddings.shape[0]):             #...

[View in documentation](modeling_fuyu.py_docs.md)

### `batch_size`

Occurrences: 13

Context: ...  word_embeddings (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):                ...

[View in documentation](modeling_fuyu.py_docs.md)

### `cache_position`

Occurrences: 4

Context: ...None,         image_patches_indices=None,         cache_position=None,         **kwargs,     ):         # Overwrit...

[View in documentation](modeling_fuyu.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...Union  import torch from torch import nn  from ...cache_utils import Cache from ...generation import Generation...

[View in documentation](modeling_fuyu.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ...rt AutoModel from ...utils import auto_docstring, can_return_tuple, logging from .configuration_fuyu import FuyuConf...

[View in documentation](modeling_fuyu.py_docs.md)

### `configuration_fuyu`

Occurrences: 1

Context: ...t auto_docstring, can_return_tuple, logging from .configuration_fuyu import FuyuConfig   logger = logging.get_logger(_...

[View in documentation](modeling_fuyu.py_docs.md)

### `continuous_embeddings`

Occurrences: 10

Context: ...f,         word_embeddings: torch.Tensor,         continuous_embeddings: list[torch.Tensor],         image_patch_input_in...

[View in documentation](modeling_fuyu.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...cement = "past_key_values"   @auto_docstring(     custom_intro="""     The Fuyu model which consists of a vision...

[View in documentation](modeling_fuyu.py_docs.md)

### `dst_indices`

Occurrences: 3

Context: ...h content from continuous_embeddings.             dst_indices = torch.nonzero(image_patch_input_indices[batch_i...

[View in documentation](modeling_fuyu.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...s_keys = {"lm_head.weight": "model.language_model.embed_tokens.weight"}      def __init__(self, config: FuyuConf...

[View in documentation](modeling_fuyu.py_docs.md)

### `expand_as`

Occurrences: 1

Context: ...ial_image_mask = special_image_mask.unsqueeze(-1).expand_as(inputs_embeds).to(inputs_embeds.device)         n...

[View in documentation](modeling_fuyu.py_docs.md)

### `forward`

Occurrences: 3

Context: ...n special_image_mask      @auto_docstring     def forward(         self,         input_ids: Optional[torch....

[View in documentation](modeling_fuyu.py_docs.md)

### `from_config`

Occurrences: 1

Context: ...ocab_size         self.language_model = AutoModel.from_config(config.text_config)         self.vision_embed_tok...

[View in documentation](modeling_fuyu.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...t requests          >>> processor = FuyuProcessor.from_pretrained("adept/fuyu-8b")         >>> model = FuyuForCausa...

[View in documentation](modeling_fuyu.py_docs.md)

### `gather_continuous_embeddings`

Occurrences: 1

Context: ...elf):         return self.language_model      def gather_continuous_embeddings(         self,         word_embeddings: torch.Ten...

[View in documentation](modeling_fuyu.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ...       >>> outputs = model(**inputs)          >>> generated_ids = model.generate(**inputs, max_new_tokens=7)     ...

[View in documentation](modeling_fuyu.py_docs.md)

### `generation_text`

Occurrences: 2

Context: ....generate(**inputs, max_new_tokens=7)         >>> generation_text = processor.batch_decode(generated_ids[:, -7:], s...

[View in documentation](modeling_fuyu.py_docs.md)

### `get_decoder`

Occurrences: 3

Context: ...):         self.language_model = decoder      def get_decoder(self):         return self.language_model      de...

[View in documentation](modeling_fuyu.py_docs.md)

### `get_image_features`

Occurrences: 2

Context: ...      )         return output_embeddings      def get_image_features(self, pixel_values: torch.FloatTensor, **kwargs):...

[View in documentation](modeling_fuyu.py_docs.md)

### `get_input_embeddings`

Occurrences: 6

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.language_model.get_inp...

[View in documentation](modeling_fuyu.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...uration_fuyu import FuyuConfig   logger = logging.get_logger(__name__)   @auto_docstring class FuyuPreTrainedM...

[View in documentation](modeling_fuyu.py_docs.md)

### `get_placeholder_mask`

Occurrences: 2

Context: ...       ]         return patch_embeddings      def get_placeholder_mask(         self, input_ids: torch.LongTensor, input...

[View in documentation](modeling_fuyu.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...         past_key_values_length = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_fuyu.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...nnels, config.hidden_size         )          self.gradient_checkpointing = False         # Initialize weights and apply fi...

[View in documentation](modeling_fuyu.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...* config.patch_size * config.num_channels, config.hidden_size         )          self.gradient_checkpointing = ...

[View in documentation](modeling_fuyu.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ... FA2 kwargs yet, TODO: raushan         )          hidden_states = outputs[0]         # Only compute necessary log...

[View in documentation](modeling_fuyu.py_docs.md)

### `image_features`

Occurrences: 5

Context: ...rch.LongTensor, inputs_embeds: torch.FloatTensor, image_features: torch.FloatTensor     ):         """         Obt...

[View in documentation](modeling_fuyu.py_docs.md)

### `image_patch_input_indices`

Occurrences: 8

Context: ...ontinuous_embeddings: list[torch.Tensor],         image_patch_input_indices: torch.Tensor,     ) -> torch.Tensor:         """...

[View in documentation](modeling_fuyu.py_docs.md)

### `image_patches`

Occurrences: 13

Context: ...patch_size_ x patch_size x num_channels ]         image_patches: Optional[torch.Tensor] = None,         image_pat...

[View in documentation](modeling_fuyu.py_docs.md)

### `image_patches_indices`

Occurrences: 11

Context: ...e_patches: Optional[torch.Tensor] = None,         image_patches_indices: Optional[torch.Tensor] = None,         attention...

[View in documentation](modeling_fuyu.py_docs.md)

### `image_size`

Occurrences: 2

Context: ...FloatTensor` of shape `(batch_size, num_channels, image_size, image_size)`):                 The tensors corre...

[View in documentation](modeling_fuyu.py_docs.md)

### `image_token_id`

Occurrences: 2

Context: ...dings()(                 torch.tensor(self.config.image_token_id, dtype=torch.long, device=inputs_embeds.device)  ...

[View in documentation](modeling_fuyu.py_docs.md)

### `input_ids`

Occurrences: 22

Context: ...    Tensor of indices of the image patches in the input_ids tensor.         """         if not (word_embeddin...

[View in documentation](modeling_fuyu.py_docs.md)

### `input_is`

Occurrences: 1

Context: ...     raise ValueError("You have to specify either input_is or inputs_embeds")          if position_ids is No...

[View in documentation](modeling_fuyu.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...ig: FuyuConfig     base_model_prefix = "fuyu"     input_modalities = ["image", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_fuyu.py_docs.md)

### `inputs_embeds`

Occurrences: 30

Context: ..._mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTensor, image_features: torch.FloatTe...

[View in documentation](modeling_fuyu.py_docs.md)

### `language_model`

Occurrences: 13

Context: ...nedModel):     _checkpoint_conversion_mapping = {"language_model.model": "language_model"}      def __init__(self,...

[View in documentation](modeling_fuyu.py_docs.md)

### `lm_head`

Occurrences: 5

Context: ...el.vision_embed_tokens",         "^language_model.lm_head": "lm_head",     }     _tied_weights_keys = {"lm_...

[View in documentation](modeling_fuyu.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...      return_dict: Optional[bool] = None,         logits_to_keep: Optional[int] = 0,         **kwargs,     ) -> Un...

[View in documentation](modeling_fuyu.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(                 logits=logits, labels=labels, vo...

[View in documentation](modeling_fuyu.py_docs.md)

### `masked_scatter`

Occurrences: 1

Context: ...      )             inputs_embeds = inputs_embeds.masked_scatter(special_image_mask, patch_embeddings)          ou...

[View in documentation](modeling_fuyu.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...     >>> generated_ids = model.generate(**inputs, max_new_tokens=7)         >>> generation_text = processor.batch_...

[View in documentation](modeling_fuyu.py_docs.md)

### `model_inputs`

Occurrences: 4

Context: ...ant to forward image inputs to the model          model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modeling_fuyu.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ..._utils import PreTrainedModel from ...models.auto.modeling_auto import AutoModel from ...utils import auto_docstr...

[View in documentation](modeling_fuyu.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_outputs import CausalLMOutputWithPast from ...modeling_ut...

[View in documentation](modeling_fuyu.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ing_outputs import CausalLMOutputWithPast from ...modeling_utils import PreTrainedModel from ...models.auto.modeli...

[View in documentation](modeling_fuyu.py_docs.md)

### `n_image_features`

Occurrences: 2

Context: ...s(inputs_embeds).to(inputs_embeds.device)         n_image_features = image_features.shape[0] * image_features.shape[...

[View in documentation](modeling_fuyu.py_docs.md)

### `n_image_tokens`

Occurrences: 2

Context: ... input_ids == self.config.image_token_id          n_image_tokens = special_image_mask.sum()         special_image_...

[View in documentation](modeling_fuyu.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...   config.patch_size * config.patch_size * config.num_channels, config.hidden_size         )          self.gradi...

[View in documentation](modeling_fuyu.py_docs.md)

### `num_image_embeddings`

Occurrences: 2

Context: ... batch size. Each entry is shape                 [num_image_embeddings, hidden], and num_image_embeddings needs to match...

[View in documentation](modeling_fuyu.py_docs.md)

### `num_patches`

Occurrences: 1

Context: ...dings (`torch.FloatTensor` of shape `(batch_size, num_patches, hidden_size)`):                 Tensor of contin...

[View in documentation](modeling_fuyu.py_docs.md)

### `num_total_patches`

Occurrences: 4

Context: ...[torch.LongTensor] = None,         # [batch_size, num_total_patches, patch_size_ x patch_size x num_channels ]       ...

[View in documentation](modeling_fuyu.py_docs.md)

### `output_attentions`

Occurrences: 14

Context: ...        use_cache: Optional[bool] = None,         output_attentions: Optional[bool] = None,         output_hidden_sta...

[View in documentation](modeling_fuyu.py_docs.md)

### `output_embeddings`

Occurrences: 4

Context: ...ord_embeddings.shape[0]=}"             )          output_embeddings = word_embeddings.clone()         for batch_idx i...

[View in documentation](modeling_fuyu.py_docs.md)

### `output_hidden_states`

Occurrences: 14

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_fuyu.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.text_config.voca...

[View in documentation](modeling_fuyu.py_docs.md)

### `padding_idx`

Occurrences: 1

Context: ...g):         super().__init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = c...

[View in documentation](modeling_fuyu.py_docs.md)

### `past_key_values`

Occurrences: 14

Context: ...t_modules = []     _skip_keys_device_placement = "past_key_values"   @auto_docstring(     custom_intro="""     The ...

[View in documentation](modeling_fuyu.py_docs.md)

### `past_key_values_length`

Occurrences: 3

Context: ...is not None else inputs_embeds.device             past_key_values_length = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_fuyu.py_docs.md)

### `patch_embeddings`

Occurrences: 7

Context: ...sponding to the input images.         """         patch_embeddings = [             self.vision_embed_tokens(patch.to...

[View in documentation](modeling_fuyu.py_docs.md)

### `patch_size`

Occurrences: 6

Context: ...sion_embed_tokens = nn.Linear(             config.patch_size * config.patch_size * config.num_channels, config...

[View in documentation](modeling_fuyu.py_docs.md)

### `patch_size_`

Occurrences: 4

Context: ...= None,         # [batch_size, num_total_patches, patch_size_ x patch_size x num_channels ]         image_patch...

[View in documentation](modeling_fuyu.py_docs.md)

### `pixel_values`

Occurrences: 3

Context: ...tput_embeddings      def get_image_features(self, pixel_values: torch.FloatTensor, **kwargs):         """       ...

[View in documentation](modeling_fuyu.py_docs.md)

### `position_ids`

Occurrences: 10

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modeling_fuyu.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_fuyu.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...attentions=outputs.attentions,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modeling_fuyu.py_docs.md)

### `requests`

Occurrences: 2

Context: ...     >>> from PIL import Image         >>> import requests          >>> processor = FuyuProcessor.from_pretr...

[View in documentation](modeling_fuyu.py_docs.md)

### `return_dict`

Occurrences: 11

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         **kwargs,     ) -...

[View in documentation](modeling_fuyu.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...>>> inputs = processor(images=image, text=prompt, return_tensors="pt")         >>> outputs = model(**inputs)      ...

[View in documentation](modeling_fuyu.py_docs.md)

### `seq_length`

Occurrences: 3

Context: ...if input_ids is not None:             batch_size, seq_length = input_ids.shape         elif inputs_embeds is n...

[View in documentation](modeling_fuyu.py_docs.md)

### `sequence_length`

Occurrences: 5

Context: ...dings (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):                 Tensor of word e...

[View in documentation](modeling_fuyu.py_docs.md)

### `set_decoder`

Occurrences: 3

Context: ...nguage_model.set_input_embeddings(value)      def set_decoder(self, decoder):         self.language_model = dec...

[View in documentation](modeling_fuyu.py_docs.md)

### `set_input_embeddings`

Occurrences: 4

Context: ...lf.language_model.get_input_embeddings()      def set_input_embeddings(self, value):         self.language_model.set_inp...

[View in documentation](modeling_fuyu.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...t = processor.batch_decode(generated_ids[:, -7:], skip_special_tokens=True)         >>> print(generation_text[0])      ...

[View in documentation](modeling_fuyu.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_fuyu.py_docs.md)

### `special_image_mask`

Occurrences: 11

Context: ...    """         if input_ids is None:             special_image_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modeling_fuyu.py_docs.md)

### `src_indices`

Occurrences: 4

Context: ...eplace the values in word_embeddings.             src_indices = image_patch_input_indices[batch_idx][dst_indice...

[View in documentation](modeling_fuyu.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...uyu"     input_modalities = ["image", "text"]     supports_gradient_checkpointing = True     _supports_attention_backend = True    ...

[View in documentation](modeling_fuyu.py_docs.md)

### `text_config`

Occurrences: 7

Context: ...fig.pad_token_id         self.vocab_size = config.text_config.vocab_size         self.language_model = AutoMode...

[View in documentation](modeling_fuyu.py_docs.md)

### `torch`

Occurrences: 38

Context: ...l."""  from typing import Optional, Union  import torch from torch import nn  from ...cache_utils import ...

[View in documentation](modeling_fuyu.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...    Examples:          ```python         >>> from transformers import FuyuProcessor, FuyuForCausalLM         >>>...

[View in documentation](modeling_fuyu.py_docs.md)

### `typing`

Occurrences: 1

Context: ...nder the License. """PyTorch Fuyu model."""  from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_fuyu.py_docs.md)

### `use_cache`

Occurrences: 14

Context: ...beds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None,         output_attentions...

[View in documentation](modeling_fuyu.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if input_ids is not None and inputs_embe...

[View in documentation](modeling_fuyu.py_docs.md)

### `vision_embed_tokens`

Occurrences: 5

Context: ...odel.from_config(config.text_config)         self.vision_embed_tokens = nn.Linear(             config.patch_size * conf...

[View in documentation](modeling_fuyu.py_docs.md)

### `vocab_size`

Occurrences: 7

Context: ...lf.padding_idx = config.pad_token_id         self.vocab_size = config.text_config.vocab_size         self.lang...

[View in documentation](modeling_fuyu.py_docs.md)

### `word_embeddings`

Occurrences: 9

Context: ...ther_continuous_embeddings(         self,         word_embeddings: torch.Tensor,         continuous_embeddings: lis...

[View in documentation](modeling_fuyu.py_docs.md)

