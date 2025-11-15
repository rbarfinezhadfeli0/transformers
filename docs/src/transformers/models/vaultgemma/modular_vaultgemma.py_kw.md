# Keywords: modular_vaultgemma.py

**File**: `src/transformers/models/vaultgemma/modular_vaultgemma.py`
**Keywords extracted**: 76

---

## Keyword Index

### `Cache`

Occurrences: 2

Context: ...ptional  import torch  from ...cache_utils import Cache from ...modeling_rope_utils import RopeParameters...

[View in documentation](modular_vaultgemma.py_docs.md)

### `FloatTensor`

Occurrences: 3

Context: ...r] = None,         **kwargs,     ) -> tuple[torch.FloatTensor, Optional[tuple[torch.FloatTensor, torch.FloatTen...

[View in documentation](modular_vaultgemma.py_docs.md)

### `Gemma2Attention`

Occurrences: 2

Context: ...Gemma2Config from ..gemma2.modeling_gemma2 import Gemma2Attention, Gemma2DecoderLayer, Gemma2ForCausalLM, Gemma2MLP...

[View in documentation](modular_vaultgemma.py_docs.md)

### `Gemma2Config`

Occurrences: 2

Context: ...ameters from ..gemma2.configuration_gemma2 import Gemma2Config from ..gemma2.modeling_gemma2 import Gemma2Attent...

[View in documentation](modular_vaultgemma.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 the HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modular_vaultgemma.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...sor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache]...

[View in documentation](modular_vaultgemma.py_docs.md)

### `Optional`

Occurrences: 32

Context: ...imitations under the License.  from typing import Optional  import torch  from ...cache_utils import Cache f...

[View in documentation](modular_vaultgemma.py_docs.md)

### `PreTrainedConfig`

Occurrences: 2

Context: ...emma-7b)     Configuration objects inherit from [`PreTrainedConfig`] and can be used to control the model outputs. R...

[View in documentation](modular_vaultgemma.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...s import Cache from ...modeling_rope_utils import RopeParameters from ..gemma2.configuration_gemma2 import Gemma2C...

[View in documentation](modular_vaultgemma.py_docs.md)

### `VaultGemma`

Occurrences: 5

Context: ...[`VaultGemmaModel`]. It is used to instantiate an VaultGemma     model according to the specified arguments, d...

[View in documentation](modular_vaultgemma.py_docs.md)

### `VaultGemmaAttention`

Occurrences: 1

Context: ... class VaultGemmaMLP(Gemma2MLP):     pass   class VaultGemmaAttention(Gemma2Attention):     """Multi-headed attention f...

[View in documentation](modular_vaultgemma.py_docs.md)

### `VaultGemmaConfig`

Occurrences: 5

Context: ...mma2ForCausalLM, Gemma2MLP, Gemma2RMSNorm   class VaultGemmaConfig(Gemma2Config):     r"""     This is the configura...

[View in documentation](modular_vaultgemma.py_docs.md)

### `VaultGemmaDecoderLayer`

Occurrences: 1

Context: ....__init__()         self.is_causal = True   class VaultGemmaDecoderLayer(Gemma2DecoderLayer):     def __init__(self, **sup...

[View in documentation](modular_vaultgemma.py_docs.md)

### `VaultGemmaForCausalLM`

Occurrences: 2

Context: ...lf_attn_weights,)          return outputs   class VaultGemmaForCausalLM(Gemma2ForCausalLM):     pass   __all__ = [     "V...

[View in documentation](modular_vaultgemma.py_docs.md)

### `VaultGemmaMLP`

Occurrences: 1

Context: ...aultGemmaRMSNorm(Gemma2RMSNorm):     pass   class VaultGemmaMLP(Gemma2MLP):     pass   class VaultGemmaAttention(...

[View in documentation](modular_vaultgemma.py_docs.md)

### `VaultGemmaModel`

Occurrences: 5

Context: ...iguration class to store the configuration of a [`VaultGemmaModel`]. It is used to instantiate an VaultGemma     mo...

[View in documentation](modular_vaultgemma.py_docs.md)

### `VaultGemmaPreTrainedModel`

Occurrences: 1

Context: ...salLM",     "VaultGemmaModel",  # noqa: F822     "VaultGemmaPreTrainedModel",  # noqa: F822 ] ...

[View in documentation](modular_vaultgemma.py_docs.md)

### `VaultGemmaRMSNorm`

Occurrences: 1

Context: ...     del self.use_bidirectional_attention   class VaultGemmaRMSNorm(Gemma2RMSNorm):     pass   class VaultGemmaMLP(Ge...

[View in documentation](modular_vaultgemma.py_docs.md)

### `__init__`

Occurrences: 6

Context: ... configuration = model.config     ```"""      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](modular_vaultgemma.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         attention_bias (`bool`, defaults to `False`, *optional*, default...

[View in documentation](modular_vaultgemma.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_vaultgemma.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ...dings: tuple[torch.Tensor, torch.Tensor],         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modular_vaultgemma.py_docs.md)

### `attn_logit_softcapping`

Occurrences: 4

Context: ... applying tanh softcapping on the logits.         attn_logit_softcapping (`float`, *optional*, defaults to 50.0):         ...

[View in documentation](modular_vaultgemma.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...o 1):             End of stream token id.         bos_token_id (`int`, *optional*, defaults to 2):             B...

[View in documentation](modular_vaultgemma.py_docs.md)

### `cache_position`

Occurrences: 3

Context: ...       use_cache: Optional[bool] = False,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_vaultgemma.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...rom typing import Optional  import torch  from ...cache_utils import Cache from ...modeling_rope_utils import R...

[View in documentation](modular_vaultgemma.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...ults to 0):             Padding token id.         eos_token_id (`int`, *optional*, defaults to 1):             E...

[View in documentation](modular_vaultgemma.py_docs.md)

### `final_logit_softcapping`

Occurrences: 4

Context: ...        Attention pattern for each layer.         final_logit_softcapping (`float`, *optional*, defaults to 30.0):         ...

[View in documentation](modular_vaultgemma.py_docs.md)

### `forward`

Occurrences: 1

Context: ...     del self.post_feedforward_layernorm      def forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modular_vaultgemma.py_docs.md)

### `gelu_pytorch_tanh`

Occurrences: 4

Context: ...n (`str` or `function`, *optional*, defaults to `"gelu_pytorch_tanh"`):             The non-linear activation functio...

[View in documentation](modular_vaultgemma.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...ult to             `num_attention_heads`.         head_dim (`int`, *optional*, defaults to 256):            ...

[View in documentation](modular_vaultgemma.py_docs.md)

### `hidden_activation`

Occurrences: 4

Context: ...            The attention head dimension.         hidden_activation (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](modular_vaultgemma.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...` passed when calling [`VaultGemmaModel`]         hidden_size (`int`, *optional*, defaults to 2304):           ...

[View in documentation](modular_vaultgemma.py_docs.md)

### `hidden_states`

Occurrences: 17

Context: ...layernorm      def forward(         self,         hidden_states: torch.Tensor,         position_embeddings: tuple...

[View in documentation](modular_vaultgemma.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... that this model might ever be used with.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](modular_vaultgemma.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ...dual = hidden_states         hidden_states = self.input_layernorm(hidden_states)         # Self Attention         h...

[View in documentation](modular_vaultgemma.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`VaultGemmaModel`]         ...

[View in documentation](modular_vaultgemma.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 9216):           ...

[View in documentation](modular_vaultgemma.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...dx: int):         super().__init__()         self.is_causal = True   class VaultGemmaDecoderLayer(Gemma2Decod...

[View in documentation](modular_vaultgemma.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, d...

[View in documentation](modular_vaultgemma.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...defaults to 4):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](modular_vaultgemma.py_docs.md)

### `layer_idx`

Occurrences: 1

Context: ...     def __init__(self, config: VaultGemmaConfig, layer_idx: int):         super().__init__()         self.is...

[View in documentation](modular_vaultgemma.py_docs.md)

### `layer_types`

Occurrences: 4

Context: .... This is the size of the sliding window.         layer_types (`list`, *optional*):             Attention patte...

[View in documentation](modular_vaultgemma.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion of the `"gelu"` activation function.         max_position_embeddings (`int`, *optional*, defaults to 8192):           ...

[View in documentation](modular_vaultgemma.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...t torch  from ...cache_utils import Cache from ...modeling_rope_utils import RopeParameters from ..gemma2.configuration...

[View in documentation](modular_vaultgemma.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...hidden layers in the Transformer decoder.         num_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](modular_vaultgemma.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 26):             ...

[View in documentation](modular_vaultgemma.py_docs.md)

### `num_key_value_heads`

Occurrences: 6

Context: ...tention layer in the Transformer decoder.         num_key_value_heads (`int`, *optional*, defaults to 4):             T...

[View in documentation](modular_vaultgemma.py_docs.md)

### `output_attentions`

Occurrences: 4

Context: ... past_key_values: Optional[Cache] = None,         output_attentions: Optional[bool] = False,         use_cache: Optio...

[View in documentation](modular_vaultgemma.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, defaults to 0):             P...

[View in documentation](modular_vaultgemma.py_docs.md)

### `past_key_values`

Occurrences: 3

Context: ...n_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache] = None,         output_attention...

[View in documentation](modular_vaultgemma.py_docs.md)

### `position_embeddings`

Occurrences: 3

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modular_vaultgemma.py_docs.md)

### `position_ids`

Occurrences: 3

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_vaultgemma.py_docs.md)

### `post_attention_layernorm`

Occurrences: 1

Context: ...super().__init__(**super_kwargs)         del self.post_attention_layernorm         del self.post_feedforward_layernorm      ...

[View in documentation](modular_vaultgemma.py_docs.md)

### `post_feedforward_layernorm`

Occurrences: 1

Context: ...el self.post_attention_layernorm         del self.post_feedforward_layernorm      def forward(         self,         hidden_st...

[View in documentation](modular_vaultgemma.py_docs.md)

### `pre_feedforward_layernorm`

Occurrences: 1

Context: ...dual = hidden_states         hidden_states = self.pre_feedforward_layernorm(hidden_states)         hidden_states = self.mlp(h...

[View in documentation](modular_vaultgemma.py_docs.md)

### `query_pre_attn_scalar`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         query_pre_attn_scalar (`float`, *optional*, defaults to 256):          ...

[View in documentation](modular_vaultgemma.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](modular_vaultgemma.py_docs.md)

### `rope_parameters`

Occurrences: 4

Context: ...         Whether to tie weight embeddings         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](modular_vaultgemma.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](modular_vaultgemma.py_docs.md)

### `self_attn`

Occurrences: 1

Context: ...n         hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidden_states,        ...

[View in documentation](modular_vaultgemma.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...)         # Self Attention         hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modular_vaultgemma.py_docs.md)

### `sliding_window`

Occurrences: 4

Context: ...aling factor used on the attention scores         sliding_window (`int`, *optional*, defaults to 4096):           ...

[View in documentation](modular_vaultgemma.py_docs.md)

### `super_kwargs`

Occurrences: 2

Context: ...yer(Gemma2DecoderLayer):     def __init__(self, **super_kwargs):         super().__init__(**super_kwargs)       ...

[View in documentation](modular_vaultgemma.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...            Beginning of stream token id.         tie_word_embeddings (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_vaultgemma.py_docs.md)

### `torch`

Occurrences: 10

Context: ...the License.  from typing import Optional  import torch  from ...cache_utils import Cache from ...modelin...

[View in documentation](modular_vaultgemma.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...the attention scores.      ```python     >>> from transformers import VaultGemmaModel, VaultGemmaConfig     >>> ...

[View in documentation](modular_vaultgemma.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](modular_vaultgemma.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from typing import Optional  import torch  from ...cache_util...

[View in documentation](modular_vaultgemma.py_docs.md)

### `use_bidirectional_attention`

Occurrences: 1

Context: ...            **kwargs,         )          del self.use_bidirectional_attention   class VaultGemmaRMSNorm(Gemma2RMSNorm):     pas...

[View in documentation](modular_vaultgemma.py_docs.md)

### `use_cache`

Occurrences: 7

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_vaultgemma.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 256000):         ...

[View in documentation](modular_vaultgemma.py_docs.md)

