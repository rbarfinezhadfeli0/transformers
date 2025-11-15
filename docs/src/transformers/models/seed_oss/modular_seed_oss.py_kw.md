# Keywords: modular_seed_oss.py

**File**: `src/transformers/models/seed_oss/modular_seed_oss.py`
**Keywords extracted**: 103

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...import torch.nn as nn  from ...activations import ACT2FN from ...cache_utils import Cache from ...modeling...

[View in documentation](modular_seed_oss.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...salLMOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_seed_oss.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, SeedOssForCausalLM          >>> model = SeedOssF...

[View in documentation](modular_seed_oss.py_docs.md)

### `ByteDance`

Occurrences: 3

Context: ...ging.get_logger(__name__)  _CHECKPOINT_FOR_DOC = "ByteDance-Seed/SeedOss-36B"   class SeedOssRMSNorm(LlamaRMS...

[View in documentation](modular_seed_oss.py_docs.md)

### `Cache`

Occurrences: 2

Context: ...ivations import ACT2FN from ...cache_utils import Cache from ...modeling_outputs import CausalLMOutputWit...

[View in documentation](modular_seed_oss.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...ch SeedOss model."""  from collections.abc import Callable from typing import Optional  import torch import ...

[View in documentation](modular_seed_oss.py_docs.md)

### `CausalLMOutputWithPast`

Occurrences: 2

Context: ...tils import Cache from ...modeling_outputs import CausalLMOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modular_seed_oss.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 Bytedance-Seed Ltd and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modular_seed_oss.py_docs.md)

### `LlamaDecoderLayer`

Occurrences: 2

Context: ... logging from ..llama.modeling_llama import (     LlamaDecoderLayer,     LlamaForCausalLM,     LlamaForQuestionAnswer...

[View in documentation](modular_seed_oss.py_docs.md)

### `LlamaForQuestionAnswering`

Occurrences: 2

Context: ...     LlamaDecoderLayer,     LlamaForCausalLM,     LlamaForQuestionAnswering,     LlamaForSequenceClassification,     LlamaFor...

[View in documentation](modular_seed_oss.py_docs.md)

### `LlamaForSequenceClassification`

Occurrences: 2

Context: ...maForCausalLM,     LlamaForQuestionAnswering,     LlamaForSequenceClassification,     LlamaForTokenClassification,     LlamaModel,...

[View in documentation](modular_seed_oss.py_docs.md)

### `LlamaForTokenClassification`

Occurrences: 2

Context: ...nswering,     LlamaForSequenceClassification,     LlamaForTokenClassification,     LlamaModel,     LlamaPreTrainedModel,     Ll...

[View in documentation](modular_seed_oss.py_docs.md)

### `LlamaModel`

Occurrences: 2

Context: ...ssification,     LlamaForTokenClassification,     LlamaModel,     LlamaPreTrainedModel,     LlamaRMSNorm,     ...

[View in documentation](modular_seed_oss.py_docs.md)

### `LlamaPreTrainedModel`

Occurrences: 2

Context: ... LlamaForTokenClassification,     LlamaModel,     LlamaPreTrainedModel,     LlamaRMSNorm,     apply_rotary_pos_emb,     ...

[View in documentation](modular_seed_oss.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[TransformersKwa...

[View in documentation](modular_seed_oss.py_docs.md)

### `Optional`

Occurrences: 4

Context: ...ollections.abc import Callable from typing import Optional  import torch import torch.nn as nn  from ...acti...

[View in documentation](modular_seed_oss.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch SeedOss model."""  from collections.abc import Ca...

[View in documentation](modular_seed_oss.py_docs.md)

### `SeedOss`

Occurrences: 4

Context: ...s and # limitations under the License. """PyTorch SeedOss model."""  from collections.abc import Callable f...

[View in documentation](modular_seed_oss.py_docs.md)

### `SeedOssAttention`

Occurrences: 1

Context: ...g=self.training)         return down_proj   class SeedOssAttention(nn.Module):     def __init__(self, config: SeedOs...

[View in documentation](modular_seed_oss.py_docs.md)

### `SeedOssConfig`

Occurrences: 2

Context: ...on_forward, ) from .configuration_seed_oss import SeedOssConfig   logger = logging.get_logger(__name__)  _CHECKPO...

[View in documentation](modular_seed_oss.py_docs.md)

### `SeedOssDecoderLayer`

Occurrences: 1

Context: ...         return attn_output, attn_weights   class SeedOssDecoderLayer(LlamaDecoderLayer):     pass   class SeedOssPreTr...

[View in documentation](modular_seed_oss.py_docs.md)

### `SeedOssForCausalLM`

Occurrences: 4

Context: ... class SeedOssModel(LlamaModel):     pass   class SeedOssForCausalLM(LlamaForCausalLM):     def forward(         self,...

[View in documentation](modular_seed_oss.py_docs.md)

### `SeedOssForQuestionAnswering`

Occurrences: 2

Context: ...on(LlamaForTokenClassification):     pass   class SeedOssForQuestionAnswering(LlamaForQuestionAnswering):     pass   __all__ = ...

[View in documentation](modular_seed_oss.py_docs.md)

### `SeedOssForSequenceClassification`

Occurrences: 2

Context: ...   return super().forward(**super_kwargs)   class SeedOssForSequenceClassification(LlamaForSequenceClassification):     pass   class...

[View in documentation](modular_seed_oss.py_docs.md)

### `SeedOssForTokenClassification`

Occurrences: 2

Context: ...LlamaForSequenceClassification):     pass   class SeedOssForTokenClassification(LlamaForTokenClassification):     pass   class Se...

[View in documentation](modular_seed_oss.py_docs.md)

### `SeedOssMLP`

Occurrences: 1

Context: ...ss SeedOssRMSNorm(LlamaRMSNorm):     pass   class SeedOssMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modular_seed_oss.py_docs.md)

### `SeedOssModel`

Occurrences: 2

Context: ...inedModel(LlamaPreTrainedModel):     pass   class SeedOssModel(LlamaModel):     pass   class SeedOssForCausalLM(...

[View in documentation](modular_seed_oss.py_docs.md)

### `SeedOssPreTrainedModel`

Occurrences: 2

Context: ...DecoderLayer(LlamaDecoderLayer):     pass   class SeedOssPreTrainedModel(LlamaPreTrainedModel):     pass   class SeedOssMo...

[View in documentation](modular_seed_oss.py_docs.md)

### `SeedOssRMSNorm`

Occurrences: 1

Context: ...NT_FOR_DOC = "ByteDance-Seed/SeedOss-36B"   class SeedOssRMSNorm(LlamaRMSNorm):     pass   class SeedOssMLP(nn.Mod...

[View in documentation](modular_seed_oss.py_docs.md)

### `TransformersKwargs`

Occurrences: 3

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, logging from ..llama.modeling_llama import (    ...

[View in documentation](modular_seed_oss.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...TENTION_FUNCTIONS from ...processing_utils import Unpack from ...utils import TransformersKwargs, logging ...

[View in documentation](modular_seed_oss.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...:     pass   class SeedOssMLP(nn.Module):     def __init__(self, config):         super().__init__()        ...

[View in documentation](modular_seed_oss.py_docs.md)

### `act_fn`

Occurrences: 2

Context: ...f.hidden_size, bias=config.mlp_bias)         self.act_fn = ACT2FN[config.hidden_act]         self.residual...

[View in documentation](modular_seed_oss.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ...,     LlamaPreTrainedModel,     LlamaRMSNorm,     apply_rotary_pos_emb,     eager_attention_forward, ) from .configurati...

[View in documentation](modular_seed_oss.py_docs.md)

### `attention_bias`

Occurrences: 3

Context: ....num_attention_heads * self.head_dim, bias=config.attention_bias         )         self.k_proj = nn.Linear(       ...

[View in documentation](modular_seed_oss.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...  self.scaling = self.head_dim**-0.5         self.attention_dropout = config.attention_dropout         self.is_causal...

[View in documentation](modular_seed_oss.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_seed_oss.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...dings: tuple[torch.Tensor, torch.Tensor],         attention_mask: Optional[torch.Tensor],         past_key_values:...

[View in documentation](modular_seed_oss.py_docs.md)

### `attention_out_bias`

Occurrences: 1

Context: ... * self.head_dim, config.hidden_size, bias=config.attention_out_bias         )          self.residual_dropout = config...

[View in documentation](modular_seed_oss.py_docs.md)

### `attn_output`

Occurrences: 8

Context: ...CTIONS[self.config._attn_implementation]          attn_output, attn_weights = attention_interface(             ...

[View in documentation](modular_seed_oss.py_docs.md)

### `attn_weights`

Occurrences: 2

Context: ...onfig._attn_implementation]          attn_output, attn_weights = attention_interface(             self,         ...

[View in documentation](modular_seed_oss.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modular_seed_oss.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ..."""         labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labe...

[View in documentation](modular_seed_oss.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modular_seed_oss.py_docs.md)

### `cache_position`

Occurrences: 4

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_seed_oss.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ... as nn  from ...activations import ACT2FN from ...cache_utils import Cache from ...modeling_outputs import Caus...

[View in documentation](modular_seed_oss.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "Hey, are you conscious? Can yo...

[View in documentation](modular_seed_oss.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...r the License. """PyTorch SeedOss model."""  from collections.abc import Callable from typing import Optional  impo...

[View in documentation](modular_seed_oss.py_docs.md)

### `configuration_seed_oss`

Occurrences: 1

Context: ...ary_pos_emb,     eager_attention_forward, ) from .configuration_seed_oss import SeedOssConfig   logger = logging.get_logge...

[View in documentation](modular_seed_oss.py_docs.md)

### `down_proj`

Occurrences: 6

Context: ...rmediate_size, bias=config.mlp_bias)         self.down_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modular_seed_oss.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...,     LlamaRMSNorm,     apply_rotary_pos_emb,     eager_attention_forward, ) from .configuration_seed_oss import SeedOssCon...

[View in documentation](modular_seed_oss.py_docs.md)

### `forward`

Occurrences: 4

Context: ...sidual_dropout = config.residual_dropout      def forward(self, x):         down_proj = self.down_proj(self...

[View in documentation](modular_seed_oss.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...rCausalLM          >>> model = SeedOssForCausalLM.from_pretrained("ByteDance-Seed/SeedOss-36B")         >>> tokeniz...

[View in documentation](modular_seed_oss.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...iate_size = config.intermediate_size         self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modular_seed_oss.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modular_seed_oss.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._seed_oss import SeedOssConfig   logger = logging.get_logger(__name__)  _CHECKPOINT_FOR_DOC = "ByteDance-Seed/...

[View in documentation](modular_seed_oss.py_docs.md)

### `head_dim`

Occurrences: 8

Context: ...g         self.layer_idx = layer_idx         self.head_dim = config.head_dim         self.num_key_value_head...

[View in documentation](modular_seed_oss.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...fig.mlp_bias)         self.act_fn = ACT2FN[config.hidden_act]         self.residual_dropout = config.residual_...

[View in documentation](modular_seed_oss.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modular_seed_oss.py_docs.md)

### `hidden_size`

Occurrences: 9

Context: ...nit__()         self.config = config         self.hidden_size = config.hidden_size         self.intermediate_si...

[View in documentation](modular_seed_oss.py_docs.md)

### `hidden_states`

Occurrences: 5

Context: ...l_dropout      def forward(         self,         hidden_states: torch.Tensor,         position_embeddings: tuple...

[View in documentation](modular_seed_oss.py_docs.md)

### `input_ids`

Occurrences: 2

Context: .....,             config.vocab_size]` or -100 (see `input_ids` docstring). Tokens with indices set to `-100` ar...

[View in documentation](modular_seed_oss.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...  ) -> tuple[torch.Tensor, torch.Tensor]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modular_seed_oss.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ...elf.hidden_size = config.hidden_size         self.intermediate_size = config.intermediate_size         self.gate_proj...

[View in documentation](modular_seed_oss.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...n_dropout = config.attention_dropout         self.is_causal = True          self.q_proj = nn.Linear(         ...

[View in documentation](modular_seed_oss.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.k_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modular_seed_oss.py_docs.md)

### `key_states`

Occurrences: 6

Context: ...tates).view(hidden_shape).transpose(1, 2)         key_states = self.k_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_seed_oss.py_docs.md)

### `layer_idx`

Occurrences: 4

Context: ...e):     def __init__(self, config: SeedOssConfig, layer_idx: int):         super().__init__()         self.co...

[View in documentation](modular_seed_oss.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_i...

[View in documentation](modular_seed_oss.py_docs.md)

### `mlp_bias`

Occurrences: 3

Context: ....hidden_size, self.intermediate_size, bias=config.mlp_bias)         self.up_proj = nn.Linear(self.hidden_siz...

[View in documentation](modular_seed_oss.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ...s import TransformersKwargs, logging from ..llama.modeling_llama import (     LlamaDecoderLayer,     LlamaForCausa...

[View in documentation](modular_seed_oss.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...t ACT2FN from ...cache_utils import Cache from ...modeling_outputs import CausalLMOutputWithPast from ...modeling_ut...

[View in documentation](modular_seed_oss.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ing_outputs import CausalLMOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing...

[View in documentation](modular_seed_oss.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...e_heads = config.num_key_value_heads         self.num_attention_heads = config.num_attention_heads         self.num_key...

[View in documentation](modular_seed_oss.py_docs.md)

### `num_key_value_groups`

Occurrences: 1

Context: ...n_heads = config.num_attention_heads         self.num_key_value_groups = self.num_attention_heads // self.num_key_value_...

[View in documentation](modular_seed_oss.py_docs.md)

### `num_key_value_heads`

Occurrences: 5

Context: ...     self.head_dim = config.head_dim         self.num_key_value_heads = config.num_key_value_heads         self.num_att...

[View in documentation](modular_seed_oss.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.o_proj = nn.Linear(             self.num_attention_heads...

[View in documentation](modular_seed_oss.py_docs.md)

### `past_key_values`

Occurrences: 3

Context: ...  attention_mask: Optional[torch.Tensor],         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modular_seed_oss.py_docs.md)

### `position_embeddings`

Occurrences: 2

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modular_seed_oss.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_seed_oss.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...opout         self.is_causal = True          self.q_proj = nn.Linear(             config.hidden_size, self...

[View in documentation](modular_seed_oss.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_seed_oss.py_docs.md)

### `residual_dropout`

Occurrences: 6

Context: ...f.act_fn = ACT2FN[config.hidden_act]         self.residual_dropout = config.residual_dropout      def forward(self, ...

[View in documentation](modular_seed_oss.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...lk to me?"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modular_seed_oss.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modular_seed_oss.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modular_seed_oss.py_docs.md)

### `super_kwargs`

Occurrences: 2

Context: ...usalLM):     def forward(         self,         **super_kwargs: Unpack[TransformersKwargs],     ) -> CausalLMOut...

[View in documentation](modular_seed_oss.py_docs.md)

### `torch`

Occurrences: 10

Context: ...port Callable from typing import Optional  import torch import torch.nn as nn  from ...activations import...

[View in documentation](modular_seed_oss.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ... from typing import Optional  import torch import torch.nn as nn  from ...activations import ACT2FN from ......

[View in documentation](modular_seed_oss.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...     Example:          ```python         >>> from transformers import AutoTokenizer, SeedOssForCausalLM         ...

[View in documentation](modular_seed_oss.py_docs.md)

### `typing`

Occurrences: 1

Context: ...el."""  from collections.abc import Callable from typing import Optional  import torch import torch.nn as ...

[View in documentation](modular_seed_oss.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ...rmediate_size, bias=config.mlp_bias)         self.up_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modular_seed_oss.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.v_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modular_seed_oss.py_docs.md)

### `value_states`

Occurrences: 4

Context: ...tates).view(hidden_shape).transpose(1, 2)         value_states = self.v_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_seed_oss.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ... should either be in `[0, ...,             config.vocab_size]` or -100 (see `input_ids` docstring). Tokens wit...

[View in documentation](modular_seed_oss.py_docs.md)

