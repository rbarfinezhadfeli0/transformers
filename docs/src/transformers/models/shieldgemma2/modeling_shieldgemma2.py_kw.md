# Keywords: modeling_shieldgemma2.py

**File**: `src/transformers/models/shieldgemma2/modeling_shieldgemma2.py`
**Keywords extracted**: 61

---

## Keyword Index

### `AutoModelForImageTextToText`

Occurrences: 2

Context: ...auto_docstring,     logging, ) from ..auto import AutoModelForImageTextToText from .configuration_shieldgemma2 import ShieldGem...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `Cache`

Occurrences: 2

Context: ..., Union  import torch  from ...cache_utils import Cache from ...modeling_outputs import ImageClassifierOu...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `FloatTensor`

Occurrences: 2

Context: ...sor] = None,         pixel_values: Optional[torch.FloatTensor] = None,         attention_mask: Optional[torch.T...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 Google Inc. HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `ImageClassifierOutputWithNoAttention`

Occurrences: 2

Context: ...tils import Cache from ...modeling_outputs import ImageClassifierOutputWithNoAttention from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `LongTensor`

Occurrences: 5

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         pixel_values: Optional[torch.Flo...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `Optional`

Occurrences: 15

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch  from ...cache_utils import ...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...tputWithNoAttention from ...modeling_utils import PreTrainedModel from ...utils import (     auto_docstring,     lo...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `ShieldGemma`

Occurrences: 1

Context: ...bility of predicting the `No` token.              ShieldGemma prompts are constructed such that predicting the ...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `ShieldGemma2Config`

Occurrences: 3

Context: ...extToText from .configuration_shieldgemma2 import ShieldGemma2Config   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `ShieldGemma2ForImageClassification`

Occurrences: 2

Context: ...onal[torch.Tensor] = None   @auto_docstring class ShieldGemma2ForImageClassification(PreTrainedModel):     config: ShieldGemma2Config ...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...e_model.lm_head": "model.lm_head",     }      def __init__(self, config: ShieldGemma2Config):         super(...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ...lues: Optional[torch.FloatTensor] = None,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...import PreTrainedModel from ...utils import (     auto_docstring,     logging, ) from ..auto import AutoModelForIm...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...          *   `logits` (`torch.Tensor` of shape `(batch_size, 2)`):                     The first position alo...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `cache_position`

Occurrences: 3

Context: ...e_ids: Optional[torch.LongTensor] = None,         cache_position: Optional[torch.LongTensor] = None,         input...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...ing import Optional, Union  import torch  from ...cache_utils import Cache from ...modeling_outputs import Imag...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `class`

Occurrences: 2

Context: ...ogger = logging.get_logger(__name__)   @dataclass class ShieldGemma2ImageClassifierOutputWithNoAttention(...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...ations under the License. from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...issions and # limitations under the License. from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `forward`

Occurrences: 1

Context: ..._model.get_decoder()      @auto_docstring     def forward(         self,         input_ids: Optional[torch....

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `from`

Occurrences: 9

Context: ... permissions and # limitations under the License. from dataclasses import dataclass from typing import O...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `from_config`

Occurrences: 1

Context: ...         self.model = AutoModelForImageTextToText.from_config(config=config)      def get_input_embeddings(self...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `get_decoder`

Occurrences: 2

Context: ...odel.language_model.set_decoder(decoder)      def get_decoder(self):         return self.model.language_model.g...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...ageTextToText.from_config(config=config)      def get_input_embeddings(self):         return self.model.language_model.g...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...mma2 import ShieldGemma2Config   logger = logging.get_logger(__name__)   @dataclass class ShieldGemma2ImageCla...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `get_output_embeddings`

Occurrences: 2

Context: ...nguage_model.set_input_embeddings(value)      def get_output_embeddings(self):         return self.model.language_model.g...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         pixel...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...TrainedModel):     config: ShieldGemma2Config     input_modalities = ["image", "text"]     _checkpoint_conversion_ma...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `inputs_embeds`

Occurrences: 3

Context: ...ition: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         labe...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `language_model`

Occurrences: 9

Context: ..._checkpoint_conversion_mapping = {         "model.language_model.model": "model.model.language_model",         "mo...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ...i_modal_projector",         "model.language_model.lm_head": "model.lm_head",     }      def __init__(self, ...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `lm_kwargs`

Occurrences: 2

Context: ..._to_keep: Union[int, torch.Tensor] = 0,         **lm_kwargs,     ) -> ShieldGemma2ImageClassifierOutputWithNo...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `logits_to_keep`

Occurrences: 3

Context: ...      return_dict: Optional[bool] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **lm_kwarg...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...t torch  from ...cache_utils import Cache from ...modeling_outputs import ImageClassifierOutputWithNoAttention from ...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...port ImageClassifierOutputWithNoAttention from ...modeling_utils import PreTrainedModel from ...utils import (    ...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `multi_modal_projector`

Occurrences: 2

Context: ...ower": "model.model.vision_tower",         "model.multi_modal_projector": "model.model.multi_modal_projector",         "m...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `new_embeddings`

Occurrences: 2

Context: ...embeddings()      def set_output_embeddings(self, new_embeddings):         self.model.language_model.set_output_em...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `no_token_index`

Occurrences: 3

Context: ...r(config, "yes_token_index", 10_784)         self.no_token_index = getattr(config, "no_token_index", 3771)        ...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `output_attentions`

Occurrences: 3

Context: ...        use_cache: Optional[bool] = None,         output_attentions: Optional[bool] = None,         output_hidden_sta...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `output_hidden_states`

Occurrences: 3

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `past_key_values`

Occurrences: 3

Context: ...n_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache] = None,         token_type_ids: ...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `pixel_values`

Occurrences: 3

Context: ...t_ids: Optional[torch.LongTensor] = None,         pixel_values: Optional[torch.FloatTensor] = None,         atte...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `position_ids`

Occurrences: 3

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `return_dict`

Occurrences: 3

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         logits_to_keep: U...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `selected_logits`

Occurrences: 3

Context: ...        )         logits = outputs.logits         selected_logits = logits[:, -1, [self.yes_token_index, self.no_to...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `set_decoder`

Occurrences: 2

Context: ...el.set_output_embeddings(new_embeddings)      def set_decoder(self, decoder):         self.model.language_model...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `set_input_embeddings`

Occurrences: 2

Context: ...el.language_model.get_input_embeddings()      def set_input_embeddings(self, value):         self.model.language_model.s...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `set_output_embeddings`

Occurrences: 2

Context: ...l.language_model.get_output_embeddings()      def set_output_embeddings(self, new_embeddings):         self.model.languag...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `token_type_ids`

Occurrences: 3

Context: ... past_key_values: Optional[Cache] = None,         token_type_ids: Optional[torch.LongTensor] = None,         cache...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `torch`

Occurrences: 14

Context: ...aclass from typing import Optional, Union  import torch  from ...cache_utils import Cache from ...modelin...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...e License. from dataclasses import dataclass from typing import Optional, Union  import torch  from ...cac...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `use_cache`

Occurrences: 3

Context: ...abels: Optional[torch.LongTensor] = None,         use_cache: Optional[bool] = None,         output_attentions...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `vision_tower`

Occurrences: 2

Context: ...el": "model.model.language_model",         "model.vision_tower": "model.model.vision_tower",         "model.mult...

[View in documentation](modeling_shieldgemma2.py_docs.md)

### `yes_token_index`

Occurrences: 3

Context: ...     super().__init__(config=config)         self.yes_token_index = getattr(config, "yes_token_index", 10_784)     ...

[View in documentation](modeling_shieldgemma2.py_docs.md)

