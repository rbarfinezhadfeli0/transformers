# Keywords: test_processing_janus.py

**File**: `tests/models/janus/test_processing_janus.py`
**Keywords extracted**: 66

---

## Keyword Index

### `AutoProcessor`

Occurrences: 3

Context: ...est  import numpy as np  from transformers import AutoProcessor, AutoTokenizer, JanusProcessor  from ...test_proc...

[View in documentation](test_processing_janus.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...py as np  from transformers import AutoProcessor, AutoTokenizer, JanusProcessor  from ...test_processing_common i...

[View in documentation](test_processing_janus.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_processing_janus.py_docs.md)

### `JanusProcessor`

Occurrences: 2

Context: ...transformers import AutoProcessor, AutoTokenizer, JanusProcessor  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_janus.py_docs.md)

### `JanusProcessorTest`

Occurrences: 1

Context: ...t ProcessorTesterMixin, url_to_local_path   class JanusProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_janus.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ...sProcessor  from ...test_processing_common import ProcessorTesterMixin, url_to_local_path   class JanusProcessorTest(Pro...

[View in documentation](test_processing_janus.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Janus model."""  import tempfile import unittest ...

[View in documentation](test_processing_janus.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...JanusProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = JanusProcessor      def s...

[View in documentation](test_processing_janus.py_docs.md)

### `add_generation_prompt`

Occurrences: 16

Context: ..._prompt = processor.apply_chat_template(messages, add_generation_prompt=True)         self.assertEqual(formatted_prompt, ...

[View in documentation](test_processing_janus.py_docs.md)

### `apply_chat_template`

Occurrences: 17

Context: ...istant|>:"]          formatted_prompt = processor.apply_chat_template(messages, add_generation_prompt=True)         sel...

[View in documentation](test_processing_janus.py_docs.md)

### `attention_mask`

Occurrences: 5

Context: ...rtListEqual(list(out_dict.keys()), ["input_ids", "attention_mask"])          # Now test the ability to return dict...

[View in documentation](test_processing_janus.py_docs.md)

### `batched_messages`

Occurrences: 10

Context: ... 1: Simple single image per message batch         batched_messages = [             [                 {              ...

[View in documentation](test_processing_janus.py_docs.md)

### `begin_of_image`

Occurrences: 1

Context: ..."<image_placeholder>",             "boi_token": "<begin_of_image>",             "eoi_token": "<end_of_image>",    ...

[View in documentation](test_processing_janus.py_docs.md)

### `boi_token`

Occurrences: 1

Context: ...image_token": "<image_placeholder>",             "boi_token": "<begin_of_image>",             "eoi_token": "<...

[View in documentation](test_processing_janus.py_docs.md)

### `chat_template`

Occurrences: 3

Context: ...essor = self.get_processor()         if processor.chat_template is None:             self.skipTest("Processor has...

[View in documentation](test_processing_janus.py_docs.md)

### `correct_prompt`

Occurrences: 11

Context: ...              },             ]         ]          correct_prompt = ["<|User|>: What is shown in this image?\n<imag...

[View in documentation](test_processing_janus.py_docs.md)

### `correct_prompts`

Occurrences: 6

Context: ...             },             ],         ]          correct_prompts = [             "<|User|>: What is shown in this ...

[View in documentation](test_processing_janus.py_docs.md)

### `do_pad`

Occurrences: 1

Context: ...xt=input_str, images=orig_image, do_resize=False, do_pad=False, return_tensors="np")         normalized_im...

[View in documentation](test_processing_janus.py_docs.md)

### `do_rescale`

Occurrences: 1

Context: ...e=True,             return_dict=True,             do_rescale=True,             rescale_factor=-1.0,           ...

[View in documentation](test_processing_janus.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ...ts = processor(text=input_str, images=orig_image, do_resize=False, do_pad=False, return_tensors="np")        ...

[View in documentation](test_processing_janus.py_docs.md)

### `end_of_image`

Occurrences: 1

Context: ...": "<begin_of_image>",             "eoi_token": "<end_of_image>",         }          processor = self.processor_...

[View in documentation](test_processing_janus.py_docs.md)

### `eoi_token`

Occurrences: 1

Context: ...    "boi_token": "<begin_of_image>",             "eoi_token": "<end_of_image>",         }          processor ...

[View in documentation](test_processing_janus.py_docs.md)

### `extra_special_tokens`

Occurrences: 1

Context: ...   "deepseek-community/Janus-Pro-1B",             extra_special_tokens=special_image_tokens,             **self.prepare_...

[View in documentation](test_processing_janus.py_docs.md)

### `formatted_prompt`

Occurrences: 12

Context: ...n<image_placeholder>\n\n<|Assistant|>:"]          formatted_prompt = processor.apply_chat_template(messages, add_gen...

[View in documentation](test_processing_janus.py_docs.md)

### `formatted_prompt_tokenized`

Occurrences: 4

Context: ...0 because the output is already 51 tokens         formatted_prompt_tokenized = processor.apply_chat_template(             mess...

[View in documentation](test_processing_janus.py_docs.md)

### `formatted_prompts`

Occurrences: 6

Context: ...aceholder>\n\n<|Assistant|>:",         ]          formatted_prompts = processor.apply_chat_template(batched_messages,...

[View in documentation](test_processing_janus.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...      }          processor = self.processor_class.from_pretrained(             "deepseek-community/Janus-Pro-1B",  ...

[View in documentation](test_processing_janus.py_docs.md)

### `get_image_processor`

Occurrences: 1

Context: ...om_pretrained(self.tmpdirname, **kwargs)      def get_image_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_janus.py_docs.md)

### `get_processor`

Occurrences: 4

Context: ...lf.tmpdirname, **kwargs).image_processor      def get_processor(self):         return AutoProcessor.from_pretrain...

[View in documentation](test_processing_janus.py_docs.md)

### `get_tokenizer`

Occurrences: 1

Context: ...ocessor.save_pretrained(self.tmpdirname)      def get_tokenizer(self, **kwargs):         return AutoTokenizer.fro...

[View in documentation](test_processing_janus.py_docs.md)

### `image_placeholder`

Occurrences: 21

Context: ...ial_image_tokens = {             "image_token": "<image_placeholder>",             "boi_token": "<begin_of_image>",  ...

[View in documentation](test_processing_janus.py_docs.md)

### `image_processor`

Occurrences: 1

Context: ...cessor.from_pretrained(self.tmpdirname, **kwargs).image_processor      def get_processor(self):         return Auto...

[View in documentation](test_processing_janus.py_docs.md)

### `image_token`

Occurrences: 1

Context: ...p()         special_image_tokens = {             "image_token": "<image_placeholder>",             "boi_token":...

[View in documentation](test_processing_janus.py_docs.md)

### `images_input_name`

Occurrences: 5

Context: ...e, return_dict=True)         self.assertTrue(self.images_input_name in out_dict)         # should always have input_i...

[View in documentation](test_processing_janus.py_docs.md)

### `input_ids`

Occurrences: 5

Context: ...    self.assertListEqual(list(out_dict.keys()), ["input_ids", "attention_mask"])          # Now test the abil...

[View in documentation](test_processing_janus.py_docs.md)

### `input_str`

Occurrences: 2

Context: ....processor_class(**processor_components)          input_str = "lower newer"         orig_image_input = self.p...

[View in documentation](test_processing_janus.py_docs.md)

### `max_length`

Occurrences: 5

Context: ...        ]         ]          # Test 1: Padding to max_length         # PS: we have to override the parent max_...

[View in documentation](test_processing_janus.py_docs.md)

### `normalized_image_input`

Occurrences: 2

Context: ...False, do_pad=False, return_tensors="np")         normalized_image_input = inputs.pixel_values         unnormalized_images...

[View in documentation](test_processing_janus.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...odel."""  import tempfile import unittest  import numpy as np  from transformers import AutoProcessor, Au...

[View in documentation](test_processing_janus.py_docs.md)

### `orig_image`

Occurrences: 3

Context: ...image_input = self.prepare_image_inputs()         orig_image = np.array(orig_image_input).transpose(2, 0, 1)  ...

[View in documentation](test_processing_janus.py_docs.md)

### `orig_image_input`

Occurrences: 2

Context: ...nents)          input_str = "lower newer"         orig_image_input = self.prepare_image_inputs()         orig_image ...

[View in documentation](test_processing_janus.py_docs.md)

### `out_dict`

Occurrences: 16

Context: ...          # Checking the output dict keys         out_dict = processor.apply_chat_template(messages, add_gen...

[View in documentation](test_processing_janus.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...ors="np")         normalized_image_input = inputs.pixel_values         unnormalized_images = processor.postproce...

[View in documentation](test_processing_janus.py_docs.md)

### `prepare_components`

Occurrences: 1

Context: ...rocess(self):         processor_components = self.prepare_components()         processor = self.processor_class(**proc...

[View in documentation](test_processing_janus.py_docs.md)

### `prepare_image_inputs`

Occurrences: 1

Context: ...r = "lower newer"         orig_image_input = self.prepare_image_inputs()         orig_image = np.array(orig_image_input)...

[View in documentation](test_processing_janus.py_docs.md)

### `prepare_processor_dict`

Occurrences: 1

Context: ...l_tokens=special_image_tokens,             **self.prepare_processor_dict(),         )         # Set the processor to use t...

[View in documentation](test_processing_janus.py_docs.md)

### `processor_class`

Occurrences: 3

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = JanusProcessor      def setUp(self):         se...

[View in documentation](test_processing_janus.py_docs.md)

### `processor_components`

Occurrences: 2

Context: ...    def test_processor_postprocess(self):         processor_components = self.prepare_components()         processor = s...

[View in documentation](test_processing_janus.py_docs.md)

### `rescale_factor`

Occurrences: 1

Context: ...ct=True,             do_rescale=True,             rescale_factor=-1.0,             return_tensors="np",         ) ...

[View in documentation](test_processing_janus.py_docs.md)

### `return_dict`

Occurrences: 5

Context: ...sages, add_generation_prompt=True, tokenize=True, return_dict=True)         self.assertListEqual(list(out_dict....

[View in documentation](test_processing_janus.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...rue,             rescale_factor=-1.0,             return_tensors="np",         )         self.assertLessEqual(out_...

[View in documentation](test_processing_janus.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...e_default_system_prompt = False         processor.save_pretrained(self.tmpdirname)      def get_tokenizer(self, **k...

[View in documentation](test_processing_janus.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...e):     processor_class = JanusProcessor      def setUp(self):         self.tmpdirname = tempfile.mkdtemp...

[View in documentation](test_processing_janus.py_docs.md)

### `special_image_tokens`

Occurrences: 2

Context: ...     self.tmpdirname = tempfile.mkdtemp()         special_image_tokens = {             "image_token": "<image_placeholde...

[View in documentation](test_processing_janus.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...ing suite for the PyTorch Janus model."""  import tempfile import unittest  import numpy as np  from transfo...

[View in documentation](test_processing_janus.py_docs.md)

### `test_chat_template_accepts_processing_kwargs`

Occurrences: 1

Context: ...qual(formatted_prompts, correct_prompts)      def test_chat_template_accepts_processing_kwargs(self):         """Tests that the chat template co...

[View in documentation](test_processing_janus.py_docs.md)

### `test_chat_template_batched`

Occurrences: 1

Context: ...tEqual(formatted_prompt, correct_prompt)      def test_chat_template_batched(self):         """         Tests that the chat te...

[View in documentation](test_processing_janus.py_docs.md)

### `test_chat_template_single`

Occurrences: 1

Context: ...ocessor.from_pretrained(self.tmpdirname)      def test_chat_template_single(self):         """         Tests that the chat te...

[View in documentation](test_processing_janus.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...Processor, AutoTokenizer, JanusProcessor  from ...test_processing_common import ProcessorTesterMixin, url_to_local_path   ...

[View in documentation](test_processing_janus.py_docs.md)

### `test_processor_postprocess`

Occurrences: 1

Context: ...self.images_input_name][0][0].mean(), 0)      def test_processor_postprocess(self):         processor_components = self.prepar...

[View in documentation](test_processing_janus.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...empfile import unittest  import numpy as np  from transformers import AutoProcessor, AutoTokenizer, JanusProcess...

[View in documentation](test_processing_janus.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...e PyTorch Janus model."""  import tempfile import unittest  import numpy as np  from transformers import Aut...

[View in documentation](test_processing_janus.py_docs.md)

### `unnormalized_images`

Occurrences: 2

Context: ...malized_image_input = inputs.pixel_values         unnormalized_images = processor.postprocess(normalized_image_input, r...

[View in documentation](test_processing_janus.py_docs.md)

### `url_to_local_path`

Occurrences: 5

Context: ...st_processing_common import ProcessorTesterMixin, url_to_local_path   class JanusProcessorTest(ProcessorTesterMixin, ...

[View in documentation](test_processing_janus.py_docs.md)

### `use_default_system_prompt`

Occurrences: 1

Context: ...he test irrespective of inputs.         processor.use_default_system_prompt = False         processor.save_pretrained(self.tm...

[View in documentation](test_processing_janus.py_docs.md)

