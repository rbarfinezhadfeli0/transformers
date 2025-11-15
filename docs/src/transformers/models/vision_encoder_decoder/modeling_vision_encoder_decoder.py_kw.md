# Keywords: modeling_vision_encoder_decoder.py

**File**: `src/transformers/models/vision_encoder_decoder/modeling_vision_encoder_decoder.py`
**Keywords extracted**: 130

---

## Keyword Index

### `AutoConfig`

Occurrences: 3

Context: ...ng, logging from ..auto.configuration_auto import AutoConfig from ..auto.modeling_auto import AutoModel, AutoM...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `AutoModel`

Occurrences: 4

Context: ...mport AutoConfig from ..auto.modeling_auto import AutoModel, AutoModelForCausalLM from .configuration_vision_...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoProcessor, VisionEncoderDecoderModel         >>> import req...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `BaseModelOutput`

Occurrences: 2

Context: ...t GenerationMixin from ...modeling_outputs import BaseModelOutput, Seq2SeqLMOutput from ...modeling_utils import Pr...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `BoolTensor`

Occurrences: 2

Context: ...e,         decoder_attention_mask: Optional[torch.BoolTensor] = None,         encoder_outputs: Optional[tuple[...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `Cache`

Occurrences: 2

Context: ...port CrossEntropyLoss  from ...cache_utils import Cache from ...configuration_utils import PreTrainedConf...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import CrossEntropyLoss  from ...cache_utils import Cache from ...configu...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `FloatTensor`

Occurrences: 5

Context: ...       self,         pixel_values: Optional[torch.FloatTensor] = None,         decoder_input_ids: Optional[torc...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...import PreTrainedConfig from ...generation import GenerationMixin from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `Image`

Occurrences: 2

Context: ...  >>> import requests         >>> from PIL import Image         >>> import torch          >>> processor =...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `LongTensor`

Occurrences: 5

Context: ...= None,         decoder_input_ids: Optional[torch.LongTensor] = None,         decoder_attention_mask: Optional...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `Optional`

Occurrences: 18

Context: ...Text-Decoder architectures"""  from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `PreTrainedConfig`

Occurrences: 2

Context: ...s import Cache from ...configuration_utils import PreTrainedConfig from ...generation import GenerationMixin from .....

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `PreTrainedModel`

Occurrences: 9

Context: ...ut, Seq2SeqLMOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, logging from...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...ary.              Indices can be obtained using [`PreTrainedTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `ValueError`

Occurrences: 9

Context: ... if decoder_start_token_id is None:         raise ValueError("Make sure to set the decoder_start_token_id attr...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `VisionEncoderDecoderConfig`

Occurrences: 4

Context: ...from .configuration_vision_encoder_decoder import VisionEncoderDecoderConfig   # Copied from transformers.models.encoder_decod...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `VisionEncoderDecoderModel`

Occurrences: 8

Context: ...ging.get_logger(__name__)   @auto_docstring class VisionEncoderDecoderModel(PreTrainedModel, GenerationMixin):     r"""     [...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...sh_attn = True     _supports_sdpa = True      def __init__(         self,         config: Optional[PreTraine...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `add_cross_attention`

Occurrences: 6

Context: ...coder_config.is_decoder is True or encoder_config.add_cross_attention is True:                     logger.info(        ...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...         input_ids=decoder_input_ids,             attention_mask=decoder_attention_mask,             encoder_hidde...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, logging from ..auto.configuration_auto import Au...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...  """      config: VisionEncoderDecoderConfig     base_model_prefix = "vision_encoder_decoder"     main_input_name = ...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...el_values)         >>> generated_text = processor.batch_decode(generated_ids, skip_special_tokens=True)[0]      ...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ... decoder_input_ids (`torch.LongTensor` of shape `(batch_size, target_sequence_length)`, *optional*):          ...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `cache_position`

Occurrences: 3

Context: ...      return_dict: Optional[bool] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...nn from torch.nn import CrossEntropyLoss  from ...cache_utils import Cache from ...configuration_utils import P...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `config_class`

Occurrences: 2

Context: ... else:             if not isinstance(config, self.config_class):                 raise ValueError(f"Config: {con...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `configuration_auto`

Occurrences: 1

Context: ....utils import auto_docstring, logging from ..auto.configuration_auto import AutoConfig from ..auto.modeling_auto impor...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...opyLoss  from ...cache_utils import Cache from ...configuration_utils import PreTrainedConfig from ...generation import...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `configuration_vision_encoder_decoder`

Occurrences: 1

Context: ...auto import AutoModel, AutoModelForCausalLM from .configuration_vision_encoder_decoder import VisionEncoderDecoderConfig   # Copied from...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `cross_attention_hidden_size`

Occurrences: 7

Context: ... {self.config_class}")          if config.decoder.cross_attention_hidden_size is not None:             if config.decoder.cross_...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `cross_attentions`

Occurrences: 2

Context: ...ttentions=decoder_outputs.attentions,             cross_attentions=decoder_outputs.cross_attentions,             enc...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `decoder`

Occurrences: 60

Context: ...sses of the library as encoder and another one as decoder when created with the     :meth*~transformers.Aut...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `decoder_attention_mask`

Occurrences: 3

Context: ...t_ids: Optional[torch.LongTensor] = None,         decoder_attention_mask: Optional[torch.BoolTensor] = None,         encod...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `decoder_attentions`

Occurrences: 1

Context: ...states=decoder_outputs.hidden_states,             decoder_attentions=decoder_outputs.attentions,             cross_att...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `decoder_config`

Occurrences: 8

Context: ...f "config" not in kwargs_decoder:                 decoder_config, kwargs_decoder = AutoConfig.from_pretrained(    ...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `decoder_hidden_states`

Occurrences: 1

Context: ...lues=decoder_outputs.past_key_values,             decoder_hidden_states=decoder_outputs.hidden_states,             decode...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `decoder_input_ids`

Occurrences: 10

Context: ...lues: Optional[torch.FloatTensor] = None,         decoder_input_ids: Optional[torch.LongTensor] = None,         decod...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 4

Context: ... past_key_values: Optional[Cache] = None,         decoder_inputs_embeds: Optional[torch.FloatTensor] = None,         labe...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `decoder_model`

Occurrences: 1

Context: ...       raise ValueError(                     "If `decoder_model` is not defined as an argument, a `decoder_pretra...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `decoder_outputs`

Occurrences: 10

Context: ..._token_id             )          # Decode         decoder_outputs = self.decoder(             input_ids=decoder_inp...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `decoder_pretrained_model_name_or_path`

Occurrences: 11

Context: ...model_name_or_path: Optional[str] = None,         decoder_pretrained_model_name_or_path: Optional[str] = None,         *model_args,      ...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `decoder_start_token_id`

Occurrences: 8

Context: ...right(input_ids: torch.Tensor, pad_token_id: int, decoder_start_token_id: int):     """     Shift input ids one token to t...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `enc_to_dec_proj`

Occurrences: 2

Context: ...n_hidden_size is None         ):             self.enc_to_dec_proj = nn.Linear(self.encoder.config.hidden_size, self...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `encoder_attention_mask`

Occurrences: 3

Context: ...j(encoder_hidden_states)          # else:         encoder_attention_mask = None          if (labels is not None) and (deco...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `encoder_attentions`

Occurrences: 1

Context: ...states=encoder_outputs.hidden_states,             encoder_attentions=encoder_outputs.attentions,         )      def pr...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `encoder_config`

Occurrences: 6

Context: ...f "config" not in kwargs_encoder:                 encoder_config, kwargs_encoder = AutoConfig.from_pretrained(    ...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `encoder_decoder`

Occurrences: 1

Context: ...DecoderConfig   # Copied from transformers.models.encoder_decoder.modeling_encoder_decoder.shift_tokens_right def s...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `encoder_hidden_states`

Occurrences: 7

Context: ...puts = BaseModelOutput(*encoder_outputs)          encoder_hidden_states = encoder_outputs[0]          # optionally projec...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 1

Context: ...ons=decoder_outputs.cross_attentions,             encoder_last_hidden_state=encoder_outputs.last_hidden_state,             en...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `encoder_model`

Occurrences: 1

Context: ...       raise ValueError(                     "If `encoder_model` is not defined as an argument, a `encoder_pretra...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `encoder_outputs`

Occurrences: 12

Context: ..._mask: Optional[torch.BoolTensor] = None,         encoder_outputs: Optional[tuple[torch.FloatTensor]] = None,      ...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `encoder_pretrained_model_name_or_path`

Occurrences: 7

Context: ..._encoder_decoder_pretrained(         cls,         encoder_pretrained_model_name_or_path: Optional[str] = None,         decoder_pretrained...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...nfig.decoder_start_token_id = processor.tokenizer.eos_token_id         >>> model.config.pad_token_id = processor...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `forward`

Occurrences: 1

Context: ...oder, config=config)      @auto_docstring     def forward(         self,         pixel_values: Optional[tor...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `from_config`

Occurrences: 2

Context: ... encoder is None:             encoder = AutoModel.from_config(config.encoder)          if decoder is None:     ...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `from_encoder_decoder_configs`

Occurrences: 2

Context: ...:             config = VisionEncoderDecoderConfig.from_encoder_decoder_configs(encoder.config, decoder.config)         else:    ...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `from_encoder_decoder_pretrained`

Occurrences: 4

Context: ...eddings(new_embeddings)      @classmethod     def from_encoder_decoder_pretrained(         cls,         encoder_pretrained_model_na...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `from_pretrained`

Occurrences: 9

Context: ...reated with the     :meth*~transformers.AutoModel.from_pretrained* class method for the encoder and     :meth*~tran...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ...         >>> # inference (generation)         >>> generated_ids = model.generate(pixel_values)         >>> genera...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `generated_text`

Occurrences: 1

Context: ...ed_ids = model.generate(pixel_values)         >>> generated_text = processor.batch_decode(generated_ids, skip_spec...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `get_encoder`

Occurrences: 1

Context: ...             )          self.post_init()      def get_encoder(self):         return self.encoder      def get_i...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...coder(self):         return self.encoder      def get_input_embeddings(self):         return self.decoder.get_input_embe...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...      return shifted_input_ids   logger = logging.get_logger(__name__)   @auto_docstring class VisionEncoderDe...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `get_output_embeddings`

Occurrences: 3

Context: ...oder.config.hidden_size)          if self.encoder.get_output_embeddings() is not None:             raise ValueError(     ...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `hidden_size`

Occurrences: 11

Context: ...der.cross_attention_hidden_size != config.encoder.hidden_size:                 raise ValueError(               ...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `hidden_states`

Occurrences: 2

Context: ...            decoder_hidden_states=decoder_outputs.hidden_states,             decoder_attentions=decoder_outputs.a...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `input_ids`

Occurrences: 7

Context: ...decoder.shift_tokens_right def shift_tokens_right(input_ids: torch.Tensor, pad_token_id: int, decoder_start_t...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...decoder"     main_input_name = "pixel_values"     input_modalities = ["image", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...ttention_mask=encoder_attention_mask,             inputs_embeds=decoder_inputs_embeds,             output_attenti...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `is_decoder`

Occurrences: 7

Context: ...level is made         # by the value of the flag `is_decoder` that we need to set correctly.         encoder =...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `kwargs`

Occurrences: 13

Context: ...ional[str] = None,         *model_args,         **kwargs,     ) -> PreTrainedModel:         r"""         I...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `kwargs_decoder`

Occurrences: 12

Context: ...rgument.startswith("encoder_")         }          kwargs_decoder = {             argument[len("decoder_") :]: valu...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `kwargs_encoder`

Occurrences: 10

Context: ..._pretrained("./vit-bert")         ```"""          kwargs_encoder = {             argument[len("encoder_") :]: valu...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...        encoder_last_hidden_state=encoder_outputs.last_hidden_state,             encoder_hidden_states=encoder_output...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `loss_fct`

Occurrences: 2

Context: ... return_dict else decoder_outputs[0]              loss_fct = CrossEntropyLoss()             loss = loss_fct(...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ... base_model_prefix = "vision_encoder_decoder"     main_input_name = "pixel_values"     input_modalities = ["image",...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...in labels by `pad_token_id`     shifted_input_ids.masked_fill_(shifted_input_ids == -100, pad_token_id)      ret...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `method`

Occurrences: 3

Context: ...th*~transformers.AutoModel.from_pretrained* class method for the encoder and     :meth*~transformers.AutoM...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `model_args`

Occurrences: 3

Context: ...odel_name_or_path: Optional[str] = None,         *model_args,         **kwargs,     ) -> PreTrainedModel:     ...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ....configuration_auto import AutoConfig from ..auto.modeling_auto import AutoModel, AutoModelForCausalLM from .conf...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `modeling_encoder_decoder`

Occurrences: 1

Context: ...# Copied from transformers.models.encoder_decoder.modeling_encoder_decoder.shift_tokens_right def shift_tokens_right(input_i...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_outputs import BaseModelOutput, Seq2SeqLMOutput from ...m...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...s import BaseModelOutput, Seq2SeqLMOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `my_model_directory`

Occurrences: 2

Context: ...   [`~PreTrainedModel.save_pretrained`], e.g., `./my_model_directory/`.              decoder_pretrained_model_name_or_...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `new_embeddings`

Occurrences: 2

Context: ...embeddings()      def set_output_embeddings(self, new_embeddings):         return self.decoder.set_output_embeddin...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ... right.     """     shifted_input_ids = input_ids.new_zeros(input_ids.shape)     shifted_input_ids[:, 1:] = i...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `output_attentions`

Occurrences: 6

Context: ...d) and initiate the model (e.g.,                 `output_attentions=True`).                  - To update the encoder ...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `output_hidden_states`

Occurrences: 5

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `pad_token_id`

Occurrences: 10

Context: ...t def shift_tokens_right(input_ids: torch.Tensor, pad_token_id: int, decoder_start_token_id: int):     """     S...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `past_key_values`

Occurrences: 7

Context: ...ptional[tuple[torch.FloatTensor]] = None,         past_key_values: Optional[Cache] = None,         decoder_inputs_e...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `pixel_values`

Occurrences: 11

Context: ...= "vision_encoder_decoder"     main_input_name = "pixel_values"     input_modalities = ["image", "text"]     sup...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...odel without LM Head"             )          self.post_init()      def get_encoder(self):         return self...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `prepare_decoder_input_ids_from_labels`

Occurrences: 1

Context: ...ns=encoder_outputs.attentions,         )      def prepare_decoder_input_ids_from_labels(self, labels: torch.Tensor):         return shift...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `pretrained`

Occurrences: 5

Context: ... from one or two base classes of the library from pretrained model         checkpoints.           The model is...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `requests`

Occurrences: 2

Context: ...sor, VisionEncoderDecoderModel         >>> import requests         >>> from PIL import Image         >>> imp...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `return_dict`

Occurrences: 10

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...size          >>> pixel_values = processor(image, return_tensors="pt").pixel_values         >>> text = "hello worl...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `return_unused_kwargs`

Occurrences: 2

Context: ..._pretrained_model_name_or_path, **kwargs_encoder, return_unused_kwargs=True                 )                  if encode...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...ed using                       [`~PreTrainedModel.save_pretrained`], e.g., `./my_model_directory/`.              de...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `set_output_embeddings`

Occurrences: 2

Context: ...urn self.decoder.get_output_embeddings()      def set_output_embeddings(self, new_embeddings):         return self.decode...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `shift_tokens_right`

Occurrences: 4

Context: ...s.models.encoder_decoder.modeling_encoder_decoder.shift_tokens_right def shift_tokens_right(input_ids: torch.Tensor, p...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `shifted_input_ids`

Occurrences: 6

Context: ...ift input ids one token to the right.     """     shifted_input_ids = input_ids.new_zeros(input_ids.shape)     shifte...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...ated_text = processor.batch_decode(generated_ids, skip_special_tokens=True)[0]         ```"""         return_dict = ret...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...ues"     input_modalities = ["image", "text"]     supports_gradient_checkpointing = True     _supports_param_buffer_assignment = Fa...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `target_sequence_length`

Occurrences: 3

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, target_sequence_length)`, *optional*):             Indices of decoder in...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `that`

Occurrences: 7

Context: ...ionEncoderDecoderModel`] is a generic model class that will be instantiated as a transformer architectur...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `tie_word_embeddings`

Occurrences: 2

Context: ...ut & output embeddings is not tied         config.tie_word_embeddings = False         super().__init__(config)         ...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `to_dict`

Occurrences: 4

Context: ...compile_fullgraph          if self.encoder.config.to_dict() != self.config.encoder.to_dict():             l...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `torch`

Occurrences: 18

Context: ...es"""  from typing import Optional, Union  import torch from torch import nn from torch.nn import CrossEn...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torch.nn import CrossEntropyLoss  from ...cache_utils impo...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...import VisionEncoderDecoderConfig   # Copied from transformers.models.encoder_decoder.modeling_encoder_decoder.s...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `transformers.models.encoder_decoder.modeling_encoder_decoder.shift_tokens_right`

Occurrences: 1

Context: ...import VisionEncoderDecoderConfig   # Copied from transformers.models.encoder_decoder.modeling_encoder_decoder.shift_tokens_right def shift_tokens_right(input_ids: torch.Tensor, p...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ision-Encoder-Text-Decoder architectures"""  from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `use_cache`

Occurrences: 3

Context: ...abels: Optional[torch.LongTensor] = None,         use_cache: Optional[bool] = None,         output_attentions...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `use_return_dict`

Occurrences: 1

Context: ..._dict if return_dict is not None else self.config.use_return_dict          kwargs_encoder = {argument: value for ar...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `vision_encoder_decoder`

Occurrences: 1

Context: ...sionEncoderDecoderConfig     base_model_prefix = "vision_encoder_decoder"     main_input_name = "pixel_values"     input_m...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...s should be in `[-100, 0,             ..., config.vocab_size]` (see `input_ids` docstring) Tokens with indices...

[View in documentation](modeling_vision_encoder_decoder.py_docs.md)

