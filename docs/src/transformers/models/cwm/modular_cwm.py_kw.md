# Keywords: modular_cwm.py

**File**: `src/transformers/models/cwm/modular_cwm.py`
**Keywords extracted**: 116

---

## Keyword Index

### `BaseModelOutputWithPast`

Occurrences: 2

Context: ...indow_causal_mask from ...modeling_outputs import BaseModelOutputWithPast from ...modeling_rope_utils import standardize_ro...

[View in documentation](modular_cwm.py_docs.md)

### `Cache`

Occurrences: 2

Context: ...ptional  import torch  from ...cache_utils import Cache, DynamicCache from ...configuration_utils import ...

[View in documentation](modular_cwm.py_docs.md)

### `CwmAttention`

Occurrences: 2

Context: ...Embedding(Qwen2RotaryEmbedding):     pass   class CwmAttention(Qwen2Attention):     def __init__(self, config: C...

[View in documentation](modular_cwm.py_docs.md)

### `CwmConfig`

Occurrences: 6

Context: ...g   logger = logging.get_logger(__name__)   class CwmConfig(LlamaConfig):     """     Configuration for Code ...

[View in documentation](modular_cwm.py_docs.md)

### `CwmDecoderLayer`

Occurrences: 2

Context: ..._value_heads * self.head_dim, bias=False)   class CwmDecoderLayer(LlamaDecoderLayer):     def __init__(self, config...

[View in documentation](modular_cwm.py_docs.md)

### `CwmForCausalLM`

Occurrences: 2

Context: ...ast_key_values=past_key_values,         )   class CwmForCausalLM(LlamaForCausalLM):     pass   __all__ = [     "Cw...

[View in documentation](modular_cwm.py_docs.md)

### `CwmModel`

Occurrences: 4

Context: ...eaved     sliding-window attention. Configures a `CwmModel`. Designed to yield a configuartion mirroring the...

[View in documentation](modular_cwm.py_docs.md)

### `CwmModelOutputWithPast`

Occurrences: 3

Context: ...inedModel(LlamaPreTrainedModel):     pass   class CwmModelOutputWithPast(BaseModelOutputWithPast):     pass   class CwmMod...

[View in documentation](modular_cwm.py_docs.md)

### `CwmPreTrainedModel`

Occurrences: 2

Context: ...ntion(config=config, layer_idx=layer_idx)   class CwmPreTrainedModel(LlamaPreTrainedModel):     pass   class CwmModelO...

[View in documentation](modular_cwm.py_docs.md)

### `CwmRotaryEmbedding`

Occurrences: 1

Context: ..._rope_params(self, rope_theta=rope_theta)   class CwmRotaryEmbedding(Qwen2RotaryEmbedding):     pass   class CwmAttent...

[View in documentation](modular_cwm.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...  import torch  from ...cache_utils import Cache, DynamicCache from ...configuration_utils import layer_type_val...

[View in documentation](modular_cwm.py_docs.md)

### `FloatTensor`

Occurrences: 1

Context: ...he] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         cache_position: Optional[torch.L...

[View in documentation](modular_cwm.py_docs.md)

### `LlamaConfig`

Occurrences: 2

Context: ..., logging from ..llama.configuration_llama import LlamaConfig from ..llama.modeling_llama import (     LlamaDec...

[View in documentation](modular_cwm.py_docs.md)

### `LlamaDecoderLayer`

Occurrences: 2

Context: ...maConfig from ..llama.modeling_llama import (     LlamaDecoderLayer,     LlamaForCausalLM,     LlamaModel,     LlamaP...

[View in documentation](modular_cwm.py_docs.md)

### `LlamaModel`

Occurrences: 2

Context: ...     LlamaDecoderLayer,     LlamaForCausalLM,     LlamaModel,     LlamaPreTrainedModel, ) from ..qwen2.modelin...

[View in documentation](modular_cwm.py_docs.md)

### `LlamaPreTrainedModel`

Occurrences: 2

Context: ...rLayer,     LlamaForCausalLM,     LlamaModel,     LlamaPreTrainedModel, ) from ..qwen2.modeling_qwen2 import Qwen2Attent...

[View in documentation](modular_cwm.py_docs.md)

### `LongTensor`

Occurrences: 3

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.T...

[View in documentation](modular_cwm.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...).__init__(config)         self.layers = torch.nn.ModuleList(             [CwmDecoderLayer(config, layer_idx) ...

[View in documentation](modular_cwm.py_docs.md)

### `Optional`

Occurrences: 11

Context: ...imitations under the License.  from typing import Optional  import torch  from ...cache_utils import Cache, ...

[View in documentation](modular_cwm.py_docs.md)

### `Qwen2Attention`

Occurrences: 2

Context: ...rainedModel, ) from ..qwen2.modeling_qwen2 import Qwen2Attention, Qwen2RotaryEmbedding   logger = logging.get_logg...

[View in documentation](modular_cwm.py_docs.md)

### `RopeParameters`

Occurrences: 1

Context: ...yers in the MLP layers.         rope_parameters (`RopeParameters`, *optional*):             Dictionary containing ...

[View in documentation](modular_cwm.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, logging from ..llama.configuration_llama import ...

[View in documentation](modular_cwm.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...rdize_rope_params from ...processing_utils import Unpack from ...utils import TransformersKwargs, logging ...

[View in documentation](modular_cwm.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modular_cwm.py_docs.md)

### `__init__`

Occurrences: 8

Context: ...pattern.     """      model_type = "cwm"      def __init__(         self,         vocab_size: int = 128256, ...

[View in documentation](modular_cwm.py_docs.md)

### `attention_bias`

Occurrences: 2

Context: ..._word_embeddings=tie_word_embeddings,             attention_bias=False,             attention_dropout=attention_dr...

[View in documentation](modular_cwm.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...         Whether to tie weight embeddings         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_cwm.py_docs.md)

### `attention_mask`

Occurrences: 5

Context: ...t_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modular_cwm.py_docs.md)

### `attention_type`

Occurrences: 2

Context: ...(config=config, layer_idx=layer_idx)         self.attention_type = config.layer_types[layer_idx]         self.self...

[View in documentation](modular_cwm.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...to set multiple *end-of-sequence* tokens.         bos_token_id (`int`, *optional*, defaults to 128000):         ...

[View in documentation](modular_cwm.py_docs.md)

### `cache_position`

Occurrences: 8

Context: ...beds: Optional[torch.FloatTensor] = None,         cache_position: Optional[torch.LongTensor] = None,         use_c...

[View in documentation](modular_cwm.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...rom typing import Optional  import torch  from ...cache_utils import Cache, DynamicCache from ...configuration_...

[View in documentation](modular_cwm.py_docs.md)

### `causal_mask_mapping`

Occurrences: 3

Context: ..._position.unsqueeze(0)          if not isinstance(causal_mask_mapping := attention_mask, dict):             mask_kwargs...

[View in documentation](modular_cwm.py_docs.md)

### `config`

Occurrences: 26

Context: ...sed by all models). Only             relevant if `config.is_decoder=True`.         pad_token_id (`int`, *o...

[View in documentation](modular_cwm.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...Past):     pass   class CwmModel(LlamaModel):     config_class = CwmConfig      def __init__(self, config: CwmCo...

[View in documentation](modular_cwm.py_docs.md)

### `configuration_llama`

Occurrences: 1

Context: ...s import TransformersKwargs, logging from ..llama.configuration_llama import LlamaConfig from ..llama.modeling_llama im...

[View in documentation](modular_cwm.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ......cache_utils import Cache, DynamicCache from ...configuration_utils import layer_type_validation from ...masking_util...

[View in documentation](modular_cwm.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...ayer_type_validation from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeli...

[View in documentation](modular_cwm.py_docs.md)

### `create_sliding_window_causal_mask`

Occurrences: 2

Context: ... from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modular_cwm.py_docs.md)

### `decoder_layer`

Occurrences: 3

Context: ...ary_emb(hidden_states, position_ids)          for decoder_layer in self.layers[: self.config.num_hidden_layers]: ...

[View in documentation](modular_cwm.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ...`):             Whether to use a bias in up_proj, down_proj and gate_proj layers in the MLP layers.         r...

[View in documentation](modular_cwm.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...e:             inputs_embeds: torch.Tensor = self.embed_tokens(input_ids)          if use_cache and past_key_val...

[View in documentation](modular_cwm.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...optional*):             Padding token id.         eos_token_id (`int` or `list[int]`, *optional*, defaults to `[...

[View in documentation](modular_cwm.py_docs.md)

### `forward`

Occurrences: 1

Context: ...nge(config.num_hidden_layers)]         )      def forward(         self,         input_ids: Optional[torch....

[View in documentation](modular_cwm.py_docs.md)

### `full_attention`

Occurrences: 4

Context: ...es for each layer. Each element should be either "full_attention" or "sliding_attention".             If not speci...

[View in documentation](modular_cwm.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...  Whether to use a bias in up_proj, down_proj and gate_proj layers in the MLP layers.         rope_parameters...

[View in documentation](modular_cwm.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ttention, Qwen2RotaryEmbedding   logger = logging.get_logger(__name__)   class CwmConfig(LlamaConfig):     """...

[View in documentation](modular_cwm.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modular_cwm.py_docs.md)

### `head_dim`

Occurrences: 7

Context: ...d, will default to `num_attention_heads`.         head_dim (`int`, *optional*, defaults to 128):            ...

[View in documentation](modular_cwm.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...            The attention head dimension.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](modular_cwm.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...uts_ids` passed when calling [`CwmModel`]         hidden_size (`int`, *optional*, defaults to 6144):           ...

[View in documentation](modular_cwm.py_docs.md)

### `hidden_states`

Occurrences: 7

Context: ...sk(**sliding_mask_kwargs),             }          hidden_states = inputs_embeds         position_embeddings = sel...

[View in documentation](modular_cwm.py_docs.md)

### `high_freq_factor`

Occurrences: 1

Context: ...                 "factor": 16.0,                 "high_freq_factor": 4.0,                 "low_freq_factor": 1.0,   ...

[View in documentation](modular_cwm.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...             lengths up to 131072 tokens.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](modular_cwm.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...          "config": self.config,                 "input_embeds": inputs_embeds,                 "attention_mask"...

[View in documentation](modular_cwm.py_docs.md)

### `input_ids`

Occurrences: 4

Context: ...        )      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modular_cwm.py_docs.md)

### `inputs_embeds`

Occurrences: 9

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         cach...

[View in documentation](modular_cwm.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`CwmModel`]         hidden_...

[View in documentation](modular_cwm.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...  Dimension of the hidden representations         intermediate_size (`int`, *optional*, defaults to 21504):          ...

[View in documentation](modular_cwm.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*): ...

[View in documentation](modular_cwm.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...n_heads * self.head_dim, bias=False)         self.k_proj = torch.nn.Linear(config.hidden_size, config.num_...

[View in documentation](modular_cwm.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...defaults to 8):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](modular_cwm.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...       return CwmModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modular_cwm.py_docs.md)

### `layer_idx`

Occurrences: 11

Context: ...ntion):     def __init__(self, config: CwmConfig, layer_idx: int):         super().__init__(config=config, la...

[View in documentation](modular_cwm.py_docs.md)

### `layer_type_validation`

Occurrences: 2

Context: ..., DynamicCache from ...configuration_utils import layer_type_validation from ...masking_utils import create_causal_mask, ...

[View in documentation](modular_cwm.py_docs.md)

### `layer_types`

Occurrences: 8

Context: ...    Sliding window attention window size.         layer_types (`List[str]`, *optional*):             List of la...

[View in documentation](modular_cwm.py_docs.md)

### `low_freq_factor`

Occurrences: 1

Context: ...        "high_freq_factor": 4.0,                 "low_freq_factor": 1.0,                 "original_max_position_emb...

[View in documentation](modular_cwm.py_docs.md)

### `mask_kwargs`

Occurrences: 3

Context: ...ask_mapping := attention_mask, dict):             mask_kwargs = {                 "config": self.config,       ...

[View in documentation](modular_cwm.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...ration_utils import layer_type_validation from ...masking_utils import create_causal_mask, create_sliding_window_...

[View in documentation](modular_cwm.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 131072):         ...

[View in documentation](modular_cwm.py_docs.md)

### `mlp_bias`

Occurrences: 4

Context: ...github.com/pytorch/pytorch/issues/76232).         mlp_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_cwm.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...ased on the provided window pattern.     """      model_type = "cwm"      def __init__(         self,         ...

[View in documentation](modular_cwm.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ...nfiguration_llama import LlamaConfig from ..llama.modeling_llama import (     LlamaDecoderLayer,     LlamaForCausa...

[View in documentation](modular_cwm.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...l_mask, create_sliding_window_causal_mask from ...modeling_outputs import BaseModelOutputWithPast from ...modeling_r...

[View in documentation](modular_cwm.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...ng_outputs import BaseModelOutputWithPast from ...modeling_rope_utils import standardize_rope_params from ...processing...

[View in documentation](modular_cwm.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ... hidden layers in the Transformer decoder         num_attention_heads (`int`, *optional*, defaults to 48):             ...

[View in documentation](modular_cwm.py_docs.md)

### `num_hidden_layers`

Occurrences: 8

Context: ...     Dimension of the MLP representations         num_hidden_layers (`int`, *optional*, defaults to 64):             ...

[View in documentation](modular_cwm.py_docs.md)

### `num_key_value_heads`

Occurrences: 6

Context: ...ttention layer in the Transformer decoder         num_key_value_heads (`int`, *optional*, defaults to 8):             T...

[View in documentation](modular_cwm.py_docs.md)

### `original_max_position_embeddings`

Occurrences: 1

Context: ...         "low_freq_factor": 1.0,                 "original_max_position_embeddings": 8192,                 "rope_type": "llama3",   ...

[View in documentation](modular_cwm.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*):             Padding token id...

[View in documentation](modular_cwm.py_docs.md)

### `past_key_values`

Occurrences: 11

Context: ...n_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache] = None,         inputs_embeds: O...

[View in documentation](modular_cwm.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modular_cwm.py_docs.md)

### `position_embeddings`

Occurrences: 3

Context: ... }          hidden_states = inputs_embeds         position_embeddings = self.rotary_emb(hidden_states, position_ids)   ...

[View in documentation](modular_cwm.py_docs.md)

### `position_ids`

Occurrences: 8

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_cwm.py_docs.md)

### `pretraining_tp`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         pretraining_tp (`int`, *optional*, defaults to 1):             T...

[View in documentation](modular_cwm.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...rope_utils import standardize_rope_params from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_cwm.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...(config=config, layer_idx=layer_idx)         self.q_proj = torch.nn.Linear(config.hidden_size, config.num_...

[View in documentation](modular_cwm.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](modular_cwm.py_docs.md)

### `rope_parameters`

Occurrences: 6

Context: ...j and gate_proj layers in the MLP layers.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](modular_cwm.py_docs.md)

### `rope_theta`

Occurrences: 6

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](modular_cwm.py_docs.md)

### `rope_type`

Occurrences: 1

Context: ..._max_position_embeddings": 8192,                 "rope_type": "llama3",             }          if layer_types...

[View in documentation](modular_cwm.py_docs.md)

### `rotary_emb`

Occurrences: 1

Context: ... inputs_embeds         position_embeddings = self.rotary_emb(hidden_states, position_ids)          for decoder...

[View in documentation](modular_cwm.py_docs.md)

### `self_attn`

Occurrences: 1

Context: ...type = config.layer_types[layer_idx]         self.self_attn = CwmAttention(config=config, layer_idx=layer_idx...

[View in documentation](modular_cwm.py_docs.md)

### `sliding_attention`

Occurrences: 4

Context: ...ach element should be either "full_attention" or "sliding_attention".             If not specified, will default to a...

[View in documentation](modular_cwm.py_docs.md)

### `sliding_mask_kwargs`

Occurrences: 2

Context: ...ion_ids": position_ids,             }             sliding_mask_kwargs = mask_kwargs.copy()              causal_mask_map...

[View in documentation](modular_cwm.py_docs.md)

### `sliding_window`

Occurrences: 5

Context: ...   with longer `max_position_embeddings`.         sliding_window (`int`, *optional*, defaults to 8192):           ...

[View in documentation](modular_cwm.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...OutputWithPast from ...modeling_rope_utils import standardize_rope_params from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_cwm.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ... id of the *beginning-of-sequence* token.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_cwm.py_docs.md)

### `torch`

Occurrences: 13

Context: ...the License.  from typing import Optional  import torch  from ...cache_utils import Cache, DynamicCache f...

[View in documentation](modular_cwm.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](modular_cwm.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from typing import Optional  import torch  from ...cache_util...

[View in documentation](modular_cwm.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ...to `False`):             Whether to use a bias in up_proj, down_proj and gate_proj layers in the MLP layers...

[View in documentation](modular_cwm.py_docs.md)

### `use_cache`

Occurrences: 6

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_cwm.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...e_heads * self.head_dim, bias=False)         self.v_proj = torch.nn.Linear(config.hidden_size, config.num_...

[View in documentation](modular_cwm.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...face.co/facebook/cwm-pretrain)      Args:         vocab_size (`int`, *optional*, defaults to 128256):         ...

[View in documentation](modular_cwm.py_docs.md)

### `window_pattern`

Occurrences: 2

Context: ...tention, others use sliding attention             window_pattern = 4             layer_types = [                 (...

[View in documentation](modular_cwm.py_docs.md)

