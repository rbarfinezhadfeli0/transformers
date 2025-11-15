# Keywords: modular_qwen2_moe.py

**File**: `src/transformers/models/qwen2_moe/modular_qwen2_moe.py`
**Keywords extracted**: 141

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ... from torch import nn  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `Cache`

Occurrences: 2

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modular_qwen2_moe.py_docs.md)

### `FloatTensor`

Occurrences: 1

Context: ...he] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `Gemma2RotaryEmbedding`

Occurrences: 2

Context: ...ort GemmaMLP from ..gemma2.modeling_gemma2 import Gemma2RotaryEmbedding from ..llama.modeling_llama import LlamaAttention...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `GemmaMLP`

Occurrences: 2

Context: ...k_model_inputs from ..gemma.modeling_gemma import GemmaMLP from ..gemma2.modeling_gemma2 import Gemma2Rotary...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...masking_utils import create_causal_mask, ...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `GenericForQuestionAnswering`

Occurrences: 2

Context: ..._causal_mask from ...modeling_layers import (     GenericForQuestionAnswering,     GenericForSequenceClassification,     Generi...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `GenericForSequenceClassification`

Occurrences: 2

Context: ...ers import (     GenericForQuestionAnswering,     GenericForSequenceClassification,     GenericForTokenClassification, ) from ...mod...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `GenericForTokenClassification`

Occurrences: 2

Context: ...wering,     GenericForSequenceClassification,     GenericForTokenClassification, ) from ...modeling_outputs import MoeModelOutput...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...pyright 2024 The Qwen team, Alibaba Group and the HuggingFace Inc. team. All rights reserved. # # This code is ...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `LlamaAttention`

Occurrences: 2

Context: ...otaryEmbedding from ..llama.modeling_llama import LlamaAttention, LlamaDecoderLayer, LlamaRMSNorm from ..mixtral.m...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `LlamaDecoderLayer`

Occurrences: 2

Context: ...rom ..llama.modeling_llama import LlamaAttention, LlamaDecoderLayer, LlamaRMSNorm from ..mixtral.modeling_mixtral imp...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `LongTensor`

Occurrences: 3

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.T...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `MixtralExperts`

Occurrences: 2

Context: ...Norm from ..mixtral.modeling_mixtral import (     MixtralExperts,     MixtralForCausalLM,     MixtralModel,     Mi...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `MixtralModel`

Occurrences: 2

Context: ...(     MixtralExperts,     MixtralForCausalLM,     MixtralModel,     MixtralPreTrainedModel, ) from .configuratio...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `MixtralPreTrainedModel`

Occurrences: 2

Context: ...ts,     MixtralForCausalLM,     MixtralModel,     MixtralPreTrainedModel, ) from .configuration_qwen2_moe import Qwen2MoeC...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...super().__init__(config)         self.layers = nn.ModuleList(             [Qwen2MoeDecoderLayer(config, layer_...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `MoeModelOutputWithPast`

Occurrences: 3

Context: ...Classification, ) from ...modeling_outputs import MoeModelOutputWithPast from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `Optional`

Occurrences: 8

Context: ..."""PyTorch Qwen2MoE model."""  from typing import Optional  import torch import torch.nn.functional as F fro...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `OutputRecorder`

Occurrences: 2

Context: ...args, auto_docstring from ...utils.generic import OutputRecorder, check_model_inputs from ..gemma.modeling_gemma i...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Qwen2MoE model."""  from typing import Optional  ...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `Qwen2MoeAttention`

Occurrences: 3

Context: ...  self.act_fn = ACT2FN[config.hidden_act]   class Qwen2MoeAttention(LlamaAttention):     def __init__(self, config: Q...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `Qwen2MoeConfig`

Occurrences: 4

Context: ...inedModel, ) from .configuration_qwen2_moe import Qwen2MoeConfig   class Qwen2MoeRMSNorm(LlamaRMSNorm):     pass  ...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `Qwen2MoeDecoderLayer`

Occurrences: 3

Context: ... hidden_dim)         return expert_output   class Qwen2MoeDecoderLayer(LlamaDecoderLayer, nn.Module):     def __init__(s...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `Qwen2MoeExperts`

Occurrences: 2

Context: ...head_dim, config.hidden_size, bias=False)   class Qwen2MoeExperts(MixtralExperts):     def __init__(self, config): ...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `Qwen2MoeForCausalLM`

Occurrences: 2

Context: ..._values if use_cache else None,         )   class Qwen2MoeForCausalLM(MixtralForCausalLM, GenerationMixin):     _tied_w...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `Qwen2MoeForQuestionAnswering`

Occurrences: 2

Context: ...sification, Qwen2MoePreTrainedModel): ...   class Qwen2MoeForQuestionAnswering(GenericForQuestionAnswering, Qwen2MoePreTrainedMo...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `Qwen2MoeForSequenceClassification`

Occurrences: 2

Context: ...       self.model = Qwen2MoeModel(config)   class Qwen2MoeForSequenceClassification(GenericForSequenceClassification, Qwen2MoePreTrai...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `Qwen2MoeForTokenClassification`

Occurrences: 2

Context: ...sification, Qwen2MoePreTrainedModel): ...   class Qwen2MoeForTokenClassification(GenericForTokenClassification, Qwen2MoePreTrained...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `Qwen2MoeMLP`

Occurrences: 3

Context: ...mbedding(Gemma2RotaryEmbedding):     pass   class Qwen2MoeMLP(GemmaMLP):     def __init__(self, config, interme...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `Qwen2MoeModel`

Occurrences: 3

Context: ... Qwen2MoeAttention,     }   @auto_docstring class Qwen2MoeModel(MixtralModel):     def __init__(self, config: Qwe...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `Qwen2MoePreTrainedModel`

Occurrences: 5

Context: ...size = config.hidden_size   @auto_docstring class Qwen2MoePreTrainedModel(MixtralPreTrainedModel):     _can_record_outputs ...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `Qwen2MoeRMSNorm`

Occurrences: 4

Context: ...iguration_qwen2_moe import Qwen2MoeConfig   class Qwen2MoeRMSNorm(LlamaRMSNorm):     pass   class Qwen2MoeRotaryEmb...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `Qwen2MoeRotaryEmbedding`

Occurrences: 2

Context: ...s Qwen2MoeRMSNorm(LlamaRMSNorm):     pass   class Qwen2MoeRotaryEmbedding(Gemma2RotaryEmbedding):     pass   class Qwen2Moe...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `Qwen2MoeSparseMoeBlock`

Occurrences: 2

Context: ...     return router_scores, router_indices   class Qwen2MoeSparseMoeBlock(nn.Module):     def __init__(self, config):      ...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `Qwen2MoeTopKRouter`

Occurrences: 3

Context: ...ediate_dim = config.moe_intermediate_size   class Qwen2MoeTopKRouter(nn.Module):     def __init__(self, config):      ...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring from ...utils.generic import Outp...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...delOutputWithPast from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `__init__`

Occurrences: 16

Context: ...:     pass   class Qwen2MoeMLP(GemmaMLP):     def __init__(self, config, intermediate_size=None):         su...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `act_fn`

Occurrences: 1

Context: ..._size, self.hidden_size, bias=False)         self.act_fn = ACT2FN[config.hidden_act]   class Qwen2MoeAtten...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `attention_mask`

Occurrences: 5

Context: ...t_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `auto_docstring`

Occurrences: 4

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring from ...utils.generic import OutputRecorder, chec...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...or) -> tuple[torch.Tensor, torch.Tensor]:         batch_size, sequence_length, hidden_dim = hidden_states.shap...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `cache_position`

Occurrences: 8

Context: ...        use_cache: Optional[bool] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...ort nn  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `causal_mask_mapping`

Occurrences: 3

Context: ...ared by e.g. `generate`         if not isinstance(causal_mask_mapping := attention_mask, dict):             # Prepare m...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...ring from ...utils.generic import OutputRecorder, check_model_inputs from ..gemma.modeling_gemma import GemmaMLP from ...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `colwise_rep`

Occurrences: 1

Context: ...embed_tokens.weight"}     _tp_plan = {"lm_head": "colwise_rep"}     _pp_plan = {"lm_head": (["hidden_states"], ...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...port GenerationMixin from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeli...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `create_sliding_window_causal_mask`

Occurrences: 2

Context: ... from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeling_layers import (     GenericForQu...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ..._emb(hidden_states, position_ids)          for i, decoder_layer in enumerate(self.layers[: self.config.num_hidden...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `decoder_sparse_step`

Occurrences: 1

Context: ...nfig.num_experts > 0 and (layer_idx + 1) % config.decoder_sparse_step == 0         ):             self.mlp = Qwen2MoeSp...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ... self.intermediate_size, bias=False)         self.down_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ..._embeds is None:             inputs_embeds = self.embed_tokens(input_ids)          if use_cache and past_key_val...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `expert_output`

Occurrences: 5

Context: ...perts = self.gate(hidden_states_reshaped)         expert_output = self.experts(hidden_states_reshaped, selected_e...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `forward`

Occurrences: 3

Context: ...eros(self.num_experts, self.hidden_dim))      def forward(self, hidden_states):         hidden_states = hid...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `full_attention`

Occurrences: 1

Context: ...         causal_mask_mapping = {                 "full_attention": create_causal_mask(**mask_kwargs),             ...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ..._size is None else intermediate_size         self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...ig.hidden_size, config.num_attention_heads * self.head_dim, bias=config.qkv_bias)         self.k_proj = nn.L...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ..., bias=False)         self.act_fn = ACT2FN[config.hidden_act]   class Qwen2MoeAttention(LlamaAttention):     d...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `hidden_dim`

Occurrences: 6

Context: ...rm_topk_prob = config.norm_topk_prob         self.hidden_dim = config.hidden_size         self.weight = nn.Par...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `hidden_size`

Occurrences: 16

Context: ...nit__()         self.config = config         self.hidden_size = config.hidden_size         self.intermediate_si...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `hidden_states`

Occurrences: 16

Context: ...experts, self.hidden_dim))      def forward(self, hidden_states):         hidden_states = hidden_states.reshape(-...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `hidden_states_reshaped`

Occurrences: 5

Context: ..._length, hidden_dim = hidden_states.shape         hidden_states_reshaped = hidden_states.view(-1, hidden_dim)         shar...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...          "config": self.config,                 "input_embeds": inputs_embeds,                 "attention_mask"...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `input_ids`

Occurrences: 4

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ...diate_size=config.intermediate_size)         self.input_layernorm = Qwen2MoeRMSNorm(config.hidden_size, eps=config....

[View in documentation](modular_qwen2_moe.py_docs.md)

### `inputs_embeds`

Occurrences: 9

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `intermediate_dim`

Occurrences: 1

Context: ...elf.num_experts = config.num_experts         self.intermediate_dim = config.moe_intermediate_size   class Qwen2MoeTo...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `intermediate_size`

Occurrences: 11

Context: ...2MoeMLP(GemmaMLP):     def __init__(self, config, intermediate_size=None):         super().__init__()         self.co...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...self.head_dim, bias=config.qkv_bias)         self.k_proj = nn.Linear(config.hidden_size, config.num_key_va...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...       return MoeModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `layer_idx`

Occurrences: 9

Context: ...):     def __init__(self, config: Qwen2MoeConfig, layer_idx: int):         super().__init__(config, layer_idx...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `layer_types`

Occurrences: 2

Context: ..._init__(config, layer_idx)         if self.config.layer_types[layer_idx] == "sliding_attention":             se...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...lLM, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}     _tp_pla...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `mask_kwargs`

Occurrences: 3

Context: ...             # Prepare mask arguments             mask_kwargs = {                 "config": self.config,       ...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...masking_utils import create_causal_mask, create_sliding_window_...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `mlp_only_layers`

Occurrences: 1

Context: ...g, layer_idx)         if (layer_idx not in config.mlp_only_layers) and (             config.num_experts > 0 and (la...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `modeling_gemma`

Occurrences: 1

Context: ...t OutputRecorder, check_model_inputs from ..gemma.modeling_gemma import GemmaMLP from ..gemma2.modeling_gemma2 imp...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...l_mask, create_sliding_window_causal_mask from ...modeling_layers import (     GenericForQuestionAnswering,     Gen...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ..._gemma2 import Gemma2RotaryEmbedding from ..llama.modeling_llama import LlamaAttention, LlamaDecoderLayer, LlamaRM...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `modeling_mixtral`

Occurrences: 1

Context: ...n, LlamaDecoderLayer, LlamaRMSNorm from ..mixtral.modeling_mixtral import (     MixtralExperts,     MixtralForCausal...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...ion,     GenericForTokenClassification, ) from ...modeling_outputs import MoeModelOutputWithPast from ...processing_...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `moe_intermediate_size`

Occurrences: 1

Context: ...um_experts         self.intermediate_dim = config.moe_intermediate_size   class Qwen2MoeTopKRouter(nn.Module):     def __...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `norm_topk_prob`

Occurrences: 3

Context: ...elf.num_experts = config.num_experts         self.norm_topk_prob = config.norm_topk_prob         self.hidden_dim =...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ...elf.q_proj = nn.Linear(config.hidden_size, config.num_attention_heads * self.head_dim, bias=config.qkv_bias)         se...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `num_experts`

Occurrences: 9

Context: ...g):         super().__init__(config)         self.num_experts = config.num_experts         self.intermediate_di...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `num_experts_per_tok`

Occurrences: 1

Context: ...   super().__init__()         self.top_k = config.num_experts_per_tok         self.num_experts = config.num_experts    ...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )         self.norm = Qwen2MoeRMSNorm(c...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `num_key_value_heads`

Occurrences: 2

Context: ...elf.k_proj = nn.Linear(config.hidden_size, config.num_key_value_heads * self.head_dim, bias=config.qkv_bias)         se...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...self.head_dim, bias=config.qkv_bias)         self.o_proj = nn.Linear(config.num_attention_heads * self.hea...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `past_key_values`

Occurrences: 11

Context: ...n_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache] = None,         inputs_embeds: O...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `position_embeddings`

Occurrences: 3

Context: ... }          hidden_states = inputs_embeds         position_embeddings = self.rotary_emb(hidden_states, position_ids)   ...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `position_ids`

Occurrences: 8

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `post_attention_layernorm`

Occurrences: 1

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = Qwen2MoeRMSNorm(config.hidden_size, eps=config....

[View in documentation](modular_qwen2_moe.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ing_outputs import MoeModelOutputWithPast from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...ding_window = config.sliding_window          self.q_proj = nn.Linear(config.hidden_size, config.num_attent...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `qkv_bias`

Occurrences: 3

Context: ....num_attention_heads * self.head_dim, bias=config.qkv_bias)         self.k_proj = nn.Linear(config.hidden_si...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `rms_norm_eps`

Occurrences: 3

Context: ... = Qwen2MoeRMSNorm(config.hidden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = Qwen2Moe...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.rotary_emb = Qwen2MoeRotaryEmbedding(config=config)      @ch...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `router_indices`

Occurrences: 3

Context: ...pe=torch.float, dim=-1)         router_top_value, router_indices = torch.topk(router_logits, self.top_k, dim=-1)  ...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `router_logits`

Occurrences: 7

Context: ...idden_states.reshape(-1, self.hidden_dim)         router_logits = F.linear(hidden_states, self.weight)  # (seq_le...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `router_scores`

Occurrences: 2

Context: ... router_top_value.to(router_logits.dtype)         router_scores = torch.zeros_like(router_logits).scatter_(1, rou...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `router_top_value`

Occurrences: 6

Context: ...router_logits, dtype=torch.float, dim=-1)         router_top_value, router_indices = torch.topk(router_logits, self....

[View in documentation](modular_qwen2_moe.py_docs.md)

### `routing_weights`

Occurrences: 2

Context: ...elf.shared_expert(hidden_states_reshaped)         routing_weights, selected_experts = self.gate(hidden_states_resha...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `selected_experts`

Occurrences: 2

Context: ...(hidden_states_reshaped)         routing_weights, selected_experts = self.gate(hidden_states_reshaped)         exper...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `self_attn`

Occurrences: 1

Context: ...: int):         nn.Module.__init__()         self.self_attn = Qwen2MoeAttention(config, layer_idx)         if...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ...logits = F.linear(hidden_states, self.weight)  # (seq_len, num_experts)         router_logits = torch.nn.fu...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ...[torch.Tensor, torch.Tensor]:         batch_size, sequence_length, hidden_dim = hidden_states.shape         hidden_...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `shared_expert`

Occurrences: 2

Context: ...lf.experts = Qwen2MoeExperts(config)         self.shared_expert = Qwen2MoeMLP(config, intermediate_size=config.sh...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `shared_expert_gate`

Occurrences: 2

Context: ...fig.shared_expert_intermediate_size)         self.shared_expert_gate = torch.nn.Linear(config.hidden_size, 1, bias=Fal...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `shared_expert_intermediate_size`

Occurrences: 1

Context: ...rt = Qwen2MoeMLP(config, intermediate_size=config.shared_expert_intermediate_size)         self.shared_expert_gate = torch.nn.Linea...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `shared_expert_output`

Occurrences: 4

Context: ...aped = hidden_states.view(-1, hidden_dim)         shared_expert_output = self.shared_expert(hidden_states_reshaped)     ...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `sliding_attention`

Occurrences: 2

Context: ...        if self.config.layer_types[layer_idx] == "sliding_attention":             self.sliding_window = config.slidin...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `sliding_window`

Occurrences: 2

Context: ...yer_idx] == "sliding_attention":             self.sliding_window = config.sliding_window          self.q_proj = nn...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `top_k`

Occurrences: 3

Context: ... config):         super().__init__()         self.top_k = config.num_experts_per_tok         self.num_exp...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `torch`

Occurrences: 18

Context: ...oE model."""  from typing import Optional  import torch import torch.nn.functional as F from torch import...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `torch.nn.functional`

Occurrences: 2

Context: ... from typing import Optional  import torch import torch.nn.functional as F from torch import nn  from ...activations im...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `typing`

Occurrences: 1

Context: ... the License. """PyTorch Qwen2MoE model."""  from typing import Optional  import torch import torch.nn.fun...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ... self.intermediate_size, bias=False)         self.up_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `use_cache`

Occurrences: 5

Context: ...beds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None,         cache_position: O...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...self.head_dim, bias=config.qkv_bias)         self.v_proj = nn.Linear(config.hidden_size, config.num_key_va...

[View in documentation](modular_qwen2_moe.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...outer_logits.dtype)         router_scores = torch.zeros_like(router_logits).scatter_(1, router_indices, router...

[View in documentation](modular_qwen2_moe.py_docs.md)

