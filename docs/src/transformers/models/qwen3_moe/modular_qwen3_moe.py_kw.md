# Keywords: modular_qwen3_moe.py

**File**: `src/transformers/models/qwen3_moe/modular_qwen3_moe.py`
**Keywords extracted**: 97

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, Qwen3MoeForCausalLM          >>> model = Qwen3Mo...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `Cache`

Occurrences: 2

Context: ... from torch import nn  from ...cache_utils import Cache from ...modeling_outputs import MoeCausalLMOutput...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `FloatTensor`

Occurrences: 1

Context: ...he] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         labels: Optional[torch.LongTenso...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...pyright 2025 The Qwen team, Alibaba Group and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `LlamaForQuestionAnswering`

Occurrences: 2

Context: ...Recorder from ..llama.modeling_llama import (     LlamaForQuestionAnswering,     LlamaForSequenceClassification,     LlamaFor...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `LlamaForSequenceClassification`

Occurrences: 2

Context: ...llama import (     LlamaForQuestionAnswering,     LlamaForSequenceClassification,     LlamaForTokenClassification,     LlamaRMSNor...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `LlamaForTokenClassification`

Occurrences: 2

Context: ...nswering,     LlamaForSequenceClassification,     LlamaForTokenClassification,     LlamaRMSNorm, ) from ..mixtral.modeling_mixt...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `LongTensor`

Occurrences: 5

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.T...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `MixtralModel`

Occurrences: 2

Context: ...ling_mixtral import (     MixtralForCausalLM,     MixtralModel,     MixtralPreTrainedModel,     load_balancing_l...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `MixtralPreTrainedModel`

Occurrences: 2

Context: ...t (     MixtralForCausalLM,     MixtralModel,     MixtralPreTrainedModel,     load_balancing_loss_func, ) from ..qwen2_moe...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `MoeCausalLMOutputWithPast`

Occurrences: 3

Context: ...tils import Cache from ...modeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputWithPast from ...processing_utils ...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `MoeModelOutputWithPast`

Occurrences: 2

Context: ...odeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputWithPast from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `Optional`

Occurrences: 10

Context: ...e. """PyTorch Qwen3 model."""  from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modular_qwen3_moe.py_docs.md)

### `OutputRecorder`

Occurrences: 2

Context: ...rmersKwargs, logging from ...utils.generic import OutputRecorder from ..llama.modeling_llama import (     LlamaFor...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Qwen3 model."""  from typing import Optional, Uni...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `Qwen2MoeDecoderLayer`

Occurrences: 2

Context: ...unc, ) from ..qwen2_moe.modeling_qwen2_moe import Qwen2MoeDecoderLayer, Qwen2MoeExperts, Qwen2MoeMLP, Qwen2MoeTopKRouter...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `Qwen3Attention`

Occurrences: 2

Context: ...2MoeTopKRouter from ..qwen3.modeling_qwen3 import Qwen3Attention from .configuration_qwen3_moe import Qwen3MoeConf...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `Qwen3MoeAttention`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class Qwen3MoeAttention(Qwen3Attention):  # This is the main diff with qw...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `Qwen3MoeConfig`

Occurrences: 3

Context: ...en3Attention from .configuration_qwen3_moe import Qwen3MoeConfig   logger = logging.get_logger(__name__)   class Q...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `Qwen3MoeDecoderLayer`

Occurrences: 2

Context: ...s Qwen3MoeRMSNorm(LlamaRMSNorm):     pass   class Qwen3MoeDecoderLayer(Qwen2MoeDecoderLayer):     pass   class Qwen3MoeP...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `Qwen3MoeExperts`

Occurrences: 2

Context: ... class Qwen3MoeMLP(Qwen2MoeMLP):     pass   class Qwen3MoeExperts(Qwen2MoeExperts):     pass   class Qwen3MoeTopKRo...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `Qwen3MoeForCausalLM`

Occurrences: 4

Context: ...ass Qwen3MoeModel(MixtralModel):     pass   class Qwen3MoeForCausalLM(MixtralForCausalLM):     def __init__(self, confi...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `Qwen3MoeForQuestionAnswering`

Occurrences: 2

Context: ...on(LlamaForTokenClassification):     pass   class Qwen3MoeForQuestionAnswering(LlamaForQuestionAnswering):     pass   __all__ = ...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `Qwen3MoeForSequenceClassification`

Occurrences: 2

Context: ...r_logits=outputs.router_logits,         )   class Qwen3MoeForSequenceClassification(LlamaForSequenceClassification):     pass   class...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `Qwen3MoeForTokenClassification`

Occurrences: 2

Context: ...LlamaForSequenceClassification):     pass   class Qwen3MoeForTokenClassification(LlamaForTokenClassification):     pass   class Qw...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `Qwen3MoeMLP`

Occurrences: 1

Context: ...= getattr(config, "sliding_window", None)   class Qwen3MoeMLP(Qwen2MoeMLP):     pass   class Qwen3MoeExperts(Qw...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `Qwen3MoeModel`

Occurrences: 3

Context: ...   "attentions": Qwen3MoeAttention,     }   class Qwen3MoeModel(MixtralModel):     pass   class Qwen3MoeForCausal...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `Qwen3MoePreTrainedModel`

Occurrences: 2

Context: ...oderLayer(Qwen2MoeDecoderLayer):     pass   class Qwen3MoePreTrainedModel(MixtralPreTrainedModel):     _can_record_outputs ...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `Qwen3MoeRMSNorm`

Occurrences: 1

Context: ...(batch_size, sequence_length, hidden_dim)   class Qwen3MoeRMSNorm(LlamaRMSNorm):     pass   class Qwen3MoeDecoderLa...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `Qwen3MoeSparseMoeBlock`

Occurrences: 1

Context: ...eTopKRouter(Qwen2MoeTopKRouter):     pass   class Qwen3MoeSparseMoeBlock(nn.Module):     def __init__(self, config: Qwen3M...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `Qwen3MoeTopKRouter`

Occurrences: 3

Context: ...wen3MoeExperts(Qwen2MoeExperts):     pass   class Qwen3MoeTopKRouter(Qwen2MoeTopKRouter):     pass   class Qwen3MoeSpa...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, logging from ...utils.generic import OutputRecor...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...delOutputWithPast from ...processing_utils import Unpack from ...utils import TransformersKwargs, logging ...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...:  # This is the main diff with qwen2Moe!     def __init__(self, config: Qwen3MoeConfig, layer_idx: int):   ...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `attention_mask`

Occurrences: 4

Context: ...t_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `aux_loss`

Occurrences: 5

Context: ...gits, labels, self.vocab_size, **kwargs)          aux_loss = None         if output_router_logits:          ...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...or) -> tuple[torch.Tensor, torch.Tensor]:         batch_size, sequence_length, hidden_dim = hidden_states.shap...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `cache_position`

Occurrences: 3

Context: ...put_router_logits: Optional[bool] = None,         cache_position: Optional[torch.LongTensor] = None,         logit...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...Union  import torch from torch import nn  from ...cache_utils import Cache from ...modeling_outputs import MoeC...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "Hey, are you conscious? Can yo...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...nsists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: MoeModelOutputWithPast = self.m...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...        )          # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outpu...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...r outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: MoeModelOutputWithPas...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `final_hidden_states`

Occurrences: 2

Context: ...rts = self.router(hidden_states_reshaped)         final_hidden_states = self.experts(hidden_states_reshaped, selected_e...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `forward`

Occurrences: 2

Context: ...self.router = Qwen3MoeTopKRouter(config)      def forward(self, hidden_states: torch.Tensor) -> tuple[torch...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...CausalLM          >>> model = Qwen3MoeForCausalLM.from_pretrained("Qwen/Qwen3-MoE-15B-A2B")         >>> tokenizer =...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...wen3_moe import Qwen3MoeConfig   logger = logging.get_logger(__name__)   class Qwen3MoeAttention(Qwen3Attentio...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `hidden_dim`

Occurrences: 3

Context: ...rch.Tensor]:         batch_size, sequence_length, hidden_dim = hidden_states.shape         hidden_states_resha...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `hidden_states`

Occurrences: 8

Context: ...Qwen3MoeTopKRouter(config)      def forward(self, hidden_states: torch.Tensor) -> tuple[torch.Tensor, torch.Tenso...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `hidden_states_reshaped`

Occurrences: 3

Context: ..._length, hidden_dim = hidden_states.shape         hidden_states_reshaped = hidden_states.view(-1, hidden_dim)         rout...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `input_ids`

Occurrences: 5

Context: ...m_experts      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `inputs_embeds`

Occurrences: 3

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         labe...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...wargs,         )          hidden_states = outputs.last_hidden_state         # Only compute necessary logits, and do n...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `layer_idx`

Occurrences: 2

Context: ...e!     def __init__(self, config: Qwen3MoeConfig, layer_idx: int):         super().__init__(config, layer_idx...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `layer_name`

Occurrences: 1

Context: ...outer_logits": OutputRecorder(Qwen3MoeTopKRouter, layer_name="mlp.router", index=0),         "hidden_states": ...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `layer_state`

Occurrences: 1

Context: ...     # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: MoeModelO...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `layer_type`

Occurrences: 1

Context: ...er().__init__(config, layer_idx)         del self.layer_type         self.sliding_window = getattr(config, "sl...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...p, int) else logits_to_keep         logits = self.lm_head(hidden_states[:, slice_indices, :])          loss...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `load_balancing_loss_func`

Occurrences: 2

Context: ...    MixtralModel,     MixtralPreTrainedModel,     load_balancing_loss_func, ) from ..qwen2_moe.modeling_qwen2_moe import Qwe...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits, labels, self.vocab_size, **kwargs)       ...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_i...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ....utils.generic import OutputRecorder from ..llama.modeling_llama import (     LlamaForQuestionAnswering,     Llama...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `modeling_mixtral`

Occurrences: 1

Context: ...lassification,     LlamaRMSNorm, ) from ..mixtral.modeling_mixtral import (     MixtralForCausalLM,     MixtralModel...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...port nn  from ...cache_utils import Cache from ...modeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputW...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `num_experts`

Occurrences: 3

Context: ...  self.model = Qwen3MoeModel(config)         self.num_experts = config.num_experts      def forward(         se...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `num_experts_per_tok`

Occurrences: 1

Context: ...           self.num_experts,                 self.num_experts_per_tok,                 attention_mask,             )   ...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `output_router_logits`

Occurrences: 8

Context: ...        use_cache: Optional[bool] = None,         output_router_logits: Optional[bool] = None,         cache_position: O...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `past_key_values`

Occurrences: 5

Context: ...n_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache] = None,         inputs_embeds: O...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `position_ids`

Occurrences: 3

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...lLMOutputWithPast, MoeModelOutputWithPast from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...lk to me?"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `router_aux_loss_coef`

Occurrences: 1

Context: ... labels is not None:                 loss += self.router_aux_loss_coef * aux_loss.to(loss.device)  # make sure to reside...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `router_logits`

Occurrences: 4

Context: ...ainedModel):     _can_record_outputs = {         "router_logits": OutputRecorder(Qwen3MoeTopKRouter, layer_name="...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `routing_weights`

Occurrences: 2

Context: ...aped = hidden_states.view(-1, hidden_dim)         routing_weights, selected_experts = self.router(hidden_states_res...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `selected_experts`

Occurrences: 2

Context: ...tes.view(-1, hidden_dim)         routing_weights, selected_experts = self.router(hidden_states_reshaped)         fin...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `sequence_length`

Occurrences: 3

Context: ...[torch.Tensor, torch.Tensor]:         batch_size, sequence_length, hidden_dim = hidden_states.shape         hidden_...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `sliding_window`

Occurrences: 2

Context: ...yer_idx)         del self.layer_type         self.sliding_window = getattr(config, "sliding_window", None)   class...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `torch`

Occurrences: 13

Context: ...l."""  from typing import Optional, Union  import torch from torch import nn  from ...cache_utils import ...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...     Example:          ```python         >>> from transformers import AutoTokenizer, Qwen3MoeForCausalLM        ...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `typing`

Occurrences: 1

Context: ...der the License. """PyTorch Qwen3 model."""  from typing import Optional, Union  import torch from torch i...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `use_cache`

Occurrences: 3

Context: ...abels: Optional[torch.LongTensor] = None,         use_cache: Optional[bool] = None,         output_router_log...

[View in documentation](modular_qwen3_moe.py_docs.md)

### `vocab_size`

Occurrences: 3

Context: ... should either be in `[0, ...,             config.vocab_size]` or -100 (see `input_ids` docstring). Tokens wit...

[View in documentation](modular_qwen3_moe.py_docs.md)

