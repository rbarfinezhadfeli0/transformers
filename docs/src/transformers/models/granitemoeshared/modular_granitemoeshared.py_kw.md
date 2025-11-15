# Keywords: modular_granitemoeshared.py

**File**: `src/transformers/models/granitemoeshared/modular_granitemoeshared.py`
**Keywords extracted**: 69

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ... from torch import nn  from ...activations import ACT2FN from ...cache_utils import Cache from ...processi...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `Cache`

Occurrences: 2

Context: ...ivations import ACT2FN from ...cache_utils import Cache from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `FloatTensor`

Occurrences: 3

Context: ...raniteFlashAttentionKwargs],     ) -> tuple[torch.FloatTensor, Optional[tuple[torch.FloatTensor, torch.FloatTen...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `GraniteFlashAttentionKwargs`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class GraniteFlashAttentionKwargs(TypedDict, total=False):     """     Keyword argu...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `GraniteMoeDecoderLayer`

Occurrences: 2

Context: ...rom ..granitemoe.modeling_granitemoe import (     GraniteMoeDecoderLayer,     GraniteMoeForCausalLM,     GraniteMoeModel, ...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `GraniteMoeModel`

Occurrences: 2

Context: ...teMoeDecoderLayer,     GraniteMoeForCausalLM,     GraniteMoeModel,     GraniteMoePreTrainedModel, ) from .configura...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `GraniteMoePreTrainedModel`

Occurrences: 2

Context: ...  GraniteMoeForCausalLM,     GraniteMoeModel,     GraniteMoePreTrainedModel, ) from .configuration_granitemoeshared import Gr...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `GraniteMoeSharedConfig`

Occurrences: 6

Context: ...el, ) from .configuration_granitemoeshared import GraniteMoeSharedConfig   logger = logging.get_logger(__name__)   class G...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `GraniteMoeSharedDecoderLayer`

Occurrences: 3

Context: ...dden_states)         return hidden_states   class GraniteMoeSharedDecoderLayer(GraniteMoeDecoderLayer):     def __init__(self, c...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `GraniteMoeSharedForCausalLM`

Occurrences: 2

Context: ...ange(config.num_hidden_layers)]         )   class GraniteMoeSharedForCausalLM(GraniteMoeForCausalLM):     _tied_weights_keys = ...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `GraniteMoeSharedMLP`

Occurrences: 2

Context: ...ength_k: int     seq_idx: torch.IntTensor   class GraniteMoeSharedMLP(nn.Module):     """     MLP layer for shared expe...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `GraniteMoeSharedModel`

Occurrences: 3

Context: ...odules = ["GraniteMoeSharedDecoderLayer"]   class GraniteMoeSharedModel(GraniteMoeModel):     def __init__(self, config: ...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `GraniteMoeSharedPreTrainedModel`

Occurrences: 2

Context: ...l_multiplier         return hidden_states   class GraniteMoeSharedPreTrainedModel(GraniteMoePreTrainedModel):     config: GraniteMo...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 IBM and the HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `IntTensor`

Occurrences: 2

Context: ...nce length for key state.         seq_idx (`torch.IntTensor):             Index of each packed sequence.     ...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `LongTensor`

Occurrences: 6

Context: ...s.      Attributes:         cu_seq_lens_q (`torch.LongTensor`)             Gets cumulative sequence length for...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...super().__init__(config)         self.layers = nn.ModuleList(             [GraniteMoeSharedDecoderLayer(config...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `Optional`

Occurrences: 9

Context: ...limitations under the License. from typing import Optional, TypedDict  import torch from torch import nn  fr...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `TypedDict`

Occurrences: 2

Context: ...s under the License. from typing import Optional, TypedDict  import torch from torch import nn  from ...activ...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...tils import Cache from ...processing_utils import Unpack from ...utils import logging from ..granitemoe.mo...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `__init__`

Occurrences: 8

Context: ...ject with model hyperparameters.     """      def __init__(self, config: GraniteMoeSharedConfig):         su...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `block_sparse_moe`

Occurrences: 1

Context: ...m(hidden_states)         moe_hidden_states = self.block_sparse_moe(hidden_states)          if self.shared_mlp is Non...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `cache_position`

Occurrences: 3

Context: ...       use_cache: Optional[bool] = False,         cache_position: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...ort nn  from ...activations import ACT2FN from ...cache_utils import Cache from ...processing_utils import Unpa...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `chunked_hidden_states`

Occurrences: 3

Context: ...states = self.input_linear(hidden_states)         chunked_hidden_states = hidden_states.chunk(2, dim=-1)         hidden_s...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `configuration_granitemoeshared`

Occurrences: 1

Context: ...eMoeModel,     GraniteMoePreTrainedModel, ) from .configuration_granitemoeshared import GraniteMoeSharedConfig   logger = logging....

[View in documentation](modular_granitemoeshared.py_docs.md)

### `cu_seq_lens_k`

Occurrences: 2

Context: ...mulative sequence length for query state.         cu_seq_lens_k (`torch.LongTensor`)             Gets cumulative ...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `cu_seq_lens_q`

Occurrences: 2

Context: ...h.compile` graph breaks.      Attributes:         cu_seq_lens_q (`torch.LongTensor`)             Gets cumulative ...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...   _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}      def __init__(self, config: GraniteM...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `forward`

Occurrences: 2

Context: ...idden_size, self.input_size, bias=False)      def forward(self, hidden_states: torch.Tensor) -> torch.Tenso...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ... import GraniteMoeSharedConfig   logger = logging.get_logger(__name__)   class GraniteFlashAttentionKwargs(Typ...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...iate_size         self.activation = ACT2FN[config.hidden_act]         self.input_linear = nn.Linear(self.input...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...er().__init__()          self.input_size = config.hidden_size         self.hidden_size = config.shared_intermed...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `hidden_states`

Occurrences: 27

Context: ...lf.input_size, bias=False)      def forward(self, hidden_states: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ...dual = hidden_states         hidden_states = self.input_layernorm(hidden_states)          # Self Attention         ...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `input_linear`

Occurrences: 2

Context: ...tivation = ACT2FN[config.hidden_act]         self.input_linear = nn.Linear(self.input_size, self.hidden_size * 2...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `input_size`

Occurrences: 3

Context: ...Config):         super().__init__()          self.input_size = config.hidden_size         self.hidden_size = c...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `layer_idx`

Occurrences: 4

Context: ...ef __init__(self, config: GraniteMoeSharedConfig, layer_idx: int):         super().__init__(config, layer_idx...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...raniteMoeForCausalLM):     _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}      def __...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import logging from ..granitemoe.modeling_granitemoe import (   ...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `mamba_ssm`

Occurrences: 1

Context: ... for advanced Flash Attention, causal-conv1d, and mamba_ssm kernel usage.     Use cases include padding-free ...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `max_length_k`

Occurrences: 2

Context: ... Maximum sequence length for query state.         max_length_k (`int`):             Maximum sequence length for ...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `max_length_q`

Occurrences: 2

Context: ...cumulative sequence length for key state.         max_length_q (`int`):             Maximum sequence length for ...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `modeling_granitemoe`

Occurrences: 1

Context: ...ck from ...utils import logging from ..granitemoe.modeling_granitemoe import (     GraniteMoeDecoderLayer,     GraniteM...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `moe_hidden_states`

Occurrences: 3

Context: ...f.post_attention_layernorm(hidden_states)         moe_hidden_states = self.block_sparse_moe(hidden_states)          i...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )   class GraniteMoeSharedForCausalLM(G...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `output_attentions`

Occurrences: 3

Context: ... past_key_values: Optional[Cache] = None,         output_attentions: Optional[bool] = False,         use_cache: Optio...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `output_linear`

Occurrences: 2

Context: ...e, self.hidden_size * 2, bias=False)         self.output_linear = nn.Linear(self.hidden_size, self.input_size, bi...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `past_key_values`

Occurrences: 3

Context: ...n_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache] = None,         output_attention...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `position_embeddings`

Occurrences: 3

Context: ...ition: Optional[torch.LongTensor] = None,         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `position_ids`

Occurrences: 3

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `post_attention_layernorm`

Occurrences: 1

Context: ...dual = hidden_states         hidden_states = self.post_attention_layernorm(hidden_states)         moe_hidden_states = self.b...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...e weights and apply final processing         self.post_init()   __all__ = ["GraniteMoeSharedForCausalLM", "Gr...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...t ACT2FN from ...cache_utils import Cache from ...processing_utils import Unpack from ...utils import logging from ....

[View in documentation](modular_granitemoeshared.py_docs.md)

### `residual_multiplier`

Occurrences: 2

Context: ...  hidden_states = residual + hidden_states * self.residual_multiplier          residual = hidden_states         hidden_...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `self_attn`

Occurrences: 1

Context: ... # Self Attention         hidden_states, _ = self.self_attn(             hidden_states=hidden_states,        ...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `seq_idx`

Occurrences: 2

Context: ...   Maximum sequence length for key state.         seq_idx (`torch.IntTensor):             Index of each pac...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `shared_intermediate_size`

Occurrences: 2

Context: ...fig.hidden_size         self.hidden_size = config.shared_intermediate_size         self.activation = ACT2FN[config.hidden_ac...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `shared_mlp`

Occurrences: 3

Context: ... super().__init__(config, layer_idx)         self.shared_mlp = None if config.shared_intermediate_size == 0 el...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `torch`

Occurrences: 20

Context: ...e. from typing import Optional, TypedDict  import torch from torch import nn  from ...activations import ...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import Optional, TypedDict  import torch from tor...

[View in documentation](modular_granitemoeshared.py_docs.md)

### `use_cache`

Occurrences: 3

Context: ...utput_attentions: Optional[bool] = False,         use_cache: Optional[bool] = False,         cache_position: ...

[View in documentation](modular_granitemoeshared.py_docs.md)

