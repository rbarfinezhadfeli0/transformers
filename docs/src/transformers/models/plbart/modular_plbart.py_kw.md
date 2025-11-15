# Keywords: modular_plbart.py

**File**: `src/transformers/models/plbart/modular_plbart.py`
**Keywords extracted**: 125

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 7

Context: ...ary.              Indices can be obtained using [`AutoTokenizer`] or [`PLBartMultiTokenizer`] depending on the ch...

[View in documentation](modular_plbart.py_docs.md)

### `BartClassificationHead`

Occurrences: 2

Context: ..._docstring from ..bart.modeling_bart import (     BartClassificationHead,     BartDecoder,     BartEncoder,     BartForCau...

[View in documentation](modular_plbart.py_docs.md)

### `BartDecoder`

Occurrences: 2

Context: ...ing_bart import (     BartClassificationHead,     BartDecoder,     BartEncoder,     BartForCausalLM,     BartSc...

[View in documentation](modular_plbart.py_docs.md)

### `BartEncoder`

Occurrences: 2

Context: ...     BartClassificationHead,     BartDecoder,     BartEncoder,     BartForCausalLM,     BartScaledWordEmbedding...

[View in documentation](modular_plbart.py_docs.md)

### `BartScaledWordEmbedding`

Occurrences: 2

Context: ...ecoder,     BartEncoder,     BartForCausalLM,     BartScaledWordEmbedding, ) from ..bigbird_pegasus.modeling_bigbird_pegasu...

[View in documentation](modular_plbart.py_docs.md)

### `BaseModelOutput`

Occurrences: 4

Context: ...rationMixin from ...modeling_outputs import (     BaseModelOutput,     Seq2SeqLMOutput,     Seq2SeqModelOutput, ) f...

[View in documentation](modular_plbart.py_docs.md)

### `BigBirdPegasusForSequenceClassification`

Occurrences: 2

Context: .....bigbird_pegasus.modeling_bigbird_pegasus import BigBirdPegasusForSequenceClassification from ..mbart.modeling_mbart import shift_tokens_r...

[View in documentation](modular_plbart.py_docs.md)

### `Cache`

Occurrences: 3

Context: ...port CrossEntropyLoss  from ...cache_utils import Cache from ...generation import GenerationMixin from .....

[View in documentation](modular_plbart.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import CrossEntropyLoss  from ...cache_utils import Cache from ...generat...

[View in documentation](modular_plbart.py_docs.md)

### `FloatTensor`

Occurrences: 6

Context: ...one,         encoder_outputs: Optional[list[torch.FloatTensor]] = None,         past_key_values: Optional[Cache...

[View in documentation](modular_plbart.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ache_utils import Cache from ...generation import GenerationMixin from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modular_plbart.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ..., UCLA NLP, The Facebook AI Research Team and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modular_plbart.py_docs.md)

### `LongTensor`

Occurrences: 17

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.L...

[View in documentation](modular_plbart.py_docs.md)

### `Optional`

Occurrences: 29

Context: ... PLBART model."""  import math from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modular_plbart.py_docs.md)

### `PLBartClassificationHead`

Occurrences: 1

Context: ...s_right(labels, self.config.pad_token_id)   class PLBartClassificationHead(BartClassificationHead):     pass   class PLBartF...

[View in documentation](modular_plbart.py_docs.md)

### `PLBartConfig`

Occurrences: 4

Context: ...ft_tokens_right from .configuration_plbart import PLBartConfig   class PLBartScaledWordEmbedding(BartScaledWordE...

[View in documentation](modular_plbart.py_docs.md)

### `PLBartDecoder`

Occurrences: 2

Context: ...lass PLBartEncoder(BartEncoder):     pass   class PLBartDecoder(BartDecoder):     pass   @auto_docstring class PL...

[View in documentation](modular_plbart.py_docs.md)

### `PLBartEncoder`

Occurrences: 2

Context: ...dpa = True     _supports_flex_attn = True   class PLBartEncoder(BartEncoder):     pass   class PLBartDecoder(Bart...

[View in documentation](modular_plbart.py_docs.md)

### `PLBartForCausalLM`

Occurrences: 4

Context: ..."         super().forward(**super_kwargs)   class PLBartForCausalLM(BartForCausalLM):     @auto_docstring     def for...

[View in documentation](modular_plbart.py_docs.md)

### `PLBartForConditionalGeneration`

Occurrences: 4

Context: ...t, text-to-code and code-to-code.     """ ) class PLBartForConditionalGeneration(PLBartPreTrainedModel, GenerationMixin):     base...

[View in documentation](modular_plbart.py_docs.md)

### `PLBartForSequenceClassification`

Occurrences: 2

Context: ...ionHead(BartClassificationHead):     pass   class PLBartForSequenceClassification(BigBirdPegasusForSequenceClassification):     def...

[View in documentation](modular_plbart.py_docs.md)

### `PLBartModel`

Occurrences: 3

Context: ...er(BartDecoder):     pass   @auto_docstring class PLBartModel(PLBartPreTrainedModel):     _tied_weights_keys = ...

[View in documentation](modular_plbart.py_docs.md)

### `PLBartPreTrainedModel`

Occurrences: 4

Context: ...dWordEmbedding):     pass   @auto_docstring class PLBartPreTrainedModel(PreTrainedModel):     config: PLBartConfig     ba...

[View in documentation](modular_plbart.py_docs.md)

### `PLBartScaledWordEmbedding`

Occurrences: 2

Context: ....configuration_plbart import PLBartConfig   class PLBartScaledWordEmbedding(BartScaledWordEmbedding):     pass   @auto_docstr...

[View in documentation](modular_plbart.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...q2SeqModelOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring from ..bart.m...

[View in documentation](modular_plbart.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 6

Context: ...`] depending on the checkpoint.             See [`PreTrainedTokenizer.encode`] and [`PreTrainedTokenizer.__call__`] for...

[View in documentation](modular_plbart.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch PLBART model."""  import math from typing import ...

[View in documentation](modular_plbart.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...d_tokens.weight": "shared.weight",     }      def __init__(self, config: PLBartConfig):         super().__in...

[View in documentation](modular_plbart.py_docs.md)

### `_resize_final_logits_bias`

Occurrences: 2

Context: ..., pad_to_multiple_of, mean_resizing)         self._resize_final_logits_bias(new_embeddings.weight.shape[0])         return ne...

[View in documentation](modular_plbart.py_docs.md)

### `add_cross_attention`

Occurrences: 1

Context: ...orCausalLM.from_pretrained("uclanlp/plbart-base", add_cross_attention=False)         >>> assert model.config.is_decoder...

[View in documentation](modular_plbart.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...> en_XX"         >>> input_ids = tokenizer([TXT], add_special_tokens=False, return_tensors="pt").input_ids          >>...

[View in documentation](modular_plbart.py_docs.md)

### `attention_mask`

Occurrences: 8

Context: ...t_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.LongTensor] = None,         decod...

[View in documentation](modular_plbart.py_docs.md)

### `auto_docstring`

Occurrences: 7

Context: ...utils import PreTrainedModel from ...utils import auto_docstring from ..bart.modeling_bart import (     BartClassi...

[View in documentation](modular_plbart.py_docs.md)

### `base_model_prefix`

Occurrences: 2

Context: ...el(PreTrainedModel):     config: PLBartConfig     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modular_plbart.py_docs.md)

### `batch_size`

Occurrences: 9

Context: ... decoder_input_ids (`torch.LongTensor` of shape `(batch_size, target_sequence_length)`, *optional*):          ...

[View in documentation](modular_plbart.py_docs.md)

### `bigbird_pegasus`

Occurrences: 1

Context: ...orCausalLM,     BartScaledWordEmbedding, ) from ..bigbird_pegasus.modeling_bigbird_pegasus import BigBirdPegasusFor...

[View in documentation](modular_plbart.py_docs.md)

### `cache_position`

Occurrences: 6

Context: ...      return_dict: Optional[bool] = None,         cache_position: Optional[torch.LongTensor] = None,     ) -> Unio...

[View in documentation](modular_plbart.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...nn from torch.nn import CrossEntropyLoss  from ...cache_utils import Cache from ...generation import Generation...

[View in documentation](modular_plbart.py_docs.md)

### `configuration_plbart`

Occurrences: 1

Context: ...rt.modeling_mbart import shift_tokens_right from .configuration_plbart import PLBartConfig   class PLBartScaledWordEmbed...

[View in documentation](modular_plbart.py_docs.md)

### `cross_attentions`

Occurrences: 4

Context: ...ttentions=decoder_outputs.attentions,             cross_attentions=decoder_outputs.cross_attentions,             enc...

[View in documentation](modular_plbart.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...puts.attentions,         )   @auto_docstring(     custom_intro="""     The PLBART Model with a language modeling...

[View in documentation](modular_plbart.py_docs.md)

### `d_model`

Occurrences: 3

Context: ...vocab_size         embed_scale = math.sqrt(config.d_model) if config.scale_embedding else 1.0         self....

[View in documentation](modular_plbart.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...ts of (dec_features, past_key_values, dec_hidden, dec_attn)         decoder_outputs = self.decoder(         ...

[View in documentation](modular_plbart.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...        )          # decoder outputs consists of (dec_features, past_key_values, dec_hidden, dec_attn)         d...

[View in documentation](modular_plbart.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...tputs consists of (dec_features, past_key_values, dec_hidden, dec_attn)         decoder_outputs = self.decoder...

[View in documentation](modular_plbart.py_docs.md)

### `decoder_attention_mask`

Occurrences: 8

Context: ...t_ids: Optional[torch.LongTensor] = None,         decoder_attention_mask: Optional[torch.Tensor] = None,         encoder_o...

[View in documentation](modular_plbart.py_docs.md)

### `decoder_attentions`

Occurrences: 3

Context: ...states=decoder_outputs.hidden_states,             decoder_attentions=decoder_outputs.attentions,             cross_att...

[View in documentation](modular_plbart.py_docs.md)

### `decoder_hidden_states`

Occurrences: 3

Context: ...lues=decoder_outputs.past_key_values,             decoder_hidden_states=decoder_outputs.hidden_states,             decode...

[View in documentation](modular_plbart.py_docs.md)

### `decoder_input_ids`

Occurrences: 29

Context: ..._mask: Optional[torch.LongTensor] = None,         decoder_input_ids: Optional[torch.LongTensor] = None,         decod...

[View in documentation](modular_plbart.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 7

Context: ...beds: Optional[torch.FloatTensor] = None,         decoder_inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modular_plbart.py_docs.md)

### `decoder_outputs`

Occurrences: 7

Context: ...s, past_key_values, dec_hidden, dec_attn)         decoder_outputs = self.decoder(             input_ids=decoder_inp...

[View in documentation](modular_plbart.py_docs.md)

### `embed_scale`

Occurrences: 3

Context: ... = config.pad_token_id, config.vocab_size         embed_scale = math.sqrt(config.d_model) if config.scale_embed...

[View in documentation](modular_plbart.py_docs.md)

### `embed_tokens`

Occurrences: 4

Context: ...del):     _tied_weights_keys = {         "encoder.embed_tokens.weight": "shared.weight",         "decoder.embed_...

[View in documentation](modular_plbart.py_docs.md)

### `encoder_attention_mask`

Occurrences: 1

Context: ...der_hidden_states=encoder_outputs[0],             encoder_attention_mask=attention_mask,             past_key_values=past_...

[View in documentation](modular_plbart.py_docs.md)

### `encoder_attentions`

Occurrences: 3

Context: ...states=encoder_outputs.hidden_states,             encoder_attentions=encoder_outputs.attentions,         )   @auto_doc...

[View in documentation](modular_plbart.py_docs.md)

### `encoder_hidden_states`

Occurrences: 4

Context: ...ttention_mask=decoder_attention_mask,             encoder_hidden_states=encoder_outputs[0],             encoder_attention...

[View in documentation](modular_plbart.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 3

Context: ...ons=decoder_outputs.cross_attentions,             encoder_last_hidden_state=encoder_outputs.last_hidden_state,             en...

[View in documentation](modular_plbart.py_docs.md)

### `encoder_outputs`

Occurrences: 19

Context: ...tion_mask: Optional[torch.Tensor] = None,         encoder_outputs: Optional[list[torch.FloatTensor]] = None,       ...

[View in documentation](modular_plbart.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...          >>> logits = outputs.logits         >>> expected_shape = [1, inputs.input_ids.shape[-1], model.config.vo...

[View in documentation](modular_plbart.py_docs.md)

### `extra_bias`

Occurrences: 2

Context: ...ias[:, :new_num_tokens]         else:             extra_bias = torch.zeros((1, new_num_tokens - old_num_tokens...

[View in documentation](modular_plbart.py_docs.md)

### `final_logits_bias`

Occurrences: 8

Context: ...= "model"     _keys_to_ignore_on_load_missing = ["final_logits_bias"]     _tied_weights_keys = {         "lm_head.wei...

[View in documentation](modular_plbart.py_docs.md)

### `forward`

Occurrences: 6

Context: ... return self.encoder      @auto_docstring     def forward(         self,         input_ids: Optional[torch....

[View in documentation](modular_plbart.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...       >>> model = PLBartForConditionalGeneration.from_pretrained("uclanlp/plbart-base")         >>> tokenizer = Au...

[View in documentation](modular_plbart.py_docs.md)

### `get_decoder`

Occurrences: 2

Context: ...         return self.model.get_encoder()      def get_decoder(self):         return self.model.get_decoder()   ...

[View in documentation](modular_plbart.py_docs.md)

### `get_encoder`

Occurrences: 3

Context: ... self.decoder.embed_tokens = self.shared      def get_encoder(self):         return self.encoder      @auto_doc...

[View in documentation](modular_plbart.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...ecoder(config)          self.post_init()      def get_input_embeddings(self):         return self.shared      def set_in...

[View in documentation](modular_plbart.py_docs.md)

### `hidden_states`

Occurrences: 3

Context: ..._hidden_state=encoder_outputs[0],                 hidden_states=encoder_outputs[1] if len(encoder_outputs) > 1 el...

[View in documentation](modular_plbart.py_docs.md)

### `input_ids`

Occurrences: 18

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modular_plbart.py_docs.md)

### `inputs_embeds`

Occurrences: 7

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         deco...

[View in documentation](modular_plbart.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ..._attention=False)         >>> assert model.config.is_decoder, f"{model.__class__} has to be configured as a de...

[View in documentation](modular_plbart.py_docs.md)

### `last_hidden_state`

Occurrences: 4

Context: ...ncoder_outputs = BaseModelOutput(                 last_hidden_state=encoder_outputs[0],                 hidden_states...

[View in documentation](modular_plbart.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...logits_bias"]     _tied_weights_keys = {         "lm_head.weight": "model.shared.weight",     }      def __...

[View in documentation](modular_plbart.py_docs.md)

### `lm_logits`

Occurrences: 7

Context: ... cache_position=cache_position,         )         lm_logits = self.lm_head(outputs[0])         lm_logits = lm...

[View in documentation](modular_plbart.py_docs.md)

### `loss_fct`

Occurrences: 2

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss()             masked_lm_loss =...

[View in documentation](modular_plbart.py_docs.md)

### `mask_token_id`

Occurrences: 1

Context: ...    >>> masked_index = (input_ids[0] == tokenizer.mask_token_id).nonzero().item()         >>> probs = logits[0, m...

[View in documentation](modular_plbart.py_docs.md)

### `masked_index`

Occurrences: 2

Context: ... >>> logits = model(input_ids).logits         >>> masked_index = (input_ids[0] == tokenizer.mask_token_id).nonze...

[View in documentation](modular_plbart.py_docs.md)

### `masked_lm_loss`

Occurrences: 5

Context: ...f.final_logits_bias.to(lm_logits.device)          masked_lm_loss = None         if labels is not None:            ...

[View in documentation](modular_plbart.py_docs.md)

### `math`

Occurrences: 2

Context: ... the License. """PyTorch PLBART model."""  import math from typing import Optional, Union  import torch ...

[View in documentation](modular_plbart.py_docs.md)

### `mean_resizing`

Occurrences: 2

Context: ...s: int, pad_to_multiple_of: Optional[int] = None, mean_resizing: bool = True     ) -> nn.Embedding:         new_e...

[View in documentation](modular_plbart.py_docs.md)

### `modeling_bart`

Occurrences: 1

Context: ...l from ...utils import auto_docstring from ..bart.modeling_bart import (     BartClassificationHead,     BartDeco...

[View in documentation](modular_plbart.py_docs.md)

### `modeling_bigbird_pegasus`

Occurrences: 1

Context: ...BartScaledWordEmbedding, ) from ..bigbird_pegasus.modeling_bigbird_pegasus import BigBirdPegasusForSequenceClassification fr...

[View in documentation](modular_plbart.py_docs.md)

### `modeling_mbart`

Occurrences: 1

Context: ...BirdPegasusForSequenceClassification from ..mbart.modeling_mbart import shift_tokens_right from .configuration_plb...

[View in documentation](modular_plbart.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_outputs import (     BaseModelOutput,     Seq2SeqLMOutput...

[View in documentation](modular_plbart.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...eq2SeqLMOutput,     Seq2SeqModelOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modular_plbart.py_docs.md)

### `new_bias`

Occurrences: 3

Context: ... if new_num_tokens <= old_num_tokens:             new_bias = self.final_logits_bias[:, :new_num_tokens]     ...

[View in documentation](modular_plbart.py_docs.md)

### `new_embeddings`

Occurrences: 3

Context: ...izing: bool = True     ) -> nn.Embedding:         new_embeddings = super().resize_token_embeddings(new_num_tokens,...

[View in documentation](modular_plbart.py_docs.md)

### `new_num_tokens`

Occurrences: 6

Context: ...)      def resize_token_embeddings(         self, new_num_tokens: int, pad_to_multiple_of: Optional[int] = None, m...

[View in documentation](modular_plbart.py_docs.md)

### `num_embeddings`

Occurrences: 2

Context: ...l_logits_bias", torch.zeros((1, self.model.shared.num_embeddings)))         self.lm_head = nn.Linear(config.d_mode...

[View in documentation](modular_plbart.py_docs.md)

### `num_labels`

Occurrences: 2

Context: ...Indices should be in `[0, ...,             config.num_labels - 1]`. If `config.num_labels > 1` a classificatio...

[View in documentation](modular_plbart.py_docs.md)

### `old_num_tokens`

Occurrences: 3

Context: ..._bias(self, new_num_tokens: int) -> None:         old_num_tokens = self.final_logits_bias.shape[-1]         if new...

[View in documentation](modular_plbart.py_docs.md)

### `output_attentions`

Occurrences: 12

Context: ...        use_cache: Optional[bool] = None,         output_attentions: Optional[bool] = None,         output_hidden_sta...

[View in documentation](modular_plbart.py_docs.md)

### `output_hidden_states`

Occurrences: 12

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modular_plbart.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 2

Context: ...en_embeddings(         self, new_num_tokens: int, pad_to_multiple_of: Optional[int] = None, mean_resizing: bool = True...

[View in documentation](modular_plbart.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...config)          padding_idx, vocab_size = config.pad_token_id, config.vocab_size         embed_scale = math.sqr...

[View in documentation](modular_plbart.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...onfig):         super().__init__(config)          padding_idx, vocab_size = config.pad_token_id, config.vocab_s...

[View in documentation](modular_plbart.py_docs.md)

### `past_key_values`

Occurrences: 17

Context: ...Optional[list[torch.FloatTensor]] = None,         past_key_values: Optional[Cache] = None,         inputs_embeds: O...

[View in documentation](modular_plbart.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...elf.decoder = PLBartDecoder(config)          self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modular_plbart.py_docs.md)

### `prepare_decoder_input_ids_from_labels`

Occurrences: 1

Context: ...ns=outputs.encoder_attentions,         )      def prepare_decoder_input_ids_from_labels(self, labels: torch.Tensor):         return shift...

[View in documentation](modular_plbart.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...    self.model = PLBartModel(config)         self.register_buffer("final_logits_bias", torch.zeros((1, self.model.s...

[View in documentation](modular_plbart.py_docs.md)

### `resize_token_embeddings`

Occurrences: 2

Context: ...         return self.model.get_decoder()      def resize_token_embeddings(         self, new_num_tokens: int, pad_to_multip...

[View in documentation](modular_plbart.py_docs.md)

### `return_dict`

Occurrences: 18

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         cache_position: O...

[View in documentation](modular_plbart.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ..._ids = tokenizer([TXT], add_special_tokens=False, return_tensors="pt").input_ids          >>> logits = model(input...

[View in documentation](modular_plbart.py_docs.md)

### `scale_embedding`

Occurrences: 1

Context: ...embed_scale = math.sqrt(config.d_model) if config.scale_embedding else 1.0         self.shared = PLBartScaledWordEm...

[View in documentation](modular_plbart.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modular_plbart.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...ddings(self):         return self.shared      def set_input_embeddings(self, value):         self.shared = value        ...

[View in documentation](modular_plbart.py_docs.md)

### `shift_tokens_right`

Occurrences: 4

Context: ...Classification from ..mbart.modeling_mbart import shift_tokens_right from .configuration_plbart import PLBartConfig   ...

[View in documentation](modular_plbart.py_docs.md)

### `super_kwargs`

Occurrences: 4

Context: ...asusForSequenceClassification):     def forward(**super_kwargs):         r"""         decoder_input_ids (`torch....

[View in documentation](modular_plbart.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ... PLBartConfig     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = ["PLBartDecoderLay...

[View in documentation](modular_plbart.py_docs.md)

### `target_sequence_length`

Occurrences: 6

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, target_sequence_length)`, *optional*):             Indices of decoder in...

[View in documentation](modular_plbart.py_docs.md)

### `torch`

Occurrences: 35

Context: ...t math from typing import Optional, Union  import torch from torch import nn from torch.nn import CrossEn...

[View in documentation](modular_plbart.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torch.nn import CrossEntropyLoss  from ...cache_utils impo...

[View in documentation](modular_plbart.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...Mask-filling:          ```python         >>> from transformers import AutoTokenizer, PLBartForConditionalGenerat...

[View in documentation](modular_plbart.py_docs.md)

### `typing`

Occurrences: 1

Context: ...se. """PyTorch PLBART model."""  import math from typing import Optional, Union  import torch from torch i...

[View in documentation](modular_plbart.py_docs.md)

### `use_cache`

Occurrences: 10

Context: ...beds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None,         output_attentions...

[View in documentation](modular_plbart.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          # different to other models, PLBart auto...

[View in documentation](modular_plbart.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...   super().__init__(config)          padding_idx, vocab_size = config.pad_token_id, config.vocab_size         ...

[View in documentation](modular_plbart.py_docs.md)

