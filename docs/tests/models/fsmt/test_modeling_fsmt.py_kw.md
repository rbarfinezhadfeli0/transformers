# Keywords: test_modeling_fsmt.py

**File**: `tests/models/fsmt/test_modeling_fsmt.py`
**Keywords extracted**: 187

---

## Keyword Index

### `AssertionError`

Occurrences: 1

Context: ...             prefix = f"{prefix}: "         raise AssertionError(f"{prefix}{a} != {b}")   def _long_tensor(tok_lst...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `FSMTConfig`

Occurrences: 4

Context: ...ed import parameterized  from transformers import FSMTConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `FSMTForConditionalGeneration`

Occurrences: 12

Context: ...rom torch import nn      from transformers import FSMTForConditionalGeneration, FSMTModel, FSMTTokenizer     from transformers.m...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `FSMTHeadTests`

Occurrences: 1

Context: ...untied(self):         pass   @require_torch class FSMTHeadTests(unittest.TestCase):     src_vocab_size = 99     t...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `FSMTModelIntegrationTests`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class FSMTModelIntegrationTests(unittest.TestCase):     tokenizers_cache = {}    ...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `FSMTModelTest`

Occurrences: 1

Context: ...sk": attention_mask,     }   @require_torch class FSMTModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `FSMTModelTester`

Occurrences: 2

Context: ...mers.pipelines import TranslationPipeline   class FSMTModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...in, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `SinusoidalPositionalEmbedding`

Occurrences: 7

Context: ...ormers.models.fsmt.modeling_fsmt import (         SinusoidalPositionalEmbedding,         _prepare_fsmt_decoder_inputs,         in...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ... = model_class(config)              with tempfile.TemporaryDirectory() as tmpdirname:                 model.save_pretr...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `TestCase`

Occurrences: 4

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (FSMTModel, FSMTForCond...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `TestSinusoidalPositionalEmbeddings`

Occurrences: 1

Context: ...n_text"] for x in output])   @require_torch class TestSinusoidalPositionalEmbeddings(unittest.TestCase):     padding_idx = 1     toler...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `TranslationPipeline`

Occurrences: 2

Context: ...ght,     )     from transformers.pipelines import TranslationPipeline   class FSMTModelTester:     def __init__(       ...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...nslationPipeline   class FSMTModelTester:     def __init__(         self,         parent,         src_vocab_...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `_assert_tensors_equal`

Occurrences: 3

Context: ...der_input_ids, **inputs_dict         )[0]         _assert_tensors_equal(decoder_features_with_passed_mask, decoder_featur...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `_check_var`

Occurrences: 4

Context: ...= model.shared.weight).all().item())          def _check_var(module):             """Check that we initialized...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `_get_config`

Occurrences: 3

Context: ...vocab_size = 99     langs = ["ru", "en"]      def _get_config(self):         return FSMTConfig(             src...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `_get_config_and_data`

Occurrences: 4

Context: ...1,             bos_token_id=0,         )      def _get_config_and_data(self):         input_ids = torch.tensor(         ...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `_long_tensor`

Occurrences: 4

Context: ...= self._get_config_and_data()         input_ids = _long_tensor([4, 4, 2])         decoder_input_ids = _long_tens...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `all_model_classes`

Occurrences: 3

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (FSMTModel, FSMTForConditionalGeneration) if is...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...         ).to(torch_device)         torch.testing.assert_close(output[0, :3, :3], expected_slice, rtol=TOLERANCE...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...    dropout=self.hidden_dropout_prob,             attention_dropout=self.attention_probs_dropout_prob,             ma...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `attention_mask`

Occurrences: 11

Context: ...uts_dict["decoder_attention_mask"] = inputs_dict["attention_mask"]         inputs_dict["use_cache"] = False       ...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...="relu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=20,         ...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `base_model`

Occurrences: 2

Context: ...gs().weight.data_ptr(),                     model.base_model.decoder.output_projection.weight.data_ptr(),     ...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `batch_size`

Occurrences: 8

Context: ...ocab_size=99,         langs=["ru", "en"],         batch_size=13,         seq_length=7,         is_training=Fal...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `bos_token_id`

Occurrences: 6

Context: ...=0.1,         max_position_embeddings=20,         bos_token_id=0,         pad_token_id=1,         eos_token_id=2...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `cached_property`

Occurrences: 3

Context: ...rt tempfile import unittest from functools import cached_property  import timeout_decorator  # noqa from parameteri...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `causal_mask`

Occurrences: 3

Context: ..._id         decoder_input_ids, decoder_attn_mask, causal_mask = _prepare_fsmt_decoder_inputs(             confi...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `causal_mask_dtype`

Occurrences: 4

Context: ...tensor([[26388, 2, config.pad_token_id]])         causal_mask_dtype = torch.float32         ignore = torch.finfo(caus...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...T         self.config_tester = ConfigTester(self, config_class=FSMTConfig, **config)      def test_config(self):...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...size"] = 99  # no such thing in FSMT         self.config_tester = ConfigTester(self, config_class=FSMTConfig, **c...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `d_model`

Occurrences: 2

Context: ...b_size,             langs=self.langs,             d_model=self.hidden_size,             encoder_layers=self...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `data_ptr`

Occurrences: 6

Context: ...             model.get_output_embeddings().weight.data_ptr(),                     model.get_input_embeddings...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `decoder_attention_heads`

Occurrences: 2

Context: ...ntion_heads=self.num_attention_heads,             decoder_attention_heads=self.num_attention_heads,             encoder_ffn...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `decoder_attention_mask`

Occurrences: 3

Context: ...] = inputs_dict["input_ids"]         inputs_dict["decoder_attention_mask"] = inputs_dict["attention_mask"]         inputs_...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `decoder_attn_mask`

Occurrences: 6

Context: ... = config.pad_token_id         decoder_input_ids, decoder_attn_mask, causal_mask = _prepare_fsmt_decoder_inputs(     ...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `decoder_features`

Occurrences: 4

Context: ...ask = torch.zeros_like(decoder_attn_mask)         decoder_features = model(decoder_attention_mask=useless_mask, **in...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `decoder_features_with_created_mask`

Occurrences: 4

Context: ...SMTModel(config).to(torch_device).eval()          decoder_features_with_created_mask = model(**inputs_dict)[0]         decoder_feature...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `decoder_features_with_long_encoder_mask`

Occurrences: 2

Context: ... # Test different encoder attention masks         decoder_features_with_long_encoder_mask = model(             inputs_dict["input_ids"], at...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `decoder_features_with_passed_mask`

Occurrences: 2

Context: ...th_created_mask = model(**inputs_dict)[0]         decoder_features_with_passed_mask = model(             decoder_attention_mask=inver...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 2

Context: ...coder_ffn_dim=self.intermediate_size,             decoder_ffn_dim=self.intermediate_size,             dropout=self....

[View in documentation](test_modeling_fsmt.py_docs.md)

### `decoder_input_ids`

Occurrences: 8

Context: ....prepare_config_and_inputs()         inputs_dict["decoder_input_ids"] = inputs_dict["input_ids"]         inputs_dict[...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `decoder_layers`

Occurrences: 2

Context: ...ncoder_layers=self.num_hidden_layers,             decoder_layers=self.num_hidden_layers,             encoder_atten...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `default_mname`

Occurrences: 4

Context: ...  tokenizers_cache = {}     models_cache = {}     default_mname = "facebook/wmt19-en-ru"      @cached_property   ...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `default_model`

Occurrences: 1

Context: ...self.default_mname)      @cached_property     def default_model(self):         return self.get_model(self.default...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `default_tokenizer`

Occurrences: 2

Context: ...cebook/wmt19-en-ru"      @cached_property     def default_tokenizer(self):         return self.get_tokenizer(self.def...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `desired_weights`

Occurrences: 7

Context: ...adding_idx)         emb = emb1(input_ids)         desired_weights = torch.tensor(             [                 [9....

[View in documentation](test_modeling_fsmt.py_docs.md)

### `do_sample`

Occurrences: 2

Context: ...erate(             input_ids.clone(),             do_sample=True,             num_return_sequences=1,        ...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `dummy_inputs`

Occurrences: 1

Context: ...ig).eval().to(torch_device)         model(**model.dummy_inputs)      def test_prepare_fsmt_decoder_inputs(self):...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `early_stopping`

Occurrences: 1

Context: ...      model.generate(num_beams=4, do_sample=True, early_stopping=False, num_return_sequences=3)      def test_dumm...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `embed_positions`

Occurrences: 1

Context: ... # self.assertAlmostEqual(torch.std(model.encoder.embed_positions.weights).item(), config.init_std, 2)      def tes...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...est init         # self.assertTrue((model.encoder.embed_tokens.weight == model.shared.weight).all().item())     ...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `embedding_dim`

Occurrences: 5

Context: ... = SinusoidalPositionalEmbedding(num_positions=6, embedding_dim=6, padding_idx=self.padding_idx).to(             ...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `encoder_attention_heads`

Occurrences: 2

Context: ...ecoder_layers=self.num_hidden_layers,             encoder_attention_heads=self.num_attention_heads,             decoder_att...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 2

Context: ...ntion_heads=self.num_attention_heads,             encoder_ffn_dim=self.intermediate_size,             decoder_ffn_d...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `encoder_layers`

Occurrences: 2

Context: ...            d_model=self.hidden_size,             encoder_layers=self.num_hidden_layers,             decoder_layer...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `eos_token_id`

Occurrences: 6

Context: ...  bos_token_id=0,         pad_token_id=1,         eos_token_id=2,     ):         self.parent = parent         se...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `expected_causal_mask`

Occurrences: 2

Context: ...al_mask_dtype=causal_mask_dtype         )         expected_causal_mask = torch.tensor(             [[0, ignore, ignore],...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...         output = model(**inputs_dict)[0]         expected_shape = torch.Size((1, 10, model.config.tgt_vocab_size)...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...ust if switched to a different checkpoint         expected_slice = torch.tensor(             [[-1.5753, -1.5753, 2...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `fairseq`

Occurrences: 3

Context: ...r.layers[0].fc1)         # XXX: different std for fairseq version of SinusoidalPositionalEmbedding         ...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...rname)                 model2, info = model_class.from_pretrained(tmpdirname, output_loading_info=True)            ...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `functools`

Occurrences: 1

Context: ...he License.  import tempfile import unittest from functools import cached_property  import timeout_decorator ...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ds[:, -1] = 2  # Eos Token          config = self.get_config()         inputs_dict = prepare_fsmt_inputs_dict(...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `get_input_embeddings`

Occurrences: 3

Context: ...s(config)             self.assertIsInstance(model.get_input_embeddings(), (nn.Embedding))             model.set_input_em...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `get_model`

Occurrences: 3

Context: ...     def default_model(self):         return self.get_model(self.default_mname)      def get_tokenizer(self, ...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `get_output_embeddings`

Occurrences: 3

Context: ...dings(nn.Embedding(10, 10))             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `get_tokenizer`

Occurrences: 3

Context: ... def default_tokenizer(self):         return self.get_tokenizer(self.default_mname)      @cached_property     def...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...ion_heads=4,         intermediate_size=4,         hidden_act="relu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...ediate_size=4,         hidden_act="relu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...training=False,         use_labels=False,         hidden_size=16,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `init_std`

Occurrences: 3

Context: ...e initialized various parameters from N(0, config.init_std)."""             self.assertAlmostEqual(torch.std...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `input_ids`

Occurrences: 38

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `inputs_dict`

Occurrences: 23

Context: ...Token          config = self.get_config()         inputs_dict = prepare_fsmt_inputs_dict(config, input_ids)    ...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...         pass      @unittest.skip(reason="Passing inputs_embeds not implemented for FSMT.")     def test_inputs_e...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=4,         hidden_act="relu",         hidden_drop...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `invert_mask`

Occurrences: 2

Context: ...ng,         _prepare_fsmt_decoder_inputs,         invert_mask,         shift_tokens_right,     )     from trans...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...if is_torch_available()         else {}     )     is_encoder_decoder = True      test_missing_keys = False      def se...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...rameterized  from transformers import FSMTConfig, is_torch_available from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=False,         use_labels=False,         hidden_s...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...     _check_var(model.encoder.layers[0].self_attn.k_proj)         _check_var(model.encoder.layers[0].fc1) ...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `lm_model`

Occurrences: 3

Context: ...vice)         config = self._get_config()         lm_model = FSMTForConditionalGeneration(config).to(torch_d...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `make_weight`

Occurrences: 4

Context: ...(             torch_device         )         emb1.make_weight(*emb1.weight.shape, emb1.padding_idx)         emb...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `manual_seed`

Occurrences: 1

Context: ...   self.eos_token_id = eos_token_id         torch.manual_seed(0)          # hack needed for modeling_common tes...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `marian`

Occurrences: 1

Context: ...g_idx)      @unittest.skip(reason="different from marian (needs more research)")     def test_positional_e...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `max_length`

Occurrences: 4

Context: ...to(torch_device)         lm_model.eval()          max_length = 5         new_input_ids = lm_model.generate(   ...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `max_position_embeddings`

Occurrences: 6

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=20,         bos_token_id=0,         pad_token_id=...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `missing_keys`

Occurrences: 1

Context: ...ing_info=True)             self.assertEqual(info["missing_keys"], set())      def test_ensure_weights_are_shared...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `model_class`

Occurrences: 5

Context: ...l_tester.prepare_config_and_inputs()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `model_tester`

Occurrences: 8

Context: ...g_keys = False      def setUp(self):         self.model_tester = FSMTModelTester(self)         self.langs = ["en...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `modeling_common`

Occurrences: 1

Context: ...  torch.manual_seed(0)          # hack needed for modeling_common tests - despite not really having this attribute ...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `modeling_fsmt`

Occurrences: 1

Context: ..., FSMTTokenizer     from transformers.models.fsmt.modeling_fsmt import (         SinusoidalPositionalEmbedding,  ...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `models_cache`

Occurrences: 5

Context: ...unittest.TestCase):     tokenizers_cache = {}     models_cache = {}     default_mname = "facebook/wmt19-en-ru"  ...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `n_pad_after`

Occurrences: 2

Context: ...ad_before = input_ids.eq(1).float().sum()         n_pad_after = shifted.eq(1).float().sum()         self.assert...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `n_pad_before`

Occurrences: 2

Context: ...hifted = shift_tokens_right(input_ids, 1)         n_pad_before = input_ids.eq(1).float().sum()         n_pad_aft...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `new_input_ids`

Occurrences: 2

Context: ...  lm_model.eval()          max_length = 5         new_input_ids = lm_model.generate(             input_ids.clone(...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `no_cache_pad_zero`

Occurrences: 2

Context: ...torch.long, device=torch_device         )         no_cache_pad_zero = emb1(input_ids)[0]         # XXX: only the 1st ...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ..._dict(model.config, input_ids)         with torch.no_grad():             output = model(**inputs_dict)[0]  ...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `no_repeat_ngram_size`

Occurrences: 1

Context: ...sequences=1,             num_beams=2,             no_repeat_ngram_size=3,             max_length=max_length,         )  ...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=16,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=4,         hidden_ac...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `num_beams`

Occurrences: 2

Context: ...,             num_return_sequences=1,             num_beams=2,             no_repeat_ngram_size=3,           ...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `num_embeddings`

Occurrences: 1

Context: ...st.weight.shape, test.padding_idx)          # odd num_embeddings is allowed         test = SinusoidalPositionalEmb...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...use_labels=False,         hidden_size=16,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `num_positions`

Occurrences: 4

Context: ...ice)         emb1 = SinusoidalPositionalEmbedding(num_positions=6, embedding_dim=6, padding_idx=self.padding_idx)...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `num_return_sequences`

Occurrences: 2

Context: ....clone(),             do_sample=True,             num_return_sequences=1,             num_beams=2,             no_repeat...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `output_loading_info`

Occurrences: 1

Context: ...2, info = model_class.from_pretrained(tmpdirname, output_loading_info=True)             self.assertEqual(info["missing_...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `output_projection`

Occurrences: 2

Context: ...r(),                     model.base_model.decoder.output_projection.weight.data_ptr(),                 }             ...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `pad_token_id`

Occurrences: 9

Context: ...on_embeddings=20,         bos_token_id=0,         pad_token_id=1,         eos_token_id=2,     ):         self.pa...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `padding_idx`

Occurrences: 16

Context: ...oidalPositionalEmbeddings(unittest.TestCase):     padding_idx = 1     tolerance = 1e-4      def test_basic(self...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `parameterized`

Occurrences: 4

Context: ...d_property  import timeout_decorator  # noqa from parameterized import parameterized  from transformers import FS...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...alGeneration) if is_torch_available() else ()     pipeline_model_mapping = (         {             "feature-extraction": F...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 7

Context: ...   self.vocab_size = self.src_vocab_size      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...ad_token_id=self.pad_token_id,         )      def prepare_config_and_inputs_for_common(self):         config, inputs_dict = self.prepare...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `prepare_fsmt_inputs_dict`

Occurrences: 3

Context: ... config = self.get_config()         inputs_dict = prepare_fsmt_inputs_dict(config, input_ids)         return config, inputs_...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ...able from transformers.testing_utils import (     require_sentencepiece,     require_tokenizers,     require_torch,     r...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...ing_utils import (     require_sentencepiece,     require_tokenizers,     require_torch,     require_torch_fp16,     s...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `require_torch`

Occurrences: 5

Context: ...equire_sentencepiece,     require_tokenizers,     require_torch,     require_torch_fp16,     slow,     torch_devi...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...for me"         input_ids = tokenizer([src_text], return_tensors="pt")["input_ids"]         input_ids = _long_tens...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      # XXX: override test_model_get_set_embeddi...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...yDirectory() as tmpdirname:                 model.save_pretrained(tmpdirname)                 model2, info = model_...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `self_attn`

Occurrences: 1

Context: ...okens)         _check_var(model.encoder.layers[0].self_attn.k_proj)         _check_var(model.encoder.layers[0...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ...angs=["ru", "en"],         batch_size=13,         seq_length=7,         is_training=False,         use_labels=...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...er = True      test_missing_keys = False      def setUp(self):         self.model_tester = FSMTModelTeste...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...t_embeddings(), (nn.Embedding))             model.set_input_embeddings(nn.Embedding(10, 10))             x = model.get_o...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `shift_tokens_right`

Occurrences: 2

Context: ...fsmt_decoder_inputs,         invert_mask,         shift_tokens_right,     )     from transformers.pipelines import Tra...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...s)         decoded = tokenizer.decode(outputs[0], skip_special_tokens=True)         assert decoded == tgt_text, f"\n\ng...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `src_text`

Occurrences: 8

Context: ...ned(self.default_mname).to(torch_device)          src_text = "My friend computer will translate this for me"...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `src_vocab_size`

Occurrences: 12

Context: ...f __init__(         self,         parent,         src_vocab_size=99,         tgt_vocab_size=99,         langs=["ru...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ...ions and # limitations under the License.  import tempfile import unittest from functools import cached_prop...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `test_advanced_inputs`

Occurrences: 1

Context: ...ons.weights).item(), config.init_std, 2)      def test_advanced_inputs(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `test_basic`

Occurrences: 1

Context: ...    padding_idx = 1     tolerance = 1e-4      def test_basic(self):         input_ids = torch.tensor([[4, 10]]...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...self, config_class=FSMTConfig, **config)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `test_dummy_inputs`

Occurrences: 1

Context: ..._stopping=False, num_return_sequences=3)      def test_dummy_inputs(self):         config, *_ = self._get_config_and_...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `test_ensure_weights_are_shared`

Occurrences: 1

Context: ...assertEqual(info["missing_keys"], set())      def test_ensure_weights_are_shared(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `test_generate_beam_search`

Occurrences: 1

Context: ...    return config, input_ids, batch_size      def test_generate_beam_search(self):         input_ids = torch.tensor([[71, 82,...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `test_generate_fp16`

Occurrences: 1

Context: ...:, 0], 2).all())      @require_torch_fp16     def test_generate_fp16(self):         config, input_ids, batch_size = se...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `test_inference_no_head`

Occurrences: 1

Context: ...eturn self.models_cache[mname]      @slow     def test_inference_no_head(self):         tokenizer = self.default_tokenizer...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `test_initialization_more`

Occurrences: 1

Context: ...nstance(x, nn.modules.sparse.Embedding))      def test_initialization_more(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...inputs_embeds not implemented for FSMT.")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="I...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `test_inputs_embeds_matches_input_ids`

Occurrences: 1

Context: ...reason="Input ids is required for FSMT.")     def test_inputs_embeds_matches_input_ids(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `test_missing_keys`

Occurrences: 1

Context: ... else {}     )     is_encoder_decoder = True      test_missing_keys = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 2

Context: ...ig_tester.run_common_tests()      # XXX: override test_model_get_set_embeddings / different Embedding type     def test_model_get...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `test_odd_embed_dim`

Occurrences: 1

Context: ...d_weights}\ngot:\n{emb[0]}\n",         )      def test_odd_embed_dim(self):         # odd embedding_dim  is allowed   ...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...ommon import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `test_positional_emb_weights_against_marian`

Occurrences: 1

Context: ...erent from marian (needs more research)")     def test_positional_emb_weights_against_marian(self):         desired_weights = torch.tensor(   ...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `test_prepare_fsmt_decoder_inputs`

Occurrences: 1

Context: ...ice)         model(**model.dummy_inputs)      def test_prepare_fsmt_decoder_inputs(self):         config, *_ = self._get_config_and_...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `test_resize_embeddings_untied`

Occurrences: 1

Context: ...eddings cannot be resized at the moment")     def test_resize_embeddings_untied(self):         pass   @require_torch class FSMTHe...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `test_resize_tokens_embeddings`

Occurrences: 1

Context: ...implemented for FSMT due to dual vocab.")     def test_resize_tokens_embeddings(self):         pass      @unittest.skip(reason="P...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `test_save_load_missing_keys`

Occurrences: 1

Context: ...ask, decoder_features_with_created_mask)      def test_save_load_missing_keys(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `test_shift_tokens_right`

Occurrences: 1

Context: ...shape, (input_ids.shape[0], max_length))      def test_shift_tokens_right(self):         input_ids = torch.tensor([[71, 82,...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `test_translation_direct`

Occurrences: 1

Context: ...   @parameterized.expand(pairs)     @slow     def test_translation_direct(self, pair):         tokenizer, model, src_text, ...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `test_translation_pipeline`

Occurrences: 1

Context: ...   @parameterized.expand(pairs)     @slow     def test_translation_pipeline(self, pair):         tokenizer, model, src_text, ...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ... FSMTConfig, is_torch_available from transformers.testing_utils import (     require_sentencepiece,     require_t...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `tgt_text`

Occurrences: 8

Context: ...t19-{pair}"          src_text = text[src]         tgt_text = text[tgt]         # To make `test_translation_p...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `tgt_vocab_size`

Occurrences: 11

Context: ...       parent,         src_vocab_size=99,         tgt_vocab_size=99,         langs=["ru", "en"],         batch_siz...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `thread_ts`

Occurrences: 1

Context: ....slack.com/archives/C01NE71C4F7/p1749565278015529?thread_ts=1749031628.757929&cid=C01NE71C4F7             # B...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `tie_word_embeddings`

Occurrences: 2

Context: ...ester.prepare_config_and_inputs()          config.tie_word_embeddings = True         model = FSMTForConditionalGenerati...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `timeout_decorator`

Occurrences: 1

Context: ...est from functools import cached_property  import timeout_decorator  # noqa from parameterized import parameterized  ...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `tok_lst`

Occurrences: 2

Context: ...onError(f"{prefix}{a} != {b}")   def _long_tensor(tok_lst):     return torch.tensor(tok_lst, dtype=torch.lo...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `tokenizers_cache`

Occurrences: 4

Context: ...FSMTModelIntegrationTests(unittest.TestCase):     tokenizers_cache = {}     models_cache = {}     default_mname = "f...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `torch`

Occurrences: 37

Context: ...TesterMixin   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `torch_device`

Occurrences: 25

Context: ...uire_torch,     require_torch_fp16,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...oqa from parameterized import parameterized  from transformers import FSMTConfig, is_torch_available from transf...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `transformers.models.fsmt.modeling_fsmt`

Occurrences: 1

Context: ...onalGeneration, FSMTModel, FSMTTokenizer     from transformers.models.fsmt.modeling_fsmt import (         SinusoidalPositionalEmbedding,  ...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `transformers.pipelines`

Occurrences: 1

Context: ..._mask,         shift_tokens_right,     )     from transformers.pipelines import TranslationPipeline   class FSMTModelTeste...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ormers import FSMTConfig, is_torch_available from transformers.testing_utils import (     require_sentencepiece,     require_t...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `translation_setup`

Occurrences: 3

Context: ...d_slice, rtol=TOLERANCE, atol=TOLERANCE)      def translation_setup(self, pair):         text = {             "en": "...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `translation_text`

Occurrences: 1

Context: ...c_text])         self.assertEqual([tgt_text], [x["translation_text"] for x in output])   @require_torch class TestSi...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `unittest`

Occurrences: 10

Context: ...ations under the License.  import tempfile import unittest from functools import cached_property  import tim...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `use_cache`

Occurrences: 2

Context: ...nputs_dict["attention_mask"]         inputs_dict["use_cache"] = False         return config, inputs_dict   de...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `use_labels`

Occurrences: 3

Context: ... seq_length=7,         is_training=False,         use_labels=False,         hidden_size=16,         num_hidden...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `use_safetensors`

Occurrences: 1

Context: ...MTForConditionalGeneration.from_pretrained(mname, use_safetensors=False)             with tempfile.TemporaryDirecto...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `useless_mask`

Occurrences: 2

Context: ...mask, decoder_features_with_created_mask)         useless_mask = torch.zeros_like(decoder_attn_mask)         dec...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ... having this attribute in this model         self.vocab_size = self.src_vocab_size      def prepare_config_and...

[View in documentation](test_modeling_fsmt.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...s_with_created_mask)         useless_mask = torch.zeros_like(decoder_attn_mask)         decoder_features = mod...

[View in documentation](test_modeling_fsmt.py_docs.md)

