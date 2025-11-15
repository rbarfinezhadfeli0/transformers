# Keywords: modular_bitnet.py

**File**: `src/transformers/models/bitnet/modular_bitnet.py`
**Keywords extracted**: 97

---

## Keyword Index

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...salLMOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_bitnet.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, BitNetForCausalLM          >>> model = BitNetFor...

[View in documentation](modular_bitnet.py_docs.md)

### `BitNet`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2025 The BitNet Team and The HuggingFace Inc. team. All rights re...

[View in documentation](modular_bitnet.py_docs.md)

### `BitNetAttention`

Occurrences: 1

Context: ...elf.up_proj(x)))         return down_proj   class BitNetAttention(LlamaAttention):     def __init__(self, config: B...

[View in documentation](modular_bitnet.py_docs.md)

### `BitNetConfig`

Occurrences: 3

Context: ...tion_forward, ) from .configuration_bitnet import BitNetConfig   logger = logging.get_logger(__name__)   class B...

[View in documentation](modular_bitnet.py_docs.md)

### `BitNetDecoderLayer`

Occurrences: 1

Context: ...         return attn_output, attn_weights   class BitNetDecoderLayer(LlamaDecoderLayer):     pass   class BitNetModel(...

[View in documentation](modular_bitnet.py_docs.md)

### `BitNetForCausalLM`

Occurrences: 4

Context: ...  class BitNetModel(LlamaModel):     pass   class BitNetForCausalLM(LlamaForCausalLM):     _tied_weights_keys = {"lm_...

[View in documentation](modular_bitnet.py_docs.md)

### `BitNetMLP`

Occurrences: 1

Context: ...ass BitNetRMSNorm(LlamaRMSNorm):     pass   class BitNetMLP(GemmaMLP):     def __init__(self, config: BitNetC...

[View in documentation](modular_bitnet.py_docs.md)

### `BitNetModel`

Occurrences: 2

Context: ...DecoderLayer(LlamaDecoderLayer):     pass   class BitNetModel(LlamaModel):     pass   class BitNetForCausalLM(L...

[View in documentation](modular_bitnet.py_docs.md)

### `BitNetPreTrainedModel`

Occurrences: 1

Context: ...     "BitNetForCausalLM",     "BitNetModel",     "BitNetPreTrainedModel",  # noqa: F822 ] ...

[View in documentation](modular_bitnet.py_docs.md)

### `BitNetRMSNorm`

Occurrences: 3

Context: ...g   logger = logging.get_logger(__name__)   class BitNetRMSNorm(LlamaRMSNorm):     pass   class BitNetMLP(GemmaML...

[View in documentation](modular_bitnet.py_docs.md)

### `Cache`

Occurrences: 2

Context: ...ptional  import torch  from ...cache_utils import Cache from ...modeling_flash_attention_utils import Fla...

[View in documentation](modular_bitnet.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...rch BitNet model."""  from collections.abc import Callable from typing import Optional  import torch  from ....

[View in documentation](modular_bitnet.py_docs.md)

### `CausalLMOutputWithPast`

Occurrences: 2

Context: ...shAttentionKwargs from ...modeling_outputs import CausalLMOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modular_bitnet.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...che from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_outputs import CausalLMOutputWit...

[View in documentation](modular_bitnet.py_docs.md)

### `GemmaMLP`

Occurrences: 2

Context: ...import logging from ..gemma.modeling_gemma import GemmaMLP from ..llama.modeling_llama import (     LlamaAtt...

[View in documentation](modular_bitnet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...ng=utf-8 # Copyright 2025 The BitNet Team and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modular_bitnet.py_docs.md)

### `LlamaAttention`

Occurrences: 2

Context: ...GemmaMLP from ..llama.modeling_llama import (     LlamaAttention,     LlamaDecoderLayer,     LlamaForCausalLM,    ...

[View in documentation](modular_bitnet.py_docs.md)

### `LlamaDecoderLayer`

Occurrences: 2

Context: ...a.modeling_llama import (     LlamaAttention,     LlamaDecoderLayer,     LlamaForCausalLM,     LlamaModel,     LlamaR...

[View in documentation](modular_bitnet.py_docs.md)

### `LlamaModel`

Occurrences: 2

Context: ...     LlamaDecoderLayer,     LlamaForCausalLM,     LlamaModel,     LlamaRMSNorm,     apply_rotary_pos_emb,     ...

[View in documentation](modular_bitnet.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[FlashAttentionK...

[View in documentation](modular_bitnet.py_docs.md)

### `Optional`

Occurrences: 5

Context: ...ollections.abc import Callable from typing import Optional  import torch  from ...cache_utils import Cache f...

[View in documentation](modular_bitnet.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...he specific language governing permissions and """PyTorch BitNet model."""  from collections.abc import Cal...

[View in documentation](modular_bitnet.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...TENTION_FUNCTIONS from ...processing_utils import Unpack from ...utils import logging from ..gemma.modelin...

[View in documentation](modular_bitnet.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...m):     pass   class BitNetMLP(GemmaMLP):     def __init__(self, config: BitNetConfig):         super().__in...

[View in documentation](modular_bitnet.py_docs.md)

### `act_fn`

Occurrences: 1

Context: ...down_proj = self.down_proj(self.ffn_sub_norm(self.act_fn(self.gate_proj(x)) * self.up_proj(x)))         re...

[View in documentation](modular_bitnet.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ...orCausalLM,     LlamaModel,     LlamaRMSNorm,     apply_rotary_pos_emb,     eager_attention_forward, ) from .configurati...

[View in documentation](modular_bitnet.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...       dropout=0.0 if not self.training else self.attention_dropout,             scaling=self.scaling,             **...

[View in documentation](modular_bitnet.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward          if s...

[View in documentation](modular_bitnet.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...dings: tuple[torch.Tensor, torch.Tensor],         attention_mask: Optional[torch.Tensor],         past_key_values:...

[View in documentation](modular_bitnet.py_docs.md)

### `attn_output`

Occurrences: 8

Context: ...CTIONS[self.config._attn_implementation]          attn_output, attn_weights = attention_interface(             ...

[View in documentation](modular_bitnet.py_docs.md)

### `attn_sub_norm`

Occurrences: 2

Context: ... super().__init__(config, layer_idx)         self.attn_sub_norm = BitNetRMSNorm(config.hidden_size, eps=config.rm...

[View in documentation](modular_bitnet.py_docs.md)

### `attn_weights`

Occurrences: 2

Context: ...onfig._attn_implementation]          attn_output, attn_weights = attention_interface(             self,         ...

[View in documentation](modular_bitnet.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ....input_ids, max_length=100)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modular_bitnet.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ..."""         labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labe...

[View in documentation](modular_bitnet.py_docs.md)

### `begin_of_text`

Occurrences: 1

Context: ...ft/bitnet-b1.58-2B-4T")          >>> prompt = f'<|begin_of_text|>User: Hey, are you conscious? Can you talk to me...

[View in documentation](modular_bitnet.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modular_bitnet.py_docs.md)

### `cache_position`

Occurrences: 4

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_bitnet.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...rom typing import Optional  import torch  from ...cache_utils import Cache from ...modeling_flash_attention_uti...

[View in documentation](modular_bitnet.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "User: Hey, are you conscious? ...

[View in documentation](modular_bitnet.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...permissions and """PyTorch BitNet model."""  from collections.abc import Callable from typing import Optional  impo...

[View in documentation](modular_bitnet.py_docs.md)

### `configuration_bitnet`

Occurrences: 1

Context: ...ary_pos_emb,     eager_attention_forward, ) from .configuration_bitnet import BitNetConfig   logger = logging.get_logger...

[View in documentation](modular_bitnet.py_docs.md)

### `down_proj`

Occurrences: 3

Context: ....rms_norm_eps)      def forward(self, x):         down_proj = self.down_proj(self.ffn_sub_norm(self.act_fn(se...

[View in documentation](modular_bitnet.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...,     LlamaRMSNorm,     apply_rotary_pos_emb,     eager_attention_forward, ) from .configuration_bitnet import BitNetConfig...

[View in documentation](modular_bitnet.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...   _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}     _tp_plan = None     _pp_plan = None ...

[View in documentation](modular_bitnet.py_docs.md)

### `eot_id`

Occurrences: 1

Context: ...ser: Hey, are you conscious? Can you talk to me?<|eot_id|>Assistant: '         >>> inputs = tokenizer(prom...

[View in documentation](modular_bitnet.py_docs.md)

### `ffn_sub_norm`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.ffn_sub_norm = BitNetRMSNorm(config.intermediate_size, eps=con...

[View in documentation](modular_bitnet.py_docs.md)

### `forward`

Occurrences: 4

Context: ...ermediate_size, eps=config.rms_norm_eps)      def forward(self, x):         down_proj = self.down_proj(self...

[View in documentation](modular_bitnet.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...orCausalLM          >>> model = BitNetForCausalLM.from_pretrained("microsoft/bitnet-b1.58-2B-4T")         >>> token...

[View in documentation](modular_bitnet.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...self.down_proj(self.ffn_sub_norm(self.act_fn(self.gate_proj(x)) * self.up_proj(x)))         return down_proj ...

[View in documentation](modular_bitnet.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=100...

[View in documentation](modular_bitnet.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ion_bitnet import BitNetConfig   logger = logging.get_logger(__name__)   class BitNetRMSNorm(LlamaRMSNorm):   ...

[View in documentation](modular_bitnet.py_docs.md)

### `head_dim`

Occurrences: 1

Context: ...1]         hidden_shape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_state...

[View in documentation](modular_bitnet.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modular_bitnet.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...        self.attn_sub_norm = BitNetRMSNorm(config.hidden_size, eps=config.rms_norm_eps)      def forward(      ...

[View in documentation](modular_bitnet.py_docs.md)

### `hidden_states`

Occurrences: 5

Context: ...norm_eps)      def forward(         self,         hidden_states: torch.Tensor,         position_embeddings: tuple...

[View in documentation](modular_bitnet.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...s.,             config.vocab_size]` or -100 (see `input_ids` docstring). Tokens with indices set to `-100` ar...

[View in documentation](modular_bitnet.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...le[torch.Tensor, Optional[torch.Tensor]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modular_bitnet.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...         self.ffn_sub_norm = BitNetRMSNorm(config.intermediate_size, eps=config.rms_norm_eps)      def forward(self, ...

[View in documentation](modular_bitnet.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ..._shape).transpose(1, 2)         key_states = self.k_proj(hidden_states).view(hidden_shape).transpose(1, 2)...

[View in documentation](modular_bitnet.py_docs.md)

### `key_states`

Occurrences: 6

Context: ...tates).view(hidden_shape).transpose(1, 2)         key_states = self.k_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_bitnet.py_docs.md)

### `layer_idx`

Occurrences: 3

Context: ...on):     def __init__(self, config: BitNetConfig, layer_idx: int):         super().__init__(config, layer_idx...

[View in documentation](modular_bitnet.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...lLM(LlamaForCausalLM):     _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}     _tp_pla...

[View in documentation](modular_bitnet.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import logging from ..gemma.modeling_gemma import GemmaMLP from ...

[View in documentation](modular_bitnet.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=100)         >>> tokenizer.batch_decode(generate_...

[View in documentation](modular_bitnet.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...t torch  from ...cache_utils import Cache from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_outp...

[View in documentation](modular_bitnet.py_docs.md)

### `modeling_gemma`

Occurrences: 1

Context: ... Unpack from ...utils import logging from ..gemma.modeling_gemma import GemmaMLP from ..llama.modeling_llama impor...

[View in documentation](modular_bitnet.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ...gemma.modeling_gemma import GemmaMLP from ..llama.modeling_llama import (     LlamaAttention,     LlamaDecoderLaye...

[View in documentation](modular_bitnet.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_outputs import CausalLMOutputWithPast from ...modeling_ut...

[View in documentation](modular_bitnet.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ing_outputs import CausalLMOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing...

[View in documentation](modular_bitnet.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...ut)  # diff with Llama         attn_output = self.o_proj(attn_output)         return attn_output, attn_wei...

[View in documentation](modular_bitnet.py_docs.md)

### `past_key_values`

Occurrences: 3

Context: ...  attention_mask: Optional[torch.Tensor],         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modular_bitnet.py_docs.md)

### `position_embeddings`

Occurrences: 2

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modular_bitnet.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...utils import logging from ....

[View in documentation](modular_bitnet.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ..., -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).transpose(1, 2)...

[View in documentation](modular_bitnet.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_bitnet.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...sistant: '         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modular_bitnet.py_docs.md)

### `rms_norm_eps`

Occurrences: 2

Context: ...itNetRMSNorm(config.intermediate_size, eps=config.rms_norm_eps)      def forward(self, x):         down_proj = s...

[View in documentation](modular_bitnet.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modular_bitnet.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modular_bitnet.py_docs.md)

### `super_kwargs`

Occurrences: 2

Context: ... = None      def forward(         self,         **super_kwargs,     ) -> CausalLMOutputWithPast:         r"""   ...

[View in documentation](modular_bitnet.py_docs.md)

### `torch`

Occurrences: 9

Context: ...port Callable from typing import Optional  import torch  from ...cache_utils import Cache from ...modelin...

[View in documentation](modular_bitnet.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...e modeling loss. Indices should either be in `[0, transformers.,             config.vocab_size]` or -100 (see `i...

[View in documentation](modular_bitnet.py_docs.md)

### `typing`

Occurrences: 1

Context: ...el."""  from collections.abc import Callable from typing import Optional  import torch  from ...cache_util...

[View in documentation](modular_bitnet.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ...fn_sub_norm(self.act_fn(self.gate_proj(x)) * self.up_proj(x)))         return down_proj   class BitNetAtten...

[View in documentation](modular_bitnet.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...hape).transpose(1, 2)         value_states = self.v_proj(hidden_states).view(hidden_shape).transpose(1, 2)...

[View in documentation](modular_bitnet.py_docs.md)

### `value_states`

Occurrences: 4

Context: ...tates).view(hidden_shape).transpose(1, 2)         value_states = self.v_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_bitnet.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...ther be in `[0, transformers.,             config.vocab_size]` or -100 (see `input_ids` docstring). Tokens wit...

[View in documentation](modular_bitnet.py_docs.md)

