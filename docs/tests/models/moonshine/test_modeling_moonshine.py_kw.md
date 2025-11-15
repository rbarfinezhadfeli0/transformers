# Keywords: test_modeling_moonshine.py

**File**: `tests/models/moonshine/test_modeling_moonshine.py`
**Keywords extracted**: 155

---

## Keyword Index

### `AutoProcessor`

Occurrences: 3

Context: ...ort torch      from transformers import (         AutoProcessor,         MoonshineForConditionalGeneration,      ...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ..._device  from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     ModelTe...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `Expectations`

Occurrences: 2

Context: ..._available from transformers.testing_utils import Expectations, cleanup, require_torch, slow, torch_device  from...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ...gTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,     random_attention_mask, ) ...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `MoonshineConfig`

Occurrences: 3

Context: ...rt copy import unittest  from transformers import MoonshineConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `MoonshineForConditionalGeneration`

Occurrences: 11

Context: ...nsformers import (         AutoProcessor,         MoonshineForConditionalGeneration,         MoonshineModel,     )  from datasets imp...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `MoonshineModel`

Occurrences: 4

Context: ...       MoonshineForConditionalGeneration,         MoonshineModel,     )  from datasets import load_dataset   class...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `MoonshineModelIntegrationTests`

Occurrences: 1

Context: ...inputs_dict, model_class))   @require_torch class MoonshineModelIntegrationTests(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `MoonshineModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class MoonshineModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `MoonshineModelTester`

Occurrences: 2

Context: ...     )  from datasets import load_dataset   class MoonshineModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...ention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Moonshine model."""  import copy import unittest ...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (MoonshineModel, Moonsh...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `UsefulSensors`

Occurrences: 10

Context: ...f.processor_tiny = AutoProcessor.from_pretrained("UsefulSensors/moonshine-tiny")         self.processor_base = Au...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `WhisperModelTest`

Occurrences: 4

Context: ...d from tests.models.whisper.test_modeling_whisper.WhisperModelTest.test_hidden_states_output     def test_hidden_sta...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...oad_dataset   class MoonshineModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `_load_datasamples`

Occurrences: 9

Context: ...  cleanup(torch_device, gc_collect=True)      def _load_datasamples(self, num_samples):         ds = load_dataset("hf...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `added_hidden_states`

Occurrences: 2

Context: ...for_class(inputs_dict, model_class))              added_hidden_states = 2             self.assertEqual(out_len + added_...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `all_generative_model_classes`

Occurrences: 1

Context: ...che): remove this line and then make CI green     all_generative_model_classes = ()     pipeline_model_mapping = (         {    ...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `all_model_classes`

Occurrences: 6

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (MoonshineModel, MoonshineForConditionalGenerat...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `assert_close`

Occurrences: 4

Context: ...h_device)         # fmt: on         torch.testing.assert_close(outputs.logits[0][0, :30], EXPECTED_LOGITS, rtol=...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `attention_mask`

Occurrences: 8

Context: ....batch_size, self.seq_length], scale=1.0)         attention_mask = random_attention_mask([self.batch_size, self.se...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...         model = model_class._from_config(config, attn_implementation="eager")             config = model.config       ...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `audio_array`

Occurrences: 8

Context: ...ne-tiny")         model.to(torch_device)          audio_array = self._load_datasamples(1)         inputs = self...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `batch_decode`

Occurrences: 4

Context: ...kens=20)         transcript = self.processor_tiny.batch_decode(generated_ids, skip_special_tokens=True)[0]      ...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `batch_size`

Occurrences: 7

Context: ...f __init__(         self,         parent,         batch_size=3,  # need batch_size != num_hidden_layers       ...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `bos_token_id`

Occurrences: 5

Context: ...silu",         decoder_start_token_id=85,         bos_token_id=98,         eos_token_id=98,         pad_token_id...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `check_output_attentions`

Occurrences: 1

Context: ...os_token_id=self.eos_token_id,         )      def check_output_attentions(self, config, input_values, attention_mask):     ...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `cloned_embeddings`

Occurrences: 4

Context: ...ze_token_embeddings(model_vocab_size)             cloned_embeddings = model_embed.weight.clone()              # Check...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=MoonshineConfig)      def test_config(self):     ...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ..._tester = MoonshineModelTester(self)         self.config_tester = ConfigTester(self, config_class=MoonshineConfig...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `copy`

Occurrences: 5

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `correct_outlen`

Occurrences: 4

Context: ...)             out_len = len(outputs)              correct_outlen = 5              # loss is at first position     ...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `cross_attentions`

Occurrences: 5

Context: ...    )              # cross attentions             cross_attentions = outputs.cross_attentions             self.asser...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...alGeneration,         MoonshineModel,     )  from datasets import load_dataset   class MoonshineModelTester:...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `decoder_attention_mask`

Occurrences: 6

Context: ...er_start_token_id]], device=torch_device)         decoder_attention_mask = decoder_input_ids.ne(self.pad_token_id)        ...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `decoder_attentions`

Occurrences: 5

Context: ...en)              # decoder attentions             decoder_attentions = outputs.decoder_attentions             self.ass...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `decoder_hidden_act`

Occurrences: 5

Context: ...ads=2,         encoder_hidden_act="gelu",         decoder_hidden_act="silu",         decoder_start_token_id=85,       ...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `decoder_hidden_states`

Occurrences: 1

Context: ..._decoder:                 hidden_states = outputs.decoder_hidden_states                  self.assertIsInstance(hidden_sta...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `decoder_input_ids`

Occurrences: 14

Context: ...mask([self.batch_size, self.seq_length])          decoder_input_ids = torch.tensor(self.batch_size * [[self.decoder_s...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 1

Context: ... model.get_input_embeddings()             inputs["decoder_inputs_embeds"] = wte(decoder_input_ids)              with torc...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `decoder_key_length`

Occurrences: 3

Context: ...el_tester, "encoder_seq_length", seq_len)         decoder_key_length = getattr(self.model_tester, "decoder_key_length"...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `decoder_num_attention_heads`

Occurrences: 1

Context: ...ntion_heads=self.num_attention_heads,             decoder_num_attention_heads=self.num_attention_heads,             encoder_num...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `decoder_num_hidden_layers`

Occurrences: 1

Context: ...hidden_layers=self.num_hidden_layers,             decoder_num_hidden_layers=self.num_hidden_layers,             encoder_num_a...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `decoder_num_key_value_heads`

Occurrences: 1

Context: ...value_heads=self.num_key_value_heads,             decoder_num_key_value_heads=self.num_key_value_heads,             encoder_hid...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `decoder_seq_length`

Occurrences: 7

Context: ...tr(self.model_tester, "seq_length", None)         decoder_seq_length = getattr(self.model_tester, "decoder_seq_length"...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `decoder_start_token_id`

Occurrences: 6

Context: ...gelu",         decoder_hidden_act="silu",         decoder_start_token_id=85,         bos_token_id=98,         eos_token_id...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `encoder_attentions`

Occurrences: 3

Context: ...t, model_class))             attentions = outputs.encoder_attentions if config.is_encoder_decoder else outputs.attenti...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `encoder_hidden_act`

Occurrences: 5

Context: ...n_heads=2,         num_key_value_heads=2,         encoder_hidden_act="gelu",         decoder_hidden_act="silu",       ...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `encoder_hidden_states`

Occurrences: 1

Context: ...odel_class))              hidden_states = outputs.encoder_hidden_states if config.is_encoder_decoder else outputs.hidden_...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `encoder_key_length`

Occurrences: 2

Context: ...lf.model_tester, "decoder_key_length", 1)         encoder_key_length = getattr(self.model_tester, "key_length", encode...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `encoder_num_attention_heads`

Occurrences: 1

Context: ...hidden_layers=self.num_hidden_layers,             encoder_num_attention_heads=self.num_attention_heads,             decoder_num...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `encoder_num_hidden_layers`

Occurrences: 1

Context: ...rmediate_size=self.intermediate_size,             encoder_num_hidden_layers=self.num_hidden_layers,             decoder_num_h...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `encoder_num_key_value_heads`

Occurrences: 1

Context: ...ntion_heads=self.num_attention_heads,             encoder_num_key_value_heads=self.num_key_value_heads,             decoder_num...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `encoder_seq_length`

Occurrences: 6

Context: ...lf.model_tester, "decoder_seq_length", 1)         encoder_seq_length = getattr(self.model_tester, "encoder_seq_length"...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `eos_token_id`

Occurrences: 5

Context: ...art_token_id=85,         bos_token_id=98,         eos_token_id=98,         pad_token_id=0,     ):         self.p...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `expected_num_hidden_layers`

Occurrences: 1

Context: ...rs = getattr(                 self.model_tester, "expected_num_hidden_layers", self.model_tester.num_hidden_layers + 1        ...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `expected_num_layers`

Occurrences: 3

Context: ...r_decoder else outputs.hidden_states              expected_num_layers = getattr(                 self.model_tester, "ex...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ...odeling_common import (     ModelTesterMixin,     floats_tensor,     random_attention_mask, ) from ...test_pipeli...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `from_pretrained`

Occurrences: 10

Context: ...elf):         self.processor_tiny = AutoProcessor.from_pretrained("UsefulSensors/moonshine-tiny")         self.proc...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `gc_collect`

Occurrences: 1

Context: ...def tearDown(self):         cleanup(torch_device, gc_collect=True)      def _load_datasamples(self, num_sample...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `generated_ids`

Occurrences: 8

Context: ...ors="pt")         inputs.to(torch_device)         generated_ids = model.generate(**inputs, max_new_tokens=20)    ...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `get_config`

Occurrences: 2

Context: ..._ids.ne(self.pad_token_id)          config = self.get_config()          return config, input_values, attention...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `get_expectation`

Occurrences: 1

Context: ...      EXPECTED_LOGITS = torch.tensor(expectations.get_expectation()).to(torch_device)         # fmt: on         tor...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...r_attention_mask", None)              wte = model.get_input_embeddings()             inputs["decoder_inputs_embeds"] = w...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `get_output_embeddings`

Occurrences: 3

Context: ...put embeddings -> leave test             if model.get_output_embeddings() is None:                 continue              ...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...use_labels=False,         vocab_size=147,         hidden_size=8,         intermediate_size=32,         num_hidd...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `hidden_states`

Occurrences: 8

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.encoder_hidden_states if config.is_enco...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `input_values`

Occurrences: 7

Context: ...     def prepare_config_and_inputs(self):         input_values = floats_tensor([self.batch_size, self.seq_length...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `inputs_dict`

Occurrences: 31

Context: ...elf.prepare_config_and_inputs()         )         inputs_dict = {             "input_values": input_values,    ...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ...   vocab_size=147,         hidden_size=8,         intermediate_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `is_encoder_decoder`

Occurrences: 5

Context: ...attentions = outputs.encoder_attentions if config.is_encoder_decoder else outputs.attentions             self.assertEq...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...ittest  from transformers import MoonshineConfig, is_torch_available from transformers.testing_utils import Expectatio...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `is_training`

Occurrences: 4

Context: ...um_hidden_layers         seq_length=1000,         is_training=False,         use_labels=False,         vocab_si...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `key_length`

Occurrences: 1

Context: ... encoder_key_length = getattr(self.model_tester, "key_length", encoder_seq_length)          for model_class in...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 1

Context: ...):         ds = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")         # automati...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...      MoonshineModel,     )  from datasets import load_dataset   class MoonshineModelTester:     def __init__(  ...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `max_new_tokens`

Occurrences: 8

Context: ...evice)         outputs = model.generate(**inputs, max_new_tokens=1, return_dict_in_generate=True, output_logits=Tr...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `model_class`

Occurrences: 24

Context: ...r, "key_length", encoder_seq_length)          for model_class in self.all_model_classes:             inputs_dic...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `model_embed`

Occurrences: 7

Context: ...trieve the embeddings and clone theme             model_embed = model.resize_token_embeddings(model_vocab_size)...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `model_tester`

Occurrences: 29

Context: ... else {}     )      def setUp(self):         self.model_tester = MoonshineModelTester(self)         self.config_...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `model_vocab_size`

Occurrences: 17

Context: ... False:                 model.eval()              model_vocab_size = config.vocab_size             # Retrieve the em...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `models_equal`

Occurrences: 3

Context: ...e first part of the embedding matrix.             models_equal = True             for p1, p2 in zip(cloned_embed...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `no_grad`

Occurrences: 5

Context: ...ngths(encoder_key_length)              with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `num_attention_heads`

Occurrences: 9

Context: ...ate_size=32,         num_hidden_layers=2,         num_attention_heads=2,         num_key_value_heads=2,         encoder...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `num_hidden_layers`

Occurrences: 12

Context: ...rent,         batch_size=3,  # need batch_size != num_hidden_layers         seq_length=1000,         is_training=Fals...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `num_key_value_heads`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=2,         num_key_value_heads=2,         encoder_hidden_act="gelu",         dec...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `num_samples`

Occurrences: 2

Context: ...gc_collect=True)      def _load_datasamples(self, num_samples):         ds = load_dataset("hf-internal-testing/...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `original_config`

Occurrences: 6

Context: ...ze_tokens_embeddings(self):         (             original_config,             inputs_dict,         ) = self.model_...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `out_len`

Occurrences: 3

Context: ...ed_encoder_key_length],             )             out_len = len(outputs)              correct_outlen = 5   ...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `output_attentions`

Occurrences: 6

Context: ...odel(input_values, attention_mask=attention_mask, output_attentions=True)         self.parent.assertTrue(len(outputs....

[View in documentation](test_modeling_moonshine.py_docs.md)

### `output_embeds`

Occurrences: 8

Context: ...ig.vocab_size, model_vocab_size + 10)             output_embeds = model.get_output_embeddings()             self....

[View in documentation](test_modeling_moonshine.py_docs.md)

### `output_hidden_states`

Occurrences: 6

Context: ...tput_attentions"] = True             inputs_dict["output_hidden_states"] = False             config.return_dict = True  ...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `output_logits`

Occurrences: 4

Context: ..., max_new_tokens=1, return_dict_in_generate=True, output_logits=True)          # fmt: off         expectations = ...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...bos_token_id=98,         eos_token_id=98,         pad_token_id=0,     ):         self.parent = parent         se...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `past_key_values`

Occurrences: 2

Context: ...= 1  # loss is added to beginning             if "past_key_values" in outputs:                 correct_outlen += 1 ...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...I green     all_generative_model_classes = ()     pipeline_model_mapping = (         {             "automatic-speech-recog...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 2

Context: ...        self.pad_token_id = pad_token_id      def prepare_config_and_inputs(self):         input_values = floats_tensor([self...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 6

Context: ....assertTrue(len(outputs.attentions) > 0)      def prepare_config_and_inputs_for_common(self):         config, input_values, attention_ma...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `processor_base`

Occurrences: 7

Context: ...ined("UsefulSensors/moonshine-tiny")         self.processor_base = AutoProcessor.from_pretrained("UsefulSensors/mo...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `processor_tiny`

Occurrences: 7

Context: ...test.TestCase):     def setUp(self):         self.processor_tiny = AutoProcessor.from_pretrained("UsefulSensors/mo...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...rt (     ModelTesterMixin,     floats_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTes...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...rmers.testing_utils import Expectations, cleanup, require_torch, slow, torch_device  from ...test_configuration_c...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `resize_token_embeddings`

Occurrences: 5

Context: ...s and clone theme             model_embed = model.resize_token_embeddings(model_vocab_size)             cloned_embeddings =...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...are_config_and_inputs_for_common()         config.return_dict = True          seq_len = getattr(self.model_test...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `return_dict_in_generate`

Occurrences: 4

Context: ...puts = model.generate(**inputs, max_new_tokens=1, return_dict_in_generate=True, output_logits=True)          # fmt: off    ...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `return_tensors`

Occurrences: 8

Context: ... = self.processor_tiny(self._load_datasamples(1), return_tensors="pt")         inputs.to(torch_device)         out...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_attention_outputs(self):         ...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `self_attentions`

Occurrences: 3

Context: ...+ added_hidden_states, len(outputs))              self_attentions = outputs.encoder_attentions if config.is_encoder...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ...mmon()         config.return_dict = True          seq_len = getattr(self.model_tester, "seq_length", None) ...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `seq_length`

Occurrences: 10

Context: ...,  # need batch_size != num_hidden_layers         seq_length=1000,         is_training=False,         use_labe...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `setUp`

Occurrences: 2

Context: ..._torch_available()         else {}     )      def setUp(self):         self.model_tester = MoonshineModel...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `skip_special_tokens`

Occurrences: 4

Context: ...= self.processor_tiny.batch_decode(generated_ids, skip_special_tokens=True)[0]          EXPECTED_TRANSCRIPT = "Mr. Quil...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `speech_samples`

Occurrences: 2

Context: ...    # automatic decoding with librispeech         speech_samples = ds.sort("id")[:num_samples]["audio"]          r...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `subsampled_encoder_key_length`

Occurrences: 4

Context: ...ct_output_lengths(encoder_seq_length)             subsampled_encoder_key_length = model._get_feat_extract_output_lengths(encoder_...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `subsampled_encoder_seq_length`

Occurrences: 3

Context: ...rch_device)             model.eval()              subsampled_encoder_seq_length = model._get_feat_extract_output_lengths(encoder_...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `subsampled_seq_length`

Occurrences: 2

Context: ...ength = self.model_tester.seq_length              subsampled_seq_length = model._get_feat_extract_output_lengths(seq_leng...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...etrained("UsefulSensors/moonshine-base")      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_attention_outputs(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `test_base_generation_batch`

Occurrences: 1

Context: ...anscript, EXPECTED_TRANSCRIPT)      @slow     def test_base_generation_batch(self):         model = MoonshineForConditionalGen...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `test_base_generation_single`

Occurrences: 1

Context: ...anscript, EXPECTED_TRANSCRIPT)      @slow     def test_base_generation_single(self):         model = MoonshineForConditionalGen...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `test_base_logits_batch`

Occurrences: 1

Context: ..._LOGITS, rtol=2e-4, atol=2e-4)      @slow     def test_base_logits_batch(self):         model = MoonshineForConditionalGen...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `test_base_logits_single`

Occurrences: 1

Context: ..._LOGITS, rtol=2e-4, atol=2e-4)      @slow     def test_base_logits_single(self):         model = MoonshineForConditionalGen...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...ster(self, config_class=MoonshineConfig)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...eanup, require_torch, slow, torch_device  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `test_hidden_states_output`

Occurrences: 2

Context: ...ls.whisper.test_modeling_whisper.WhisperModelTest.test_hidden_states_output     def test_hidden_states_output(self):         ...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `test_inputs_embeds`

Occurrences: 2

Context: ...ls.whisper.test_modeling_whisper.WhisperModelTest.test_inputs_embeds     def test_inputs_embeds(self):         config,...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `test_modeling_whisper`

Occurrences: 4

Context: ...        )      # Copied from tests.models.whisper.test_modeling_whisper.WhisperModelTest.test_hidden_states_output     de...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...oats_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `test_resize_embeddings`

Occurrences: 4

Context: ...onfig_and_inputs_for_common()         if not self.test_resize_embeddings:             self.skipTest(reason="test_resize_em...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `test_resize_embeddings_untied`

Occurrences: 2

Context: ...ls.whisper.test_modeling_whisper.WhisperModelTest.test_resize_embeddings_untied     def test_resize_embeddings_untied(self):     ...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `test_resize_tokens_embeddings`

Occurrences: 2

Context: ...ls.whisper.test_modeling_whisper.WhisperModelTest.test_resize_tokens_embeddings     def test_resize_tokens_embeddings(self):     ...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `test_tiny_generation_batch`

Occurrences: 1

Context: ...anscript, EXPECTED_TRANSCRIPT)      @slow     def test_tiny_generation_batch(self):         model = MoonshineForConditionalGen...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `test_tiny_generation_single`

Occurrences: 1

Context: ..._LOGITS, rtol=2e-4, atol=2e-4)      @slow     def test_tiny_generation_single(self):         model = MoonshineForConditionalGen...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `test_tiny_logits_batch`

Occurrences: 1

Context: ..._LOGITS, rtol=1e-4, atol=1e-4)      @slow     def test_tiny_logits_batch(self):         model = MoonshineForConditionalGen...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `test_tiny_logits_single`

Occurrences: 1

Context: ...ray"] for x in speech_samples]      @slow     def test_tiny_logits_single(self):         model = MoonshineForConditionalGen...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...shineConfig, is_torch_available from transformers.testing_utils import Expectations, cleanup, require_torch, slow...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `tests.models.whisper.test_modeling_whisper.WhisperModelTest.test_hidden_states_output`

Occurrences: 1

Context: ...der_key_length],             )      # Copied from tests.models.whisper.test_modeling_whisper.WhisperModelTest.test_hidden_states_output     def test_hidden_states_output(self):         ...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `tests.models.whisper.test_modeling_whisper.WhisperModelTest.test_inputs_embeds`

Occurrences: 1

Context: ...uts_dict, config, model_class)      # Copied from tests.models.whisper.test_modeling_whisper.WhisperModelTest.test_inputs_embeds     def test_inputs_embeds(self):         config,...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `tests.models.whisper.test_modeling_whisper.WhisperModelTest.test_resize_embeddings_untied`

Occurrences: 1

Context: ... self.assertTrue(models_equal)      # Copied from tests.models.whisper.test_modeling_whisper.WhisperModelTest.test_resize_embeddings_untied     def test_resize_embeddings_untied(self):     ...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `tests.models.whisper.test_modeling_whisper.WhisperModelTest.test_resize_tokens_embeddings`

Occurrences: 1

Context: ...            model(**inputs)[0]      # Copied from tests.models.whisper.test_modeling_whisper.WhisperModelTest.test_resize_tokens_embeddings     def test_resize_tokens_embeddings(self):     ...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `tie_word_embeddings`

Occurrences: 2

Context: ...ze_embeddings is False")          original_config.tie_word_embeddings = False          # if model cannot untied embeddi...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `torch`

Occurrences: 15

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         AutoProce...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `torch_device`

Occurrences: 28

Context: ...mport Expectations, cleanup, require_torch, slow, torch_device  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...hine model."""  import copy import unittest  from transformers import MoonshineConfig, is_torch_available from t...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...s import MoonshineConfig, is_torch_available from transformers.testing_utils import Expectations, cleanup, require_torch, slow...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...e PyTorch Moonshine model."""  import copy import unittest  from transformers import MoonshineConfig, is_tor...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `use_labels`

Occurrences: 3

Context: ...q_length=1000,         is_training=False,         use_labels=False,         vocab_size=147,         hidden_siz...

[View in documentation](test_modeling_moonshine.py_docs.md)

### `vocab_size`

Occurrences: 11

Context: ...training=False,         use_labels=False,         vocab_size=147,         hidden_size=8,         intermediate_...

[View in documentation](test_modeling_moonshine.py_docs.md)

