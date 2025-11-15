# Keywords: modular_new_task_model.py

**File**: `examples/modular-transformers/modular_new_task_model.py`
**Keywords extracted**: 49

---

## Keyword Index

### `Cache`

Occurrences: 2

Context: ...ConditionalGeneration  from ...cache_utils import Cache   class NewTaskModelForNewTask(PaliGemmaForCondit...

[View in documentation](modular_new_task_model.py_docs.md)

### `ClassVar`

Occurrences: 2

Context: ...from typing import ClassVar, Optional  import torch import torch.utils.checkp...

[View in documentation](modular_new_task_model.py_docs.md)

### `FloatTensor`

Occurrences: 2

Context: ...ch.LongTensor = None,         pixel_values: torch.FloatTensor = None,         attention_mask: Optional[torch.Te...

[View in documentation](modular_new_task_model.py_docs.md)

### `LongTensor`

Occurrences: 5

Context: ...f forward(         self,         input_ids: torch.LongTensor = None,         pixel_values: torch.FloatTensor =...

[View in documentation](modular_new_task_model.py_docs.md)

### `NewTaskModelForNewTask`

Occurrences: 1

Context: ...eration  from ...cache_utils import Cache   class NewTaskModelForNewTask(PaliGemmaForConditionalGeneration):     main_inpu...

[View in documentation](modular_new_task_model.py_docs.md)

### `PaliGemmaForConditionalGeneration`

Occurrences: 2

Context: ...ormers.models.paligemma.modeling_paligemma import PaliGemmaForConditionalGeneration  from ...cache_utils import Cache   class NewTask...

[View in documentation](modular_new_task_model.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... "doc_input_ids"  # transformers-related      def __init__(self, config):         super().__init__(config=co...

[View in documentation](modular_new_task_model.py_docs.md)

### `attention_mask`

Occurrences: 5

Context: ...  pixel_values: torch.FloatTensor = None,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modular_new_task_model.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ...hidden_states = vlm_outputs.hidden_states[-1]  # (batch_size, sequence_length, hidden_size)         proj = sel...

[View in documentation](modular_new_task_model.py_docs.md)

### `cache_position`

Occurrences: 3

Context: ...e_ids: Optional[torch.LongTensor] = None,         cache_position: Optional[torch.LongTensor] = None,         input...

[View in documentation](modular_new_task_model.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...import PaliGemmaForConditionalGeneration  from ...cache_utils import Cache   class NewTaskModelForNewTask(PaliG...

[View in documentation](modular_new_task_model.py_docs.md)

### `custom_text_proj`

Occurrences: 2

Context: ...ding_dim = self.config.embedding_dim         self.custom_text_proj = nn.Linear(self.config.text_config.hidden_size, ...

[View in documentation](modular_new_task_model.py_docs.md)

### `doc_input_ids`

Occurrences: 1

Context: ...eneration):     main_input_name: ClassVar[str] = "doc_input_ids"  # transformers-related      def __init__(self, ...

[View in documentation](modular_new_task_model.py_docs.md)

### `embedding_dim`

Occurrences: 3

Context: ...    super().__init__(config=config)          self.embedding_dim = self.config.embedding_dim         self.custom_t...

[View in documentation](modular_new_task_model.py_docs.md)

### `forward`

Occurrences: 2

Context: ...efixed_mapping          self.post_init()      def forward(         self,         input_ids: torch.LongTenso...

[View in documentation](modular_new_task_model.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...tom_text_proj = nn.Linear(self.config.text_config.hidden_size, self.embedding_dim)          if self.language_mo...

[View in documentation](modular_new_task_model.py_docs.md)

### `hidden_states`

Occurrences: 1

Context: ...       )         last_hidden_states = vlm_outputs.hidden_states[-1]  # (batch_size, sequence_length, hidden_size)...

[View in documentation](modular_new_task_model.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...st_init()      def forward(         self,         input_ids: torch.LongTensor = None,         pixel_values: t...

[View in documentation](modular_new_task_model.py_docs.md)

### `inputs_embeds`

Occurrences: 3

Context: ...ition: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         labe...

[View in documentation](modular_new_task_model.py_docs.md)

### `language_model`

Occurrences: 4

Context: ...hidden_size, self.embedding_dim)          if self.language_model._tied_weights_keys is not None:             prefi...

[View in documentation](modular_new_task_model.py_docs.md)

### `last_hidden_states`

Occurrences: 2

Context: ...its_to_keep=num_logits_to_keep,         )         last_hidden_states = vlm_outputs.hidden_states[-1]  # (batch_size, s...

[View in documentation](modular_new_task_model.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...orNewTask(PaliGemmaForConditionalGeneration):     main_input_name: ClassVar[str] = "doc_input_ids"  # transformers-...

[View in documentation](modular_new_task_model.py_docs.md)

### `mean_resizing`

Occurrences: 2

Context: ...s: Optional[int] = None, pad_to_multiple_of=None, mean_resizing=True     ) -> nn.Embedding:         model_embeds ...

[View in documentation](modular_new_task_model.py_docs.md)

### `model_embeds`

Occurrences: 5

Context: ...mean_resizing=True     ) -> nn.Embedding:         model_embeds = self.language_model.resize_token_embeddings(new...

[View in documentation](modular_new_task_model.py_docs.md)

### `modeling_paligemma`

Occurrences: 1

Context: ...rch import nn  from transformers.models.paligemma.modeling_paligemma import PaliGemmaForConditionalGeneration  from .....

[View in documentation](modular_new_task_model.py_docs.md)

### `new_num_tokens`

Occurrences: 2

Context: ...s      def resize_token_embeddings(         self, new_num_tokens: Optional[int] = None, pad_to_multiple_of=None, m...

[View in documentation](modular_new_task_model.py_docs.md)

### `num_embeddings`

Occurrences: 3

Context: ...self.config.text_config.vocab_size = model_embeds.num_embeddings         self.config.vocab_size = model_embeds.num...

[View in documentation](modular_new_task_model.py_docs.md)

### `num_logits_to_keep`

Occurrences: 3

Context: ...      return_dict: Optional[bool] = None,         num_logits_to_keep: int = 0,     ):         r"""         Returns:   ...

[View in documentation](modular_new_task_model.py_docs.md)

### `output_attentions`

Occurrences: 3

Context: ...        use_cache: Optional[bool] = None,         output_attentions: Optional[bool] = None,         output_hidden_sta...

[View in documentation](modular_new_task_model.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modular_new_task_model.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 2

Context: ...      self, new_num_tokens: Optional[int] = None, pad_to_multiple_of=None, mean_resizing=True     ) -> nn.Embedding:  ...

[View in documentation](modular_new_task_model.py_docs.md)

### `past_key_values`

Occurrences: 3

Context: ...n_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache] = None,         token_type_ids: ...

[View in documentation](modular_new_task_model.py_docs.md)

### `pixel_values`

Occurrences: 3

Context: ...      input_ids: torch.LongTensor = None,         pixel_values: torch.FloatTensor = None,         attention_mask...

[View in documentation](modular_new_task_model.py_docs.md)

### `position_ids`

Occurrences: 3

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_new_task_model.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...ied_weights_keys = prefixed_mapping          self.post_init()      def forward(         self,         input_i...

[View in documentation](modular_new_task_model.py_docs.md)

### `prefixed_mapping`

Occurrences: 3

Context: ...     prefix = "model.language_model."             prefixed_mapping = {                 f"{prefix}{target}": f"{prefi...

[View in documentation](modular_new_task_model.py_docs.md)

### `resize_token_embeddings`

Occurrences: 2

Context: ...      return (embeddings,) + vlm_outputs      def resize_token_embeddings(         self, new_num_tokens: Optional[int] = No...

[View in documentation](modular_new_task_model.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         num_logits_to_kee...

[View in documentation](modular_new_task_model.py_docs.md)

### `sequence_length`

Occurrences: 4

Context: ...s = vlm_outputs.hidden_states[-1]  # (batch_size, sequence_length, hidden_size)         proj = self.custom_text_pro...

[View in documentation](modular_new_task_model.py_docs.md)

### `text_config`

Occurrences: 2

Context: ...    self.custom_text_proj = nn.Linear(self.config.text_config.hidden_size, self.embedding_dim)          if self...

[View in documentation](modular_new_task_model.py_docs.md)

### `token_type_ids`

Occurrences: 3

Context: ... past_key_values: Optional[Cache] = None,         token_type_ids: Optional[torch.LongTensor] = None,         cache...

[View in documentation](modular_new_task_model.py_docs.md)

### `torch`

Occurrences: 11

Context: ...from typing import ClassVar, Optional  import torch import torch.utils.checkpoint from torch import n...

[View in documentation](modular_new_task_model.py_docs.md)

### `torch.utils.checkpoint`

Occurrences: 1

Context: ...ng import ClassVar, Optional  import torch import torch.utils.checkpoint from torch import nn  from transformers.models.pa...

[View in documentation](modular_new_task_model.py_docs.md)

### `transformers.models.paligemma.modeling_paligemma`

Occurrences: 1

Context: ...torch.utils.checkpoint from torch import nn  from transformers.models.paligemma.modeling_paligemma import PaliGemmaForConditionalGeneration  from .....

[View in documentation](modular_new_task_model.py_docs.md)

### `typing`

Occurrences: 1

Context: ...from typing import ClassVar, Optional  import torch import to...

[View in documentation](modular_new_task_model.py_docs.md)

### `use_cache`

Occurrences: 3

Context: ...abels: Optional[torch.LongTensor] = None,         use_cache: Optional[bool] = None,         output_attentions...

[View in documentation](modular_new_task_model.py_docs.md)

### `vlm_outputs`

Occurrences: 3

Context: ...        r"""         Returns:         """         vlm_outputs = super().forward(             input_ids=input_id...

[View in documentation](modular_new_task_model.py_docs.md)

### `vocab_size`

Occurrences: 3

Context: ...Update vocab size         self.config.text_config.vocab_size = model_embeds.num_embeddings         self.config...

[View in documentation](modular_new_task_model.py_docs.md)

