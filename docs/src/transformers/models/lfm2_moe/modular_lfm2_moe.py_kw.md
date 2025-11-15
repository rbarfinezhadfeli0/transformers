# Keywords: modular_lfm2_moe.py

**File**: `src/transformers/models/lfm2_moe/modular_lfm2_moe.py`
**Keywords extracted**: 101

---

## Keyword Index

### `FloatTensor`

Occurrences: 1

Context: ...he] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `Lfm2MoeAttention`

Occurrences: 1

Context: ...dConvCache(Lfm2HybridConvCache):     pass   class Lfm2MoeAttention(Lfm2Attention):     pass   class Lfm2MoeShortConv...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `Lfm2MoeConfig`

Occurrences: 4

Context: ...en2MoeExperts from .configuration_lfm2_moe import Lfm2MoeConfig   if is_causal_conv1d_available():     from causa...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `Lfm2MoeDecoderLayer`

Occurrences: 1

Context: ...Lfm2MoeShortConv(Lfm2ShortConv):     pass   class Lfm2MoeDecoderLayer(Lfm2DecoderLayer):     def __init__(self, config:...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `Lfm2MoeExperts`

Occurrences: 2

Context: ...diate_size, self.hidden_size, bias=False)   class Lfm2MoeExperts(Qwen2MoeExperts):     pass   class Lfm2MoeSparseM...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `Lfm2MoeForCausalLM`

Occurrences: 2

Context: ...ast_key_values=past_key_values,         )   class Lfm2MoeForCausalLM(LlamaForCausalLM):     pass   __all__ = ["Lfm2Moe...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `Lfm2MoeHybridConvCache`

Occurrences: 3

Context: ...(batch_size, sequence_length, hidden_dim)   class Lfm2MoeHybridConvCache(Lfm2HybridConvCache):     pass   class Lfm2MoeAtt...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `Lfm2MoeMLP`

Occurrences: 2

Context: ...yEmbedding(Lfm2RotaryEmbedding):     pass   class Lfm2MoeMLP(Lfm2MLP):     def __init__(self, config: Lfm2MoeC...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `Lfm2MoeModel`

Occurrences: 2

Context: ...odel):     _can_compile_fullgraph = False   class Lfm2MoeModel(MixtralModel):     def __init__(self, config: Lfm...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `Lfm2MoePreTrainedModel`

Occurrences: 2

Context: ...e Lfm2MoeSparseMoeBlock(config)         )   class Lfm2MoePreTrainedModel(LlamaPreTrainedModel):     _can_compile_fullgraph...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `Lfm2MoeRMSNorm`

Occurrences: 2

Context: ...)   logger = logging.get_logger(__name__)   class Lfm2MoeRMSNorm(LlamaRMSNorm):     pass   class Lfm2MoeRotaryEmbe...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `Lfm2MoeRotaryEmbedding`

Occurrences: 2

Context: ...ss Lfm2MoeRMSNorm(LlamaRMSNorm):     pass   class Lfm2MoeRotaryEmbedding(Lfm2RotaryEmbedding):     pass   class Lfm2MoeMLP...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `Lfm2MoeShortConv`

Occurrences: 1

Context: ...Lfm2MoeAttention(Lfm2Attention):     pass   class Lfm2MoeShortConv(Lfm2ShortConv):     pass   class Lfm2MoeDecoderLa...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `Lfm2MoeSparseMoeBlock`

Occurrences: 2

Context: ...Lfm2MoeExperts(Qwen2MoeExperts):     pass   class Lfm2MoeSparseMoeBlock(nn.Module):     def __init__(self, config):      ...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `LlamaForCausalLM`

Occurrences: 2

Context: ...m2ShortConv, ) from ..llama.modeling_llama import LlamaForCausalLM, LlamaPreTrainedModel, LlamaRMSNorm from ..mixtra...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `LlamaPreTrainedModel`

Occurrences: 2

Context: ...m ..llama.modeling_llama import LlamaForCausalLM, LlamaPreTrainedModel, LlamaRMSNorm from ..mixtral.modeling_mixtral imp...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `LongTensor`

Occurrences: 3

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.T...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `MixtralModel`

Occurrences: 2

Context: ...amaRMSNorm from ..mixtral.modeling_mixtral import MixtralModel from ..qwen2_moe.modeling_qwen2_moe import Qwen2M...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `MoeModelOutputWithPast`

Occurrences: 3

Context: ...reate_causal_mask from ...modeling_outputs import MoeModelOutputWithPast from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `Optional`

Occurrences: 9

Context: ...limitations under the License. from typing import Optional  import torch from torch import nn  from ...maski...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `Qwen2MoeExperts`

Occurrences: 2

Context: ...lModel from ..qwen2_moe.modeling_qwen2_moe import Qwen2MoeExperts from .configuration_lfm2_moe import Lfm2MoeConfig...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, logging from ...utils.import_utils import is_cau...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...delOutputWithPast from ...processing_utils import Unpack from ...utils import TransformersKwargs, logging ...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `__init__`

Occurrences: 8

Context: ...g):     pass   class Lfm2MoeMLP(Lfm2MLP):     def __init__(self, config: Lfm2MoeConfig, intermediate_size: O...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `attention_mask`

Occurrences: 5

Context: ...t_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ...or) -> tuple[torch.Tensor, torch.Tensor]:         batch_size, sequence_length, hidden_dim = hidden_states.shap...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `cache_position`

Occurrences: 8

Context: ...        use_cache: Optional[bool] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `causal_conv1d`

Occurrences: 1

Context: ...onfig   if is_causal_conv1d_available():     from causal_conv1d import causal_conv1d_fn, causal_conv1d_update els...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `causal_conv1d_fn`

Occurrences: 3

Context: ...conv1d_available():     from causal_conv1d import causal_conv1d_fn, causal_conv1d_update else:     causal_conv1d_fn,...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...sition_ids = cache_position.unsqueeze(0)          causal_mask = create_causal_mask(             config=self.con...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...rom torch import nn  from ...masking_utils import create_causal_mask from ...modeling_outputs import MoeModelOutputWit...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `decoder_layer`

Occurrences: 3

Context: ...sition_ids)          # decoder layers         for decoder_layer in self.layers[: self.config.num_hidden_layers]: ...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ..._embeds is None:             inputs_embeds = self.embed_tokens(input_ids)          if use_cache and past_key_val...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `embedding_norm`

Occurrences: 2

Context: ...emb = Lfm2MoeRotaryEmbedding(config)         self.embedding_norm = Lfm2MoeRMSNorm(config.hidden_size, eps=config.n...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `expert_bias`

Occurrences: 2

Context: ...se_expert_bias:             self.register_buffer("expert_bias", torch.zeros(config.num_experts, dtype=torch.flo...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `feed_forward`

Occurrences: 1

Context: ... super().__init__(config, layer_idx)         self.feed_forward = (             Lfm2MoeMLP(config, intermediate_s...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `final_hidden_states`

Occurrences: 2

Context: ...lf.route_tokens_to_experts(router_logits)         final_hidden_states = self.experts(hidden_states_reshaped, selected_e...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `forward`

Occurrences: 2

Context: ...return selected_experts, routing_weights      def forward(self, hidden_states: torch.Tensor) -> tuple[torch...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...vailable = all(kernel_modules)   logger = logging.get_logger(__name__)   class Lfm2MoeRMSNorm(LlamaRMSNorm):  ...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `hidden_dim`

Occurrences: 3

Context: ...rch.Tensor]:         batch_size, sequence_length, hidden_dim = hidden_states.shape         hidden_states_resha...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...e):         nn.Module.__init__(self)         self.hidden_size = config.hidden_size         self.intermediate_si...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `hidden_states`

Occurrences: 10

Context: ...d_experts, routing_weights      def forward(self, hidden_states: torch.Tensor) -> tuple[torch.Tensor, torch.Tenso...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `hidden_states_reshaped`

Occurrences: 3

Context: ..._length, hidden_dim = hidden_states.shape         hidden_states_reshaped = hidden_states.view(-1, hidden_dim)         rout...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ... import TransformersKwargs, logging from ...utils.import_utils import is_causal_conv1d_available from ..lfm2.mod...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...mask(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `input_ids`

Occurrences: 4

Context: ...otary_emb      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `inputs_embeds`

Occurrences: 11

Context: ... Optional[Lfm2MoeHybridConvCache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `intermediate_size`

Occurrences: 10

Context: ...P):     def __init__(self, config: Lfm2MoeConfig, intermediate_size: Optional[int] = None):         nn.Module.__init_...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `is_attention_layer`

Occurrences: 1

Context: ...        layer_mask = causal_mask if decoder_layer.is_attention_layer else linear_attention             hidden_states =...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `is_causal_conv1d_available`

Occurrences: 2

Context: ...Kwargs, logging from ...utils.import_utils import is_causal_conv1d_available from ..lfm2.modeling_lfm2 import (     Lfm2Attent...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `is_fast_path_available`

Occurrences: 1

Context: ...odules = (causal_conv1d_fn, causal_conv1d_update) is_fast_path_available = all(kernel_modules)   logger = logging.get_logg...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `kernel_modules`

Occurrences: 2

Context: ...al_conv1d_fn, causal_conv1d_update = None, None   kernel_modules = (causal_conv1d_fn, causal_conv1d_update) is_fas...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...       return MoeModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `layer_idx`

Occurrences: 3

Context: ...r):     def __init__(self, config: Lfm2MoeConfig, layer_idx: int):         super().__init__(config, layer_idx...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `layer_mask`

Occurrences: 2

Context: ...ers[: self.config.num_hidden_layers]:             layer_mask = causal_mask if decoder_layer.is_attention_layer...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `linear_attention`

Occurrences: 2

Context: ...e check shape here to be compile-friendly         linear_attention = attention_mask if inputs_embeds.shape[1] != 1 e...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...ional  import torch from torch import nn  from ...masking_utils import create_causal_mask from ...modeling_output...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `max_batch_size`

Occurrences: 1

Context: ...ridConvCache(                 config=self.config, max_batch_size=batch_size, dtype=self.dtype, device=self.device ...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ...otaryEmbedding,     Lfm2ShortConv, ) from ..llama.modeling_llama import LlamaForCausalLM, LlamaPreTrainedModel, Ll...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `modeling_mixtral`

Occurrences: 1

Context: ...LlamaPreTrainedModel, LlamaRMSNorm from ..mixtral.modeling_mixtral import MixtralModel from ..qwen2_moe.modeling_qwe...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_outputs import MoeModelOutputWithPast from ...processing_...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `norm_eps`

Occurrences: 1

Context: ...m = Lfm2MoeRMSNorm(config.hidden_size, eps=config.norm_eps)         del self.norm         del self.rotary_em...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `norm_topk_prob`

Occurrences: 3

Context: ...actor = config.routed_scaling_factor         self.norm_topk_prob = config.norm_topk_prob         self.use_expert_b...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `num_dense_layers`

Occurrences: 1

Context: ...ermediate_size)             if layer_idx < config.num_dense_layers             else Lfm2MoeSparseMoeBlock(config)   ...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `num_experts`

Occurrences: 2

Context: ... self.gate = nn.Linear(config.hidden_size, config.num_experts, bias=False)         self.experts = Lfm2MoeExpert...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `num_experts_per_tok`

Occurrences: 1

Context: ...   super().__init__()         self.top_k = config.num_experts_per_tok         self.routed_scaling_factor = config.route...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...   for decoder_layer in self.layers[: self.config.num_hidden_layers]:             layer_mask = causal_mask if decoder...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `past_key_values`

Occurrences: 11

Context: ...n_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Lfm2MoeHybridConvCache] = None,        ...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `pos_emb`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.pos_emb = Lfm2MoeRotaryEmbedding(config)         self.emb...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `position_embeddings`

Occurrences: 3

Context: ...ne          hidden_states = inputs_embeds         position_embeddings = self.pos_emb(hidden_states, position_ids=positi...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `position_ids`

Occurrences: 9

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ing_outputs import MoeModelOutputWithPast from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ...        if self.use_expert_bias:             self.register_buffer("expert_bias", torch.zeros(config.num_experts, dt...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `rotary_emb`

Occurrences: 1

Context: ....norm_eps)         del self.norm         del self.rotary_emb      def forward(         self,         input_ids...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `route_tokens_to_experts`

Occurrences: 2

Context: ...onfig.num_experts, dtype=torch.float32))      def route_tokens_to_experts(self, router_logits):         routing_weights = r...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `routed_scaling_factor`

Occurrences: 3

Context: ...f.top_k = config.num_experts_per_tok         self.routed_scaling_factor = config.routed_scaling_factor         self.norm_...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `router_logits`

Occurrences: 5

Context: ....float32))      def route_tokens_to_experts(self, router_logits):         routing_weights = router_logits.sigmoid...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `routing_weights`

Occurrences: 14

Context: ...e_tokens_to_experts(self, router_logits):         routing_weights = router_logits.sigmoid()         if self.use_exp...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `scores_for_routing`

Occurrences: 2

Context: ...id()         if self.use_expert_bias:             scores_for_routing = routing_weights + self.expert_bias             ...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `selected_experts`

Occurrences: 6

Context: ...routing_weights + self.expert_bias             _, selected_experts = torch.topk(scores_for_routing, k=self.top_k, di...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ...[torch.Tensor, torch.Tensor]:         batch_size, sequence_length, hidden_dim = hidden_states.shape         hidden_...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `top_k`

Occurrences: 3

Context: ... config):         super().__init__()         self.top_k = config.num_experts_per_tok         self.routed_...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `torch`

Occurrences: 16

Context: ... the License. from typing import Optional  import torch from torch import nn  from ...masking_utils impor...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...r(routing_weights, dim=1, index=selected_experts).type_as(router_logits)         else:             routing_...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import Optional  import torch from torch import n...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `use_cache`

Occurrences: 2

Context: ...beds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None,         cache_position: O...

[View in documentation](modular_lfm2_moe.py_docs.md)

### `use_expert_bias`

Occurrences: 4

Context: ...rm_topk_prob = config.norm_topk_prob         self.use_expert_bias = config.use_expert_bias          self.gate = nn....

[View in documentation](modular_lfm2_moe.py_docs.md)

