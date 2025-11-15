# Keywords: modular_granitemoe.py

**File**: `src/transformers/models/granitemoe/modular_granitemoe.py`
**Keywords extracted**: 142

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modular_granitemoe.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, GraniteMoeForCausalLM          >>> model = Grani...

[View in documentation](modular_granitemoe.py_docs.md)

### `Cache`

Occurrences: 4

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...masking_utils import create...

[View in documentation](modular_granitemoe.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...masking_utils import create_causal_mask f...

[View in documentation](modular_granitemoe.py_docs.md)

### `FloatTensor`

Occurrences: 2

Context: ...he] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None...

[View in documentation](modular_granitemoe.py_docs.md)

### `GraniteMoeAttention`

Occurrences: 2

Context: ...f.input_size)         return layer_output   class GraniteMoeAttention(LlamaAttention):     def __init__(self, config: G...

[View in documentation](modular_granitemoe.py_docs.md)

### `GraniteMoeConfig`

Occurrences: 7

Context: ...g_loss_func from .configuration_granitemoe import GraniteMoeConfig   class GraniteMoeRMSNorm(GraniteRMSNorm):     pa...

[View in documentation](modular_granitemoe.py_docs.md)

### `GraniteMoeDecoderLayer`

Occurrences: 3

Context: ...ention_multiplier  # Only diff with llama   class GraniteMoeDecoderLayer(MixtralDecoderLayer):     def __init__(self, conf...

[View in documentation](modular_granitemoe.py_docs.md)

### `GraniteMoeForCausalLM`

Occurrences: 4

Context: ...ast_key_values=past_key_values,         )   class GraniteMoeForCausalLM(MixtralForCausalLM):     def __init__(self, confi...

[View in documentation](modular_granitemoe.py_docs.md)

### `GraniteMoeMoE`

Occurrences: 3

Context: ...MoeTopKGating(JetMoeTopKGating):     pass   class GraniteMoeMoE(nn.Module):     """     A Sparsely gated mixture ...

[View in documentation](modular_granitemoe.py_docs.md)

### `GraniteMoeModel`

Occurrences: 3

Context: ...config.initializer_range)   @auto_docstring class GraniteMoeModel(MixtralModel):     def __init__(self, config: Gra...

[View in documentation](modular_granitemoe.py_docs.md)

### `GraniteMoeParallelExperts`

Occurrences: 4

Context: ...bedding(GraniteRotaryEmbedding):     pass   class GraniteMoeParallelExperts(JetMoeParallelExperts):     pass   class GraniteM...

[View in documentation](modular_granitemoe.py_docs.md)

### `GraniteMoePreTrainedModel`

Occurrences: 2

Context: ...     return hidden_states   @auto_docstring class GraniteMoePreTrainedModel(LlamaPreTrainedModel, PreTrainedModel):     confi...

[View in documentation](modular_granitemoe.py_docs.md)

### `GraniteMoeRMSNorm`

Occurrences: 4

Context: ...ration_granitemoe import GraniteMoeConfig   class GraniteMoeRMSNorm(GraniteRMSNorm):     pass   class GraniteMoeRotar...

[View in documentation](modular_granitemoe.py_docs.md)

### `GraniteMoeRotaryEmbedding`

Occurrences: 1

Context: ...aniteMoeRMSNorm(GraniteRMSNorm):     pass   class GraniteMoeRotaryEmbedding(GraniteRotaryEmbedding):     pass   class Granite...

[View in documentation](modular_granitemoe.py_docs.md)

### `GraniteMoeTopKGating`

Occurrences: 2

Context: ...lExperts(JetMoeParallelExperts):     pass   class GraniteMoeTopKGating(JetMoeTopKGating):     pass   class GraniteMoeMoE...

[View in documentation](modular_granitemoe.py_docs.md)

### `GraniteRMSNorm`

Occurrences: 2

Context: ...del_inputs from ..granite.modeling_granite import GraniteRMSNorm, GraniteRotaryEmbedding from ..jetmoe.modeling_je...

[View in documentation](modular_granitemoe.py_docs.md)

### `GraniteRotaryEmbedding`

Occurrences: 2

Context: .....granite.modeling_granite import GraniteRMSNorm, GraniteRotaryEmbedding from ..jetmoe.modeling_jetmoe import JetMoeParall...

[View in documentation](modular_granitemoe.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 IBM and the HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](modular_granitemoe.py_docs.md)

### `JetMoeParallelExperts`

Occurrences: 2

Context: ...aryEmbedding from ..jetmoe.modeling_jetmoe import JetMoeParallelExperts, JetMoeTopKGating from ..llama.modeling_llama imp...

[View in documentation](modular_granitemoe.py_docs.md)

### `LlamaAttention`

Occurrences: 2

Context: ...tMoeTopKGating from ..llama.modeling_llama import LlamaAttention, LlamaPreTrainedModel from ..mixtral.modeling_mix...

[View in documentation](modular_granitemoe.py_docs.md)

### `LlamaPreTrainedModel`

Occurrences: 2

Context: ...rom ..llama.modeling_llama import LlamaAttention, LlamaPreTrainedModel from ..mixtral.modeling_mixtral import MixtralDec...

[View in documentation](modular_granitemoe.py_docs.md)

### `LongTensor`

Occurrences: 9

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         position_embeddings: Optional[tu...

[View in documentation](modular_granitemoe.py_docs.md)

### `MixtralDecoderLayer`

Occurrences: 2

Context: ...ainedModel from ..mixtral.modeling_mixtral import MixtralDecoderLayer, MixtralForCausalLM, MixtralModel, load_balancing...

[View in documentation](modular_granitemoe.py_docs.md)

### `MixtralModel`

Occurrences: 2

Context: ...l import MixtralDecoderLayer, MixtralForCausalLM, MixtralModel, load_balancing_loss_func from .configuration_gra...

[View in documentation](modular_granitemoe.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...super().__init__(config)         self.layers = nn.ModuleList(             [GraniteMoeDecoderLayer(config, laye...

[View in documentation](modular_granitemoe.py_docs.md)

### `MoeCausalLMOutputWithPast`

Occurrences: 3

Context: ...reate_causal_mask from ...modeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputWithPast from ...modeling_utils im...

[View in documentation](modular_granitemoe.py_docs.md)

### `MoeModelOutputWithPast`

Occurrences: 3

Context: ...odeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputWithPast from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modular_granitemoe.py_docs.md)

### `Optional`

Occurrences: 20

Context: ...limitations under the License. from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modular_granitemoe.py_docs.md)

### `PreTrainedModel`

Occurrences: 3

Context: ...ModelOutputWithPast from ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_granitemoe.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring from ...utils.generic import can_...

[View in documentation](modular_granitemoe.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...t PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modular_granitemoe.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modular_granitemoe.py_docs.md)

### `__init__`

Occurrences: 10

Context: ...ject with model hyperparameters.     """      def __init__(self, config: GraniteMoeConfig):         super()....

[View in documentation](modular_granitemoe.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...on)` not supported)      @torch.no_grad()     def _init_weights(self, module):         PreTrainedModel._init_weig...

[View in documentation](modular_granitemoe.py_docs.md)

### `attention_mask`

Occurrences: 11

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modular_granitemoe.py_docs.md)

### `attention_multiplier`

Occurrences: 1

Context: ... config, layer_idx)         self.scaling = config.attention_multiplier  # Only diff with llama   class GraniteMoeDecoder...

[View in documentation](modular_granitemoe.py_docs.md)

### `auto_docstring`

Occurrences: 5

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring from ...utils.generic import can_return_tuple, ch...

[View in documentation](modular_granitemoe.py_docs.md)

### `aux_loss`

Occurrences: 5

Context: ...                 **kwargs,             )          aux_loss = None         if output_router_logits:          ...

[View in documentation](modular_granitemoe.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...reTrainedModel):     config: GraniteMoeConfig     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modular_granitemoe.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modular_granitemoe.py_docs.md)

### `batch_gates`

Occurrences: 2

Context: ...put.reshape(-1, emb_size)         _, batch_index, batch_gates, expert_size, _ = self.router(layer_input)       ...

[View in documentation](modular_granitemoe.py_docs.md)

### `batch_index`

Occurrences: 3

Context: ...ut = layer_input.reshape(-1, emb_size)         _, batch_index, batch_gates, expert_size, _ = self.router(layer_...

[View in documentation](modular_granitemoe.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ..."""         labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labe...

[View in documentation](modular_granitemoe.py_docs.md)

### `block_sparse_moe`

Occurrences: 3

Context: ...(config=config, layer_idx=layer_idx)         self.block_sparse_moe = GraniteMoeMoE(config)         self.input_layern...

[View in documentation](modular_granitemoe.py_docs.md)

### `cache_position`

Occurrences: 14

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modular_granitemoe.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...masking_utils ...

[View in documentation](modular_granitemoe.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ...args, auto_docstring from ...utils.generic import can_return_tuple, check_model_inputs from ..granite.modeling_grani...

[View in documentation](modular_granitemoe.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...sition_ids = cache_position.unsqueeze(0)          causal_mask = create_causal_mask(  # ONLY DIFF WITH MIXTRAL: ...

[View in documentation](modular_granitemoe.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...ng from ...utils.generic import can_return_tuple, check_model_inputs from ..granite.modeling_granite import GraniteRMS...

[View in documentation](modular_granitemoe.py_docs.md)

### `chunked_hidden_states`

Occurrences: 3

Context: ....input_linear(expert_inputs, expert_size)         chunked_hidden_states = hidden_states.chunk(2, dim=-1)         hidden_s...

[View in documentation](modular_granitemoe.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "Hey, are you conscious? Can yo...

[View in documentation](modular_granitemoe.py_docs.md)

### `configuration_granitemoe`

Occurrences: 1

Context: ...lLM, MixtralModel, load_balancing_loss_func from .configuration_granitemoe import GraniteMoeConfig   class GraniteMoeRMSNorm...

[View in documentation](modular_granitemoe.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ... Cache, DynamicCache from ...masking_utils import create_causal_mask from ...modeling_outputs import MoeCausalLMOutput...

[View in documentation](modular_granitemoe.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...nsists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.model(             input_...

[View in documentation](modular_granitemoe.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...         )         # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outpu...

[View in documentation](modular_granitemoe.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...r outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.model(         ...

[View in documentation](modular_granitemoe.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...ary_emb(hidden_states, position_ids)          for decoder_layer in self.layers[: self.config.num_hidden_layers]: ...

[View in documentation](modular_granitemoe.py_docs.md)

### `emb_size`

Occurrences: 2

Context: ... forward(self, layer_input):         bsz, length, emb_size = layer_input.size()         layer_input = layer_...

[View in documentation](modular_granitemoe.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ..._embeds is None:             inputs_embeds = self.embed_tokens(input_ids)          if cache_position is None:   ...

[View in documentation](modular_granitemoe.py_docs.md)

### `embedding_multiplier`

Occurrences: 3

Context: ...idden_size, eps=config.rms_norm_eps)         self.embedding_multiplier = config.embedding_multiplier      @check_model_i...

[View in documentation](modular_granitemoe.py_docs.md)

### `expert_inputs`

Occurrences: 2

Context: ...xpert_size, _ = self.router(layer_input)          expert_inputs = layer_input[batch_index]         hidden_states ...

[View in documentation](modular_granitemoe.py_docs.md)

### `expert_outputs`

Occurrences: 6

Context: ...den_states[0]) * chunked_hidden_states[1]         expert_outputs = self.output_linear(hidden_states, expert_size) ...

[View in documentation](modular_granitemoe.py_docs.md)

### `expert_size`

Occurrences: 3

Context: ...1, emb_size)         _, batch_index, batch_gates, expert_size, _ = self.router(layer_input)          expert_inp...

[View in documentation](modular_granitemoe.py_docs.md)

### `forward`

Occurrences: 4

Context: ..._k=config.num_experts_per_tok,         )      def forward(self, layer_input):         bsz, length, emb_size...

[View in documentation](modular_granitemoe.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...usalLM          >>> model = GraniteMoeForCausalLM.from_pretrained("ibm/PowerMoE-3b")         >>> tokenizer = AutoTo...

[View in documentation](modular_granitemoe.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modular_granitemoe.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modular_granitemoe.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...iate_size         self.activation = ACT2FN[config.hidden_act]         self.input_linear = GraniteMoeParallelEx...

[View in documentation](modular_granitemoe.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...er().__init__()          self.input_size = config.hidden_size         self.hidden_size = config.intermediate_si...

[View in documentation](modular_granitemoe.py_docs.md)

### `hidden_states`

Occurrences: 32

Context: ... expert_inputs = layer_input[batch_index]         hidden_states = self.input_linear(expert_inputs, expert_size)  ...

[View in documentation](modular_granitemoe.py_docs.md)

### `index_add`

Occurrences: 1

Context: ...pert_outputs.device)         layer_output = zeros.index_add(0, batch_index, expert_outputs)         layer_out...

[View in documentation](modular_granitemoe.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modular_granitemoe.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ....normal_(module.weight, mean=0.0, std=self.config.initializer_range)   @auto_docstring class GraniteMoeModel(MixtralM...

[View in documentation](modular_granitemoe.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...IDING             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modular_granitemoe.py_docs.md)

### `input_ids`

Occurrences: 9

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modular_granitemoe.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...k_sparse_moe = GraniteMoeMoE(config)         self.input_layernorm = GraniteMoeRMSNorm(config.hidden_size, eps=confi...

[View in documentation](modular_granitemoe.py_docs.md)

### `input_linear`

Occurrences: 2

Context: ...tivation = ACT2FN[config.hidden_act]         self.input_linear = GraniteMoeParallelExperts(config.num_local_expe...

[View in documentation](modular_granitemoe.py_docs.md)

### `input_size`

Occurrences: 7

Context: ...Config):         super().__init__()          self.input_size = config.hidden_size         self.hidden_size = c...

[View in documentation](modular_granitemoe.py_docs.md)

### `inputs_embeds`

Occurrences: 14

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modular_granitemoe.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...fig.hidden_size         self.hidden_size = config.intermediate_size         self.activation = ACT2FN[config.hidden_ac...

[View in documentation](modular_granitemoe.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...stral is the output type, we need MoE             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modular_granitemoe.py_docs.md)

### `layer_idx`

Occurrences: 8

Context: ...     def __init__(self, config: GraniteMoeConfig, layer_idx: int):         super().__init__(self, config, lay...

[View in documentation](modular_granitemoe.py_docs.md)

### `layer_input`

Occurrences: 6

Context: ...experts_per_tok,         )      def forward(self, layer_input):         bsz, length, emb_size = layer_input.siz...

[View in documentation](modular_granitemoe.py_docs.md)

### `layer_output`

Occurrences: 4

Context: ...puts.dtype, device=expert_outputs.device)         layer_output = zeros.index_add(0, batch_index, expert_outputs)...

[View in documentation](modular_granitemoe.py_docs.md)

### `layer_state`

Occurrences: 1

Context: ...     # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.mod...

[View in documentation](modular_granitemoe.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...p, int) else logits_to_keep         logits = self.lm_head(hidden_states[:, slice_indices, :])         logit...

[View in documentation](modular_granitemoe.py_docs.md)

### `load_balancing_loss_func`

Occurrences: 2

Context: ...alDecoderLayer, MixtralForCausalLM, MixtralModel, load_balancing_loss_func from .configuration_granitemoe import GraniteMoeC...

[View in documentation](modular_granitemoe.py_docs.md)

### `logits_scaling`

Occurrences: 3

Context: ...self.model = GraniteMoeModel(config)         self.logits_scaling = config.logits_scaling      @auto_docstring     ...

[View in documentation](modular_granitemoe.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modular_granitemoe.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...     # Flatten the tokens             loss = self.loss_function(                 logits,                 labels, ...

[View in documentation](modular_granitemoe.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ......cache_utils import Cache, DynamicCache from ...masking_utils import create_causal_mask from ...modeling_output...

[View in documentation](modular_granitemoe.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_i...

[View in documentation](modular_granitemoe.py_docs.md)

### `modeling_granite`

Occurrences: 1

Context: ...n_return_tuple, check_model_inputs from ..granite.modeling_granite import GraniteRMSNorm, GraniteRotaryEmbedding fro...

[View in documentation](modular_granitemoe.py_docs.md)

### `modeling_jetmoe`

Occurrences: 1

Context: ...niteRMSNorm, GraniteRotaryEmbedding from ..jetmoe.modeling_jetmoe import JetMoeParallelExperts, JetMoeTopKGating fr...

[View in documentation](modular_granitemoe.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ...MoeParallelExperts, JetMoeTopKGating from ..llama.modeling_llama import LlamaAttention, LlamaPreTrainedModel from ...

[View in documentation](modular_granitemoe.py_docs.md)

### `modeling_mixtral`

Occurrences: 1

Context: ...amaAttention, LlamaPreTrainedModel from ..mixtral.modeling_mixtral import MixtralDecoderLayer, MixtralForCausalLM, M...

[View in documentation](modular_granitemoe.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputW...

[View in documentation](modular_granitemoe.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...lLMOutputWithPast, MoeModelOutputWithPast from ...modeling_utils import PreTrainedModel from ...processing_utils i...

[View in documentation](modular_granitemoe.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...orch.where(condition)` not supported)      @torch.no_grad()     def _init_weights(self, module):         Pr...

[View in documentation](modular_granitemoe.py_docs.md)

### `num_experts`

Occurrences: 2

Context: ...          input_size=self.input_size,             num_experts=config.num_local_experts,             top_k=confi...

[View in documentation](modular_granitemoe.py_docs.md)

### `num_experts_per_tok`

Occurrences: 2

Context: ...onfig.num_local_experts,             top_k=config.num_experts_per_tok,         )      def forward(self, layer_input):  ...

[View in documentation](modular_granitemoe.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )         self.norm = GraniteMoeRMSNorm...

[View in documentation](modular_granitemoe.py_docs.md)

### `num_local_experts`

Occurrences: 3

Context: ...f.input_linear = GraniteMoeParallelExperts(config.num_local_experts, self.input_size, self.hidden_size * 2)         s...

[View in documentation](modular_granitemoe.py_docs.md)

### `output_linear`

Occurrences: 2

Context: ...lf.input_size, self.hidden_size * 2)         self.output_linear = GraniteMoeParallelExperts(config.num_local_expe...

[View in documentation](modular_granitemoe.py_docs.md)

### `output_router_logits`

Occurrences: 6

Context: ...abels: Optional[torch.LongTensor] = None,         output_router_logits: Optional[bool] = None,         cache_position: O...

[View in documentation](modular_granitemoe.py_docs.md)

### `past_key_values`

Occurrences: 20

Context: ...tion_mask: Optional[torch.Tensor] = None,         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modular_granitemoe.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modular_granitemoe.py_docs.md)

### `position_embeddings`

Occurrences: 6

Context: ...ition: Optional[torch.LongTensor] = None,         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modular_granitemoe.py_docs.md)

### `position_ids`

Occurrences: 11

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_granitemoe.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = GraniteMoeRMSNorm(config.hidden_size, eps=confi...

[View in documentation](modular_granitemoe.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_granitemoe.py_docs.md)

### `residual_multiplier`

Occurrences: 4

Context: ...k_sparse_moe = GraniteMoeMoE(config)         self.residual_multiplier = config.residual_multiplier  # Only diff with mi...

[View in documentation](modular_granitemoe.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...lk to me?"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modular_granitemoe.py_docs.md)

### `rms_norm_eps`

Occurrences: 3

Context: ... GraniteMoeRMSNorm(config.hidden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = GraniteM...

[View in documentation](modular_granitemoe.py_docs.md)

### `rotary_emb`

Occurrences: 1

Context: ...decoder layers         position_embeddings = self.rotary_emb(hidden_states, position_ids)          for decoder...

[View in documentation](modular_granitemoe.py_docs.md)

### `router_aux_loss_coef`

Occurrences: 1

Context: ... labels is not None:                 loss += self.router_aux_loss_coef * aux_loss.to(loss.device)  # make sure to reside...

[View in documentation](modular_granitemoe.py_docs.md)

### `router_logits`

Occurrences: 3

Context: ...load_balancing_loss_func(                 outputs.router_logits,                 self.num_experts,               ...

[View in documentation](modular_granitemoe.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ... super().__init__(config, layer_idx)         self.self_attn = GraniteMoeAttention(config=config, layer_idx=la...

[View in documentation](modular_granitemoe.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modular_granitemoe.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modular_granitemoe.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...hidden_states = outputs.last_hidden_state         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modular_granitemoe.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...niteMoeConfig     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = ["GraniteMoeDecode...

[View in documentation](modular_granitemoe.py_docs.md)

### `top_k`

Occurrences: 1

Context: ...num_experts=config.num_local_experts,             top_k=config.num_experts_per_tok,         )      def fo...

[View in documentation](modular_granitemoe.py_docs.md)

### `torch`

Occurrences: 26

Context: ...cense. from typing import Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modular_granitemoe.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...     Example:          ```python         >>> from transformers import AutoTokenizer, GraniteMoeForCausalLM      ...

[View in documentation](modular_granitemoe.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import Optional, Union  import torch from torch i...

[View in documentation](modular_granitemoe.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...beds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None,         cache_position: O...

[View in documentation](modular_granitemoe.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ... should either be in `[0, ...,             config.vocab_size]` or -100 (see `input_ids` docstring). Tokens wit...

[View in documentation](modular_granitemoe.py_docs.md)

