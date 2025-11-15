# Keywords: modular_t5gemma.py

**File**: `src/transformers/models/t5gemma/modular_t5gemma.py`
**Keywords extracted**: 248

---

## Keyword Index

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...port RopeParameters from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modular_t5gemma.py_docs.md)

### `BaseModelOutput`

Occurrences: 10

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPastAndCrossAttentions,  ...

[View in documentation](modular_t5gemma.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 3

Context: ...odeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPastAndCrossAttentions,     Seq2SeqLMOutput,     Seq2SeqModelOutput,    ...

[View in documentation](modular_t5gemma.py_docs.md)

### `BoolTensor`

Occurrences: 2

Context: ...e,         decoder_attention_mask: Optional[torch.BoolTensor] = None,         decoder_position_ids: Optional[t...

[View in documentation](modular_t5gemma.py_docs.md)

### `Cache`

Occurrences: 2

Context: ...initialization as init from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...config...

[View in documentation](modular_t5gemma.py_docs.md)

### `Callable`

Occurrences: 4

Context: ...ns under the License. from collections.abc import Callable from typing import Any, Optional, Union  import t...

[View in documentation](modular_t5gemma.py_docs.md)

### `DynamicCache`

Occurrences: 3

Context: ...ization as init from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...configuration_utils ...

[View in documentation](modular_t5gemma.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 6

Context: ...t from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...configuration_utils import PreTrainedConf...

[View in documentation](modular_t5gemma.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...xin from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpoint...

[View in documentation](modular_t5gemma.py_docs.md)

### `FloatTensor`

Occurrences: 14

Context: ...r] = None,         **kwargs,     ) -> tuple[torch.FloatTensor,]:         residual = hidden_states         hidde...

[View in documentation](modular_t5gemma.py_docs.md)

### `Gemma2Config`

Occurrences: 2

Context: ..._inputs from ..gemma2.configuration_gemma2 import Gemma2Config from ..gemma2.modeling_gemma2 import (     Gemma2...

[View in documentation](modular_t5gemma.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...import PreTrainedConfig from ...generation import GenerationMixin from ...modeling_flash_attention_utils import Fla...

[View in documentation](modular_t5gemma.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 3

Context: ...ashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modular_t5gemma.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 Google Inc. HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](modular_t5gemma.py_docs.md)

### `LongTensor`

Occurrences: 39

Context: ...sor] = None,         position_ids: Optional[torch.LongTensor] = None,         **kwargs,     ) -> tuple[torch.F...

[View in documentation](modular_t5gemma.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...t_checkpointing = False          self.layers = nn.ModuleList(             [T5GemmaEncoderLayer(config, layer_i...

[View in documentation](modular_t5gemma.py_docs.md)

### `NotImplementedError`

Occurrences: 2

Context: ...and inputs_embeds is not None):             raise NotImplementedError(                 f"Passing input embeddings is cu...

[View in documentation](modular_t5gemma.py_docs.md)

### `OutputRecorder`

Occurrences: 6

Context: ...uple,     logging, ) from ...utils.generic import OutputRecorder, check_model_inputs from ..gemma2.configuration_g...

[View in documentation](modular_t5gemma.py_docs.md)

### `PreTrainedConfig`

Occurrences: 7

Context: ...erDecoderCache from ...configuration_utils import PreTrainedConfig from ...generation import GenerationMixin from .....

[View in documentation](modular_t5gemma.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_t5gemma.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...ifierOutput, ) from ...modeling_rope_utils import RopeParameters from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modular_t5gemma.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...     Seq2SeqLMOutput,     Seq2SeqModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_ro...

[View in documentation](modular_t5gemma.py_docs.md)

### `T5GemmaClassificationHead`

Occurrences: 4

Context: ...dden_states)         return hidden_states   class T5GemmaClassificationHead(nn.Module):     """Head for sentence-level classi...

[View in documentation](modular_t5gemma.py_docs.md)

### `T5GemmaConfig`

Occurrences: 10

Context: ...     del self.use_bidirectional_attention   class T5GemmaConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](modular_t5gemma.py_docs.md)

### `T5GemmaCrossAttention`

Occurrences: 4

Context: ...       self.is_causal = config.is_decoder   class T5GemmaCrossAttention(Gemma2Attention):     def __init__(self, config: ...

[View in documentation](modular_t5gemma.py_docs.md)

### `T5GemmaDecoder`

Occurrences: 2

Context: ...ast_hidden_state=hidden_states,         )   class T5GemmaDecoder(T5GemmaPreTrainedModel):     _can_record_outputs ...

[View in documentation](modular_t5gemma.py_docs.md)

### `T5GemmaDecoderLayer`

Occurrences: 5

Context: ...dden_states)         return hidden_states   class T5GemmaDecoderLayer(GradientCheckpointingLayer):     """Decoder sub-l...

[View in documentation](modular_t5gemma.py_docs.md)

### `T5GemmaEncoder`

Occurrences: 3

Context: ....long         )     return attention_mask   class T5GemmaEncoder(T5GemmaPreTrainedModel):     _can_record_outputs ...

[View in documentation](modular_t5gemma.py_docs.md)

### `T5GemmaEncoderLayer`

Occurrences: 4

Context: ... + sliding_window)      return inner_mask   class T5GemmaEncoderLayer(GradientCheckpointingLayer):     """Encoder sub-l...

[View in documentation](modular_t5gemma.py_docs.md)

### `T5GemmaEncoderModel`

Occurrences: 6

Context: ...Model only support encoder-decoder modeling. Use `T5GemmaEncoderModel` instead.")          self.encoder = T5GemmaEncode...

[View in documentation](modular_t5gemma.py_docs.md)

### `T5GemmaForConditionalGeneration`

Occurrences: 2

Context: ...         )         return encoder_outputs   class T5GemmaForConditionalGeneration(T5GemmaPreTrainedModel, GenerationMixin):     _ti...

[View in documentation](modular_t5gemma.py_docs.md)

### `T5GemmaForSequenceClassification`

Occurrences: 2

Context: ...self._shift_right(labels)   @auto_docstring class T5GemmaForSequenceClassification(T5GemmaPreTrainedModel):     def __init__(self, c...

[View in documentation](modular_t5gemma.py_docs.md)

### `T5GemmaForTokenClassification`

Occurrences: 2

Context: ...ons=attentions,         )   @auto_docstring class T5GemmaForTokenClassification(T5GemmaPreTrainedModel):     def __init__(self, c...

[View in documentation](modular_t5gemma.py_docs.md)

### `T5GemmaLMHead`

Occurrences: 3

Context: ...dden_states)         return hidden_states   class T5GemmaLMHead(nn.Module):     """Head for language modeling (ge...

[View in documentation](modular_t5gemma.py_docs.md)

### `T5GemmaMLP`

Occurrences: 3

Context: ...s T5GemmaRMSNorm(Gemma2RMSNorm):     pass   class T5GemmaMLP(Gemma2MLP):     def __init__(self, config):      ...

[View in documentation](modular_t5gemma.py_docs.md)

### `T5GemmaModel`

Occurrences: 10

Context: ...iguration class to store the configuration of a [`T5GemmaModel`]. It is used to instantiate an T5Gemma     model...

[View in documentation](modular_t5gemma.py_docs.md)

### `T5GemmaModuleConfig`

Occurrences: 19

Context: ..."   logger = logging.get_logger(__name__)   class T5GemmaModuleConfig(Gemma2Config):     r"""     This is the configura...

[View in documentation](modular_t5gemma.py_docs.md)

### `T5GemmaModuleModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`T5GemmaModuleModel`]. It is used to instantiate an T5GemmaModule    ...

[View in documentation](modular_t5gemma.py_docs.md)

### `T5GemmaPreTrainedModel`

Occurrences: 9

Context: ...es)         return logits   @auto_docstring class T5GemmaPreTrainedModel(Gemma2PreTrainedModel):     config: T5GemmaConfig...

[View in documentation](modular_t5gemma.py_docs.md)

### `T5GemmaRMSNorm`

Occurrences: 13

Context: ...)         super().__setattr__(key, value)   class T5GemmaRMSNorm(Gemma2RMSNorm):     pass   class T5GemmaMLP(Gemma...

[View in documentation](modular_t5gemma.py_docs.md)

### `T5GemmaRotaryEmbedding`

Occurrences: 3

Context: ...j(hidden_states)         return down_proj   class T5GemmaRotaryEmbedding(Gemma2RotaryEmbedding):     pass   class T5GemmaS...

[View in documentation](modular_t5gemma.py_docs.md)

### `T5GemmaSelfAttention`

Occurrences: 7

Context: ...mbedding(Gemma2RotaryEmbedding):     pass   class T5GemmaSelfAttention(Gemma2Attention):     def __init__(self, config: ...

[View in documentation](modular_t5gemma.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...SeqModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_rope_utils import RopeParamet...

[View in documentation](modular_t5gemma.py_docs.md)

### `TransformersKwargs`

Occurrences: 8

Context: ...ng_utils import Unpack from ...utils import (     TransformersKwargs,     auto_docstring,     can_return_tuple,     lo...

[View in documentation](modular_t5gemma.py_docs.md)

### `Unpack`

Occurrences: 9

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import (     TransformersKwargs,   ...

[View in documentation](modular_t5gemma.py_docs.md)

### `ValueError`

Occurrences: 13

Context: ..._attention_hidden_size is None:             raise ValueError("Cross-attention needs cross_attention_hidden_siz...

[View in documentation](modular_t5gemma.py_docs.md)

### `__init__`

Occurrences: 32

Context: ... configuration = model.config     ```"""      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](modular_t5gemma.py_docs.md)

### `__setattr__`

Occurrences: 2

Context: ...on.         self.vocab_size = vocab_size      def __setattr__(self, key, value):         shared_attr_with_submo...

[View in documentation](modular_t5gemma.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...),         ],     }      @torch.no_grad()     def _init_weights(self, module):         # TODO: support initializa...

[View in documentation](modular_t5gemma.py_docs.md)

### `_shift_right`

Occurrences: 5

Context: ...:             init.zeros_(module.weight)      def _shift_right(self, input_ids):         """         Shifts inpu...

[View in documentation](modular_t5gemma.py_docs.md)

### `act_fn`

Occurrences: 1

Context: ...ef forward(self, x):         hidden_states = self.act_fn(self.gate_proj(x)) * self.up_proj(x)         hidd...

[View in documentation](modular_t5gemma.py_docs.md)

### `and_mask_function`

Occurrences: 1

Context: ...(self.config.sliding_window),                     and_mask_function=bidirectional_mask_function(attention_mask),     ...

[View in documentation](modular_t5gemma.py_docs.md)

### `attention_bias`

Occurrences: 6

Context: ...   with longer `max_position_embeddings`.         attention_bias (`bool`, defaults to `False`, *optional*, default...

[View in documentation](modular_t5gemma.py_docs.md)

### `attention_dropout`

Occurrences: 14

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_t5gemma.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...key_values.layers[self.layer_idx].values          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_t5gemma.py_docs.md)

### `attention_mask`

Occurrences: 51

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.Tensor],         encoder_hidden_s...

[View in documentation](modular_t5gemma.py_docs.md)

### `attention_type`

Occurrences: 4

Context: ...g         self.layer_idx = layer_idx         self.attention_type = config.layer_types[layer_idx]          self.sel...

[View in documentation](modular_t5gemma.py_docs.md)

### `attn_logit_softcapping`

Occurrences: 5

Context: ... applying tanh softcapping on the logits.         attn_logit_softcapping (`float`, *optional*, defaults to 50.0):         ...

[View in documentation](modular_t5gemma.py_docs.md)

### `attn_output`

Occurrences: 6

Context: ...CTIONS[self.config._attn_implementation]          attn_output, attn_weights = attention_interface(             ...

[View in documentation](modular_t5gemma.py_docs.md)

### `attn_weights`

Occurrences: 2

Context: ...onfig._attn_implementation]          attn_output, attn_weights = attention_interface(             self,         ...

[View in documentation](modular_t5gemma.py_docs.md)

### `auto_docstring`

Occurrences: 11

Context: ...rom ...utils import (     TransformersKwargs,     auto_docstring,     can_return_tuple,     logging, ) from ...uti...

[View in documentation](modular_t5gemma.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...a2PreTrainedModel):     config: T5GemmaConfig     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modular_t5gemma.py_docs.md)

### `batch_idx`

Occurrences: 3

Context: ...ional attention mask.     """      def inner_mask(batch_idx: int, head_idx: int, q_idx: int, kv_idx: int) -> ...

[View in documentation](modular_t5gemma.py_docs.md)

### `batch_size`

Occurrences: 11

Context: ...coder_position_ids (`torch.LongTensor` of shape `(batch_size, decoder_sequence_length)`, *optional*):         ...

[View in documentation](modular_t5gemma.py_docs.md)

### `bidirectional_mask_function`

Occurrences: 4

Context: ...t)         return attn_output, attn_weights   def bidirectional_mask_function(attention_mask: Optional[torch.Tensor]) -> Callab...

[View in documentation](modular_t5gemma.py_docs.md)

### `bos_token_id`

Occurrences: 7

Context: ...o 1):             End of stream token id.         bos_token_id (`int`, *optional*, defaults to 2):             B...

[View in documentation](modular_t5gemma.py_docs.md)

### `cache_position`

Occurrences: 22

Context: ...       use_cache: Optional[bool] = False,         cache_position: Optional[torch.LongTensor] = None,         encod...

[View in documentation](modular_t5gemma.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...n  from ... import initialization as init from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modular_t5gemma.py_docs.md)

### `can_return_tuple`

Occurrences: 6

Context: ...(     TransformersKwargs,     auto_docstring,     can_return_tuple,     logging, ) from ...utils.generic import Outp...

[View in documentation](modular_t5gemma.py_docs.md)

### `check_model_inputs`

Occurrences: 3

Context: ...g, ) from ...utils.generic import OutputRecorder, check_model_inputs from ..gemma2.configuration_gemma2 import Gemma2C...

[View in documentation](modular_t5gemma.py_docs.md)

### `classifier_dropout`

Occurrences: 4

Context: ...hidden_size = config.decoder.hidden_size          classifier_dropout = getattr(config, "classifier_dropout_rate", 0.1)...

[View in documentation](modular_t5gemma.py_docs.md)

### `classifier_dropout_rate`

Occurrences: 8

Context: ...io for all dropout layers (following T5).         classifier_dropout_rate (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_t5gemma.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...issions and # limitations under the License. from collections.abc import Callable from typing import Any, Optional,...

[View in documentation](modular_t5gemma.py_docs.md)

### `colwise_rep`

Occurrences: 1

Context: ...ens.weight"}     _tp_plan = {"lm_head.out_proj": "colwise_rep"}     _pp_plan = {"lm_head.out_proj": (["hidden_s...

[View in documentation](modular_t5gemma.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ... Cache, DynamicCache, EncoderDecoderCache from ...configuration_utils import PreTrainedConfig from ...generation import...

[View in documentation](modular_t5gemma.py_docs.md)

### `create_causal_mask`

Occurrences: 4

Context: ...    Gemma2RMSNorm,     Gemma2RotaryEmbedding,     create_causal_mask,     create_sliding_window_causal_mask,     eager...

[View in documentation](modular_t5gemma.py_docs.md)

### `create_sliding_window_causal_mask`

Occurrences: 3

Context: ...emma2RotaryEmbedding,     create_causal_mask,     create_sliding_window_causal_mask,     eager_attention_forward, )   _CHECKPOINT_FOR...

[View in documentation](modular_t5gemma.py_docs.md)

### `cross_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.cross_attention_cache          if past_key_values is None or not is_upd...

[View in documentation](modular_t5gemma.py_docs.md)

### `cross_attention_hidden_size`

Occurrences: 5

Context: ...ntion_dropout = attention_dropout         decoder.cross_attention_hidden_size = encoder.hidden_size         self.decoder = deco...

[View in documentation](modular_t5gemma.py_docs.md)

### `cross_attentions`

Occurrences: 5

Context: ...Recorder(T5GemmaSelfAttention, index=1),         "cross_attentions": OutputRecorder(T5GemmaCrossAttention, index=1),...

[View in documentation](modular_t5gemma.py_docs.md)

### `cross_attn`

Occurrences: 4

Context: ...ut = nn.Dropout(config.dropout_rate)         self.cross_attn = T5GemmaCrossAttention(config=config, layer_idx=...

[View in documentation](modular_t5gemma.py_docs.md)

### `cross_attn_mask_mapping`

Occurrences: 3

Context: ...kwargs),             }          if not isinstance(cross_attn_mask_mapping := encoder_attention_mask, dict):             mas...

[View in documentation](modular_t5gemma.py_docs.md)

### `curr_past_key_values`

Occurrences: 4

Context: ...values.is_updated.get(self.layer_idx)             curr_past_key_values = past_key_values.cross_attention_cache          ...

[View in documentation](modular_t5gemma.py_docs.md)

### `decoder_attention_mask`

Occurrences: 11

Context: ...t_ids: Optional[torch.LongTensor] = None,         decoder_attention_mask: Optional[torch.BoolTensor] = None,         decod...

[View in documentation](modular_t5gemma.py_docs.md)

### `decoder_attentions`

Occurrences: 5

Context: ...(decoder_outputs.last_hidden_state,),             decoder_attentions=decoder_outputs.attentions,             cross_att...

[View in documentation](modular_t5gemma.py_docs.md)

### `decoder_config`

Occurrences: 4

Context: ..._head(hidden_states[:, slice_indices, :])         decoder_config = self.get_decoder().config         if decoder_co...

[View in documentation](modular_t5gemma.py_docs.md)

### `decoder_hidden_states`

Occurrences: 5

Context: ...lues=decoder_outputs.past_key_values,             decoder_hidden_states=decoder_outputs.hidden_states             if kwar...

[View in documentation](modular_t5gemma.py_docs.md)

### `decoder_input_ids`

Occurrences: 24

Context: ...n_ids: Optional[torch.LongTensor] = None,         decoder_input_ids: Optional[torch.LongTensor] = None,         decod...

[View in documentation](modular_t5gemma.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 18

Context: ...ts_embeds: Optional[torch.Tensor] = None,         decoder_inputs_embeds: Optional[torch.Tensor] = None,         use_cache...

[View in documentation](modular_t5gemma.py_docs.md)

### `decoder_outputs`

Occurrences: 16

Context: ...ates = encoder_outputs.last_hidden_state          decoder_outputs = self.decoder(             input_ids=decoder_inp...

[View in documentation](modular_t5gemma.py_docs.md)

### `decoder_position_ids`

Occurrences: 15

Context: ..._mask: Optional[torch.BoolTensor] = None,         decoder_position_ids: Optional[torch.LongTensor] = None,         encod...

[View in documentation](modular_t5gemma.py_docs.md)

### `decoder_sequence_length`

Occurrences: 4

Context: ...on_ids (`torch.LongTensor` of shape `(batch_size, decoder_sequence_length)`, *optional*):             Indices of positions ...

[View in documentation](modular_t5gemma.py_docs.md)

### `decoder_start_token_id`

Occurrences: 4

Context: ...      Shifts input_ids to the right, prepends the decoder_start_token_id, and handles         pad_token_id replacement for...

[View in documentation](modular_t5gemma.py_docs.md)

### `down_proj`

Occurrences: 3

Context: ...dden_states = self.dropout(hidden_states)         down_proj = self.down_proj(hidden_states)         return do...

[View in documentation](modular_t5gemma.py_docs.md)

### `dropout_rate`

Occurrences: 14

Context: ...del is used as an encoder/decoder or not.         dropout_rate (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_t5gemma.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ..._mask,     create_sliding_window_causal_mask,     eager_attention_forward, )   _CHECKPOINT_FOR_DOC = "google/t5gemma-2b-2b-...

[View in documentation](modular_t5gemma.py_docs.md)

### `embed_tokens`

Occurrences: 5

Context: ...self.vocab_size = config.vocab_size          self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modular_t5gemma.py_docs.md)

### `encoder_attention_mask`

Occurrences: 7

Context: ...en_states: Optional[torch.Tensor] = None,         encoder_attention_mask: Optional[torch.Tensor] = None,         **kwargs,...

[View in documentation](modular_t5gemma.py_docs.md)

### `encoder_attentions`

Occurrences: 3

Context: ...states=encoder_outputs.hidden_states,             encoder_attentions=encoder_outputs.attentions,         )   @auto_doc...

[View in documentation](modular_t5gemma.py_docs.md)

### `encoder_decoder`

Occurrences: 2

Context: ...(`Optional`, *optional*):             Whether use encoder_decoder for sequence classification. When set to False, o...

[View in documentation](modular_t5gemma.py_docs.md)

### `encoder_hidden_shape`

Occurrences: 3

Context: ...pe = encoder_hidden_states.shape[:-1]             encoder_hidden_shape = (*encoder_input_shape, -1, self.head_dim)      ...

[View in documentation](modular_t5gemma.py_docs.md)

### `encoder_hidden_states`

Occurrences: 19

Context: ...  attention_mask: Optional[torch.Tensor],         encoder_hidden_states: Optional[torch.Tensor],         past_key_values:...

[View in documentation](modular_t5gemma.py_docs.md)

### `encoder_input_shape`

Occurrences: 2

Context: ...key_values is None or not is_updated:             encoder_input_shape = encoder_hidden_states.shape[:-1]             en...

[View in documentation](modular_t5gemma.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 3

Context: ...ons=decoder_outputs.cross_attentions,             encoder_last_hidden_state=encoder_outputs.last_hidden_state,             en...

[View in documentation](modular_t5gemma.py_docs.md)

### `encoder_outputs`

Occurrences: 18

Context: ...n_ids: Optional[torch.LongTensor] = None,         encoder_outputs: Optional[BaseModelOutput] = None,         past_k...

[View in documentation](modular_t5gemma.py_docs.md)

### `eos_token_id`

Occurrences: 5

Context: ...ults to 0):             Padding token id.         eos_token_id (`int`, *optional*, defaults to 1):             E...

[View in documentation](modular_t5gemma.py_docs.md)

### `final_logit_softcapping`

Occurrences: 7

Context: ...        Attention pattern for each layer.         final_logit_softcapping (`float`, *optional*, defaults to 30.0):         ...

[View in documentation](modular_t5gemma.py_docs.md)

### `forward`

Occurrences: 13

Context: ...ropout = nn.Dropout(config.dropout_rate)      def forward(self, x):         hidden_states = self.act_fn(sel...

[View in documentation](modular_t5gemma.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...GemmaModel     >>> t5gemma_config = T5GemmaConfig.from_pretrained("google/t5gemma-2b-2b-prefixlm-it")     >>> model...

[View in documentation](modular_t5gemma.py_docs.md)

### `full_attention`

Occurrences: 4

Context: ...      self_attn_mask_mapping = {                 "full_attention": create_causal_mask(                     **mask_...

[View in documentation](modular_t5gemma.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...elf, x):         hidden_states = self.act_fn(self.gate_proj(x)) * self.up_proj(x)         hidden_states = sel...

[View in documentation](modular_t5gemma.py_docs.md)

### `gelu_pytorch_tanh`

Occurrences: 4

Context: ...n (`str` or `function`, *optional*, defaults to `"gelu_pytorch_tanh"`):             The non-linear activation functio...

[View in documentation](modular_t5gemma.py_docs.md)

### `get_decoder`

Occurrences: 2

Context: ...self):         return self.model.encoder      def get_decoder(self):         return self.model.decoder      @ca...

[View in documentation](modular_t5gemma.py_docs.md)

### `get_encoder`

Occurrences: 2

Context: ...onfig.decoder)          self.post_init()      def get_encoder(self):         return self.encoder      def get_i...

[View in documentation](modular_t5gemma.py_docs.md)

### `get_input_embeddings`

Occurrences: 8

Context: ...coder(self):         return self.encoder      def get_input_embeddings(self):         return self.encoder.get_input_embe...

[View in documentation](modular_t5gemma.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...gle/t5gemma-2b-2b-prefixlm-it"   logger = logging.get_logger(__name__)   class T5GemmaModuleConfig(Gemma2Confi...

[View in documentation](modular_t5gemma.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...  self.lm_head.out_proj = new_embeddings      def get_output_embeddings(self):         return self.lm_head.out_proj      ...

[View in documentation](modular_t5gemma.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modular_t5gemma.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.gradient_checkpointing = False          self.layers = nn.ModuleList(    ...

[View in documentation](modular_t5gemma.py_docs.md)

### `head_dim`

Occurrences: 8

Context: ...ult to             `num_attention_heads`.         head_dim (`int`, *optional*, defaults to 256):            ...

[View in documentation](modular_t5gemma.py_docs.md)

### `head_idx`

Occurrences: 2

Context: ...mask.     """      def inner_mask(batch_idx: int, head_idx: int, q_idx: int, kv_idx: int) -> bool:         i...

[View in documentation](modular_t5gemma.py_docs.md)

### `hidden_activation`

Occurrences: 4

Context: ...            The attention head dimension.         hidden_activation (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](modular_t5gemma.py_docs.md)

### `hidden_shape`

Occurrences: 2

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)         query...

[View in documentation](modular_t5gemma.py_docs.md)

### `hidden_size`

Occurrences: 40

Context: ...assed when calling [`T5GemmaModuleModel`]         hidden_size (`int`, *optional*, defaults to 2304):           ...

[View in documentation](modular_t5gemma.py_docs.md)

### `hidden_states`

Occurrences: 118

Context: ....dropout_rate)      def forward(self, x):         hidden_states = self.act_fn(self.gate_proj(x)) * self.up_proj(x...

[View in documentation](modular_t5gemma.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...port torch import torch.nn as nn  from ... import initialization as init from ...cache_utils import Cache, Dynamic...

[View in documentation](modular_t5gemma.py_docs.md)

### `initializer_range`

Occurrences: 8

Context: ... that this model might ever be used with.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](modular_t5gemma.py_docs.md)

### `inner_mask`

Occurrences: 4

Context: ...es bidirectional attention mask.     """      def inner_mask(batch_idx: int, head_idx: int, q_idx: int, kv_idx...

[View in documentation](modular_t5gemma.py_docs.md)

### `input_embeds`

Occurrences: 3

Context: ...          "config": self.config,                 "input_embeds": inputs_embeds,                 "attention_mask"...

[View in documentation](modular_t5gemma.py_docs.md)

### `input_ids`

Occurrences: 48

Context: ...zeros_(module.weight)      def _shift_right(self, input_ids):         """         Shifts input_ids to the rig...

[View in documentation](modular_t5gemma.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...state is required for cross attention.")          input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modular_t5gemma.py_docs.md)

### `inputs_embeds`

Occurrences: 45

Context: ...n_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         **kw...

[View in documentation](modular_t5gemma.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`T5GemmaModuleModel`]      ...

[View in documentation](modular_t5gemma.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 9216):           ...

[View in documentation](modular_t5gemma.py_docs.md)

### `is_causal`

Occurrences: 2

Context: ... encoder selfattention is non-causal         self.is_causal = config.is_decoder   class T5GemmaCrossAttention...

[View in documentation](modular_t5gemma.py_docs.md)

### `is_decoder`

Occurrences: 4

Context: ...all models). Only             relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, d...

[View in documentation](modular_t5gemma.py_docs.md)

### `is_encoder_decoder`

Occurrences: 28

Context: ...           Configuration for the decoder.         is_encoder_decoder (bool, optional, *optional*, defaults to `True`):...

[View in documentation](modular_t5gemma.py_docs.md)

### `is_updated`

Occurrences: 4

Context: ...      if past_key_values is not None:             is_updated = past_key_values.is_updated.get(self.layer_idx) ...

[View in documentation](modular_t5gemma.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...tion_hidden_size to be specified.")          self.k_proj = nn.Linear(             config.cross_attention_h...

[View in documentation](modular_t5gemma.py_docs.md)

### `key_states`

Occurrences: 5

Context: ...coder_input_shape, -1, self.head_dim)             key_states = self.k_proj(encoder_hidden_states).view(encoder...

[View in documentation](modular_t5gemma.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...defaults to 4):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](modular_t5gemma.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...se class.     """      model_type = "t5gemma"     keys_to_ignore_at_inference = ["past_key_values"]     sub_configs = {"encoder...

[View in documentation](modular_t5gemma.py_docs.md)

### `kv_idx`

Occurrences: 5

Context: ...r_mask(batch_idx: int, head_idx: int, q_idx: int, kv_idx: int) -> bool:         if attention_mask is None:...

[View in documentation](modular_t5gemma.py_docs.md)

### `kwargs`

Occurrences: 37

Context: ...it_softcapping: Optional[float] = 50.0,         **kwargs,     ):         super().__init__(             voc...

[View in documentation](modular_t5gemma.py_docs.md)

### `last_hidden_state`

Occurrences: 18

Context: ...ates)         return BaseModelOutput(             last_hidden_state=hidden_states,         )   class T5GemmaDecoder(T...

[View in documentation](modular_t5gemma.py_docs.md)

### `last_non_pad_token`

Occurrences: 7

Context: ... if self.config.pad_token_id is None:             last_non_pad_token = -1         elif input_ids is not None:         ...

[View in documentation](modular_t5gemma.py_docs.md)

### `layer_idx`

Occurrences: 27

Context: ...  def __init__(self, config: T5GemmaModuleConfig, layer_idx: int):         super().__init__(config, layer_idx...

[View in documentation](modular_t5gemma.py_docs.md)

### `layer_module`

Occurrences: 6

Context: ...ary_emb(hidden_states, position_ids)          for layer_module in self.layers[: self.config.num_hidden_layers]: ...

[View in documentation](modular_t5gemma.py_docs.md)

### `layer_name`

Occurrences: 3

Context: ...    OutputRecorder(T5GemmaSelfAttention, index=1, layer_name="self_attn"),             OutputRecorder(T5GemmaS...

[View in documentation](modular_t5gemma.py_docs.md)

### `layer_type`

Occurrences: 1

Context: ...         del self.sliding_window         del self.layer_type         self.is_causal = False          if config...

[View in documentation](modular_t5gemma.py_docs.md)

### `layer_types`

Occurrences: 6

Context: .... This is the size of the sliding window.         layer_types (`list`, *optional*):             Attention patte...

[View in documentation](modular_t5gemma.py_docs.md)

### `lm_head`

Occurrences: 7

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.out_proj.weight": "model.decoder.embed_tokens.wei...

[View in documentation](modular_t5gemma.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modular_t5gemma.py_docs.md)

### `loss_function`

Occurrences: 3

Context: ...ly perform masked lm loss             loss = self.loss_function(logits, labels, self.vocab_size, **kwargs)       ...

[View in documentation](modular_t5gemma.py_docs.md)

### `loss_type`

Occurrences: 1

Context: ...ecoder.hidden_size, self.vocab_size)         self.loss_type = "ForMaskedLM"          self.post_init()      de...

[View in documentation](modular_t5gemma.py_docs.md)

### `make_default_2d_attention_mask`

Occurrences: 3

Context: ...token_id)          return shifted_input_ids   def make_default_2d_attention_mask(     token_ids: Optional[torch.LongTensor],     h...

[View in documentation](modular_t5gemma.py_docs.md)

### `mask_kwargs`

Occurrences: 8

Context: ...ask_mapping := attention_mask, dict):             mask_kwargs = {                 "config": self.config,       ...

[View in documentation](modular_t5gemma.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...abels by `pad_token_id`         shifted_input_ids.masked_fill_(shifted_input_ids == -100, pad_token_id)         ...

[View in documentation](modular_t5gemma.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion of the `"gelu"` activation function.         max_position_embeddings (`int`, *optional*, defaults to 8192):           ...

[View in documentation](modular_t5gemma.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... to the PreTrainedConfig base class.     """      model_type = "t5gemma"     keys_to_ignore_at_inference = ["p...

[View in documentation](modular_t5gemma.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modular_t5gemma.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modular_t5gemma.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modular_t5gemma.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...ifierOutput,     TokenClassifierOutput, ) from ...modeling_rope_utils import RopeParameters from ...modeling_utils impo...

[View in documentation](modular_t5gemma.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...modeling_rope_utils import RopeParameters from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modular_t5gemma.py_docs.md)

### `n_positions`

Occurrences: 4

Context: ...cted in the range `[0,             config.decoder.n_positions - 1]`. [What are position IDs?](../glossary#posit...

[View in documentation](modular_t5gemma.py_docs.md)

### `new_embeddings`

Occurrences: 6

Context: ..._embeddings()      def set_input_embeddings(self, new_embeddings):         return self.encoder.set_input_embedding...

[View in documentation](modular_t5gemma.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ...o the right         shifted_input_ids = input_ids.new_zeros(input_ids.shape)         shifted_input_ids[..., 1...

[View in documentation](modular_t5gemma.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ..._name="cross_attn"),         ],     }      @torch.no_grad()     def _init_weights(self, module):         # ...

[View in documentation](modular_t5gemma.py_docs.md)

### `non_pad_mask`

Occurrences: 2

Context: ...ken that is not equal to pad_token_id             non_pad_mask = (input_ids != self.config.pad_token_id).to(logi...

[View in documentation](modular_t5gemma.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...hidden layers in the Transformer decoder.         num_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](modular_t5gemma.py_docs.md)

### `num_hidden_layers`

Occurrences: 8

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 26):             ...

[View in documentation](modular_t5gemma.py_docs.md)

### `num_key_value_heads`

Occurrences: 8

Context: ...tention layer in the Transformer decoder.         num_key_value_heads (`int`, *optional*, defaults to 4):             T...

[View in documentation](modular_t5gemma.py_docs.md)

### `num_labels`

Occurrences: 14

Context: ...sks."""      def __init__(self, hidden_size: int, num_labels: int, classifier_dropout_rate: float = 0.0):     ...

[View in documentation](modular_t5gemma.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...hape, -1).contiguous()         attn_output = self.o_proj(attn_output)         return attn_output, attn_wei...

[View in documentation](modular_t5gemma.py_docs.md)

### `or_mask_function`

Occurrences: 3

Context: ...               **mask_kwargs,                     or_mask_function=bidirectional_mask_function(attention_mask),     ...

[View in documentation](modular_t5gemma.py_docs.md)

### `out_proj`

Occurrences: 16

Context: ...n.Dropout(p=classifier_dropout_rate)         self.out_proj = nn.Linear(hidden_size, num_labels)      def for...

[View in documentation](modular_t5gemma.py_docs.md)

### `output_attentions`

Occurrences: 1

Context: ...             "output_hidden_states",             "output_attentions",             "_attn_implementation",            ...

[View in documentation](modular_t5gemma.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ...     shared_attr_with_submodules = [             "output_hidden_states",             "output_attentions",             "_...

[View in documentation](modular_t5gemma.py_docs.md)

### `pad_token_id`

Occurrences: 24

Context: ...    relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, defaults to 0):             P...

[View in documentation](modular_t5gemma.py_docs.md)

### `padding_idx`

Occurrences: 4

Context: ...g):         super().__init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = c...

[View in documentation](modular_t5gemma.py_docs.md)

### `past_key_values`

Occurrences: 41

Context: ...e = "t5gemma"     keys_to_ignore_at_inference = ["past_key_values"]     sub_configs = {"encoder": T5GemmaModuleConf...

[View in documentation](modular_t5gemma.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...))         if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modular_t5gemma.py_docs.md)

### `pooled_logits`

Occurrences: 4

Context: ...ion with `inputs_embeds.`"             )          pooled_logits = logits[torch.arange(batch_size, device=logits.d...

[View in documentation](modular_t5gemma.py_docs.md)

### `position_embeddings`

Occurrences: 10

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modular_t5gemma.py_docs.md)

### `position_ids`

Occurrences: 41

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_t5gemma.py_docs.md)

### `post_cross_attn_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_cross_attn_layernorm = T5GemmaRMSNorm(config.hidden_size, eps=config.r...

[View in documentation](modular_t5gemma.py_docs.md)

### `post_feedforward_layernorm`

Occurrences: 4

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_feedforward_layernorm = T5GemmaRMSNorm(config.hidden_size, eps=config.r...

[View in documentation](modular_t5gemma.py_docs.md)

### `post_init`

Occurrences: 7

Context: ...e weights and apply final processing         self.post_init()      @check_model_inputs()     def forward(    ...

[View in documentation](modular_t5gemma.py_docs.md)

### `post_self_attn_layernorm`

Occurrences: 4

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_self_attn_layernorm = T5GemmaRMSNorm(config.hidden_size, eps=config.r...

[View in documentation](modular_t5gemma.py_docs.md)

### `pre_cross_attn_layernorm`

Occurrences: 2

Context: ...(config=config, layer_idx=layer_idx)         self.pre_cross_attn_layernorm = T5GemmaRMSNorm(config.hidden_size, eps=config.r...

[View in documentation](modular_t5gemma.py_docs.md)

### `pre_feedforward_layernorm`

Occurrences: 4

Context: ...       self.mlp = T5GemmaMLP(config)         self.pre_feedforward_layernorm = T5GemmaRMSNorm(config.hidden_size, eps=config.r...

[View in documentation](modular_t5gemma.py_docs.md)

### `pre_self_attn_layernorm`

Occurrences: 4

Context: ...      layer_idx=layer_idx,         )         self.pre_self_attn_layernorm = T5GemmaRMSNorm(config.hidden_size, eps=config.r...

[View in documentation](modular_t5gemma.py_docs.md)

### `prepare_decoder_input_ids_from_labels`

Occurrences: 1

Context: ...er_outputs.encoder_attentions,         )      def prepare_decoder_input_ids_from_labels(self, labels: torch.Tensor):         return self....

[View in documentation](modular_t5gemma.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import (     Transfor...

[View in documentation](modular_t5gemma.py_docs.md)

### `q_idx`

Occurrences: 4

Context: ...    def inner_mask(batch_idx: int, head_idx: int, q_idx: int, kv_idx: int) -> bool:         if attention_...

[View in documentation](modular_t5gemma.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...e, -1, self.head_dim)         query_states = self.q_proj(hidden_states).view(hidden_shape).transpose(1, 2)...

[View in documentation](modular_t5gemma.py_docs.md)

### `query_pre_attn_scalar`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         query_pre_attn_scalar (`float`, *optional*, defaults to 256):          ...

[View in documentation](modular_t5gemma.py_docs.md)

### `query_states`

Occurrences: 2

Context: ...shape = (*input_shape, -1, self.head_dim)         query_states = self.q_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_t5gemma.py_docs.md)

### `rms_norm_eps`

Occurrences: 16

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](modular_t5gemma.py_docs.md)

### `rope_parameters`

Occurrences: 4

Context: ...         Whether to tie weight embeddings         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](modular_t5gemma.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](modular_t5gemma.py_docs.md)

### `rotary_emb`

Occurrences: 4

Context: ...ut = nn.Dropout(config.dropout_rate)         self.rotary_emb = T5GemmaRotaryEmbedding(config=config)          ...

[View in documentation](modular_t5gemma.py_docs.md)

### `self_attention_cache`

Occurrences: 2

Context: ..._ids,             past_key_values=past_key_values.self_attention_cache if past_key_values is not None else None,        ...

[View in documentation](modular_t5gemma.py_docs.md)

### `self_attn`

Occurrences: 5

Context: ...ype = config.layer_types[layer_idx]          self.self_attn = T5GemmaSelfAttention(             config=config...

[View in documentation](modular_t5gemma.py_docs.md)

### `self_attn_mask_mapping`

Occurrences: 6

Context: ...f.config.pad_token_id)          if not isinstance(self_attn_mask_mapping := attention_mask, dict):             mask_kwargs...

[View in documentation](modular_t5gemma.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modular_t5gemma.py_docs.md)

### `set_input_embeddings`

Occurrences: 8

Context: ...turn self.encoder.get_input_embeddings()      def set_input_embeddings(self, new_embeddings):         return self.encode...

[View in documentation](modular_t5gemma.py_docs.md)

### `set_output_embeddings`

Occurrences: 1

Context: ... "ForMaskedLM"          self.post_init()      def set_output_embeddings(self, new_embeddings):         self.lm_head.out_p...

[View in documentation](modular_t5gemma.py_docs.md)

### `shared_attr_with_submodules`

Occurrences: 2

Context: ...e      def __setattr__(self, key, value):         shared_attr_with_submodules = [             "output_hidden_states",          ...

[View in documentation](modular_t5gemma.py_docs.md)

### `shifted_input_ids`

Occurrences: 6

Context: .... ")          # shift inputs to the right         shifted_input_ids = input_ids.new_zeros(input_ids.shape)         sh...

[View in documentation](modular_t5gemma.py_docs.md)

### `shifting`

Occurrences: 1

Context: ...ds is None:             # get decoder inputs from shifting lm labels to the right             decoder_input_...

[View in documentation](modular_t5gemma.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modular_t5gemma.py_docs.md)

### `sliding_attention`

Occurrences: 2

Context: ...ention_mask),                 ),                 "sliding_attention": create_sliding_window_causal_mask(             ...

[View in documentation](modular_t5gemma.py_docs.md)

### `sliding_window`

Occurrences: 10

Context: ...aling factor used on the attention scores         sliding_window (`int`, *optional*, defaults to 4096):           ...

[View in documentation](modular_t5gemma.py_docs.md)

### `sliding_window_bidirectional_mask_function`

Occurrences: 2

Context: ..._idx].to(torch.bool)      return inner_mask   def sliding_window_bidirectional_mask_function(sliding_window: int) -> Callable:     """     Thi...

[View in documentation](modular_t5gemma.py_docs.md)

### `special_token_key`

Occurrences: 4

Context: ..._size         self.decoder = decoder          for special_token_key in ["bos_token_id", "pad_token_id", "eos_token_id...

[View in documentation](modular_t5gemma.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     sub_configs = {"encoder": T5GemmaModuleConfig, "decoder": T5G...

[View in documentation](modular_t5gemma.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...T5GemmaConfig     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = ["T5GemmaEncoderLa...

[View in documentation](modular_t5gemma.py_docs.md)

### `tie_word_embeddings`

Occurrences: 9

Context: ...            Beginning of stream token id.         tie_word_embeddings (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_t5gemma.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...          encoder = T5GemmaModuleConfig(**encoder.to_dict())         decoder = T5GemmaModuleConfig(**decode...

[View in documentation](modular_t5gemma.py_docs.md)

### `token_ids`

Occurrences: 3

Context: ...put_ids   def make_default_2d_attention_mask(     token_ids: Optional[torch.LongTensor],     hidden_states: t...

[View in documentation](modular_t5gemma.py_docs.md)

### `token_indices`

Occurrences: 2

Context: ...en_id).to(logits.device, torch.int32)             token_indices = torch.arange(input_ids.shape[-1], device=logits...

[View in documentation](modular_t5gemma.py_docs.md)

### `torch`

Occurrences: 110

Context: ...e from typing import Any, Optional, Union  import torch import torch.nn as nn  from ... import initializa...

[View in documentation](modular_t5gemma.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ... import Any, Optional, Union  import torch import torch.nn as nn  from ... import initialization as init fro...

[View in documentation](modular_t5gemma.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...the attention scores.      ```python     >>> from transformers import T5GemmaModuleModel, T5GemmaModuleConfig   ...

[View in documentation](modular_t5gemma.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](modular_t5gemma.py_docs.md)

### `typing`

Occurrences: 1

Context: ...icense. from collections.abc import Callable from typing import Any, Optional, Union  import torch import ...

[View in documentation](modular_t5gemma.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ...en_states = self.act_fn(self.gate_proj(x)) * self.up_proj(x)         hidden_states = self.dropout(hidden_st...

[View in documentation](modular_t5gemma.py_docs.md)

### `use_bidirectional_attention`

Occurrences: 1

Context: ...            **kwargs,         )          del self.use_bidirectional_attention   class T5GemmaConfig(PreTrainedConfig):     r"""...

[View in documentation](modular_t5gemma.py_docs.md)

### `use_cache`

Occurrences: 24

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_t5gemma.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.v_proj = nn.Linear(             config.cross_attention_h...

[View in documentation](modular_t5gemma.py_docs.md)

### `value_states`

Occurrences: 5

Context: ...encoder_hidden_shape).transpose(1, 2)             value_states = self.v_proj(encoder_hidden_states).view(encoder...

[View in documentation](modular_t5gemma.py_docs.md)

### `vocab_size`

Occurrences: 23

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 256000):         ...

[View in documentation](modular_t5gemma.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...       last_non_pad_token = -1             logger.warning_once(                 f"{self.__class__.__name__} will...

[View in documentation](modular_t5gemma.py_docs.md)

