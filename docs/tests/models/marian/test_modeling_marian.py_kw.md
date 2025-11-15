# Keywords: test_modeling_marian.py

**File**: `tests/models/marian/test_modeling_marian.py`
**Keywords extracted**: 212

---

## Keyword Index

### `AssertionError`

Occurrences: 1

Context: ...          msg = prefix + ": " + msg         raise AssertionError(msg)   def _long_tensor(tok_lst):     return torc...

[View in documentation](test_modeling_marian.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ...ort torch      from transformers import (         AutoConfig,         AutoModelWithLMHead,         AutoTokeniz...

[View in documentation](test_modeling_marian.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ... AutoConfig,         AutoModelWithLMHead,         AutoTokenizer,         MarianModel,         MarianMTModel,     ...

[View in documentation](test_modeling_marian.py_docs.md)

### `ConfigTester`

Occurrences: 3

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_marian.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 3

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_marian.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021, The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_marian.py_docs.md)

### `MarianConfig`

Occurrences: 6

Context: ... import cached_property  from transformers import MarianConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_marian.py_docs.md)

### `MarianDecoder`

Occurrences: 5

Context: ...rs.models.marian.modeling_marian import (         MarianDecoder,         MarianEncoder,         MarianForCausalLM...

[View in documentation](test_modeling_marian.py_docs.md)

### `MarianEncoder`

Occurrences: 2

Context: ...ng_marian import (         MarianDecoder,         MarianEncoder,         MarianForCausalLM,         shift_tokens_...

[View in documentation](test_modeling_marian.py_docs.md)

### `MarianIntegrationTest`

Occurrences: 9

Context: ... @require_sentencepiece @require_tokenizers class MarianIntegrationTest(unittest.TestCase):     src = "en"     tgt = "de"...

[View in documentation](test_modeling_marian.py_docs.md)

### `MarianModel`

Occurrences: 5

Context: ...toModelWithLMHead,         AutoTokenizer,         MarianModel,         MarianMTModel,         TranslationPipeli...

[View in documentation](test_modeling_marian.py_docs.md)

### `MarianModelTest`

Occurrences: 1

Context: ...abs().max().item() < 1e-3)   @require_torch class MarianModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_marian.py_docs.md)

### `MarianModelTester`

Occurrences: 2

Context: ...er_attention_mask": attention_mask,     }   class MarianModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_marian.py_docs.md)

### `MarianStandaloneDecoderModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class MarianStandaloneDecoderModelTest(ModelTesterMixin, GenerationTesterMixin, unittest...

[View in documentation](test_modeling_marian.py_docs.md)

### `MarianStandaloneDecoderModelTester`

Occurrences: 2

Context: ...._assert_generated_batch_equal_expected()   class MarianStandaloneDecoderModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_marian.py_docs.md)

### `ModelTesterMixin`

Occurrences: 3

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_marian.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...in, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_marian.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Marian model."""  import tempfile import unittest...

[View in documentation](test_modeling_marian.py_docs.md)

### `TemporaryDirectory`

Occurrences: 4

Context: ... outputs.last_hidden_state          with tempfile.TemporaryDirectory() as tmpdirname:             encoder = model.get_...

[View in documentation](test_modeling_marian.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (MarianModel, MarianMTM...

[View in documentation](test_modeling_marian.py_docs.md)

### `TestMarian_EN_DE_More`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class TestMarian_EN_DE_More(MarianIntegrationTest):     @slow     def test_fo...

[View in documentation](test_modeling_marian.py_docs.md)

### `TestMarian_EN_FR`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class TestMarian_EN_FR(MarianIntegrationTest):     src = "en"     tgt = ...

[View in documentation](test_modeling_marian.py_docs.md)

### `TestMarian_FI_EN_V2`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class TestMarian_FI_EN_V2(MarianIntegrationTest):     src = "fi"     tgt = ...

[View in documentation](test_modeling_marian.py_docs.md)

### `TestMarian_FR_EN`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class TestMarian_FR_EN(MarianIntegrationTest):     src = "fr"     tgt = ...

[View in documentation](test_modeling_marian.py_docs.md)

### `TestMarian_MT_EN`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class TestMarian_MT_EN(MarianIntegrationTest):     """Cover low resource...

[View in documentation](test_modeling_marian.py_docs.md)

### `TestMarian_RU_FR`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class TestMarian_RU_FR(MarianIntegrationTest):     src = "ru"     tgt = ...

[View in documentation](test_modeling_marian.py_docs.md)

### `TestMarian_en_ROMANCE`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class TestMarian_en_ROMANCE(MarianIntegrationTest):     """Multilingual on ta...

[View in documentation](test_modeling_marian.py_docs.md)

### `TestMarian_en_zh`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class TestMarian_en_zh(MarianIntegrationTest):     src = "en"     tgt = ...

[View in documentation](test_modeling_marian.py_docs.md)

### `TranslationPipeline`

Occurrences: 2

Context: ...      MarianModel,         MarianMTModel,         TranslationPipeline,     )     from transformers.models.marian.modeli...

[View in documentation](test_modeling_marian.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ..._class(config)             with self.assertRaises(ValueError):                 model.resize_decoder_token_embe...

[View in documentation](test_modeling_marian.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...on_mask,     }   class MarianModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_marian.py_docs.md)

### `_assert_generated_batch_equal_expected`

Occurrences: 9

Context: ...)         else:             return model      def _assert_generated_batch_equal_expected(self, **tokenizer_kwargs):         generated_word...

[View in documentation](test_modeling_marian.py_docs.md)

### `_long_tensor`

Occurrences: 1

Context: ...: " + msg         raise AssertionError(msg)   def _long_tensor(tok_lst):     return torch.tensor(tok_lst, dtype=...

[View in documentation](test_modeling_marian.py_docs.md)

### `adjust_logits_generation`

Occurrences: 1

Context: ...urce/high perplexity setting. This breaks without adjust_logits_generation overwritten"""      src = "mt"     tgt = "en"    ...

[View in documentation](test_modeling_marian.py_docs.md)

### `all_model_classes`

Occurrences: 8

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (MarianModel, MarianMTModel) if is_torch_availa...

[View in documentation](test_modeling_marian.py_docs.md)

### `assert_tensors_close`

Occurrences: 1

Context: ...ing_use_reentrant_false(self):         pass   def assert_tensors_close(a, b, atol=1e-12, prefix=""):     """If tensors h...

[View in documentation](test_modeling_marian.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...    dropout=self.hidden_dropout_prob,             attention_dropout=self.attention_probs_dropout_prob,             ma...

[View in documentation](test_modeling_marian.py_docs.md)

### `attention_mask`

Occurrences: 34

Context: ...config,     input_ids,     decoder_input_ids,     attention_mask=None,     decoder_attention_mask=None, ):     if ...

[View in documentation](test_modeling_marian.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=100,        ...

[View in documentation](test_modeling_marian.py_docs.md)

### `attn_mask`

Occurrences: 9

Context: ...).eval()          # create attention mask         attn_mask = torch.ones(input_ids.shape, dtype=torch.long, d...

[View in documentation](test_modeling_marian.py_docs.md)

### `bad_words_ids`

Occurrences: 1

Context: ...  c = model.config         self.assertListEqual(c.bad_words_ids, [[c.pad_token_id]])         self.assertEqual(c.m...

[View in documentation](test_modeling_marian.py_docs.md)

### `base_model_out_len`

Occurrences: 1

Context: ...oder_key_length = decoder_seq_length         self.base_model_out_len = 2         self.decoder_attention_idx = 1      d...

[View in documentation](test_modeling_marian.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ...       )         generated_words = self.tokenizer.batch_decode(generated_ids, skip_special_tokens=True)         ...

[View in documentation](test_modeling_marian.py_docs.md)

### `batch_size`

Occurrences: 16

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_marian.py_docs.md)

### `bos_token_id`

Occurrences: 10

Context: ...  eos_token_id=2,         pad_token_id=1,         bos_token_id=0,         decoder_start_token_id=3,     ):      ...

[View in documentation](test_modeling_marian.py_docs.md)

### `cached_property`

Occurrences: 3

Context: ...rt tempfile import unittest from functools import cached_property  from transformers import MarianConfig, is_torch_...

[View in documentation](test_modeling_marian.py_docs.md)

### `check_encoder_decoder_model_standalone`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def check_encoder_decoder_model_standalone(self, config, inputs_dict):         model = Maria...

[View in documentation](test_modeling_marian.py_docs.md)

### `config_and_inputs`

Occurrences: 10

Context: ...coder_model_past_with_large_inputs(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_marian.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...)         self.config_tester = ConfigTester(self, config_class=MarianConfig)      def test_config(self):        ...

[View in documentation](test_modeling_marian.py_docs.md)

### `config_tester`

Occurrences: 4

Context: ...del_tester = MarianModelTester(self)         self.config_tester = ConfigTester(self, config_class=MarianConfig)  ...

[View in documentation](test_modeling_marian.py_docs.md)

### `create_and_check_decoder_model_attention_mask_past`

Occurrences: 2

Context: ...e, output_from_no_past_slice, atol=1e-3)      def create_and_check_decoder_model_attention_mask_past(         self,         config,         input_ids,...

[View in documentation](test_modeling_marian.py_docs.md)

### `create_and_check_decoder_model_past`

Occurrences: 2

Context: ...n_mask,             lm_labels,         )      def create_and_check_decoder_model_past(         self,         config,         input_ids,...

[View in documentation](test_modeling_marian.py_docs.md)

### `create_and_check_decoder_model_past_large_inputs`

Occurrences: 2

Context: ...uts()         return config, inputs_dict      def create_and_check_decoder_model_past_large_inputs(self, config, inputs_dict):         model = Maria...

[View in documentation](test_modeling_marian.py_docs.md)

### `d_model`

Occurrences: 9

Context: ...          vocab_size=self.vocab_size,             d_model=self.hidden_size,             encoder_layers=self...

[View in documentation](test_modeling_marian.py_docs.md)

### `decoder_attention_heads`

Occurrences: 7

Context: ...ntion_heads=self.num_attention_heads,             decoder_attention_heads=self.num_attention_heads,             encoder_ffn...

[View in documentation](test_modeling_marian.py_docs.md)

### `decoder_attention_idx`

Occurrences: 1

Context: ...         self.base_model_out_len = 2         self.decoder_attention_idx = 1      def prepare_config_and_inputs(self):    ...

[View in documentation](test_modeling_marian.py_docs.md)

### `decoder_attention_mask`

Occurrences: 5

Context: ...  decoder_input_ids,     attention_mask=None,     decoder_attention_mask=None, ):     if attention_mask is None:         a...

[View in documentation](test_modeling_marian.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 6

Context: ...coder_ffn_dim=self.intermediate_size,             decoder_ffn_dim=self.intermediate_size,             dropout=self....

[View in documentation](test_modeling_marian.py_docs.md)

### `decoder_input_ids`

Occurrences: 8

Context: ...arian_inputs_dict(     config,     input_ids,     decoder_input_ids,     attention_mask=None,     decoder_attention_m...

[View in documentation](test_modeling_marian.py_docs.md)

### `decoder_key_length`

Occurrences: 1

Context: ...r_decoder          self.scope = None         self.decoder_key_length = decoder_seq_length         self.base_model_out_...

[View in documentation](test_modeling_marian.py_docs.md)

### `decoder_layers`

Occurrences: 8

Context: ...ncoder_layers=self.num_hidden_layers,             decoder_layers=self.num_hidden_layers,             encoder_atten...

[View in documentation](test_modeling_marian.py_docs.md)

### `decoder_seq_length`

Occurrences: 8

Context: ...       batch_size=13,         d_model=16,         decoder_seq_length=7,         is_training=True,         is_decoder=T...

[View in documentation](test_modeling_marian.py_docs.md)

### `decoder_start_token_id`

Occurrences: 12

Context: ...  pad_token_id=1,         bos_token_id=0,         decoder_start_token_id=3,     ):         self.parent = parent         se...

[View in documentation](test_modeling_marian.py_docs.md)

### `desired_keys`

Occurrences: 2

Context: ...ids, model_inputs.input_ids[0].tolist())          desired_keys = {             "input_ids",             "attenti...

[View in documentation](test_modeling_marian.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...tention_mask)         model.generate(num_beams=4, do_sample=True, early_stopping=False, num_return_sequences=...

[View in documentation](test_modeling_marian.py_docs.md)

### `early_stopping`

Occurrences: 1

Context: ...      model.generate(num_beams=4, do_sample=True, early_stopping=False, num_return_sequences=3)      def test_shar...

[View in documentation](test_modeling_marian.py_docs.md)

### `embed_tokens`

Occurrences: 11

Context: ...elf.assertIs(                 model.get_encoder().embed_tokens.weight,                 model.get_decoder().embed...

[View in documentation](test_modeling_marian.py_docs.md)

### `encoder_attention_heads`

Occurrences: 6

Context: ...ecoder_layers=self.num_hidden_layers,             encoder_attention_heads=self.num_attention_heads,             decoder_att...

[View in documentation](test_modeling_marian.py_docs.md)

### `encoder_attention_mask`

Occurrences: 1

Context: ...den_states=encoder_last_hidden_state,             encoder_attention_mask=inputs_dict["attention_mask"],         )[0]      ...

[View in documentation](test_modeling_marian.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 1

Context: ...ntion_heads=self.num_attention_heads,             encoder_ffn_dim=self.intermediate_size,             decoder_ffn_d...

[View in documentation](test_modeling_marian.py_docs.md)

### `encoder_hidden_states`

Occurrences: 1

Context: ...nputs_dict["decoder_attention_mask"],             encoder_hidden_states=encoder_last_hidden_state,             encoder_at...

[View in documentation](test_modeling_marian.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 4

Context: ...)         outputs = model(**inputs_dict)          encoder_last_hidden_state = outputs.encoder_last_hidden_state         last_...

[View in documentation](test_modeling_marian.py_docs.md)

### `encoder_layers`

Occurrences: 1

Context: ...            d_model=self.hidden_size,             encoder_layers=self.num_hidden_layers,             decoder_layer...

[View in documentation](test_modeling_marian.py_docs.md)

### `eos_token_id`

Occurrences: 14

Context: ...0.1,         max_position_embeddings=100,         eos_token_id=2,         pad_token_id=1,         bos_token_id=0...

[View in documentation](test_modeling_marian.py_docs.md)

### `expected_ids`

Occurrences: 2

Context: ...l frog"], ["Ich bin ein kleiner Frosch."]         expected_ids = [38, 121, 14, 697, 38848, 0]          model_inp...

[View in documentation](test_modeling_marian.py_docs.md)

### `expected_text`

Occurrences: 10

Context: ...    "Turn around and close your eyes.",     ]     expected_text = [         "Ich bin ein kleiner Frosch.",       ...

[View in documentation](test_modeling_marian.py_docs.md)

### `expected_w_pad`

Occurrences: 2

Context: ...eturn_tensors="pt").input_ids[0].tolist()         expected_w_pad = [38, 121, 14, 697, 38848, self.tokenizer.pad_to...

[View in documentation](test_modeling_marian.py_docs.md)

### `from_pretrained`

Occurrences: 7

Context: ...d(tmpdirname)             encoder = MarianEncoder.from_pretrained(tmpdirname).to(torch_device)          encoder_las...

[View in documentation](test_modeling_marian.py_docs.md)

### `functools`

Occurrences: 1

Context: ...n model."""  import tempfile import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_modeling_marian.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ...el.device, model_inputs.input_ids.device)         generated_ids = self.model.generate(             model_inputs.i...

[View in documentation](test_modeling_marian.py_docs.md)

### `generated_words`

Occurrences: 4

Context: ...equal_expected(self, **tokenizer_kwargs):         generated_words = self.translate_src_text(**tokenizer_kwargs)    ...

[View in documentation](test_modeling_marian.py_docs.md)

### `get_config`

Occurrences: 2

Context: ..._length], self.vocab_size)          config = self.get_config()         inputs_dict = prepare_marian_inputs_dic...

[View in documentation](test_modeling_marian.py_docs.md)

### `get_decoder`

Occurrences: 8

Context: ...dict):         model = MarianModel(config=config).get_decoder().to(torch_device).eval()         input_ids = inp...

[View in documentation](test_modeling_marian.py_docs.md)

### `get_encoder`

Occurrences: 6

Context: ...tory() as tmpdirname:             encoder = model.get_encoder()             encoder.save_pretrained(tmpdirname)...

[View in documentation](test_modeling_marian.py_docs.md)

### `half_seq_length`

Occurrences: 3

Context: ..., dtype=torch.long, device=torch_device)          half_seq_length = input_ids.shape[-1] // 2         attn_mask[:, h...

[View in documentation](test_modeling_marian.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...ion_heads=4,         intermediate_size=4,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_marian.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...ediate_size=4,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_marian.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ... use_labels=False,         vocab_size=99,         hidden_size=16,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_marian.py_docs.md)

### `ids_tensor`

Occurrences: 15

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_marian.py_docs.md)

### `input_dict`

Occurrences: 3

Context: ...    def test_generate_fp16(self):         config, input_dict = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_marian.py_docs.md)

### `input_ids`

Occurrences: 43

Context: ...  def prepare_marian_inputs_dict(     config,     input_ids,     decoder_input_ids,     attention_mask=None, ...

[View in documentation](test_modeling_marian.py_docs.md)

### `input_ids_w_pad`

Occurrences: 2

Context: ..., ids)      def test_pad_not_split(self):         input_ids_w_pad = self.tokenizer(["I am a small frog <pad>"], ret...

[View in documentation](test_modeling_marian.py_docs.md)

### `inputs_dict`

Occurrences: 17

Context: ...size)          config = self.get_config()         inputs_dict = prepare_marian_inputs_dict(config, input_ids, d...

[View in documentation](test_modeling_marian.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=4,         hidden_act="gelu",         hidden_drop...

[View in documentation](test_modeling_marian.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...r_seq_length=7,         is_training=True,         is_decoder=True,         use_attention_mask=True,         us...

[View in documentation](test_modeling_marian.py_docs.md)

### `is_encoder_decoder`

Occurrences: 7

Context: ...if is_torch_available()         else {}     )     is_encoder_decoder = True     test_missing_keys = False      def set...

[View in documentation](test_modeling_marian.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ..._property  from transformers import MarianConfig, is_torch_available from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_marian.py_docs.md)

### `is_training`

Occurrences: 7

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_labels=False,         vocab_siz...

[View in documentation](test_modeling_marian.py_docs.md)

### `last_hidden_state`

Occurrences: 9

Context: ...t_input_ids, attention_mask=next_attention_mask)["last_hidden_state"]         output_from_past = model(next_tokens, a...

[View in documentation](test_modeling_marian.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ...ab_size + 1, config.d_model))          # check if lm_head is also resized         config, _ = self.model_te...

[View in documentation](test_modeling_marian.py_docs.md)

### `lm_labels`

Occurrences: 6

Context: ... self.decoder_seq_length], vocab_size=2)          lm_labels = None         if self.use_labels:             lm...

[View in documentation](test_modeling_marian.py_docs.md)

### `max_indices`

Occurrences: 2

Context: ...     outputs = self.model(**model_inputs)         max_indices = outputs.logits.argmax(-1)         self.tokenize...

[View in documentation](test_modeling_marian.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...s, [[c.pad_token_id]])         self.assertEqual(c.max_length, 512)         self.assertEqual(c.decoder_start_to...

[View in documentation](test_modeling_marian.py_docs.md)

### `max_position_embeddings`

Occurrences: 10

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=100,         eos_token_id=2,         pad_token_id...

[View in documentation](test_modeling_marian.py_docs.md)

### `missing_keys`

Occurrences: 1

Context: ...ing_info=True)             self.assertEqual(info["missing_keys"], set())      def test_decoder_model_past_with_l...

[View in documentation](test_modeling_marian.py_docs.md)

### `model`

Occurrences: 59

Context: ... License. """Testing suite for the PyTorch Marian model."""  import tempfile import unittest from functoo...

[View in documentation](test_modeling_marian.py_docs.md)

### `model_class`

Occurrences: 17

Context: ...el_tester.prepare_config_and_inputs()         for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_marian.py_docs.md)

### `model_inputs`

Occurrences: 12

Context: ...slate_src_text(self, **tokenizer_kwargs):         model_inputs = self.tokenizer(self.src_text, padding=True, ret...

[View in documentation](test_modeling_marian.py_docs.md)

### `model_name`

Occurrences: 5

Context: ...thod     def setUpClass(cls) -> None:         cls.model_name = f"Helsinki-NLP/opus-mt-{cls.src}-{cls.tgt}"    ...

[View in documentation](test_modeling_marian.py_docs.md)

### `model_tester`

Occurrences: 16

Context: ...g_keys = False      def setUp(self):         self.model_tester = MarianModelTester(self)         self.config_tes...

[View in documentation](test_modeling_marian.py_docs.md)

### `modeling_marian`

Occurrences: 1

Context: ...peline,     )     from transformers.models.marian.modeling_marian import (         MarianDecoder,         MarianEnc...

[View in documentation](test_modeling_marian.py_docs.md)

### `next_attention_mask`

Occurrences: 3

Context: ...rch.cat([input_ids, next_tokens], dim=-1)         next_attention_mask = torch.cat([attention_mask, next_attn_mask], dim...

[View in documentation](test_modeling_marian.py_docs.md)

### `next_attn_mask`

Occurrences: 2

Context: ...((self.batch_size, 3), config.vocab_size)         next_attn_mask = ids_tensor((self.batch_size, 3), 2)          # ...

[View in documentation](test_modeling_marian.py_docs.md)

### `next_input_ids`

Occurrences: 11

Context: ...te hypothetical multiple next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size...

[View in documentation](test_modeling_marian.py_docs.md)

### `next_tokens`

Occurrences: 10

Context: ...e next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size, 3), config.vocab_s...

[View in documentation](test_modeling_marian.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...el_inputs["use_cache"] = False         with torch.no_grad():             outputs = self.model(**model_input...

[View in documentation](test_modeling_marian.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...den_size=16,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=4,         hidden_ac...

[View in documentation](test_modeling_marian.py_docs.md)

### `num_beams`

Occurrences: 2

Context: ...ntion_mask=attention_mask)         model.generate(num_beams=4, do_sample=True, early_stopping=False, num_retu...

[View in documentation](test_modeling_marian.py_docs.md)

### `num_hidden_layers`

Occurrences: 7

Context: ...   vocab_size=99,         hidden_size=16,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_marian.py_docs.md)

### `num_return_sequences`

Occurrences: 1

Context: ...um_beams=4, do_sample=True, early_stopping=False, num_return_sequences=3)      def test_share_encoder_decoder_embeddings...

[View in documentation](test_modeling_marian.py_docs.md)

### `output_from_no_past`

Occurrences: 6

Context: ...attention_mask, next_attn_mask], dim=-1)          output_from_no_past = model(next_input_ids, attention_mask=next_atten...

[View in documentation](test_modeling_marian.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 6

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, -3:, random_slice_idx].d...

[View in documentation](test_modeling_marian.py_docs.md)

### `output_from_past`

Occurrences: 9

Context: ...next_attention_mask)["last_hidden_state"]         output_from_past = model(next_tokens, attention_mask=next_attentio...

[View in documentation](test_modeling_marian.py_docs.md)

### `output_from_past_slice`

Occurrences: 7

Context: ...o_past[:, -3:, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, :, random_slice_idx].detach...

[View in documentation](test_modeling_marian.py_docs.md)

### `output_loading_info`

Occurrences: 1

Context: ...2, info = model_class.from_pretrained(tmpdirname, output_loading_info=True)             self.assertEqual(info["missing_...

[View in documentation](test_modeling_marian.py_docs.md)

### `outputs_no_past`

Occurrences: 2

Context: ...outputs_use_cache_conf = model(input_ids)         outputs_no_past = model(input_ids, use_cache=False)          self...

[View in documentation](test_modeling_marian.py_docs.md)

### `outputs_use_cache_conf`

Occurrences: 2

Context: ...utputs = model(input_ids, use_cache=True)         outputs_use_cache_conf = model(input_ids)         outputs_no_past = mode...

[View in documentation](test_modeling_marian.py_docs.md)

### `pad_token_id`

Occurrences: 16

Context: ...one:         attention_mask = input_ids.ne(config.pad_token_id)     if decoder_attention_mask is None:         d...

[View in documentation](test_modeling_marian.py_docs.md)

### `past_key_values`

Occurrences: 11

Context: ...=attention_mask, use_cache=True)          output, past_key_values = outputs.to_tuple()          # create hypothetic...

[View in documentation](test_modeling_marian.py_docs.md)

### `pct_different`

Occurrences: 2

Context: ...    raise Exception     except Exception:         pct_different = (torch.gt((a - b).abs(), atol)).float().mean()....

[View in documentation](test_modeling_marian.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...arianMTModel) if is_torch_available() else ()     pipeline_model_mapping = (         {             "feature-extraction": M...

[View in documentation](test_modeling_marian.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 13

Context: ..._start_token_id = decoder_start_token_id      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_marian.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 3

Context: ...d=self.decoder_start_token_id,         )      def prepare_config_and_inputs_for_common(self):         config, inputs_dict = self.prepare...

[View in documentation](test_modeling_marian.py_docs.md)

### `prepare_marian_inputs_dict`

Occurrences: 2

Context: ...CausalLM,         shift_tokens_right,     )   def prepare_marian_inputs_dict(     config,     input_ids,     decoder_input_ids...

[View in documentation](test_modeling_marian.py_docs.md)

### `random_other_next_tokens`

Occurrences: 2

Context: ..._tensor((1,), half_seq_length).item() + 1         random_other_next_tokens = ids_tensor((self.batch_size, 1), config.vocab_s...

[View in documentation](test_modeling_marian.py_docs.md)

### `random_seq_idx_to_change`

Occurrences: 2

Context: ...ange a random masked slice from input_ids         random_seq_idx_to_change = ids_tensor((1,), half_seq_length).item() + 1   ...

[View in documentation](test_modeling_marian.py_docs.md)

### `random_slice_idx`

Occurrences: 9

Context: ...         ]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_marian.py_docs.md)

### `renormalize_logits`

Occurrences: 1

Context: ..._beams=2,             max_length=128,             renormalize_logits=True,  # Marian should always renormalize its log...

[View in documentation](test_modeling_marian.py_docs.md)

### `require_sentencepiece`

Occurrences: 10

Context: ...able from transformers.testing_utils import (     require_sentencepiece,     require_tokenizers,     require_torch,     r...

[View in documentation](test_modeling_marian.py_docs.md)

### `require_tokenizers`

Occurrences: 10

Context: ...ing_utils import (     require_sentencepiece,     require_tokenizers,     require_torch,     require_torch_fp16,     s...

[View in documentation](test_modeling_marian.py_docs.md)

### `require_torch`

Occurrences: 5

Context: ...equire_sentencepiece,     require_tokenizers,     require_torch,     require_torch_fp16,     slow,     torch_devi...

[View in documentation](test_modeling_marian.py_docs.md)

### `resize_decoder_token_embeddings`

Occurrences: 4

Context: ...r.prepare_config_and_inputs()          # check if resize_decoder_token_embeddings raises an error when embeddings are shared       ...

[View in documentation](test_modeling_marian.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...er_start_token_id         )         model_inputs["return_dict"] = True         model_inputs["use_cache"] = Fals...

[View in documentation](test_modeling_marian.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...uts = self.tokenizer(self.src_text, padding=True, return_tensors="pt", **tokenizer_kwargs).to(             torch_d...

[View in documentation](test_modeling_marian.py_docs.md)

### `run_common_tests`

Occurrences: 2

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_save_load_strict(self):         c...

[View in documentation](test_modeling_marian.py_docs.md)

### `save_pretrained`

Occurrences: 4

Context: ...encoder = model.get_encoder()             encoder.save_pretrained(tmpdirname)             encoder = MarianEncoder.f...

[View in documentation](test_modeling_marian.py_docs.md)

### `seq_length`

Occurrences: 6

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_labels=F...

[View in documentation](test_modeling_marian.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...der = True     test_missing_keys = False      def setUp(self):         self.model_tester = MarianModelTes...

[View in documentation](test_modeling_marian.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ... "O", (3) tun -> machen      @classmethod     def setUpClass(cls) -> None:         cls.model_name = f"Helsinki...

[View in documentation](test_modeling_marian.py_docs.md)

### `share_encoder_decoder_embeddings`

Occurrences: 8

Context: ...ass in self.all_model_classes:             config.share_encoder_decoder_embeddings = True             config.tie_encoder_decoder = T...

[View in documentation](test_modeling_marian.py_docs.md)

### `shift_tokens_right`

Occurrences: 2

Context: ...MarianEncoder,         MarianForCausalLM,         shift_tokens_right,     )   def prepare_marian_inputs_dict(     conf...

[View in documentation](test_modeling_marian.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...ords = self.tokenizer.batch_decode(generated_ids, skip_special_tokens=True)         return generated_words   @require_s...

[View in documentation](test_modeling_marian.py_docs.md)

### `src_text`

Occurrences: 10

Context: ...test.TestCase):     src = "en"     tgt = "de"     src_text = [         "I am a small frog.",         "Now I ...

[View in documentation](test_modeling_marian.py_docs.md)

### `tempfile`

Occurrences: 5

Context: ...ng suite for the PyTorch Marian model."""  import tempfile import unittest from functools import cached_prop...

[View in documentation](test_modeling_marian.py_docs.md)

### `test_auto_config`

Occurrences: 1

Context: ..._assert_generated_batch_equal_expected()      def test_auto_config(self):         config = AutoConfig.from_pretraine...

[View in documentation](test_modeling_marian.py_docs.md)

### `test_batch_generation_en_ROMANCE_multi`

Occurrences: 1

Context: ...años más viejo que yo.",     ]      @slow     def test_batch_generation_en_ROMANCE_multi(self):         self._assert_generated_batch_equal...

[View in documentation](test_modeling_marian.py_docs.md)

### `test_batch_generation_en_de`

Occurrences: 1

Context: ...pected_w_pad, input_ids_w_pad)      @slow     def test_batch_generation_en_de(self):         self._assert_generated_batch_equal...

[View in documentation](test_modeling_marian.py_docs.md)

### `test_batch_generation_en_fr`

Occurrences: 1

Context: ...lemand que je connais.",     ]      @slow     def test_batch_generation_en_fr(self):         self._assert_generated_batch_equal...

[View in documentation](test_modeling_marian.py_docs.md)

### `test_batch_generation_eng_zho`

Occurrences: 1

Context: ...pected_text = ["我叫沃尔夫冈 我住在柏林"]      @slow     def test_batch_generation_eng_zho(self):         self._assert_generated_batch_equal...

[View in documentation](test_modeling_marian.py_docs.md)

### `test_batch_generation_fi_en`

Occurrences: 1

Context: ...a-fi-en-v2"         return cls      @slow     def test_batch_generation_fi_en(self):         self._assert_generated_batch_equal...

[View in documentation](test_modeling_marian.py_docs.md)

### `test_batch_generation_fr_en`

Occurrences: 1

Context: ...re sitting at a table.",     ]      @slow     def test_batch_generation_fr_en(self):         self._assert_generated_batch_equal...

[View in documentation](test_modeling_marian.py_docs.md)

### `test_batch_generation_mt_en`

Occurrences: 1

Context: ... the sad disease of leprosy."]      @slow     def test_batch_generation_mt_en(self):         self._assert_generated_batch_equal...

[View in documentation](test_modeling_marian.py_docs.md)

### `test_batch_generation_ru_fr`

Occurrences: 1

Context: ...uscrit de sa nouvelle pièce."]      @slow     def test_batch_generation_ru_fr(self):         self._assert_generated_batch_equal...

[View in documentation](test_modeling_marian.py_docs.md)

### `test_config`

Occurrences: 2

Context: ...gTester(self, config_class=MarianConfig)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_marian.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_marian.py_docs.md)

### `test_decoder_model_attn_mask_past`

Occurrences: 1

Context: ...k_decoder_model_past(*config_and_inputs)      def test_decoder_model_attn_mask_past(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_marian.py_docs.md)

### `test_decoder_model_past`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_decoder_model_past(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_marian.py_docs.md)

### `test_decoder_model_past_with_large_inputs`

Occurrences: 1

Context: ...assertEqual(info["missing_keys"], set())      def test_decoder_model_past_with_large_inputs(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_marian.py_docs.md)

### `test_encoder_decoder_model_standalone`

Occurrences: 1

Context: ...el_past_large_inputs(*config_and_inputs)      def test_encoder_decoder_model_standalone(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_marian.py_docs.md)

### `test_flex_attention_with_grads`

Occurrences: 1

Context: ...p(reason="Decoder cannot keep gradients")     def test_flex_attention_with_grads():         return ...

[View in documentation](test_modeling_marian.py_docs.md)

### `test_forward`

Occurrences: 1

Context: ...DE_More(MarianIntegrationTest):     @slow     def test_forward(self):         src, tgt = ["I am a small frog"], ...

[View in documentation](test_modeling_marian.py_docs.md)

### `test_generate_fp16`

Occurrences: 1

Context: ...nfig_and_inputs)      @require_torch_fp16     def test_generate_fp16(self):         config, input_dict = self.model_te...

[View in documentation](test_modeling_marian.py_docs.md)

### `test_missing_keys`

Occurrences: 1

Context: ...  else {}     )     is_encoder_decoder = True     test_missing_keys = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_marian.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_...

[View in documentation](test_modeling_marian.py_docs.md)

### `test_pad_not_split`

Occurrences: 1

Context: ...         self.assertEqual(expected, ids)      def test_pad_not_split(self):         input_ids_w_pad = self.tokenizer([...

[View in documentation](test_modeling_marian.py_docs.md)

### `test_pipeline`

Occurrences: 1

Context: ..._expected()      @slow     @require_torch     def test_pipeline(self):         pipeline = TranslationPipeline(sel...

[View in documentation](test_modeling_marian.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...ommon import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_marian.py_docs.md)

### `test_resize_decoder_token_embeddings`

Occurrences: 1

Context: ...model.get_decoder().embed_tokens.weight)      def test_resize_decoder_token_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_marian.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...p(reason="Decoder cannot keep gradients")     def test_retain_grad_hidden_states_attentions(self):         return      @unittest.skip(reason=...

[View in documentation](test_modeling_marian.py_docs.md)

### `test_save_load_strict`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_save_load_strict(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_marian.py_docs.md)

### `test_share_encoder_decoder_embeddings`

Occurrences: 1

Context: ..._stopping=False, num_return_sequences=3)      def test_share_encoder_decoder_embeddings(self):         config, input_dict = self.model_te...

[View in documentation](test_modeling_marian.py_docs.md)

### `test_tie_word_embeddings_decoder`

Occurrences: 1

Context: ...+ 1, config.d_model))      @unittest.skip     def test_tie_word_embeddings_decoder(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_marian.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_marian.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_marian.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass   def assert_tensors_close(a,...

[View in documentation](test_modeling_marian.py_docs.md)

### `test_unk_support`

Occurrences: 1

Context: ...self.tokenizer.batch_decode(max_indices)      def test_unk_support(self):         t = self.tokenizer         ids = t...

[View in documentation](test_modeling_marian.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_marian.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...arianConfig, is_torch_available from transformers.testing_utils import (     require_sentencepiece,     require_t...

[View in documentation](test_modeling_marian.py_docs.md)

### `text_target`

Occurrences: 1

Context: ...8, 0]          model_inputs = self.tokenizer(src, text_target=tgt, return_tensors="pt").to(torch_device)       ...

[View in documentation](test_modeling_marian.py_docs.md)

### `tie_encoder_decoder`

Occurrences: 2

Context: ...oder_decoder_embeddings = True             config.tie_encoder_decoder = True             model = model_class(config)   ...

[View in documentation](test_modeling_marian.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...config.tie_encoder_decoder = False         config.tie_word_embeddings = False         for model_class in self.all_model...

[View in documentation](test_modeling_marian.py_docs.md)

### `to_tuple`

Occurrences: 1

Context: ...=True)          output, past_key_values = outputs.to_tuple()          # create hypothetical multiple next to...

[View in documentation](test_modeling_marian.py_docs.md)

### `tok_lst`

Occurrences: 2

Context: ...     raise AssertionError(msg)   def _long_tensor(tok_lst):     return torch.tensor(tok_lst, dtype=torch.lo...

[View in documentation](test_modeling_marian.py_docs.md)

### `tokenizer`

Occurrences: 11

Context: ...         return cls      @cached_property     def tokenizer(self):         return AutoTokenizer.from_pretrain...

[View in documentation](test_modeling_marian.py_docs.md)

### `tokenizer_kwargs`

Occurrences: 4

Context: ...ef _assert_generated_batch_equal_expected(self, **tokenizer_kwargs):         generated_words = self.translate_src_te...

[View in documentation](test_modeling_marian.py_docs.md)

### `torch`

Occurrences: 18

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         AutoConfi...

[View in documentation](test_modeling_marian.py_docs.md)

### `torch_device`

Occurrences: 18

Context: ...uire_torch,     require_torch_fp16,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_marian.py_docs.md)

### `transformers`

Occurrences: 7

Context: ...ttest from functools import cached_property  from transformers import MarianConfig, is_torch_available from tran...

[View in documentation](test_modeling_marian.py_docs.md)

### `transformers.models.marian.modeling_marian`

Occurrences: 1

Context: ...odel,         TranslationPipeline,     )     from transformers.models.marian.modeling_marian import (         MarianDecoder,         MarianEnc...

[View in documentation](test_modeling_marian.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...mers import MarianConfig, is_torch_available from transformers.testing_utils import (     require_sentencepiece,     require_t...

[View in documentation](test_modeling_marian.py_docs.md)

### `translate_src_text`

Occurrences: 2

Context: ...tokenizer_kwargs):         generated_words = self.translate_src_text(**tokenizer_kwargs)         self.assertListEqual(...

[View in documentation](test_modeling_marian.py_docs.md)

### `translation_text`

Occurrences: 1

Context: ...         self.assertEqual(self.expected_text, [x["translation_text"] for x in output])   @require_sentencepiece @req...

[View in documentation](test_modeling_marian.py_docs.md)

### `unittest`

Occurrences: 10

Context: ... PyTorch Marian model."""  import tempfile import unittest from functools import cached_property  from trans...

[View in documentation](test_modeling_marian.py_docs.md)

### `unk_token_id`

Occurrences: 2

Context: ...vice).input_ids[0].tolist()         expected = [t.unk_token_id, t.unk_token_id, t.eos_token_id]         self.ass...

[View in documentation](test_modeling_marian.py_docs.md)

### `use_attention_mask`

Occurrences: 4

Context: ...s_training=True,         is_decoder=True,         use_attention_mask=True,         use_cache=False,         use_labels...

[View in documentation](test_modeling_marian.py_docs.md)

### `use_cache`

Occurrences: 12

Context: ...= model(input_ids, attention_mask=attention_mask, use_cache=True)          output, past_key_values = outputs....

[View in documentation](test_modeling_marian.py_docs.md)

### `use_labels`

Occurrences: 7

Context: ...  seq_length=7,         is_training=True,         use_labels=False,         vocab_size=99,         hidden_size...

[View in documentation](test_modeling_marian.py_docs.md)

### `vocab_size`

Occurrences: 24

Context: ..._training=True,         use_labels=False,         vocab_size=99,         hidden_size=16,         num_hidden_la...

[View in documentation](test_modeling_marian.py_docs.md)

