# Keywords: modeling_colpali.py

**File**: `src/transformers/models/colpali/modeling_colpali.py`
**Keywords extracted**: 84

---

## Keyword Index

### `AutoModelForImageTextToText`

Occurrences: 2

Context: ...ch from torch import nn  from transformers import AutoModelForImageTextToText  from ... import initialization as init from ...c...

[View in documentation](modeling_colpali.py_docs.md)

### `Cache`

Occurrences: 4

Context: ...initialization as init from ...cache_utils import Cache from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_colpali.py_docs.md)

### `ColPali`

Occurrences: 6

Context: ...s and # limitations under the License. """PyTorch ColPali model"""  from dataclasses import dataclass from ...

[View in documentation](modeling_colpali.py_docs.md)

### `ColPaliConfig`

Occurrences: 3

Context: ...n_return_tuple from .configuration_colpali import ColPaliConfig   @auto_docstring class ColPaliPreTrainedModel(Pr...

[View in documentation](modeling_colpali.py_docs.md)

### `ColPaliForRetrieval`

Occurrences: 2

Context: ...uggingface.co/papers/2407.01449).     """ ) class ColPaliForRetrieval(ColPaliPreTrainedModel):     _checkpoint_conversi...

[View in documentation](modeling_colpali.py_docs.md)

### `ColPaliForRetrievalOutput`

Occurrences: 3

Context: ...ss for ColPali embeddings output.     """ ) class ColPaliForRetrievalOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_colpali.py_docs.md)

### `ColPaliPreTrainedModel`

Occurrences: 3

Context: ...pali import ColPaliConfig   @auto_docstring class ColPaliPreTrainedModel(PreTrainedModel):     config: ColPaliConfig     b...

[View in documentation](modeling_colpali.py_docs.md)

### `ColVision`

Occurrences: 1

Context: ... etc.) of a document.      ColPali is part of the ColVision model family, which was first introduced in the f...

[View in documentation](modeling_colpali.py_docs.md)

### `FloatTensor`

Occurrences: 9

Context: ...valOutput(ModelOutput):     r"""     loss (`torch.FloatTensor` of shape `(1,)`, *optional*, returned when `labe...

[View in documentation](modeling_colpali.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modeling_colpali.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         pixel_values: Optional[torch.Flo...

[View in documentation](modeling_colpali.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...utils import PreTrainedModel from ...utils import ModelOutput, auto_docstring, can_return_tuple from .configura...

[View in documentation](modeling_colpali.py_docs.md)

### `Optional`

Occurrences: 15

Context: ...m dataclasses import dataclass from typing import Optional  import torch from torch import nn  from transfor...

[View in documentation](modeling_colpali.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ..._utils import Cache from ...modeling_utils import PreTrainedModel from ...utils import ModelOutput, auto_docstring,...

[View in documentation](modeling_colpali.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch ColPali model"""  from dataclasses import datacla...

[View in documentation](modeling_colpali.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...age_model.lm_head": "vlm.lm_head",     }      def __init__(self, config: ColPaliConfig):         super().__i...

[View in documentation](modeling_colpali.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...ts_flex_attn = True      @torch.no_grad()     def _init_weights(self, module):         std = (             self.c...

[View in documentation](modeling_colpali.py_docs.md)

### `attention_mask`

Occurrences: 5

Context: ...lues: Optional[torch.FloatTensor] = None,         attention_mask: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_colpali.py_docs.md)

### `auto_docstring`

Occurrences: 5

Context: ...PreTrainedModel from ...utils import ModelOutput, auto_docstring, can_return_tuple from .configuration_colpali imp...

[View in documentation](modeling_colpali.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...l(PreTrainedModel):     config: ColPaliConfig     base_model_prefix = "model"     input_modalities = ["image", "text"...

[View in documentation](modeling_colpali.py_docs.md)

### `batch_size`

Occurrences: 6

Context: ...).     embeddings (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):         The emb...

[View in documentation](modeling_colpali.py_docs.md)

### `cache_utils`

Occurrences: 2

Context: ...t  from ... import initialization as init from ...cache_utils import Cache from ...modeling_utils import PreTra...

[View in documentation](modeling_colpali.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ...from ...utils import ModelOutput, auto_docstring, can_return_tuple from .configuration_colpali import ColPaliConfig ...

[View in documentation](modeling_colpali.py_docs.md)

### `configuration_colpali`

Occurrences: 1

Context: ...delOutput, auto_docstring, can_return_tuple from .configuration_colpali import ColPaliConfig   @auto_docstring class ColP...

[View in documentation](modeling_colpali.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...e.padding_idx])   @dataclass @auto_docstring(     custom_intro="""     Base class for ColPali embeddings output....

[View in documentation](modeling_colpali.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...PyTorch ColPali model"""  from dataclasses import dataclass from typing import Optional  import torch from to...

[View in documentation](modeling_colpali.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...er the License. """PyTorch ColPali model"""  from dataclasses import dataclass from typing import Optional  imp...

[View in documentation](modeling_colpali.py_docs.md)

### `document`

Occurrences: 4

Context: ...ficient multi-vector embeddings directly     from document images (“screenshots”) for document retrieval. Th...

[View in documentation](modeling_colpali.py_docs.md)

### `embedding_dim`

Occurrences: 3

Context: ...Text.from_config(config.vlm_config)          self.embedding_dim = self.config.embedding_dim         self.embeddin...

[View in documentation](modeling_colpali.py_docs.md)

### `embedding_proj_layer`

Occurrences: 3

Context: ...ding_dim = self.config.embedding_dim         self.embedding_proj_layer = nn.Linear(             self.config.vlm_config.t...

[View in documentation](modeling_colpali.py_docs.md)

### `forward`

Occurrences: 1

Context: ...    @can_return_tuple     @auto_docstring     def forward(         self,         input_ids: Optional[torch....

[View in documentation](modeling_colpali.py_docs.md)

### `from`

Occurrences: 10

Context: ...s under the License. """PyTorch ColPali model"""  from dataclasses import dataclass from typing import O...

[View in documentation](modeling_colpali.py_docs.md)

### `from_config`

Occurrences: 1

Context: ...e          self.vlm = AutoModelForImageTextToText.from_config(config.vlm_config)          self.embedding_dim = ...

[View in documentation](modeling_colpali.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...tates=vlm_image_hidden_states,         )      def get_input_embeddings(self):         return self.vlm.get_input_embeddin...

[View in documentation](modeling_colpali.py_docs.md)

### `get_output_embeddings`

Occurrences: 2

Context: ...    self.vlm.set_input_embeddings(value)      def get_output_embeddings(self):         return self.vlm.get_output_embeddi...

[View in documentation](modeling_colpali.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...atTensor` of shape `(batch_size, sequence_length, hidden_size)`):         The embeddings of the model.     past...

[View in documentation](modeling_colpali.py_docs.md)

### `hidden_states`

Occurrences: 3

Context: ...e     past_key_values: Optional[Cache] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None     at...

[View in documentation](modeling_colpali.py_docs.md)

### `image_hidden_states`

Occurrences: 5

Context: ...lues` input) to speed up sequential decoding.     image_hidden_states (`torch.FloatTensor`, *optional*):         A `tor...

[View in documentation](modeling_colpali.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...port AutoModelForImageTextToText  from ... import initialization as init from ...cache_utils import Cache from ......

[View in documentation](modeling_colpali.py_docs.md)

### `initializer_range`

Occurrences: 3

Context: ... module):         std = (             self.config.initializer_range             if hasattr(self.config, "initializer_...

[View in documentation](modeling_colpali.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         pixel...

[View in documentation](modeling_colpali.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...ColPaliConfig     base_model_prefix = "model"     input_modalities = ["image", "text"]     _no_split_modules = []   ...

[View in documentation](modeling_colpali.py_docs.md)

### `kv_cache`

Occurrences: 1

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidden-states (k...

[View in documentation](modeling_colpali.py_docs.md)

### `language_model`

Occurrences: 3

Context: ...  _checkpoint_conversion_mapping = {         "vlm.language_model.model": "vlm.model.language_model",         "vlm....

[View in documentation](modeling_colpali.py_docs.md)

### `last_hidden_states`

Occurrences: 2

Context: ...es if pixel_values is not None else None          last_hidden_states = vlm_output[0]  # (batch_size, sequence_length, ...

[View in documentation](modeling_colpali.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ...lti_modal_projector",         "vlm.language_model.lm_head": "vlm.lm_head",     }      def __init__(self, co...

[View in documentation](modeling_colpali.py_docs.md)

### `mean_resizing`

Occurrences: 3

Context: ...pad_to_multiple_of: Optional[int] = None,         mean_resizing: bool = True,     ) -> nn.Embedding:         mode...

[View in documentation](modeling_colpali.py_docs.md)

### `model_embeds`

Occurrences: 6

Context: ...zing: bool = True,     ) -> nn.Embedding:         model_embeds = self.vlm.resize_token_embeddings(             n...

[View in documentation](modeling_colpali.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... as init from ...cache_utils import Cache from ...modeling_utils import PreTrainedModel from ...utils import Model...

[View in documentation](modeling_colpali.py_docs.md)

### `multi_modal_projector`

Occurrences: 2

Context: ...on_tower": "vlm.model.vision_tower",         "vlm.multi_modal_projector": "vlm.model.multi_modal_projector",         "vlm...

[View in documentation](modeling_colpali.py_docs.md)

### `new_embeddings`

Occurrences: 2

Context: ...embeddings()      def set_output_embeddings(self, new_embeddings):         self.vlm.set_output_embeddings(new_embe...

[View in documentation](modeling_colpali.py_docs.md)

### `new_num_tokens`

Occurrences: 3

Context: ...ef resize_token_embeddings(         self,         new_num_tokens: Optional[int] = None,         pad_to_multiple_of...

[View in documentation](modeling_colpali.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...= True     _supports_flex_attn = True      @torch.no_grad()     def _init_weights(self, module):         st...

[View in documentation](modeling_colpali.py_docs.md)

### `num_embeddings`

Occurrences: 4

Context: ....vlm_config.text_config.vocab_size = model_embeds.num_embeddings         self.config.vlm_config.vocab_size = model...

[View in documentation](modeling_colpali.py_docs.md)

### `num_images`

Occurrences: 1

Context: ...      A `torch.FloatTensor` of size `(batch_size, num_images, sequence_length, hidden_size)`.         image_hi...

[View in documentation](modeling_colpali.py_docs.md)

### `output_attentions`

Occurrences: 7

Context: ...tion_mask: Optional[torch.Tensor] = None,         output_attentions: Optional[bool] = None,         output_hidden_sta...

[View in documentation](modeling_colpali.py_docs.md)

### `output_hidden_states`

Occurrences: 7

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_colpali.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 3

Context: ...    new_num_tokens: Optional[int] = None,         pad_to_multiple_of: Optional[int] = None,         mean_resizing: boo...

[View in documentation](modeling_colpali.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...call, so it looses the flag             if module.padding_idx is not None and not getattr(module.weight, "_is_h...

[View in documentation](modeling_colpali.py_docs.md)

### `past_key_values`

Occurrences: 5

Context: ...size)`):         The embeddings of the model.     past_key_values (`Cache`, *optional*, returned when `use_cache=Tr...

[View in documentation](modeling_colpali.py_docs.md)

### `pixel_values`

Occurrences: 7

Context: ...t_ids: Optional[torch.LongTensor] = None,         pixel_values: Optional[torch.FloatTensor] = None,         atte...

[View in documentation](modeling_colpali.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...      self.embedding_dim,         )          self.post_init()      @can_return_tuple     @auto_docstring     ...

[View in documentation](modeling_colpali.py_docs.md)

### `proj_dtype`

Occurrences: 2

Context: ...batch_size, sequence_length, hidden_size)         proj_dtype = self.embedding_proj_layer.weight.dtype         ...

[View in documentation](modeling_colpali.py_docs.md)

### `resize_token_embeddings`

Occurrences: 2

Context: ...lm.set_output_embeddings(new_embeddings)      def resize_token_embeddings(         self,         new_num_tokens: Optional[i...

[View in documentation](modeling_colpali.py_docs.md)

### `return_dict`

Occurrences: 5

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         **kwargs,     ) -...

[View in documentation](modeling_colpali.py_docs.md)

### `sequence_length`

Occurrences: 6

Context: ...dings (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):         The embeddings of the mo...

[View in documentation](modeling_colpali.py_docs.md)

### `set_input_embeddings`

Occurrences: 2

Context: ...  return self.vlm.get_input_embeddings()      def set_input_embeddings(self, value):         self.vlm.set_input_embeddin...

[View in documentation](modeling_colpali.py_docs.md)

### `set_output_embeddings`

Occurrences: 2

Context: ... return self.vlm.get_output_embeddings()      def set_output_embeddings(self, new_embeddings):         self.vlm.set_outpu...

[View in documentation](modeling_colpali.py_docs.md)

### `text_config`

Occurrences: 4

Context: ...r_range")             else self.config.vlm_config.text_config.initializer_range         )          if isinstanc...

[View in documentation](modeling_colpali.py_docs.md)

### `torch`

Occurrences: 15

Context: ...ort dataclass from typing import Optional  import torch from torch import nn  from transformers import Au...

[View in documentation](modeling_colpali.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...Optional  import torch from torch import nn  from transformers import AutoModelForImageTextToText  from ... impo...

[View in documentation](modeling_colpali.py_docs.md)

### `typing`

Occurrences: 1

Context: ... model"""  from dataclasses import dataclass from typing import Optional  import torch from torch import n...

[View in documentation](modeling_colpali.py_docs.md)

### `use_cache`

Occurrences: 2

Context: ...t_key_values (`Cache`, *optional*, returned when `use_cache=True` is passed or when `config.use_cache=True`):...

[View in documentation](modeling_colpali.py_docs.md)

### `use_return_dict`

Occurrences: 1

Context: ..._dict if return_dict is not None else self.config.use_return_dict          vlm_output = self.vlm.model(            ...

[View in documentation](modeling_colpali.py_docs.md)

### `vision_tower`

Occurrences: 2

Context: ....model": "vlm.model.language_model",         "vlm.vision_tower": "vlm.model.vision_tower",         "vlm.multi_mo...

[View in documentation](modeling_colpali.py_docs.md)

### `vlm_config`

Occurrences: 6

Context: ..."initializer_range")             else self.config.vlm_config.text_config.initializer_range         )          ...

[View in documentation](modeling_colpali.py_docs.md)

### `vlm_hidden_states`

Occurrences: 2

Context: ...tentions,             **kwargs,         )         vlm_hidden_states = vlm_output.hidden_states if output_hidden_state...

[View in documentation](modeling_colpali.py_docs.md)

### `vlm_image_hidden_states`

Occurrences: 2

Context: ..._states if output_hidden_states else None         vlm_image_hidden_states = vlm_output.image_hidden_states if pixel_values ...

[View in documentation](modeling_colpali.py_docs.md)

### `vlm_output`

Occurrences: 6

Context: ...ot None else self.config.use_return_dict          vlm_output = self.vlm.model(             input_ids=input_ids...

[View in documentation](modeling_colpali.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...config)         self.config = config         self.vocab_size = config.vlm_config.text_config.vocab_size       ...

[View in documentation](modeling_colpali.py_docs.md)

