# Keywords: test_modeling_olmo.py

**File**: `tests/models/olmo/test_modeling_olmo.py`
**Keywords extracted**: 138

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 3

Context: ...transformers.models.auto.tokenization_auto import AutoTokenizer from transformers.models.gpt_neox.tokenization_gp...

[View in documentation](test_modeling_olmo.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_olmo.py_docs.md)

### `GPTNeoXTokenizerFast`

Occurrences: 3

Context: ...models.gpt_neox.tokenization_gpt_neox_fast import GPTNeoXTokenizerFast from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_olmo.py_docs.md)

### `GenerationConfig`

Occurrences: 2

Context: ...ransformers.generation.configuration_utils import GenerationConfig from transformers.models.auto.tokenization_auto i...

[View in documentation](test_modeling_olmo.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_olmo.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_olmo.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_olmo.py_docs.md)

### `OlmoConfig`

Occurrences: 3

Context: ...ackaging import version  from transformers import OlmoConfig, is_torch_available from transformers.generation....

[View in documentation](test_modeling_olmo.py_docs.md)

### `OlmoIntegrationTest`

Occurrences: 1

Context: ..._model(*config_and_inputs)   @require_torch class OlmoIntegrationTest(unittest.TestCase):     @slow     def test_model_...

[View in documentation](test_modeling_olmo.py_docs.md)

### `OlmoModel`

Occurrences: 4

Context: ...formers import (         OlmoForCausalLM,         OlmoModel,     )   class OlmoModelTester:     def __init__(...

[View in documentation](test_modeling_olmo.py_docs.md)

### `OlmoModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class OlmoModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_olmo.py_docs.md)

### `OlmoModelTester`

Occurrences: 2

Context: ...OlmoForCausalLM,         OlmoModel,     )   class OlmoModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_olmo.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...in, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_olmo.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch OLMo model."""  import unittest  import pytest fr...

[View in documentation](test_modeling_olmo.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (OlmoModel, OlmoForCaus...

[View in documentation](test_modeling_olmo.py_docs.md)

### `TorchExportableModuleForDecoderOnlyLM`

Occurrences: 2

Context: ... from transformers.integrations.executorch import TorchExportableModuleForDecoderOnlyLM          exportable_module = TorchExportableModul...

[View in documentation](test_modeling_olmo.py_docs.md)

### `TorchExportableModuleWithStaticCache`

Occurrences: 2

Context: ...mers.integrations.executorch import (             TorchExportableModuleWithStaticCache,         )          olmo_model = "allenai/OLMo-1B...

[View in documentation](test_modeling_olmo.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...OlmoModel,     )   class OlmoModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_olmo.py_docs.md)

### `add_eos_token`

Occurrences: 4

Context: ...          original_add_eos_token = fast_tokenizer.add_eos_token          fast_tokenizer.add_eos_token = False    ...

[View in documentation](test_modeling_olmo.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (OlmoModel, OlmoForCausalLM) if is_torch_availa...

[View in documentation](test_modeling_olmo.py_docs.md)

### `assert_close`

Occurrences: 6

Context: ..., 2.0430, 1.7055, 1.2065]])         torch.testing.assert_close(out.mean(-1), EXPECTED_MEAN, rtol=1e-2, atol=1e-2...

[View in documentation](test_modeling_olmo.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...   model.eval()         result = model(input_ids, attention_mask=input_mask)         result = model(input_ids)    ...

[View in documentation](test_modeling_olmo.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="silu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_olmo.py_docs.md)

### `attn_implementation`

Occurrences: 3

Context: ...6         cache_implementation = "static"         attn_implementation = "sdpa"         batch_size = 1         model = O...

[View in documentation](test_modeling_olmo.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ...       )         eager_generated_text = tokenizer.batch_decode(eager_generated_ids, skip_special_tokens=True)   ...

[View in documentation](test_modeling_olmo.py_docs.md)

### `batch_size`

Occurrences: 12

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_olmo.py_docs.md)

### `cache_config`

Occurrences: 1

Context: ...max_length=max_generation_length,                 cache_config={                     "batch_size": batch_size,  ...

[View in documentation](test_modeling_olmo.py_docs.md)

### `cache_implementation`

Occurrences: 5

Context: ...es GPU OOM         dtype = torch.bfloat16         cache_implementation = "static"         attn_implementation = "sdpa"  ...

[View in documentation](test_modeling_olmo.py_docs.md)

### `cache_position`

Occurrences: 1

Context: ...ype=torch.long, device=model.device),             cache_position=torch.tensor([0], dtype=torch.long, device=model....

[View in documentation](test_modeling_olmo.py_docs.md)

### `causal_mask`

Occurrences: 1

Context: ...his is because we are hitting edge cases with the causal_mask buffer     model_split_percents = [0.5, 0.7, 0.8]...

[View in documentation](test_modeling_olmo.py_docs.md)

### `choice_labels`

Occurrences: 5

Context: ...labels = None         token_labels = None         choice_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_olmo.py_docs.md)

### `config_and_inputs`

Occurrences: 4

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_olmo.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=OlmoConfig, hidden_size=37)      def test_config(...

[View in documentation](test_modeling_olmo.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...model_tester = OlmoModelTester(self)         self.config_tester = ConfigTester(self, config_class=OlmoConfig, hid...

[View in documentation](test_modeling_olmo.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ..., is_torch_available from transformers.generation.configuration_utils import GenerationConfig from transformers.models....

[View in documentation](test_modeling_olmo.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...ad_token_id=self.pad_token_id,         )      def create_and_check_model(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_olmo.py_docs.md)

### `device_map`

Occurrences: 6

Context: ...ForCausalLM.from_pretrained("allenai/OLMo-1B-hf", device_map="auto")         out = model(torch.tensor(input_id...

[View in documentation](test_modeling_olmo.py_docs.md)

### `do_sample`

Occurrences: 2

Context: ...ds, max_new_tokens=64, top_p=None, temperature=1, do_sample=False)         text = tokenizer.decode(generated_...

[View in documentation](test_modeling_olmo.py_docs.md)

### `eager_generated_ids`

Occurrences: 2

Context: ...shape[-1]          # Static Cache + eager         eager_generated_ids = model.generate(             **prompt_tokens, ma...

[View in documentation](test_modeling_olmo.py_docs.md)

### `eager_generated_text`

Occurrences: 2

Context: ...ementation=cache_implementation         )         eager_generated_text = tokenizer.batch_decode(eager_generated_ids, ski...

[View in documentation](test_modeling_olmo.py_docs.md)

### `ep_generated_ids`

Occurrences: 2

Context: ...rch.long, device=model.device),         )         ep_generated_ids = TorchExportableModuleWithStaticCache.generate( ...

[View in documentation](test_modeling_olmo.py_docs.md)

### `ep_generated_text`

Occurrences: 2

Context: ..., max_new_tokens=max_new_tokens         )         ep_generated_text = tokenizer.batch_decode(ep_generated_ids, skip_s...

[View in documentation](test_modeling_olmo.py_docs.md)

### `exportable_module`

Occurrences: 2

Context: ...rt TorchExportableModuleForDecoderOnlyLM          exportable_module = TorchExportableModuleForDecoderOnlyLM(model)   ...

[View in documentation](test_modeling_olmo.py_docs.md)

### `exported_program`

Occurrences: 3

Context: ...chExportableModuleForDecoderOnlyLM(model)         exported_program = exportable_module.export(             input_ids...

[View in documentation](test_modeling_olmo.py_docs.md)

### `fast_tokenizer`

Occurrences: 7

Context: ...s     def test_fast_special_tokens(self):         fast_tokenizer = GPTNeoXTokenizerFast.from_pretrained("allenai/O...

[View in documentation](test_modeling_olmo.py_docs.md)

### `from_pretrained`

Occurrences: 9

Context: ... 310, 2834, 338]]         model = OlmoForCausalLM.from_pretrained("allenai/OLMo-1B-hf", device_map="auto")         ...

[View in documentation](test_modeling_olmo.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ...to")          # greedy generation outputs         generated_ids = model.generate(input_ids, max_new_tokens=64, to...

[View in documentation](test_modeling_olmo.py_docs.md)

### `generation_config`

Occurrences: 1

Context: ...n_implementation=attn_implementation,             generation_config=GenerationConfig(                 use_cache=True,...

[View in documentation](test_modeling_olmo.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...h_size], self.num_choices)          config = self.get_config()          return config, input_ids, token_type_i...

[View in documentation](test_modeling_olmo.py_docs.md)

### `gpt_neox`

Occurrences: 1

Context: ...uto import AutoTokenizer from transformers.models.gpt_neox.tokenization_gpt_neox_fast import GPTNeoXTokenize...

[View in documentation](test_modeling_olmo.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="silu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_olmo.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="silu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_olmo.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_olmo.py_docs.md)

### `ids_tensor`

Occurrences: 6

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_olmo.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_olmo.py_docs.md)

### `input_ids`

Occurrences: 20

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_olmo.py_docs.md)

### `input_mask`

Occurrences: 7

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_olmo.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ...ice_labels,         ) = config_and_inputs         inputs_dict = {"input_ids": input_ids, "attention_mask": inpu...

[View in documentation](test_modeling_olmo.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="silu",         hidden_dro...

[View in documentation](test_modeling_olmo.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...type_vocab_size=self.type_vocab_size,             is_decoder=False,             initializer_range=self.initial...

[View in documentation](test_modeling_olmo.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...ort version  from transformers import OlmoConfig, is_torch_available from transformers.generation.configuration_utils ...

[View in documentation](test_modeling_olmo.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_input_mask=True,         use_to...

[View in documentation](test_modeling_olmo.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...input_ids)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_olmo.py_docs.md)

### `max_cache_len`

Occurrences: 1

Context: ...   "batch_size": batch_size,                     "max_cache_len": max_generation_length,                 },      ...

[View in documentation](test_modeling_olmo.py_docs.md)

### `max_generation_length`

Occurrences: 4

Context: ...frames.\n\nThe speed of light",         ]         max_generation_length = tokenizer(EXPECTED_TEXT_COMPLETION, return_tens...

[View in documentation](test_modeling_olmo.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...lementation=cache_implementation,                 max_length=max_generation_length,                 cache_conf...

[View in documentation](test_modeling_olmo.py_docs.md)

### `max_new_tokens`

Occurrences: 6

Context: ...        generated_ids = model.generate(input_ids, max_new_tokens=64, top_p=None, temperature=1, do_sample=False)  ...

[View in documentation](test_modeling_olmo.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_olmo.py_docs.md)

### `model_split_percents`

Occurrences: 1

Context: ...itting edge cases with the causal_mask buffer     model_split_percents = [0.5, 0.7, 0.8]      def setUp(self):         s...

[View in documentation](test_modeling_olmo.py_docs.md)

### `model_tester`

Occurrences: 3

Context: ...0.5, 0.7, 0.8]      def setUp(self):         self.model_tester = OlmoModelTester(self)         self.config_teste...

[View in documentation](test_modeling_olmo.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_olmo.py_docs.md)

### `num_choices`

Occurrences: 4

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,         pad_token_id=0,         scope=None,   ...

[View in documentation](test_modeling_olmo.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...   vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_olmo.py_docs.md)

### `num_labels`

Occurrences: 4

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,         pad_token_id=0,...

[View in documentation](test_modeling_olmo.py_docs.md)

### `olmo_model`

Occurrences: 3

Context: ...portableModuleWithStaticCache,         )          olmo_model = "allenai/OLMo-1B-hf"          tokenizer = AutoT...

[View in documentation](test_modeling_olmo.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...t_mask:             input_mask = torch.tril(torch.ones_like(input_ids).to(torch_device))          token_type_...

[View in documentation](test_modeling_olmo.py_docs.md)

### `original_add_eos_token`

Occurrences: 2

Context: ...st.from_pretrained("allenai/OLMo-1B-hf")          original_add_eos_token = fast_tokenizer.add_eos_token          fast_toke...

[View in documentation](test_modeling_olmo.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...Mo model."""  import unittest  import pytest from packaging import version  from transformers import OlmoConf...

[View in documentation](test_modeling_olmo.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...nizer = AutoTokenizer.from_pretrained(olmo_model, pad_token="</s>", padding_side="right")         EXPECTED_TE...

[View in documentation](test_modeling_olmo.py_docs.md)

### `pad_token_id`

Occurrences: 5

Context: ...     num_labels=3,         num_choices=4,         pad_token_id=0,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_olmo.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...zer.from_pretrained(olmo_model, pad_token="</s>", padding_side="right")         EXPECTED_TEXT_COMPLETION = [    ...

[View in documentation](test_modeling_olmo.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...oForCausalLM) if is_torch_available() else ()     pipeline_model_mapping = (         {             "feature-extraction": O...

[View in documentation](test_modeling_olmo.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 3

Context: ... pad_token_id         self.scope = scope      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_olmo.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...ize, self.seq_length, self.hidden_size))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_olmo.py_docs.md)

### `prompt_token_ids`

Occurrences: 4

Context: ...sors="pt", padding=True).to(model.device)         prompt_token_ids = prompt_tokens["input_ids"]         max_new_toke...

[View in documentation](test_modeling_olmo.py_docs.md)

### `prompt_tokens`

Occurrences: 3

Context: ..., the theory of relativity states that "]         prompt_tokens = tokenizer(prompts, return_tensors="pt", padding...

[View in documentation](test_modeling_olmo.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...e PyTorch OLMo model."""  import unittest  import pytest from packaging import version  from transformers ...

[View in documentation](test_modeling_olmo.py_docs.md)

### `require_tokenizers`

Occurrences: 3

Context: ...Fast from transformers.testing_utils import (     require_tokenizers,     require_torch,     slow,     torch_device, )...

[View in documentation](test_modeling_olmo.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...esting_utils import (     require_tokenizers,     require_torch,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_olmo.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...to")         input_ids = tokenizer.encode(prompt, return_tensors="pt")         model = OlmoForCausalLM.from_pretra...

[View in documentation](test_modeling_olmo.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_olmo.py_docs.md)

### `rust_tokenizer`

Occurrences: 13

Context: ...     def test_simple_encode_decode(self):         rust_tokenizer = GPTNeoXTokenizerFast.from_pretrained("allenai/O...

[View in documentation](test_modeling_olmo.py_docs.md)

### `seq_length`

Occurrences: 7

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_olmo.py_docs.md)

### `sequence_labels`

Occurrences: 5

Context: ... self.seq_length], self.type_vocab_size)          sequence_labels = None         token_labels = None         choice...

[View in documentation](test_modeling_olmo.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...  model_split_percents = [0.5, 0.7, 0.8]      def setUp(self):         self.model_tester = OlmoModelTeste...

[View in documentation](test_modeling_olmo.py_docs.md)

### `skip_special_tokens`

Occurrences: 7

Context: ...        text = tokenizer.decode(generated_ids[0], skip_special_tokens=True)         self.assertEqual(EXPECTED_TEXT_COMP...

[View in documentation](test_modeling_olmo.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...config_class=OlmoConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_olmo.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_olmo.py_docs.md)

### `test_cpu_offload`

Occurrences: 1

Context: ... )      # Need to use `0.8` instead of `0.9` for `test_cpu_offload`     # This is because we are hitting edge cases ...

[View in documentation](test_modeling_olmo.py_docs.md)

### `test_export_static_cache`

Occurrences: 1

Context: ... @pytest.mark.torch_export_test     @slow     def test_export_static_cache(self):         if version.parse(torch.__version__...

[View in documentation](test_modeling_olmo.py_docs.md)

### `test_fast_special_tokens`

Occurrences: 1

Context: ...OMPLETION, text)      @require_tokenizers     def test_fast_special_tokens(self):         fast_tokenizer = GPTNeoXTokenizerF...

[View in documentation](test_modeling_olmo.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_olmo.py_docs.md)

### `test_model_1b_logits`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_model_1b_logits(self):         input_ids = [[1, 306, 4658, 278, 6...

[View in documentation](test_modeling_olmo.py_docs.md)

### `test_model_7b_greedy_generation`

Occurrences: 1

Context: ...D_SLICE, rtol=1e-2, atol=1e-2)      @slow     def test_model_7b_greedy_generation(self):         EXPECTED_TEXT_COMPLETION = """Simp...

[View in documentation](test_modeling_olmo.py_docs.md)

### `test_model_7b_logits`

Occurrences: 1

Context: ...D_SLICE, rtol=1e-2, atol=1e-2)      @slow     def test_model_7b_logits(self):         input_ids = [[1, 306, 4658, 278, 6...

[View in documentation](test_modeling_olmo.py_docs.md)

### `test_model_7b_twin_2t_logits`

Occurrences: 1

Context: ...D_SLICE, rtol=1e-2, atol=1e-2)      @slow     def test_model_7b_twin_2t_logits(self):         input_ids = [[1, 306, 4658, 278, 6...

[View in documentation](test_modeling_olmo.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_...

[View in documentation](test_modeling_olmo.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...ommon import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_olmo.py_docs.md)

### `test_simple_encode_decode`

Occurrences: 1

Context: ...al_add_eos_token      @require_tokenizers     def test_simple_encode_decode(self):         rust_tokenizer = GPTNeoXTokenizerF...

[View in documentation](test_modeling_olmo.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_olmo.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ast import GPTNeoXTokenizerFast from transformers.testing_utils import (     require_tokenizers,     require_torc...

[View in documentation](test_modeling_olmo.py_docs.md)

### `token_labels`

Occurrences: 5

Context: ...cab_size)          sequence_labels = None         token_labels = None         choice_labels = None         if se...

[View in documentation](test_modeling_olmo.py_docs.md)

### `token_type_ids`

Occurrences: 5

Context: ...h.ones_like(input_ids).to(torch_device))          token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_olmo.py_docs.md)

### `tokenization_auto`

Occurrences: 1

Context: ...rt GenerationConfig from transformers.models.auto.tokenization_auto import AutoTokenizer from transformers.models.gpt...

[View in documentation](test_modeling_olmo.py_docs.md)

### `tokenization_gpt_neox_fast`

Occurrences: 1

Context: ...t AutoTokenizer from transformers.models.gpt_neox.tokenization_gpt_neox_fast import GPTNeoXTokenizerFast from transformers.tes...

[View in documentation](test_modeling_olmo.py_docs.md)

### `top_p`

Occurrences: 1

Context: ...ds = model.generate(input_ids, max_new_tokens=64, top_p=None, temperature=1, do_sample=False)         tex...

[View in documentation](test_modeling_olmo.py_docs.md)

### `torch`

Occurrences: 25

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         OlmoForCa...

[View in documentation](test_modeling_olmo.py_docs.md)

### `torch_device`

Occurrences: 4

Context: ...uire_tokenizers,     require_torch,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_olmo.py_docs.md)

### `torch_export_test`

Occurrences: 1

Context: ...izer.encode(" Hello"), [24387])      @pytest.mark.torch_export_test     @slow     def test_export_static_cache(self):...

[View in documentation](test_modeling_olmo.py_docs.md)

### `transformers`

Occurrences: 8

Context: ...import pytest from packaging import version  from transformers import OlmoConfig, is_torch_available from transf...

[View in documentation](test_modeling_olmo.py_docs.md)

### `transformers.generation.configuration_utils`

Occurrences: 1

Context: ...ormers import OlmoConfig, is_torch_available from transformers.generation.configuration_utils import GenerationConfig from transformers.models....

[View in documentation](test_modeling_olmo.py_docs.md)

### `transformers.integrations.executorch`

Occurrences: 2

Context: ...est requires torch >= 2.4 to run.")          from transformers.integrations.executorch import (             TorchExportableModuleWithSta...

[View in documentation](test_modeling_olmo.py_docs.md)

### `transformers.models.auto.tokenization_auto`

Occurrences: 1

Context: ....configuration_utils import GenerationConfig from transformers.models.auto.tokenization_auto import AutoTokenizer from transformers.models.gpt...

[View in documentation](test_modeling_olmo.py_docs.md)

### `transformers.models.gpt_neox.tokenization_gpt_neox_fast`

Occurrences: 1

Context: ....auto.tokenization_auto import AutoTokenizer from transformers.models.gpt_neox.tokenization_gpt_neox_fast import GPTNeoXTokenizerFast from transformers.tes...

[View in documentation](test_modeling_olmo.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...on_gpt_neox_fast import GPTNeoXTokenizerFast from transformers.testing_utils import (     require_tokenizers,     require_torc...

[View in documentation](test_modeling_olmo.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_olmo.py_docs.md)

### `type_vocab_size`

Occurrences: 6

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_olmo.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ting suite for the PyTorch OLMo model."""  import unittest  import pytest from packaging import version  fro...

[View in documentation](test_modeling_olmo.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...neration_config=GenerationConfig(                 use_cache=True,                 cache_implementation=cache_...

[View in documentation](test_modeling_olmo.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_token_type_ids=False,         u...

[View in documentation](test_modeling_olmo.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...k=True,         use_token_type_ids=False,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_olmo.py_docs.md)

### `use_token_type_ids`

Occurrences: 4

Context: ...aining=True,         use_input_mask=True,         use_token_type_ids=False,         use_labels=True,         vocab_siz...

[View in documentation](test_modeling_olmo.py_docs.md)

### `version`

Occurrences: 3

Context: ...ort unittest  import pytest from packaging import version  from transformers import OlmoConfig, is_torch_av...

[View in documentation](test_modeling_olmo.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ..._type_ids=False,         use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_olmo.py_docs.md)

