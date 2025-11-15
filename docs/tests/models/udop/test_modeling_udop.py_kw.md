# Keywords: test_modeling_udop.py

**File**: `tests/models/udop/test_modeling_udop.py`
**Keywords extracted**: 150

---

## Keyword Index

### `ConfigTester`

Occurrences: 3

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_udop.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_udop.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](test_modeling_udop.py_docs.md)

### `ModelTesterMixin`

Occurrences: 3

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_udop.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_udop.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...in, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     i...

[View in documentation](test_modeling_udop.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_udop.py_docs.md)

### `UdopConfig`

Occurrences: 5

Context: ...ets import load_dataset  from transformers import UdopConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_udop.py_docs.md)

### `UdopEncoderModel`

Occurrences: 4

Context: ....nn.functional as F      from transformers import UdopEncoderModel, UdopForConditionalGeneration, UdopModel, UdopPro...

[View in documentation](test_modeling_udop.py_docs.md)

### `UdopEncoderOnlyModelTest`

Occurrences: 1

Context: ...rtFalse(torch.isnan(output).any().item())   class UdopEncoderOnlyModelTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_udop.py_docs.md)

### `UdopEncoderOnlyModelTester`

Occurrences: 2

Context: ...ate_without_input_ids(self):         pass   class UdopEncoderOnlyModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_udop.py_docs.md)

### `UdopForConditionalGeneration`

Occurrences: 9

Context: ...F      from transformers import UdopEncoderModel, UdopForConditionalGeneration, UdopModel, UdopProcessor   class UdopModelTester...

[View in documentation](test_modeling_udop.py_docs.md)

### `UdopModel`

Occurrences: 4

Context: ...t UdopEncoderModel, UdopForConditionalGeneration, UdopModel, UdopProcessor   class UdopModelTester:     def _...

[View in documentation](test_modeling_udop.py_docs.md)

### `UdopModelIntegrationTests`

Occurrences: 1

Context: ...e @require_tokenizers @require_vision @slow class UdopModelIntegrationTests(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_udop.py_docs.md)

### `UdopModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class UdopModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_udop.py_docs.md)

### `UdopModelTester`

Occurrences: 2

Context: ...ionalGeneration, UdopModel, UdopProcessor   class UdopModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_udop.py_docs.md)

### `UdopProcessor`

Occurrences: 2

Context: ...erModel, UdopForConditionalGeneration, UdopModel, UdopProcessor   class UdopModelTester:     def __init__(       ...

[View in documentation](test_modeling_udop.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...l, UdopProcessor   class UdopModelTester:     def __init__(         self,         parent,         vocab_size...

[View in documentation](test_modeling_udop.py_docs.md)

### `_prepare_for_class`

Occurrences: 1

Context: ...lf, config_class=UdopConfig, d_model=37)      def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_udop.py_docs.md)

### `all_generative_model_classes`

Occurrences: 3

Context: ...             ]             if model_class in self.all_generative_model_classes:                 expected_arg_names.append(      ...

[View in documentation](test_modeling_udop.py_docs.md)

### `all_model_classes`

Occurrences: 3

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             UdopModel,             ...

[View in documentation](test_modeling_udop.py_docs.md)

### `arg_names`

Occurrences: 3

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = so...

[View in documentation](test_modeling_udop.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...red_prefix_last_tokens)             torch.testing.assert_close(normalized_0, normalized_1, rtol=1e-3, atol=1e-4)...

[View in documentation](test_modeling_udop.py_docs.md)

### `attention_mask`

Occurrences: 27

Context: ...lf.decoder_seq_length], self.vocab_size)          attention_mask = None         decoder_attention_mask = None     ...

[View in documentation](test_modeling_udop.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...e(**encoding)          predicted_text = processor.batch_decode(predicted_ids, skip_special_tokens=True)[0]      ...

[View in documentation](test_modeling_udop.py_docs.md)

### `batch_size`

Occurrences: 20

Context: ...f,         parent,         vocab_size=99,         batch_size=13,         encoder_seq_length=7,         decoder...

[View in documentation](test_modeling_udop.py_docs.md)

### `bos_token_id`

Occurrences: 2

Context: ...      eos_token_id=self.eos_token_id,             bos_token_id=self.pad_token_id,             pad_token_id=self....

[View in documentation](test_modeling_udop.py_docs.md)

### `cache_position`

Occurrences: 1

Context: ...n_mask",                 "bbox",                 "cache_position",                 "decoder_attention_mask",      ...

[View in documentation](test_modeling_udop.py_docs.md)

### `cached_property`

Occurrences: 4

Context: ...ort inspect import unittest from functools import cached_property  from datasets import load_dataset  from transfor...

[View in documentation](test_modeling_udop.py_docs.md)

### `config_and_inputs`

Occurrences: 14

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_udop.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...)         self.config_tester = ConfigTester(self, config_class=UdopConfig, d_model=37)      def _prepare_for_cla...

[View in documentation](test_modeling_udop.py_docs.md)

### `config_tester`

Occurrences: 4

Context: ...model_tester = UdopModelTester(self)         self.config_tester = ConfigTester(self, config_class=UdopConfig, d_m...

[View in documentation](test_modeling_udop.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_udop.py_docs.md)

### `create_and_check_generate_with_past_key_values`

Occurrences: 2

Context: ....assertEqual(outputs["loss"].size(), ())      def create_and_check_generate_with_past_key_values(         self,         config,         input_ids,...

[View in documentation](test_modeling_udop.py_docs.md)

### `create_and_check_model`

Occurrences: 4

Context: ...d=self.decoder_start_token_id,         )      def create_and_check_model(         self,         config,         input_ids,...

[View in documentation](test_modeling_udop.py_docs.md)

### `create_and_check_model_fp16_forward`

Occurrences: 3

Context: ...ast_cache == output_without_past_cache))      def create_and_check_model_fp16_forward(         self,         config,         input_ids,...

[View in documentation](test_modeling_udop.py_docs.md)

### `create_and_check_with_lm_head`

Occurrences: 2

Context: ...al(len(decoder_past), config.num_layers)      def create_and_check_with_lm_head(         self,         config,         input_ids,...

[View in documentation](test_modeling_udop.py_docs.md)

### `d_ff`

Occurrences: 10

Context: ..._layers=2,         num_attention_heads=4,         d_ff=37,         relative_attention_num_buckets=32,   ...

[View in documentation](test_modeling_udop.py_docs.md)

### `d_kv`

Occurrences: 2

Context: ...den_size,             d_ff=self.d_ff,             d_kv=self.hidden_size // self.num_attention_heads,    ...

[View in documentation](test_modeling_udop.py_docs.md)

### `d_model`

Occurrences: 4

Context: ...          vocab_size=self.vocab_size,             d_model=self.hidden_size,             d_ff=self.d_ff,    ...

[View in documentation](test_modeling_udop.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...ttest from functools import cached_property  from datasets import load_dataset  from transformers import Udo...

[View in documentation](test_modeling_udop.py_docs.md)

### `decoder_attention_mask`

Occurrences: 17

Context: ...ocab_size)          attention_mask = None         decoder_attention_mask = None         if self.use_attention_mask:       ...

[View in documentation](test_modeling_udop.py_docs.md)

### `decoder_input_ids`

Occurrences: 24

Context: ... 0]                     bbox[i, j, 0] = t         decoder_input_ids = ids_tensor([self.batch_size, self.decoder_seq_l...

[View in documentation](test_modeling_udop.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 1

Context: ...            "decoder_input_ids",                 "decoder_inputs_embeds",                 "encoder_outputs",             ...

[View in documentation](test_modeling_udop.py_docs.md)

### `decoder_layers`

Occurrences: 8

Context: ...      pad_token_id=0,         scope=None,         decoder_layers=None,         range_bbox=1000,         decoder_st...

[View in documentation](test_modeling_udop.py_docs.md)

### `decoder_output`

Occurrences: 2

Context: ...box, decoder_input_ids=decoder_input_ids)         decoder_output = result.last_hidden_state         decoder_past =...

[View in documentation](test_modeling_udop.py_docs.md)

### `decoder_past`

Occurrences: 3

Context: ...decoder_output = result.last_hidden_state         decoder_past = result.past_key_values         encoder_output =...

[View in documentation](test_modeling_udop.py_docs.md)

### `decoder_seq_length`

Occurrences: 9

Context: ...ch_size=13,         encoder_seq_length=7,         decoder_seq_length=9,         # For common tests         is_training...

[View in documentation](test_modeling_udop.py_docs.md)

### `decoder_start_token_id`

Occurrences: 5

Context: ...der_layers=None,         range_bbox=1000,         decoder_start_token_id=0,     ):         self.parent = parent         se...

[View in documentation](test_modeling_udop.py_docs.md)

### `do_sample`

Occurrences: 2

Context: ..., bbox=bbox[:1, :, :], num_beams=2, max_length=5, do_sample=True, use_cache=False         )         torch.man...

[View in documentation](test_modeling_udop.py_docs.md)

### `dropout_rate`

Occurrences: 10

Context: ...       relative_attention_num_buckets=32,         dropout_rate=0.1,         initializer_factor=0.002,         eo...

[View in documentation](test_modeling_udop.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 1

Context: ...t.past_key_values         encoder_output = result.encoder_last_hidden_state          self.parent.assertEqual(encoder_output.s...

[View in documentation](test_modeling_udop.py_docs.md)

### `encoder_output`

Occurrences: 4

Context: ...    decoder_past = result.past_key_values         encoder_output = result.encoder_last_hidden_state          self....

[View in documentation](test_modeling_udop.py_docs.md)

### `encoder_outputs`

Occurrences: 1

Context: ...        "decoder_inputs_embeds",                 "encoder_outputs",                 "input_ids",                 "i...

[View in documentation](test_modeling_udop.py_docs.md)

### `encoder_seq_length`

Occurrences: 7

Context: ...    vocab_size=99,         batch_size=13,         encoder_seq_length=7,         decoder_seq_length=9,         # For co...

[View in documentation](test_modeling_udop.py_docs.md)

### `eos_token_id`

Occurrences: 10

Context: ...te=0.1,         initializer_factor=0.002,         eos_token_id=1,         pad_token_id=0,         scope=None,   ...

[View in documentation](test_modeling_udop.py_docs.md)

### `expected_arg_names`

Occurrences: 6

Context: ...rted([*signature.parameters.keys()])              expected_arg_names = [                 "attention_mask",            ...

[View in documentation](test_modeling_udop.py_docs.md)

### `fixtures_docvqa`

Occurrences: 1

Context: ...):         ds = load_dataset("hf-internal-testing/fixtures_docvqa", split="test")         return ds[1]["image"]    ...

[View in documentation](test_modeling_udop.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...rge"         model = UdopForConditionalGeneration.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_udop.py_docs.md)

### `functools`

Occurrences: 1

Context: ...  import copy import inspect import unittest from functools import cached_property  from datasets import load...

[View in documentation](test_modeling_udop.py_docs.md)

### `get_config`

Occurrences: 4

Context: ..._length], self.vocab_size)          config = self.get_config()          return (             config,          ...

[View in documentation](test_modeling_udop.py_docs.md)

### `hidden_size`

Occurrences: 13

Context: ...ntion_mask=True,         use_labels=True,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_udop.py_docs.md)

### `ids_tensor`

Occurrences: 10

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_udop.py_docs.md)

### `image`

Occurrences: 4

Context: ...ng = (         {"feature-extraction": UdopModel, "image-text-to-text": UdopForConditionalGeneration}     ...

[View in documentation](test_modeling_udop.py_docs.md)

### `initializer_factor`

Occurrences: 10

Context: ...num_buckets=32,         dropout_rate=0.1,         initializer_factor=0.002,         eos_token_id=1,         pad_token_...

[View in documentation](test_modeling_udop.py_docs.md)

### `input_dict`

Occurrences: 8

Context: ...all_generative_model_classes:             config, input_dict = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_udop.py_docs.md)

### `input_ids`

Occurrences: 41

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.encoder_seq_l...

[View in documentation](test_modeling_udop.py_docs.md)

### `input_ids_shared_prefix`

Occurrences: 4

Context: ...    input_ids,                 _,                 input_ids_shared_prefix,                 mask_shared_prefix,             ...

[View in documentation](test_modeling_udop.py_docs.md)

### `inputs_dict`

Occurrences: 9

Context: ...lm_labels,         ) = config_and_inputs          inputs_dict = {             "input_ids": input_ids,          ...

[View in documentation](test_modeling_udop.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...s",                 "input_ids",                 "inputs_embeds",             ]             if model_class in sel...

[View in documentation](test_modeling_udop.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...imitations under the License.  import copy import inspect import unittest from functools import cached_prop...

[View in documentation](test_modeling_udop.py_docs.md)

### `is_encoder_decoder`

Occurrences: 2

Context: ...e {}     )      test_resize_embeddings = True     is_encoder_decoder = True     test_cpu_offload = False     # The sma...

[View in documentation](test_modeling_udop.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...oad_dataset  from transformers import UdopConfig, is_torch_available from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_udop.py_docs.md)

### `is_training`

Occurrences: 6

Context: ..._seq_length=9,         # For common tests         is_training=True,         use_attention_mask=True,         us...

[View in documentation](test_modeling_udop.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...ecoder_input_ids)         decoder_output = result.last_hidden_state         decoder_past = result.past_key_values    ...

[View in documentation](test_modeling_udop.py_docs.md)

### `lm_labels`

Occurrences: 9

Context: ... self.decoder_seq_length], vocab_size=2)          lm_labels = None         if self.use_labels:             lm...

[View in documentation](test_modeling_udop.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...ools import cached_property  from datasets import load_dataset  from transformers import UdopConfig, is_torch_av...

[View in documentation](test_modeling_udop.py_docs.md)

### `logits_shared_prefix`

Occurrences: 6

Context: ...its.shape == torch.Size([3, 4, ...])              logits_shared_prefix = model(                 input_ids=input_dict["in...

[View in documentation](test_modeling_udop.py_docs.md)

### `manual_seed`

Occurrences: 2

Context: ...fig=config).to(torch_device).eval()         torch.manual_seed(0)         output_without_past_cache = model.gene...

[View in documentation](test_modeling_udop.py_docs.md)

### `mask_shared_prefix`

Occurrences: 4

Context: ...         input_ids_shared_prefix,                 mask_shared_prefix,                 _,             ) = self._get_cus...

[View in documentation](test_modeling_udop.py_docs.md)

### `max_length`

Occurrences: 2

Context: ... input_ids[:1], bbox=bbox[:1, :, :], num_beams=2, max_length=5, do_sample=True, use_cache=False         )     ...

[View in documentation](test_modeling_udop.py_docs.md)

### `model`

Occurrences: 34

Context: ...attention_mask,         lm_labels,     ):         model = UdopModel(config=config)         model.to(torch...

[View in documentation](test_modeling_udop.py_docs.md)

### `model_class`

Occurrences: 9

Context: ...7)      def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = copy...

[View in documentation](test_modeling_udop.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "microsoft/udop-large"         model = UdopForC...

[View in documentation](test_modeling_udop.py_docs.md)

### `model_split_percents`

Occurrences: 1

Context: ...del needs higher percentages for CPU/MP tests     model_split_percents = [0.8, 0.9]      def setUp(self):         self.m...

[View in documentation](test_modeling_udop.py_docs.md)

### `model_tester`

Occurrences: 17

Context: ...s = [0.8, 0.9]      def setUp(self):         self.model_tester = UdopModelTester(self)         self.config_teste...

[View in documentation](test_modeling_udop.py_docs.md)

### `num_attention_heads`

Occurrences: 10

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         d_ff=37,         relative_attention_nu...

[View in documentation](test_modeling_udop.py_docs.md)

### `num_beams`

Occurrences: 2

Context: ...(             input_ids[:1], bbox=bbox[:1, :, :], num_beams=2, max_length=5, do_sample=True, use_cache=False ...

[View in documentation](test_modeling_udop.py_docs.md)

### `num_decoder_layers`

Occurrences: 2

Context: ...   num_layers=self.num_hidden_layers,             num_decoder_layers=self.decoder_layers,             num_heads=self.n...

[View in documentation](test_modeling_udop.py_docs.md)

### `num_heads`

Occurrences: 2

Context: ...m_decoder_layers=self.decoder_layers,             num_heads=self.num_attention_heads,             relative_at...

[View in documentation](test_modeling_udop.py_docs.md)

### `num_hidden_layers`

Occurrences: 8

Context: ... use_labels=True,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         d_ff=37...

[View in documentation](test_modeling_udop.py_docs.md)

### `num_layers`

Occurrences: 4

Context: ...den_size // self.num_attention_heads,             num_layers=self.num_hidden_layers,             num_decoder_l...

[View in documentation](test_modeling_udop.py_docs.md)

### `out_last_tokens`

Occurrences: 4

Context: ...fix.shape == torch.Size([1, 6, ...])              out_last_tokens = logits[:, -1, :]  # last tokens in each batch l...

[View in documentation](test_modeling_udop.py_docs.md)

### `out_shared_prefix_last_tokens`

Occurrences: 4

Context: ... :]  # last tokens in each batch line             out_shared_prefix_last_tokens = logits_shared_prefix[0, -3:, :]  # last three t...

[View in documentation](test_modeling_udop.py_docs.md)

### `output_with_past_cache`

Occurrences: 2

Context: ...se         )         torch.manual_seed(0)         output_with_past_cache = model.generate(             input_ids[:1], bbox...

[View in documentation](test_modeling_udop.py_docs.md)

### `output_without_past_cache`

Occurrences: 2

Context: ...vice).eval()         torch.manual_seed(0)         output_without_past_cache = model.generate(             input_ids[:1], bbox...

[View in documentation](test_modeling_udop.py_docs.md)

### `pad_token_id`

Occurrences: 12

Context: ...zer_factor=0.002,         eos_token_id=1,         pad_token_id=0,         scope=None,         decoder_layers=Non...

[View in documentation](test_modeling_udop.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...t.last_hidden_state         decoder_past = result.past_key_values         encoder_output = result.encoder_last_hidd...

[View in documentation](test_modeling_udop.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {"feature-extraction": UdopModel, "im...

[View in documentation](test_modeling_udop.py_docs.md)

### `predicted_ids`

Occurrences: 2

Context: ...t, return_tensors="pt").to(torch_device)          predicted_ids = model.generate(**encoding)          predicted_t...

[View in documentation](test_modeling_udop.py_docs.md)

### `predicted_text`

Occurrences: 2

Context: ...edicted_ids = model.generate(**encoding)          predicted_text = processor.batch_decode(predicted_ids, skip_spec...

[View in documentation](test_modeling_udop.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 9

Context: ..._start_token_id = decoder_start_token_id      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_udop.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 5

Context: ...tFalse(torch.isnan(output).any().item())      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_udop.py_docs.md)

### `processor`

Occurrences: 5

Context: ...turn ds[1]["image"]      @cached_property     def processor(self):         return UdopProcessor.from_pretrain...

[View in documentation](test_modeling_udop.py_docs.md)

### `range_bbox`

Occurrences: 8

Context: ... scope=None,         decoder_layers=None,         range_bbox=1000,         decoder_start_token_id=0,     ):   ...

[View in documentation](test_modeling_udop.py_docs.md)

### `relative_attention_num_buckets`

Occurrences: 10

Context: ...  num_attention_heads=4,         d_ff=37,         relative_attention_num_buckets=32,         dropout_rate=0.1,         initializer...

[View in documentation](test_modeling_udop.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ...able from transformers.testing_utils import (     require_sentencepiece,     require_tokenizers,     require_torch,     r...

[View in documentation](test_modeling_udop.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...ing_utils import (     require_sentencepiece,     require_tokenizers,     require_torch,     require_vision,     slow,...

[View in documentation](test_modeling_udop.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...equire_sentencepiece,     require_tokenizers,     require_torch,     require_vision,     slow,     torch_device, ...

[View in documentation](test_modeling_udop.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...e,     require_tokenizers,     require_torch,     require_vision,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_udop.py_docs.md)

### `return_labels`

Occurrences: 2

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = copy.deepcopy(input...

[View in documentation](test_modeling_udop.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...oding = processor(images=self.image, text=prompt, return_tensors="pt").to(torch_device)          predicted_ids = m...

[View in documentation](test_modeling_udop.py_docs.md)

### `run_common_tests`

Occurrences: 2

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_udop.py_docs.md)

### `seq_length`

Occurrences: 9

Context: ...eq_length         # For common tests         self.seq_length = self.decoder_seq_length         self.is_trainin...

[View in documentation](test_modeling_udop.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...ts     model_split_percents = [0.8, 0.9]      def setUp(self):         self.model_tester = UdopModelTeste...

[View in documentation](test_modeling_udop.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...cted_text = processor.batch_decode(predicted_ids, skip_special_tokens=True)[0]         self.assertEqual(predicted_text,...

[View in documentation](test_modeling_udop.py_docs.md)

### `test_conditional_generation`

Occurrences: 1

Context: ..."microsoft/udop-large").to(torch_device)      def test_conditional_generation(self):         processor = self.processor        ...

[View in documentation](test_modeling_udop.py_docs.md)

### `test_config`

Occurrences: 2

Context: ...           )          return inputs_dict      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_udop.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_udop.py_docs.md)

### `test_cpu_offload`

Occurrences: 1

Context: ...beddings = True     is_encoder_decoder = True     test_cpu_offload = False     # The small UDOP model needs higher p...

[View in documentation](test_modeling_udop.py_docs.md)

### `test_custom_4d_attention_mask`

Occurrences: 2

Context: ... as input and expects `decoder_input_ids`     def test_custom_4d_attention_mask(self):         for model_class in self.all_genera...

[View in documentation](test_modeling_udop.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ..._use_reentrant_false(self):         pass      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_udop.py_docs.md)

### `test_generate_with_past_key_values`

Occurrences: 1

Context: ...d_check_with_lm_head(*config_and_inputs)      def test_generate_with_past_key_values(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_udop.py_docs.md)

### `test_generate_without_input_ids`

Occurrences: 1

Context: ...nittest.skip(reason="TODO: Fix me @joao")     def test_generate_without_input_ids(self):         pass   class UdopEncoderOnlyModelT...

[View in documentation](test_modeling_udop.py_docs.md)

### `test_model`

Occurrences: 2

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_udop.py_docs.md)

### `test_model_fp16_forward`

Occurrences: 1

Context: ...vice == "cpu", "Can't do half precision")     def test_model_fp16_forward(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_udop.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...lized_1, rtol=1e-3, atol=1e-4)      @slow     def test_model_from_pretrained(self):         model_name = "microsoft/udop-large...

[View in documentation](test_modeling_udop.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_...

[View in documentation](test_modeling_udop.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...ommon import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_udop.py_docs.md)

### `test_resize_embeddings`

Occurrences: 2

Context: ...f is_torch_available()         else {}     )      test_resize_embeddings = True     is_encoder_decoder = True     test_cpu...

[View in documentation](test_modeling_udop.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...pointing is not supported by this model")     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_udop.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_udop.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      def test_forward_signatu...

[View in documentation](test_modeling_udop.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_udop.py_docs.md)

### `test_with_lm_head`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_with_lm_head(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_udop.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ... UdopConfig, is_torch_available from transformers.testing_utils import (     require_sentencepiece,     require_t...

[View in documentation](test_modeling_udop.py_docs.md)

### `torch`

Occurrences: 17

Context: ...TesterMixin   if is_torch_available():     import torch     import torch.nn.functional as F      from tra...

[View in documentation](test_modeling_udop.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ...is_torch_available():     import torch     import torch.nn.functional as F      from transformers import UdopEncoderMod...

[View in documentation](test_modeling_udop.py_docs.md)

### `torch_device`

Occurrences: 13

Context: ... require_torch,     require_vision,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_udop.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...property  from datasets import load_dataset  from transformers import UdopConfig, is_torch_available from transf...

[View in documentation](test_modeling_udop.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ormers import UdopConfig, is_torch_available from transformers.testing_utils import (     require_sentencepiece,     require_t...

[View in documentation](test_modeling_udop.py_docs.md)

### `unittest`

Occurrences: 9

Context: ...r the License.  import copy import inspect import unittest from functools import cached_property  from datas...

[View in documentation](test_modeling_udop.py_docs.md)

### `use_attention_mask`

Occurrences: 8

Context: ...or common tests         is_training=True,         use_attention_mask=True,         use_labels=True,         hidden_siz...

[View in documentation](test_modeling_udop.py_docs.md)

### `use_cache`

Occurrences: 2

Context: ...:, :], num_beams=2, max_length=5, do_sample=True, use_cache=False         )         torch.manual_seed(0)     ...

[View in documentation](test_modeling_udop.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...ng=True,         use_attention_mask=True,         use_labels=True,         hidden_size=32,         num_hidden_...

[View in documentation](test_modeling_udop.py_docs.md)

### `vocab_size`

Occurrences: 18

Context: ...f __init__(         self,         parent,         vocab_size=99,         batch_size=13,         encoder_seq_le...

[View in documentation](test_modeling_udop.py_docs.md)

