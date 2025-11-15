# Keywords: modular_phimoe.py

**File**: `src/transformers/models/phimoe/modular_phimoe.py`
**Keywords extracted**: 119

---

## Keyword Index

### `Callable`

Occurrences: 2

Context: ...rch Phimoe model."""  from collections.abc import Callable  import torch from torch import nn  from ...model...

[View in documentation](modular_phimoe.py_docs.md)

### `GenericForSequenceClassification`

Occurrences: 2

Context: ...h import nn  from ...modeling_layers import (     GenericForSequenceClassification, ) from ...modeling_rope_utils import ROPE_INIT_F...

[View in documentation](modular_phimoe.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 Microsoft and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modular_phimoe.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ...  super().__init__(config)         self.norm = nn.LayerNorm(config.hidden_size, eps=config.rms_norm_eps, elem...

[View in documentation](modular_phimoe.py_docs.md)

### `LlamaAttention`

Occurrences: 2

Context: ...OutputRecorder from ..llama.modeling_llama import LlamaAttention from ..mixtral.modeling_mixtral import (     Mixt...

[View in documentation](modular_phimoe.py_docs.md)

### `MixtralDecoderLayer`

Occurrences: 2

Context: ...tion from ..mixtral.modeling_mixtral import (     MixtralDecoderLayer,     MixtralExperts,     MixtralForCausalLM,     ...

[View in documentation](modular_phimoe.py_docs.md)

### `MixtralExperts`

Occurrences: 2

Context: ...ing_mixtral import (     MixtralDecoderLayer,     MixtralExperts,     MixtralForCausalLM,     MixtralModel,     Mi...

[View in documentation](modular_phimoe.py_docs.md)

### `MixtralModel`

Occurrences: 2

Context: ...,     MixtralExperts,     MixtralForCausalLM,     MixtralModel,     MixtralPreTrainedModel,     MixtralRotaryEmb...

[View in documentation](modular_phimoe.py_docs.md)

### `MixtralPreTrainedModel`

Occurrences: 2

Context: ...ts,     MixtralForCausalLM,     MixtralModel,     MixtralPreTrainedModel,     MixtralRotaryEmbedding, ) from .configuratio...

[View in documentation](modular_phimoe.py_docs.md)

### `MixtralRotaryEmbedding`

Occurrences: 2

Context: ...    MixtralModel,     MixtralPreTrainedModel,     MixtralRotaryEmbedding, ) from .configuration_phimoe import PhimoeConfig...

[View in documentation](modular_phimoe.py_docs.md)

### `OutputRecorder`

Occurrences: 2

Context: ... ROPE_INIT_FUNCTIONS from ...utils.generic import OutputRecorder from ..llama.modeling_llama import LlamaAttention...

[View in documentation](modular_phimoe.py_docs.md)

### `PhimoeAttention`

Occurrences: 2

Context: ...  return cos.to(x.dtype), sin.to(x.dtype)   class PhimoeAttention(LlamaAttention):     pass   class PhimoeMultiplie...

[View in documentation](modular_phimoe.py_docs.md)

### `PhimoeConfig`

Occurrences: 4

Context: ...aryEmbedding, ) from .configuration_phimoe import PhimoeConfig   class PhimoeRotaryEmbedding(MixtralRotaryEmbedd...

[View in documentation](modular_phimoe.py_docs.md)

### `PhimoeDecoderLayer`

Occurrences: 2

Context: ...(batch_size, sequence_length, hidden_dim)   class PhimoeDecoderLayer(MixtralDecoderLayer):     pass   class PhimoePreT...

[View in documentation](modular_phimoe.py_docs.md)

### `PhimoeExperts`

Occurrences: 2

Context: ...ltiplier,         selected_experts,     )   class PhimoeExperts(MixtralExperts):     pass   class PhimoeTopKRoute...

[View in documentation](modular_phimoe.py_docs.md)

### `PhimoeForCausalLM`

Occurrences: 2

Context: ...ig.rms_norm_eps, elementwise_affine=True)   class PhimoeForCausalLM(MixtralForCausalLM):     def __init__(self, confi...

[View in documentation](modular_phimoe.py_docs.md)

### `PhimoeForSequenceClassification`

Occurrences: 2

Context: ...gs,         )         return model_inputs   class PhimoeForSequenceClassification(GenericForSequenceClassification, PhimoePreTraine...

[View in documentation](modular_phimoe.py_docs.md)

### `PhimoeModel`

Occurrences: 2

Context: ...     "attentions": PhimoeAttention,     }   class PhimoeModel(MixtralModel):     def __init__(self, config: Phi...

[View in documentation](modular_phimoe.py_docs.md)

### `PhimoeMultiplier`

Occurrences: 3

Context: ...PhimoeAttention(LlamaAttention):     pass   class PhimoeMultiplier(torch.autograd.Function):     @staticmethod     d...

[View in documentation](modular_phimoe.py_docs.md)

### `PhimoePreTrainedModel`

Occurrences: 3

Context: ...coderLayer(MixtralDecoderLayer):     pass   class PhimoePreTrainedModel(MixtralPreTrainedModel):     _can_record_outputs ...

[View in documentation](modular_phimoe.py_docs.md)

### `PhimoeRotaryEmbedding`

Occurrences: 1

Context: ....configuration_phimoe import PhimoeConfig   class PhimoeRotaryEmbedding(MixtralRotaryEmbedding):     def __init__(self, c...

[View in documentation](modular_phimoe.py_docs.md)

### `PhimoeSparseMoeBlock`

Occurrences: 1

Context: ... return routing_weights, selected_experts   class PhimoeSparseMoeBlock(nn.Module):     """     This implementation is   ...

[View in documentation](modular_phimoe.py_docs.md)

### `PhimoeTopKRouter`

Occurrences: 3

Context: ...s PhimoeExperts(MixtralExperts):     pass   class PhimoeTopKRouter(nn.Linear):     def __init__(self, config: Phimoe...

[View in documentation](modular_phimoe.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...missions and # limitations under the License.  """PyTorch Phimoe model."""  from collections.abc import Cal...

[View in documentation](modular_phimoe.py_docs.md)

### `ROPE_INIT_FUNCTIONS`

Occurrences: 2

Context: ...ssification, ) from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS from ...utils.generic import OutputRecorder from ...

[View in documentation](modular_phimoe.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...     if layer_type is not None:             raise ValueError(                 f"{self.__class__.__name__} does...

[View in documentation](modular_phimoe.py_docs.md)

### `__init__`

Occurrences: 10

Context: ...eRotaryEmbedding(MixtralRotaryEmbedding):     def __init__(self, config: PhimoeConfig, device=None):        ...

[View in documentation](modular_phimoe.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ... input_ids,         past_key_values=None,         attention_mask=None,         inputs_embeds=None,         cache_p...

[View in documentation](modular_phimoe.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ..._FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = self.rope_init_fn(self.config, device)         ...

[View in documentation](modular_phimoe.py_docs.md)

### `backward`

Occurrences: 2

Context: ...      ctx: Context object to save information for backward computation.             scores (torch.Tensor): I...

[View in documentation](modular_phimoe.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...en_states: torch.Tensor) -> torch.Tensor:         batch_size, sequence_length, hidden_dim = hidden_states.shap...

[View in documentation](modular_phimoe.py_docs.md)

### `cache_position`

Occurrences: 4

Context: ...on_mask=None,         inputs_embeds=None,         cache_position=None,         position_ids=None,         use_cach...

[View in documentation](modular_phimoe.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...r the License.  """PyTorch Phimoe model."""  from collections.abc import Callable  import torch from torch import n...

[View in documentation](modular_phimoe.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 1

Context: ...type"]         self.rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modular_phimoe.py_docs.md)

### `configuration_phimoe`

Occurrences: 1

Context: ...TrainedModel,     MixtralRotaryEmbedding, ) from .configuration_phimoe import PhimoeConfig   class PhimoeRotaryEmbedding...

[View in documentation](modular_phimoe.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modular_phimoe.py_docs.md)

### `elementwise_affine`

Occurrences: 1

Context: ...Norm(config.hidden_size, eps=config.rms_norm_eps, elementwise_affine=True)   class PhimoeForCausalLM(MixtralForCausalL...

[View in documentation](modular_phimoe.py_docs.md)

### `empty_like`

Occurrences: 4

Context: ...             masked_gates                 - torch.empty_like(masked_gates, memory_format=torch.legacy_contiguo...

[View in documentation](modular_phimoe.py_docs.md)

### `ffn_dim`

Occurrences: 1

Context: ...self.hidden_dim = config.hidden_size         self.ffn_dim = config.intermediate_size         self.num_exper...

[View in documentation](modular_phimoe.py_docs.md)

### `final_hidden_states`

Occurrences: 2

Context: ...cted_experts = self.router(hidden_states)         final_hidden_states = self.experts(hidden_states, selected_experts, r...

[View in documentation](modular_phimoe.py_docs.md)

### `forward`

Occurrences: 7

Context: ...       self.original_inv_freq = inv_freq      def forward(self, x, position_ids=None, layer_type=None):    ...

[View in documentation](modular_phimoe.py_docs.md)

### `grad_at_output`

Occurrences: 6

Context: ...aticmethod     def backward(         ctx,         grad_at_output: torch.Tensor,     ):         """         Backwar...

[View in documentation](modular_phimoe.py_docs.md)

### `grad_at_scores_expanded`

Occurrences: 3

Context: ..._at_output = grad_at_output * multiplier          grad_at_scores_expanded = masked_gates * grad_at_output.mul(-1)         g...

[View in documentation](modular_phimoe.py_docs.md)

### `hidden_dim`

Occurrences: 5

Context: ... config):         super().__init__()         self.hidden_dim = config.hidden_size         self.ffn_dim = confi...

[View in documentation](modular_phimoe.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...g: PhimoeConfig):         super().__init__(config.hidden_size, config.num_local_experts, bias=False)         se...

[View in documentation](modular_phimoe.py_docs.md)

### `hidden_states`

Occurrences: 14

Context: ... config.input_jitter_noise      def forward(self, hidden_states: torch.Tensor) -> tuple[torch.Tensor, torch.Tenso...

[View in documentation](modular_phimoe.py_docs.md)

### `input_ids`

Occurrences: 4

Context: ...pare_inputs_for_generation(         self,         input_ids,         past_key_values=None,         attention_...

[View in documentation](modular_phimoe.py_docs.md)

### `input_jitter_noise`

Occurrences: 10

Context: ...r_noise = config.router_jitter_noise         self.input_jitter_noise = config.input_jitter_noise      def forward(self...

[View in documentation](modular_phimoe.py_docs.md)

### `inputs_embeds`

Occurrences: 3

Context: ...values=None,         attention_mask=None,         inputs_embeds=None,         cache_position=None,         positi...

[View in documentation](modular_phimoe.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ... config.hidden_size         self.ffn_dim = config.intermediate_size         self.num_experts = config.num_local_exper...

[View in documentation](modular_phimoe.py_docs.md)

### `inv_freq`

Occurrences: 6

Context: ..._fn = ROPE_INIT_FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = self.rope_init_fn(self....

[View in documentation](modular_phimoe.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...ion_scaling if mscale is None else mscale         inv_freq_expanded = inv_freq[None, :, None].float().expand(position...

[View in documentation](modular_phimoe.py_docs.md)

### `jitter_eps`

Occurrences: 5

Context: ...        None,         )   def sparsemixer(scores, jitter_eps, training, top_k=2):     """     Sparse mixer fun...

[View in documentation](modular_phimoe.py_docs.md)

### `layer_name`

Occurrences: 1

Context: ..."router_logits": OutputRecorder(PhimoeTopKRouter, layer_name="mlp.router", index=0),         "hidden_states": ...

[View in documentation](modular_phimoe.py_docs.md)

### `layer_type`

Occurrences: 4

Context: ...freq      def forward(self, x, position_ids=None, layer_type=None):         if layer_type is not None:        ...

[View in documentation](modular_phimoe.py_docs.md)

### `legacy_contiguous_format`

Occurrences: 2

Context: ...orch.empty_like(masked_gates, memory_format=torch.legacy_contiguous_format).exponential_().log()             )             ....

[View in documentation](modular_phimoe.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...g):         super().__init__(config)         self.lm_head = nn.Linear(config.hidden_size, config.vocab_size...

[View in documentation](modular_phimoe.py_docs.md)

### `lm_head_bias`

Occurrences: 1

Context: ....hidden_size, config.vocab_size, bias=self.config.lm_head_bias)      # Copied from transformers.models.phi3.mode...

[View in documentation](modular_phimoe.py_docs.md)

### `logical_or`

Occurrences: 2

Context: ...im=-1, keepdim=True)         mask_for_one = torch.logical_or(             selected_experts == max_ind,        ...

[View in documentation](modular_phimoe.py_docs.md)

### `logits_to_keep`

Occurrences: 3

Context: ...osition_ids=None,         use_cache=True,         logits_to_keep=None,         **kwargs,     ):         # Overwrit...

[View in documentation](modular_phimoe.py_docs.md)

### `long_mscale`

Occurrences: 1

Context: ..._len:             mscale = (                 self.long_mscale                 if seq_len > self.config.rope_par...

[View in documentation](modular_phimoe.py_docs.md)

### `mask_for_one`

Occurrences: 7

Context: ...nsor,         masked_gates: torch.Tensor,         mask_for_one: torch.Tensor,     ):         """         Forward...

[View in documentation](modular_phimoe.py_docs.md)

### `mask_logits_threshold`

Occurrences: 10

Context: ...ad():         # Compute mask for sparsity         mask_logits_threshold, max_ind = scores.max(dim=-1, keepdim=True)      ...

[View in documentation](modular_phimoe.py_docs.md)

### `masked_fill`

Occurrences: 2

Context: ..._eps)      # Apply mask     masked_gates = scores.masked_fill(mask_logits_threshold, float("-inf"))     if trai...

[View in documentation](modular_phimoe.py_docs.md)

### `masked_gates`

Occurrences: 14

Context: ...,         selected_experts: torch.Tensor,         masked_gates: torch.Tensor,         mask_for_one: torch.Tensor...

[View in documentation](modular_phimoe.py_docs.md)

### `masked_scores`

Occurrences: 3

Context: ...= multiplier_o      # Masked out first expert     masked_scores = torch.scatter(         scores,         -1,     ...

[View in documentation](modular_phimoe.py_docs.md)

### `max_ind`

Occurrences: 8

Context: ... mask for sparsity         mask_logits_threshold, max_ind = scores.max(dim=-1, keepdim=True)         factor...

[View in documentation](modular_phimoe.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modular_phimoe.py_docs.md)

### `max_scores`

Occurrences: 4

Context: ...training:         # Compute midpoint mask         max_scores, max_ind = masked_gates.max(dim=-1, keepdim=True)...

[View in documentation](modular_phimoe.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...=None):         nn.Module.__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modular_phimoe.py_docs.md)

### `memory_format`

Occurrences: 2

Context: ...                 - torch.empty_like(masked_gates, memory_format=torch.legacy_contiguous_format).exponential_().lo...

[View in documentation](modular_phimoe.py_docs.md)

### `model_inputs`

Occurrences: 2

Context: ...:                 past_key_values = None          model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modular_phimoe.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...lable  import torch from torch import nn  from ...modeling_layers import (     GenericForSequenceClassification, ) ...

[View in documentation](modular_phimoe.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ....utils.generic import OutputRecorder from ..llama.modeling_llama import LlamaAttention from ..mixtral.modeling_mix...

[View in documentation](modular_phimoe.py_docs.md)

### `modeling_mixtral`

Occurrences: 1

Context: ...deling_llama import LlamaAttention from ..mixtral.modeling_mixtral import (     MixtralDecoderLayer,     MixtralExpe...

[View in documentation](modular_phimoe.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...(     GenericForSequenceClassification, ) from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS from ...utils.generic ...

[View in documentation](modular_phimoe.py_docs.md)

### `multiplier_o`

Occurrences: 3

Context: ...d_gates = torch.softmax(masked_gates, dim=-1)     multiplier_o = masked_gates.gather(dim=-1, index=selected_expe...

[View in documentation](modular_phimoe.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ... selected experts tensors.     """     with torch.no_grad():         # Compute mask for sparsity         ma...

[View in documentation](modular_phimoe.py_docs.md)

### `num_experts`

Occurrences: 1

Context: ...f.ffn_dim = config.intermediate_size         self.num_experts = config.num_local_experts         self.top_k = c...

[View in documentation](modular_phimoe.py_docs.md)

### `num_experts_per_tok`

Occurrences: 1

Context: ...fig.num_local_experts         self.top_k = config.num_experts_per_tok         self.router = PhimoeTopKRouter(config)   ...

[View in documentation](modular_phimoe.py_docs.md)

### `num_local_experts`

Occurrences: 2

Context: ...      super().__init__(config.hidden_size, config.num_local_experts, bias=False)         self.router_jitter_noise = c...

[View in documentation](modular_phimoe.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      def forward(self, x, position_ids...

[View in documentation](modular_phimoe.py_docs.md)

### `original_max_position_embeddings`

Occurrences: 4

Context: ...        if seq_len > self.config.rope_parameters["original_max_position_embeddings"]                 else self.short_mscale         ...

[View in documentation](modular_phimoe.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modular_phimoe.py_docs.md)

### `past_key_values`

Occurrences: 5

Context: ...eration(         self,         input_ids,         past_key_values=None,         attention_mask=None,         inputs...

[View in documentation](modular_phimoe.py_docs.md)

### `past_length`

Occurrences: 2

Context: ...ax_position_embeddings + 1         ):             past_length = cache_position[0]             if past_length <=...

[View in documentation](modular_phimoe.py_docs.md)

### `position_ids`

Occurrences: 7

Context: ...nal_inv_freq = inv_freq      def forward(self, x, position_ids=None, layer_type=None):         if layer_type is ...

[View in documentation](modular_phimoe.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modular_phimoe.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 3

Context: ...formers.models.phi3.modeling_phi3.Phi3ForCausalLM.prepare_inputs_for_generation     def prepare_inputs_for_generation(         se...

[View in documentation](modular_phimoe.py_docs.md)

### `rand_like`

Occurrences: 2

Context: ...   selected_experts == max_ind,             torch.rand_like(max_scores) > 0.75,  # Heun's third-order method ...

[View in documentation](modular_phimoe.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ...f.rope_init_fn(self.config, device)          self.register_buffer("inv_freq", inv_freq, persistent=False)         s...

[View in documentation](modular_phimoe.py_docs.md)

### `rms_norm_eps`

Occurrences: 1

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.rms_norm_eps, elementwise_affine=True)   class PhimoeForCausal...

[View in documentation](modular_phimoe.py_docs.md)

### `rope_init_fn`

Occurrences: 4

Context: ....config.rope_parameters["rope_type"]         self.rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modular_phimoe.py_docs.md)

### `rope_parameters`

Occurrences: 3

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         self.rope_init_fn: Callable ...

[View in documentation](modular_phimoe.py_docs.md)

### `rope_type`

Occurrences: 5

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modular_phimoe.py_docs.md)

### `router_jitter_noise`

Occurrences: 3

Context: ...onfig.num_local_experts, bias=False)         self.router_jitter_noise = config.router_jitter_noise         self.input_j...

[View in documentation](modular_phimoe.py_docs.md)

### `router_logits`

Occurrences: 4

Context: ...0 + self.input_jitter_noise             )         router_logits = super().forward(hidden_states)         routing_...

[View in documentation](modular_phimoe.py_docs.md)

### `routing_weights`

Occurrences: 6

Context: ...r_logits = super().forward(hidden_states)         routing_weights, selected_experts = sparsemixer(             rout...

[View in documentation](modular_phimoe.py_docs.md)

### `save_for_backward`

Occurrences: 1

Context: ...sult of the forward pass.         """         ctx.save_for_backward(multiplier, selected_experts, masked_gates)      ...

[View in documentation](modular_phimoe.py_docs.md)

### `saved_tensors`

Occurrences: 1

Context: ... multiplier, selected_experts, masked_gates = ctx.saved_tensors          grad_at_output = grad_at_output * multip...

[View in documentation](modular_phimoe.py_docs.md)

### `scatter_add_`

Occurrences: 1

Context: ...at_output.mul(-1)         grad_at_scores_expanded.scatter_add_(             dim=-1,             index=selected_e...

[View in documentation](modular_phimoe.py_docs.md)

### `selected_experts`

Occurrences: 19

Context: ...Tensor,         multiplier: torch.Tensor,         selected_experts: torch.Tensor,         masked_gates: torch.Tensor...

[View in documentation](modular_phimoe.py_docs.md)

### `seq_len`

Occurrences: 4

Context: ...e}`"             )          mscale = None         seq_len = torch.max(position_ids) + 1         if self.con...

[View in documentation](modular_phimoe.py_docs.md)

### `sequence_length`

Occurrences: 3

Context: ...orch.Tensor) -> torch.Tensor:         batch_size, sequence_length, hidden_dim = hidden_states.shape         if self...

[View in documentation](modular_phimoe.py_docs.md)

### `short_mscale`

Occurrences: 1

Context: ...x_position_embeddings"]                 else self.short_mscale             )         inv_freq, attention_scaling...

[View in documentation](modular_phimoe.py_docs.md)

### `sparsemixer`

Occurrences: 2

Context: ...          None,             None,         )   def sparsemixer(scores, jitter_eps, training, top_k=2):     """  ...

[View in documentation](modular_phimoe.py_docs.md)

### `top_k`

Occurrences: 3

Context: ...)   def sparsemixer(scores, jitter_eps, training, top_k=2):     """     Sparse mixer function to select t...

[View in documentation](modular_phimoe.py_docs.md)

### `torch`

Occurrences: 48

Context: ..."""  from collections.abc import Callable  import torch from torch import nn  from ...modeling_layers imp...

[View in documentation](modular_phimoe.py_docs.md)

### `transformers.models.phi3.modeling_phi3.Phi3ForCausalLM.prepare_inputs_for_generation`

Occurrences: 1

Context: ...bias=self.config.lm_head_bias)      # Copied from transformers.models.phi3.modeling_phi3.Phi3ForCausalLM.prepare_inputs_for_generation     def prepare_inputs_for_generation(         se...

[View in documentation](modular_phimoe.py_docs.md)

### `type_as`

Occurrences: 2

Context: ...e = torch.add(0.3333, mask_for_one, alpha=0.6667).type_as(masked_gates)          multiplier = PhimoeMultipl...

[View in documentation](modular_phimoe.py_docs.md)

### `use_cache`

Occurrences: 3

Context: ...position=None,         position_ids=None,         use_cache=True,         logits_to_keep=None,         **kwar...

[View in documentation](modular_phimoe.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...lf.lm_head = nn.Linear(config.hidden_size, config.vocab_size, bias=self.config.lm_head_bias)      # Copied fro...

[View in documentation](modular_phimoe.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...aining,         )         routing_weights = torch.zeros_like(router_logits).scatter_(1, selected_experts, rout...

[View in documentation](modular_phimoe.py_docs.md)

