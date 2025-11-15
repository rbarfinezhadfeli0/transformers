# Keywords: test_processing_fuyu.py

**File**: `tests/models/fuyu/test_processing_fuyu.py`
**Keywords extracted**: 119

---

## Keyword Index

### `AutoProcessor`

Occurrences: 3

Context: ...til import rmtree  from transformers import (     AutoProcessor,     AutoTokenizer,     FuyuImageProcessor,     F...

[View in documentation](test_processing_fuyu.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...from transformers import (     AutoProcessor,     AutoTokenizer,     FuyuImageProcessor,     FuyuProcessor,     i...

[View in documentation](test_processing_fuyu.py_docs.md)

### `FuyuImageProcessor`

Occurrences: 4

Context: ...mport (     AutoProcessor,     AutoTokenizer,     FuyuImageProcessor,     FuyuProcessor,     is_torch_available, ) fro...

[View in documentation](test_processing_fuyu.py_docs.md)

### `FuyuProcessingTest`

Occurrences: 1

Context: ..._to_tensor   @require_torch @require_vision class FuyuProcessingTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_fuyu.py_docs.md)

### `FuyuProcessor`

Occurrences: 4

Context: ...r,     AutoTokenizer,     FuyuImageProcessor,     FuyuProcessor,     is_torch_available, ) from transformers.imag...

[View in documentation](test_processing_fuyu.py_docs.md)

### `LlavaProcessorTest`

Occurrences: 1

Context: ...ied from tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens     def test_get_num_v...

[View in documentation](test_processing_fuyu.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ...ire_vision  from ...test_processing_common import ProcessorTesterMixin, url_to_local_path   if is_torch_available():    ...

[View in documentation](test_processing_fuyu.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...FuyuProcessingTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = FuyuProcessor      @class...

[View in documentation](test_processing_fuyu.py_docs.md)

### `TestImageTextProcessingUtils`

Occurrences: 1

Context: ...put_name in inputs_nested)   @require_torch class TestImageTextProcessingUtils(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_processing_fuyu.py_docs.md)

### `TestProcessImagesForModelInput`

Occurrences: 1

Context: ...ECTED_UNPACKED_STREAM[i]))   @require_torch class TestProcessImagesForModelInput(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_processing_fuyu.py_docs.md)

### `all_bi_tokens_to_place`

Occurrences: 2

Context: ...         self.num_sub_sequences = 1          self.all_bi_tokens_to_place = [4, 6]         self.full_unpacked_stream = [tor...

[View in documentation](test_processing_fuyu.py_docs.md)

### `all_kwargs`

Occurrences: 4

Context: ...    # Define the kwargs for each modality         all_kwargs = {             "common_kwargs": {"return_tensors...

[View in documentation](test_processing_fuyu.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...age_pil)          # fmt: on         torch.testing.assert_close(one_image_bus_model_inputs["image_patches_indices...

[View in documentation](test_processing_fuyu.py_docs.md)

### `batch_size`

Occurrences: 6

Context: ...or)          input_str = self.prepare_text_inputs(batch_size=2)         # Fuyu uses tokenizer kwargs only when...

[View in documentation](test_processing_fuyu.py_docs.md)

### `bus_image_pil`

Occurrences: 9

Context: ...oning/resolve/main/bus.png"         )         cls.bus_image_pil = load_image(bus_image_url)      @classmethod    ...

[View in documentation](test_processing_fuyu.py_docs.md)

### `bus_image_url`

Occurrences: 2

Context: ...mpt = "Generate a coco-style caption.\\n"         bus_image_url = url_to_local_path(             "https://hugging...

[View in documentation](test_processing_fuyu.py_docs.md)

### `common_kwargs`

Occurrences: 2

Context: ...each modality         all_kwargs = {             "common_kwargs": {"return_tensors": "pt"},             "text_kwa...

[View in documentation](test_processing_fuyu.py_docs.md)

### `construct_full_unpacked_stream`

Occurrences: 2

Context: ...m transformers.models.fuyu.processing_fuyu import construct_full_unpacked_stream, full_unpacked_stream_to_tensor   @require_torch ...

[View in documentation](test_processing_fuyu.py_docs.md)

### `expected_image_patch_inputs`

Occurrences: 2

Context: ...IZED_IMAGE_PATCH_INPUTS], dim=1         )         expected_image_patch_inputs = torch.cat([SINGLE_IMAGE_PATCH_INPUTS, padded_si...

[View in documentation](test_processing_fuyu.py_docs.md)

### `expected_padded_unpacked_token_inputs`

Occurrences: 2

Context: ...D_UNPACKED_TOKEN_INPUTS], dim=1         )         expected_padded_unpacked_token_inputs = torch.cat(             [SINGLE_PADDED_UNPACKED_...

[View in documentation](test_processing_fuyu.py_docs.md)

### `fill_value`

Occurrences: 2

Context: ..., torch.tensor([5, 6, 7, 8, 9, 10])]         self.fill_value = 0          self.num_real_text_tokens = [[3, 2],...

[View in documentation](test_processing_fuyu.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...mageProcessor()         tokenizer = AutoTokenizer.from_pretrained("adept/fuyu-8b")          processor = FuyuProcess...

[View in documentation](test_processing_fuyu.py_docs.md)

### `full_unpacked_stream`

Occurrences: 2

Context: ...self.all_bi_tokens_to_place = [4, 6]         self.full_unpacked_stream = [torch.tensor([1, 2, 3, 4]), torch.tensor([5, 6...

[View in documentation](test_processing_fuyu.py_docs.md)

### `full_unpacked_stream_to_tensor`

Occurrences: 2

Context: ...ssing_fuyu import construct_full_unpacked_stream, full_unpacked_stream_to_tensor   @require_torch @require_vision class FuyuProces...

[View in documentation](test_processing_fuyu.py_docs.md)

### `get_attributes`

Occurrences: 6

Context: ... if "image_processor" not in self.processor_class.get_attributes():             self.skipTest(f"image_processor at...

[View in documentation](test_processing_fuyu.py_docs.md)

### `get_component`

Occurrences: 12

Context: ...processor_class}")         image_processor = self.get_component("image_processor")         tokenizer = self.get_c...

[View in documentation](test_processing_fuyu.py_docs.md)

### `get_image_processor`

Occurrences: 1

Context: ...ned(self.tmpdirname, **kwargs).tokenizer      def get_image_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_fuyu.py_docs.md)

### `get_processor`

Occurrences: 10

Context: ...ass(cls):         rmtree(cls.tmpdirname)      def get_processor(self):         image_processor = FuyuImageProcess...

[View in documentation](test_processing_fuyu.py_docs.md)

### `get_tokenizer`

Occurrences: 2

Context: ...cessor_dict())          return processor      def get_tokenizer(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_fuyu.py_docs.md)

### `image_input`

Occurrences: 15

Context: ...tokenizer kwargs only when image is None.         image_input = None          inputs = processor(             t...

[View in documentation](test_processing_fuyu.py_docs.md)

### `image_inputs`

Occurrences: 2

Context: ..._inputs(batch_size=3, modalities="image")         image_inputs = self.prepare_image_inputs(batch_size=3)        ...

[View in documentation](test_processing_fuyu.py_docs.md)

### `image_inputs_nested`

Occurrences: 4

Context: ... # Call with nested list of vision inputs         image_inputs_nested = [[image] if not isinstance(image, list) else im...

[View in documentation](test_processing_fuyu.py_docs.md)

### `image_newline_id`

Occurrences: 3

Context: ...     self.image_placeholder_id = 999         self.image_newline_id = 888         self.variable_sized = True         ...

[View in documentation](test_processing_fuyu.py_docs.md)

### `image_patch_dim_h`

Occurrences: 2

Context: ...]])  # Adjusted for subsequence of 1         self.image_patch_dim_h = 16         self.image_patch_dim_w = 16         ...

[View in documentation](test_processing_fuyu.py_docs.md)

### `image_patch_dim_w`

Occurrences: 2

Context: ...         self.image_patch_dim_h = 16         self.image_patch_dim_w = 16         self.image_placeholder_id = 999     ...

[View in documentation](test_processing_fuyu.py_docs.md)

### `image_patches_indices`

Occurrences: 6

Context: ....testing.assert_close(one_image_bus_model_inputs["image_patches_indices"], EXPECTED_IMAGE_PATCH_INPUTS)         torch.tes...

[View in documentation](test_processing_fuyu.py_docs.md)

### `image_placeholder_id`

Occurrences: 3

Context: ...         self.image_patch_dim_w = 16         self.image_placeholder_id = 999         self.image_newline_id = 888        ...

[View in documentation](test_processing_fuyu.py_docs.md)

### `image_present`

Occurrences: 3

Context: ...put = torch.randn([1, 1, 3, 64, 64])         self.image_present = torch.tensor([[1]])         self.image_unpadded...

[View in documentation](test_processing_fuyu.py_docs.md)

### `image_processor`

Occurrences: 46

Context: ...     cls.tmpdirname = tempfile.mkdtemp()          image_processor = FuyuImageProcessor()         tokenizer = AutoTo...

[View in documentation](test_processing_fuyu.py_docs.md)

### `image_sizes`

Occurrences: 1

Context: ...    output = processor._get_num_multimodal_tokens(image_sizes=[(100, 100), (300, 100), (500, 30)])         self...

[View in documentation](test_processing_fuyu.py_docs.md)

### `image_tokens`

Occurrences: 2

Context: ...4, 5, 0]], [[6, 7, 0], [8, 9, 10]]])         self.image_tokens = [             [torch.tensor([1, 2]), torch.tens...

[View in documentation](test_processing_fuyu.py_docs.md)

### `image_unpadded_h`

Occurrences: 3

Context: ....image_present = torch.tensor([[1]])         self.image_unpadded_h = torch.tensor([[45]])  # Adjusted for subsequenc...

[View in documentation](test_processing_fuyu.py_docs.md)

### `image_unpadded_w`

Occurrences: 3

Context: ...]])  # Adjusted for subsequence of 1         self.image_unpadded_w = torch.tensor([[50]])  # Adjusted for subsequenc...

[View in documentation](test_processing_fuyu.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ssor,     is_torch_available, ) from transformers.image_utils import load_image from transformers.testing_utils...

[View in documentation](test_processing_fuyu.py_docs.md)

### `input_ids`

Occurrences: 13

Context: ....testing.assert_close(one_image_bus_model_inputs["input_ids"], EXPECTED_PADDED_UNPACKED_TOKEN_INPUTS)      de...

[View in documentation](test_processing_fuyu.py_docs.md)

### `input_str`

Occurrences: 12

Context: ...processor_without_typed_kwargs(processor)         input_str = self.prepare_text_inputs()         # Fuyu uses ...

[View in documentation](test_processing_fuyu.py_docs.md)

### `input_stream`

Occurrences: 2

Context: ...cies (current model release matches)         self.input_stream = torch.tensor([[[1, 2, 3], [4, 5, 0]], [[6, 7, 0...

[View in documentation](test_processing_fuyu.py_docs.md)

### `inputs_dict_nested`

Occurrences: 2

Context: ...st) else image for image in image_inputs]         inputs_dict_nested = {"text": text, "images": image_inputs_nested}  ...

[View in documentation](test_processing_fuyu.py_docs.md)

### `inputs_dict_no_vision`

Occurrences: 2

Context: ...sted[0] = []         text[0] = plain_text         inputs_dict_no_vision = {"text": text, "images": image_inputs_nested}  ...

[View in documentation](test_processing_fuyu.py_docs.md)

### `inputs_nested`

Occurrences: 2

Context: ...xt": text, "images": image_inputs_nested}         inputs_nested = processor(**inputs_dict_no_vision, **processing...

[View in documentation](test_processing_fuyu.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...r,     FuyuImageProcessor,     FuyuProcessor,     is_torch_available, ) from transformers.image_utils import load_imag...

[View in documentation](test_processing_fuyu.py_docs.md)

### `load_image`

Occurrences: 2

Context: ...available, ) from transformers.image_utils import load_image from transformers.testing_utils import require_to...

[View in documentation](test_processing_fuyu.py_docs.md)

### `max_length`

Occurrences: 12

Context: ...      tokenizer = self.get_component("tokenizer", max_length=117)          processor = self.processor_class(to...

[View in documentation](test_processing_fuyu.py_docs.md)

### `multi_page`

Occurrences: 1

Context: ...args = {"return_tensors": "pt", "padding": True, "multi_page": True}          # Call with nested list of visio...

[View in documentation](test_processing_fuyu.py_docs.md)

### `new_seq_len`

Occurrences: 2

Context: ...p(self):         self.batch_size = 2         self.new_seq_len = 8         self.num_sub_sequences = 1          s...

[View in documentation](test_processing_fuyu.py_docs.md)

### `num_image_patches`

Occurrences: 2

Context: ...num_image_tokens"]), 3)          self.assertTrue("num_image_patches" in output)         self.assertEqual(len(output["...

[View in documentation](test_processing_fuyu.py_docs.md)

### `num_image_tokens`

Occurrences: 2

Context: ... (300, 100), (500, 30)])         self.assertTrue("num_image_tokens" in output)         self.assertEqual(len(output["...

[View in documentation](test_processing_fuyu.py_docs.md)

### `num_real_text_tokens`

Occurrences: 2

Context: ..., 10])]         self.fill_value = 0          self.num_real_text_tokens = [[3, 2], [2, 4]]         # Here the input strea...

[View in documentation](test_processing_fuyu.py_docs.md)

### `num_sub_sequences`

Occurrences: 2

Context: ...ize = 2         self.new_seq_len = 8         self.num_sub_sequences = 1          self.all_bi_tokens_to_place = [4, 6]...

[View in documentation](test_processing_fuyu.py_docs.md)

### `one_image_bus_model_inputs`

Occurrences: 3

Context: ... 71399, 71435, 71122,]]).to(torch.int64)          one_image_bus_model_inputs = self.get_processor()(text=self.text_prompt, ima...

[View in documentation](test_processing_fuyu.py_docs.md)

### `padded_single_resized_image_patch`

Occurrences: 2

Context: ...INGLE_RESIZED_IMAGE_PATCH_INPUTS.shape[1]         padded_single_resized_image_patch = torch.cat(             [torch.ones([1, padding_...

[View in documentation](test_processing_fuyu.py_docs.md)

### `padded_single_resized_padded_unpacked_token_inputs`

Occurrences: 2

Context: ..._UNPACKED_TOKEN_INPUTS.shape[1]         )         padded_single_resized_padded_unpacked_token_inputs = torch.cat(             [torch.zeros([1, padding...

[View in documentation](test_processing_fuyu.py_docs.md)

### `padding_len_patch`

Occurrences: 2

Context: ...rompt, self.text_prompt], images=images)          padding_len_patch = SINGLE_IMAGE_PATCH_INPUTS.shape[1] - SINGLE_RES...

[View in documentation](test_processing_fuyu.py_docs.md)

### `padding_len_token`

Occurrences: 2

Context: ...dded_single_resized_image_patch], dim=0)          padding_len_token = (             SINGLE_PADDED_UNPACKED_TOKEN_INPU...

[View in documentation](test_processing_fuyu.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...image_processor = FuyuImageProcessor(             patch_size={"height": self.image_patch_dim_h, "width": self....

[View in documentation](test_processing_fuyu.py_docs.md)

### `plain_text`

Occurrences: 2

Context: ...e samples with no associated vision input         plain_text = "lower newer"         image_inputs_nested[0] = ...

[View in documentation](test_processing_fuyu.py_docs.md)

### `prepare_image_inputs`

Occurrences: 1

Context: ..., modalities="image")         image_inputs = self.prepare_image_inputs(batch_size=3)         processing_kwargs = {"retur...

[View in documentation](test_processing_fuyu.py_docs.md)

### `prepare_processor_dict`

Occurrences: 1

Context: ... FuyuProcessor(image_processor, tokenizer, **self.prepare_processor_dict())          return processor      def get_tokeniz...

[View in documentation](test_processing_fuyu.py_docs.md)

### `prepare_text_inputs`

Occurrences: 7

Context: ..._typed_kwargs(processor)         input_str = self.prepare_text_inputs()         # Fuyu uses tokenizer kwargs only when ...

[View in documentation](test_processing_fuyu.py_docs.md)

### `preprocess_with_tokenizer_info`

Occurrences: 1

Context: ...zed = False         result = self.image_processor.preprocess_with_tokenizer_info(             image_input=self.image_input,       ...

[View in documentation](test_processing_fuyu.py_docs.md)

### `processing_fuyu`

Occurrences: 1

Context: ...  import torch      from transformers.models.fuyu.processing_fuyu import construct_full_unpacked_stream, full_unpac...

[View in documentation](test_processing_fuyu.py_docs.md)

### `processing_kwargs`

Occurrences: 3

Context: ...= self.prepare_image_inputs(batch_size=3)         processing_kwargs = {"return_tensors": "pt", "padding": True, "mult...

[View in documentation](test_processing_fuyu.py_docs.md)

### `processor_class`

Occurrences: 19

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = FuyuProcessor      @classmethod     def setUpCl...

[View in documentation](test_processing_fuyu.py_docs.md)

### `processor_outputs`

Occurrences: 16

Context: ...or works with just text input         """         processor_outputs = self.get_processor()(text=self.text_prompt)    ...

[View in documentation](test_processing_fuyu.py_docs.md)

### `require_torch`

Occurrences: 10

Context: ...load_image from transformers.testing_utils import require_torch, require_vision  from ...test_processing_common i...

[View in documentation](test_processing_fuyu.py_docs.md)

### `require_vision`

Occurrences: 8

Context: ... transformers.testing_utils import require_torch, require_vision  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_fuyu.py_docs.md)

### `return_tensors`

Occurrences: 7

Context: ...(             text=input_str, images=image_input, return_tensors="pt", max_length=112, padding="max_length"       ...

[View in documentation](test_processing_fuyu.py_docs.md)

### `rmtree`

Occurrences: 2

Context: ...mport tempfile import unittest from shutil import rmtree  from transformers import (     AutoProcessor,   ...

[View in documentation](test_processing_fuyu.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...processor, tokenizer=tokenizer)         processor.save_pretrained(cls.tmpdirname)          cls.text_prompt = "Gener...

[View in documentation](test_processing_fuyu.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...geTextProcessingUtils(unittest.TestCase):     def setUp(self):         self.batch_size = 2         self.n...

[View in documentation](test_processing_fuyu.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...r_class = FuyuProcessor      @classmethod     def setUpClass(cls):         cls.tmpdirname = tempfile.mkdtemp()...

[View in documentation](test_processing_fuyu.py_docs.md)

### `shutil`

Occurrences: 1

Context: ...import tempfile import unittest from shutil import rmtree  from transformers import (     Aut...

[View in documentation](test_processing_fuyu.py_docs.md)

### `skip_processor_without_typed_kwargs`

Occurrences: 7

Context: ...er, image_processor=image_processor)         self.skip_processor_without_typed_kwargs(processor)         input_str = self.prepare_text_...

[View in documentation](test_processing_fuyu.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...ad_image(bus_image_url)      @classmethod     def tearDownClass(cls):         rmtree(cls.tmpdirname)      def get...

[View in documentation](test_processing_fuyu.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...import tempfile import unittest from shutil import rmtree  from t...

[View in documentation](test_processing_fuyu.py_docs.md)

### `test_construct_full_unpacked_stream`

Occurrences: 1

Context: ...ue(torch.equal(result, EXPECTED_TENSOR))      def test_construct_full_unpacked_stream(self):         result = construct_full_unpacked_s...

[View in documentation](test_processing_fuyu.py_docs.md)

### `test_full_unpacked_stream_to_tensor`

Occurrences: 1

Context: ...5, 6]), torch.tensor([7, 8])],         ]      def test_full_unpacked_stream_to_tensor(self):         result = full_unpacked_stream_to_t...

[View in documentation](test_processing_fuyu.py_docs.md)

### `test_fuyu_processing`

Occurrences: 1

Context: ...ual(len(output["num_image_patches"]), 3)      def test_fuyu_processing(self):         """         Test to ensure that th...

[View in documentation](test_processing_fuyu.py_docs.md)

### `test_fuyu_processing_multiple_image_sample`

Occurrences: 1

Context: ...] == EXPECTED_IMAGE_PATCH_INPUTS).all())      def test_fuyu_processing_multiple_image_sample(self):         """         Test to check processo...

[View in documentation](test_processing_fuyu.py_docs.md)

### `test_fuyu_processing_no_image`

Occurrences: 1

Context: ..., EXPECTED_PADDED_UNPACKED_TOKEN_INPUTS)      def test_fuyu_processing_no_image(self):         """         Test to check processo...

[View in documentation](test_processing_fuyu.py_docs.md)

### `test_fuyu_processing_no_text`

Occurrences: 1

Context: ...t_ids"], tokenizer_outputs["input_ids"])      def test_fuyu_processing_no_text(self):         """         Test to check processo...

[View in documentation](test_processing_fuyu.py_docs.md)

### `test_get_num_vision_tokens`

Occurrences: 2

Context: ...ls.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens     def test_get_num_vision_tokens(self):        ...

[View in documentation](test_processing_fuyu.py_docs.md)

### `test_image_processor_defaults_preserved_by_image_kwargs`

Occurrences: 1

Context: ...does not support image_processor kwargs")     def test_image_processor_defaults_preserved_by_image_kwargs(self):         pass      @unittest.skip("Fuyu pro...

[View in documentation](test_processing_fuyu.py_docs.md)

### `test_kwargs_overrides_default_image_processor_kwargs`

Occurrences: 1

Context: ...does not support image_processor kwargs")     def test_kwargs_overrides_default_image_processor_kwargs(self):         pass      # Rewrite as Fuyu suppor...

[View in documentation](test_processing_fuyu.py_docs.md)

### `test_kwargs_overrides_default_tokenizer_kwargs`

Occurrences: 1

Context: ...e.     @require_vision     @require_torch     def test_kwargs_overrides_default_tokenizer_kwargs(self):         if "image_processor" not in self.p...

[View in documentation](test_processing_fuyu.py_docs.md)

### `test_process_images_for_model_input_fixed_sized`

Occurrences: 1

Context: ...idth": self.image_patch_dim_w}         )      def test_process_images_for_model_input_fixed_sized(self):         self.variable_sized = False       ...

[View in documentation](test_processing_fuyu.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...ils import require_torch, require_vision  from ...test_processing_common import ProcessorTesterMixin, url_to_local_path   ...

[View in documentation](test_processing_fuyu.py_docs.md)

### `test_processing_llava`

Occurrences: 1

Context: ...e_processor      # Copied from tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens    ...

[View in documentation](test_processing_fuyu.py_docs.md)

### `test_processor_text_has_no_visual`

Occurrences: 1

Context: ...ertEqual(len(inputs["input_ids"][0]), 7)      def test_processor_text_has_no_visual(self):         # Overwritten: Fuyu has a complica...

[View in documentation](test_processing_fuyu.py_docs.md)

### `test_structured_kwargs_nested`

Occurrences: 1

Context: ...es     @require_torch     @require_vision     def test_structured_kwargs_nested(self):         if "image_processor" not in self.p...

[View in documentation](test_processing_fuyu.py_docs.md)

### `test_structured_kwargs_nested_from_dict`

Occurrences: 1

Context: ...es     @require_torch     @require_vision     def test_structured_kwargs_nested_from_dict(self):         if "image_processor" not in self.p...

[View in documentation](test_processing_fuyu.py_docs.md)

### `test_tokenizer_defaults_preserved_by_kwargs`

Occurrences: 1

Context: ...e.     @require_vision     @require_torch     def test_tokenizer_defaults_preserved_by_kwargs(self):         if "image_processor" not in self.p...

[View in documentation](test_processing_fuyu.py_docs.md)

### `test_unstructured_kwargs`

Occurrences: 1

Context: ...e.     @require_torch     @require_vision     def test_unstructured_kwargs(self):         if "image_processor" not in self.p...

[View in documentation](test_processing_fuyu.py_docs.md)

### `test_unstructured_kwargs_batched`

Occurrences: 1

Context: ...e.     @require_torch     @require_vision     def test_unstructured_kwargs_batched(self):         if "image_processor" not in self.p...

[View in documentation](test_processing_fuyu.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...s.image_utils import load_image from transformers.testing_utils import require_torch, require_vision  from ...tes...

[View in documentation](test_processing_fuyu.py_docs.md)

### `tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens`

Occurrences: 1

Context: ...ame, **kwargs).image_processor      # Copied from tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens     def test_get_num_vision_tokens(self):        ...

[View in documentation](test_processing_fuyu.py_docs.md)

### `text_input_name`

Occurrences: 2

Context: ...**processing_kwargs)         self.assertTrue(self.text_input_name in inputs)          # Call with one of the sample...

[View in documentation](test_processing_fuyu.py_docs.md)

### `text_kwargs`

Occurrences: 2

Context: ...n_kwargs": {"return_tensors": "pt"},             "text_kwargs": {"padding": "max_length", "max_length": 76},   ...

[View in documentation](test_processing_fuyu.py_docs.md)

### `text_prompt`

Occurrences: 10

Context: ...ssor.save_pretrained(cls.tmpdirname)          cls.text_prompt = "Generate a coco-style caption.\\n"         bus...

[View in documentation](test_processing_fuyu.py_docs.md)

### `tokenizer_outputs`

Occurrences: 2

Context: ...lf.get_processor()(text=self.text_prompt)         tokenizer_outputs = self.get_tokenizer()(self.text_prompt)         ...

[View in documentation](test_processing_fuyu.py_docs.md)

### `torch`

Occurrences: 40

Context: ..._local_path   if is_torch_available():     import torch      from transformers.models.fuyu.processing_fuy...

[View in documentation](test_processing_fuyu.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...e import unittest from shutil import rmtree  from transformers import (     AutoProcessor,     AutoTokenizer,   ...

[View in documentation](test_processing_fuyu.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...    FuyuProcessor,     is_torch_available, ) from transformers.image_utils import load_image from transformers.testing_utils...

[View in documentation](test_processing_fuyu.py_docs.md)

### `transformers.models.fuyu.processing_fuyu`

Occurrences: 1

Context: ... is_torch_available():     import torch      from transformers.models.fuyu.processing_fuyu import construct_full_unpacked_stream, full_unpac...

[View in documentation](test_processing_fuyu.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...m transformers.image_utils import load_image from transformers.testing_utils import require_torch, require_vision  from ...tes...

[View in documentation](test_processing_fuyu.py_docs.md)

### `unittest`

Occurrences: 6

Context: ...import tempfile import unittest from shutil import rmtree  from transformers impo...

[View in documentation](test_processing_fuyu.py_docs.md)

### `url_to_local_path`

Occurrences: 2

Context: ...st_processing_common import ProcessorTesterMixin, url_to_local_path   if is_torch_available():     import torch      ...

[View in documentation](test_processing_fuyu.py_docs.md)

### `variable_sized`

Occurrences: 4

Context: ...         self.image_newline_id = 888         self.variable_sized = True         self.image_processor = FuyuImagePr...

[View in documentation](test_processing_fuyu.py_docs.md)

