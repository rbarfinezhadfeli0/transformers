# Keywords: modular_dots1.py

**File**: `src/transformers/models/dots1/modular_dots1.py`
**Keywords extracted**: 64

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, Dots1ForCausalLM          >>> model = Dots1ForCa...

[View in documentation](modular_dots1.py_docs.md)

### `CausalLMOutputWithPast`

Occurrences: 2

Context: ...se. import torch  from ...modeling_outputs import CausalLMOutputWithPast from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_dots1.py_docs.md)

### `Dots1Attention`

Occurrences: 1

Context: ...Embedding(Qwen3RotaryEmbedding):     pass   class Dots1Attention(Qwen3Attention):     pass   class Dots1MLP(Deepse...

[View in documentation](modular_dots1.py_docs.md)

### `Dots1Config`

Occurrences: 2

Context: ...formersKwargs, ) from .configuration_dots1 import Dots1Config   logger = logging.get_logger(__name__)   class D...

[View in documentation](modular_dots1.py_docs.md)

### `Dots1DecoderLayer`

Occurrences: 1

Context: ...        return topk_indices, topk_weights   class Dots1DecoderLayer(DeepseekV3DecoderLayer):     def __init__(self, c...

[View in documentation](modular_dots1.py_docs.md)

### `Dots1ForCausalLM`

Occurrences: 4

Context: ...   class Dots1Model(Qwen3Model):     pass   class Dots1ForCausalLM(Qwen3ForCausalLM):     def forward(         self,...

[View in documentation](modular_dots1.py_docs.md)

### `Dots1MLP`

Occurrences: 1

Context: ... Dots1Attention(Qwen3Attention):     pass   class Dots1MLP(DeepseekV3MLP):     pass   class Dots1TopkRouter(...

[View in documentation](modular_dots1.py_docs.md)

### `Dots1MoE`

Occurrences: 1

Context: ...opkRouter(DeepseekV3TopkRouter):     pass   class Dots1MoE(DeepseekV3MoE):     def route_tokens_to_experts(s...

[View in documentation](modular_dots1.py_docs.md)

### `Dots1Model`

Occurrences: 2

Context: ...odel(DeepseekV3PreTrainedModel):     pass   class Dots1Model(Qwen3Model):     pass   class Dots1ForCausalLM(Qw...

[View in documentation](modular_dots1.py_docs.md)

### `Dots1PreTrainedModel`

Occurrences: 2

Context: ...tion_type = config.layer_types[layer_idx]   class Dots1PreTrainedModel(DeepseekV3PreTrainedModel):     pass   class Dots...

[View in documentation](modular_dots1.py_docs.md)

### `Dots1RMSNorm`

Occurrences: 1

Context: ...g   logger = logging.get_logger(__name__)   class Dots1RMSNorm(Qwen3RMSNorm):     pass   class Dots1RotaryEmbedd...

[View in documentation](modular_dots1.py_docs.md)

### `Dots1RotaryEmbedding`

Occurrences: 1

Context: ...lass Dots1RMSNorm(Qwen3RMSNorm):     pass   class Dots1RotaryEmbedding(Qwen3RotaryEmbedding):     pass   class Dots1Atte...

[View in documentation](modular_dots1.py_docs.md)

### `Dots1TopkRouter`

Occurrences: 1

Context: ...  class Dots1MLP(DeepseekV3MLP):     pass   class Dots1TopkRouter(DeepseekV3TopkRouter):     pass   class Dots1MoE(...

[View in documentation](modular_dots1.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...8 # Copyright 2025 The rednote-hilab team and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modular_dots1.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ...tputWithPast:         r"""         labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optio...

[View in documentation](modular_dots1.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...,     Qwen3RMSNorm,     Qwen3RotaryEmbedding,     TransformersKwargs, ) from .configuration_dots1 import Dots1Config  ...

[View in documentation](modular_dots1.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...lLMOutputWithPast from ...processing_utils import Unpack from ...utils import logging from ..deepseek_v3.m...

[View in documentation](modular_dots1.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ots1DecoderLayer(DeepseekV3DecoderLayer):     def __init__(self, config: Dots1Config, layer_idx: int):      ...

[View in documentation](modular_dots1.py_docs.md)

### `attention_type`

Occurrences: 1

Context: ... super().__init__(config, layer_idx)         self.attention_type = config.layer_types[layer_idx]   class Dots1PreT...

[View in documentation](modular_dots1.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modular_dots1.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ..."""         labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labe...

[View in documentation](modular_dots1.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "Hey, are you conscious? Can yo...

[View in documentation](modular_dots1.py_docs.md)

### `e_score_correction_bias`

Occurrences: 1

Context: ...        router_logits = router_logits + self.gate.e_score_correction_bias         group_scores = (             router_logit...

[View in documentation](modular_dots1.py_docs.md)

### `forward`

Occurrences: 2

Context: ...class Dots1ForCausalLM(Qwen3ForCausalLM):     def forward(         self,         **super_kwargs: Unpack[Tra...

[View in documentation](modular_dots1.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...ForCausalLM          >>> model = Dots1ForCausalLM.from_pretrained("rednote-hilab/dots1.llm1.inst")         >>> toke...

[View in documentation](modular_dots1.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modular_dots1.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ation_dots1 import Dots1Config   logger = logging.get_logger(__name__)   class Dots1RMSNorm(Qwen3RMSNorm):    ...

[View in documentation](modular_dots1.py_docs.md)

### `group_idx`

Occurrences: 2

Context: ....topk(2, dim=-1)[0].sum(dim=-1)         )         group_idx = torch.topk(group_scores, k=self.topk_group, dim...

[View in documentation](modular_dots1.py_docs.md)

### `group_mask`

Occurrences: 3

Context: ...self.topk_group, dim=-1, sorted=False)[1]         group_mask = torch.zeros_like(group_scores)         group_ma...

[View in documentation](modular_dots1.py_docs.md)

### `group_scores`

Occurrences: 3

Context: ...ogits + self.gate.e_score_correction_bias         group_scores = (             router_logits.view(-1, self.n_gro...

[View in documentation](modular_dots1.py_docs.md)

### `input_ids`

Occurrences: 2

Context: .....,             config.vocab_size]` or -100 (see `input_ids` docstring). Tokens with indices set to `-100` ar...

[View in documentation](modular_dots1.py_docs.md)

### `layer_idx`

Occurrences: 3

Context: ...yer):     def __init__(self, config: Dots1Config, layer_idx: int):         super().__init__(config, layer_idx...

[View in documentation](modular_dots1.py_docs.md)

### `layer_types`

Occurrences: 1

Context: ..., layer_idx)         self.attention_type = config.layer_types[layer_idx]   class Dots1PreTrainedModel(DeepseekV...

[View in documentation](modular_dots1.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import logging from ..deepseek_v3.modeling_deepseek_v3 import ( ...

[View in documentation](modular_dots1.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...      )         scores_for_choice = router_logits.masked_fill(~score_mask.bool(), 0.0)         topk_indices = t...

[View in documentation](modular_dots1.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_i...

[View in documentation](modular_dots1.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...itations under the License. import torch  from ...modeling_outputs import CausalLMOutputWithPast from ...processing_...

[View in documentation](modular_dots1.py_docs.md)

### `n_group`

Occurrences: 4

Context: ...cores = (             router_logits.view(-1, self.n_group, self.n_routed_experts // self.n_group).topk(2, d...

[View in documentation](modular_dots1.py_docs.md)

### `n_routed_experts`

Occurrences: 3

Context: ...        router_logits.view(-1, self.n_group, self.n_routed_experts // self.n_group).topk(2, dim=-1)[0].sum(dim=-1)  ...

[View in documentation](modular_dots1.py_docs.md)

### `norm_topk_prob`

Occurrences: 1

Context: ...er_logits.gather(1, topk_indices)         if self.norm_topk_prob:             denominator = topk_weights.sum(dim=-...

[View in documentation](modular_dots1.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ing_outputs import CausalLMOutputWithPast from ...processing_utils import Unpack from ...utils import logging from ....

[View in documentation](modular_dots1.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...lk to me?"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modular_dots1.py_docs.md)

### `route_tokens_to_experts`

Occurrences: 1

Context: ...    pass   class Dots1MoE(DeepseekV3MoE):     def route_tokens_to_experts(self, router_logits):         router_logits = rou...

[View in documentation](modular_dots1.py_docs.md)

### `routed_scaling_factor`

Occurrences: 1

Context: ...inator         topk_weights = topk_weights * self.routed_scaling_factor         return topk_indices, topk_weights   class...

[View in documentation](modular_dots1.py_docs.md)

### `router_logits`

Occurrences: 8

Context: ...seekV3MoE):     def route_tokens_to_experts(self, router_logits):         router_logits = router_logits.sigmoid()...

[View in documentation](modular_dots1.py_docs.md)

### `score_mask`

Occurrences: 2

Context: ...     group_mask.scatter_(1, group_idx, 1)         score_mask = (             group_mask.unsqueeze(-1)         ...

[View in documentation](modular_dots1.py_docs.md)

### `scores_for_choice`

Occurrences: 2

Context: ...hape(-1, self.n_routed_experts)         )         scores_for_choice = router_logits.masked_fill(~score_mask.bool(), 0...

[View in documentation](modular_dots1.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modular_dots1.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modular_dots1.py_docs.md)

### `super_kwargs`

Occurrences: 2

Context: ...usalLM):     def forward(         self,         **super_kwargs: Unpack[TransformersKwargs],     ) -> CausalLMOut...

[View in documentation](modular_dots1.py_docs.md)

### `top_k`

Occurrences: 1

Context: ...pk_indices = torch.topk(scores_for_choice, k=self.top_k, dim=-1, sorted=False)[1]         topk_weights = ...

[View in documentation](modular_dots1.py_docs.md)

### `topk_group`

Occurrences: 1

Context: ...      group_idx = torch.topk(group_scores, k=self.topk_group, dim=-1, sorted=False)[1]         group_mask = to...

[View in documentation](modular_dots1.py_docs.md)

### `topk_indices`

Occurrences: 3

Context: ...gits.masked_fill(~score_mask.bool(), 0.0)         topk_indices = torch.topk(scores_for_choice, k=self.top_k, dim...

[View in documentation](modular_dots1.py_docs.md)

### `topk_weights`

Occurrences: 6

Context: ...e, k=self.top_k, dim=-1, sorted=False)[1]         topk_weights = router_logits.gather(1, topk_indices)         i...

[View in documentation](modular_dots1.py_docs.md)

### `torch`

Occurrences: 5

Context: ...sions and # limitations under the License. import torch  from ...modeling_outputs import CausalLMOutputWi...

[View in documentation](modular_dots1.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...     Example:          ```python         >>> from transformers import AutoTokenizer, Dots1ForCausalLM          >...

[View in documentation](modular_dots1.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ... should either be in `[0, ...,             config.vocab_size]` or -100 (see `input_ids` docstring). Tokens wit...

[View in documentation](modular_dots1.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...m=-1, sorted=False)[1]         group_mask = torch.zeros_like(group_scores)         group_mask.scatter_(1, grou...

[View in documentation](modular_dots1.py_docs.md)

