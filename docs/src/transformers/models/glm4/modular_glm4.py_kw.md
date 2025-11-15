# Keywords: modular_glm4.py

**File**: `src/transformers/models/glm4/modular_glm4.py`
**Keywords extracted**: 72

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, Glm4ForCausalLM          >>> model = Glm4ForCaus...

[View in documentation](modular_glm4.py_docs.md)

### `Cache`

Occurrences: 2

Context: ..., Union  import torch  from ...cache_utils import Cache from ...modeling_flash_attention_utils import Fla...

[View in documentation](modular_glm4.py_docs.md)

### `CausalLMOutputWithPast`

Occurrences: 2

Context: ...heckpointingLayer from ...modeling_outputs import CausalLMOutputWithPast from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_glm4.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...che from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpoint...

[View in documentation](modular_glm4.py_docs.md)

### `FloatTensor`

Occurrences: 3

Context: ...npack[FlashAttentionKwargs],     ) -> tuple[torch.FloatTensor, Optional[tuple[torch.FloatTensor, torch.FloatTen...

[View in documentation](modular_glm4.py_docs.md)

### `Glm4Attention`

Occurrences: 2

Context: ...ize = config.hidden_size         self.self_attn = Glm4Attention(config=config, layer_idx=layer_idx)          self...

[View in documentation](modular_glm4.py_docs.md)

### `Glm4Config`

Occurrences: 2

Context: ...i3 import Phi3MLP from .configuration_glm4 import Glm4Config from .modeling_glm4 import Glm4RMSNorm   logger =...

[View in documentation](modular_glm4.py_docs.md)

### `Glm4DecoderLayer`

Occurrences: 1

Context: ...-0414"   class Glm4MLP(Phi3MLP):     pass   class Glm4DecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modular_glm4.py_docs.md)

### `Glm4ForCausalLM`

Occurrences: 4

Context: ...ass Glm4Attention(GlmAttention):     pass   class Glm4ForCausalLM(GlmForCausalLM):     def forward(         self,  ...

[View in documentation](modular_glm4.py_docs.md)

### `Glm4ForSequenceClassification`

Occurrences: 2

Context: ...   return super().forward(**super_kwargs)   class Glm4ForSequenceClassification(GlmForSequenceClassification):     pass   class G...

[View in documentation](modular_glm4.py_docs.md)

### `Glm4ForTokenClassification`

Occurrences: 2

Context: ...n(GlmForSequenceClassification):     pass   class Glm4ForTokenClassification(GlmForTokenClassification):     pass   __all__ = ...

[View in documentation](modular_glm4.py_docs.md)

### `Glm4MLP`

Occurrences: 2

Context: ...HECKPOINT_FOR_DOC = "THUDM/GLM-4-9B-0414"   class Glm4MLP(Phi3MLP):     pass   class Glm4DecoderLayer(Gradi...

[View in documentation](modular_glm4.py_docs.md)

### `Glm4RMSNorm`

Occurrences: 5

Context: ...glm4 import Glm4Config from .modeling_glm4 import Glm4RMSNorm   logger = logging.get_logger(__name__)  _CHECKPO...

[View in documentation](modular_glm4.py_docs.md)

### `GlmAttention`

Occurrences: 2

Context: ...ersKwargs, logging from ..glm.modeling_glm import GlmAttention, GlmForCausalLM, GlmForSequenceClassification, Gl...

[View in documentation](modular_glm4.py_docs.md)

### `GlmForSequenceClassification`

Occurrences: 2

Context: ...modeling_glm import GlmAttention, GlmForCausalLM, GlmForSequenceClassification, GlmForTokenClassification from ..phi3.modeling_p...

[View in documentation](modular_glm4.py_docs.md)

### `GlmForTokenClassification`

Occurrences: 2

Context: ...on, GlmForCausalLM, GlmForSequenceClassification, GlmForTokenClassification from ..phi3.modeling_phi3 import Phi3MLP from .co...

[View in documentation](modular_glm4.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import CausalLMOutputWit...

[View in documentation](modular_glm4.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...tf-8 # Copyright 2025 The GLM4 & ZhipuAI team and HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](modular_glm4.py_docs.md)

### `LongTensor`

Occurrences: 3

Context: ...sor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache]...

[View in documentation](modular_glm4.py_docs.md)

### `Optional`

Occurrences: 8

Context: ...limitations under the License. from typing import Optional, Union  import torch  from ...cache_utils import ...

[View in documentation](modular_glm4.py_docs.md)

### `Phi3MLP`

Occurrences: 2

Context: ...enClassification from ..phi3.modeling_phi3 import Phi3MLP from .configuration_glm4 import Glm4Config from ....

[View in documentation](modular_glm4.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, logging from ..glm.modeling_glm import GlmAttent...

[View in documentation](modular_glm4.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...lLMOutputWithPast from ...processing_utils import Unpack from ...utils import TransformersKwargs, logging ...

[View in documentation](modular_glm4.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...DecoderLayer(GradientCheckpointingLayer):     def __init__(self, config: Glm4Config, layer_idx: int):       ...

[View in documentation](modular_glm4.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modular_glm4.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modular_glm4.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ..."""         labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labe...

[View in documentation](modular_glm4.py_docs.md)

### `cache_position`

Occurrences: 3

Context: ...       use_cache: Optional[bool] = False,         cache_position: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modular_glm4.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...ing import Optional, Union  import torch  from ...cache_utils import Cache from ...modeling_flash_attention_uti...

[View in documentation](modular_glm4.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "Hey, are you conscious? Can yo...

[View in documentation](modular_glm4.py_docs.md)

### `forward`

Occurrences: 3

Context: ...ig.hidden_size, eps=config.rms_norm_eps)      def forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modular_glm4.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...4ForCausalLM          >>> model = Glm4ForCausalLM.from_pretrained("THUDM/GLM-4-9B-0414")         >>> tokenizer = Au...

[View in documentation](modular_glm4.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modular_glm4.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...deling_glm4 import Glm4RMSNorm   logger = logging.get_logger(__name__)  _CHECKPOINT_FOR_DOC = "THUDM/GLM-4-9B-...

[View in documentation](modular_glm4.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ...dx: int):         super().__init__()         self.hidden_size = config.hidden_size         self.self_attn = Glm...

[View in documentation](modular_glm4.py_docs.md)

### `hidden_states`

Occurrences: 21

Context: ...norm_eps)      def forward(         self,         hidden_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modular_glm4.py_docs.md)

### `input_ids`

Occurrences: 2

Context: .....,             config.vocab_size]` or -100 (see `input_ids` docstring). Tokens with indices set to `-100` ar...

[View in documentation](modular_glm4.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...          self.mlp = Glm4MLP(config)         self.input_layernorm = Glm4RMSNorm(config.hidden_size, eps=config.rms_...

[View in documentation](modular_glm4.py_docs.md)

### `layer_idx`

Occurrences: 3

Context: ...ayer):     def __init__(self, config: Glm4Config, layer_idx: int):         super().__init__()         self.hi...

[View in documentation](modular_glm4.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_i...

[View in documentation](modular_glm4.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...t torch  from ...cache_utils import Cache from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modular_glm4.py_docs.md)

### `modeling_glm`

Occurrences: 1

Context: ...ils import TransformersKwargs, logging from ..glm.modeling_glm import GlmAttention, GlmForCausalLM, GlmForSequen...

[View in documentation](modular_glm4.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modular_glm4.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import CausalLMOutputWithPast from ...processing_...

[View in documentation](modular_glm4.py_docs.md)

### `past_key_values`

Occurrences: 3

Context: ...n_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache] = None,         use_cache: Optio...

[View in documentation](modular_glm4.py_docs.md)

### `position_embeddings`

Occurrences: 3

Context: ...ition: Optional[torch.LongTensor] = None,         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modular_glm4.py_docs.md)

### `position_ids`

Occurrences: 3

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_glm4.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = Glm4RMSNorm(config.hidden_size, eps=config.rms_...

[View in documentation](modular_glm4.py_docs.md)

### `post_mlp_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_mlp_layernorm = Glm4RMSNorm(config.hidden_size, eps=config.rms_...

[View in documentation](modular_glm4.py_docs.md)

### `post_self_attn_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_self_attn_layernorm = Glm4RMSNorm(config.hidden_size, eps=config.rms_...

[View in documentation](modular_glm4.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ing_outputs import CausalLMOutputWithPast from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_glm4.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...lk to me?"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modular_glm4.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...norm = Glm4RMSNorm(config.hidden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = Glm4RMSN...

[View in documentation](modular_glm4.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...elf.hidden_size = config.hidden_size         self.self_attn = Glm4Attention(config=config, layer_idx=layer_id...

[View in documentation](modular_glm4.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modular_glm4.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modular_glm4.py_docs.md)

### `super_kwargs`

Occurrences: 2

Context: ...usalLM):     def forward(         self,         **super_kwargs: Unpack[TransformersKwargs],     ) -> Union[tuple...

[View in documentation](modular_glm4.py_docs.md)

### `torch`

Occurrences: 11

Context: ...cense. from typing import Optional, Union  import torch  from ...cache_utils import Cache from ...modelin...

[View in documentation](modular_glm4.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...     Example:          ```python         >>> from transformers import AutoTokenizer, Glm4ForCausalLM          >>...

[View in documentation](modular_glm4.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import Optional, Union  import torch  from ...cac...

[View in documentation](modular_glm4.py_docs.md)

### `use_cache`

Occurrences: 3

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = False,         cache_position: ...

[View in documentation](modular_glm4.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ... should either be in `[0, ...,             config.vocab_size]` or -100 (see `input_ids` docstring). Tokens wit...

[View in documentation](modular_glm4.py_docs.md)

