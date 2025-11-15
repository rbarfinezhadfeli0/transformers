# Keywords: test_modeling_gpt_neox_japanese.py

**File**: `tests/models/gpt_neox_japanese/test_modeling_gpt_neox_japanese.py`
**Keywords extracted**: 112

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `GPTNeoXJapaneseConfig`

Occurrences: 3

Context: ...el."""  import unittest  from transformers import GPTNeoXJapaneseConfig, is_torch_available from transformers.models.gpt_...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `GPTNeoXJapaneseForCausalLM`

Occurrences: 6

Context: ...):     import torch      from transformers import GPTNeoXJapaneseForCausalLM, GPTNeoXJapaneseModel   class GPTNeoXJapaneseMode...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `GPTNeoXJapaneseModelTester`

Occurrences: 2

Context: ...JapaneseForCausalLM, GPTNeoXJapaneseModel   class GPTNeoXJapaneseModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `GPTNeoXJapaneseTokenizer`

Occurrences: 2

Context: ...ox_japanese.tokenization_gpt_neox_japanese import GPTNeoXJapaneseTokenizer from transformers.testing_utils import require_to...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `GPTNeoXModelJapaneseTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class GPTNeoXModelJapaneseTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...orch_device  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch GPTNeoXJapanese model."""  import unittest  from ...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (GPTNeoXJapaneseModel, ...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...Model   class GPTNeoXJapaneseModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `add_cross_attention`

Occurrences: 1

Context: ...f, config, input_ids, input_mask):         config.add_cross_attention = True         model = GPTNeoXJapaneseModel(confi...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (GPTNeoXJapaneseModel, GPTNeoXJapaneseForCausal...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `attention_dropout`

Occurrences: 5

Context: ...n_act="gelu",         hidden_dropout=0.0,         attention_dropout=0.1,         weight_tying=True,         max_posit...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `attention_mask`

Occurrences: 7

Context: ...        model.eval()         _ = model(input_ids, attention_mask=input_mask)         result = model(input_ids)    ...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...ngth=50)             generated_string = tokenizer.batch_decode(generated_ids, skip_special_tokens=True)         ...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `batch_size`

Occurrences: 11

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `bos_token_id`

Occurrences: 5

Context: ...     num_labels=3,         num_choices=4,         bos_token_id=1,         eos_token_id=0,         scope=None,   ...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `config_and_inputs`

Occurrences: 4

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=GPTNeoXJapaneseConfig, hidden_size=37)      def t...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...r = GPTNeoXJapaneseModelTester(self)         self.config_tester = ConfigTester(self, config_class=GPTNeoXJapanese...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `create_and_check_decoder_model_past_large_inputs`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_decoder_model_past_large_inputs(self, config, input_ids, input_mask):         con...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `create_and_check_for_causal_lm`

Occurrences: 2

Context: ...ize, self.seq_length, self.hidden_size))      def create_and_check_for_causal_lm(self, config, input_ids, input_mask, token_labels...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...fig, input_ids, input_mask, token_labels      def create_and_check_model(self, config, input_ids, input_mask):         mod...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `create_and_check_model_as_decoder`

Occurrences: 3

Context: ...ize, self.seq_length, self.hidden_size))      def create_and_check_model_as_decoder(self, config, input_ids, input_mask):         con...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `eos_token_id`

Occurrences: 5

Context: ...   num_choices=4,         bos_token_id=1,         eos_token_id=0,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...  ]          tokenizer = GPTNeoXJapaneseTokenizer.from_pretrained(model_id)         model = GPTNeoXJapaneseForCausa...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ...rompt, return_tensors="pt").input_ids             generated_ids = model.generate(input_ids, max_length=50)       ...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `generated_string`

Occurrences: 2

Context: ...el.generate(input_ids, max_length=50)             generated_string = tokenizer.batch_decode(generated_ids, skip_spec...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `get_config`

Occurrences: 2

Context: ..._length], self.num_labels)          config = self.get_config()          return config, input_ids, input_mask, ...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `gpt_neox_japanese`

Occurrences: 1

Context: ...nfig, is_torch_available from transformers.models.gpt_neox_japanese.tokenization_gpt_neox_japanese import GPTNeoXJapa...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...=4,         intermediate_multiple_size=4,         hidden_act="gelu",         hidden_dropout=0.0,         atten...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `hidden_dropout`

Occurrences: 5

Context: ...ltiple_size=4,         hidden_act="gelu",         hidden_dropout=0.0,         attention_dropout=0.1,         weigh...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `hidden_states`

Occurrences: 2

Context: ...       output_from_no_past = output_from_no_past["hidden_states"][0]         output_from_past = model(           ...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `ids_tensor`

Occurrences: 6

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `input_ids`

Occurrences: 29

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `input_mask`

Occurrences: 25

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ...ut_mask, token_labels = config_and_inputs         inputs_dict = {"input_ids": input_ids, "attention_mask": inpu...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `intermediate_multiple_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_multiple_size=4,         hidden_act="gelu",         hidden_drop...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `is_decoder`

Occurrences: 3

Context: ...type_vocab_size=self.type_vocab_size,             is_decoder=False,             initializer_range=self.initial...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...  from transformers import GPTNeoXJapaneseConfig, is_torch_available from transformers.models.gpt_neox_japanese.tokeni...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_input_mask=True,         use_to...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...input_ids)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...        generated_ids = model.generate(input_ids, max_length=50)             generated_string = tokenizer.batc...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...n_dropout=0.1,         weight_tying=True,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `model_id`

Occurrences: 3

Context: ...     @slow     def test_generation(self):         model_id = "abeja/gpt-neox-japanese-2.7b"          prompts...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `model_tester`

Occurrences: 11

Context: ...g_keys = False      def setUp(self):         self.model_tester = GPTNeoXJapaneseModelTester(self)         self.c...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `next_attention_mask`

Occurrences: 3

Context: ...rch.cat([input_ids, next_tokens], dim=-1)         next_attention_mask = torch.cat([input_mask, next_mask], dim=-1)     ...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `next_input_ids`

Occurrences: 3

Context: ...te hypothetical multiple next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `next_mask`

Occurrences: 2

Context: ...((self.batch_size, 3), config.vocab_size)         next_mask = ids_tensor((self.batch_size, 3), vocab_size=2) ...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `next_tokens`

Occurrences: 4

Context: ...e next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size, 3), config.vocab_s...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_multiple_size=4,         ...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `num_choices`

Occurrences: 3

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,         bos_token_id=1,         eos_token_id=0...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...   vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `num_labels`

Occurrences: 4

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,         bos_token_id=1,...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `output_from_no_past`

Occurrences: 4

Context: ...rch.cat([input_mask, next_mask], dim=-1)          output_from_no_past = model(next_input_ids, attention_mask=next_atten...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 2

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, -3:, random_slice_idx].d...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `output_from_past`

Occurrences: 3

Context: ...= output_from_no_past["hidden_states"][0]         output_from_past = model(             next_tokens,             att...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `output_from_past_slice`

Occurrences: 3

Context: ...o_past[:, -3:, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, :, random_slice_idx].detach...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ...xt_input_ids, attention_mask=next_attention_mask, output_hidden_states=True)         output_from_no_past = output_from_n...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `past_key_values`

Occurrences: 4

Context: ...ttention_mask=input_mask, use_cache=True)         past_key_values = outputs.past_key_values          # create hypot...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...eForCausalLM) if is_torch_available() else ()     pipeline_model_mapping = (         {"feature-extraction": GPTNeoXJapanes...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `predicted_outputs`

Occurrences: 3

Context: ...eseForCausalLM.from_pretrained(model_id)          predicted_outputs = []         for prompt in prompts:             i...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 6

Context: ...        self.bos_token_id = bos_token_id      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ..., output_from_no_past_slice, atol=1e-3))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `prepare_config_and_inputs_for_decoder`

Occurrences: 3

Context: ...os_token_id=self.bos_token_id,         )      def prepare_config_and_inputs_for_decoder(self):         config, input_ids, input_mask, tok...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...eling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `random_slice_idx`

Occurrences: 3

Context: ...tates"][0]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...eTokenizer from transformers.testing_utils import require_torch, slow, torch_device  from ...generation.test_util...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...rompts:             input_ids = tokenizer(prompt, return_tensors="pt").input_ids             generated_ids = model...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config, inpu...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `seq_length`

Occurrences: 9

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `setUp`

Occurrences: 1

Context: ... {}     )      test_missing_keys = False      def setUp(self):         self.model_tester = GPTNeoXJapanes...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...ed_string = tokenizer.batch_decode(generated_ids, skip_special_tokens=True)             predicted_outputs += generated_...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...s=GPTNeoXJapaneseConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `test_custom_4d_attention_mask`

Occurrences: 1

Context: ...panese applies bias to attention scores")     def test_custom_4d_attention_mask(self):         pass ...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `test_decoder_model_past_large_inputs`

Occurrences: 1

Context: ...s_decoder(config, input_ids, input_mask)      def test_decoder_model_past_large_inputs(self):         config, input_ids, input_mask, tok...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `test_generation`

Occurrences: 1

Context: ..._causal_lm(*config_and_inputs)      @slow     def test_generation(self):         model_id = "abeja/gpt-neox-japanes...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `test_missing_keys`

Occurrences: 1

Context: ...f is_torch_available()         else {}     )      test_missing_keys = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config, input_ids, input_mask, tok...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `test_model_as_decoder`

Occurrences: 1

Context: ...eck_model(config, input_ids, input_mask)      def test_model_as_decoder(self):         config, input_ids, input_mask, tok...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `test_model_as_decoder_with_default_input_mask`

Occurrences: 1

Context: ...s_decoder(config, input_ids, input_mask)      def test_model_as_decoder_with_default_input_mask(self):         config, input_ids, input_mask, tok...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `test_model_for_causal_lm`

Occurrences: 1

Context: ...ge_inputs(config, input_ids, input_mask)      def test_model_for_causal_lm(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_atten...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...rMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...ire_torch, slow, torch_device  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...import GPTNeoXJapaneseTokenizer from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `token_labels`

Occurrences: 12

Context: ...mask([self.batch_size, self.seq_length])          token_labels = None         if self.use_labels:             to...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `tokenization_gpt_neox_japanese`

Occurrences: 1

Context: ...ilable from transformers.models.gpt_neox_japanese.tokenization_gpt_neox_japanese import GPTNeoXJapaneseTokenizer from transformers...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `torch`

Occurrences: 4

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import GPTNeoXJapaneseForC...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `torch_device`

Occurrences: 5

Context: ...formers.testing_utils import require_torch, slow, torch_device  from ...generation.test_utils import GenerationT...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `transformers`

Occurrences: 4

Context: ... GPTNeoXJapanese model."""  import unittest  from transformers import GPTNeoXJapaneseConfig, is_torch_available ...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `transformers.models.gpt_neox_japanese.tokenization_gpt_neox_japanese`

Occurrences: 1

Context: ...rt GPTNeoXJapaneseConfig, is_torch_available from transformers.models.gpt_neox_japanese.tokenization_gpt_neox_japanese import GPTNeoXJapaneseTokenizer from transformers...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...eox_japanese import GPTNeoXJapaneseTokenizer from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `type_sequence_label_size`

Occurrences: 3

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `type_vocab_size`

Occurrences: 5

Context: ...rue,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...for the PyTorch GPTNeoXJapanese model."""  import unittest  from transformers import GPTNeoXJapaneseConfig, ...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...uts = model(input_ids, attention_mask=input_mask, use_cache=True)         past_key_values = outputs.past_key_...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_token_type_ids=True,         us...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...sk=True,         use_token_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `use_token_type_ids`

Occurrences: 3

Context: ...aining=True,         use_input_mask=True,         use_token_type_ids=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...n_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

### `weight_tying`

Occurrences: 5

Context: ...opout=0.0,         attention_dropout=0.1,         weight_tying=True,         max_position_embeddings=512,       ...

[View in documentation](test_modeling_gpt_neox_japanese.py_docs.md)

