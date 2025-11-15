# Keywords: modeling_moshi.py

**File**: `src/transformers/models/moshi/modeling_moshi.py`
**Keywords extracted**: 412

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, S...

[View in documentation](modeling_moshi.py_docs.md)

### `AttentionMaskConverter`

Occurrences: 5

Context: ...tionMixin from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_flash_attention_utils import fla...

[View in documentation](modeling_moshi.py_docs.md)

### `AutoModel`

Occurrences: 2

Context: ...ailable, logging from ..auto.modeling_auto import AutoModel from .configuration_moshi import MoshiConfig, Mos...

[View in documentation](modeling_moshi.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...                  Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_moshi.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 4

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWithPast, ModelOutput, Seq2SeqLMOu...

[View in documentation](modeling_moshi.py_docs.md)

### `BlockMask`

Occurrences: 3

Context: ...    from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_attention import m...

[View in documentation](modeling_moshi.py_docs.md)

### `BoolTensor`

Occurrences: 2

Context: ...r] = None,         attention_mask: Optional[torch.BoolTensor] = None,         past_key_values: Optional[Cache]...

[View in documentation](modeling_moshi.py_docs.md)

### `Cache`

Occurrences: 29

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, StaticCache from ...generation imp...

[View in documentation](modeling_moshi.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...odel."""  import math from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_moshi.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 2

Context: ... torch import torch.nn as nn from torch.nn import CrossEntropyLoss  from ... import initialization as init from ...a...

[View in documentation](modeling_moshi.py_docs.md)

### `DynamicCache`

Occurrences: 5

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, StaticCache from ...generation import Generation...

[View in documentation](modeling_moshi.py_docs.md)

### `FloatTensor`

Occurrences: 59

Context: ... the `eos_token_id`.     sequences_scores (`torch.FloatTensor` of shape `(batch_size*num_return_sequences)`, *o...

[View in documentation](modeling_moshi.py_docs.md)

### `GenerationConfig`

Occurrences: 3

Context: ...namicCache, StaticCache from ...generation import GenerationConfig, GenerationMixin from ...modeling_attn_mask_utils...

[View in documentation](modeling_moshi.py_docs.md)

### `GenerationMixin`

Occurrences: 5

Context: ...Cache from ...generation import GenerationConfig, GenerationMixin from ...modeling_attn_mask_utils import Attention...

[View in documentation](modeling_moshi.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ash_attn_available from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_moshi.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 Kyutai and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_moshi.py_docs.md)

### `LayerNorms`

Occurrences: 1

Context: ... & inference so it is recommended to not cast the LayerNorms         # in fp32. (MoshiRMSNorm handles it corre...

[View in documentation](modeling_moshi.py_docs.md)

### `LlamaRotaryEmbedding`

Occurrences: 1

Context: ...ied from transformers.models.llama.modeling_llama.LlamaRotaryEmbedding with Llama->Moshi class MoshiRotaryEmbedding(nn.M...

[View in documentation](modeling_moshi.py_docs.md)

### `LongTensor`

Occurrences: 48

Context: ...odelOutput):     r"""     audio_sequences (`torch.LongTensor` of shape `(batch_size*num_return_sequences, 1, s...

[View in documentation](modeling_moshi.py_docs.md)

### `MimiSdpaAttention`

Occurrences: 1

Context: ...opied from transformers.models.mimi.modeling_mimi.MimiSdpaAttention with Mimi->Moshi class MoshiSdpaAttention(MoshiAt...

[View in documentation](modeling_moshi.py_docs.md)

### `MimiTransformerLayer`

Occurrences: 1

Context: ...ue     _no_split_modules = ["MoshiDecoderLayer", "MimiTransformerLayer"]     _supports_flash_attn = True     _supports_s...

[View in documentation](modeling_moshi.py_docs.md)

### `ModelOutput`

Occurrences: 7

Context: ... BaseModelOutputWithPast, CausalLMOutputWithPast, ModelOutput, Seq2SeqLMOutput from ...modeling_rope_utils impo...

[View in documentation](modeling_moshi.py_docs.md)

### `ModuleList`

Occurrences: 4

Context: ...ever used as input         self.embed_tokens = nn.ModuleList(             [nn.Embedding(config.audio_vocab_siz...

[View in documentation](modeling_moshi.py_docs.md)

### `MoshiAttention`

Occurrences: 7

Context: ..._key_value_heads * n_rep, slen, head_dim)   class MoshiAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_moshi.py_docs.md)

### `MoshiAttention.forward`

Occurrences: 1

Context: ...dapt to     SDPA API.     """      # Adapted from MoshiAttention.forward     def forward(         self,         hidden_sta...

[View in documentation](modeling_moshi.py_docs.md)

### `MoshiCausalLMOutputWithPast`

Occurrences: 3

Context: ..."     `MoshiForCausalLM` outputs.     """ ) class MoshiCausalLMOutputWithPast(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_moshi.py_docs.md)

### `MoshiConditionalGenerationGenerateOutput`

Occurrences: 4

Context: ...ConditionalGeneration.generate`].     """ ) class MoshiConditionalGenerationGenerateOutput(ModelOutput):     r"""     audio_sequences (`torc...

[View in documentation](modeling_moshi.py_docs.md)

### `MoshiConditionalGenerationOutputWithPast`

Occurrences: 2

Context: ...orConditionalGeneration` outputs.     """ ) class MoshiConditionalGenerationOutputWithPast(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_moshi.py_docs.md)

### `MoshiConfig`

Occurrences: 12

Context: ...import AutoModel from .configuration_moshi import MoshiConfig, MoshiDepthConfig   if is_flash_attn_available():...

[View in documentation](modeling_moshi.py_docs.md)

### `MoshiDecoderLayer`

Occurrences: 4

Context: ...ntion2,     "sdpa": MoshiSdpaAttention, }   class MoshiDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_moshi.py_docs.md)

### `MoshiDepthConfig`

Occurrences: 5

Context: ...del from .configuration_moshi import MoshiConfig, MoshiDepthConfig   if is_flash_attn_available():     from ...model...

[View in documentation](modeling_moshi.py_docs.md)

### `MoshiDepthDecoder`

Occurrences: 2

Context: ...:             init.normal_(module.weight)   class MoshiDepthDecoder(MoshiPreTrainedModel, GenerationMixin):     """  ...

[View in documentation](modeling_moshi.py_docs.md)

### `MoshiFlashAttention2`

Occurrences: 2

Context: ...on2 with Gemma->Moshi # TODO cyril: modular class MoshiFlashAttention2(MoshiAttention):     """     Moshi flash attentio...

[View in documentation](modeling_moshi.py_docs.md)

### `MoshiFlexibleLinear`

Occurrences: 8

Context: ...uple(self.weight.shape)}, eps={self.eps}"   class MoshiFlexibleLinear(nn.Module):     def __init__(self, input_size, ou...

[View in documentation](modeling_moshi.py_docs.md)

### `MoshiForCausalLM`

Occurrences: 6

Context: ...aclass @auto_docstring(     custom_intro="""     `MoshiForCausalLM` outputs.     """ ) class MoshiCausalLMOutputWith...

[View in documentation](modeling_moshi.py_docs.md)

### `MoshiForConditionalConditionalGeneration`

Occurrences: 1

Context: ..._docstring(     custom_intro="""     Outputs of [`MoshiForConditionalConditionalGeneration.generate`].     """ ) class MoshiConditionalGener...

[View in documentation](modeling_moshi.py_docs.md)

### `MoshiForConditionalGeneration`

Occurrences: 15

Context: ...aclass @auto_docstring(     custom_intro="""     `MoshiForConditionalGeneration` outputs.     """ ) class MoshiConditionalGenerat...

[View in documentation](modeling_moshi.py_docs.md)

### `MoshiGatingMLP`

Occurrences: 2

Context: ...alf(k) * sin)     return q_embed, k_embed   class MoshiGatingMLP(nn.Module):     def __init__(self, config, use_fl...

[View in documentation](modeling_moshi.py_docs.md)

### `MoshiLinear`

Occurrences: 5

Context: ... output_size)         return x.squeeze(2)   class MoshiLinear(nn.Module):     def __init__(self, input_dim, out...

[View in documentation](modeling_moshi.py_docs.md)

### `MoshiModel`

Occurrences: 3

Context: ...       return causal_mask   @auto_docstring class MoshiModel(MoshiPreTrainedModel):     def __init__(self, con...

[View in documentation](modeling_moshi.py_docs.md)

### `MoshiPreTrainedModel`

Occurrences: 6

Context: ...)          return outputs   @auto_docstring class MoshiPreTrainedModel(PreTrainedModel):     config: MoshiConfig     bas...

[View in documentation](modeling_moshi.py_docs.md)

### `MoshiRMSNorm`

Occurrences: 5

Context: ...deling_gemma.GemmaRMSNorm with Gemma->Moshi class MoshiRMSNorm(nn.Module):     def __init__(self, dim: int, eps:...

[View in documentation](modeling_moshi.py_docs.md)

### `MoshiRotaryEmbedding`

Occurrences: 2

Context: ...lama.LlamaRotaryEmbedding with Llama->Moshi class MoshiRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_moshi.py_docs.md)

### `MoshiSdpaAttention`

Occurrences: 2

Context: ...ing_mimi.MimiSdpaAttention with Mimi->Moshi class MoshiSdpaAttention(MoshiAttention):     """     Moshi attention modu...

[View in documentation](modeling_moshi.py_docs.md)

### `MoshiTransformerLayer`

Occurrences: 1

Context: ...nfig.num_hidden_layers* layers. Each layer is a [`MoshiTransformerLayer`]      Args:         config: MoshiConfig     """ ...

[View in documentation](modeling_moshi.py_docs.md)

### `MoshiUnconditionalInput`

Occurrences: 2

Context: ..., ...]] = None   @dataclass @auto_docstring class MoshiUnconditionalInput(ModelOutput):     r"""     input_ids (`torch.Tens...

[View in documentation](modeling_moshi.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_moshi.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...dynamic_rope_update from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, is_torch_fle...

[View in documentation](modeling_moshi.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and                 [`PreTrainedTokenize...

[View in documentation](modeling_moshi.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Moshi model."""  import math from collections.abc...

[View in documentation](modeling_moshi.py_docs.md)

### `ROPE_INIT_FUNCTIONS`

Occurrences: 2

Context: ...eq2SeqLMOutput from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils impor...

[View in documentation](modeling_moshi.py_docs.md)

### `RoCm`

Occurrences: 1

Context: ... TODO: Should be removed once Flash Attention for RoCm is bumped to 2.1.         # flash_attn<2.1 genera...

[View in documentation](modeling_moshi.py_docs.md)

### `SoftMax`

Occurrences: 3

Context: ...ing head (scores for each vocabulary token before SoftMax)         at each generation step. Tuple of `torch...

[View in documentation](modeling_moshi.py_docs.md)

### `StaticCache`

Occurrences: 9

Context: ...N from ...cache_utils import Cache, DynamicCache, StaticCache from ...generation import GenerationConfig, Gener...

[View in documentation](modeling_moshi.py_docs.md)

### `ValueError`

Occurrences: 11

Context: ...den_size % self.num_heads != 0:             raise ValueError(                 f"hidden_size must be divisible ...

[View in documentation](modeling_moshi.py_docs.md)

### `__init__`

Occurrences: 25

Context: ...mma->Moshi class MoshiRMSNorm(nn.Module):     def __init__(self, dim: int, eps: float = 1e-6):         super...

[View in documentation](modeling_moshi.py_docs.md)

### `_check_and_maybe_initialize_inputs`

Occurrences: 2

Context: ... concat_unconditional_inputs = (             self._check_and_maybe_initialize_inputs(                 input_ids=input_ids,            ...

[View in documentation](modeling_moshi.py_docs.md)

### `_flash_attention_forward`

Occurrences: 2

Context: ...    from ...modeling_flash_attention_utils import _flash_attention_forward  if is_torch_flex_attn_available():     from torc...

[View in documentation](modeling_moshi.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ..._name = "input_ids"      @torch.no_grad()     def _init_weights(self, module):         super()._init_weights(modu...

[View in documentation](modeling_moshi.py_docs.md)

### `_norm`

Occurrences: 2

Context: ...arameter(torch.ones(dim))  # Ignore copy      def _norm(self, x):         return x * torch.rsqrt(x.pow(2)...

[View in documentation](modeling_moshi.py_docs.md)

### `_prepare_4d_causal_attention_mask_with_cache_position`

Occurrences: 5

Context: ...causal mask here (4D).         causal_mask = self._prepare_4d_causal_attention_mask_with_cache_position(             attention_mask,             sequence...

[View in documentation](modeling_moshi.py_docs.md)

### `_prepare_attention_mask_for_generation`

Occurrences: 2

Context: ...se decoder_outputs.attentions,         )      def _prepare_attention_mask_for_generation(         self,         input_ids: torch.LongTenso...

[View in documentation](modeling_moshi.py_docs.md)

### `_prepare_inputs_embeds_for_generation`

Occurrences: 3

Context: ...         )         return attention_mask      def _prepare_inputs_embeds_for_generation(         self,         input_ids: Optional[torch....

[View in documentation](modeling_moshi.py_docs.md)

### `_update_causal_mask`

Occurrences: 4

Context: ..._mask is not None:             causal_mask = self._update_causal_mask(                 attention_mask, inputs_embeds, c...

[View in documentation](modeling_moshi.py_docs.md)

### `_update_model_kwargs_for_generation`

Occurrences: 2

Context: ...ey] = value          return model_inputs      def _update_model_kwargs_for_generation(         self,         outputs: ModelOutput,     ...

[View in documentation](modeling_moshi.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...=False):         super().__init__()          self.activation_fn = ACT2FN[config.hidden_act]         ffn_dim = con...

[View in documentation](modeling_moshi.py_docs.md)

### `all_hidden_states`

Occurrences: 9

Context: ...s             )          # decoder layers         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_moshi.py_docs.md)

### `all_self_attns`

Occurrences: 8

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None         hidde...

[View in documentation](modeling_moshi.py_docs.md)

### `apply_delay_pattern_mask`

Occurrences: 11

Context: ...onfig: Optional[GenerationConfig] = None,         apply_delay_pattern_mask: bool = False,         concat_unconditional_input...

[View in documentation](modeling_moshi.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 5

Context: ...ied from transformers.models.llama.modeling_llama.apply_rotary_pos_emb def apply_rotary_pos_emb(q, k, cos, sin, position...

[View in documentation](modeling_moshi.py_docs.md)

### `attention_dropout`

Occurrences: 5

Context: ...creating this class."             )          self.attention_dropout = config.attention_dropout         self.hidden_si...

[View in documentation](modeling_moshi.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ...idden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_moshi.py_docs.md)

### `attention_mask`

Occurrences: 113

Context: ...alues` once passed through the audio encoder.     attention_mask (`torch.LongTensor`)  of shape `(batch_size, sequ...

[View in documentation](modeling_moshi.py_docs.md)

### `attention_mask_from_padding`

Occurrences: 2

Context: ... * is_pad_token_not_equal_to_eos_token_id         attention_mask_from_padding = input_ids.ne(pad_token_id).long()          atte...

[View in documentation](modeling_moshi.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ..._FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = rope_init_fn(self.config, device)          self...

[View in documentation](modeling_moshi.py_docs.md)

### `attn_implementation`

Occurrences: 2

Context: ...tic` cache implementation is not compatible with `attn_implementation==flash_attention_2` "                 "make sure ...

[View in documentation](modeling_moshi.py_docs.md)

### `attn_mask`

Occurrences: 4

Context: ....2) bugged with non-contiguous inputs with custom attn_mask,         # Reference: https://github.com/pytorch/...

[View in documentation](modeling_moshi.py_docs.md)

### `attn_output`

Occurrences: 25

Context: ...ttention_dropout, training=self.training)         attn_output = torch.matmul(attn_weights, value_states)       ...

[View in documentation](modeling_moshi.py_docs.md)

### `attn_weights`

Occurrences: 12

Context: ...value_states, self.num_key_value_groups)          attn_weights = torch.matmul(query_states, key_states.transpose...

[View in documentation](modeling_moshi.py_docs.md)

### `audio_codes`

Occurrences: 22

Context: .... Usually, a [`~cache_utils.Cache`] instance.     audio_codes (`torch.LongTensor` of shape `(batch_size*num_ret...

[View in documentation](modeling_moshi.py_docs.md)

### `audio_encoder`

Occurrences: 10

Context: ...2 * config.num_codebooks)]         )         self.audio_encoder = AutoModel.from_config(config.audio_encoder_conf...

[View in documentation](modeling_moshi.py_docs.md)

### `audio_encoder_`

Occurrences: 2

Context: ...wargs_audio_encoder = {             argument[len("audio_encoder_")]: value             for argument, value in kwar...

[View in documentation](modeling_moshi.py_docs.md)

### `audio_encoder_config`

Occurrences: 3

Context: ...self.audio_encoder = AutoModel.from_config(config.audio_encoder_config)         self.decoder = MoshiForCausalLM(config) ...

[View in documentation](modeling_moshi.py_docs.md)

### `audio_inputs_embeds`

Occurrences: 12

Context: ...      if audio_codes is not None:                 audio_inputs_embeds = sum(                     self.embed_tokens[code...

[View in documentation](modeling_moshi.py_docs.md)

### `audio_labels`

Occurrences: 12

Context: ...nsor` of shape `(1,)`, *optional*, returned when `audio_labels` is provided):         Audio language modeling lo...

[View in documentation](modeling_moshi.py_docs.md)

### `audio_logits`

Occurrences: 3

Context: ...ge modeling loss (for next-token prediction).     audio_logits (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_moshi.py_docs.md)

### `audio_samples`

Occurrences: 1

Context: ...t_unconditional_inputs(num_samples=1)         >>> audio_samples = model.generate(**unconditional_inputs, max_new_...

[View in documentation](modeling_moshi.py_docs.md)

### `audio_sequence_length`

Occurrences: 4

Context: ..._values (`torch.Tensor `of shape `(batch_size, 1, audio_sequence_length), *optional*):             The audio waveforms us...

[View in documentation](modeling_moshi.py_docs.md)

### `audio_sequences`

Occurrences: 6

Context: ...nerationGenerateOutput(ModelOutput):     r"""     audio_sequences (`torch.LongTensor` of shape `(batch_size*num_ret...

[View in documentation](modeling_moshi.py_docs.md)

### `audio_values`

Occurrences: 1

Context: ...                output_audio_codes,             ).audio_values          output_audio_codes = output_audio_codes ...

[View in documentation](modeling_moshi.py_docs.md)

### `audio_vocab_size`

Occurrences: 15

Context: ...= nn.ModuleList(             [nn.Embedding(config.audio_vocab_size + 1, config.hidden_size) for _ in range(config.nu...

[View in documentation](modeling_moshi.py_docs.md)

### `auto_docstring`

Occurrences: 12

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, is_torch_flex_attn_available, logging from ..aut...

[View in documentation](modeling_moshi.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...del(PreTrainedModel):     config: MoshiConfig     base_model_prefix = "model"     input_modalities = ["audio", "text"...

[View in documentation](modeling_moshi.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modeling_moshi.py_docs.md)

### `batch_size`

Occurrences: 78

Context: ...   audio_sequences (`torch.LongTensor` of shape `(batch_size*num_return_sequences, 1, sequence_length)`, *opti...

[View in documentation](modeling_moshi.py_docs.md)

### `beam_indices`

Occurrences: 7

Context: ...r of shape `(batch_size, config.vocab_size)`.     beam_indices (`torch.LongTensor`, *optional*, returned when `o...

[View in documentation](modeling_moshi.py_docs.md)

### `bitwise_or_`

Occurrences: 2

Context: ...       )                     diagonal_attend_mask.bitwise_or_(sliding_attend_mask)             causal_mask *= d...

[View in documentation](modeling_moshi.py_docs.md)

### `blank_input_values`

Occurrences: 2

Context: ...hi needs a constant stream of user inputs         blank_input_values = torch.zeros(             (inputs_embeds.shape[0...

[View in documentation](modeling_moshi.py_docs.md)

### `blank_user_audio_codes`

Occurrences: 5

Context: ...            device=self.device,         )         blank_user_audio_codes = self.audio_encoder.encode(blank_input_values, n...

[View in documentation](modeling_moshi.py_docs.md)

### `bos_token_id`

Occurrences: 5

Context: ...sk(                 audio_labels,                 bos_token_id=self.config.audio_vocab_size,                 pad...

[View in documentation](modeling_moshi.py_docs.md)

### `build_delay_pattern_mask`

Occurrences: 4

Context: ...e true input ids              audio_labels = self.build_delay_pattern_mask(                 audio_labels,                 bo...

[View in documentation](modeling_moshi.py_docs.md)

### `cache_implementation`

Occurrences: 1

Context: ...length": self.num_codebooks + 1,                 "cache_implementation": "static",             }         # update kwargs...

[View in documentation](modeling_moshi.py_docs.md)

### `cache_kwargs`

Occurrences: 6

Context: ..._position needed for the static cache             cache_kwargs = (                 {"sin": sin, "cos": cos, "cac...

[View in documentation](modeling_moshi.py_docs.md)

### `cache_position`

Occurrences: 89

Context: ...= False,         use_cache: bool = False,         cache_position: Optional[torch.LongTensor] = None,     ) -> tupl...

[View in documentation](modeling_moshi.py_docs.md)

### `cache_utils`

Occurrences: 5

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, StaticCache from ...g...

[View in documentation](modeling_moshi.py_docs.md)

### `can_infer_attention_mask`

Occurrences: 3

Context: ...os_token_id, pad_token_id         ).any()         can_infer_attention_mask = is_pad_token_in_inputs * is_pad_token_not_equal...

[View in documentation](modeling_moshi.py_docs.md)

### `causal_mask`

Occurrences: 48

Context: ...o matter the length, we just slice it             causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_moshi.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "What is your favorite condimen...

[View in documentation](modeling_moshi.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...nse. """PyTorch Moshi model."""  import math from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_moshi.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modeling_moshi.py_docs.md)

### `concat_unconditional_inputs`

Occurrences: 16

Context: ...  apply_delay_pattern_mask: bool = False,         concat_unconditional_inputs: bool = False,     ):         user_delay_pattern_...

[View in documentation](modeling_moshi.py_docs.md)

### `configuration_moshi`

Occurrences: 1

Context: ... from ..auto.modeling_auto import AutoModel from .configuration_moshi import MoshiConfig, MoshiDepthConfig   if is_flas...

[View in documentation](modeling_moshi.py_docs.md)

### `custom_intro`

Occurrences: 5

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Outputs of [`MoshiForConditionalCondition...

[View in documentation](modeling_moshi.py_docs.md)

### `dataclass`

Occurrences: 5

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Any, Optional, Union  import t...

[View in documentation](modeling_moshi.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from dataclasses import dataclass from typing import Any, Optional...

[View in documentation](modeling_moshi.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...nsists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.model(             input_...

[View in documentation](modeling_moshi.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...turn_dict          # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outpu...

[View in documentation](modeling_moshi.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...r outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.model(         ...

[View in documentation](modeling_moshi.py_docs.md)

### `decoder_last_hidden_state`

Occurrences: 6

Context: ...             **kwargs_decoder,         )          decoder_last_hidden_state = decoder_outputs.last_hidden_state          dept...

[View in documentation](modeling_moshi.py_docs.md)

### `decoder_layer`

Occurrences: 4

Context: ...        hidden_states = inputs_embeds         for decoder_layer in self.layers:             if output_hidden_stat...

[View in documentation](modeling_moshi.py_docs.md)

### `decoder_outputs`

Occurrences: 15

Context: ...vice)                 )          # Decode         decoder_outputs = self.decoder(             attention_mask=attent...

[View in documentation](modeling_moshi.py_docs.md)

### `decoder_pad_token_mask`

Occurrences: 5

Context: ..._mask     def apply_delay_pattern_mask(input_ids, decoder_pad_token_mask):         """Apply a delay pattern mask to the de...

[View in documentation](modeling_moshi.py_docs.md)

### `default_attention_mask`

Occurrences: 3

Context: ...oken_id = generation_config.eos_token_id          default_attention_mask = torch.ones(input_ids.shape, dtype=torch.long, d...

[View in documentation](modeling_moshi.py_docs.md)

### `depth_attentions`

Occurrences: 3

Context: ...):         Hidden states of the depth decoder     depth_attentions (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_moshi.py_docs.md)

### `depth_decoder`

Occurrences: 16

Context: ....decoder = MoshiForCausalLM(config)          self.depth_decoder = MoshiDepthDecoder._from_config(config.depth_dec...

[View in documentation](modeling_moshi.py_docs.md)

### `depth_decoder_`

Occurrences: 4

Context: ...wargs_depth_decoder = {             argument[len("depth_decoder_") :]: value             for argument, value in kw...

[View in documentation](modeling_moshi.py_docs.md)

### `depth_decoder_config`

Occurrences: 3

Context: ...h_decoder = MoshiDepthDecoder._from_config(config.depth_decoder_config)          self.num_codebooks = config.num_codeboo...

[View in documentation](modeling_moshi.py_docs.md)

### `depth_decoder_generation_config`

Occurrences: 5

Context: ...tion_config, "depth_decoder_config"):             depth_decoder_generation_config = generation_config.depth_decoder_config         ...

[View in documentation](modeling_moshi.py_docs.md)

### `depth_decoder_kwargs_keys`

Occurrences: 2

Context: ...}         # retrieve depth decoder kwargs         depth_decoder_kwargs_keys = {argument for argument in kwargs if argument.st...

[View in documentation](modeling_moshi.py_docs.md)

### `depth_decoder_outputs`

Occurrences: 9

Context: ...tate = decoder_outputs.last_hidden_state          depth_decoder_outputs = None         final_loss = decoder_outputs.loss ...

[View in documentation](modeling_moshi.py_docs.md)

### `depth_hidden_states`

Occurrences: 3

Context: ...        Past key-values of the depth decoder.     depth_hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_moshi.py_docs.md)

### `depth_input_ids`

Occurrences: 4

Context: ...).reshape(-1, audio_labels.shape[1])              depth_input_ids = torch.cat([text_labels, audio_labels], dim=1)  ...

[View in documentation](modeling_moshi.py_docs.md)

### `depth_loss`

Occurrences: 3

Context: ...lues` input) to speed up sequential decoding.     depth_loss (`torch.FloatTensor` of shape `(1,)`, *optional*,...

[View in documentation](modeling_moshi.py_docs.md)

### `depth_past_key_values`

Occurrences: 3

Context: ... scores of the audio language modeling heads.     depth_past_key_values (`Cache`, *optional*, returned when `use_cache=Tr...

[View in documentation](modeling_moshi.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...      # need to remove depth_decoder from the top device_map so that we assign correctly the device for each l...

[View in documentation](modeling_moshi.py_docs.md)

### `device_type`

Occurrences: 5

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_moshi.py_docs.md)

### `diagonal_attend_mask`

Occurrences: 6

Context: ...e=cache_position.device             )             diagonal_attend_mask = torch.arange(target_length, device=cache_positi...

[View in documentation](modeling_moshi.py_docs.md)

### `dropout_p`

Occurrences: 1

Context: ...s,             attn_mask=causal_mask,             dropout_p=self.attention_dropout if self.training else 0.0,...

[View in documentation](modeling_moshi.py_docs.md)

### `dropout_rate`

Occurrences: 2

Context: ...ue_states = value_states.transpose(1, 2)          dropout_rate = self.attention_dropout if self.training else 0....

[View in documentation](modeling_moshi.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: .....modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_moshi.py_docs.md)

### `embed_dim`

Occurrences: 3

Context: ... input to the layer of shape `(batch, num_layers, embed_dim)` or of shape `(batch, seq_length, embed_dim)`   ...

[View in documentation](modeling_moshi.py_docs.md)

### `embed_tokens`

Occurrences: 11

Context: ...last codebook is never used as input         self.embed_tokens = nn.ModuleList(             [nn.Embedding(config...

[View in documentation](modeling_moshi.py_docs.md)

### `eos_token_id`

Occurrences: 5

Context: ...        if all batches finished early due to the `eos_token_id`.     sequences_scores (`torch.FloatTensor` of sh...

[View in documentation](modeling_moshi.py_docs.md)

### `expanded_beam_indices`

Occurrences: 2

Context: ...    # retrieve the right audio tokens             expanded_beam_indices = beam_indices[:, :-1].unsqueeze(1).expand(-1, se...

[View in documentation](modeling_moshi.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...float()         return output.type_as(x)      def extra_repr(self):         return f"{tuple(self.weight.shape)...

[View in documentation](modeling_moshi.py_docs.md)

### `ffn_dim`

Occurrences: 6

Context: ...activation_fn = ACT2FN[config.hidden_act]         ffn_dim = config.ffn_dim         hidden_size = config.hid...

[View in documentation](modeling_moshi.py_docs.md)

### `fill_value`

Occurrences: 2

Context: ...                (sequence_length, target_length), fill_value=min_dtype, dtype=dtype, device=cache_position.dev...

[View in documentation](modeling_moshi.py_docs.md)

### `final_loss`

Occurrences: 2

Context: ...ate          depth_decoder_outputs = None         final_loss = decoder_outputs.loss         if text_labels is ...

[View in documentation](modeling_moshi.py_docs.md)

### `flash_attn`

Occurrences: 3

Context: ...sh Attention for RoCm is bumped to 2.1.         # flash_attn<2.1 generates top-left aligned causal mask, while...

[View in documentation](modeling_moshi.py_docs.md)

### `flash_attn_supports_top_left_mask`

Occurrences: 2

Context: ...ter from ...modeling_flash_attention_utils import flash_attn_supports_top_left_mask, is_flash_attn_available from ...modeling_layers ...

[View in documentation](modeling_moshi.py_docs.md)

### `flex_attention`

Occurrences: 4

Context: ...lex_attn_available():     from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_a...

[View in documentation](modeling_moshi.py_docs.md)

### `forward`

Occurrences: 22

Context: ...pdim=True) + self.eps)      # Ignore copy     def forward(self, x):         output = self._norm(x.float()) ...

[View in documentation](modeling_moshi.py_docs.md)

### `frame_rate`

Occurrences: 2

Context: ....sampling_rate / self.config.audio_encoder_config.frame_rate)),             dtype=self.dtype,             devi...

[View in documentation](modeling_moshi.py_docs.md)

### `freeze_audio_encoder`

Occurrences: 1

Context: ...er.set_output_embeddings(new_embeddings)      def freeze_audio_encoder(self):         """         Freeze the audio encod...

[View in documentation](modeling_moshi.py_docs.md)

### `freeze_depth_decoder`

Occurrences: 1

Context: ...elf.audio_encoder._requires_grad = False      def freeze_depth_decoder(self):         """         Freeze the depth encod...

[View in documentation](modeling_moshi.py_docs.md)

### `from`

Occurrences: 43

Context: ... License. """PyTorch Moshi model."""  import math from collections.abc import Callable from dataclasses ...

[View in documentation](modeling_moshi.py_docs.md)

### `from_config`

Occurrences: 1

Context: ...         )         self.audio_encoder = AutoModel.from_config(config.audio_encoder_config)         self.decoder...

[View in documentation](modeling_moshi.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...ForCausalLM          >>> model = MoshiForCausalLM.from_pretrained("kmhf/hf-moshiko")         >>> tokenizer = AutoTo...

[View in documentation](modeling_moshi.py_docs.md)

### `generate`

Occurrences: 22

Context: ...uts of [`MoshiForConditionalConditionalGeneration.generate`].     """ ) class MoshiConditionalGenerationGene...

[View in documentation](modeling_moshi.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modeling_moshi.py_docs.md)

### `generated_audio_codes`

Occurrences: 19

Context: ...oshi_delay_pattern_mask")         )          self.generated_audio_codes = torch.repeat_interleave(             moshi_audi...

[View in documentation](modeling_moshi.py_docs.md)

### `generated_length`

Occurrences: 2

Context: ...nsor` of shape `(batch_size*num_beams, num_heads, generated_length, sequence_length)`.     hidden_states (`tuple(tup...

[View in documentation](modeling_moshi.py_docs.md)

### `generation_config`

Occurrences: 34

Context: ...elf,         input_ids: torch.LongTensor,         generation_config: GenerationConfig,         kwargs: dict[str, Any]...

[View in documentation](modeling_moshi.py_docs.md)

### `get_audio_encoder`

Occurrences: 1

Context: ...g.num_codebooks         self.post_init()      def get_audio_encoder(self):         return self.audio_encoder      def...

[View in documentation](modeling_moshi.py_docs.md)

### `get_autocast_dtype`

Occurrences: 2

Context: ...       target_dtype = (                     torch.get_autocast_dtype(device_type)                     if hasattr(torch...

[View in documentation](modeling_moshi.py_docs.md)

### `get_autocast_gpu_dtype`

Occurrences: 1

Context: ...t_autocast_dtype")                     else torch.get_autocast_gpu_dtype()                 )             # Handle the case...

[View in documentation](modeling_moshi.py_docs.md)

### `get_depth_decoder`

Occurrences: 1

Context: ...self):         return self.audio_encoder      def get_depth_decoder(self):         return self.depth_decoder      @au...

[View in documentation](modeling_moshi.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...te")[:, -1:]         return model_kwargs      def get_input_embeddings(self):         return self.decoder.get_input_embe...

[View in documentation](modeling_moshi.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...rt make_flex_block_causal_mask   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_moshi.py_docs.md)

### `get_max_cache_shape`

Occurrences: 3

Context: ...ache:             target_length = past_key_values.get_max_cache_shape()         # DynamicCache or no cache         else...

[View in documentation](modeling_moshi.py_docs.md)

### `get_output_embeddings`

Occurrences: 2

Context: ...self.decoder.set_input_embeddings(value)      def get_output_embeddings(self):         return self.decoder.get_output_emb...

[View in documentation](modeling_moshi.py_docs.md)

### `get_seq_length`

Occurrences: 4

Context: ...0 if past_key_values is None else past_key_values.get_seq_length()         if cache_position is None:             ...

[View in documentation](modeling_moshi.py_docs.md)

### `get_text_config`

Occurrences: 2

Context: ... 1             )             text_config = config.get_text_config()             if getattr(text_config, "use_slidin...

[View in documentation](modeling_moshi.py_docs.md)

### `get_unconditional_inputs`

Occurrences: 8

Context: ...ned("kmhf/hf-moshiko")         >>> inputs = moshi.get_unconditional_inputs()          >>> logits = model(**inputs, ).logits ...

[View in documentation](modeling_moshi.py_docs.md)

### `gradient_checkpointing`

Occurrences: 4

Context: ...tation = config._attn_implementation         self.gradient_checkpointing = False         self.config = config      def for...

[View in documentation](modeling_moshi.py_docs.md)

### `has_default_max_length`

Occurrences: 3

Context: ...nconditional_inputs else inputs.shape[-1]         has_default_max_length = kwargs.get("max_length") is None and generation...

[View in documentation](modeling_moshi.py_docs.md)

### `has_default_min_length`

Occurrences: 3

Context: ... generation_config.max_length is not None         has_default_min_length = kwargs.get("min_length") is None and generation...

[View in documentation](modeling_moshi.py_docs.md)

### `head_dim`

Occurrences: 29

Context: ...ters["rope_theta"]         dim = getattr(config, "head_dim", None) or config.hidden_size // config.num_atten...

[View in documentation](modeling_moshi.py_docs.md)

### `hf_device_map`

Occurrences: 11

Context: ...reate/update device map         if hasattr(self, "hf_device_map") and not hasattr(self.depth_decoder, "hf_device_...

[View in documentation](modeling_moshi.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...t__()          self.activation_fn = ACT2FN[config.hidden_act]         ffn_dim = config.ffn_dim         hidden_...

[View in documentation](modeling_moshi.py_docs.md)

### `hidden_dim`

Occurrences: 1

Context: ...pe         # batch_size x seq_length x head_dim x hidden_dim         # therefore we just need to keep the orig...

[View in documentation](modeling_moshi.py_docs.md)

### `hidden_size`

Occurrences: 38

Context: ...num_beams*num_return_sequences, generated_length, hidden_size)`.     past_key_values (`Cache`, *optional*, retu...

[View in documentation](modeling_moshi.py_docs.md)

### `hidden_states`

Occurrences: 85

Context: ...m_heads, generated_length, sequence_length)`.     hidden_states (`tuple(tuple(torch.FloatTensor))`, *optional*, r...

[View in documentation](modeling_moshi.py_docs.md)

### `index_select`

Occurrences: 2

Context: ...ze, hidden_size)         selected_weights = torch.index_select(self.weight, 0, layer_idx) if layer_idx is not No...

[View in documentation](modeling_moshi.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...torch.nn import CrossEntropyLoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_moshi.py_docs.md)

### `input_dim`

Occurrences: 3

Context: ...ss MoshiLinear(nn.Module):     def __init__(self, input_dim, output_dim, num_codebooks, use_flexible_linear=F...

[View in documentation](modeling_moshi.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...p32. (MoshiRMSNorm handles it correctly)          input_dtype = query_states.dtype         device_type = query_...

[View in documentation](modeling_moshi.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...cessed tokens         # Exception 1: when passing input_embeds, input_ids may be missing entries         # Excep...

[View in documentation](modeling_moshi.py_docs.md)

### `input_ids`

Occurrences: 116

Context: ...oshiUnconditionalInput(ModelOutput):     r"""     input_ids (`torch.Tensor `of shape `(batch_size, sequence_l...

[View in documentation](modeling_moshi.py_docs.md)

### `input_ids_length`

Occurrences: 3

Context: ...beds if input_ids is None else input_ids          input_ids_length = inputs.shape[-1] + 1 if concat_unconditional_in...

[View in documentation](modeling_moshi.py_docs.md)

### `input_ids_shifted`

Occurrences: 7

Context: ...ne else self.generation_config.max_length         input_ids_shifted = (             torch.ones((bsz, num_codebooks, m...

[View in documentation](modeling_moshi.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...tingMLP(config, use_flexible_linear)         self.input_layernorm = MoshiRMSNorm(self.hidden_size, eps=config.rms_n...

[View in documentation](modeling_moshi.py_docs.md)

### `input_length`

Occurrences: 3

Context: ...indices              # Beam indices are of shape `input_length + number_generated_tokens` but actually starts   ...

[View in documentation](modeling_moshi.py_docs.md)

### `input_modalities`

Occurrences: 2

Context: ...: MoshiConfig     base_model_prefix = "model"     input_modalities = ["audio", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_moshi.py_docs.md)

### `input_projections`

Occurrences: 2

Context: ...onfig.num_codebooks - 1)]         )          self.input_projections = MoshiFlexibleLinear(config.input_size, config.h...

[View in documentation](modeling_moshi.py_docs.md)

### `input_size`

Occurrences: 4

Context: ...FlexibleLinear(nn.Module):     def __init__(self, input_size, output_size, num_layers):         super().__init...

[View in documentation](modeling_moshi.py_docs.md)

### `input_tensor`

Occurrences: 12

Context: ...n_mask: Union[torch.Tensor, "BlockMask"],         input_tensor: torch.Tensor,         cache_position: torch.Tens...

[View in documentation](modeling_moshi.py_docs.md)

### `input_values`

Occurrences: 1

Context: ...de at least one of `input_ids`, `inputs_embeds`, `input_values` and `audio_codes`."                 )           ...

[View in documentation](modeling_moshi.py_docs.md)

### `inputs_embeds`

Occurrences: 84

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modeling_moshi.py_docs.md)

### `inputs_tensor`

Occurrences: 1

Context: ...f input_ids is None else "input_ids",             inputs_tensor=inputs,             input_ids_length=input_ids_le...

[View in documentation](modeling_moshi.py_docs.md)

### `inv_freq`

Occurrences: 8

Context: ...>Moshi class MoshiRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_moshi.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modeling_moshi.py_docs.md)

### `is_autocast_enabled`

Occurrences: 1

Context: ...nput_dtype == torch.float32:             if torch.is_autocast_enabled():                 target_dtype = (              ...

[View in documentation](modeling_moshi.py_docs.md)

### `is_causal`

Occurrences: 9

Context: ...ngs = config.max_position_embeddings         self.is_causal = True         self.scaling = 1 / math.sqrt(self....

[View in documentation](modeling_moshi.py_docs.md)

### `is_encoder_decoder`

Occurrences: 2

Context: ...ut,         model_kwargs: dict[str, Any],         is_encoder_decoder: bool = False,         num_new_tokens: int = 1,  ...

[View in documentation](modeling_moshi.py_docs.md)

### `is_flash_attn_available`

Occurrences: 2

Context: ...n_utils import flash_attn_supports_top_left_mask, is_flash_attn_available from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_moshi.py_docs.md)

### `is_pad_token_in_inputs`

Occurrences: 2

Context: ...           return default_attention_mask          is_pad_token_in_inputs = (pad_token_id is not None) and torch.isin(input...

[View in documentation](modeling_moshi.py_docs.md)

### `is_pad_token_not_equal_to_eos_token_id`

Occurrences: 2

Context: ...torch.isin(input_ids, pad_token_id).any()         is_pad_token_not_equal_to_eos_token_id = (eos_token_id is None) or ~torch.isin(         ...

[View in documentation](modeling_moshi.py_docs.md)

### `is_padding_right`

Occurrences: 4

Context: ... and past_key_values is not None:                 is_padding_right = attention_mask[:, -1].sum().item() != input_ten...

[View in documentation](modeling_moshi.py_docs.md)

### `is_sliding`

Occurrences: 2

Context: ..._key_values, StaticCache) and all(past_key_values.is_sliding)                 if not is_static_sliding_cache o...

[View in documentation](modeling_moshi.py_docs.md)

### `is_static_sliding_cache`

Occurrences: 4

Context: ...rained with sliding window or not                 is_static_sliding_cache = isinstance(past_key_values, StaticCache) and al...

[View in documentation](modeling_moshi.py_docs.md)

### `is_torch_flex_attn_available`

Occurrences: 2

Context: ...TrainedModel from ...utils import auto_docstring, is_torch_flex_attn_available, logging from ..auto.modeling_auto import AutoMod...

[View in documentation](modeling_moshi.py_docs.md)

### `is_training`

Occurrences: 2

Context: ...indow=self.config.sliding_window,                 is_training=self.training,             ):                 ret...

[View in documentation](modeling_moshi.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return q...

[View in documentation](modeling_moshi.py_docs.md)

### `k_proj`

Occurrences: 4

Context: ...books, use_flexible_linear         )         self.k_proj = MoshiLinear(             self.hidden_size, self...

[View in documentation](modeling_moshi.py_docs.md)

### `k_seqlen`

Occurrences: 1

Context: ...eware that with flash_attn<2.1, using q_seqlen != k_seqlen (except for the case q_seqlen == 1) produces a wr...

[View in documentation](modeling_moshi.py_docs.md)

### `key_sequence_length`

Occurrences: 1

Context: ...h_size, 1,                 query_sequence_length, key_sequence_length)` if default attention is used.             outpu...

[View in documentation](modeling_moshi.py_docs.md)

### `key_states`

Occurrences: 36

Context: ...en_states, cache_position)  # Ignore copy         key_states = self.k_proj(hidden_states, cache_position)  # I...

[View in documentation](modeling_moshi.py_docs.md)

### `key_value_length`

Occurrences: 8

Context: ...l 4D mask of shape `(batch_size, 1, query_length, key_value_length)` from a 2D mask of shape         `(batch_size, k...

[View in documentation](modeling_moshi.py_docs.md)

### `kv_cache`

Occurrences: 3

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidden-states (k...

[View in documentation](modeling_moshi.py_docs.md)

### `kwargs_audio_encoder`

Occurrences: 3

Context: ...ot None else self.config.use_return_dict          kwargs_audio_encoder = {             argument[len("audio_encoder_")]: ...

[View in documentation](modeling_moshi.py_docs.md)

### `kwargs_decoder`

Occurrences: 2

Context: ...t.startswith("audio_encoder_")         }          kwargs_decoder = {             argument[len("decoder_") :]: valu...

[View in documentation](modeling_moshi.py_docs.md)

### `kwargs_depth_decoder`

Occurrences: 12

Context: ...rgument.startswith("decoder_")         }          kwargs_depth_decoder = {             argument[len("depth_decoder_") :]...

[View in documentation](modeling_moshi.py_docs.md)

### `last_generated_audio_codes`

Occurrences: 4

Context: ...-1, 1, self.last_hidden_state.shape[-1])          last_generated_audio_codes = self.depth_decoder.generate(             last_h...

[View in documentation](modeling_moshi.py_docs.md)

### `last_hidden_state`

Occurrences: 30

Context: ...   logits: Optional[torch.FloatTensor] = None     last_hidden_state: Optional[torch.FloatTensor] = None     past_key_...

[View in documentation](modeling_moshi.py_docs.md)

### `last_hidden_states`

Occurrences: 1

Context: ...ams > 1:             # we need to reorganize self.last_hidden_states and generated audio codes according to the beam_i...

[View in documentation](modeling_moshi.py_docs.md)

### `layer_idx`

Occurrences: 31

Context: ...tput_size, input_size))      def forward(self, x, layer_idx=None):         """         `MoshiFlexibleLinear` ...

[View in documentation](modeling_moshi.py_docs.md)

### `layer_outputs`

Occurrences: 6

Context: ...ll_hidden_states += (hidden_states,)              layer_outputs = decoder_layer(                 hidden_states,  ...

[View in documentation](modeling_moshi.py_docs.md)

### `layer_state`

Occurrences: 1

Context: ...     # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.mod...

[View in documentation](modeling_moshi.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ... self.vocab_size = config.vocab_size         self.lm_head = nn.Linear(config.hidden_size, config.vocab_size...

[View in documentation](modeling_moshi.py_docs.md)

### `lm_heads`

Occurrences: 2

Context: ...den_layers)             ]         )          self.lm_heads = MoshiFlexibleLinear(config.hidden_size, config....

[View in documentation](modeling_moshi.py_docs.md)

### `logits_to_keep`

Occurrences: 5

Context: ...abels: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modeling_moshi.py_docs.md)

### `loss_fct`

Occurrences: 2

Context: ...s             logits = logits.float()             loss_fct = CrossEntropyLoss()              labels = labels...

[View in documentation](modeling_moshi.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...s.to(shift_logits.device)             loss = self.loss_function(                 shift_logits,                 sh...

[View in documentation](modeling_moshi.py_docs.md)

### `main_classes`

Occurrences: 1

Context: ...(https://huggingface.co/docs/transformers/main/en/main_classes/text_generation#transformers.GenerationMixin.gene...

[View in documentation](modeling_moshi.py_docs.md)

### `main_device`

Occurrences: 2

Context: ...f.hf_device_map             else:                 main_device = [d for d in self.hf_device_map.values() if d no...

[View in documentation](modeling_moshi.py_docs.md)

### `main_input_name`

Occurrences: 2

Context: ..._flash_attn = True     _supports_sdpa = True      main_input_name = "input_ids"      @torch.no_grad()     def _init...

[View in documentation](modeling_moshi.py_docs.md)

### `make_flex_block_causal_mask`

Occurrences: 3

Context: ...k      from ...integrations.flex_attention import make_flex_block_causal_mask   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](modeling_moshi.py_docs.md)

### `mask_length`

Occurrences: 8

Context: ...attention_mask[:, :target_length]                 mask_length = attention_mask.shape[-1]                 paddin...

[View in documentation](modeling_moshi.py_docs.md)

### `masked_fill`

Occurrences: 3

Context: ...= CrossEntropyLoss()              labels = labels.masked_fill(labels == self.config.audio_vocab_size, -100).res...

[View in documentation](modeling_moshi.py_docs.md)

### `math`

Occurrences: 4

Context: ...r the License. """PyTorch Moshi model."""  import math from collections.abc import Callable from datacla...

[View in documentation](modeling_moshi.py_docs.md)

### `max_length`

Occurrences: 17

Context: ...d dimension (sequence_length) is either equal to `max_length` or shorter         if all batches finished early...

[View in documentation](modeling_moshi.py_docs.md)

### `max_new_tokens`

Occurrences: 4

Context: ...         Tuple of `torch.FloatTensor` with up to `max_new_tokens` elements (one element for each generated token),...

[View in documentation](modeling_moshi.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_moshi.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...ce=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_moshi.py_docs.md)

### `min_dtype`

Occurrences: 10

Context: ... None          dtype = input_tensor.dtype         min_dtype = torch.finfo(dtype).min         sequence_length ...

[View in documentation](modeling_moshi.py_docs.md)

### `min_length`

Occurrences: 3

Context: ...None         has_default_min_length = kwargs.get("min_length") is None and generation_config.min_length is not...

[View in documentation](modeling_moshi.py_docs.md)

### `model_input_name`

Occurrences: 1

Context: ...lt_min_length=has_default_min_length,             model_input_name="inputs_embeds" if input_ids is None else "input_...

[View in documentation](modeling_moshi.py_docs.md)

### `model_inputs`

Occurrences: 11

Context: ... not None and cache_position[0] == 0:             model_inputs = {"inputs_embeds": inputs_embeds, "input_ids": N...

[View in documentation](modeling_moshi.py_docs.md)

### `model_kwargs`

Occurrences: 5

Context: ...      self,         outputs: ModelOutput,         model_kwargs: dict[str, Any],         is_encoder_decoder: bool...

[View in documentation](modeling_moshi.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ... import GenerationConfig, GenerationMixin from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_fl...

[View in documentation](modeling_moshi.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...is_torch_flex_attn_available, logging from ..auto.modeling_auto import AutoModel from .configuration_moshi import...

[View in documentation](modeling_moshi.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 2

Context: ..._mask_utils import AttentionMaskConverter from ...modeling_flash_attention_utils import flash_attn_supports_top_left_mask, is_flas...

[View in documentation](modeling_moshi.py_docs.md)

### `modeling_gemma`

Occurrences: 3

Context: ... = None   # Copied from transformers.models.gemma.modeling_gemma.GemmaRMSNorm with Gemma->Moshi class MoshiRMSNorm...

[View in documentation](modeling_moshi.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...ts_top_left_mask, is_flash_attn_available from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_moshi.py_docs.md)

### `modeling_llama`

Occurrences: 4

Context: ...near(x)   # Copied from transformers.models.llama.modeling_llama.LlamaRotaryEmbedding with Llama->Moshi class Mosh...

[View in documentation](modeling_moshi.py_docs.md)

### `modeling_mimi`

Occurrences: 1

Context: ..._weights   # Copied from transformers.models.mimi.modeling_mimi.MimiSdpaAttention with Mimi->Moshi class MoshiSdp...

[View in documentation](modeling_moshi.py_docs.md)

### `modeling_musicgen`

Occurrences: 1

Context: ...od     # Copied from transformers.models.musicgen.modeling_musicgen.MusicgenForCausalLM.apply_delay_pattern_mask     ...

[View in documentation](modeling_moshi.py_docs.md)

### `modeling_opt`

Occurrences: 1

Context: ...ant to change padding behavior, you should read [`modeling_opt._prepare_decoder_attention_mask`]                ...

[View in documentation](modeling_moshi.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWit...

[View in documentation](modeling_moshi.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...putWithPast, ModelOutput, Seq2SeqLMOutput from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update f...

[View in documentation](modeling_moshi.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_moshi.py_docs.md)

### `moshi_audio_codes`

Occurrences: 48

Context: ...alues` once passed through the audio encoder.     moshi_audio_codes (`torch.Tensor `of shape `(batch_size, num_codebo...

[View in documentation](modeling_moshi.py_docs.md)

### `moshi_delay_pattern_mask`

Occurrences: 14

Context: ...):         user_delay_pattern_mask = None         moshi_delay_pattern_mask = None          if (             inputs_embeds is...

[View in documentation](modeling_moshi.py_docs.md)

### `moshi_input`

Occurrences: 4

Context: ...put_values is None else user_input_values         moshi_input = moshi_audio_codes if moshi_input_values is None...

[View in documentation](modeling_moshi.py_docs.md)

### `moshi_input_values`

Occurrences: 25

Context: ...shi prompt for the generation. Has priority over `moshi_input_values` and represents the audio "tokens" of `moshi_inpu...

[View in documentation](modeling_moshi.py_docs.md)

### `moshi_seq_length`

Occurrences: 5

Context: ...ser_seq_length = user_input.shape[-1]             moshi_seq_length = moshi_input.shape[-1]             tokens_seq_le...

[View in documentation](modeling_moshi.py_docs.md)

### `n_positions`

Occurrences: 1

Context: ...Selected in the range `[0,                 config.n_positions - 1]`.                  [What are position IDs?](...

[View in documentation](modeling_moshi.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...eat_kv def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_moshi.py_docs.md)

### `new_embeddings`

Occurrences: 2

Context: ...embeddings()      def set_output_embeddings(self, new_embeddings):         self.decoder.set_output_embeddings(new_...

[View in documentation](modeling_moshi.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...    return inv_freq, attention_factor      @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modeling_moshi.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ..."head_dim", None) or config.hidden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this...

[View in documentation](modeling_moshi.py_docs.md)

### `num_beams`

Occurrences: 7

Context: ...),         with each tensor of shape `(batch_size*num_beams, config.vocab_size)`.     logits (`tuple(torch.Fl...

[View in documentation](modeling_moshi.py_docs.md)

### `num_codebooks`

Occurrences: 37

Context: ...udio_codes (`torch.Tensor `of shape `(batch_size, num_codebooks, sequence_length), *optional*):         The audio...

[View in documentation](modeling_moshi.py_docs.md)

### `num_codeooks`

Occurrences: 1

Context: ...nsor` of shape `(batch_size*num_return_sequences, num_codeooks, sequence_length)`, *optional*):         The gene...

[View in documentation](modeling_moshi.py_docs.md)

### `num_heads`

Occurrences: 15

Context: ...rch.FloatTensor` of shape `(batch_size*num_beams, num_heads, generated_length, sequence_length)`.     hidden_...

[View in documentation](modeling_moshi.py_docs.md)

### `num_hidden_layers`

Occurrences: 3

Context: ...  Transformer depth decoder consisting of *config.num_hidden_layers* layers. Each layer is a [`MoshiTransformerLayer`...

[View in documentation](modeling_moshi.py_docs.md)

### `num_key_value_groups`

Occurrences: 5

Context: ...e_heads = config.num_key_value_heads         self.num_key_value_groups = self.num_heads // self.num_key_value_heads     ...

[View in documentation](modeling_moshi.py_docs.md)

### `num_key_value_heads`

Occurrences: 15

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_moshi.py_docs.md)

### `num_layers`

Occurrences: 10

Context: ...:     def __init__(self, input_size, output_size, num_layers):         super().__init__()         # Stack the ...

[View in documentation](modeling_moshi.py_docs.md)

### `num_new_tokens`

Occurrences: 2

Context: ...        is_encoder_decoder: bool = False,         num_new_tokens: int = 1,     ) -> dict[str, Any]:         model_...

[View in documentation](modeling_moshi.py_docs.md)

### `num_quantizers`

Occurrences: 5

Context: ...er.encode(                     user_input_values, num_quantizers=self.num_codebooks, **kwargs_audio_encoder       ...

[View in documentation](modeling_moshi.py_docs.md)

### `num_return_sequences`

Occurrences: 10

Context: ...quences (`torch.LongTensor` of shape `(batch_size*num_return_sequences, 1, sequence_length)`, *optional*):         The g...

[View in documentation](modeling_moshi.py_docs.md)

### `num_samples`

Occurrences: 8

Context: ...onditional_inputs = self.get_unconditional_inputs(num_samples=user_audio_codes.shape[0])             moshi_audi...

[View in documentation](modeling_moshi.py_docs.md)

### `number_generated_tokens`

Occurrences: 2

Context: ...      # Beam indices are of shape `input_length + number_generated_tokens` but actually starts             # indexing indic...

[View in documentation](modeling_moshi.py_docs.md)

### `o_proj`

Occurrences: 4

Context: ...books, use_flexible_linear         )         self.o_proj = MoshiLinear(             self.num_heads * self....

[View in documentation](modeling_moshi.py_docs.md)

### `one_input_has_been_passed`

Occurrences: 5

Context: ...t_values is None else moshi_input_values          one_input_has_been_passed = (user_input is not None) or (moshi_input is not...

[View in documentation](modeling_moshi.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      @staticmethod     def compute_def...

[View in documentation](modeling_moshi.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_moshi.py_docs.md)

### `output_attentions`

Occurrences: 53

Context: ...(torch.FloatTensor))`, *optional*, returned when `output_attentions=True`):         Tuple (one element for each gener...

[View in documentation](modeling_moshi.py_docs.md)

### `output_audio_codes`

Occurrences: 8

Context: ...y the pattern mask to the final audio ids         output_audio_codes = self.apply_delay_pattern_mask(self.generated_au...

[View in documentation](modeling_moshi.py_docs.md)

### `output_dim`

Occurrences: 3

Context: ...ear(nn.Module):     def __init__(self, input_dim, output_dim, num_codebooks, use_flexible_linear=False):      ...

[View in documentation](modeling_moshi.py_docs.md)

### `output_hidden_states`

Occurrences: 30

Context: ...(torch.FloatTensor))`, *optional*, returned when `output_hidden_states=True`):         Tuple (one element for each gener...

[View in documentation](modeling_moshi.py_docs.md)

### `output_logits`

Occurrences: 1

Context: ...le(torch.FloatTensor)` *optional*, returned when `output_logits=True`):         Unprocessed prediction scores of ...

[View in documentation](modeling_moshi.py_docs.md)

### `output_modalities`

Occurrences: 1

Context: ...el, GenerationMixin):     config: MoshiConfig     output_modalities = ["audio", "text"]     main_input_name = "input_...

[View in documentation](modeling_moshi.py_docs.md)

### `output_scores`

Occurrences: 7

Context: ...um_return_sequences)`, *optional*, returned when `output_scores=True`):         Final beam scores of the generate...

[View in documentation](modeling_moshi.py_docs.md)

### `output_size`

Occurrences: 8

Context: ...ar(nn.Module):     def __init__(self, input_size, output_size, num_layers):         super().__init__()         ...

[View in documentation](modeling_moshi.py_docs.md)

### `output_text_ids`

Occurrences: 4

Context: ...      if not return_dict_in_generate:             output_text_ids = outputs         else:             output_text_i...

[View in documentation](modeling_moshi.py_docs.md)

### `output_values`

Occurrences: 4

Context: ...e(mask.shape[0], self.num_codebooks, -1)          output_values = None         if return_audio_waveforms:        ...

[View in documentation](modeling_moshi.py_docs.md)

### `pad_token_id`

Occurrences: 13

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modeling_moshi.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = c...

[View in documentation](modeling_moshi.py_docs.md)

### `padding_mask`

Occurrences: 8

Context: ...length = attention_mask.shape[-1]                 padding_mask = causal_mask[:, :, :, :mask_length] + attention_...

[View in documentation](modeling_moshi.py_docs.md)

### `padding_side`

Occurrences: 4

Context: ...are attempting to perform batched generation with padding_side='right'"                         " this may lead ...

[View in documentation](modeling_moshi.py_docs.md)

### `past_key_values`

Occurrences: 98

Context: ...n_sequences, generated_length, hidden_size)`.     past_key_values (`Cache`, *optional*, returned when `use_cache=Tr...

[View in documentation](modeling_moshi.py_docs.md)

### `past_key_values_length`

Occurrences: 2

Context: ...      inputs_embeds=input_tensor,                 past_key_values_length=past_seen_tokens,                 sliding_window=...

[View in documentation](modeling_moshi.py_docs.md)

### `past_seen_tokens`

Occurrences: 13

Context: ...alues = DynamicCache(config=self.config)          past_seen_tokens = 0 if past_key_values is None else past_key_valu...

[View in documentation](modeling_moshi.py_docs.md)

### `pattern_mask`

Occurrences: 2

Context: ...s of BOS and PAD tokens for each codebook         pattern_mask = input_ids_shifted          input_ids = input_id...

[View in documentation](modeling_moshi.py_docs.md)

### `position_ids`

Occurrences: 39

Context: ...ypes (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None,...

[View in documentation](modeling_moshi.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modeling_moshi.py_docs.md)

### `position_idx`

Occurrences: 7

Context: ...e:             inputs_embeds = []             for position_idx in cache_position:                 position_idx =...

[View in documentation](modeling_moshi.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = MoshiRMSNorm(self.hidden_size, eps=config.rms_n...

[View in documentation](modeling_moshi.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...e weights and apply final processing         self.post_init()      @auto_docstring     def forward(         s...

[View in documentation](modeling_moshi.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 1

Context: ...audio_codes=output_audio_codes         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modeling_moshi.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...e_dim)     sin = sin.unsqueeze(unsqueeze_dim)     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_moshi.py_docs.md)

### `q_len`

Occurrences: 19

Context: ...or], Optional[tuple[torch.Tensor]]]:         bsz, q_len, _ = hidden_states.size()          query_states =...

[View in documentation](modeling_moshi.py_docs.md)

### `q_proj`

Occurrences: 5

Context: ...: {self.num_heads})."             )          self.q_proj = MoshiLinear(             self.hidden_size, self...

[View in documentation](modeling_moshi.py_docs.md)

### `q_seqlen`

Occurrences: 2

Context: ...         # Beware that with flash_attn<2.1, using q_seqlen != k_seqlen (except for the case q_seqlen == 1) p...

[View in documentation](modeling_moshi.py_docs.md)

### `query_length`

Occurrences: 4

Context: ...reates a causal 4D mask of shape `(batch_size, 1, query_length, key_value_length)` from a 2D mask of shape      ...

[View in documentation](modeling_moshi.py_docs.md)

### `query_sequence_length`

Occurrences: 1

Context: ...ntion is used or `(batch_size, 1,                 query_sequence_length, key_sequence_length)` if default attention is us...

[View in documentation](modeling_moshi.py_docs.md)

### `query_states`

Occurrences: 29

Context: ...    bsz, q_len, _ = hidden_states.size()          query_states = self.q_proj(hidden_states, cache_position)  # I...

[View in documentation](modeling_moshi.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...):     inv_freq: torch.Tensor  # fix linting for `register_buffer`      def __init__(self, config: MoshiConfig, dev...

[View in documentation](modeling_moshi.py_docs.md)

### `repeat_interleave`

Occurrences: 4

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_moshi.py_docs.md)

### `repeat_kv`

Occurrences: 6

Context: ...ied from transformers.models.llama.modeling_llama.repeat_kv def repeat_kv(hidden_states: torch.Tensor, n_rep:...

[View in documentation](modeling_moshi.py_docs.md)

### `requires_grad`

Occurrences: 2

Context: ...elf.audio_encoder.parameters():             param.requires_grad = False         self.audio_encoder._requires_grad...

[View in documentation](modeling_moshi.py_docs.md)

### `return_audio_codes`

Occurrences: 5

Context: ...:         The generated audio codes. Returned if `return_audio_codes=True`. Intermediate audio "tokens" which transfor...

[View in documentation](modeling_moshi.py_docs.md)

### `return_audio_waveforms`

Occurrences: 4

Context: ...beds: Optional[torch.FloatTensor] = None,         return_audio_waveforms: Optional[bool] = True,         return_audio_code...

[View in documentation](modeling_moshi.py_docs.md)

### `return_dict`

Occurrences: 24

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         position_ids: Opt...

[View in documentation](modeling_moshi.py_docs.md)

### `return_dict_in_generate`

Occurrences: 8

Context: ...g.num_return_sequences), dim=0         )          return_dict_in_generate = generation_config.num_beams > 1 or generation_c...

[View in documentation](modeling_moshi.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...ondiment?"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modeling_moshi.py_docs.md)

### `rms_norm_eps`

Occurrences: 3

Context: ...rnorm = MoshiRMSNorm(self.hidden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = MoshiRMS...

[View in documentation](modeling_moshi.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ... self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_moshi.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = sel...

[View in documentation](modeling_moshi.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       """         base = config.rope_parameters["rope_theta"]         dim = getattr(config, "head_dim", None)...

[View in documentation](modeling_moshi.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_moshi.py_docs.md)

### `rotary_emb`

Occurrences: 11

Context: ...gs are not used in the depth decoder         self.rotary_emb = None         if use_rope:             self.rota...

[View in documentation](modeling_moshi.py_docs.md)

### `rotate_half`

Occurrences: 4

Context: ...ied from transformers.models.llama.modeling_llama.rotate_half def rotate_half(x):     """Rotates half the hidde...

[View in documentation](modeling_moshi.py_docs.md)

### `sampling_rate`

Occurrences: 2

Context: ...      (inputs_embeds.shape[0], 1, int(self.config.sampling_rate / self.config.audio_encoder_config.frame_rate)), ...

[View in documentation](modeling_moshi.py_docs.md)

### `scaled_dot_product_attention`

Occurrences: 4

Context: ... Moshi attention module using torch.nn.functional.scaled_dot_product_attention. This module inherits from     `MoshiAttention` a...

[View in documentation](modeling_moshi.py_docs.md)

### `selected_weights`

Occurrences: 4

Context: ...  # (codebooks, output_size, hidden_size)         selected_weights = torch.index_select(self.weight, 0, layer_idx) i...

[View in documentation](modeling_moshi.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...exible_linear = use_flexible_linear          self.self_attn = MOSHI_ATTENTION_CLASSES[config._attn_implementa...

[View in documentation](modeling_moshi.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...          # Self Attention         hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_moshi.py_docs.md)

### `seq_len`

Occurrences: 12

Context: ... device: Optional["torch.device"] = None,         seq_len: Optional[int] = None,     ) -> tuple["torch.Tens...

[View in documentation](modeling_moshi.py_docs.md)

### `seq_len_to_keep`

Occurrences: 6

Context: ...the first codebook channel is not shifted         seq_len_to_keep = min(seq_len, max_length - 1)         input_ids_...

[View in documentation](modeling_moshi.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ...        But if `layer_idx` is a tensor of shape `(seq_length,)`, it will matmul each i-th element of the input...

[View in documentation](modeling_moshi.py_docs.md)

### `sequence_length`

Occurrences: 64

Context: ...r` of shape `(batch_size*num_return_sequences, 1, sequence_length)`, *optional*):         The generated audio wavef...

[View in documentation](modeling_moshi.py_docs.md)

### `sequences_scores`

Occurrences: 2

Context: ...hes finished early due to the `eos_token_id`.     sequences_scores (`torch.FloatTensor` of shape `(batch_size*num_re...

[View in documentation](modeling_moshi.py_docs.md)

### `set_input_embeddings`

Occurrences: 2

Context: ...turn self.decoder.get_input_embeddings()      def set_input_embeddings(self, value):         self.decoder.set_input_embe...

[View in documentation](modeling_moshi.py_docs.md)

### `set_output_embeddings`

Occurrences: 2

Context: ...urn self.decoder.get_output_embeddings()      def set_output_embeddings(self, new_embeddings):         self.decoder.set_o...

[View in documentation](modeling_moshi.py_docs.md)

### `shift_labels`

Occurrences: 6

Context: ...ts = logits[..., :-1, :].contiguous()             shift_labels = labels[..., 1:].contiguous()             # Flat...

[View in documentation](modeling_moshi.py_docs.md)

### `shift_logits`

Occurrences: 5

Context: ... # Shift so that tokens < n predict n             shift_logits = logits[..., :-1, :].contiguous()             sh...

[View in documentation](modeling_moshi.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_moshi.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_moshi.py_docs.md)

### `sliding_attend_mask`

Occurrences: 4

Context: ...uence_length > target_length:                     sliding_attend_mask = torch.arange(target_length, device=cache_positi...

[View in documentation](modeling_moshi.py_docs.md)

### `sliding_window`

Occurrences: 12

Context: ...ds,             dropout=dropout_rate,             sliding_window=getattr(self, "sliding_window", None),           ...

[View in documentation](modeling_moshi.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 2

Context: ...del"     input_modalities = ["audio", "text"]     supports_gradient_checkpointing = True     _no_split_modules = ["MoshiDecoderLaye...

[View in documentation](modeling_moshi.py_docs.md)

### `target_dtype`

Occurrences: 7

Context: ...  if torch.is_autocast_enabled():                 target_dtype = (                     torch.get_autocast_dtype(...

[View in documentation](modeling_moshi.py_docs.md)

### `target_length`

Occurrences: 25

Context: ...cCache         if using_static_cache:             target_length = past_key_values.get_max_cache_shape()         #...

[View in documentation](modeling_moshi.py_docs.md)

### `text_config`

Occurrences: 8

Context: ...(                 -1, 1             )             text_config = config.get_text_config()             if getattr...

[View in documentation](modeling_moshi.py_docs.md)

### `text_embed_tokens`

Occurrences: 2

Context: ...):         super().__init__(config)          self.text_embed_tokens = nn.Embedding(config.vocab_size + 1, config.hidd...

[View in documentation](modeling_moshi.py_docs.md)

### `text_generation`

Occurrences: 1

Context: ...ingface.co/docs/transformers/main/en/main_classes/text_generation#transformers.GenerationMixin.generate)           ...

[View in documentation](modeling_moshi.py_docs.md)

### `text_labels`

Occurrences: 8

Context: ...nsor` of shape `(1,)`, *optional*, returned when `text_labels` is provided):         Text language modeling los...

[View in documentation](modeling_moshi.py_docs.md)

### `text_vocab_size`

Occurrences: 1

Context: ...logits         >>> logits.shape  # (bsz, seq_len, text_vocab_size)         torch.Size([1, 1, 32000])         ```"""...

[View in documentation](modeling_moshi.py_docs.md)

### `that`

Occurrences: 33

Context: ...tes (key and values in the self-attention blocks) that can be used (see         `past_key_values` input)...

[View in documentation](modeling_moshi.py_docs.md)

### `to_tuple`

Occurrences: 2

Context: ...eturn_dict:             outputs = decoder_outputs.to_tuple()             if depth_decoder_outputs is not Non...

[View in documentation](modeling_moshi.py_docs.md)

### `tokens_seq_length`

Occurrences: 3

Context: ...hi_seq_length = moshi_input.shape[-1]             tokens_seq_length = inputs.shape[1]              ratio = self.confi...

[View in documentation](modeling_moshi.py_docs.md)

### `torch`

Occurrences: 271

Context: ...s from typing import Any, Optional, Union  import torch import torch.nn as nn from torch.nn import CrossE...

[View in documentation](modeling_moshi.py_docs.md)

### `torch.nn`

Occurrences: 5

Context: ... import Any, Optional, Union  import torch import torch.nn as nn from torch.nn import CrossEntropyLoss  from...

[View in documentation](modeling_moshi.py_docs.md)

### `torch.nn.attention.flex_attention`

Occurrences: 1

Context: ...ward  if is_torch_flex_attn_available():     from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_a...

[View in documentation](modeling_moshi.py_docs.md)

### `transformers`

Occurrences: 19

Context: ... our [kv cache guide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidd...

[View in documentation](modeling_moshi.py_docs.md)

### `transformers.models.gemma.modeling_gemma.GemmaFlashAttention2`

Occurrences: 1

Context: ...put, attn_weights   # NO LONGER EXIST Copied from transformers.models.gemma.modeling_gemma.GemmaFlashAttention2 with Gemma->Moshi # TODO cyril: modular class Mos...

[View in documentation](modeling_moshi.py_docs.md)

### `transformers.models.gemma.modeling_gemma.GemmaForCausalLM.__init__`

Occurrences: 1

Context: ...     input_modalities = "text"      # Copied from transformers.models.gemma.modeling_gemma.GemmaForCausalLM.__init__ with Gemma->Moshi     def __init__(self, config):...

[View in documentation](modeling_moshi.py_docs.md)

### `transformers.models.gemma.modeling_gemma.GemmaRMSNorm`

Occurrences: 1

Context: ...Optional[torch.LongTensor] = None   # Copied from transformers.models.gemma.modeling_gemma.GemmaRMSNorm with Gemma->Moshi class MoshiRMSNorm(nn.Module): ...

[View in documentation](modeling_moshi.py_docs.md)

### `transformers.models.llama.modeling_llama.LlamaRotaryEmbedding`

Occurrences: 1

Context: ...            return self.linear(x)   # Copied from transformers.models.llama.modeling_llama.LlamaRotaryEmbedding with Llama->Moshi class MoshiRotaryEmbedding(nn.M...

[View in documentation](modeling_moshi.py_docs.md)

### `transformers.models.llama.modeling_llama.apply_rotary_pos_emb`

Occurrences: 1

Context: ...turn torch.cat((-x2, x1), dim=-1)   # Copied from transformers.models.llama.modeling_llama.apply_rotary_pos_emb def apply_rotary_pos_emb(q, k, cos, sin, position...

[View in documentation](modeling_moshi.py_docs.md)

### `transformers.models.llama.modeling_llama.repeat_kv`

Occurrences: 1

Context: ...idx)         return hidden_states   # Copied from transformers.models.llama.modeling_llama.repeat_kv def repeat_kv(hidden_states: torch.Tensor, n_rep:...

[View in documentation](modeling_moshi.py_docs.md)

### `transformers.models.llama.modeling_llama.rotate_half`

Occurrences: 1

Context: ...e=x.dtype), sin.to(dtype=x.dtype)   # Copied from transformers.models.llama.modeling_llama.rotate_half def rotate_half(x):     """Rotates half the hidde...

[View in documentation](modeling_moshi.py_docs.md)

### `transformers.models.mimi.modeling_mimi.MimiSdpaAttention`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.mimi.modeling_mimi.MimiSdpaAttention with Mimi->Moshi class MoshiSdpaAttention(MoshiAt...

[View in documentation](modeling_moshi.py_docs.md)

### `transformers.models.musicgen.modeling_musicgen.MusicgenForCausalLM.apply_delay_pattern_mask`

Occurrences: 1

Context: ...grad = False      @staticmethod     # Copied from transformers.models.musicgen.modeling_musicgen.MusicgenForCausalLM.apply_delay_pattern_mask     def apply_delay_pattern_mask(input_ids, decod...

[View in documentation](modeling_moshi.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...utput * self.weight.float()         return output.type_as(x)      def extra_repr(self):         return f"{t...

[View in documentation](modeling_moshi.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Any, Optional, Union  import torch import ...

[View in documentation](modeling_moshi.py_docs.md)

### `unconditional_inputs`

Occurrences: 11

Context: ...None and concat_unconditional_inputs:             unconditional_inputs = self.get_unconditional_inputs(num_samples=user_...

[View in documentation](modeling_moshi.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_moshi.py_docs.md)

### `use_cache`

Occurrences: 49

Context: ...t_key_values (`Cache`, *optional*, returned when `use_cache=True`):         Contains the model cache, used to...

[View in documentation](modeling_moshi.py_docs.md)

### `use_flexible_linear`

Occurrences: 21

Context: ...nit__(self, input_dim, output_dim, num_codebooks, use_flexible_linear=False):         super().__init__()          self....

[View in documentation](modeling_moshi.py_docs.md)

### `use_return_dict`

Occurrences: 4

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if self.gradient_checkpointing and self....

[View in documentation](modeling_moshi.py_docs.md)

### `use_rope`

Occurrences: 6

Context: ... Optional[int] = None, use_flexible_linear=False, use_rope=True):         super().__init__()         self.co...

[View in documentation](modeling_moshi.py_docs.md)

### `use_sliding_window`

Occurrences: 2

Context: ...ext_config()             if getattr(text_config, "use_sliding_window", True) and text_config.sliding_window is not Non...

[View in documentation](modeling_moshi.py_docs.md)

### `use_top_left_mask`

Occurrences: 1

Context: ...            is_causal=self.is_causal,             use_top_left_mask=self._flash_attn_uses_top_left_mask,         )   ...

[View in documentation](modeling_moshi.py_docs.md)

### `user_audio_codes`

Occurrences: 45

Context: ...nce used as a text prompt for the generation.     user_audio_codes (`torch.Tensor `of shape `(batch_size, num_codebo...

[View in documentation](modeling_moshi.py_docs.md)

### `user_delay_pattern_mask`

Occurrences: 10

Context: ...nconditional_inputs: bool = False,     ):         user_delay_pattern_mask = None         moshi_delay_pattern_mask = None   ...

[View in documentation](modeling_moshi.py_docs.md)

### `user_input`

Occurrences: 4

Context: ... inputs_embeds is None else inputs_embeds         user_input = user_audio_codes if user_input_values is None e...

[View in documentation](modeling_moshi.py_docs.md)

### `user_input_values`

Occurrences: 25

Context: ...ser prompt for the generation. Has priority over `user_input_values` and represents the audio "tokens" of `user_input...

[View in documentation](modeling_moshi.py_docs.md)

### `user_seq_length`

Occurrences: 5

Context: ...      # check if same sequence length             user_seq_length = user_input.shape[-1]             moshi_seq_leng...

[View in documentation](modeling_moshi.py_docs.md)

### `using_static_cache`

Occurrences: 6

Context: ...h() if past_key_values is not None else 0         using_static_cache = isinstance(past_key_values, StaticCache)       ...

[View in documentation](modeling_moshi.py_docs.md)

### `v_proj`

Occurrences: 4

Context: ...books, use_flexible_linear         )         self.v_proj = MoshiLinear(             self.hidden_size, self...

[View in documentation](modeling_moshi.py_docs.md)

### `value_states`

Occurrences: 31

Context: ...en_states, cache_position)  # Ignore copy         value_states = self.v_proj(hidden_states, cache_position)  # I...

[View in documentation](modeling_moshi.py_docs.md)

### `vocab_size`

Occurrences: 23

Context: ...ch tensor of shape `(batch_size*num_beams, config.vocab_size)`.     logits (`tuple(torch.FloatTensor)` *option...

[View in documentation](modeling_moshi.py_docs.md)

### `warning_once`

Occurrences: 5

Context: ...         if layer_idx is None:             logger.warning_once(                 f"Instantiating {self.__class__....

[View in documentation](modeling_moshi.py_docs.md)

