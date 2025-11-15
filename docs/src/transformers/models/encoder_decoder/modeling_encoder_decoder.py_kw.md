# Keywords: modeling_encoder_decoder.py

**File**: `src/transformers/models/encoder_decoder/modeling_encoder_decoder.py`
**Keywords extracted**: 131

---

## Keyword Index

### `AutoConfig`

Occurrences: 3

Context: ...eturn_tuple from ..auto.configuration_auto import AutoConfig from ..auto.modeling_auto import AutoModel, AutoM...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `AutoModel`

Occurrences: 5

Context: ...mport AutoConfig from ..auto.modeling_auto import AutoModel, AutoModelForCausalLM from .configuration_encoder...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `AutoModelForCausalLM`

Occurrences: 5

Context: ...onfig from ..auto.modeling_auto import AutoModel, AutoModelForCausalLM from .configuration_encoder_decoder import Encode...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `BaseModelOutput`

Occurrences: 2

Context: ...t GenerationMixin from ...modeling_outputs import BaseModelOutput, Seq2SeqLMOutput from ...modeling_utils import Pr...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `BertTokenizer`

Occurrences: 2

Context: ...>>> from transformers import EncoderDecoderModel, BertTokenizer         >>> import torch          >>> tokenizer =...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `BoolTensor`

Occurrences: 2

Context: ...e,         decoder_attention_mask: Optional[torch.BoolTensor] = None,         encoder_outputs: Optional[tuple[...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `Cache`

Occurrences: 2

Context: ...port CrossEntropyLoss  from ...cache_utils import Cache from ...configuration_utils import PreTrainedConf...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import CrossEntropyLoss  from ...cache_utils import Cache from ...configu...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `EncoderDecoderConfig`

Occurrences: 4

Context: ...usalLM from .configuration_encoder_decoder import EncoderDecoderConfig   logger = logging.get_logger(__name__)   DEPRECA...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `EncoderDecoderModel`

Occurrences: 10

Context: ... return shifted_input_ids   @auto_docstring class EncoderDecoderModel(PreTrainedModel, GenerationMixin):     r"""     [...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `FloatTensor`

Occurrences: 5

Context: ...r] = None,         attention_mask: Optional[torch.FloatTensor] = None,         decoder_input_ids: Optional[torc...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `FutureWarning`

Occurrences: 1

Context: ...e:             warnings.warn(DEPRECATION_WARNING, FutureWarning)             logits = decoder_outputs.logits     ...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...import PreTrainedConfig from ...generation import GenerationMixin from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `GitHub`

Occurrences: 1

Context: ...ee the "                 "following discussion on GitHub: https://github.com/huggingface/transformers/issu...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2018 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `LongTensor`

Occurrences: 5

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.F...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ..._embeddings(self, *args, **kwargs):         raise NotImplementedError(             "Resizing the embedding layers via t...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `Optional`

Occurrences: 17

Context: ...import inspect import warnings from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `PreTrainedConfig`

Occurrences: 2

Context: ...s import Cache from ...configuration_utils import PreTrainedConfig from ...generation import GenerationMixin from .....

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `PreTrainedModel`

Occurrences: 10

Context: ...ut, Seq2SeqLMOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, logging from...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...ary.              Indices can be obtained using [`PreTrainedTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `ValueError`

Occurrences: 9

Context: ... if decoder_start_token_id is None:         raise ValueError("Make sure to set the decoder_start_token_id attr...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...sh_attn = True     _supports_sdpa = True      def __init__(         self,         config: Optional[PreTraine...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `_init_weights`

Occurrences: 3

Context: ...   self.post_init()      @torch.no_grad()     def _init_weights(self, module):         if module in self.encoder....

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `add_cross_attention`

Occurrences: 6

Context: ...coder_config.is_decoder is True or encoder_config.add_cross_attention is True:                     logger.info(        ...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `attention_mask`

Occurrences: 5

Context: ...t_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.FloatTensor] = None,         deco...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, logging from ...utils.generic import can_return_...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...er.     """      config: EncoderDecoderConfig     base_model_prefix = "encoder_decoder"     main_input_name = "input_...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ... decoder_input_ids (`torch.LongTensor` of shape `(batch_size, target_sequence_length)`, *optional*):          ...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `cache_position`

Occurrences: 3

Context: ...        use_cache: Optional[bool] = None,         cache_position: Optional[torch.Tensor] = None,         **kwargs,...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...nn from torch.nn import CrossEntropyLoss  from ...cache_utils import Cache from ...configuration_utils import P...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ...o_docstring, logging from ...utils.generic import can_return_tuple from ..auto.configuration_auto import AutoConfig ...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `cls_token_id`

Occurrences: 1

Context: ...> model.config.decoder_start_token_id = tokenizer.cls_token_id         >>> model.config.pad_token_id = tokenizer...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `config_class`

Occurrences: 2

Context: ... else:             if not isinstance(config, self.config_class):                 raise ValueError(f"Config: {con...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `configuration_auto`

Occurrences: 1

Context: ...utils.generic import can_return_tuple from ..auto.configuration_auto import AutoConfig from ..auto.modeling_auto impor...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `configuration_encoder_decoder`

Occurrences: 1

Context: ...auto import AutoModel, AutoModelForCausalLM from .configuration_encoder_decoder import EncoderDecoderConfig   logger = logging.ge...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...opyLoss  from ...cache_utils import Cache from ...configuration_utils import PreTrainedConfig from ...generation import...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `cross_attention_hidden_size`

Occurrences: 7

Context: ... {self.config_class}")          if config.decoder.cross_attention_hidden_size is not None:             if config.decoder.cross_...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `cross_attentions`

Occurrences: 2

Context: ...ttentions=decoder_outputs.attentions,             cross_attentions=decoder_outputs.cross_attentions,             enc...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `decoder`

Occurrences: 67

Context: ... v4.12.0 introduces a better way to train encoder-decoder models by computing the loss inside the"     " en...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `decoder_attention_mask`

Occurrences: 5

Context: ...t_ids: Optional[torch.LongTensor] = None,         decoder_attention_mask: Optional[torch.BoolTensor] = None,         encod...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `decoder_attentions`

Occurrences: 1

Context: ...states=decoder_outputs.hidden_states,             decoder_attentions=decoder_outputs.attentions,             cross_att...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `decoder_config`

Occurrences: 8

Context: ...f "config" not in kwargs_decoder:                 decoder_config, kwargs_decoder = AutoConfig.from_pretrained(    ...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `decoder_hidden_states`

Occurrences: 1

Context: ...lues=decoder_outputs.past_key_values,             decoder_hidden_states=decoder_outputs.hidden_states,             decode...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `decoder_input_ids`

Occurrences: 13

Context: ...del trained with versions anterior to 4.12.0. The decoder_input_ids are now created based on the"     " labels, no ne...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 4

Context: ...beds: Optional[torch.FloatTensor] = None,         decoder_inputs_embeds: Optional[torch.FloatTensor] = None,         labe...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `decoder_model`

Occurrences: 1

Context: ...       raise ValueError(                     "If `decoder_model` is not defined as an argument, a `decoder_pretra...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `decoder_outputs`

Occurrences: 7

Context: ...ecoder_input_ids.dtype)          # Decode         decoder_outputs = self.decoder(             input_ids=decoder_inp...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `decoder_pretrained_model_name_or_path`

Occurrences: 11

Context: ...model_name_or_path: Optional[str] = None,         decoder_pretrained_model_name_or_path: Optional[str] = None,         *model_args,      ...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `decoder_signature`

Occurrences: 2

Context: ...e a model without LM Head"             )          decoder_signature = set(inspect.signature(self.decoder.forward).par...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `decoder_start_token_id`

Occurrences: 8

Context: ...right(input_ids: torch.Tensor, pad_token_id: int, decoder_start_token_id: int):     """     Shift input ids one token to t...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `enc_to_dec_proj`

Occurrences: 2

Context: ...n_hidden_size is None         ):             self.enc_to_dec_proj = nn.Linear(self.encoder.config.hidden_size, self...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `encoder_attention_mask`

Occurrences: 1

Context: ..._hidden_states=encoder_hidden_states,             encoder_attention_mask=attention_mask,             inputs_embeds=decoder...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `encoder_attentions`

Occurrences: 1

Context: ...states=encoder_outputs.hidden_states,             encoder_attentions=encoder_outputs.attentions,         )      def pr...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `encoder_config`

Occurrences: 6

Context: ...f "config" not in kwargs_encoder:                 encoder_config, kwargs_encoder = AutoConfig.from_pretrained(    ...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `encoder_decoder`

Occurrences: 1

Context: ...ig: EncoderDecoderConfig     base_model_prefix = "encoder_decoder"     main_input_name = "input_ids"     supports_g...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `encoder_hidden_states`

Occurrences: 8

Context: ...f.decoder.forward).parameters.keys())         if "encoder_hidden_states" not in decoder_signature:             raise Valu...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 1

Context: ...ons=decoder_outputs.cross_attentions,             encoder_last_hidden_state=encoder_outputs.last_hidden_state,             en...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `encoder_model`

Occurrences: 1

Context: ...       raise ValueError(                     "If `encoder_model` is not defined as an argument, a `encoder_pretra...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `encoder_outputs`

Occurrences: 10

Context: ..._mask: Optional[torch.BoolTensor] = None,         encoder_outputs: Optional[tuple[torch.FloatTensor]] = None,      ...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `encoder_pretrained_model_name_or_path`

Occurrences: 7

Context: ..._encoder_decoder_pretrained(         cls,         encoder_pretrained_model_name_or_path: Optional[str] = None,         decoder_pretrained...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `forward`

Occurrences: 2

Context: ...er_signature = set(inspect.signature(self.decoder.forward).parameters.keys())         if "encoder_hidden_st...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `from_config`

Occurrences: 2

Context: ...import AutoModel              encoder = AutoModel.from_config(config.encoder)          if decoder is None:     ...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `from_encoder_decoder_configs`

Occurrences: 2

Context: ...s None:             config = EncoderDecoderConfig.from_encoder_decoder_configs(encoder.config, decoder.config)         else:    ...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `from_encoder_decoder_pretrained`

Occurrences: 5

Context: ...eddings(new_embeddings)      @classmethod     def from_encoder_decoder_pretrained(         cls,         encoder_pretrained_model_na...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `from_pretrained`

Occurrences: 9

Context: ...reated with the     :meth*~transformers.AutoModel.from_pretrained* class method for the encoder and     :meth*~tran...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `get_encoder`

Occurrences: 1

Context: ...      self.decoder._init_weights(module)      def get_encoder(self):         return self.encoder      def get_i...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...coder(self):         return self.encoder      def get_input_embeddings(self):         return self.encoder.get_input_embe...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...er import EncoderDecoderConfig   logger = logging.get_logger(__name__)   DEPRECATION_WARNING = (     "Version ...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `get_output_embeddings`

Occurrences: 3

Context: ...oder.config.hidden_size)          if self.encoder.get_output_embeddings() is not None:             raise ValueError(     ...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `hidden_size`

Occurrences: 11

Context: ...der.cross_attention_hidden_size != config.encoder.hidden_size:                 raise ValueError(               ...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `hidden_states`

Occurrences: 2

Context: ...            decoder_hidden_states=decoder_outputs.hidden_states,             decoder_attentions=decoder_outputs.a...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `input_ids`

Occurrences: 16

Context: ...hem yourself anymore." )   def shift_tokens_right(input_ids: torch.Tensor, pad_token_id: int, decoder_start_t...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `inputs_embeds`

Occurrences: 4

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         deco...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `inspect`

Occurrences: 2

Context: ... support Encoder-Decoder architectures"""  import inspect import warnings from typing import Optional, Unio...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `is_decoder`

Occurrences: 7

Context: ...level is made         # by the value of the flag `is_decoder` that we need to set correctly.         encoder =...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `kwargs`

Occurrences: 16

Context: ...ional[str] = None,         *model_args,         **kwargs,     ) -> PreTrainedModel:         r"""         I...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `kwargs_decoder`

Occurrences: 15

Context: ...rgument.startswith("encoder_")         }          kwargs_decoder = {             argument[len("decoder_") :]: valu...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `kwargs_encoder`

Occurrences: 14

Context: ...pretrained("./bert2bert")         ```"""          kwargs_encoder = {             argument[len("encoder_") :]: valu...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `kwargs_shared`

Occurrences: 3

Context: ...to allow for defaults to work as expected         kwargs_shared = {key: kwargs[key] for key in ["output_attention...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...        encoder_last_hidden_state=encoder_outputs.last_hidden_state,             encoder_hidden_states=encoder_output...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `loss_fct`

Occurrences: 2

Context: ...      logits = decoder_outputs.logits             loss_fct = CrossEntropyLoss()             loss = loss_fct(...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...fig     base_model_prefix = "encoder_decoder"     main_input_name = "input_ids"     supports_gradient_checkpointing...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...in labels by `pad_token_id`     shifted_input_ids.masked_fill_(shifted_input_ids == -100, pad_token_id)      ret...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `method`

Occurrences: 3

Context: ...th*~transformers.AutoModel.from_pretrained* class method for the encoder and     :meth*~transformers.AutoM...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `model_args`

Occurrences: 3

Context: ...odel_name_or_path: Optional[str] = None,         *model_args,         **kwargs,     ) -> PreTrainedModel:     ...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `modeling_auto`

Occurrences: 3

Context: ....configuration_auto import AutoConfig from ..auto.modeling_auto import AutoModel, AutoModelForCausalLM from .conf...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_outputs import BaseModelOutput, Seq2SeqLMOutput from ...m...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...s import BaseModelOutput, Seq2SeqLMOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `my_model_directory`

Occurrences: 2

Context: ...   [`~PreTrainedModel.save_pretrained`], e.g., `./my_model_directory/`.              decoder_pretrained_model_name_or_...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `new_embeddings`

Occurrences: 2

Context: ...embeddings()      def set_output_embeddings(self, new_embeddings):         return self.decoder.set_output_embeddin...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ... right.     """     shifted_input_ids = input_ids.new_zeros(input_ids.shape)     shifted_input_ids[:, 1:] = i...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ... accordingly         self.post_init()      @torch.no_grad()     def _init_weights(self, module):         if...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `num_items_in_batch`

Occurrences: 3

Context: ...ment.startswith("decoder_")         }         if "num_items_in_batch" in kwargs_encoder:             kwargs_decoder["n...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `output_attentions`

Occurrences: 2

Context: ...d) and initiate the model (e.g.,                 `output_attentions=True`).                  - To update the encoder ...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `output_hidden_states`

Occurrences: 1

Context: ...ey: kwargs[key] for key in ["output_attentions", "output_hidden_states"] if key in kwargs}          kwargs_encoder = {ar...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `pad_token_id`

Occurrences: 11

Context: ...  def shift_tokens_right(input_ids: torch.Tensor, pad_token_id: int, decoder_start_token_id: int):     """     S...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `past_key_values`

Occurrences: 7

Context: ...ptional[tuple[torch.FloatTensor]] = None,         past_key_values: Optional[Cache] = None,         inputs_embeds: O...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...er weights if config set accordingly         self.post_init()      @torch.no_grad()     def _init_weights(sel...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `prepare_decoder_input_ids_from_labels`

Occurrences: 1

Context: ...ns=encoder_outputs.attentions,         )      def prepare_decoder_input_ids_from_labels(self, labels: torch.Tensor):         return shift...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `pretrained`

Occurrences: 5

Context: ... from one or two base classes of the library from pretrained model         checkpoints.           The model is...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `resize_token_embeddings`

Occurrences: 3

Context: ..._id, self.config.decoder_start_token_id)      def resize_token_embeddings(self, *args, **kwargs):         raise NotImplemen...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...     inputs_embeds=inputs_embeds,                 return_dict=True,                 **kwargs_encoder,          ...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...put_ids = tokenizer("This is a really long text", return_tensors="pt").input_ids         >>> labels = tokenizer("T...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `return_unused_kwargs`

Occurrences: 2

Context: ..._pretrained_model_name_or_path, **kwargs_encoder, return_unused_kwargs=True                 )                  if encode...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `save_pretrained`

Occurrences: 4

Context: ...ed using                       [`~PreTrainedModel.save_pretrained`], e.g., `./my_model_directory/`.              de...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `set_output_embeddings`

Occurrences: 2

Context: ...urn self.decoder.get_output_embeddings()      def set_output_embeddings(self, new_embeddings):         return self.decode...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `shift_tokens_right`

Occurrences: 3

Context: ..., no need to pass them yourself anymore." )   def shift_tokens_right(input_ids: torch.Tensor, pad_token_id: int, decod...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `shifted_input_ids`

Occurrences: 6

Context: ...ift input ids one token to the right.     """     shifted_input_ids = input_ids.new_zeros(input_ids.shape)     shifte...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...er_decoder"     main_input_name = "input_ids"     supports_gradient_checkpointing = True     _supports_param_buffer_assignment = Fa...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `target_sequence_length`

Occurrences: 3

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, target_sequence_length)`, *optional*):             Indices of decoder in...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `that`

Occurrences: 7

Context: ... [`EncoderDecoderModel`] is a generic model class that will be instantiated as a transformer architectur...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `to_dict`

Occurrences: 4

Context: ...decoder = decoder          if self.encoder.config.to_dict() != self.config.encoder.to_dict():             l...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `torch`

Occurrences: 20

Context: ...rnings from typing import Optional, Union  import torch from torch import nn from torch.nn import CrossEn...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torch.nn import CrossEntropyLoss  from ...cache_utils impo...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...r one as decoder when created with the     :meth*~transformers.AutoModel.from_pretrained* class method for the e...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `typing`

Occurrences: 1

Context: ...itectures"""  import inspect import warnings from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `use_cache`

Occurrences: 3

Context: ...abels: Optional[torch.LongTensor] = None,         use_cache: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...s should be in `[-100, 0,             ..., config.vocab_size]` (see `input_ids` docstring) Tokens with indices...

[View in documentation](modeling_encoder_decoder.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...r-Decoder architectures"""  import inspect import warnings from typing import Optional, Union  import torch ...

[View in documentation](modeling_encoder_decoder.py_docs.md)

