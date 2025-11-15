# Keywords: modeling_colqwen2.py

**File**: `src/transformers/models/colqwen2/modeling_colqwen2.py`
**Keywords extracted**: 96

---

## Keyword Index

### `AutoModelForImageTextToText`

Occurrences: 2

Context: ...l  from torch import nn  from transformers import AutoModelForImageTextToText  from ... import initialization as init from ...c...

[View in documentation](modeling_colqwen2.py_docs.md)

### `Cache`

Occurrences: 5

Context: ...initialization as init from ...cache_utils import Cache from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_colqwen2.py_docs.md)

### `ColPali`

Occurrences: 3

Context: ...docstring(     custom_intro="""     Following the ColPali approach, ColQwen2 leverages VLMs to construct ef...

[View in documentation](modeling_colqwen2.py_docs.md)

### `ColQwen2Config`

Occurrences: 3

Context: ...rch_available from .configuration_colqwen2 import ColQwen2Config   if is_torch_available():     import torch   @au...

[View in documentation](modeling_colqwen2.py_docs.md)

### `ColQwen2ForRetrieval`

Occurrences: 2

Context: ...uggingface.co/papers/2407.01449).     """ ) class ColQwen2ForRetrieval(ColQwen2PreTrainedModel):     _checkpoint_convers...

[View in documentation](modeling_colqwen2.py_docs.md)

### `ColQwen2ForRetrievalOutput`

Occurrences: 3

Context: ...s for ColQwen2 embeddings output.     """ ) class ColQwen2ForRetrievalOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_colqwen2.py_docs.md)

### `ColQwen2PreTrainedModel`

Occurrences: 3

Context: ...lable():     import torch   @auto_docstring class ColQwen2PreTrainedModel(PreTrainedModel):     config: ColQwen2Config     ...

[View in documentation](modeling_colqwen2.py_docs.md)

### `ColVision`

Occurrences: 1

Context: ... ...) of a document.      ColQwen2 is part of the ColVision model family, which was introduced with ColPali i...

[View in documentation](modeling_colqwen2.py_docs.md)

### `FloatTensor`

Occurrences: 6

Context: ...valOutput(ModelOutput):     r"""     loss (`torch.FloatTensor` of shape `(1,)`, *optional*, returned when `labe...

[View in documentation](modeling_colqwen2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modeling_colqwen2.py_docs.md)

### `LongTensor`

Occurrences: 6

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.T...

[View in documentation](modeling_colqwen2.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...utils import PreTrainedModel from ...utils import ModelOutput, auto_docstring, can_return_tuple, is_torch_avail...

[View in documentation](modeling_colqwen2.py_docs.md)

### `Optional`

Occurrences: 21

Context: ...m dataclasses import dataclass from typing import Optional  from torch import nn  from transformers import A...

[View in documentation](modeling_colqwen2.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ..._utils import Cache from ...modeling_utils import PreTrainedModel from ...utils import ModelOutput, auto_docstring,...

[View in documentation](modeling_colqwen2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...     _checkpoint_conversion_mapping = {}      def __init__(self, config: ColQwen2Config):         super().__...

[View in documentation](modeling_colqwen2.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...ts_flex_attn = True      @torch.no_grad()     def _init_weights(self, module):         std = (             self.c...

[View in documentation](modeling_colqwen2.py_docs.md)

### `attention_mask`

Occurrences: 7

Context: ...t_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modeling_colqwen2.py_docs.md)

### `auto_docstring`

Occurrences: 5

Context: ...PreTrainedModel from ...utils import ModelOutput, auto_docstring, can_return_tuple, is_torch_available from .confi...

[View in documentation](modeling_colqwen2.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...(PreTrainedModel):     config: ColQwen2Config     base_model_prefix = "model"     input_modalities = ["image", "text"...

[View in documentation](modeling_colqwen2.py_docs.md)

### `batch_size`

Occurrences: 6

Context: ...).     embeddings (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):         The emb...

[View in documentation](modeling_colqwen2.py_docs.md)

### `cache_position`

Occurrences: 3

Context: ...d_thw: Optional[torch.LongTensor] = None,         cache_position: Optional[torch.LongTensor] = None,     ) -> ColQ...

[View in documentation](modeling_colqwen2.py_docs.md)

### `cache_utils`

Occurrences: 2

Context: ...t  from ... import initialization as init from ...cache_utils import Cache from ...modeling_utils import PreTra...

[View in documentation](modeling_colqwen2.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ...from ...utils import ModelOutput, auto_docstring, can_return_tuple, is_torch_available from .configuration_colqwen2 ...

[View in documentation](modeling_colqwen2.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...e.padding_idx])   @dataclass @auto_docstring(     custom_intro="""     Base class for ColQwen2 embeddings output...

[View in documentation](modeling_colqwen2.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...tions under the License.  from dataclasses import dataclass from typing import Optional  from torch import nn...

[View in documentation](modeling_colqwen2.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from dataclasses import dataclass from typing import Optional  fro...

[View in documentation](modeling_colqwen2.py_docs.md)

### `document`

Occurrences: 4

Context: ...ficient multi-vector embeddings directly     from document images (“screenshots”) for document retrieval. Th...

[View in documentation](modeling_colqwen2.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...          inputs_embeds = self.vlm.language_model.embed_tokens(input_ids)              if pixel_values is not No...

[View in documentation](modeling_colqwen2.py_docs.md)

### `embedding_dim`

Occurrences: 3

Context: ...Text.from_config(config.vlm_config)          self.embedding_dim = self.config.embedding_dim         self.embeddin...

[View in documentation](modeling_colqwen2.py_docs.md)

### `embedding_proj_layer`

Occurrences: 3

Context: ...ding_dim = self.config.embedding_dim         self.embedding_proj_layer = nn.Linear(             self.config.vlm_config.t...

[View in documentation](modeling_colqwen2.py_docs.md)

### `expand_as`

Occurrences: 1

Context: ...f.config.vlm_config.image_token_id).unsqueeze(-1).expand_as(inputs_embeds)                 )                 ...

[View in documentation](modeling_colqwen2.py_docs.md)

### `forward`

Occurrences: 1

Context: ...    @can_return_tuple     @auto_docstring     def forward(         self,         input_ids: Optional[torch....

[View in documentation](modeling_colqwen2.py_docs.md)

### `from`

Occurrences: 12

Context: ...#           This file was automatically generated from src/transformers/models/colqwen2/modular_colqwen2...

[View in documentation](modeling_colqwen2.py_docs.md)

### `from_config`

Occurrences: 1

Context: ...e          self.vlm = AutoModelForImageTextToText.from_config(config.vlm_config)          self.embedding_dim = ...

[View in documentation](modeling_colqwen2.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...entions=vlm_output.attentions,         )      def get_input_embeddings(self):         return self.vlm.get_input_embeddin...

[View in documentation](modeling_colqwen2.py_docs.md)

### `get_output_embeddings`

Occurrences: 2

Context: ...    self.vlm.set_input_embeddings(value)      def get_output_embeddings(self):         return self.vlm.get_output_embeddi...

[View in documentation](modeling_colqwen2.py_docs.md)

### `get_rope_index`

Occurrences: 1

Context: ...       position_ids, rope_deltas = self.vlm.model.get_rope_index(             input_ids=input_ids,             ima...

[View in documentation](modeling_colqwen2.py_docs.md)

### `grid_thw`

Occurrences: 1

Context: ...     image_embeds = self.vlm.visual(pixel_values, grid_thw=image_grid_thw)                 image_mask = (   ...

[View in documentation](modeling_colqwen2.py_docs.md)

### `hidden_size`

Occurrences: 3

Context: ...atTensor` of shape `(batch_size, sequence_length, hidden_size)`):         The embeddings of the model.     past...

[View in documentation](modeling_colqwen2.py_docs.md)

### `hidden_states`

Occurrences: 3

Context: ...e     past_key_values: Optional[Cache] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None     at...

[View in documentation](modeling_colqwen2.py_docs.md)

### `image_embeds`

Occurrences: 4

Context: ...     if pixel_values is not None:                 image_embeds = self.vlm.visual(pixel_values, grid_thw=image_gr...

[View in documentation](modeling_colqwen2.py_docs.md)

### `image_grid_thw`

Occurrences: 10

Context: ...el_values: Optional[torch.Tensor] = None,         image_grid_thw: Optional[torch.LongTensor] = None,         cache...

[View in documentation](modeling_colqwen2.py_docs.md)

### `image_mask`

Occurrences: 2

Context: ..._values, grid_thw=image_grid_thw)                 image_mask = (                     (input_ids == self.config...

[View in documentation](modeling_colqwen2.py_docs.md)

### `image_token_id`

Occurrences: 1

Context: ...             (input_ids == self.config.vlm_config.image_token_id).unsqueeze(-1).expand_as(inputs_embeds)          ...

[View in documentation](modeling_colqwen2.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...port AutoModelForImageTextToText  from ... import initialization as init from ...cache_utils import Cache from ......

[View in documentation](modeling_colqwen2.py_docs.md)

### `initializer_range`

Occurrences: 3

Context: ... module):         std = (             self.config.initializer_range             if hasattr(self.config, "initializer_...

[View in documentation](modeling_colqwen2.py_docs.md)

### `input_ids`

Occurrences: 6

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modeling_colqwen2.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...olQwen2Config     base_model_prefix = "model"     input_modalities = ["image", "text"]     _no_split_modules = []   ...

[View in documentation](modeling_colqwen2.py_docs.md)

### `inputs_embeds`

Occurrences: 10

Context: ...abels: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modeling_colqwen2.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...rt ModelOutput, auto_docstring, can_return_tuple, is_torch_available from .configuration_colqwen2 import ColQwen2Confi...

[View in documentation](modeling_colqwen2.py_docs.md)

### `kv_cache`

Occurrences: 1

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidden-states (k...

[View in documentation](modeling_colqwen2.py_docs.md)

### `language_model`

Occurrences: 1

Context: ...eds is None:             inputs_embeds = self.vlm.language_model.embed_tokens(input_ids)              if pixel_val...

[View in documentation](modeling_colqwen2.py_docs.md)

### `last_hidden_states`

Occurrences: 2

Context: ...states if output_hidden_states else None          last_hidden_states = vlm_output[0]  # (batch_size, sequence_length, ...

[View in documentation](modeling_colqwen2.py_docs.md)

### `masked_scatter`

Occurrences: 1

Context: ...pe)                 inputs_embeds = inputs_embeds.masked_scatter(image_mask, image_embeds)          vlm_output = s...

[View in documentation](modeling_colqwen2.py_docs.md)

### `mean_resizing`

Occurrences: 3

Context: ...pad_to_multiple_of: Optional[int] = None,         mean_resizing: bool = True,     ) -> nn.Embedding:         mode...

[View in documentation](modeling_colqwen2.py_docs.md)

### `model_embeds`

Occurrences: 6

Context: ...zing: bool = True,     ) -> nn.Embedding:         model_embeds = self.vlm.resize_token_embeddings(             n...

[View in documentation](modeling_colqwen2.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... as init from ...cache_utils import Cache from ...modeling_utils import PreTrainedModel from ...utils import Model...

[View in documentation](modeling_colqwen2.py_docs.md)

### `new_embeddings`

Occurrences: 2

Context: ...embeddings()      def set_output_embeddings(self, new_embeddings):         self.vlm.set_output_embeddings(new_embe...

[View in documentation](modeling_colqwen2.py_docs.md)

### `new_num_tokens`

Occurrences: 3

Context: ...ef resize_token_embeddings(         self,         new_num_tokens: Optional[int] = None,         pad_to_multiple_of...

[View in documentation](modeling_colqwen2.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...= True     _supports_flex_attn = True      @torch.no_grad()     def _init_weights(self, module):         st...

[View in documentation](modeling_colqwen2.py_docs.md)

### `num_embeddings`

Occurrences: 4

Context: ....vlm_config.text_config.vocab_size = model_embeds.num_embeddings         self.config.vlm_config.vocab_size = model...

[View in documentation](modeling_colqwen2.py_docs.md)

### `num_images`

Occurrences: 1

Context: ...    image_grid_thw (`torch.LongTensor` of shape `(num_images, 3)`, *optional*):             The temporal, heig...

[View in documentation](modeling_colqwen2.py_docs.md)

### `num_patches_h`

Occurrences: 3

Context: ...d_thw: (batch_size, 3) where image_grid_thw[i] = (num_patches_h, num_patches_w, temporal_patch_size)             ...

[View in documentation](modeling_colqwen2.py_docs.md)

### `num_patches_w`

Occurrences: 3

Context: ...ize, 3) where image_grid_thw[i] = (num_patches_h, num_patches_w, temporal_patch_size)             offsets = image...

[View in documentation](modeling_colqwen2.py_docs.md)

### `output_attentions`

Occurrences: 7

Context: ...        use_cache: Optional[bool] = None,         output_attentions: Optional[bool] = None,         output_hidden_sta...

[View in documentation](modeling_colqwen2.py_docs.md)

### `output_hidden_states`

Occurrences: 8

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_colqwen2.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 3

Context: ...    new_num_tokens: Optional[int] = None,         pad_to_multiple_of: Optional[int] = None,         mean_resizing: boo...

[View in documentation](modeling_colqwen2.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...call, so it looses the flag             if module.padding_idx is not None and not getattr(module.weight, "_is_h...

[View in documentation](modeling_colqwen2.py_docs.md)

### `past_key_values`

Occurrences: 8

Context: ...size)`):         The embeddings of the model.     past_key_values (`Cache`, *optional*, returned when `use_cache=Tr...

[View in documentation](modeling_colqwen2.py_docs.md)

### `pixel_sequence`

Occurrences: 2

Context: ...       pixel_values = torch.cat(                 [pixel_sequence[:offset] for pixel_sequence, offset in zip(pixel_...

[View in documentation](modeling_colqwen2.py_docs.md)

### `pixel_values`

Occurrences: 8

Context: ...      return_dict: Optional[bool] = None,         pixel_values: Optional[torch.Tensor] = None,         image_gri...

[View in documentation](modeling_colqwen2.py_docs.md)

### `position_ids`

Occurrences: 4

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modeling_colqwen2.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...      self.embedding_dim,         )          self.post_init()      @can_return_tuple     @auto_docstring     ...

[View in documentation](modeling_colqwen2.py_docs.md)

### `proj_dtype`

Occurrences: 2

Context: ...batch_size, sequence_length, hidden_size)         proj_dtype = self.embedding_proj_layer.weight.dtype         ...

[View in documentation](modeling_colqwen2.py_docs.md)

### `resize_token_embeddings`

Occurrences: 2

Context: ...lm.set_output_embeddings(new_embeddings)      def resize_token_embeddings(         self,         new_num_tokens: Optional[i...

[View in documentation](modeling_colqwen2.py_docs.md)

### `return_dict`

Occurrences: 6

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         pixel_values: Opt...

[View in documentation](modeling_colqwen2.py_docs.md)

### `rope_deltas`

Occurrences: 1

Context: ...elf.config.use_return_dict          position_ids, rope_deltas = self.vlm.model.get_rope_index(             inpu...

[View in documentation](modeling_colqwen2.py_docs.md)

### `sequence_length`

Occurrences: 5

Context: ...dings (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):         The embeddings of the mo...

[View in documentation](modeling_colqwen2.py_docs.md)

### `set_input_embeddings`

Occurrences: 2

Context: ...  return self.vlm.get_input_embeddings()      def set_input_embeddings(self, value):         self.vlm.set_input_embeddin...

[View in documentation](modeling_colqwen2.py_docs.md)

### `set_output_embeddings`

Occurrences: 2

Context: ... return self.vlm.get_output_embeddings()      def set_output_embeddings(self, new_embeddings):         self.vlm.set_outpu...

[View in documentation](modeling_colqwen2.py_docs.md)

### `temporal_patch_size`

Occurrences: 1

Context: ...mage_grid_thw[i] = (num_patches_h, num_patches_w, temporal_patch_size)             offsets = image_grid_thw[:, 1] * ima...

[View in documentation](modeling_colqwen2.py_docs.md)

### `text_config`

Occurrences: 4

Context: ...r_range")             else self.config.vlm_config.text_config.initializer_range         )          if isinstanc...

[View in documentation](modeling_colqwen2.py_docs.md)

### `torch`

Occurrences: 19

Context: ...mport dataclass from typing import Optional  from torch import nn  from transformers import AutoModelForI...

[View in documentation](modeling_colqwen2.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...   This file was automatically generated from src/transformers/models/colqwen2/modular_colqwen2.py. #           ...

[View in documentation](modeling_colqwen2.py_docs.md)

### `typing`

Occurrences: 1

Context: ... License.  from dataclasses import dataclass from typing import Optional  from torch import nn  from trans...

[View in documentation](modeling_colqwen2.py_docs.md)

### `use_cache`

Occurrences: 5

Context: ...t_key_values (`Cache`, *optional*, returned when `use_cache=True` is passed or when `config.use_cache=True`):...

[View in documentation](modeling_colqwen2.py_docs.md)

### `use_return_dict`

Occurrences: 1

Context: ..._dict if return_dict is not None else self.config.use_return_dict          position_ids, rope_deltas = self.vlm.mod...

[View in documentation](modeling_colqwen2.py_docs.md)

### `video_grid_thw`

Occurrences: 1

Context: ...       image_grid_thw=image_grid_thw,             video_grid_thw=None,             attention_mask=attention_mask, ...

[View in documentation](modeling_colqwen2.py_docs.md)

### `vlm_config`

Occurrences: 7

Context: ..."initializer_range")             else self.config.vlm_config.text_config.initializer_range         )          ...

[View in documentation](modeling_colqwen2.py_docs.md)

### `vlm_hidden_states`

Occurrences: 2

Context: ...cache_position=cache_position,         )          vlm_hidden_states = vlm_output.hidden_states if output_hidden_state...

[View in documentation](modeling_colqwen2.py_docs.md)

### `vlm_output`

Occurrences: 5

Context: ...masked_scatter(image_mask, image_embeds)          vlm_output = self.vlm.model(             input_ids=None,    ...

[View in documentation](modeling_colqwen2.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...config)         self.config = config         self.vocab_size = config.vlm_config.text_config.vocab_size       ...

[View in documentation](modeling_colqwen2.py_docs.md)

