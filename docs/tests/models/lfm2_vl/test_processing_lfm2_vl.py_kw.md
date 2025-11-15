# Keywords: test_processing_lfm2_vl.py

**File**: `tests/models/lfm2_vl/test_processing_lfm2_vl.py`
**Keywords extracted**: 111

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 2

Context: ...est  import numpy as np  from transformers import AutoTokenizer, Lfm2VlProcessor from transformers.testing_utils ...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `Image`

Occurrences: 4

Context: ...n   if is_vision_available():     from PIL import Image      if is_torchvision_available():         from ...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `Lfm2VlImageProcessorFast`

Occurrences: 2

Context: ...ion_available():         from transformers import Lfm2VlImageProcessorFast   @require_torch @require_vision class Lfm2VlProc...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `Lfm2VlProcessorTest`

Occurrences: 1

Context: ...cessorFast   @require_torch @require_vision class Lfm2VlProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_available():     from PIL import I...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...fm2VlProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = Lfm2VlProcessor      @cla...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `ValueError`

Occurrences: 13

Context: ...self.large_image]]         with self.assertRaises(ValueError):             processor(text=text, images=images,...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `add_generation_prompt`

Occurrences: 2

Context: ...}}"             "{% endfor %}"             "{% if add_generation_prompt %}"             "{{'<|im_start|>assistant\n' }}" ...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `add_special_tokens`

Occurrences: 15

Context: ...tokenizer(f"<|img_row_{n_h + 1}_col_{n_w + 1}|>", add_special_tokens=False)["input_ids"]                     + [self.i...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `add_thumbnail`

Occurrences: 2

Context: ...d_tokens(self, processor, image_rows, image_cols, add_thumbnail, image_seq_len):         text_split_images = [sel...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ... are added correctly         rendered = processor.apply_chat_template(messages, add_generation_prompt=True)          ex...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `attention_mask`

Occurrences: 6

Context: ...ected_input_ids)         self.assertEqual(inputs["attention_mask"], [[1] * len(expected_input_ids[0])])         en...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `batch_inputs`

Occurrences: 5

Context: ... ["First text.", "Second piece of text."]         batch_inputs = processor(text=texts, padding=True)          to...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...y nested batch     def prepare_image_inputs(self, batch_size=None):         """This function prepares a list o...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `bos_token`

Occurrences: 4

Context: ...age = Image.new("RGB", (1024, 1024))          cls.bos_token = processor.tokenizer.bos_token         cls.image...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ....image_token = processor.image_token          cls.bos_token_id = processor.tokenizer.convert_tokens_to_ids(cls.b...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `chat_template`

Occurrences: 3

Context: ...cmethod     def prepare_processor_dict():         chat_template = (             "{{bos_token}}{% for message in m...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 4

Context: ...n          cls.bos_token_id = processor.tokenizer.convert_tokens_to_ids(cls.bos_token)         cls.image_token_id = proce...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `do_image_splitting`

Occurrences: 8

Context: ...10,             encoder_patch_size=2,             do_image_splitting=False,         )         tokenizer = AutoTokenize...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `downsample_factor`

Occurrences: 1

Context: ...ceil(num_patches_tile / processor.image_processor.downsample_factor) ** 2         for n_h in range(image_rows):      ...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `encoder_feature_dims`

Occurrences: 6

Context: ...(images=self.small_image, text=image_str)         encoder_feature_dims = (             3 * processor.image_processor.enc...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `encoder_patch_size`

Occurrences: 8

Context: ...s=2,             max_image_tokens=10,             encoder_patch_size=2,             do_image_splitting=False,         ...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `expected_input_ids`

Occurrences: 12

Context: ...nizer(text_str, add_special_tokens=False)         expected_input_ids = [[self.image_start_token_id] + [self.image_toke...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `expected_rendered`

Occurrences: 2

Context: ...te(messages, add_generation_prompt=True)          expected_rendered = (             "<|startoftext|><|im_start|>user\...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...alse,         )         tokenizer = AutoTokenizer.from_pretrained("LiquidAI/LFM2-VL-1.6B", **processor_kwargs)     ...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `get_component`

Occurrences: 7

Context: ...         processor_components["tokenizer"] = self.get_component("tokenizer", padding_side="left")         process...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `get_image_processor`

Occurrences: 1

Context: ...ned(self.tmpdirname, **kwargs).tokenizer      def get_image_processor(self, **kwargs):         return Lfm2VlProcessor.f...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `get_processor`

Occurrences: 8

Context: ...lf.tmpdirname, **kwargs).image_processor      def get_processor(self, **kwargs):         return Lfm2VlProcessor.f...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `get_split_image_expected_tokens`

Occurrences: 6

Context: ...r image in images]         return images      def get_split_image_expected_tokens(self, processor, image_rows, image_cols, add_thum...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `get_tokenizer`

Occurrences: 1

Context: ..._to_ids(processor.image_thumbnail_token)      def get_tokenizer(self, **kwargs):         return Lfm2VlProcessor.f...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `high_res_image`

Occurrences: 7

Context: ...image = Image.new("RGB", (512, 1024))         cls.high_res_image = Image.new("RGB", (1024, 1024))          cls.bos...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `high_res_image_tokens`

Occurrences: 2

Context: ...expected_tokens(processor, 3, 3, True, 9)         high_res_image_tokens = self.get_split_image_expected_tokens(processor,...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `ignore_errors`

Occurrences: 1

Context: ...Class(cls):         shutil.rmtree(cls.tmpdirname, ignore_errors=True)      def test_process_interleaved_images_pr...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `im_end`

Occurrences: 4

Context: ...r %}"             "{% endif %}"             "{{'<|im_end|>\n'}}"             "{% endfor %}"             "{...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `im_start`

Occurrences: 6

Context: ...}{% for message in messages %}"             "{{'<|im_start|>' + message['role'] + '\n'}}"             "{% if...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `image_cols`

Occurrences: 2

Context: ...mage_expected_tokens(self, processor, image_rows, image_cols, add_thumbnail, image_seq_len):         text_spli...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `image_end_token`

Occurrences: 1

Context: ...ocessor.tokenizer.convert_tokens_to_ids(processor.image_end_token)         cls.padding_token_id = processor.tokeniz...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `image_end_token_id`

Occurrences: 5

Context: ...s_to_ids(processor.image_start_token)         cls.image_end_token_id = processor.tokenizer.convert_tokens_to_ids(proce...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `image_processor`

Occurrences: 25

Context: ...sor_kwargs = cls.prepare_processor_dict()         image_processor = Lfm2VlImageProcessorFast(             tile_size...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `image_rows`

Occurrences: 2

Context: ... get_split_image_expected_tokens(self, processor, image_rows, image_cols, add_thumbnail, image_seq_len):      ...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `image_seq_len`

Occurrences: 2

Context: ...processor, image_rows, image_cols, add_thumbnail, image_seq_len):         text_split_images = [self.image_start_t...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `image_start_token`

Occurrences: 1

Context: ...ocessor.tokenizer.convert_tokens_to_ids(processor.image_start_token)         cls.image_end_token_id = processor.token...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `image_start_token_id`

Occurrences: 5

Context: ...e_token_id = processor.image_token_id         cls.image_start_token_id = processor.tokenizer.convert_tokens_to_ids(proce...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `image_str`

Occurrences: 18

Context: ...processor_components, **processor_kwargs)         image_str = "<image>"          # Test that a single image i...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `image_thumbnail_token`

Occurrences: 1

Context: ...ocessor.tokenizer.convert_tokens_to_ids(processor.image_thumbnail_token)      def get_tokenizer(self, **kwargs):         ...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `image_thumbnail_token_id`

Occurrences: 2

Context: ...id = processor.tokenizer.pad_token_id         cls.image_thumbnail_token_id = processor.tokenizer.convert_tokens_to_ids(proce...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `image_token`

Occurrences: 2

Context: ...token = processor.tokenizer.bos_token         cls.image_token = processor.image_token          cls.bos_token_id...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `image_token_id`

Occurrences: 7

Context: ....convert_tokens_to_ids(cls.bos_token)         cls.image_token_id = processor.image_token_id         cls.image_star...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `image_tokens`

Occurrences: 3

Context: ...zer(text_str_2, add_special_tokens=False)         image_tokens = [self.image_start_token_id] + [self.image_token...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `img_row_`

Occurrences: 1

Context: ... += (                     processor.tokenizer(f"<|img_row_{n_h + 1}_col_{n_w + 1}|>", add_special_tokens=Fal...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `input_ids`

Occurrences: 22

Context: ...+ 1}_col_{n_w + 1}|>", add_special_tokens=False)["input_ids"]                     + [self.image_token_id] * t...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `is_torchvision_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_torchvision_available, is_vision_available  from ...test_processing_com...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ansformers.utils import is_torchvision_available, is_vision_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `large_image`

Occurrences: 8

Context: ..._image = Image.new("RGB", (256, 256))         cls.large_image = Image.new("RGB", (512, 1024))         cls.high_...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `large_image_tokens`

Occurrences: 4

Context: ...expected_tokens(processor, 3, 3, True, 9)         large_image_tokens = self.get_split_image_expected_tokens(processor,...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `math`

Occurrences: 2

Context: ...ions and # limitations under the License.  import math import shutil import tempfile import unittest  im...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `max_image_tokens`

Occurrences: 1

Context: ...e=14,             min_image_tokens=2,             max_image_tokens=10,             encoder_patch_size=2,            ...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `max_num_patches`

Occurrences: 6

Context: ....shape,             (1, processor.image_processor.max_num_patches, encoder_feature_dims),         )         self.as...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `max_pixels_tolerance`

Occurrences: 2

Context: ...rue,             padding_side="left",             max_pixels_tolerance=2.0,             use_thumbnail=True,             ...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `min_image_tokens`

Occurrences: 1

Context: ...cessorFast(             tile_size=14,             min_image_tokens=2,             max_image_tokens=10,             e...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `num_patches_tile`

Occurrences: 2

Context: ...plit_images = [self.image_start_token_id]         num_patches_tile = processor.image_processor.tile_size // processo...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...rt shutil import tempfile import unittest  import numpy as np  from transformers import AutoTokenizer, Lf...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `pad_len`

Occurrences: 14

Context: ...the first input to match the second input         pad_len = len(expected_input_ids_2) - len(expected_input_...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...       cls.padding_token_id = processor.tokenizer.pad_token_id         cls.image_thumbnail_token_id = processor....

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `padding_side`

Occurrences: 5

Context: ...ts["tokenizer"] = self.get_component("tokenizer", padding_side="left")         processor_components["image_proce...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `padding_token_id`

Occurrences: 5

Context: ...ens_to_ids(processor.image_end_token)         cls.padding_token_id = processor.tokenizer.pad_token_id         cls.im...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `pixel_attention_mask`

Occurrences: 5

Context: ...   self.assertEqual(             np.array(inputs["pixel_attention_mask"]).shape, (1, processor.image_processor.max_num_p...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `pixel_values`

Occurrences: 5

Context: ...   self.assertEqual(             np.array(inputs["pixel_values"]).shape,             (1, processor.image_process...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `prepare_components`

Occurrences: 4

Context: ..._image(self):         processor_components = self.prepare_components()         processor_components["tokenizer"] = sel...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `prepare_image_inputs`

Occurrences: 2

Context: ...es/video to be an explicitly nested batch     def prepare_image_inputs(self, batch_size=None):         """This function ...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `prepare_processor_dict`

Occurrences: 6

Context: ...tempfile.mkdtemp()         processor_kwargs = cls.prepare_processor_dict()         image_processor = Lfm2VlImageProcessorF...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `processor_class`

Occurrences: 5

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = Lfm2VlProcessor      @classmethod     def setUp...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `processor_components`

Occurrences: 15

Context: ...ts_no_image_splitting_single_image(self):         processor_components = self.prepare_components()         processor_com...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `processor_kwargs`

Occurrences: 11

Context: ...      cls.tmpdirname = tempfile.mkdtemp()         processor_kwargs = cls.prepare_processor_dict()         image_proc...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...lProcessor from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torchvision_ava...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ..._processor, **processor_kwargs)         processor.save_pretrained(cls.tmpdirname)          # Create images with dif...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...class = Lfm2VlProcessor      @classmethod     def setUpClass(cls):         cls.tmpdirname = tempfile.mkdtemp()...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...imitations under the License.  import math import shutil import tempfile import unittest  import numpy as ...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `small_image`

Occurrences: 15

Context: ... # Create images with different sizes         cls.small_image = Image.new("RGB", (256, 256))         cls.large_...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `small_image_tokens`

Occurrences: 2

Context: ...er(text_str_2, add_special_tokens=False)          small_image_tokens = self.get_split_image_expected_tokens(processor,...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `spatial_shapes`

Occurrences: 4

Context: ...s)         )         self.assertListEqual(inputs["spatial_shapes"].tolist(), [[6, 6]])         # fmt: on      def ...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `split_high_res_image_tokens`

Occurrences: 4

Context: ...nizer(text_str, add_special_tokens=False)         split_high_res_image_tokens = self.get_split_image_expected_tokens(processor,...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...eturn text_split_images      @classmethod     def tearDownClass(cls):         shutil.rmtree(cls.tmpdirname, ignor...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...er the License.  import math import shutil import tempfile import unittest  import numpy as np  from transfo...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `test_add_special_tokens_processor_image_no_splitting`

Occurrences: 1

Context: ...], expected_input_ids)         # fmt: on      def test_add_special_tokens_processor_image_no_splitting(self):         processor = self.get_processor()  ...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `test_add_special_tokens_processor_image_splitting`

Occurrences: 1

Context: ...tolist(), ([[7, 7]] * 9 + [[6, 6]]) * 3)      def test_add_special_tokens_processor_image_splitting(self):         processor = self.get_processor()  ...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `test_add_special_tokens_processor_image_splitting_large_image`

Occurrences: 1

Context: ...], expected_input_ids)         # fmt: on      def test_add_special_tokens_processor_image_splitting_large_image(self):         processor = self.get_processor()  ...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `test_apply_chat_template`

Occurrences: 1

Context: ...(text=text, images=images, padding=True)      def test_apply_chat_template(self):         # Message contains content which a...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `test_missing_images_error`

Occurrences: 1

Context: ... len(expected_1), expected_attention_2])      def test_missing_images_error(self):         """Test that appropriate error is ...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `test_process_interleaved_images_prompts_image_error`

Occurrences: 1

Context: ...], expected_input_ids)         # fmt: on      def test_process_interleaved_images_prompts_image_error(self):         processor = self.get_processor()  ...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `test_process_interleaved_images_prompts_image_splitting`

Occurrences: 1

Context: ...es"].tolist(), [[6, 6], [6, 6], [6, 6]])      def test_process_interleaved_images_prompts_image_splitting(self):         processor = self.get_processor()  ...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `test_process_interleaved_images_prompts_no_image_splitting_multiple_images`

Occurrences: 1

Context: ..."].tolist(), [[6, 6]])         # fmt: on      def test_process_interleaved_images_prompts_no_image_splitting_multiple_images(self):         processor_components = self.prepar...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `test_process_interleaved_images_prompts_no_image_splitting_single_image`

Occurrences: 1

Context: ...tree(cls.tmpdirname, ignore_errors=True)      def test_process_interleaved_images_prompts_no_image_splitting_single_image(self):         processor_components = self.prepar...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `test_process_interleaved_images_prompts_no_image_splitting_single_image_with_text`

Occurrences: 1

Context: ..."].tolist(), [[6, 6]])         # fmt: on      def test_process_interleaved_images_prompts_no_image_splitting_single_image_with_text(self):         processor_components = self.prepar...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_availa...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `test_text_only_inference`

Occurrences: 1

Context: ...assertEqual(rendered, expected_rendered)      def test_text_only_inference(self):         """Test that the processor works c...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ... AutoTokenizer, Lfm2VlProcessor from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `text_split_images`

Occurrences: 5

Context: ...mage_cols, add_thumbnail, image_seq_len):         text_split_images = [self.image_start_token_id]         num_patches...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `text_str`

Occurrences: 12

Context: ...or_kwargs)          image_str = "<image>"         text_str = "In this image, we see"         text = image_st...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `tile_seq_len`

Occurrences: 2

Context: ...cessor.image_processor.encoder_patch_size         tile_seq_len = math.ceil(num_patches_tile / processor.image_pr...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `tile_size`

Occurrences: 2

Context: ...processor = Lfm2VlImageProcessorFast(             tile_size=14,             min_image_tokens=2,             m...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `tokenized_sentence`

Occurrences: 10

Context: ...ges=self.small_image)          # fmt: off         tokenized_sentence = processor.tokenizer(text_str, add_special_token...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...empfile import unittest  import numpy as np  from transformers import AutoTokenizer, Lfm2VlProcessor from transf...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ormers import AutoTokenizer, Lfm2VlProcessor from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torchvision_available, is_vision_availa...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `unittest`

Occurrences: 2

Context: ... import math import shutil import tempfile import unittest  import numpy as np  from transformers import Aut...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `use_image_special_tokens`

Occurrences: 1

Context: ...es=self.high_res_image, add_special_tokens=False, use_image_special_tokens=True, do_image_splitting=False)         tokenized...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

### `use_thumbnail`

Occurrences: 1

Context: ...            max_pixels_tolerance=2.0,             use_thumbnail=True,             do_image_splitting=True,       ...

[View in documentation](test_processing_lfm2_vl.py_docs.md)

