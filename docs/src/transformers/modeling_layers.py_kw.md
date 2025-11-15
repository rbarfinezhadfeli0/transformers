# Keywords: modeling_layers.py

**File**: `src/transformers/modeling_layers.py`
**Keywords extracted**: 78

---

## Keyword Index

### `AutoModel`

Occurrences: 7

Context: ...TokenClassifierOutput, ) from .models.auto import AutoModel from .processing_utils import Unpack from .utils ...

[View in documentation](modeling_layers.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 4

Context: ... import Cache from .modeling_outputs import (     BaseModelOutputWithPast,     QuestionAnsweringModelOutput,     SequenceCl...

[View in documentation](modeling_layers.py_docs.md)

### `Cache`

Occurrences: 4

Context: ...h import torch.nn as nn  from .cache_utils import Cache from .modeling_outputs import (     BaseModelOutp...

[View in documentation](modeling_layers.py_docs.md)

### `FloatTensor`

Occurrences: 3

Context: ...he] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         labels: Optional[torch.LongTenso...

[View in documentation](modeling_layers.py_docs.md)

### `GenericForQuestionAnswering`

Occurrences: 1

Context: ...uts.attentions,         )   @auto_docstring class GenericForQuestionAnswering:     base_model_prefix = "model"      def __init_...

[View in documentation](modeling_layers.py_docs.md)

### `GenericForSequenceClassification`

Occurrences: 1

Context: ...__call__(*args, **kwargs)   @auto_docstring class GenericForSequenceClassification:     base_model_prefix = "model"      def __init_...

[View in documentation](modeling_layers.py_docs.md)

### `GenericForTokenClassification`

Occurrences: 1

Context: ...uts.attentions,         )   @auto_docstring class GenericForTokenClassification:     base_model_prefix = "model"      def __init_...

[View in documentation](modeling_layers.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 1

Context: ...g   logger = logging.get_logger(__name__)   class GradientCheckpointingLayer(nn.Module):     """Base class for layers with gra...

[View in documentation](modeling_layers.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modeling_layers.py_docs.md)

### `LongTensor`

Occurrences: 10

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.T...

[View in documentation](modeling_layers.py_docs.md)

### `Optional`

Occurrences: 22

Context: ... from functools import partial from typing import Optional  import torch import torch.nn as nn  from .cache_...

[View in documentation](modeling_layers.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 3

Context: ...outputs import (     BaseModelOutputWithPast,     QuestionAnsweringModelOutput,     SequenceClassifierOutputWithPast,     TokenC...

[View in documentation](modeling_layers.py_docs.md)

### `SequenceClassifierOutputWithPast`

Occurrences: 3

Context: ...utWithPast,     QuestionAnsweringModelOutput,     SequenceClassifierOutputWithPast,     TokenClassifierOutput, ) from .models.auto i...

[View in documentation](modeling_layers.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...Output,     SequenceClassifierOutputWithPast,     TokenClassifierOutput, ) from .models.auto import AutoModel from .proce...

[View in documentation](modeling_layers.py_docs.md)

### `TransformersKwargs`

Occurrences: 4

Context: ...processing_utils import Unpack from .utils import TransformersKwargs, auto_docstring, can_return_tuple, logging   logg...

[View in documentation](modeling_layers.py_docs.md)

### `Unpack`

Occurrences: 4

Context: ...to import AutoModel from .processing_utils import Unpack from .utils import TransformersKwargs, auto_docst...

[View in documentation](modeling_layers.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...id is None and batch_size != 1:             raise ValueError("Cannot handle batch sizes > 1 if no padding toke...

[View in documentation](modeling_layers.py_docs.md)

### `__call__`

Occurrences: 3

Context: ... """      gradient_checkpointing = False      def __call__(self, *args, **kwargs):         if self.gradient_...

[View in documentation](modeling_layers.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...ication:     base_model_prefix = "model"      def __init__(self, config):         super().__init__(config)  ...

[View in documentation](modeling_layers.py_docs.md)

### `attention_mask`

Occurrences: 13

Context: ...g             >>> out = self.layer(hidden_states, attention_mask=attention_mask)              >>> # Incorrect - hi...

[View in documentation](modeling_layers.py_docs.md)

### `auto_docstring`

Occurrences: 7

Context: ...ort Unpack from .utils import TransformersKwargs, auto_docstring, can_return_tuple, logging   logger = logging.get...

[View in documentation](modeling_layers.py_docs.md)

### `base_model_prefix`

Occurrences: 11

Context: ...tring class GenericForSequenceClassification:     base_model_prefix = "model"      def __init__(self, config):       ...

[View in documentation](modeling_layers.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ...s)          if input_ids is not None:             batch_size = input_ids.shape[0]         else:             ba...

[View in documentation](modeling_layers.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...tional  import torch import torch.nn as nn  from .cache_utils import Cache from .modeling_outputs import (     ...

[View in documentation](modeling_layers.py_docs.md)

### `can_return_tuple`

Occurrences: 4

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple, logging   logger = logging.get_logger(__name__) ...

[View in documentation](modeling_layers.py_docs.md)

### `classifier_dropout`

Occurrences: 6

Context: ....from_config(config))         if getattr(config, "classifier_dropout", None) is not None:             classifier_dropo...

[View in documentation](modeling_layers.py_docs.md)

### `do_warn`

Occurrences: 6

Context: ...ient_checkpointing and self.training:             do_warn = False             layer_name = self.__class__._...

[View in documentation](modeling_layers.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...     return getattr(self, self.base_model_prefix).embed_tokens      def set_input_embeddings(self, value):      ...

[View in documentation](modeling_layers.py_docs.md)

### `enables`

Occurrences: 1

Context: ...yers with gradient checkpointing.      This class enables gradient checkpointing functionality for a layer....

[View in documentation](modeling_layers.py_docs.md)

### `end_logits`

Occurrences: 6

Context: ...qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         start_logits = ...

[View in documentation](modeling_layers.py_docs.md)

### `end_positions`

Occurrences: 3

Context: ...tions: Optional[torch.LongTensor] = None,         end_positions: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_layers.py_docs.md)

### `forward`

Occurrences: 3

Context: ...    @can_return_tuple     @auto_docstring     def forward(         self,         input_ids: Optional[torch....

[View in documentation](modeling_layers.py_docs.md)

### `from_config`

Occurrences: 6

Context: ...bels         # Similar to `self.model = AutoModel.from_config(config)` but allows to change the base model name...

[View in documentation](modeling_layers.py_docs.md)

### `functools`

Occurrences: 1

Context: ...issions and # limitations under the License. from functools import partial from typing import Optional  impor...

[View in documentation](modeling_layers.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return getattr(self, self.base_mod...

[View in documentation](modeling_layers.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ing, can_return_tuple, logging   logger = logging.get_logger(__name__)   class GradientCheckpointingLayer(nn.M...

[View in documentation](modeling_layers.py_docs.md)

### `gradient_checkpointing`

Occurrences: 4

Context: ...default, gradient checkpointing is disabled     (`gradient_checkpointing = False`). When `model.set_gradient_checkpointing...

[View in documentation](modeling_layers.py_docs.md)

### `hidden_dropout`

Occurrences: 2

Context: ....classifier_dropout         elif getattr(config, "hidden_dropout", None) is not None:             classifier_dropo...

[View in documentation](modeling_layers.py_docs.md)

### `hidden_size`

Occurrences: 3

Context: ...ig(config))         self.score = nn.Linear(config.hidden_size, self.num_labels, bias=False)          # Initiali...

[View in documentation](modeling_layers.py_docs.md)

### `hidden_states`

Occurrences: 13

Context: ...            ```python             >>> # Correct - hidden_states passed as positional arg             >>> out = se...

[View in documentation](modeling_layers.py_docs.md)

### `input_ids`

Occurrences: 11

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modeling_layers.py_docs.md)

### `inputs_embeds`

Occurrences: 12

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         labe...

[View in documentation](modeling_layers.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...    )         hidden_states = transformer_outputs.last_hidden_state         logits = self.score(hidden_states)       ...

[View in documentation](modeling_layers.py_docs.md)

### `last_non_pad_token`

Occurrences: 4

Context: ... if self.config.pad_token_id is None:             last_non_pad_token = -1         elif input_ids is not None:         ...

[View in documentation](modeling_layers.py_docs.md)

### `layer_name`

Occurrences: 2

Context: ...training:             do_warn = False             layer_name = self.__class__.__name__             message = f...

[View in documentation](modeling_layers.py_docs.md)

### `layer_past`

Occurrences: 4

Context: ..."                 do_warn = True              if "layer_past" in kwargs and kwargs["layer_past"] is not None: ...

[View in documentation](modeling_layers.py_docs.md)

### `loss_function`

Occurrences: 3

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, pooled_logits=poole...

[View in documentation](modeling_layers.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...ch.nn as nn  from .cache_utils import Cache from .modeling_outputs import (     BaseModelOutputWithPast,     Questio...

[View in documentation](modeling_layers.py_docs.md)

### `non_pad_mask`

Occurrences: 2

Context: ...ken that is not equal to pad_token_id             non_pad_mask = (input_ids != self.config.pad_token_id).to(logi...

[View in documentation](modeling_layers.py_docs.md)

### `num_labels`

Occurrences: 6

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels         # Similar to `self.mo...

[View in documentation](modeling_layers.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ... = inputs_embeds.shape[0]          if self.config.pad_token_id is None and batch_size != 1:             raise Va...

[View in documentation](modeling_layers.py_docs.md)

### `partial`

Occurrences: 2

Context: ...itations under the License. from functools import partial from typing import Optional  import torch import ...

[View in documentation](modeling_layers.py_docs.md)

### `past_key_value`

Occurrences: 4

Context: ...be removed after deprection cycle             if "past_key_value" in kwargs and kwargs["past_key_value"] is not No...

[View in documentation](modeling_layers.py_docs.md)

### `past_key_values`

Occurrences: 15

Context: ..."                 do_warn = True              if "past_key_values" in kwargs and kwargs["past_key_values"] is not N...

[View in documentation](modeling_layers.py_docs.md)

### `pooled_logits`

Occurrences: 4

Context: ...ion with `inputs_embeds.`"             )          pooled_logits = logits[torch.arange(batch_size, device=logits.d...

[View in documentation](modeling_layers.py_docs.md)

### `position_ids`

Occurrences: 9

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modeling_layers.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...e weights and apply final processing         self.post_init()      @can_return_tuple     @auto_docstring     ...

[View in documentation](modeling_layers.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...utput, ) from .models.auto import AutoModel from .processing_utils import Unpack from .utils import TransformersKwar...

[View in documentation](modeling_layers.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ...efix, AutoModel.from_config(config))         self.qa_outputs = nn.Linear(config.hidden_size, 2)          # Ini...

[View in documentation](modeling_layers.py_docs.md)

### `sequence_output`

Occurrences: 6

Context: ..._embeds,             **kwargs,         )          sequence_output = outputs.last_hidden_state          logits = sel...

[View in documentation](modeling_layers.py_docs.md)

### `set_gradient_checkpointing`

Occurrences: 1

Context: ...  (`gradient_checkpointing = False`). When `model.set_gradient_checkpointing()` is called, gradient checkpointing is     enabl...

[View in documentation](modeling_layers.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...lf, self.base_model_prefix).embed_tokens      def set_input_embeddings(self, value):         getattr(self, self.base_mod...

[View in documentation](modeling_layers.py_docs.md)

### `setattr`

Occurrences: 3

Context: ...e model name if needed in the child class         setattr(self, self.base_model_prefix, AutoModel.from_conf...

[View in documentation](modeling_layers.py_docs.md)

### `start_logits`

Occurrences: 6

Context: ...logits = self.qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         sta...

[View in documentation](modeling_layers.py_docs.md)

### `start_positions`

Occurrences: 3

Context: ...beds: Optional[torch.FloatTensor] = None,         start_positions: Optional[torch.LongTensor] = None,         end_p...

[View in documentation](modeling_layers.py_docs.md)

### `token_indices`

Occurrences: 2

Context: ...en_id).to(logits.device, torch.int32)             token_indices = torch.arange(input_ids.shape[-1], device=logits...

[View in documentation](modeling_layers.py_docs.md)

### `torch`

Occurrences: 22

Context: ...mport partial from typing import Optional  import torch import torch.nn as nn  from .cache_utils import C...

[View in documentation](modeling_layers.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ... from typing import Optional  import torch import torch.nn as nn  from .cache_utils import Cache from .model...

[View in documentation](modeling_layers.py_docs.md)

### `transformer_outputs`

Occurrences: 5

Context: ...   ) -> SequenceClassifierOutputWithPast:         transformer_outputs: BaseModelOutputWithPast = getattr(self, self.bas...

[View in documentation](modeling_layers.py_docs.md)

### `typing`

Occurrences: 1

Context: ...r the License. from functools import partial from typing import Optional  import torch import torch.nn as ...

[View in documentation](modeling_layers.py_docs.md)

### `use_cache`

Occurrences: 10

Context: ...inting in {layer_name}. Setting"              if "use_cache" in kwargs and kwargs["use_cache"]:              ...

[View in documentation](modeling_layers.py_docs.md)

### `use_reentrant`

Occurrences: 1

Context: ...          When using gradient checkpointing with `use_reentrant=True`, inputs that require gradients (e.g. hidden...

[View in documentation](modeling_layers.py_docs.md)

### `warning_once`

Occurrences: 2

Context: ... message.rstrip(",") + "."                 logger.warning_once(message)              return self._gradient_check...

[View in documentation](modeling_layers.py_docs.md)

