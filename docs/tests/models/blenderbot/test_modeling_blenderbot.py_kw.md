# Keywords: test_modeling_blenderbot.py

**File**: `tests/models/blenderbot/test_modeling_blenderbot.py`
**Keywords extracted**: 161

---

## Keyword Index

### `AssertionError`

Occurrences: 1

Context: ...          msg = prefix + ": " + msg         raise AssertionError(msg)   @unittest.skipUnless(torch_device != "cpu"...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `Blenderbot3BIntegrationTests`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class Blenderbot3BIntegrationTests(unittest.TestCase):     ckpt = "facebook/blenderb...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `BlenderbotConfig`

Occurrences: 5

Context: ... import cached_property  from transformers import BlenderbotConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `BlenderbotDecoder`

Occurrences: 5

Context: ...s.blenderbot.modeling_blenderbot import (         BlenderbotDecoder,         BlenderbotEncoder,         BlenderbotFor...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `BlenderbotEncoder`

Occurrences: 2

Context: ...erbot import (         BlenderbotDecoder,         BlenderbotEncoder,         BlenderbotForCausalLM,     )   def prepa...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `BlenderbotForConditionalGeneration`

Occurrences: 7

Context: ...):     import torch      from transformers import BlenderbotForConditionalGeneration, BlenderbotModel, BlenderbotTokenizer     from tr...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `BlenderbotModel`

Occurrences: 5

Context: ...ormers import BlenderbotForConditionalGeneration, BlenderbotModel, BlenderbotTokenizer     from transformers.models...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `BlenderbotModelTest`

Occurrences: 1

Context: ...abs().max().item() < 1e-3)   @require_torch class BlenderbotModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `BlenderbotModelTester`

Occurrences: 2

Context: ...er_attention_mask": attention_mask,     }   class BlenderbotModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `BlenderbotStandaloneDecoderModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class BlenderbotStandaloneDecoderModelTest(ModelTesterMixin, GenerationTesterMixin, unittest...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `BlenderbotStandaloneDecoderModelTester`

Occurrences: 2

Context: ...f us." == reply.strip()         del model   class BlenderbotStandaloneDecoderModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `BlenderbotTokenizer`

Occurrences: 2

Context: ...nderbotForConditionalGeneration, BlenderbotModel, BlenderbotTokenizer     from transformers.models.blenderbot.modeling_...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `ConfigTester`

Occurrences: 3

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 3

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021, The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `ModelTesterMixin`

Occurrences: 3

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...in, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Blenderbot model."""  import tempfile import unit...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `TemporaryDirectory`

Occurrences: 3

Context: ... outputs.last_hidden_state          with tempfile.TemporaryDirectory() as tmpdirname:             encoder = model.get_...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (BlenderbotModel, Blend...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ask,     }   class BlenderbotModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `all_model_classes`

Occurrences: 3

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (BlenderbotModel, BlenderbotForConditionalGener...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `assert_tensors_close`

Occurrences: 1

Context: ...rly_stopping=False, num_return_sequences=3)   def assert_tensors_close(a, b, atol=1e-12, prefix=""):     """If tensors h...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...    dropout=self.hidden_dropout_prob,             attention_dropout=self.attention_probs_dropout_prob,             ma...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `attention_mask`

Occurrences: 31

Context: ...config,     input_ids,     decoder_input_ids,     attention_mask=None,     decoder_attention_mask=None, ):     if ...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=50,         ...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `attn_mask`

Occurrences: 9

Context: ...).eval()          # create attention mask         attn_mask = torch.ones(input_ids.shape, dtype=torch.long, d...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `backend_empty_cache`

Occurrences: 2

Context: ...able from transformers.testing_utils import (     backend_empty_cache,     require_sentencepiece,     require_tokenizer...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `base_model_out_len`

Occurrences: 1

Context: ...oder_key_length = decoder_seq_length         self.base_model_out_len = 2         self.decoder_attention_idx = 1      d...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ... Gaelic.'          generated_txt = self.tokenizer.batch_decode(generated_utterances, **TOK_DECODE_KW)         as...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `batch_size`

Occurrences: 16

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `bos_token_id`

Occurrences: 10

Context: ...  eos_token_id=2,         pad_token_id=1,         bos_token_id=0,     ):         self.parent = parent         se...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ...rt tempfile import unittest from functools import cached_property  from transformers import BlenderbotConfig, is_to...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `check_encoder_decoder_model_standalone`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def check_encoder_decoder_model_standalone(self, config, inputs_dict):         model = Blend...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...   TOK_DECODE_KW = {"skip_special_tokens": True, "clean_up_tokenization_spaces": True}          backend_empty_cache(torch_device...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `config_and_inputs`

Occurrences: 10

Context: ...coder_model_past_with_large_inputs(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...)         self.config_tester = ConfigTester(self, config_class=BlenderbotConfig)      def test_config(self):    ...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `config_tester`

Occurrences: 4

Context: ...tester = BlenderbotModelTester(self)         self.config_tester = ConfigTester(self, config_class=BlenderbotConfi...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `create_and_check_decoder_model_attention_mask_past`

Occurrences: 2

Context: ...e, output_from_no_past_slice, atol=1e-3)      def create_and_check_decoder_model_attention_mask_past(         self,         config,         input_ids,...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `create_and_check_decoder_model_past`

Occurrences: 2

Context: ...n_mask,             lm_labels,         )      def create_and_check_decoder_model_past(         self,         config,         input_ids,...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `create_and_check_decoder_model_past_large_inputs`

Occurrences: 2

Context: ...uts()         return config, inputs_dict      def create_and_check_decoder_model_past_large_inputs(self, config, inputs_dict):         model = Blend...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `d_model`

Occurrences: 7

Context: ...          vocab_size=self.vocab_size,             d_model=self.hidden_size,             encoder_layers=self...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `decoder_attention_heads`

Occurrences: 7

Context: ...ntion_heads=self.num_attention_heads,             decoder_attention_heads=self.num_attention_heads,             encoder_ffn...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `decoder_attention_idx`

Occurrences: 1

Context: ...         self.base_model_out_len = 2         self.decoder_attention_idx = 1      def prepare_config_and_inputs(self):    ...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `decoder_attention_mask`

Occurrences: 5

Context: ...  decoder_input_ids,     attention_mask=None,     decoder_attention_mask=None, ):     if attention_mask is None:         a...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 6

Context: ...coder_ffn_dim=self.intermediate_size,             decoder_ffn_dim=self.intermediate_size,             dropout=self....

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `decoder_input_ids`

Occurrences: 7

Context: ...erbot_inputs_dict(     config,     input_ids,     decoder_input_ids,     attention_mask=None,     decoder_attention_m...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `decoder_key_length`

Occurrences: 1

Context: ...r_decoder          self.scope = None         self.decoder_key_length = decoder_seq_length         self.base_model_out_...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `decoder_layers`

Occurrences: 7

Context: ...ncoder_layers=self.num_hidden_layers,             decoder_layers=self.num_hidden_layers,             encoder_atten...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `decoder_seq_length`

Occurrences: 8

Context: ...       batch_size=13,         d_model=16,         decoder_seq_length=7,         is_training=True,         is_decoder=T...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `decoder_start_token_id`

Occurrences: 5

Context: ...use_cache=False,         use_labels=True,         decoder_start_token_id=2,         decoder_ffn_dim=32,         decoder_la...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...tention_mask)         model.generate(num_beams=4, do_sample=True, early_stopping=False, num_return_sequences=...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `early_stopping`

Occurrences: 2

Context: ...      model.generate(num_beams=4, do_sample=True, early_stopping=False, num_return_sequences=3)   def assert_tenso...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `encoder_attention_heads`

Occurrences: 6

Context: ...ecoder_layers=self.num_hidden_layers,             encoder_attention_heads=self.num_attention_heads,             decoder_att...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `encoder_attention_mask`

Occurrences: 1

Context: ...den_states=encoder_last_hidden_state,             encoder_attention_mask=inputs_dict["attention_mask"],         )[0]      ...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 1

Context: ...ntion_heads=self.num_attention_heads,             encoder_ffn_dim=self.intermediate_size,             decoder_ffn_d...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `encoder_hidden_states`

Occurrences: 1

Context: ...nputs_dict["decoder_attention_mask"],             encoder_hidden_states=encoder_last_hidden_state,             encoder_at...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 4

Context: ...)         outputs = model(**inputs_dict)          encoder_last_hidden_state = outputs.encoder_last_hidden_state         last_...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `encoder_layers`

Occurrences: 1

Context: ...            d_model=self.hidden_size,             encoder_layers=self.num_hidden_layers,             decoder_layer...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `eos_token_id`

Occurrences: 11

Context: ...=0.1,         max_position_embeddings=50,         eos_token_id=2,         pad_token_id=1,         bos_token_id=0...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...pdirname)             encoder = BlenderbotEncoder.from_pretrained(tmpdirname).to(torch_device)          encoder_las...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `functools`

Occurrences: 1

Context: ...t model."""  import tempfile import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ...], return_tensors="pt").to(torch_device)          generated_ids = model.generate(**model_inputs, **FASTER_GEN_KWA...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `generated_txt`

Occurrences: 2

Context: ...a great name. It means "sun" in Gaelic.'          generated_txt = self.tokenizer.batch_decode(generated_utterance...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `generated_utterances`

Occurrences: 2

Context: ...t, return_tensors="pt").to(torch_device)          generated_utterances = model.generate(**model_inputs, **FASTER_GEN_KWA...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `get_config`

Occurrences: 3

Context: ..._length], self.vocab_size)          config = self.get_config()         inputs_dict = prepare_blenderbot_inputs...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `get_decoder`

Occurrences: 2

Context: ...):         model = BlenderbotModel(config=config).get_decoder().to(torch_device).eval()         input_ids = inp...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `get_encoder`

Occurrences: 1

Context: ...tory() as tmpdirname:             encoder = model.get_encoder()             encoder.save_pretrained(tmpdirname)...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `get_pipeline_config`

Occurrences: 1

Context: ...ad_token_id=self.pad_token_id,         )      def get_pipeline_config(self):         config = self.get_config()        ...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `half_seq_length`

Occurrences: 3

Context: ..., dtype=torch.long, device=torch_device)          half_seq_length = input_ids.shape[-1] // 2         attn_mask[:, h...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...ion_heads=4,         intermediate_size=4,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...ediate_size=4,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ... use_labels=False,         vocab_size=99,         hidden_size=16,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `ids_tensor`

Occurrences: 15

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `input_dict`

Occurrences: 2

Context: ...    def test_generate_fp16(self):         config, input_dict = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `input_ids`

Occurrences: 38

Context: ...f prepare_blenderbot_inputs_dict(     config,     input_ids,     decoder_input_ids,     attention_mask=None, ...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `inputs_dict`

Occurrences: 17

Context: ...size)          config = self.get_config()         inputs_dict = prepare_blenderbot_inputs_dict(config, input_id...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=4,         hidden_act="gelu",         hidden_drop...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...r_seq_length=7,         is_training=True,         is_decoder=True,         use_attention_mask=True,         us...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `is_encoder_decoder`

Occurrences: 7

Context: ...if is_torch_available()         else {}     )     is_encoder_decoder = True     test_missing_keys = False      def set...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...perty  from transformers import BlenderbotConfig, is_torch_available from transformers.testing_utils import (     back...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `is_training`

Occurrences: 7

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_labels=False,         vocab_siz...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `last_hidden_state`

Occurrences: 9

Context: ...t_input_ids, attention_mask=next_attention_mask)["last_hidden_state"]         output_from_past = model(next_tokens, a...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `lm_labels`

Occurrences: 6

Context: ... self.decoder_seq_length], vocab_size=2)          lm_labels = None         if self.use_labels:             lm...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...s": 1, "early_stopping": True, "min_length": 15, "max_length": 25}         TOK_DECODE_KW = {"skip_special_toke...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `max_position_embeddings`

Occurrences: 11

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=50,         eos_token_id=2,         pad_token_id=...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `min_length`

Occurrences: 1

Context: ...WARGS = {"num_beams": 1, "early_stopping": True, "min_length": 15, "max_length": 25}         TOK_DECODE_KW = {...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `missing_keys`

Occurrences: 1

Context: ...ing_info=True)             self.assertEqual(info["missing_keys"], set())      def test_decoder_model_past_with_l...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `model_class`

Occurrences: 3

Context: ...el_tester.prepare_config_and_inputs()         for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `model_inputs`

Occurrences: 4

Context: ...torch_device)          src_text = ["Sam"]         model_inputs = self.tokenizer(src_text, return_tensors="pt").t...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `model_tester`

Occurrences: 12

Context: ...g_keys = False      def setUp(self):         self.model_tester = BlenderbotModelTester(self)         self.config...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `modeling_blenderbot`

Occurrences: 1

Context: ...Tokenizer     from transformers.models.blenderbot.modeling_blenderbot import (         BlenderbotDecoder,         Blend...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `next_attention_mask`

Occurrences: 3

Context: ...rch.cat([input_ids, next_tokens], dim=-1)         next_attention_mask = torch.cat([attention_mask, next_attn_mask], dim...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `next_attn_mask`

Occurrences: 2

Context: ...((self.batch_size, 3), config.vocab_size)         next_attn_mask = ids_tensor((self.batch_size, 3), 2)          # ...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `next_input_ids`

Occurrences: 11

Context: ...te hypothetical multiple next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `next_tokens`

Occurrences: 10

Context: ...e next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size, 3), config.vocab_s...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...den_size=16,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=4,         hidden_ac...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `num_beams`

Occurrences: 2

Context: ...ntion_mask=attention_mask)         model.generate(num_beams=4, do_sample=True, early_stopping=False, num_retu...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...   vocab_size=99,         hidden_size=16,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `num_return_sequences`

Occurrences: 1

Context: ...um_beams=4, do_sample=True, early_stopping=False, num_return_sequences=3)   def assert_tensors_close(a, b, atol=1e-12, p...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `output_from_no_past`

Occurrences: 6

Context: ...attention_mask, next_attn_mask], dim=-1)          output_from_no_past = model(next_input_ids, attention_mask=next_atten...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 6

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, -3:, random_slice_idx].d...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `output_from_past`

Occurrences: 9

Context: ...next_attention_mask)["last_hidden_state"]         output_from_past = model(next_tokens, attention_mask=next_attentio...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `output_from_past_slice`

Occurrences: 7

Context: ...o_past[:, -3:, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, :, random_slice_idx].detach...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `output_loading_info`

Occurrences: 1

Context: ...2, info = model_class.from_pretrained(tmpdirname, output_loading_info=True)             self.assertEqual(info["missing_...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `outputs_no_past`

Occurrences: 2

Context: ...outputs_use_cache_conf = model(input_ids)         outputs_no_past = model(input_ids, use_cache=False)          self...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `outputs_use_cache_conf`

Occurrences: 2

Context: ...utputs = model(input_ids, use_cache=True)         outputs_use_cache_conf = model(input_ids)         outputs_no_past = mode...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `pad_token_id`

Occurrences: 12

Context: ...one:         attention_mask = input_ids.ne(config.pad_token_id)     if decoder_attention_mask is None:         d...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `past_key_values`

Occurrences: 13

Context: ...=attention_mask, use_cache=True)          output, past_key_values = outputs.to_tuple()          # create hypothetic...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `pct_different`

Occurrences: 2

Context: ...    raise Exception     except Exception:         pct_different = (torch.gt((a - b).abs(), atol)).float().mean()....

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...alGeneration) if is_torch_available() else ()     pipeline_model_mapping = (         {             "feature-extraction": B...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `prepare_blenderbot_inputs_dict`

Occurrences: 2

Context: ...coder,         BlenderbotForCausalLM,     )   def prepare_blenderbot_inputs_dict(     config,     input_ids,     decoder_input_ids...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 9

Context: ...        self.bos_token_id = bos_token_id      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 3

Context: ...g.vocab_size = 300         return config      def prepare_config_and_inputs_for_common(self):         config, inputs_dict = self.prepare...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `random_other_next_tokens`

Occurrences: 2

Context: ..._tensor((1,), half_seq_length).item() + 1         random_other_next_tokens = ids_tensor((self.batch_size, 1), config.vocab_s...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `random_seq_idx_to_change`

Occurrences: 2

Context: ...ange a random masked slice from input_ids         random_seq_idx_to_change = ids_tensor((1,), half_seq_length).item() + 1   ...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `random_slice_idx`

Occurrences: 9

Context: ...         ]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ...sting_utils import (     backend_empty_cache,     require_sentencepiece,     require_tokenizers,     require_torch,     r...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...ckend_empty_cache,     require_sentencepiece,     require_tokenizers,     require_torch,     require_torch_fp16,     s...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...equire_sentencepiece,     require_tokenizers,     require_torch,     require_torch_fp16,     slow,     torch_devi...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...]         model_inputs = self.tokenizer(src_text, return_tensors="pt").to(torch_device)          generated_utteran...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `run_common_tests`

Occurrences: 2

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_save_load_strict(self):         c...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...encoder = model.get_encoder()             encoder.save_pretrained(tmpdirname)             encoder = BlenderbotEncod...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `seq_length`

Occurrences: 6

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_labels=F...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...der = True     test_missing_keys = False      def setUp(self):         self.model_tester = BlenderbotMode...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...: 15, "max_length": 25}         TOK_DECODE_KW = {"skip_special_tokens": True, "clean_up_tokenization_spaces": True}    ...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `src_text`

Occurrences: 4

Context: ...ained(self.ckpt).half().to(torch_device)          src_text = ["Sam"]         model_inputs = self.tokenizer(s...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ...uite for the PyTorch Blenderbot model."""  import tempfile import unittest from functools import cached_prop...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `test_config`

Occurrences: 2

Context: ...ter(self, config_class=BlenderbotConfig)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `test_decoder_model_attn_mask_past`

Occurrences: 1

Context: ...k_decoder_model_past(*config_and_inputs)      def test_decoder_model_attn_mask_past(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `test_decoder_model_past`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_decoder_model_past(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `test_decoder_model_past_with_large_inputs`

Occurrences: 1

Context: ...assertEqual(info["missing_keys"], set())      def test_decoder_model_past_with_large_inputs(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `test_encoder_decoder_model_standalone`

Occurrences: 1

Context: ...el_past_large_inputs(*config_and_inputs)      def test_encoder_decoder_model_standalone(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `test_flex_attention_with_grads`

Occurrences: 1

Context: ...p(reason="Decoder cannot keep gradients")     def test_flex_attention_with_grads():         return ...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `test_generate_fp16`

Occurrences: 1

Context: ...nfig_and_inputs)      @require_torch_fp16     def test_generate_fp16(self):         config, input_dict = self.model_te...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `test_generation_from_short_input_same_as_parlai_3B`

Occurrences: 1

Context: ...zer.from_pretrained(self.ckpt)      @slow     def test_generation_from_short_input_same_as_parlai_3B(self):         FASTER_GEN_KWARGS = {"num_beams": ...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `test_missing_keys`

Occurrences: 1

Context: ...  else {}     )     is_encoder_decoder = True     test_missing_keys = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...ommon import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...p(reason="decoder cannot keep gradients")     def test_retain_grad_hidden_states_attentions(self):         return      @unittest.skip(reason=...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `test_save_load_strict`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_save_load_strict(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...erbotConfig, is_torch_available from transformers.testing_utils import (     backend_empty_cache,     require_sen...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `tgt_text`

Occurrences: 2

Context: ...rate(**model_inputs, **FASTER_GEN_KWARGS)         tgt_text = 'Sam is a great name. It means "sun" in Gaelic....

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `to_tuple`

Occurrences: 1

Context: ...=True)          output, past_key_values = outputs.to_tuple()          # create hypothetical multiple next to...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `tokenizer`

Occurrences: 5

Context: ...book/blenderbot-3B"      @cached_property     def tokenizer(self):         return BlenderbotTokenizer.from_pr...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `torch`

Occurrences: 15

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import BlenderbotForCondit...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `torch_device`

Occurrences: 16

Context: ...uire_torch,     require_torch_fp16,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ttest from functools import cached_property  from transformers import BlenderbotConfig, is_torch_available from ...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `transformers.models.blenderbot.modeling_blenderbot`

Occurrences: 1

Context: ...on, BlenderbotModel, BlenderbotTokenizer     from transformers.models.blenderbot.modeling_blenderbot import (         BlenderbotDecoder,         Blend...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... import BlenderbotConfig, is_torch_available from transformers.testing_utils import (     backend_empty_cache,     require_sen...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `unittest`

Occurrences: 7

Context: ...orch Blenderbot model."""  import tempfile import unittest from functools import cached_property  from trans...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `use_attention_mask`

Occurrences: 4

Context: ...s_training=True,         is_decoder=True,         use_attention_mask=True,         use_cache=False,         use_labels...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `use_cache`

Occurrences: 12

Context: ...= model(input_ids, attention_mask=attention_mask, use_cache=True)          output, past_key_values = outputs....

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `use_labels`

Occurrences: 7

Context: ...  seq_length=7,         is_training=True,         use_labels=False,         vocab_size=99,         hidden_size...

[View in documentation](test_modeling_blenderbot.py_docs.md)

### `vocab_size`

Occurrences: 20

Context: ..._training=True,         use_labels=False,         vocab_size=99,         hidden_size=16,         num_hidden_la...

[View in documentation](test_modeling_blenderbot.py_docs.md)

