# Keywords: modular_olmoe.py

**File**: `src/transformers/models/olmoe/modular_olmoe.py`
**Keywords extracted**: 135

---

## Keyword Index

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...ModelOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modular_olmoe.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, OlmoeForCausalLM          >>> model = OlmoeForCa...

[View in documentation](modular_olmoe.py_docs.md)

### `Cache`

Occurrences: 3

Context: ... from torch import nn  from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modular_olmoe.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...orch OLMoE model."""  from collections.abc import Callable from typing import Optional  import torch from to...

[View in documentation](modular_olmoe.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...orch import nn  from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modular_olmoe.py_docs.md)

### `FloatTensor`

Occurrences: 1

Context: ...he] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None...

[View in documentation](modular_olmoe.py_docs.md)

### `GemmaMLP`

Occurrences: 2

Context: ...OutputRecorder from ..gemma.modeling_gemma import GemmaMLP from ..llama.modeling_llama import (     LlamaAtt...

[View in documentation](modular_olmoe.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...masking_utils import create_causal_mask f...

[View in documentation](modular_olmoe.py_docs.md)

### `LlamaAttention`

Occurrences: 2

Context: ...GemmaMLP from ..llama.modeling_llama import (     LlamaAttention,     LlamaDecoderLayer,     LlamaRMSNorm,     Lla...

[View in documentation](modular_olmoe.py_docs.md)

### `LlamaDecoderLayer`

Occurrences: 2

Context: ...a.modeling_llama import (     LlamaAttention,     LlamaDecoderLayer,     LlamaRMSNorm,     LlamaRotaryEmbedding,     ...

[View in documentation](modular_olmoe.py_docs.md)

### `LlamaRotaryEmbedding`

Occurrences: 2

Context: ...ion,     LlamaDecoderLayer,     LlamaRMSNorm,     LlamaRotaryEmbedding,     apply_rotary_pos_emb,     eager_attention_fo...

[View in documentation](modular_olmoe.py_docs.md)

### `LongTensor`

Occurrences: 5

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[TransformersKwa...

[View in documentation](modular_olmoe.py_docs.md)

### `MixtralExperts`

Occurrences: 2

Context: ...forward, ) from ..mixtral.modeling_mixtral import MixtralExperts, MixtralForCausalLM, MixtralModel from ..qwen2_mo...

[View in documentation](modular_olmoe.py_docs.md)

### `MixtralModel`

Occurrences: 2

Context: ...ixtral import MixtralExperts, MixtralForCausalLM, MixtralModel from ..qwen2_moe.modeling_qwen2_moe import Qwen2M...

[View in documentation](modular_olmoe.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ..._size, self.padding_idx)         self.layers = nn.ModuleList(             [OlmoeDecoderLayer(config, layer_idx...

[View in documentation](modular_olmoe.py_docs.md)

### `MoeModelOutputWithPast`

Occurrences: 3

Context: ...reate_causal_mask from ...modeling_outputs import MoeModelOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modular_olmoe.py_docs.md)

### `OlmoeAttention`

Occurrences: 3

Context: ...pass   class OlmoeMLP(GemmaMLP):     pass   class OlmoeAttention(LlamaAttention):     def __init__(self, config: O...

[View in documentation](modular_olmoe.py_docs.md)

### `OlmoeConfig`

Occurrences: 5

Context: ...en2MoeTopKRouter from .configuration_olmoe import OlmoeConfig   logger = logging.get_logger(__name__)   class O...

[View in documentation](modular_olmoe.py_docs.md)

### `OlmoeDecoderLayer`

Occurrences: 4

Context: ...     )         return final_hidden_states   class OlmoeDecoderLayer(LlamaDecoderLayer):     def __init__(self, config...

[View in documentation](modular_olmoe.py_docs.md)

### `OlmoeExperts`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class OlmoeExperts(MixtralExperts):     pass   class OlmoeTopKRouter...

[View in documentation](modular_olmoe.py_docs.md)

### `OlmoeForCausalLM`

Occurrences: 4

Context: ...ast_key_values=past_key_values,         )   class OlmoeForCausalLM(MixtralForCausalLM, GenerationMixin):     _tied_w...

[View in documentation](modular_olmoe.py_docs.md)

### `OlmoeMLP`

Occurrences: 1

Context: ...Embedding(LlamaRotaryEmbedding):     pass   class OlmoeMLP(GemmaMLP):     pass   class OlmoeAttention(LlamaA...

[View in documentation](modular_olmoe.py_docs.md)

### `OlmoeModel`

Occurrences: 3

Context: ..._attention_backend = True   @auto_docstring class OlmoeModel(MixtralModel):     def __init__(self, config: Olm...

[View in documentation](modular_olmoe.py_docs.md)

### `OlmoePreTrainedModel`

Occurrences: 2

Context: ... eps=config.rms_norm_eps)   @auto_docstring class OlmoePreTrainedModel(PreTrainedModel):     config: OlmoeConfig     bas...

[View in documentation](modular_olmoe.py_docs.md)

### `OlmoeRMSNorm`

Occurrences: 6

Context: ...g   logger = logging.get_logger(__name__)   class OlmoeRMSNorm(LlamaRMSNorm):     def __init__(self, hidden_size...

[View in documentation](modular_olmoe.py_docs.md)

### `OlmoeRotaryEmbedding`

Occurrences: 2

Context: ...       super().__init__(hidden_size, eps)   class OlmoeRotaryEmbedding(LlamaRotaryEmbedding):     pass   class OlmoeMLP(...

[View in documentation](modular_olmoe.py_docs.md)

### `OlmoeSparseMoeBlock`

Occurrences: 2

Context: ...eTopKRouter(Qwen2MoeTopKRouter):     pass   class OlmoeSparseMoeBlock(nn.Module):     def __init__(self, config):      ...

[View in documentation](modular_olmoe.py_docs.md)

### `OlmoeTopKRouter`

Occurrences: 3

Context: ...ss OlmoeExperts(MixtralExperts):     pass   class OlmoeTopKRouter(Qwen2MoeTopKRouter):     pass   class OlmoeSparse...

[View in documentation](modular_olmoe.py_docs.md)

### `Optional`

Occurrences: 14

Context: ...ollections.abc import Callable from typing import Optional  import torch from torch import nn  from ...cache...

[View in documentation](modular_olmoe.py_docs.md)

### `OutputRecorder`

Occurrences: 2

Context: ...o_docstring, logging from ...utils.generic import OutputRecorder from ..gemma.modeling_gemma import GemmaMLP from ...

[View in documentation](modular_olmoe.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_olmoe.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch OLMoE model."""  from collections.abc import Call...

[View in documentation](modular_olmoe.py_docs.md)

### `Qwen2MoeTopKRouter`

Occurrences: 2

Context: ...lModel from ..qwen2_moe.modeling_qwen2_moe import Qwen2MoeTopKRouter from .configuration_olmoe import OlmoeConfig   lo...

[View in documentation](modular_olmoe.py_docs.md)

### `TransformersKwargs`

Occurrences: 3

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, logging from ...utils.generic im...

[View in documentation](modular_olmoe.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modular_olmoe.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modular_olmoe.py_docs.md)

### `__init__`

Occurrences: 12

Context: ...me__)   class OlmoeRMSNorm(LlamaRMSNorm):     def __init__(self, hidden_size, eps=1e-5):         super().__i...

[View in documentation](modular_olmoe.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ...,     LlamaRMSNorm,     LlamaRotaryEmbedding,     apply_rotary_pos_emb,     eager_attention_forward, ) from ..mixtral.mo...

[View in documentation](modular_olmoe.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...       dropout=0.0 if not self.training else self.attention_dropout,             scaling=self.scaling,             sl...

[View in documentation](modular_olmoe.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_olmoe.py_docs.md)

### `attention_mask`

Occurrences: 6

Context: ...dings: tuple[torch.Tensor, torch.Tensor],         attention_mask: Optional[torch.Tensor],         past_key_values:...

[View in documentation](modular_olmoe.py_docs.md)

### `attn_output`

Occurrences: 6

Context: ...CTIONS[self.config._attn_implementation]          attn_output, attn_weights = attention_interface(             ...

[View in documentation](modular_olmoe.py_docs.md)

### `attn_weights`

Occurrences: 2

Context: ...onfig._attn_implementation]          attn_output, attn_weights = attention_interface(             self,         ...

[View in documentation](modular_olmoe.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, logging from ...utils.generic import OutputRecor...

[View in documentation](modular_olmoe.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...del(PreTrainedModel):     config: OlmoeConfig     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modular_olmoe.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modular_olmoe.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...en_states: torch.Tensor) -> torch.Tensor:         batch_size, sequence_length, hidden_dim = hidden_states.shap...

[View in documentation](modular_olmoe.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modular_olmoe.py_docs.md)

### `cache_position`

Occurrences: 12

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_olmoe.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...ional  import torch from torch import nn  from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modular_olmoe.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...sition_ids = cache_position.unsqueeze(0)          causal_mask = create_causal_mask(  # diff with mixtral: no sl...

[View in documentation](modular_olmoe.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         'Hey, are you conscious? Can yo...

[View in documentation](modular_olmoe.py_docs.md)

### `clip_qkv`

Occurrences: 7

Context: ...elf.v_proj(hidden_states)          if self.config.clip_qkv is not None:  # Diff with llama             query...

[View in documentation](modular_olmoe.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...der the License. """PyTorch OLMoE model."""  from collections.abc import Callable from typing import Optional  impo...

[View in documentation](modular_olmoe.py_docs.md)

### `configuration_olmoe`

Occurrences: 1

Context: ...odeling_qwen2_moe import Qwen2MoeTopKRouter from .configuration_olmoe import OlmoeConfig   logger = logging.get_logger(...

[View in documentation](modular_olmoe.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...port GenerationMixin from ...masking_utils import create_causal_mask from ...modeling_outputs import MoeModelOutputWit...

[View in documentation](modular_olmoe.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...ary_emb(hidden_states, position_ids)          for decoder_layer in self.layers[: self.config.num_hidden_layers]: ...

[View in documentation](modular_olmoe.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...amaRotaryEmbedding,     apply_rotary_pos_emb,     eager_attention_forward, ) from ..mixtral.modeling_mixtral import Mixtral...

[View in documentation](modular_olmoe.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...g):         super().__init__(config)         self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modular_olmoe.py_docs.md)

### `final_hidden_states`

Occurrences: 2

Context: ...s, top_k_index = self.gate(hidden_states)         final_hidden_states = self.experts(hidden_states, top_k_index, top_k_...

[View in documentation](modular_olmoe.py_docs.md)

### `forward`

Occurrences: 5

Context: ...heads, eps=config.rms_norm_eps         )      def forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modular_olmoe.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...ForCausalLM          >>> model = OlmoeForCausalLM.from_pretrained("allenai/OLMoE-1B-7B-0924")         >>> tokenizer...

[View in documentation](modular_olmoe.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modular_olmoe.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ation_olmoe import OlmoeConfig   logger = logging.get_logger(__name__)   class OlmoeRMSNorm(LlamaRMSNorm):    ...

[View in documentation](modular_olmoe.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modular_olmoe.py_docs.md)

### `head_dim`

Occurrences: 1

Context: ...1]         hidden_shape = (*input_shape, -1, self.head_dim)          query_states = self.q_norm(self.q_proj(...

[View in documentation](modular_olmoe.py_docs.md)

### `hidden_dim`

Occurrences: 3

Context: ...orch.Tensor:         batch_size, sequence_length, hidden_dim = hidden_states.shape         hidden_states = hid...

[View in documentation](modular_olmoe.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modular_olmoe.py_docs.md)

### `hidden_size`

Occurrences: 10

Context: ...lmoeRMSNorm(LlamaRMSNorm):     def __init__(self, hidden_size, eps=1e-5):         super().__init__(hidden_size,...

[View in documentation](modular_olmoe.py_docs.md)

### `hidden_states`

Occurrences: 19

Context: ...        )      def forward(         self,         hidden_states: torch.Tensor,         position_embeddings: tuple...

[View in documentation](modular_olmoe.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...iding             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modular_olmoe.py_docs.md)

### `input_ids`

Occurrences: 6

Context: ...g=config)      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modular_olmoe.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ...lf.mlp = OlmoeSparseMoeBlock(config)         self.input_layernorm = OlmoeRMSNorm(config.hidden_size, eps=config.rms...

[View in documentation](modular_olmoe.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ....Tensor], Optional[tuple[torch.Tensor]]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modular_olmoe.py_docs.md)

### `inputs_embeds`

Occurrences: 9

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modular_olmoe.py_docs.md)

### `k_norm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.k_norm = OlmoeRMSNorm(             (config.hidden_size /...

[View in documentation](modular_olmoe.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...en_states))         key_states = self.k_norm(self.k_proj(hidden_states))         value_states = self.v_pro...

[View in documentation](modular_olmoe.py_docs.md)

### `key_states`

Occurrences: 9

Context: ...= self.q_norm(self.q_proj(hidden_states))         key_states = self.k_norm(self.k_proj(hidden_states))        ...

[View in documentation](modular_olmoe.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...stral is the output type, we need MoE             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modular_olmoe.py_docs.md)

### `layer_idx`

Occurrences: 9

Context: ...ion):     def __init__(self, config: OlmoeConfig, layer_idx: Optional[int] = None):         super().__init__(...

[View in documentation](modular_olmoe.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...lLM, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}      def __...

[View in documentation](modular_olmoe.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...masking_utils import create_causal_mask from ...modeling_output...

[View in documentation](modular_olmoe.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_i...

[View in documentation](modular_olmoe.py_docs.md)

### `modeling_gemma`

Occurrences: 1

Context: ....utils.generic import OutputRecorder from ..gemma.modeling_gemma import GemmaMLP from ..llama.modeling_llama impor...

[View in documentation](modular_olmoe.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ...gemma.modeling_gemma import GemmaMLP from ..llama.modeling_llama import (     LlamaAttention,     LlamaDecoderLaye...

[View in documentation](modular_olmoe.py_docs.md)

### `modeling_mixtral`

Occurrences: 1

Context: ...mb,     eager_attention_forward, ) from ..mixtral.modeling_mixtral import MixtralExperts, MixtralForCausalLM, Mixtra...

[View in documentation](modular_olmoe.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_outputs import MoeModelOutputWithPast from ...modeling_ut...

[View in documentation](modular_olmoe.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ing_outputs import MoeModelOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modular_olmoe.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...MSNorm(             (config.hidden_size // config.num_attention_heads) * config.num_key_value_heads, eps=config.rms_nor...

[View in documentation](modular_olmoe.py_docs.md)

### `num_experts`

Occurrences: 2

Context: ...     self.model = OlmoeModel(config)         self.num_experts = config.num_experts      def forward(self, **sup...

[View in documentation](modular_olmoe.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )         self.norm = OlmoeRMSNorm(conf...

[View in documentation](modular_olmoe.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...dden_size // config.num_attention_heads) * config.num_key_value_heads, eps=config.rms_norm_eps         )      def forwa...

[View in documentation](modular_olmoe.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...hape, -1).contiguous()         attn_output = self.o_proj(attn_output)         return attn_output, attn_wei...

[View in documentation](modular_olmoe.py_docs.md)

### `padding_idx`

Occurrences: 1

Context: ...dding(config.vocab_size, config.hidden_size, self.padding_idx)         self.layers = nn.ModuleList(            ...

[View in documentation](modular_olmoe.py_docs.md)

### `past_key_values`

Occurrences: 15

Context: ...  attention_mask: Optional[torch.Tensor],         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modular_olmoe.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modular_olmoe.py_docs.md)

### `position_embeddings`

Occurrences: 5

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modular_olmoe.py_docs.md)

### `position_ids`

Occurrences: 8

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_olmoe.py_docs.md)

### `post_attention_layernorm`

Occurrences: 1

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = OlmoeRMSNorm(config.hidden_size, eps=config.rms...

[View in documentation](modular_olmoe.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_olmoe.py_docs.md)

### `q_norm`

Occurrences: 2

Context: ... super().__init__(config, layer_idx)         self.q_norm = OlmoeRMSNorm(config.hidden_size, eps=config.rms...

[View in documentation](modular_olmoe.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...ead_dim)          query_states = self.q_norm(self.q_proj(hidden_states))         key_states = self.k_norm(...

[View in documentation](modular_olmoe.py_docs.md)

### `query_states`

Occurrences: 7

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_norm(self.q_proj(hidden_states))        ...

[View in documentation](modular_olmoe.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...lk to me?"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modular_olmoe.py_docs.md)

### `rms_norm_eps`

Occurrences: 5

Context: ...orm = OlmoeRMSNorm(config.hidden_size, eps=config.rms_norm_eps)         self.k_norm = OlmoeRMSNorm(             ...

[View in documentation](modular_olmoe.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.rotary_emb = OlmoeRotaryEmbedding(config=config)      def fo...

[View in documentation](modular_olmoe.py_docs.md)

### `router_logits`

Occurrences: 1

Context: ..._sdpa = True     _can_record_outputs = {         "router_logits": OutputRecorder(OlmoeTopKRouter, index=0),      ...

[View in documentation](modular_olmoe.py_docs.md)

### `self_attn`

Occurrences: 1

Context: ...elf.hidden_size = config.hidden_size         self.self_attn = OlmoeAttention(config=config, layer_idx=layer_i...

[View in documentation](modular_olmoe.py_docs.md)

### `sequence_length`

Occurrences: 3

Context: ...orch.Tensor) -> torch.Tensor:         batch_size, sequence_length, hidden_dim = hidden_states.shape         hidden_...

[View in documentation](modular_olmoe.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modular_olmoe.py_docs.md)

### `sliding_window`

Occurrences: 2

Context: ...ut,             scaling=self.scaling,             sliding_window=getattr(self.config, "sliding_window", None),  # ...

[View in documentation](modular_olmoe.py_docs.md)

### `super_kwargs`

Occurrences: 2

Context: ...rts = config.num_experts      def forward(self, **super_kwargs):         r"""         labels (`torch.LongTensor`...

[View in documentation](modular_olmoe.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...: OlmoeConfig     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = ["OlmoeDecoderLaye...

[View in documentation](modular_olmoe.py_docs.md)

### `top_k_index`

Occurrences: 2

Context: ...tates.view(-1, hidden_dim)         top_k_weights, top_k_index = self.gate(hidden_states)         final_hidden_s...

[View in documentation](modular_olmoe.py_docs.md)

### `top_k_weights`

Occurrences: 2

Context: ...ates = hidden_states.view(-1, hidden_dim)         top_k_weights, top_k_index = self.gate(hidden_states)         f...

[View in documentation](modular_olmoe.py_docs.md)

### `torch`

Occurrences: 21

Context: ...port Callable from typing import Optional  import torch from torch import nn  from ...cache_utils import ...

[View in documentation](modular_olmoe.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...     Example:          ```python         >>> from transformers import AutoTokenizer, OlmoeForCausalLM          >...

[View in documentation](modular_olmoe.py_docs.md)

### `typing`

Occurrences: 1

Context: ...el."""  from collections.abc import Callable from typing import Optional  import torch from torch import n...

[View in documentation](modular_olmoe.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...beds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None,         cache_position: O...

[View in documentation](modular_olmoe.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ..._proj(hidden_states))         value_states = self.v_proj(hidden_states)          if self.config.clip_qkv i...

[View in documentation](modular_olmoe.py_docs.md)

### `value_states`

Occurrences: 7

Context: ...= self.k_norm(self.k_proj(hidden_states))         value_states = self.v_proj(hidden_states)          if self.con...

[View in documentation](modular_olmoe.py_docs.md)

### `vocab_size`

Occurrences: 3

Context: ...)         self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_size, self.padding_idx)         se...

[View in documentation](modular_olmoe.py_docs.md)

