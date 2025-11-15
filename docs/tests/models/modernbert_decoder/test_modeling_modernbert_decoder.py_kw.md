# Keywords: test_modeling_modernbert_decoder.py

**File**: `tests/models/modernbert_decoder/test_modeling_modernbert_decoder.py`
**Keywords extracted**: 100

---

## Keyword Index

### `AssertionError`

Occurrences: 6

Context: ...riginal_sin_short)         with self.assertRaises(AssertionError):             torch.testing.assert_close(ntk_cos_...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `AutoTokenizer`

Occurrences: 6

Context: ...ackaging import version  from transformers import AutoTokenizer, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `CausalLMModelTest`

Occurrences: 2

Context: ... torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   if is_torch_available():  ...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `ModernBertDecoder`

Occurrences: 2

Context: ...aling types on the model RoPE layer."""         # ModernBertDecoder has different RoPE configs per layer type        ...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `ModernBertDecoderForSequenceClassification`

Occurrences: 3

Context: ...t (         ModernBertDecoderForCausalLM,         ModernBertDecoderForSequenceClassification,         ModernBertDecoderModel,     )   class Mo...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `ModernBertDecoderIntegrationTest`

Occurrences: 1

Context: ..., original_sin_long)   @slow @require_torch class ModernBertDecoderIntegrationTest(unittest.TestCase):     def test_inference_causal...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `ModernBertDecoderModel`

Occurrences: 3

Context: ...dernBertDecoderForSequenceClassification,         ModernBertDecoderModel,     )   class ModernBertDecoderModelTester(Causa...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `ModernBertDecoderModelTest`

Occurrences: 1

Context: ...s = ModernBertDecoderModel   @require_torch class ModernBertDecoderModelTest(CausalLMModelTest, unittest.TestCase):     model_...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `ModernBertDecoderModelTester`

Occurrences: 2

Context: ...on,         ModernBertDecoderModel,     )   class ModernBertDecoderModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...nBertDecoderModelTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = ModernBertDecoderModel...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `assert_close`

Occurrences: 18

Context: ...r_type="sliding_attention")         torch.testing.assert_close(original_cos_short, original_cos_long[:, :short_i...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `attn_implementation`

Occurrences: 5

Context: ...CausalLM.from_pretrained("blab-jhu/test-32m-dec", attn_implementation="eager")         tokenizer = AutoTokenizer.from_p...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `base_model`

Occurrences: 2

Context: ...# named location of the RoPE layer class.         base_model = self.model_tester.base_model_class(config)     ...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `base_model_class`

Occurrences: 2

Context: ...odelTester):     if is_torch_available():         base_model_class = ModernBertDecoderModel   @require_torch class M...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ... do_sample=False)         output_text = tokenizer.batch_decode(outputs, skip_special_tokens=True)          # Che...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ...k output shape         expected_shape = (1, 2)  # batch_size=1, num_labels=2         self.assertEqual(outputs....

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...ire_torch,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   i...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `do_sample`

Occurrences: 2

Context: ...uts = model.generate(**inputs, max_new_tokens=10, do_sample=False)         output_text = tokenizer.batch_deco...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `expected_shape`

Occurrences: 6

Context: ...:             output = model(**inputs)[0]         expected_shape = torch.Size((1, 6, model.config.vocab_size))    ...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `expected_slice`

Occurrences: 4

Context: ... # compare the actual values for a slice.         expected_slice = torch.tensor(             [[[-8.0183, -7.1578, ...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `from`

Occurrences: 6

Context: ...# limitations under the License. import unittest  from packaging import version  from transformers impor...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `from_pretrained`

Occurrences: 10

Context: ....")          model = ModernBertDecoderForCausalLM.from_pretrained("blab-jhu/test-32m-dec", attn_implementation="eag...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `full_attention`

Occurrences: 4

Context: ..._parameters = {"sliding_attention": rope_params, "full_attention": rope_params}         original_rope = rope_class...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `global_rotary_emb`

Occurrences: 1

Context: ...   "rotary_emb",  # most common case             "global_rotary_emb",             "local_rotary_emb",         ]      ...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...  expected_shape = torch.Size((1, 6, model.config.hidden_size))         self.assertEqual(output.shape, expected...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...     self.assertGreater(outputs.shape[1], inputs["input_ids"].shape[1])      def test_sequence_classification...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `inv_freq`

Occurrences: 1

Context: ... increase         # with scaling_factor (or that `inv_freq` decreases)         rope_params = {"rope_type": "...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ... version  from transformers import AutoTokenizer, is_torch_available from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `layer_type`

Occurrences: 8

Context: ..._sin_short = original_rope(x, position_ids_short, layer_type="sliding_attention")         original_cos_long, o...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `linear_cos_long`

Occurrences: 3

Context: ...ds_short, layer_type="sliding_attention")         linear_cos_long, linear_sin_long = linear_scaling_rope(x, positio...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `linear_cos_short`

Occurrences: 2

Context: ...ope_class(config=config).to(torch_device)         linear_cos_short, linear_sin_short = linear_scaling_rope(x, positi...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `linear_scaling_rope`

Occurrences: 3

Context: ...pe_params, "full_attention": rope_params}         linear_scaling_rope = rope_class(config=config).to(torch_device)     ...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `linear_sin_long`

Occurrences: 3

Context: ...ype="sliding_attention")         linear_cos_long, linear_sin_long = linear_scaling_rope(x, position_ids_long, layer...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `linear_sin_short`

Occurrences: 2

Context: ...onfig).to(torch_device)         linear_cos_short, linear_sin_short = linear_scaling_rope(x, position_ids_short, laye...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `local_rotary_emb`

Occurrences: 1

Context: ...ase             "global_rotary_emb",             "local_rotary_emb",         ]         for name, module in base_mode...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `long_input`

Occurrences: 2

Context: ...er input to test sliding window attention         long_input = "This is a test. " * 50  # Repeat to make it lo...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `long_input_length`

Occurrences: 3

Context: ...ctor = 10         short_input_length = 10         long_input_length = int(config.max_position_embeddings * 1.5)      ...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...long_input, return_tensors="pt", truncation=True, max_length=512)          outputs = model.generate(**inputs, ...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ...="pt")         outputs = model.generate(**inputs, max_new_tokens=10, do_sample=False)         output_text = tokeni...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...ength = 10         long_input_length = int(config.max_position_embeddings * 1.5)          # Inputs         x = torch.randn(...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `model_tester`

Occurrences: 2

Context: ...E configs per layer type         config, _ = self.model_tester.prepare_config_and_inputs_for_common()          #...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ...elTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = ModernBertDecoderModelTester      def test_mode...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `named_modules`

Occurrences: 2

Context: ...oPE layer class from the base model class. Uses `.named_modules()` to avoid hardcoding the         # named locati...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `new_position`

Occurrences: 4

Context: ..._sin_long[:, :short_input_length, :])         for new_position in range(0, long_input_length, scaling_factor):  ...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...ital of", return_tensors="pt")         with torch.no_grad():             output = model(**inputs)[0]       ...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `ntk_cos_long`

Occurrences: 2

Context: ...ds_short, layer_type="sliding_attention")         ntk_cos_long, ntk_sin_long = ntk_scaling_rope(x, position_ids_...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `ntk_cos_short`

Occurrences: 2

Context: ...ope_class(config=config).to(torch_device)         ntk_cos_short, ntk_sin_short = ntk_scaling_rope(x, position_ids...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `ntk_scaling_rope`

Occurrences: 4

Context: ...pe_params, "full_attention": rope_params}         ntk_scaling_rope = rope_class(config=config).to(torch_device)     ...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `ntk_sin_long`

Occurrences: 2

Context: ...r_type="sliding_attention")         ntk_cos_long, ntk_sin_long = ntk_scaling_rope(x, position_ids_long, layer_ty...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `ntk_sin_short`

Occurrences: 2

Context: ...g=config).to(torch_device)         ntk_cos_short, ntk_sin_short = ntk_scaling_rope(x, position_ids_short, layer_t...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `num_labels`

Occurrences: 2

Context: ..._pretrained(             "blab-jhu/test-32m-dec", num_labels=2, attn_implementation="eager"         )         ...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `original_cos_long`

Occurrences: 5

Context: ...ds_short, layer_type="sliding_attention")         original_cos_long, original_sin_long = original_rope(x, position_id...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `original_cos_short`

Occurrences: 4

Context: ...ope_class(config=config).to(torch_device)         original_cos_short, original_sin_short = original_rope(x, position_i...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `original_position`

Occurrences: 3

Context: ..., long_input_length, scaling_factor):             original_position = int(new_position // scaling_factor)            ...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `original_rope`

Occurrences: 4

Context: ...pe_params, "full_attention": rope_params}         original_rope = rope_class(config=config).to(torch_device)     ...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `original_sin_long`

Occurrences: 5

Context: ...e="sliding_attention")         original_cos_long, original_sin_long = original_rope(x, position_ids_long, layer_type=...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `original_sin_short`

Occurrences: 4

Context: ...fig).to(torch_device)         original_cos_short, original_sin_short = original_rope(x, position_ids_short, layer_type...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `output_text`

Occurrences: 3

Context: ...puts, max_new_tokens=10, do_sample=False)         output_text = tokenizer.batch_decode(outputs, skip_special_to...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `outputs_with_loss`

Occurrences: 3

Context: ...labels         labels = torch.tensor([1])         outputs_with_loss = model(**inputs, labels=labels)          # Check...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...itations under the License. import unittest  from packaging import version  from transformers import AutoToke...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `pos_emb`

Occurrences: 1

Context: ...        possible_rope_attributes = [             "pos_emb",             "rotary_emb",  # most common case  ...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `position_ids_long`

Occurrences: 7

Context: ...s_short = position_ids_short.unsqueeze(0)         position_ids_long = torch.arange(long_input_length, dtype=torch.lon...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `position_ids_short`

Occurrences: 7

Context: ...clusively to get the dtype and the device         position_ids_short = torch.arange(short_input_length, dtype=torch.lo...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `possible_rope_attributes`

Occurrences: 2

Context: ...elf.model_tester.base_model_class(config)         possible_rope_attributes = [             "pos_emb",             "rotary_em...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `potential_name`

Occurrences: 2

Context: ...in base_model.named_modules():             if any(potential_name in name for potential_name in possible_rope_attri...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ... layer type         config, _ = self.model_tester.prepare_config_and_inputs_for_common()          # Retrieves the RoPE layer class from ...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...able from transformers.testing_utils import (     require_torch,     slow,     torch_device, )  from ...causal_lm...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...    inputs = tokenizer("Paris is the capital of", return_tensors="pt")         with torch.no_grad():             o...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `rope_class`

Occurrences: 5

Context: ...ame in possible_rope_attributes):                 rope_class = type(module)                 break          sca...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `rope_parameters`

Occurrences: 4

Context: ..."default", "rope_theta": 10_000.0}         config.rope_parameters = {"sliding_attention": rope_params, "full_attent...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `rope_params`

Occurrences: 12

Context: ...(0)          # Sanity check original RoPE         rope_params = {"rope_type": "default", "rope_theta": 10_000.0...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `rope_theta`

Occurrences: 4

Context: ...E         rope_params = {"rope_type": "default", "rope_theta": 10_000.0}         config.rope_parameters = {"sl...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...anity check original RoPE         rope_params = {"rope_type": "default", "rope_theta": 10_000.0}         conf...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `rotary_emb`

Occurrences: 1

Context: ...ttributes = [             "pos_emb",             "rotary_emb",  # most common case             "global_rotary_...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `scaling_factor`

Occurrences: 8

Context: ...ass = type(module)                 break          scaling_factor = 10         short_input_length = 10         long...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `short_input_length`

Occurrences: 8

Context: ...       break          scaling_factor = 10         short_input_length = 10         long_input_length = int(config.max_p...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...    output_text = tokenizer.batch_decode(outputs, skip_special_tokens=True)          # Check that we got some reasonabl...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `sliding_attention`

Occurrences: 12

Context: ...ta": 10_000.0}         config.rope_parameters = {"sliding_attention": rope_params, "full_attention": rope_params}    ...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `sliding_attention_inv_freq`

Occurrences: 2

Context: ...   self.assertTrue(             (ntk_scaling_rope.sliding_attention_inv_freq <= original_rope.sliding_attention_inv_freq).all(...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `test_generation`

Occurrences: 1

Context: ...], expected_slice, rtol=1e-4, atol=1e-4)      def test_generation(self):         if version.parse(torch.__version__...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `test_inference_causal_lm`

Occurrences: 1

Context: ...ecoderIntegrationTest(unittest.TestCase):     def test_inference_causal_lm(self):         if version.parse(torch.__version__...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `test_inference_no_head`

Occurrences: 1

Context: ...], expected_slice, rtol=1e-4, atol=1e-4)      def test_inference_no_head(self):         if version.parse(torch.__version__...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `test_model_rope_scaling_frequencies`

Occurrences: 1

Context: ...ter_class = ModernBertDecoderModelTester      def test_model_rope_scaling_frequencies(self):         """Tests the frequency properties ...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `test_sequence_classification`

Occurrences: 1

Context: ....shape[1], inputs["input_ids"].shape[1])      def test_sequence_classification(self):         """         Test that ModernBertDe...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `test_sliding_window_long_context`

Occurrences: 1

Context: ..._text[0]) > len("The weather today is"))      def test_sliding_window_long_context(self):         """         Test that ModernBertDe...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...toTokenizer, is_torch_available from transformers.testing_utils import (     require_torch,     slow,     torch_d...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `torch`

Occurrences: 43

Context: ...ModelTester   if is_torch_available():     import torch      from transformers import (         ModernBer...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `torch_device`

Occurrences: 8

Context: ...g_utils import (     require_torch,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModel...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...ort unittest  from packaging import version  from transformers import AutoTokenizer, is_torch_available from tra...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ers import AutoTokenizer, is_torch_available from transformers.testing_utils import (     require_torch,     slow,     torch_d...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...sions and # limitations under the License. import unittest  from packaging import version  from transformers...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `version`

Occurrences: 11

Context: ...e License. import unittest  from packaging import version  from transformers import AutoTokenizer, is_torch...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...  expected_shape = torch.Size((1, 6, model.config.vocab_size))         self.assertEqual(output.shape, expected...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `yarn_cos_long`

Occurrences: 3

Context: ...ds_short, layer_type="sliding_attention")         yarn_cos_long, yarn_sin_long = yarn_scaling_rope(x, position_id...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `yarn_cos_short`

Occurrences: 3

Context: ...ope_class(config=config).to(torch_device)         yarn_cos_short, yarn_sin_short = yarn_scaling_rope(x, position_i...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `yarn_scaling_rope`

Occurrences: 3

Context: ...pe_params, "full_attention": rope_params}         yarn_scaling_rope = rope_class(config=config).to(torch_device)     ...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `yarn_sin_long`

Occurrences: 3

Context: ..._type="sliding_attention")         yarn_cos_long, yarn_sin_long = yarn_scaling_rope(x, position_ids_long, layer_t...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

### `yarn_sin_short`

Occurrences: 3

Context: ...=config).to(torch_device)         yarn_cos_short, yarn_sin_short = yarn_scaling_rope(x, position_ids_short, layer_...

[View in documentation](test_modeling_modernbert_decoder.py_docs.md)

