# Keywords: test_pipelines_text_generation.py

**File**: `tests/pipelines/test_pipelines_text_generation.py`
**Keywords extracted**: 101

---

## Keyword Index

### `AssertionError`

Occurrences: 2

Context: ...:             with self.assertRaises((ValueError, AssertionError)):                 outputs = text_generator("", a...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `CaptureLogger`

Occurrences: 4

Context: ...e, ) from transformers.testing_utils import (     CaptureLogger,     is_pipeline_test,     require_accelerate,   ...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `Dataset`

Occurrences: 2

Context: ...et_pt(self):         from torch.utils.data import Dataset          from transformers.pipelines.pt_utils imp...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `IndexError`

Occurrences: 1

Context: ...            with self.assertRaises((RuntimeError, IndexError, ValueError, AssertionError)):                   ...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `KeyDataset`

Occurrences: 2

Context: ...      from transformers.pipelines.pt_utils import KeyDataset          class MyDataset(Dataset):             da...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `MyDataset`

Occurrences: 2

Context: ...pelines.pt_utils import KeyDataset          class MyDataset(Dataset):             data = [                 [ ...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `PipelineIterator`

Occurrences: 2

Context: ...      from transformers.pipelines.pt_utils import PipelineIterator          text_generator = pipeline(             t...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ...== "cpu":                 with self.assertRaises((RuntimeError, IndexError, ValueError, AssertionError)):       ...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ..._torch class TextGenerationPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR_CAUSAL_LM_MAPPING...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `TextGenerationPipeline`

Occurrences: 2

Context: ...ers import (     MODEL_FOR_CAUSAL_LM_MAPPING,     TextGenerationPipeline,     logging,     pipeline, ) from transformers.t...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `TextGenerationPipelineTests`

Occurrences: 1

Context: ...port ANY   @is_pipeline_test @require_torch class TextGenerationPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `ValueError`

Occurrences: 7

Context: ... ],             )          with self.assertRaises(ValueError):             outputs = text_generator("test", re...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `__getitem__`

Occurrences: 1

Context: ...(self):                 return 1              def __getitem__(self, i):                 return {"text": self.da...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `__len__`

Occurrences: 1

Context: ...                ],             ]              def __len__(self):                 return 1              def ...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...r)):                 outputs = text_generator("", add_special_tokens=False)          # We don't care about infinite ra...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `apply_chat_template`

Occurrences: 2

Context: ....tokenizer          with patch.object(tokenizer, "apply_chat_template", wraps=tokenizer.apply_chat_template) as mock:  ...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `assistant_model`

Occurrences: 1

Context: ...  pipe = pipeline("text-generation", model=model, assistant_model=model, max_new_tokens=2)          # We can run th...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ...at !", "Something else"], num_return_sequences=2, batch_size=2, do_sample=True             )             self....

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ...        if (             text_generator.tokenizer.bos_token_id is not None             or "Pegasus" in tokenizer...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `call_args`

Occurrences: 1

Context: ...ck.call_count, 0)             kw_call_args = mock.call_args[1]             self.assertIn("enable_thinking", k...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `call_count`

Occurrences: 1

Context: ...king": True})             self.assertGreater(mock.call_count, 0)             kw_call_args = mock.call_args[1] ...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `continue_final_message`

Occurrences: 1

Context: ...erator(chat1, do_sample=False, max_new_tokens=10, continue_final_message=True)          # Assert that we continued the las...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `data`

Occurrences: 6

Context: ...l_with_dataset_pt(self):         from torch.utils.data import Dataset          from transformers.pipelin...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `device_map`

Occurrences: 4

Context: ...ng/tiny-random-bloom",             model_kwargs={"device_map": "auto", "dtype": torch.bfloat16},             m...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `do_sample`

Occurrences: 25

Context: ...    max_new_tokens=10,         )         # Using `do_sample=False` to force deterministic output         outp...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `enable_thinking`

Occurrences: 3

Context: ...   text_generator(chat, tokenizer_encode_kwargs={"enable_thinking": True})             self.assertGreater(mock.call...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `end_of_turn`

Occurrences: 2

Context: ...s=20, do_sample=False)         self.assertNotIn("<end_of_turn>", str(output[0]["generated_text"]))          # f...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `expected_chat`

Occurrences: 2

Context: ... do_sample=False, max_new_tokens=10):             expected_chat = dataset.data[0] + [                 {          ...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: ...nizer=None,         image_processor=None,         feature_extractor=None,         processor=None,         dtype="floa...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `first_word`

Occurrences: 2

Context: ...ct",             "properties": {                 "first_word": {"type": "string", "x-regex": r"^\s*([a-zA-Z]+)...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `generate_kwargs`

Occurrences: 1

Context: ...tRaises(ValueError):             _ = pipe(prompt, generate_kwargs={"num_beams": 2})      @require_torch     def tes...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `generated_text`

Occurrences: 38

Context: ...ample=False)         self.assertEqual(outputs, [{"generated_text": "This is a testкт MéxicoWSAnimImportдели pip le...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `generated_token_ids`

Occurrences: 2

Context: ...         outputs,             [                 {"generated_token_ids": ANY(list)},                 {"generated_token_i...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...gpt2", max_new_tokens=5)         logger = logging.get_logger("transformers.generation.utils")         logger_m...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `get_test_pipeline`

Occurrences: 1

Context: ...rd": "factors", "last_word": "factors"})      def get_test_pipeline(         self,         model,         tokenizer=N...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `handle_long_generation`

Occurrences: 2

Context: ... outputs = text_generator("This is a test" * 500, handle_long_generation="hole", max_new_tokens=5)             # Hole stra...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `im_end`

Occurrences: 2

Context: ...inued the last message and there isn't a sneaky <|im_end|>         self.assertEqual(             outputs, ...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...f,         model,         tokenizer=None,         image_processor=None,         feature_extractor=None,         pro...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `is_pipeline_test`

Occurrences: 2

Context: ...ers.testing_utils import (     CaptureLogger,     is_pipeline_test,     require_accelerate,     require_torch,     r...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `key_dataset`

Occurrences: 2

Context: ...         )          dataset = MyDataset()         key_dataset = KeyDataset(dataset, "text")          for output...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `kw_call_args`

Occurrences: 3

Context: ...elf.assertGreater(mock.call_count, 0)             kw_call_args = mock.call_args[1]             self.assertIn("en...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `last_word`

Occurrences: 2

Context: ... "x-regex": r"^\s*([a-zA-Z]+)"},                 "last_word": {"type": "string", "x-regex": r"([a-zA-Z]+)\s*$...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...se,         )         self.assertEqual(pipe.model.lm_head.weight.dtype, torch.bfloat16)         out = pipe(...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `logger_msg`

Occurrences: 4

Context: ...t_logger("transformers.generation.utils")         logger_msg = "Both `max_new_tokens`"  # The beginning of the...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...er) as cl:             _ = text_generator(prompt, max_length=10, max_new_tokens=1)         self.assertIn(logge...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `max_new_tokens`

Occurrences: 29

Context: ...esting/tiny-random-LlamaForCausalLM",             max_new_tokens=10,         )         # Using `do_sample=False` t...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `model_id`

Occurrences: 2

Context: ...o get the special tokens in the output"""         model_id = "google/gemma-3-270m-it"         chat = [{"role...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `model_kwargs`

Occurrences: 2

Context: ...e(self):         import torch          # Classic `model_kwargs`         pipe = pipeline(             model="hf-i...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `model_mapping`

Occurrences: 1

Context: ...xtGenerationPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR_CAUSAL_LM_MAPPING      @require_torch...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `model_max_length`

Occurrences: 2

Context: ...LM",         ]         if (             tokenizer.model_max_length < 10000             and text_generator.model.__cl...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `num_beams`

Occurrences: 1

Context: ...):             _ = pipe(prompt, generate_kwargs={"num_beams": 2})      @require_torch     def test_pipeline_s...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `num_return_sequences`

Occurrences: 3

Context: ... text_generator("This is a test", do_sample=True, num_return_sequences=2, return_tensors=True)         self.assertEqual(...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `output_logits`

Occurrences: 1

Context: ... "Something else"], return_dict_in_generate=True, output_logits=True, output_scores=True         )         self.a...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `output_scores`

Occurrences: 1

Context: ...return_dict_in_generate=True, output_logits=True, output_scores=True         )         self.assertEqual(         ...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...],         )          if text_generator.tokenizer.pad_token is not None:             outputs = text_generator...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `parsed_message`

Occurrences: 2

Context: ...chat, do_sample=False, max_new_tokens=10)         parsed_message = outputs[0]["generated_text"][-1]         self.a...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `patch`

Occurrences: 2

Context: ...cense.  import unittest from unittest.mock import patch  from transformers import (     MODEL_FOR_CAUSAL_...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `pt_utils`

Occurrences: 2

Context: ...port Dataset          from transformers.pipelines.pt_utils import KeyDataset          class MyDataset(Datase...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `reasoning_content`

Occurrences: 1

Context: ...ings like "role" and "content"             # and "reasoning_content" but it's unlikely we'd get a tiny model to relia...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `require_accelerate`

Occurrences: 3

Context: ...rt (     CaptureLogger,     is_pipeline_test,     require_accelerate,     require_torch,     require_torch_accelerator...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `require_torch`

Occurrences: 15

Context: ...    is_pipeline_test,     require_accelerate,     require_torch,     require_torch_accelerator,     torch_device,...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `require_torch_accelerator`

Occurrences: 4

Context: ...t,     require_accelerate,     require_torch,     require_torch_accelerator,     torch_device, )  from .test_pipelines_common...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `response_schema`

Occurrences: 1

Context: ...est"},         ]         text_generator.tokenizer.response_schema = {             # A real response schema should p...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `return_dict_in_generate`

Occurrences: 1

Context: ...           ["This is great !", "Something else"], return_dict_in_generate=True, output_logits=True, output_scores=True     ...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `return_full_text`

Occurrences: 5

Context: ...       outputs = text_generator("This is a test", return_full_text=False)         self.assertEqual(outputs, [{"gener...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ... a test", do_sample=True, num_return_sequences=2, return_tensors=True)         self.assertEqual(             outpu...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `return_text`

Occurrences: 2

Context: ...s = text_generator("test", return_full_text=True, return_text=True)         with self.assertRaises(ValueError):...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `run_pipeline_test`

Occurrences: 1

Context: ...erated_text": "Hello I believe in fe"}])      def run_pipeline_test(self, text_generator, _):         model = text_ge...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...l_tokens(self):         """Tests that we can use `skip_special_tokens=False` to get the special tokens in the output"""...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `stop_sequence`

Occurrences: 1

Context: ...       )          output = text_generator(prompt, stop_sequence=" fe")         self.assertEqual(output, [{"genera...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `test_forward_tokenizer_kwargs`

Occurrences: 1

Context: ...]["generated_text"]))      @require_torch     def test_forward_tokenizer_kwargs(self):         chat = [             {"role": "sys...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `test_pipeline_accelerate_top_p`

Occurrences: 1

Context: ...accelerate     @require_torch_accelerator     def test_pipeline_accelerate_top_p(self):         import torch          pipe = pipel...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `test_pipeline_assisted_generation`

Occurrences: 1

Context: ...         ],         )      @require_torch     def test_pipeline_assisted_generation(self):         """Tests that we can run assisted ...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `test_pipeline_length_setting_warning`

Occurrences: 1

Context: ...s is a test", do_sample=True, top_p=0.5)      def test_pipeline_length_setting_warning(self):         prompt = """Hello world"""        ...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `test_pipeline_skip_special_tokens`

Occurrences: 1

Context: ...rgs={"num_beams": 2})      @require_torch     def test_pipeline_skip_special_tokens(self):         """Tests that we can use `skip_spe...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `test_pipelines_common`

Occurrences: 1

Context: ...ire_torch_accelerator,     torch_device, )  from .test_pipelines_common import ANY   @is_pipeline_test @require_torch cla...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `test_return_dict_in_generate`

Occurrences: 1

Context: ...    self.assertNotIn(logger_msg, cl.out)      def test_return_dict_in_generate(self):         text_generator = pipeline("text-ge...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `test_small_chat_model_continue_final_message`

Occurrences: 1

Context: ...         ],         )      @require_torch     def test_small_chat_model_continue_final_message(self):         # Here we check that passing a cha...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `test_small_chat_model_continue_final_message_override`

Occurrences: 1

Context: ...         ],         )      @require_torch     def test_small_chat_model_continue_final_message_override(self):         # Here we check that passing a cha...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `test_small_chat_model_pt`

Occurrences: 1

Context: ...         ],         )      @require_torch     def test_small_chat_model_pt(self):         text_generator = pipeline(        ...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `test_small_chat_model_with_dataset_pt`

Occurrences: 1

Context: ...         ],         )      @require_torch     def test_small_chat_model_with_dataset_pt(self):         from torch.utils.data import Datas...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `test_small_chat_model_with_iterator_pt`

Occurrences: 1

Context: ...     ],             )      @require_torch     def test_small_chat_model_with_iterator_pt(self):         from transformers.pipelines.pt_uti...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `test_small_chat_model_with_response_parsing`

Occurrences: 1

Context: ...         ],         )      @require_torch     def test_small_chat_model_with_response_parsing(self):         text_generator = pipeline(        ...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `test_small_model_fp16`

Occurrences: 1

Context: ...uire_torch     @require_torch_accelerator     def test_small_model_fp16(self):         import torch          pipe = pipel...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `test_small_model_pt`

Occurrences: 1

Context: ...FOR_CAUSAL_LM_MAPPING      @require_torch     def test_small_model_pt(self):         text_generator = pipeline(        ...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `test_small_model_pt_bloom_accelerate`

Occurrences: 1

Context: ...accelerate     @require_torch_accelerator     def test_small_model_pt_bloom_accelerate(self):         import torch          # Classic `m...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `test_stop_sequence_stopping_criteria`

Occurrences: 1

Context: ...ator, ["This is a test", "Another test"]      def test_stop_sequence_stopping_criteria(self):         prompt = """Hello I believe in""" ...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...e,     logging,     pipeline, ) from transformers.testing_utils import (     CaptureLogger,     is_pipeline_test,...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `text_generator`

Occurrences: 55

Context: ..._torch     def test_small_model_pt(self):         text_generator = pipeline(             task="text-generation",  ...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `tokenizer_encode_kwargs`

Occurrences: 1

Context: ...mplate) as mock:             text_generator(chat, tokenizer_encode_kwargs={"enable_thinking": True})             self.asser...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `top_p`

Occurrences: 1

Context: ... )         pipe("This is a test", do_sample=True, top_p=0.5)      def test_pipeline_length_setting_warnin...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `torch`

Occurrences: 12

Context: ...ll_chat_model_with_dataset_pt(self):         from torch.utils.data import Dataset          from transform...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `torch.utils.data`

Occurrences: 1

Context: ...ll_chat_model_with_dataset_pt(self):         from torch.utils.data import Dataset          from transformers.pipelin...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `torch_device`

Occurrences: 3

Context: ...require_torch,     require_torch_accelerator,     torch_device, )  from .test_pipelines_common import ANY   @is_...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...rt unittest from unittest.mock import patch  from transformers import (     MODEL_FOR_CAUSAL_LM_MAPPING,     Tex...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `transformers.pipelines.pt_utils`

Occurrences: 2

Context: ...rom torch.utils.data import Dataset          from transformers.pipelines.pt_utils import KeyDataset          class MyDataset(Datase...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...rationPipeline,     logging,     pipeline, ) from transformers.testing_utils import (     CaptureLogger,     is_pipeline_test,...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ions and # limitations under the License.  import unittest from unittest.mock import patch  from transformer...

[View in documentation](test_pipelines_text_generation.py_docs.md)

### `unittest.mock`

Occurrences: 1

Context: ...itations under the License.  import unittest from unittest.mock import patch  from transformers import (     MODE...

[View in documentation](test_pipelines_text_generation.py_docs.md)

