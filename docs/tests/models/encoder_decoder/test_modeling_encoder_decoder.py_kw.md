# Keywords: test_modeling_encoder_decoder.py

**File**: `tests/models/encoder_decoder/test_modeling_encoder_decoder.py`
**Keywords extracted**: 221

---

## Keyword Index

### `AutoConfig`

Occurrences: 2

Context: ...ort torch      from transformers import (         AutoConfig,         AutoTokenizer,         BartForCausalLM, ...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `AutoTokenizer`

Occurrences: 4

Context: ...transformers import (         AutoConfig,         AutoTokenizer,         BartForCausalLM,         BertGenerationD...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `BartConfig`

Occurrences: 1

Context: ...encoder_hidden_dropout_prob": 0.0}              # BartConfig has no hidden_dropout_prob.             if not ha...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `BartEncoderDecoderModelTest`

Occurrences: 1

Context: ...eights(self):         pass   @require_torch class BartEncoderDecoderModelTest(EncoderDecoderMixin, unittest.TestCase):     def ...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `BartStandaloneDecoderModelTester`

Occurrences: 2

Context: ... ids_tensor from ..bart.test_modeling_bart import BartStandaloneDecoderModelTester from ..bert.test_modeling_bert import BertModelTe...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `BaseModelOutput`

Occurrences: 2

Context: ...  )     from transformers.modeling_outputs import BaseModelOutput   @require_torch class EncoderDecoderMixin:     s...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `BertEncoderDecoderModelTest`

Occurrences: 1

Context: ...ve SDPA attention layers")   @require_torch class BertEncoderDecoderModelTest(EncoderDecoderMixin, unittest.TestCase):     def ...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `BertGenerationDecoder`

Occurrences: 2

Context: ...  AutoTokenizer,         BartForCausalLM,         BertGenerationDecoder,         BertGenerationEncoder,         BertLMHea...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `BertGenerationEncoder`

Occurrences: 2

Context: ...rCausalLM,         BertGenerationDecoder,         BertGenerationEncoder,         BertLMHeadModel,         BertModel,     ...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `BertGenerationEncoderDecoderModelTest`

Occurrences: 1

Context: ...tokens_output.loss.item())   @require_torch class BertGenerationEncoderDecoderModelTest(EncoderDecoderMixin, unittest.TestCase):     def ...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `BertGenerationEncoderTester`

Occurrences: 2

Context: ...t_generation.test_modeling_bert_generation import BertGenerationEncoderTester from ..gpt2.test_modeling_gpt2 import GPT2ModelTe...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `BertModel`

Occurrences: 6

Context: ...nerationEncoder,         BertLMHeadModel,         BertModel,         BertTokenizer,         EncoderDecoderCon...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `BertModelTester`

Occurrences: 5

Context: ...ModelTester from ..bert.test_modeling_bert import BertModelTester from ..bert_generation.test_modeling_bert_generat...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `BertTokenizer`

Occurrences: 2

Context: ...      BertLMHeadModel,         BertModel,         BertTokenizer,         EncoderDecoderConfig,         EncoderDec...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `CaptureLogger`

Occurrences: 2

Context: ...ging from transformers.testing_utils import (     CaptureLogger,     Expectations,     require_deterministic_for_...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `EncoderDecoderConfig`

Occurrences: 5

Context: ...        BertModel,         BertTokenizer,         EncoderDecoderConfig,         EncoderDecoderModel,         GPT2LMHeadM...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `EncoderDecoderMixin`

Occurrences: 7

Context: ...uts import BaseModelOutput   @require_torch class EncoderDecoderMixin:     supports_sdpa = False      def get_encoder_d...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `EncoderDecoderModel`

Occurrences: 37

Context: ...tTokenizer,         EncoderDecoderConfig,         EncoderDecoderModel,         GPT2LMHeadModel,         ProphetNetForCa...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `EncoderDecoderModelTest`

Occurrences: 1

Context: ...eights(self):         pass   @require_torch class EncoderDecoderModelTest(unittest.TestCase):     def get_from_encoderdecod...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `GPT2EncoderDecoderModelTest`

Occurrences: 1

Context: ...AI/roberta-base"         )   @require_torch class GPT2EncoderDecoderModelTest(EncoderDecoderMixin, unittest.TestCase):     supp...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `GPT2ModelTester`

Occurrences: 2

Context: ...coderTester from ..gpt2.test_modeling_gpt2 import GPT2ModelTester from ..prophetnet.test_modeling_prophetnet import...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `NotImplementedError`

Occurrences: 3

Context: ...odel(self, config, decoder_config):         raise NotImplementedError      def prepare_config_and_inputs(self):        ...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `PlayStation`

Occurrences: 4

Context: ... affecting people using the older versions of the PlayStation 3, called the "Fat" model.The problem isn't affec...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `ProphetNetEncoderDecoderModelTest`

Occurrences: 1

Context: ...XPECTED_SUMMARY_STUDENTS])   @require_torch class ProphetNetEncoderDecoderModelTest(EncoderDecoderMixin, unittest.TestCase):     def ...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `ProphetNetStandaloneDecoderModelTester`

Occurrences: 2

Context: ...from ..prophetnet.test_modeling_prophetnet import ProphetNetStandaloneDecoderModelTester from ..roberta.test_modeling_roberta import Rober...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `RoBertaEncoderDecoderModelTest`

Occurrences: 1

Context: ...EXPECTED_SUMMARY_TOSHIBA])   @require_torch class RoBertaEncoderDecoderModelTest(EncoderDecoderMixin, unittest.TestCase):     def ...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `RobertaModel`

Occurrences: 2

Context: ...tForCausalLM,         RobertaForCausalLM,         RobertaModel,     )     from transformers.modeling_outputs imp...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `RobertaModelTester`

Occurrences: 2

Context: ...ester from ..roberta.test_modeling_roberta import RobertaModelTester   if is_torch_available():     import numpy as np...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `SdpaAttention`

Occurrences: 1

Context: ... submodule.__class__.__name__                 if "SdpaAttention" in class_name or "SdpaSelfAttention" in class_na...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `SdpaSelfAttention`

Occurrences: 1

Context: ...             if "SdpaAttention" in class_name or "SdpaSelfAttention" in class_name:                     raise ValueEr...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `TemporaryDirectory`

Occurrences: 8

Context: ...coder_config)         with (             tempfile.TemporaryDirectory() as encoder_tmp_dirname,             tempfile.Te...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `TestCase`

Occurrences: 7

Context: ...derDecoderModelTest(EncoderDecoderMixin, unittest.TestCase):     def get_pretrained_model(self):         ret...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...     else:                 with self.assertRaises(ValueError):                     model_sdpa_explicit = Encod...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `_check_configuration_tie`

Occurrences: 4

Context: ...encoder_model, "decoder": decoder_model}      def _check_configuration_tie(self, model):         assert id(model.decoder.con...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `_check_output_with_attentions`

Occurrences: 3

Context: ...shape + (config.hidden_size,))         )      def _check_output_with_attentions(         self, outputs_encoder_decoder, config, i...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `add_cross_attention`

Occurrences: 8

Context: ...     self.assertTrue(enc_dec_model.config.decoder.add_cross_attention)         self.assertTrue(enc_dec_model.config.is_...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `after_outputs`

Occurrences: 6

Context: ...  enc_dec_model.to(torch_device)                  after_outputs = enc_dec_model(                     input_ids=in...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `attention_mask`

Occurrences: 65

Context: ... self,         config,         input_ids,         attention_mask,         encoder_hidden_states,         decoder_c...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `attention_mask_ignoring_padding`

Occurrences: 2

Context: ...        # and the default attention mask.         attention_mask_ignoring_padding = torch.ones(labels.shape, dtype=torch.long)     ...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `attn_implementation`

Occurrences: 3

Context: ...= EncoderDecoderModel.from_pretrained(tmpdirname, attn_implementation="sdpa")                 model_sdpa_explicit = mod...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...state_dict = model.decoder._modules[model.decoder.base_model_prefix].state_dict()         model.encoder.load_state_di...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `batch_decode`

Occurrences: 3

Context: ...rch_device)         )         summary = tokenizer.batch_decode(output_ids, skip_special_tokens=True)          se...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `batch_size`

Occurrences: 6

Context: ...     model_tester_encoder = BertModelTester(self, batch_size=13)         model_tester_decoder = GPT2ModelTeste...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `bert_generation`

Occurrences: 1

Context: ....test_modeling_bert import BertModelTester from ..bert_generation.test_modeling_bert_generation import BertGenerati...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `cache_clear`

Occurrences: 1

Context: ...mers.modeling_utils")         logger.warning_once.cache_clear()          with CaptureLogger(logger) as cl:     ...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `campus`

Occurrences: 2

Context: ...dia outlets: Yale University banned the SAEs from campus activities last month after members allegedly tri...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `check_encoder_decoder_model`

Occurrences: 2

Context: ...shape + (config.hidden_size,))         )      def check_encoder_decoder_model(         self,         config,         input_ids,...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `check_encoder_decoder_model_from_pretrained`

Occurrences: 3

Context: ...shape + (config.hidden_size,))         )      def check_encoder_decoder_model_from_pretrained(         self,         config,         input_ids,...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `check_encoder_decoder_model_from_pretrained_configs`

Occurrences: 2

Context: ...self):         raise NotImplementedError      def check_encoder_decoder_model_from_pretrained_configs(         self,         config,         input_ids,...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `check_encoder_decoder_model_from_pretrained_using_model_paths`

Occurrences: 2

Context: ...shape + (config.hidden_size,))         )      def check_encoder_decoder_model_from_pretrained_using_model_paths(         self,         config,         input_ids,...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `check_encoder_decoder_model_generate`

Occurrences: 2

Context: ...oder_config, decoder_input_ids         )      def check_encoder_decoder_model_generate(self, input_ids, config, decoder_config, **kwargs...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `check_encoder_decoder_model_labels`

Occurrences: 2

Context: ...    self.assertLessEqual(max_diff, 1e-5)      def check_encoder_decoder_model_labels(         self,         config,         input_ids,...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `check_encoder_decoder_model_output_attentions`

Occurrences: 3

Context: ...seq_len, input_ids.shape[-1]),         )      def check_encoder_decoder_model_output_attentions(         self,         config,         input_ids,...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `check_encoder_decoder_model_output_attentions_from_config`

Occurrences: 2

Context: ...oder_config, decoder_input_ids         )      def check_encoder_decoder_model_output_attentions_from_config(         self,         config,         input_ids,...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `check_save_and_load`

Occurrences: 2

Context: ...shape + (config.hidden_size,))         )      def check_save_and_load(         self,         config,         input_ids,...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `check_save_and_load_encoder_decoder_model`

Occurrences: 2

Context: ...    self.assertLessEqual(max_diff, 1e-5)      def check_save_and_load_encoder_decoder_model(         self,         config,         input_ids,...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `choice_labels`

Occurrences: 5

Context: ...nce_labels,             token_labels,             choice_labels,         ) = encoder_config_and_inputs         ( ...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `class_name`

Occurrences: 3

Context: ...e in model_eager.named_modules():                 class_name = submodule.__class__.__name__                 if...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `cnn_dailymail`

Occurrences: 4

Context: ...Model.from_pretrained("patrickvonplaten/bert2bert-cnn_dailymail-fp16")         model.to(torch_device)         tok...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `create_and_check_encoder_decoder_shared_weights`

Occurrences: 2

Context: ...ape[0],) + (decoder_config.max_length,))      def create_and_check_encoder_decoder_shared_weights(         self,         config,         input_ids,...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `cross_attention_input_seq_len`

Occurrences: 2

Context: ...n(cross_attentions), num_decoder_layers)          cross_attention_input_seq_len = decoder_input_ids.shape[-1] * (             1 +...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `cross_attentions`

Occurrences: 5

Context: ... decoder_input_ids.shape[-1]),         )          cross_attentions = outputs_encoder_decoder["cross_attentions"]    ...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `d_model`

Occurrences: 1

Context: ...oderModelTester(             self, batch_size=13, d_model=32, max_position_embeddings=512         )        ...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `decoder_activation_function`

Occurrences: 1

Context: ...den_dropout_prob"):                 model_kwargs["decoder_activation_function"] = "gelu"             else:                 mode...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `decoder_attention_mask`

Occurrences: 60

Context: ...ecoder_config,         decoder_input_ids,         decoder_attention_mask,         **kwargs,     ):         encoder_decoder...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `decoder_attentions`

Occurrences: 5

Context: ...hape[-1], input_ids.shape[-1])         )          decoder_attentions = outputs_encoder_decoder["decoder_attentions"]  ...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `decoder_attn`

Occurrences: 3

Context: ...l.encoder._supports_sdpa else "eager"             decoder_attn = "sdpa" if model.decoder._supports_sdpa else "ea...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `decoder_choice_labels`

Occurrences: 9

Context: ...ls,             decoder_token_labels,             decoder_choice_labels,             encoder_hidden_states,             e...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `decoder_config`

Occurrences: 98

Context: ...      def get_encoder_decoder_model(self, config, decoder_config):         raise NotImplementedError      def prep...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `decoder_config_and_inputs`

Occurrences: 12

Context: ... model_tester.prepare_config_and_inputs()         decoder_config_and_inputs = model_tester.prepare_config_and_inputs_for_deco...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `decoder_hidden_dropout_prob`

Occurrences: 1

Context: ..."             else:                 model_kwargs["decoder_hidden_dropout_prob"] = 0.0              enc_dec_model = EncoderDecod...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `decoder_input_ids`

Occurrences: 86

Context: ...er_hidden_states,         decoder_config,         decoder_input_ids,         decoder_attention_mask,         **kwargs...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `decoder_input_mask`

Occurrences: 8

Context: ...,             decoder_token_type_ids,             decoder_input_mask,             decoder_sequence_labels,            ...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `decoder_model`

Occurrences: 41

Context: ...,         **kwargs,     ):         encoder_model, decoder_model = self.get_encoder_decoder_model(config, decoder_...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `decoder_pretrained_model_name_or_path`

Occurrences: 1

Context: ..._or_path=encoder_tmp_dirname,                     decoder_pretrained_model_name_or_path=decoder_tmp_dirname,                 )           ...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `decoder_sequence_labels`

Occurrences: 9

Context: ..._ids,             decoder_input_mask,             decoder_sequence_labels,             decoder_token_labels,             de...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `decoder_start_token_id`

Occurrences: 5

Context: ...odel.generate(             input_ids,             decoder_start_token_id=enc_dec_model.config.decoder.pad_token_id,       ...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `decoder_state_dict`

Occurrences: 2

Context: ...dict copies weights but does not tie them         decoder_state_dict = model.decoder._modules[model.decoder.base_model...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `decoder_tmp_dirname`

Occurrences: 6

Context: ...ame,             tempfile.TemporaryDirectory() as decoder_tmp_dirname,         ):             encoder_model.save_pretra...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `decoder_token_labels`

Occurrences: 16

Context: ...             decoder_sequence_labels,             decoder_token_labels,             decoder_choice_labels,             e...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `decoder_token_type_ids`

Occurrences: 9

Context: ...onfig,             decoder_input_ids,             decoder_token_type_ids,             decoder_input_mask,             deco...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `enc_dec_model`

Occurrences: 61

Context: ...coder_decoder_config.decoder.is_decoder)          enc_dec_model = EncoderDecoderModel(encoder_decoder_config)    ...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `encoder_attention_mask`

Occurrences: 6

Context: ...s,             encoder_hidden_states,             encoder_attention_mask,         ) = decoder_config_and_inputs          #...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `encoder_attentions`

Occurrences: 5

Context: ... decoder_config, decoder_input_ids     ):         encoder_attentions = outputs_encoder_decoder["encoder_attentions"]  ...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `encoder_attn`

Occurrences: 3

Context: ...below that `SDPA` layers are present)             encoder_attn = "sdpa" if model.encoder._supports_sdpa else "ea...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `encoder_config`

Occurrences: 8

Context: ...s_dict = self.prepare_config_and_inputs()         encoder_config, decoder_config = inputs_dict["config"], inputs_d...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `encoder_config_and_inputs`

Occurrences: 12

Context: ...     model_tester = BertModelTester(self)         encoder_config_and_inputs = model_tester.prepare_config_and_inputs()       ...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `encoder_decoder_config`

Occurrences: 3

Context: ..._attention_mask,         **kwargs,     ):         encoder_decoder_config = EncoderDecoderConfig.from_encoder_decoder_confi...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `encoder_hidden_dropout_prob`

Occurrences: 1

Context: ...decoder_tmp_dirname)             model_kwargs = {"encoder_hidden_dropout_prob": 0.0}              # BartConfig has no hidden_dr...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `encoder_hidden_states`

Occurrences: 30

Context: ...       input_ids,         attention_mask,         encoder_hidden_states,         decoder_config,         decoder_input_id...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 7

Context: ...assertEqual(             outputs_encoder_decoder["encoder_last_hidden_state"].shape, (input_ids.shape + (config.hidden_size,)...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `encoder_model`

Occurrences: 41

Context: ..._attention_mask,         **kwargs,     ):         encoder_model, decoder_model = self.get_encoder_decoder_model(c...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `encoder_outputs`

Occurrences: 7

Context: ...shape + (config.hidden_size,))         )          encoder_outputs = BaseModelOutput(last_hidden_state=encoder_hidde...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `encoder_pretrained_model_name_or_path`

Occurrences: 1

Context: ...m_encoder_decoder_pretrained(                     encoder_pretrained_model_name_or_path=encoder_tmp_dirname,                     decoder_...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `encoder_tmp_dirname`

Occurrences: 6

Context: ...th (             tempfile.TemporaryDirectory() as encoder_tmp_dirname,             tempfile.TemporaryDirectory() as dec...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `eos_token_id`

Occurrences: 6

Context: ... length         if hasattr(enc_dec_model.config, "eos_token_id"):             enc_dec_model.config.eos_token_id ...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `from_encoder_decoder_configs`

Occurrences: 4

Context: ...    encoder_decoder_config = EncoderDecoderConfig.from_encoder_decoder_configs(config, decoder_config)         self.assertTrue(e...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `from_encoder_decoder_pretrained`

Occurrences: 10

Context: ...              enc_dec_model = EncoderDecoderModel.from_encoder_decoder_pretrained(                 encoder_tmp_dirname, decoder_tmp...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `from_pretrained`

Occurrences: 18

Context: ...              enc_dec_model = EncoderDecoderModel.from_pretrained(tmpdirname)                 enc_dec_model.to(torc...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `generated_output`

Occurrences: 2

Context: ...bos token id, so use pad_token_id instead         generated_output = enc_dec_model.generate(             input_ids, ...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `generation_config`

Occurrences: 2

Context: ..._token_id = None         if hasattr(enc_dec_model.generation_config, "eos_token_id"):             enc_dec_model.gener...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `get_decoder_config`

Occurrences: 2

Context: ...google-bert/bert-base-uncased"         )      def get_decoder_config(self):         config = AutoConfig.from_pretraine...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `get_encoder_decoder_model`

Occurrences: 21

Context: ...rDecoderMixin:     supports_sdpa = False      def get_encoder_decoder_model(self, config, decoder_config):         raise NotI...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `get_encoder_decoder_models`

Occurrences: 2

Context: ...vonplaten/bert2bert-cnn_dailymail-fp16")      def get_encoder_decoder_models(self):         encoder_model = BertModel.from_pre...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `get_encoderdecoder_model`

Occurrences: 2

Context: ...s_attention = True         return config      def get_encoderdecoder_model(self):         return EncoderDecoderModel.from_pr...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `get_expectation`

Occurrences: 3

Context: ...    EXPECTED_SUMMARY_PS3 = EXPECTED_SUMMARIES_PS3.get_expectation()          EXPECTED_SUMMARIES_TOSHIBA = Expectati...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `get_from_encoderdecoder_pretrained_model`

Occurrences: 2

Context: ...coderDecoderModelTest(unittest.TestCase):     def get_from_encoderdecoder_pretrained_model(self):         return EncoderDecoderModel.from_en...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...            ]         )          logger = logging.get_logger("transformers.modeling_utils")         logger.war...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `get_pretrained_model`

Occurrences: 8

Context: ...self):         raise NotImplementedError      def get_pretrained_model(self):         raise NotImplementedError      def...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `gradient_checkpointing_enable`

Occurrences: 1

Context: ...del)         model.to(torch_device)         model.gradient_checkpointing_enable()         model.train()          model.config.dec...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 2

Context: ...pout_prob": 0.0}              # BartConfig has no hidden_dropout_prob.             if not hasattr(decoder_config, "hidd...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ..._hidden_state"].shape, (input_ids.shape + (config.hidden_size,))         )      def check_encoder_decoder_model...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `ids_tensor`

Occurrences: 6

Context: ...ch_device, )  from ...test_modeling_common import ids_tensor from ..bart.test_modeling_bart import BartStandal...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `ignore_pad_tokens_output`

Occurrences: 2

Context: ...=torch.long)         torch.manual_seed(0)         ignore_pad_tokens_output = model(             input_ids, attention_mask, l...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `input_dict`

Occurrences: 8

Context: ...o be expanded to a youth america'cup."""          input_dict = tokenizer(             [ARTICLE_SIGMA, ARTICLE_...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `input_ids`

Occurrences: 89

Context: ...ed_configs(         self,         config,         input_ids,         attention_mask,         encoder_hidden_s...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `input_ids_dict`

Occurrences: 24

Context: ...    def test_encoder_decoder_model(self):         input_ids_dict = self.prepare_config_and_inputs()         self.c...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `input_mask`

Occurrences: 12

Context: ...nput_ids,             token_type_ids,             input_mask,             sequence_labels,             token_l...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `inputs_dict`

Occurrences: 10

Context: ...st_training_gradient_checkpointing(self):         inputs_dict = self.prepare_config_and_inputs()         encode...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `is_decoder`

Occurrences: 3

Context: ...   self.assertTrue(encoder_decoder_config.decoder.is_decoder)          enc_dec_model = EncoderDecoderModel(enc...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `is_encoder_decoder`

Occurrences: 2

Context: ...l()          self.assertTrue(enc_dec_model.config.is_encoder_decoder)          outputs_encoder_decoder = enc_dec_model...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...empfile import unittest  from transformers import is_torch_available, logging from transformers.testing_utils import (...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...     )          encoder_outputs = BaseModelOutput(last_hidden_state=encoder_hidden_states)         outputs_encoder_de...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `lm_labels`

Occurrences: 4

Context: ...,             encoder_attention_mask,             lm_labels,         ) = decoder_config_and_inputs          #...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ..._model_prefix].state_dict()         model.encoder.load_state_dict(decoder_state_dict, strict=False)          torch....

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `manual_seed`

Occurrences: 5

Context: ...   labels,         **kwargs,     ):         torch.manual_seed(0)         encoder_model, decoder_model = self.ge...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `max_diff`

Occurrences: 6

Context: ...       out_1[np.isnan(out_1)] = 0                 max_diff = np.amax(np.abs(out_1 - out_2))                 ...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `max_length`

Occurrences: 7

Context: ...ec_model.config.decoder.pad_token_id,             max_length=decoder_config.max_length,         )         self...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...             self, batch_size=13, hidden_size=32, max_position_embeddings=512         )         encoder_config_and_inputs =...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `model_eager`

Occurrences: 7

Context: ...dirname, attn_implementation="sdpa")              model_eager = EncoderDecoderModel.from_pretrained(           ...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `model_inputs`

Occurrences: 4

Context: ... 0         model.config.pad_token_id = 0          model_inputs = {             "input_ids": inputs_dict["input_i...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `model_kwargs`

Occurrences: 4

Context: ....save_pretrained(decoder_tmp_dirname)             model_kwargs = {"encoder_hidden_dropout_prob": 0.0}           ...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `model_result`

Occurrences: 5

Context: ...(torch_device)         tied_model.eval()          model_result = model(             input_ids=input_ids,        ...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `model_sdpa`

Occurrences: 6

Context: ...    model.save_pretrained(tmpdirname)             model_sdpa = EncoderDecoderModel.from_pretrained(tmpdirname)...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `model_sdpa_explicit`

Occurrences: 5

Context: ...sdpa" and decoder_attn == "sdpa":                 model_sdpa_explicit = EncoderDecoderModel.from_pretrained(tmpdirname,...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `model_tester`

Occurrences: 9

Context: ...     def prepare_config_and_inputs(self):         model_tester = BertModelTester(self)         encoder_config_an...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `model_tester_decoder`

Occurrences: 6

Context: ...er = BertModelTester(self, batch_size=13)         model_tester_decoder = GPT2ModelTester(self, batch_size=13)         en...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `model_tester_encoder`

Occurrences: 6

Context: ...     def prepare_config_and_inputs(self):         model_tester_encoder = BertModelTester(self, batch_size=13)         mo...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...        RobertaModel,     )     from transformers.modeling_outputs import BaseModelOutput   @require_torch class Enc...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...        logger = logging.get_logger("transformers.modeling_utils")         logger.warning_once.cache_clear()      ...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `named_modules`

Occurrences: 1

Context: ...)              for name, submodule in model_eager.named_modules():                 class_name = submodule.__class...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `new_tensor`

Occurrences: 1

Context: ...   ]         )         attention_mask = input_ids.new_tensor(input_ids != 5)         labels = torch.tensor(   ...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...)         enc_dec_model.eval()         with torch.no_grad():             outputs = enc_dec_model(          ...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ...        encoder_attentions[0].shape[-3:], (config.num_attention_heads, input_ids.shape[-1], input_ids.shape[-1])       ...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `num_decoder_layers`

Occurrences: 5

Context: ...uts_encoder_decoder["decoder_attentions"]         num_decoder_layers = (             decoder_config.num_decoder_layers...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ... self.assertEqual(len(encoder_attentions), config.num_hidden_layers)          self.assertEqual(             encoder_a...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `numpy`

Occurrences: 7

Context: ...ModelTester   if is_torch_available():     import numpy as np     import torch      from transformers imp...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `output_attentions`

Occurrences: 5

Context: ...ttention_mask=decoder_attention_mask,             output_attentions=True,         )         self._check_output_with_a...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `output_ids`

Occurrences: 6

Context: ...           return_tensors="pt",         )         output_ids = model.generate(             input_dict["input_i...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `outputs_encoder_decoder`

Occurrences: 32

Context: ...enc_dec_model.config.is_encoder_decoder)          outputs_encoder_decoder = enc_dec_model(             input_ids=input_ids,...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `pad_token_id`

Occurrences: 6

Context: ...      # Bert does not have a bos token id, so use pad_token_id instead         generated_output = enc_dec_model....

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 28

Context: ...nfig):         raise NotImplementedError      def prepare_config_and_inputs(self):         raise NotImplementedError      def...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `prepare_config_and_inputs_for_decoder`

Occurrences: 6

Context: ...         decoder_config_and_inputs = model_tester.prepare_config_and_inputs_for_decoder()         (             config,             input...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `random_slice_idx`

Occurrences: 6

Context: ...n_mask=decoder_attention_mask,         )          random_slice_idx = ids_tensor((1,), model_result[0].shape[-1]).ite...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `recent`

Occurrences: 3

Context: ...ever, the list is missing numerous incidents from recent months. Among them, according to various media ou...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `require_deterministic_for_xpu`

Occurrences: 4

Context: ...import (     CaptureLogger,     Expectations,     require_deterministic_for_xpu,     require_torch,     slow,     torch_device, )...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `require_torch`

Occurrences: 9

Context: ...ectations,     require_deterministic_for_xpu,     require_torch,     slow,     torch_device, )  from ...test_mode...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `return_dict`

Occurrences: 8

Context: ...ttention_mask=decoder_attention_mask,             return_dict=True,         )          self.assertEqual(       ...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ..._length",             max_length=512,             return_tensors="pt",         )         output_ids = model.genera...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `save_pretrained`

Occurrences: 8

Context: ...tmp_dirname,         ):             encoder_model.save_pretrained(encoder_tmp_dirname)             decoder_model.sa...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `sequence_labels`

Occurrences: 5

Context: ...ken_type_ids,             input_mask,             sequence_labels,             token_labels,             choice_lab...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `skip_special_tokens`

Occurrences: 3

Context: ...     summary = tokenizer.batch_decode(output_ids, skip_special_tokens=True)          self.assertEqual(summary, [EXPECTE...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...decoder._modules[model.decoder.base_model_prefix].state_dict()         model.encoder.load_state_dict(decoder_s...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `supports_sdpa`

Occurrences: 3

Context: ...t   @require_torch class EncoderDecoderMixin:     supports_sdpa = False      def get_encoder_decoder_model(self, ...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `tempfile`

Occurrences: 9

Context: ...ons and # limitations under the License.   import tempfile import unittest  from transformers import is_torc...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `test_bert2bert_default_decoder_attention_mask`

Occurrences: 1

Context: ...UMMARY_SIGMA, EXPECTED_SUMMARY_AMERICA])      def test_bert2bert_default_decoder_attention_mask(self):         torch.manual_seed(0)         test_...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `test_bert2bert_summarization`

Occurrences: 1

Context: ...ecoder_token_labels,         }      @slow     def test_bert2bert_summarization(self):         model = EncoderDecoderModel.from_p...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `test_bert2gpt2_summarization`

Occurrences: 1

Context: ... @slow     @require_deterministic_for_xpu     def test_bert2gpt2_summarization(self):         model = EncoderDecoderModel.from_p...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `test_configuration_tie`

Occurrences: 1

Context: ...g) == id(model.config.encoder)      @slow     def test_configuration_tie(self):         model = self.get_from_encoderdecod...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `test_dict`

Occurrences: 3

Context: ..._mask(self):         torch.manual_seed(0)         test_dict = self.prepare_config_and_inputs()         encode...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `test_encoder_decoder_model`

Occurrences: 1

Context: ...tol=1e-4                 )             )      def test_encoder_decoder_model(self):         input_ids_dict = self.prepare_conf...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `test_encoder_decoder_model_from_pretrained`

Occurrences: 1

Context: ...rom_pretrained_configs(**input_ids_dict)      def test_encoder_decoder_model_from_pretrained(self):         input_ids_dict = self.prepare_conf...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `test_encoder_decoder_model_from_pretrained_configs`

Occurrences: 1

Context: ..._encoder_decoder_model(**input_ids_dict)      def test_encoder_decoder_model_from_pretrained_configs(self):         input_ids_dict = self.prepare_conf...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `test_encoder_decoder_model_from_pretrained_return_dict`

Occurrences: 1

Context: ...ned(**input_ids_dict, return_dict=False)      def test_encoder_decoder_model_from_pretrained_return_dict(self):         input_ids_dict = self.prepare_conf...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `test_encoder_decoder_model_from_pretrained_using_model_paths`

Occurrences: 1

Context: ...ined(**input_ids_dict, return_dict=True)      def test_encoder_decoder_model_from_pretrained_using_model_paths(self):         input_ids_dict = self.prepare_conf...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `test_encoder_decoder_model_generate`

Occurrences: 1

Context: ...attentions_from_config(**input_ids_dict)      def test_encoder_decoder_model_generate(self):         input_ids_dict = self.prepare_conf...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `test_encoder_decoder_model_labels`

Occurrences: 1

Context: ..._encoder_decoder_model(**input_ids_dict)      def test_encoder_decoder_model_labels(self):         input_ids_dict = self.prepare_conf...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `test_encoder_decoder_model_output_attentions`

Occurrences: 1

Context: ...r_decoder_model_labels(**input_ids_dict)      def test_encoder_decoder_model_output_attentions(self):         input_ids_dict = self.prepare_conf...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `test_encoder_decoder_model_output_attentions_from_config`

Occurrences: 1

Context: ...odel_output_attentions(**input_ids_dict)      def test_encoder_decoder_model_output_attentions_from_config(self):         input_ids_dict = self.prepare_conf...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `test_encoder_decoder_model_shared_weights`

Occurrences: 4

Context: ...FORCED, it was just not working before.")     def test_encoder_decoder_model_shared_weights(self):         input_ids_dict = self.prepare_conf...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `test_modeling_bart`

Occurrences: 1

Context: ...est_modeling_common import ids_tensor from ..bart.test_modeling_bart import BartStandaloneDecoderModelTester from ..be...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `test_modeling_bert`

Occurrences: 1

Context: ...port BartStandaloneDecoderModelTester from ..bert.test_modeling_bert import BertModelTester from ..bert_generation.tes...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `test_modeling_bert_generation`

Occurrences: 1

Context: ...ert import BertModelTester from ..bert_generation.test_modeling_bert_generation import BertGenerationEncoderTester from ..gpt2.te...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ...ire_torch,     slow,     torch_device, )  from ...test_modeling_common import ids_tensor from ..bart.test_modeling_bart ...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `test_modeling_prophetnet`

Occurrences: 1

Context: ...ing_gpt2 import GPT2ModelTester from ..prophetnet.test_modeling_prophetnet import ProphetNetStandaloneDecoderModelTester fro...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `test_modeling_roberta`

Occurrences: 1

Context: ...hetNetStandaloneDecoderModelTester from ..roberta.test_modeling_roberta import RobertaModelTester   if is_torch_available...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `test_real_model_save_load_from_pretrained`

Occurrences: 1

Context: ... @slow     @require_deterministic_for_xpu     def test_real_model_save_load_from_pretrained(self):         model_2 = self.get_pretrained_mode...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `test_roberta2roberta_summarization`

Occurrences: 1

Context: ... @slow     @require_deterministic_for_xpu     def test_roberta2roberta_summarization(self):         model = EncoderDecoderModel.from_p...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `test_save_and_load_from_encoder_decoder_pretrained`

Occurrences: 1

Context: ...lf.check_save_and_load(**input_ids_dict)      def test_save_and_load_from_encoder_decoder_pretrained(self):         input_ids_dict = self.prepare_conf...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `test_save_and_load_from_pretrained`

Occurrences: 1

Context: ...ths(**input_ids_dict, return_dict=False)      def test_save_and_load_from_pretrained(self):         input_ids_dict = self.prepare_conf...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `test_sdpa_can_dispatch_composite_models`

Occurrences: 1

Context: ...    self.assertLessEqual(max_diff, 1e-5)      def test_sdpa_can_dispatch_composite_models(self):         if not self.supports_sdpa:        ...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...decoder_shared_weights(**input_ids_dict)      def test_training_gradient_checkpointing(self):         inputs_dict = self.prepare_config_...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ort is_torch_available, logging from transformers.testing_utils import (     CaptureLogger,     Expectations,    ...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `tie_encoder_decoder`

Occurrences: 1

Context: ..._encoder_model.config, tied_decoder_model.config, tie_encoder_decoder=True         )         tied_model = EncoderDecode...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `tied_decoder_model`

Occurrences: 3

Context: ... torch.manual_seed(0)         tied_encoder_model, tied_decoder_model = self.get_encoder_decoder_model(config, decoder_...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `tied_encoder_model`

Occurrences: 3

Context: ...rict=False)          torch.manual_seed(0)         tied_encoder_model, tied_decoder_model = self.get_encoder_decoder_mo...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `tied_model`

Occurrences: 9

Context: ...onfig, tie_encoder_decoder=True         )         tied_model = EncoderDecoderModel(encoder=tied_encoder_model,...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `tied_model_result`

Occurrences: 4

Context: ...n_mask=decoder_attention_mask,         )          tied_model_result = tied_model(             input_ids=input_ids,   ...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `tmp_dirname`

Occurrences: 3

Context: ...            with tempfile.TemporaryDirectory() as tmp_dirname:                 model_2.save_pretrained(tmp_dirn...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `token_labels`

Occurrences: 6

Context: ...ut_mask,             sequence_labels,             token_labels,             choice_labels,         ) = encoder_c...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `token_type_ids`

Occurrences: 5

Context: ...       config,             input_ids,             token_type_ids,             input_mask,             sequence_lab...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `tokenizer_in`

Occurrences: 2

Context: ...il-fp16")          model.to(torch_device)         tokenizer_in = AutoTokenizer.from_pretrained("google-bert/bert...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `tokenizer_out`

Occurrences: 2

Context: ...pretrained("google-bert/bert-base-cased")         tokenizer_out = AutoTokenizer.from_pretrained("openai-community...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `torch`

Occurrences: 15

Context: ...ch_available():     import numpy as np     import torch      from transformers import (         AutoConfi...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `torch_device`

Occurrences: 32

Context: ...inistic_for_xpu,     require_torch,     slow,     torch_device, )  from ...test_modeling_common import ids_tenso...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `transformers`

Occurrences: 6

Context: ... License.   import tempfile import unittest  from transformers import is_torch_available, logging from transform...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `transformers.modeling_outputs`

Occurrences: 1

Context: ...ForCausalLM,         RobertaModel,     )     from transformers.modeling_outputs import BaseModelOutput   @require_torch class Enc...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...nsformers import is_torch_available, logging from transformers.testing_utils import (     CaptureLogger,     Expectations,    ...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `unittest`

Occurrences: 12

Context: ...tions under the License.   import tempfile import unittest  from transformers import is_torch_available, log...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `use_cache`

Occurrences: 3

Context: ...  #  disable cache for now         decoder_config.use_cache = False         return {             "config": co...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `using`

Occurrences: 4

Context: ... ARTICLE_PS3 = """The problem is affecting people using the older versions of the PlayStation 3, called t...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `vocab_size`

Occurrences: 10

Context: ...shape, (decoder_input_ids.shape + (decoder_config.vocab_size,))         )         self.assertEqual(           ...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...ger("transformers.modeling_utils")         logger.warning_once.cache_clear()          with CaptureLogger(logger)...

[View in documentation](test_modeling_encoder_decoder.py_docs.md)

