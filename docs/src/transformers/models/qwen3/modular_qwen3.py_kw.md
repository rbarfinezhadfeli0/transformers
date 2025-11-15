# Keywords: modular_qwen3.py

**File**: `src/transformers/models/qwen3/modular_qwen3.py`
**Keywords extracted**: 89

---

## Keyword Index

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...salLMOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_qwen3.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, Qwen3ForCausalLM          >>> model = Qwen3ForCa...

[View in documentation](modular_qwen3.py_docs.md)

### `Cache`

Occurrences: 2

Context: ...ptional  import torch  from ...cache_utils import Cache from ...modeling_flash_attention_utils import Fla...

[View in documentation](modular_qwen3.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...orch Qwen3 model."""  from collections.abc import Callable from typing import Optional  import torch  from ....

[View in documentation](modular_qwen3.py_docs.md)

### `CausalLMOutputWithPast`

Occurrences: 2

Context: ...shAttentionKwargs from ...modeling_outputs import CausalLMOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modular_qwen3.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...che from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_outputs import CausalLMOutputWit...

[View in documentation](modular_qwen3.py_docs.md)

### `GemmaMLP`

Occurrences: 2

Context: ...wargs, logging from ..gemma.modeling_gemma import GemmaMLP from ..llama.modeling_llama import (     LlamaAtt...

[View in documentation](modular_qwen3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...pyright 2025 The Qwen team, Alibaba Group and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modular_qwen3.py_docs.md)

### `LlamaAttention`

Occurrences: 2

Context: ...GemmaMLP from ..llama.modeling_llama import (     LlamaAttention, ) from ..qwen2.modeling_qwen2 import (     Qwen2...

[View in documentation](modular_qwen3.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[FlashAttentionK...

[View in documentation](modular_qwen3.py_docs.md)

### `Optional`

Occurrences: 5

Context: ...ollections.abc import Callable from typing import Optional  import torch  from ...cache_utils import Cache f...

[View in documentation](modular_qwen3.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Qwen3 model."""  from collections.abc import Call...

[View in documentation](modular_qwen3.py_docs.md)

### `Qwen3Attention`

Occurrences: 1

Context: ...Embedding(Qwen2RotaryEmbedding):     pass   class Qwen3Attention(LlamaAttention):     def __init__(self, config: Q...

[View in documentation](modular_qwen3.py_docs.md)

### `Qwen3Config`

Occurrences: 2

Context: ...ntion_forward, ) from .configuration_qwen3 import Qwen3Config   logger = logging.get_logger(__name__)  _CHECKPO...

[View in documentation](modular_qwen3.py_docs.md)

### `Qwen3ForCausalLM`

Occurrences: 4

Context: ...         return attn_output, attn_weights   class Qwen3ForCausalLM(Qwen2ForCausalLM):     def forward(         self,...

[View in documentation](modular_qwen3.py_docs.md)

### `Qwen3ForQuestionAnswering`

Occurrences: 2

Context: ...on(Qwen2ForTokenClassification):     pass   class Qwen3ForQuestionAnswering(Qwen2ForQuestionAnswering):     pass   __all__ = ...

[View in documentation](modular_qwen3.py_docs.md)

### `Qwen3ForSequenceClassification`

Occurrences: 2

Context: ...   return super().forward(**super_kwargs)   class Qwen3ForSequenceClassification(Qwen2ForSequenceClassification):     pass   class...

[View in documentation](modular_qwen3.py_docs.md)

### `Qwen3ForTokenClassification`

Occurrences: 2

Context: ...Qwen2ForSequenceClassification):     pass   class Qwen3ForTokenClassification(Qwen2ForTokenClassification):     pass   class Qw...

[View in documentation](modular_qwen3.py_docs.md)

### `Qwen3MLP`

Occurrences: 1

Context: ...lass Qwen3RMSNorm(Qwen2RMSNorm):     pass   class Qwen3MLP(GemmaMLP):     pass   class Qwen3RotaryEmbedding(...

[View in documentation](modular_qwen3.py_docs.md)

### `Qwen3RMSNorm`

Occurrences: 3

Context: ..._)  _CHECKPOINT_FOR_DOC = "Qwen/Qwen3-8B"   class Qwen3RMSNorm(Qwen2RMSNorm):     pass   class Qwen3MLP(GemmaMLP...

[View in documentation](modular_qwen3.py_docs.md)

### `Qwen3RotaryEmbedding`

Occurrences: 1

Context: ...pass   class Qwen3MLP(GemmaMLP):     pass   class Qwen3RotaryEmbedding(Qwen2RotaryEmbedding):     pass   class Qwen3Atte...

[View in documentation](modular_qwen3.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, logging from ..gemma.modeling_gemma import Gemma...

[View in documentation](modular_qwen3.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...TENTION_FUNCTIONS from ...processing_utils import Unpack from ...utils import TransformersKwargs, logging ...

[View in documentation](modular_qwen3.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...s   class Qwen3Attention(LlamaAttention):     def __init__(self, config: Qwen3Config, layer_idx: int):      ...

[View in documentation](modular_qwen3.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ...,     Qwen2RMSNorm,     Qwen2RotaryEmbedding,     apply_rotary_pos_emb,     eager_attention_forward, ) from .configurati...

[View in documentation](modular_qwen3.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...       dropout=0.0 if not self.training else self.attention_dropout,             scaling=self.scaling,             sl...

[View in documentation](modular_qwen3.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_qwen3.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...dings: tuple[torch.Tensor, torch.Tensor],         attention_mask: Optional[torch.Tensor],         past_key_values:...

[View in documentation](modular_qwen3.py_docs.md)

### `attn_output`

Occurrences: 6

Context: ...CTIONS[self.config._attn_implementation]          attn_output, attn_weights = attention_interface(             ...

[View in documentation](modular_qwen3.py_docs.md)

### `attn_weights`

Occurrences: 2

Context: ...onfig._attn_implementation]          attn_output, attn_weights = attention_interface(             self,         ...

[View in documentation](modular_qwen3.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modular_qwen3.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ..."""         labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labe...

[View in documentation](modular_qwen3.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modular_qwen3.py_docs.md)

### `cache_position`

Occurrences: 4

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_qwen3.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...rom typing import Optional  import torch  from ...cache_utils import Cache from ...modeling_flash_attention_uti...

[View in documentation](modular_qwen3.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "Hey, are you conscious? Can yo...

[View in documentation](modular_qwen3.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...der the License. """PyTorch Qwen3 model."""  from collections.abc import Callable from typing import Optional  impo...

[View in documentation](modular_qwen3.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...en2RotaryEmbedding,     apply_rotary_pos_emb,     eager_attention_forward, ) from .configuration_qwen3 import Qwen3Config  ...

[View in documentation](modular_qwen3.py_docs.md)

### `forward`

Occurrences: 3

Context: ...er_type == "sliding_attention" else None      def forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modular_qwen3.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...ForCausalLM          >>> model = Qwen3ForCausalLM.from_pretrained("Qwen/Qwen3-8B")         >>> tokenizer = AutoToke...

[View in documentation](modular_qwen3.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modular_qwen3.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ation_qwen3 import Qwen3Config   logger = logging.get_logger(__name__)  _CHECKPOINT_FOR_DOC = "Qwen/Qwen3-8B" ...

[View in documentation](modular_qwen3.py_docs.md)

### `head_dim`

Occurrences: 3

Context: ...ayer_idx)         self.q_norm = Qwen3RMSNorm(self.head_dim, eps=config.rms_norm_eps)  # unlike olmo, only on...

[View in documentation](modular_qwen3.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modular_qwen3.py_docs.md)

### `hidden_states`

Occurrences: 5

Context: ...else None      def forward(         self,         hidden_states: torch.Tensor,         position_embeddings: tuple...

[View in documentation](modular_qwen3.py_docs.md)

### `input_ids`

Occurrences: 2

Context: .....,             config.vocab_size]` or -100 (see `input_ids` docstring). Tokens with indices set to `-100` ar...

[View in documentation](modular_qwen3.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...le[torch.Tensor, Optional[torch.Tensor]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modular_qwen3.py_docs.md)

### `k_norm`

Occurrences: 2

Context: ...# unlike olmo, only on the head dim!         self.k_norm = Qwen3RMSNorm(self.head_dim, eps=config.rms_norm...

[View in documentation](modular_qwen3.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...spose(1, 2)         key_states = self.k_norm(self.k_proj(hidden_states).view(hidden_shape)).transpose(1, 2...

[View in documentation](modular_qwen3.py_docs.md)

### `key_states`

Occurrences: 6

Context: ...ates).view(hidden_shape)).transpose(1, 2)         key_states = self.k_norm(self.k_proj(hidden_states).view(hid...

[View in documentation](modular_qwen3.py_docs.md)

### `layer_idx`

Occurrences: 4

Context: ...ion):     def __init__(self, config: Qwen3Config, layer_idx: int):         self.layer_type = config.layer_typ...

[View in documentation](modular_qwen3.py_docs.md)

### `layer_type`

Occurrences: 2

Context: ...onfig: Qwen3Config, layer_idx: int):         self.layer_type = config.layer_types[layer_idx] if hasattr(config...

[View in documentation](modular_qwen3.py_docs.md)

### `layer_types`

Occurrences: 2

Context: ...layer_idx: int):         self.layer_type = config.layer_types[layer_idx] if hasattr(config, "layer_types") else...

[View in documentation](modular_qwen3.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_i...

[View in documentation](modular_qwen3.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...t torch  from ...cache_utils import Cache from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_outp...

[View in documentation](modular_qwen3.py_docs.md)

### `modeling_gemma`

Occurrences: 1

Context: ...s import TransformersKwargs, logging from ..gemma.modeling_gemma import GemmaMLP from ..llama.modeling_llama impor...

[View in documentation](modular_qwen3.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ...gemma.modeling_gemma import GemmaMLP from ..llama.modeling_llama import (     LlamaAttention, ) from ..qwen2.model...

[View in documentation](modular_qwen3.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_outputs import CausalLMOutputWithPast from ...modeling_ut...

[View in documentation](modular_qwen3.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ing_outputs import CausalLMOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing...

[View in documentation](modular_qwen3.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...hape, -1).contiguous()         attn_output = self.o_proj(attn_output)         return attn_output, attn_wei...

[View in documentation](modular_qwen3.py_docs.md)

### `past_key_values`

Occurrences: 3

Context: ...  attention_mask: Optional[torch.Tensor],         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modular_qwen3.py_docs.md)

### `position_embeddings`

Occurrences: 2

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modular_qwen3.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_qwen3.py_docs.md)

### `q_norm`

Occurrences: 3

Context: ... super().__init__(config, layer_idx)         self.q_norm = Qwen3RMSNorm(self.head_dim, eps=config.rms_norm...

[View in documentation](modular_qwen3.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...ead_dim)          query_states = self.q_norm(self.q_proj(hidden_states).view(hidden_shape)).transpose(1, 2...

[View in documentation](modular_qwen3.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_norm(self.q_proj(hidden_states).view(hid...

[View in documentation](modular_qwen3.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...lk to me?"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modular_qwen3.py_docs.md)

### `rms_norm_eps`

Occurrences: 2

Context: ...f.q_norm = Qwen3RMSNorm(self.head_dim, eps=config.rms_norm_eps)  # unlike olmo, only on the head dim!         se...

[View in documentation](modular_qwen3.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modular_qwen3.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modular_qwen3.py_docs.md)

### `sliding_attention`

Occurrences: 1

Context: ...ow = config.sliding_window if self.layer_type == "sliding_attention" else None      def forward(         self,       ...

[View in documentation](modular_qwen3.py_docs.md)

### `sliding_window`

Occurrences: 4

Context: ...us post q_norm does not need reshape         self.sliding_window = config.sliding_window if self.layer_type == "sl...

[View in documentation](modular_qwen3.py_docs.md)

### `super_kwargs`

Occurrences: 2

Context: ...usalLM):     def forward(         self,         **super_kwargs: Unpack[TransformersKwargs],     ) -> CausalLMOut...

[View in documentation](modular_qwen3.py_docs.md)

### `torch`

Occurrences: 9

Context: ...port Callable from typing import Optional  import torch  from ...cache_utils import Cache from ...modelin...

[View in documentation](modular_qwen3.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...     Example:          ```python         >>> from transformers import AutoTokenizer, Qwen3ForCausalLM          >...

[View in documentation](modular_qwen3.py_docs.md)

### `typing`

Occurrences: 1

Context: ...el."""  from collections.abc import Callable from typing import Optional  import torch  from ...cache_util...

[View in documentation](modular_qwen3.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...ape)).transpose(1, 2)         value_states = self.v_proj(hidden_states).view(hidden_shape).transpose(1, 2)...

[View in documentation](modular_qwen3.py_docs.md)

### `value_states`

Occurrences: 4

Context: ...ates).view(hidden_shape)).transpose(1, 2)         value_states = self.v_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_qwen3.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ... should either be in `[0, ...,             config.vocab_size]` or -100 (see `input_ids` docstring). Tokens wit...

[View in documentation](modular_qwen3.py_docs.md)

