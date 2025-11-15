# Keywords: modular_gemma.py

**File**: `src/transformers/models/gemma/modular_gemma.py`
**Keywords extracted**: 169

---

## Keyword Index

### `AddedToken`

Occurrences: 9

Context: ...s import Unpack from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...utils import Transfo...

[View in documentation](modular_gemma.py_docs.md)

### `AttributeError`

Occurrences: 2

Context: ...)      def get_spm_processor(self):         raise AttributeError("Not needed for Gemma")      def unk_token_length...

[View in documentation](modular_gemma.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, GemmaForCausalLM          >>> model = GemmaForCa...

[View in documentation](modular_gemma.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 3

Context: ...reate_causal_mask from ...modeling_outputs import BaseModelOutputWithPast from ...modeling_rope_utils import RopeParameters...

[View in documentation](modular_gemma.py_docs.md)

### `Cache`

Occurrences: 2

Context: ...initialization as init from ...cache_utils import Cache, DynamicCache from ...configuration_utils import ...

[View in documentation](modular_gemma.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...ization as init from ...cache_utils import Cache, DynamicCache from ...configuration_utils import PreTrainedConf...

[View in documentation](modular_gemma.py_docs.md)

### `FloatTensor`

Occurrences: 1

Context: ...he] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None...

[View in documentation](modular_gemma.py_docs.md)

### `GemmaAttention`

Occurrences: 1

Context: ...Embedding(LlamaRotaryEmbedding):     pass   class GemmaAttention(LlamaAttention):     """Multi-headed attention fr...

[View in documentation](modular_gemma.py_docs.md)

### `GemmaConfig`

Occurrences: 5

Context: ..."   logger = logging.get_logger(__name__)   class GemmaConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](modular_gemma.py_docs.md)

### `GemmaForCausalLM`

Occurrences: 4

Context: ..._values if use_cache else None,         )   class GemmaForCausalLM(LlamaForCausalLM):     def forward(**super_kwargs...

[View in documentation](modular_gemma.py_docs.md)

### `GemmaForSequenceClassification`

Occurrences: 2

Context: ...   return super().forward(**super_kwargs)   class GemmaForSequenceClassification(LlamaForSequenceClassification):     pass   class...

[View in documentation](modular_gemma.py_docs.md)

### `GemmaForTokenClassification`

Occurrences: 2

Context: ...LlamaForSequenceClassification):     pass   class GemmaForTokenClassification(LlamaForTokenClassification):     pass   __all__ ...

[View in documentation](modular_gemma.py_docs.md)

### `GemmaMLP`

Occurrences: 1

Context: ...uple(self.weight.shape)}, eps={self.eps}"   class GemmaMLP(LlamaMLP):     def __init__(self, config):       ...

[View in documentation](modular_gemma.py_docs.md)

### `GemmaModel`

Occurrences: 6

Context: ...iguration class to store the configuration of a [`GemmaModel`]. It is used to instantiate an Gemma     model a...

[View in documentation](modular_gemma.py_docs.md)

### `GemmaPreTrainedModel`

Occurrences: 2

Context: ...ig, "use_bidirectional_attention", False)   class GemmaPreTrainedModel(LlamaPreTrainedModel):     @torch.no_grad()     d...

[View in documentation](modular_gemma.py_docs.md)

### `GemmaRMSNorm`

Occurrences: 1

Context: ...ent_sub_tokens)         return out_string   class GemmaRMSNorm(nn.Module):     def __init__(self, dim: int, eps:...

[View in documentation](modular_gemma.py_docs.md)

### `GemmaRotaryEmbedding`

Occurrences: 1

Context: ...diate_size, self.hidden_size, bias=False)   class GemmaRotaryEmbedding(LlamaRotaryEmbedding):     pass   class GemmaAtte...

[View in documentation](modular_gemma.py_docs.md)

### `GemmaTokenizer`

Occurrences: 2

Context: ...beddings,             **kwargs,         )   class GemmaTokenizer(LlamaTokenizer, PreTrainedTokenizer):     """    ...

[View in documentation](modular_gemma.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 Google Inc. HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](modular_gemma.py_docs.md)

### `LlamaAttention`

Occurrences: 2

Context: ... logging from ..llama.modeling_llama import (     LlamaAttention,     LlamaForCausalLM,     LlamaForSequenceClassi...

[View in documentation](modular_gemma.py_docs.md)

### `LlamaForSequenceClassification`

Occurrences: 2

Context: ...t (     LlamaAttention,     LlamaForCausalLM,     LlamaForSequenceClassification,     LlamaForTokenClassification,     LlamaMLP,  ...

[View in documentation](modular_gemma.py_docs.md)

### `LlamaForTokenClassification`

Occurrences: 2

Context: ...CausalLM,     LlamaForSequenceClassification,     LlamaForTokenClassification,     LlamaMLP,     LlamaModel,     LlamaPreTraine...

[View in documentation](modular_gemma.py_docs.md)

### `LlamaModel`

Occurrences: 2

Context: ...   LlamaForTokenClassification,     LlamaMLP,     LlamaModel,     LlamaPreTrainedModel,     LlamaRotaryEmbeddi...

[View in documentation](modular_gemma.py_docs.md)

### `LlamaPreTrainedModel`

Occurrences: 2

Context: ...Classification,     LlamaMLP,     LlamaModel,     LlamaPreTrainedModel,     LlamaRotaryEmbedding, ) from ..llama.tokeniz...

[View in documentation](modular_gemma.py_docs.md)

### `LlamaRotaryEmbedding`

Occurrences: 2

Context: ...LP,     LlamaModel,     LlamaPreTrainedModel,     LlamaRotaryEmbedding, ) from ..llama.tokenization_llama import LlamaTo...

[View in documentation](modular_gemma.py_docs.md)

### `LlamaTokenizer`

Occurrences: 2

Context: ...bedding, ) from ..llama.tokenization_llama import LlamaTokenizer   if TYPE_CHECKING:     from ...tokenization_util...

[View in documentation](modular_gemma.py_docs.md)

### `LongTensor`

Occurrences: 3

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.T...

[View in documentation](modular_gemma.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ..., DynamicCache from ...configuration_utils import PreTrainedConfig from ...masking_utils import create_causal_mask f...

[View in documentation](modular_gemma.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...dardize_rope_params from ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...to...

[View in documentation](modular_gemma.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 5

Context: ...ack from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...utils import TransformersKwargs, logging ...

[View in documentation](modular_gemma.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...OutputWithPast from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](modular_gemma.py_docs.md)

### `SentencePiece`

Occurrences: 1

Context: ...__()` method. The [Python wrapper for             SentencePiece](https://github.com/google/sentencepiece/tree/mas...

[View in documentation](modular_gemma.py_docs.md)

### `SentencePieceProcessor`

Occurrences: 2

Context: ..., *optional*):             Will be passed to the `SentencePieceProcessor.__init__()` method. The [Python wrapper for      ...

[View in documentation](modular_gemma.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...limitations under the License. from typing import TYPE_CHECKING, Any, Optional  import sentencepiece as spm impor...

[View in documentation](modular_gemma.py_docs.md)

### `TextInput`

Occurrences: 4

Context: ...CKING:     from ...tokenization_utils_base import TextInput  VOCAB_FILES_NAMES = {"vocab_file": "tokenizer.mo...

[View in documentation](modular_gemma.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...edToken, PreTrainedTokenizer from ...utils import TransformersKwargs, logging from ..llama.modeling_llama import (    ...

[View in documentation](modular_gemma.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...t PreTrainedModel from ...processing_utils import Unpack from ...tokenization_utils import AddedToken, Pre...

[View in documentation](modular_gemma.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modular_gemma.py_docs.md)

### `__init__`

Occurrences: 11

Context: ...dden_states"], ["hidden_states"]),     }      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](modular_gemma.py_docs.md)

### `_decode`

Occurrences: 1

Context: ...self.sp_model.encode(text, out_type=str)      def _decode(         self,         token_ids: list[int],     ...

[View in documentation](modular_gemma.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...amaPreTrainedModel):     @torch.no_grad()     def _init_weights(self, module):         PreTrainedModel._init_weig...

[View in documentation](modular_gemma.py_docs.md)

### `_norm`

Occurrences: 2

Context: ....weight = nn.Parameter(torch.zeros(dim))      def _norm(self, x):         return x * torch.rsqrt(x.pow(2)...

[View in documentation](modular_gemma.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ...Tokenizer.tokenize(self, text, **kwargs)      def _tokenize(self, text, **kwargs):         """         Args: ...

[View in documentation](modular_gemma.py_docs.md)

### `add_bos_token`

Occurrences: 6

Context: ...perations for               BPE-dropout.          add_bos_token (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_gemma.py_docs.md)

### `add_eos_token`

Occurrences: 6

Context: ...an `bos_token` at the start of sequences.         add_eos_token (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_gemma.py_docs.md)

### `all_special_ids`

Occurrences: 1

Context: ...           if skip_special_tokens and ids in self.all_special_ids:                 continue             if ids in s...

[View in documentation](modular_gemma.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         attention_bias (`bool`, defaults to `False`, *optional*, default...

[View in documentation](modular_gemma.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_gemma.py_docs.md)

### `attention_mask`

Occurrences: 6

Context: ..._embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "norm": (["hidden_...

[View in documentation](modular_gemma.py_docs.md)

### `base_model_pp_plan`

Occurrences: 1

Context: ...   "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inp...

[View in documentation](modular_gemma.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise...

[View in documentation](modular_gemma.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modular_gemma.py_docs.md)

### `bos_token`

Occurrences: 9

Context: ...set to be this             token instead.         bos_token (`str` or `tokenizers.AddedToken`, *optional*, de...

[View in documentation](modular_gemma.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...o 1):             End of stream token id.         bos_token_id (`int`, *optional*, defaults to 2):             B...

[View in documentation](modular_gemma.py_docs.md)

### `cache_position`

Occurrences: 8

Context: ...        use_cache: Optional[bool] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_gemma.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...n  from ... import initialization as init from ...cache_utils import Cache, DynamicCache from ...configuration_...

[View in documentation](modular_gemma.py_docs.md)

### `causal_mask_mapping`

Occurrences: 3

Context: ...ared by e.g. `generate`         if not isinstance(causal_mask_mapping := attention_mask, dict):             causal_mask...

[View in documentation](modular_gemma.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 5

Context: ...d an `eos_token` at the end of sequences.         clean_up_tokenization_spaces (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_gemma.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ......cache_utils import Cache, DynamicCache from ...configuration_utils import PreTrainedConfig from ...masking_utils imp...

[View in documentation](modular_gemma.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ...sub_texts.replace(SPIECE_UNDERLINE, " ")      def convert_tokens_to_string(self, tokens):         """Converts a sequence of ...

[View in documentation](modular_gemma.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...ort PreTrainedConfig from ...masking_utils import create_causal_mask from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modular_gemma.py_docs.md)

### `current_sub_text`

Occurrences: 7

Context: ...rgs,     ) -> str:         sub_texts = []         current_sub_text = []         for ids in token_ids:             if...

[View in documentation](modular_gemma.py_docs.md)

### `current_sub_tokens`

Occurrences: 5

Context: ...of tokens (string) in a single string."""         current_sub_tokens = []         out_string = ""         for token in...

[View in documentation](modular_gemma.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ..._states = hidden_states * normalizer          for decoder_layer in self.layers[: self.config.num_hidden_layers]: ...

[View in documentation](modular_gemma.py_docs.md)

### `down_proj`

Occurrences: 2

Context: ....*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {    ...

[View in documentation](modular_gemma.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...wwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "la...

[View in documentation](modular_gemma.py_docs.md)

### `enable_sampling`

Occurrences: 1

Context: ...other things,             to set:              - `enable_sampling`: Enable subword regularization.             - `n...

[View in documentation](modular_gemma.py_docs.md)

### `eos_token`

Occurrences: 9

Context: ... Can be used a sequence classifier token.         eos_token (`str` or `tokenizers.AddedToken`, *optional*, de...

[View in documentation](modular_gemma.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...ults to 0):             Padding token id.         eos_token_id (`int`, *optional*, defaults to 1):             E...

[View in documentation](modular_gemma.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...loat())         return output.type_as(x)      def extra_repr(self):         return f"{tuple(self.weight.shape)...

[View in documentation](modular_gemma.py_docs.md)

### `forward`

Occurrences: 5

Context: ...he all hypothesis (lattice)                 using forward-filtering-and-backward-sampling algorithm.       ...

[View in documentation](modular_gemma.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...ForCausalLM          >>> model = GemmaForCausalLM.from_pretrained("google/gemma-7b")         >>> tokenizer = AutoTo...

[View in documentation](modular_gemma.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...lf_attn.o_proj": "rowwise",         "layers.*.mlp.gate_proj": "colwise",         "layers.*.mlp.up_proj": "col...

[View in documentation](modular_gemma.py_docs.md)

### `gelu_pytorch_tanh`

Occurrences: 2

Context: ...t (`str` or `function`, *optional*, defaults to `"gelu_pytorch_tanh"`):             The legacy activation function. I...

[View in documentation](modular_gemma.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modular_gemma.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...odel"}  SPIECE_UNDERLINE = "▁"   logger = logging.get_logger(__name__)   class GemmaConfig(PreTrainedConfig): ...

[View in documentation](modular_gemma.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modular_gemma.py_docs.md)

### `get_spm_processor`

Occurrences: 1

Context: ..._tokens,             **kwargs,         )      def get_spm_processor(self):         raise AttributeError("Not needed f...

[View in documentation](modular_gemma.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...ult to             `num_attention_heads`.         head_dim (`int`, *optional*, defaults to 256):            ...

[View in documentation](modular_gemma.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...            The attention head dimension.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](modular_gemma.py_docs.md)

### `hidden_activation`

Occurrences: 1

Context: ...cy activation function. It is overwritten by the `hidden_activation`.         max_position_embeddings (`int`, *option...

[View in documentation](modular_gemma.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...s_ids` passed when calling [`GemmaModel`]         hidden_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](modular_gemma.py_docs.md)

### `hidden_states`

Occurrences: 14

Context: ...t_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         ...

[View in documentation](modular_gemma.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...cache_utils import Cache, Dynamic...

[View in documentation](modular_gemma.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... that this model might ever be used with.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](modular_gemma.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...              config=self.config,                 input_embeds=inputs_embeds,                 attention_mask=att...

[View in documentation](modular_gemma.py_docs.md)

### `input_ids`

Occurrences: 6

Context: ...base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidde...

[View in documentation](modular_gemma.py_docs.md)

### `inputs_embeds`

Occurrences: 10

Context: ...lan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attenti...

[View in documentation](modular_gemma.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`GemmaModel`]         hidde...

[View in documentation](modular_gemma.py_docs.md)

### `intermediate_size`

Occurrences: 7

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 24576):          ...

[View in documentation](modular_gemma.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...dx: int):         super().__init__()         self.is_causal = not getattr(config, "use_bidirectional_attentio...

[View in documentation](modular_gemma.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, d...

[View in documentation](modular_gemma.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...n.q_proj": "colwise",         "layers.*.self_attn.k_proj": "colwise",         "layers.*.self_attn.v_proj":...

[View in documentation](modular_gemma.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...efaults to 16):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](modular_gemma.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...l.config     ```"""      model_type = "gemma"     keys_to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = { ...

[View in documentation](modular_gemma.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modular_gemma.py_docs.md)

### `layer_idx`

Occurrences: 1

Context: ...r"""      def __init__(self, config: GemmaConfig, layer_idx: int):         super().__init__()         self.is...

[View in documentation](modular_gemma.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...masking_utils import create_causal_mask from ...modeling_output...

[View in documentation](modular_gemma.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_i...

[View in documentation](modular_gemma.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...s overwritten by the `hidden_activation`.         max_position_embeddings (`int`, *optional*, defaults to 8192):           ...

[View in documentation](modular_gemma.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "gemma"     keys_to_ignore_at_inference = ["pas...

[View in documentation](modular_gemma.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ...s import TransformersKwargs, logging from ..llama.modeling_llama import (     LlamaAttention,     LlamaForCausalLM...

[View in documentation](modular_gemma.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_outputs import BaseModelOutputWithPast from ...modeling_r...

[View in documentation](modular_gemma.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...ng_outputs import BaseModelOutputWithPast from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](modular_gemma.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...onfig_validation, standardize_rope_params from ...modeling_utils import PreTrainedModel from ...processing_utils i...

[View in documentation](modular_gemma.py_docs.md)

### `nbest_size`

Occurrences: 6

Context: ...g`: Enable subword regularization.             - `nbest_size`: Sampling parameters for unigram. Invalid for BP...

[View in documentation](modular_gemma.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...PreTrainedModel(LlamaPreTrainedModel):     @torch.no_grad()     def _init_weights(self, module):         Pr...

[View in documentation](modular_gemma.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...hidden layers in the Transformer decoder.         num_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](modular_gemma.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 28):             ...

[View in documentation](modular_gemma.py_docs.md)

### `num_key_value_heads`

Occurrences: 6

Context: ...tention layer in the Transformer decoder.         num_key_value_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](modular_gemma.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...n.v_proj": "colwise",         "layers.*.self_attn.o_proj": "rowwise",         "layers.*.mlp.gate_proj": "c...

[View in documentation](modular_gemma.py_docs.md)

### `out_string`

Occurrences: 4

Context: ...tring."""         current_sub_tokens = []         out_string = ""         for token in tokens:             # m...

[View in documentation](modular_gemma.py_docs.md)

### `out_type`

Occurrences: 1

Context: ...    """         return self.sp_model.encode(text, out_type=str)      def _decode(         self,         toke...

[View in documentation](modular_gemma.py_docs.md)

### `pad_token`

Occurrences: 8

Context: ...):             The end of sequence token.         pad_token (`str` or `tokenizers.AddedToken`, *optional*, de...

[View in documentation](modular_gemma.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, defaults to 0):             P...

[View in documentation](modular_gemma.py_docs.md)

### `past_key_values`

Occurrences: 12

Context: ...ype = "gemma"     keys_to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = {         "layers.*.se...

[View in documentation](modular_gemma.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modular_gemma.py_docs.md)

### `position_embeddings`

Occurrences: 3

Context: ...ons         hidden_states = inputs_embeds         position_embeddings = self.rotary_emb(hidden_states, position_ids=pos...

[View in documentation](modular_gemma.py_docs.md)

### `position_ids`

Occurrences: 9

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_gemma.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...tokenization_utils import A...

[View in documentation](modular_gemma.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k_proj":...

[View in documentation](modular_gemma.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...ondiment?"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modular_gemma.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](modular_gemma.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...modeling_utils i...

[View in documentation](modular_gemma.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...         Whether to tie weight embeddings         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](modular_gemma.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...use_bidirectional_attention         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](modular_gemma.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](modular_gemma.py_docs.md)

### `rotary_emb`

Occurrences: 1

Context: ... inputs_embeds         position_embeddings = self.rotary_emb(hidden_states, position_ids=position_ids)        ...

[View in documentation](modular_gemma.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...es"]     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k...

[View in documentation](modular_gemma.py_docs.md)

### `sentencepiece`

Occurrences: 3

Context: ...yping import TYPE_CHECKING, Any, Optional  import sentencepiece as spm import torch from torch import nn  from .....

[View in documentation](modular_gemma.py_docs.md)

### `skip_special_tokens`

Occurrences: 3

Context: ...      self,         token_ids: list[int],         skip_special_tokens: bool = False,         spaces_between_special_tok...

[View in documentation](modular_gemma.py_docs.md)

### `sp_model`

Occurrences: 7

Context: ...m_prompt = use_default_system_prompt         self.sp_model = spm.SentencePieceProcessor(**self.sp_model_kwar...

[View in documentation](modular_gemma.py_docs.md)

### `sp_model_kwargs`

Occurrences: 8

Context: ...attention mechanisms or loss computation.         sp_model_kwargs (`dict[str, Any]`, `Optional`, *optional*):      ...

[View in documentation](modular_gemma.py_docs.md)

### `spaces_between_special_tokens`

Occurrences: 6

Context: ...t system prompt for Gemma should be used.         spaces_between_special_tokens (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_gemma.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modular_gemma.py_docs.md)

### `sub_texts`

Occurrences: 9

Context: ... = False,         **kwargs,     ) -> str:         sub_texts = []         current_sub_text = []         for id...

[View in documentation](modular_gemma.py_docs.md)

### `super_kwargs`

Occurrences: 2

Context: ...aForCausalLM(LlamaForCausalLM):     def forward(**super_kwargs):         r"""         Example:          ```pytho...

[View in documentation](modular_gemma.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...            Beginning of stream token id.         tie_word_embeddings (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_gemma.py_docs.md)

### `token_ids`

Occurrences: 2

Context: ...type=str)      def _decode(         self,         token_ids: list[int],         skip_special_tokens: bool = F...

[View in documentation](modular_gemma.py_docs.md)

### `tokenization_llama`

Occurrences: 1

Context: ...edModel,     LlamaRotaryEmbedding, ) from ..llama.tokenization_llama import LlamaTokenizer   if TYPE_CHECKING:     fro...

[View in documentation](modular_gemma.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...el from ...processing_utils import Unpack from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...ut...

[View in documentation](modular_gemma.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...rt LlamaTokenizer   if TYPE_CHECKING:     from ...tokenization_utils_base import TextInput  VOCAB_FILES_NAMES = {"vocab_fil...

[View in documentation](modular_gemma.py_docs.md)

### `tokenize`

Occurrences: 2

Context: ...e AttributeError("Not needed for Gemma")      def tokenize(self, text: "TextInput", **kwargs) -> list[str]: ...

[View in documentation](modular_gemma.py_docs.md)

### `torch`

Occurrences: 12

Context: ...Any, Optional  import sentencepiece as spm import torch from torch import nn  from ... import initializat...

[View in documentation](modular_gemma.py_docs.md)

### `transformers`

Occurrences: 4

Context: ... using a causal mask.      ```python     >>> from transformers import GemmaModel, GemmaConfig     >>> # Initiali...

[View in documentation](modular_gemma.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](modular_gemma.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...(1.0 + self.weight.float())         return output.type_as(x)      def extra_repr(self):         return f"{t...

[View in documentation](modular_gemma.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import TYPE_CHECKING, Any, Optional  import sente...

[View in documentation](modular_gemma.py_docs.md)

### `unk_token`

Occurrences: 8

Context: ...             Path to the vocabulary file.         unk_token (`str` or `tokenizers.AddedToken`, *optional*, de...

[View in documentation](modular_gemma.py_docs.md)

### `unk_token_length`

Occurrences: 1

Context: ...e AttributeError("Not needed for Gemma")      def unk_token_length(self):         raise AttributeError("Not needed f...

[View in documentation](modular_gemma.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ....mlp.gate_proj": "colwise",         "layers.*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "r...

[View in documentation](modular_gemma.py_docs.md)

### `use_bidirectional_attention`

Occurrences: 5

Context: ...ut ratio for the attention probabilities.         use_bidirectional_attention (`bool`, *optional*):             If True, the mo...

[View in documentation](modular_gemma.py_docs.md)

### `use_cache`

Occurrences: 9

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_gemma.py_docs.md)

### `use_default_system_prompt`

Occurrences: 6

Context: ... artifacts like             extra spaces.         use_default_system_prompt (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_gemma.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...n.k_proj": "colwise",         "layers.*.self_attn.v_proj": "colwise",         "layers.*.self_attn.o_proj":...

[View in documentation](modular_gemma.py_docs.md)

### `vocab_file`

Occurrences: 6

Context: ...tils_base import TextInput  VOCAB_FILES_NAMES = {"vocab_file": "tokenizer.model"}  SPIECE_UNDERLINE = "▁"   lo...

[View in documentation](modular_gemma.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 256000):         ...

[View in documentation](modular_gemma.py_docs.md)

