# Keywords: test_processing_florence2.py

**File**: `tests/models/florence2/test_processing_florence2.py`
**Keywords extracted**: 79

---

## Keyword Index

### `AutoProcessor`

Occurrences: 3

Context: ...empfile import unittest  from transformers import AutoProcessor, BartTokenizerFast, Florence2Processor from trans...

[View in documentation](test_processing_florence2.py_docs.md)

### `BartTokenizerFast`

Occurrences: 2

Context: ...unittest  from transformers import AutoProcessor, BartTokenizerFast, Florence2Processor from transformers.testing_uti...

[View in documentation](test_processing_florence2.py_docs.md)

### `CLIPImageProcessor`

Occurrences: 2

Context: ..._vision_available():     from transformers import CLIPImageProcessor   @require_torch @require_vision class Florence2P...

[View in documentation](test_processing_florence2.py_docs.md)

### `Florence2ProcessorTest`

Occurrences: 1

Context: ...eProcessor   @require_torch @require_vision class Florence2ProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_florence2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_florence2.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin   if is_torch_available():     import torch  if i...

[View in documentation](test_processing_florence2.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ence2ProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = Florence2Processor      @...

[View in documentation](test_processing_florence2.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...sk token not alone         with self.assertRaises(ValueError):             processor._construct_prompts("<OCR>...

[View in documentation](test_processing_florence2.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...oken_id = tokenizer.encode(tokenizer.image_token, add_special_tokens=False)[0]         tokenizer.extra_special_tokens ...

[View in documentation](test_processing_florence2.py_docs.md)

### `allow_empty_phrase`

Occurrences: 4

Context: ...      text_without_phrase, image_size=image_size, allow_empty_phrase=True         )         EXPECTED_PARSED_TEXT_WITHO...

[View in documentation](test_processing_florence2.py_docs.md)

### `area_threshold`

Occurrences: 3

Context: ...d+)><loc_(\d+)><loc_(\d+)>",                     "area_threshold": 0.0,                 },                 "phrase...

[View in documentation](test_processing_florence2.py_docs.md)

### `banned_grounding_tokens`

Occurrences: 1

Context: ...         },                 "phrase_grounding": {"banned_grounding_tokens": ["the image"]},                 "pure_text": {}...

[View in documentation](test_processing_florence2.py_docs.md)

### `blacklisted_text`

Occurrences: 2

Context: ...)          # Test with blacklisted phrase         blacklisted_text = "the image<loc_100><loc_100><loc_200><loc_200>"...

[View in documentation](test_processing_florence2.py_docs.md)

### `cap_result`

Occurrences: 2

Context: ... task         text = "<s>Hello world</s>"         cap_result = processor.post_process_generation(text=text, ta...

[View in documentation](test_processing_florence2.py_docs.md)

### `cat_name`

Occurrences: 9

Context: ...SE = [             {"bbox": [53, 334, 933, 775], "cat_name": ""},             {"bbox": [711, 203, 906, 546],...

[View in documentation](test_processing_florence2.py_docs.md)

### `dequantized_boxes`

Occurrences: 2

Context: ...ssor.post_processor.quantize(boxes, size)         dequantized_boxes = processor.post_processor.dequantize(quantized_b...

[View in documentation](test_processing_florence2.py_docs.md)

### `dequantized_points`

Occurrences: 2

Context: ...sor.post_processor.quantize(points, size)         dequantized_points = processor.post_processor.dequantize(quantized_p...

[View in documentation](test_processing_florence2.py_docs.md)

### `description_with_bboxes`

Occurrences: 2

Context: ...                "pure_text": {},                 "description_with_bboxes": {},                 "description_with_polygons"...

[View in documentation](test_processing_florence2.py_docs.md)

### `description_with_bboxes_or_polygons`

Occurrences: 1

Context: ...},                 "bboxes": {},                 "description_with_bboxes_or_polygons": {},             }         }      def get_tokeni...

[View in documentation](test_processing_florence2.py_docs.md)

### `description_with_polygons`

Occurrences: 1

Context: ...  "description_with_bboxes": {},                 "description_with_polygons": {},                 "polygons": {},            ...

[View in documentation](test_processing_florence2.py_docs.md)

### `extra_special_tokens`

Occurrences: 1

Context: ...n, add_special_tokens=False)[0]         tokenizer.extra_special_tokens = {"image_token": "<image>"}         processor_kw...

[View in documentation](test_processing_florence2.py_docs.md)

### `from_pretrained`

Occurrences: 11

Context: ...p()          image_processor = CLIPImageProcessor.from_pretrained("florence-community/Florence-2-base")         ima...

[View in documentation](test_processing_florence2.py_docs.md)

### `get_image_processor`

Occurrences: 1

Context: ...ned(self.tmpdirname, **kwargs).tokenizer      def get_image_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_florence2.py_docs.md)

### `get_tokenizer`

Occurrences: 1

Context: ...r_polygons": {},             }         }      def get_tokenizer(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_florence2.py_docs.md)

### `ignore_errors`

Occurrences: 1

Context: ...Class(cls):         shutil.rmtree(cls.tmpdirname, ignore_errors=True)      def test_construct_prompts(self):     ...

[View in documentation](test_processing_florence2.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...     cls.tmpdirname = tempfile.mkdtemp()          image_processor = CLIPImageProcessor.from_pretrained("florence-co...

[View in documentation](test_processing_florence2.py_docs.md)

### `image_seq_length`

Occurrences: 1

Context: ...mmunity/Florence-2-base")         image_processor.image_seq_length = 0         tokenizer = BartTokenizerFast.from_pr...

[View in documentation](test_processing_florence2.py_docs.md)

### `image_size`

Occurrences: 25

Context: ...309><loc_774><loc_709><loc_577></s><pad>"         image_size = (1000, 1000)         parsed_text_without_phrase...

[View in documentation](test_processing_florence2.py_docs.md)

### `image_token`

Occurrences: 5

Context: ...nce-community/Florence-2-base")         tokenizer.image_token = "<image>"         tokenizer.image_token_id = to...

[View in documentation](test_processing_florence2.py_docs.md)

### `image_token_id`

Occurrences: 1

Context: ...kenizer.image_token = "<image>"         tokenizer.image_token_id = tokenizer.encode(tokenizer.image_token, add_spe...

[View in documentation](test_processing_florence2.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_torch_available, is_vision_available  from ...test_processing_com...

[View in documentation](test_processing_florence2.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_florence2.py_docs.md)

### `ocr_result`

Occurrences: 2

Context: ...100><loc_200><loc_200><loc_100><loc_200>"         ocr_result = processor.post_process_generation(text=text, ta...

[View in documentation](test_processing_florence2.py_docs.md)

### `od_result`

Occurrences: 2

Context: ... "car<loc_53><loc_334><loc_933><loc_775>"         od_result = processor.post_process_generation(text=text, ta...

[View in documentation](test_processing_florence2.py_docs.md)

### `parse_description_with_bboxes_from_text_and_spans`

Occurrences: 2

Context: ...ed_text_without_phrase = processor.post_processor.parse_description_with_bboxes_from_text_and_spans(             text_without_phrase, image_size=imag...

[View in documentation](test_processing_florence2.py_docs.md)

### `parse_description_with_polygons_from_text_and_spans`

Occurrences: 2

Context: ...ed_text_without_phrase = processor.post_processor.parse_description_with_polygons_from_text_and_spans(             text_without_phrase, image_size=imag...

[View in documentation](test_processing_florence2.py_docs.md)

### `parse_ocr_from_text_and_spans`

Occurrences: 2

Context: ..., 1000)         parsed = processor.post_processor.parse_ocr_from_text_and_spans(             text, pattern=None, image_size=image...

[View in documentation](test_processing_florence2.py_docs.md)

### `parse_phrase_grounding_from_text_and_spans`

Occurrences: 2

Context: ..., 1000)         parsed = processor.post_processor.parse_phrase_grounding_from_text_and_spans(text, image_size=image_size)         EXPECTED_PAR...

[View in documentation](test_processing_florence2.py_docs.md)

### `parsed_blacklisted`

Occurrences: 2

Context: ...mage<loc_100><loc_100><loc_200><loc_200>"         parsed_blacklisted = processor.post_processor.parse_phrase_grounding...

[View in documentation](test_processing_florence2.py_docs.md)

### `parsed_small`

Occurrences: 2

Context: ...oc_2><loc_2><loc_2><loc_2><loc_1><loc_1>"         parsed_small = processor.post_processor.parse_ocr_from_text_an...

[View in documentation](test_processing_florence2.py_docs.md)

### `parsed_text_with_phrase`

Occurrences: 4

Context: ...      )         image_size = (1000, 1000)         parsed_text_with_phrase = processor.post_processor.parse_description_with...

[View in documentation](test_processing_florence2.py_docs.md)

### `parsed_text_without_phrase`

Occurrences: 4

Context: ...><pad>"         image_size = (1000, 1000)         parsed_text_without_phrase = processor.post_processor.parse_description_with...

[View in documentation](test_processing_florence2.py_docs.md)

### `phrase_grounding`

Occurrences: 1

Context: ...eshold": 0.0,                 },                 "phrase_grounding": {"banned_grounding_tokens": ["the image"]},    ...

[View in documentation](test_processing_florence2.py_docs.md)

### `post_process_generation`

Occurrences: 3

Context: ...s>Hello world</s>"         cap_result = processor.post_process_generation(text=text, task="<CAPTION>", image_size=None)    ...

[View in documentation](test_processing_florence2.py_docs.md)

### `post_processor`

Occurrences: 13

Context: ...= (800, 1200)         quantized_boxes = processor.post_processor.quantize(boxes, size)         dequantized_boxes =...

[View in documentation](test_processing_florence2.py_docs.md)

### `post_processor_config`

Occurrences: 1

Context: ...e_processor_dict():         return {             "post_processor_config": {                 "ocr": {                     ...

[View in documentation](test_processing_florence2.py_docs.md)

### `prepare_processor_dict`

Occurrences: 2

Context: ...token": "<image>"}         processor_kwargs = cls.prepare_processor_dict()         processor = Florence2Processor(image_pr...

[View in documentation](test_processing_florence2.py_docs.md)

### `processor_class`

Occurrences: 8

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = Florence2Processor      @classmethod     def se...

[View in documentation](test_processing_florence2.py_docs.md)

### `processor_kwargs`

Occurrences: 2

Context: ...ecial_tokens = {"image_token": "<image>"}         processor_kwargs = cls.prepare_processor_dict()         processor ...

[View in documentation](test_processing_florence2.py_docs.md)

### `pure_text`

Occurrences: 2

Context: ...ounding_tokens": ["the image"]},                 "pure_text": {},                 "description_with_bboxes": ...

[View in documentation](test_processing_florence2.py_docs.md)

### `quad_box`

Occurrences: 2

Context: ...  )         EXPECTED_PARSED_OCR = [             {"quad_box": [100, 100, 200, 100, 200, 200, 100, 200], "text...

[View in documentation](test_processing_florence2.py_docs.md)

### `quad_boxes`

Occurrences: 1

Context: ...OCR_RESULT = {             "<OCR_WITH_REGION>": {"quad_boxes": [[100, 100, 200, 100, 200, 200, 100, 200]], "la...

[View in documentation](test_processing_florence2.py_docs.md)

### `quantized_boxes`

Occurrences: 2

Context: ...e=torch.int32)         size = (800, 1200)         quantized_boxes = processor.post_processor.quantize(boxes, size) ...

[View in documentation](test_processing_florence2.py_docs.md)

### `quantized_points`

Occurrences: 2

Context: ...0, 400], [850, 1250]], dtype=torch.int32)         quantized_points = processor.post_processor.quantize(points, size)...

[View in documentation](test_processing_florence2.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...2Processor from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_processing_florence2.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_processing_florence2.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ... tokenizer, **processor_kwargs)         processor.save_pretrained(cls.tmpdirname)         cls.image_token = process...

[View in documentation](test_processing_florence2.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...ss = Florence2Processor      @classmethod     def setUpClass(cls):         cls.tmpdirname = tempfile.mkdtemp()...

[View in documentation](test_processing_florence2.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...sions and # limitations under the License. import shutil import tempfile import unittest  from transformer...

[View in documentation](test_processing_florence2.py_docs.md)

### `small_text`

Occurrences: 2

Context: ...     # Test with area threshold filtering         small_text = "Small<loc_1><loc_1><loc_2><loc_2><loc_2><loc_2...

[View in documentation](test_processing_florence2.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...kwargs).image_processor      @classmethod     def tearDownClass(cls):         shutil.rmtree(cls.tmpdirname, ignor...

[View in documentation](test_processing_florence2.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...mitations under the License. import shutil import tempfile import unittest  from transformers import AutoPro...

[View in documentation](test_processing_florence2.py_docs.md)

### `test_construct_prompts`

Occurrences: 1

Context: ...tree(cls.tmpdirname, ignore_errors=True)      def test_construct_prompts(self):         processor = self.processor_class.f...

[View in documentation](test_processing_florence2.py_docs.md)

### `test_post_process_generation`

Occurrences: 1

Context: ...lacklisted, EXPECTED_PARSED_BLACKLISTED)      def test_post_process_generation(self):         processor = self.processor_class.f...

[View in documentation](test_processing_florence2.py_docs.md)

### `test_post_process_parse_description_with_bboxes_from_text_and_spans`

Occurrences: 1

Context: ...uantize(torch.tensor([[1, 2, 3]]), size)      def test_post_process_parse_description_with_bboxes_from_text_and_spans(self):         processor = self.processor_class.f...

[View in documentation](test_processing_florence2.py_docs.md)

### `test_post_process_parse_description_with_polygons_from_text_and_spans`

Occurrences: 1

Context: ...hrase, EXPECTED_PARSED_TEXT_WITH_PHRASE)      def test_post_process_parse_description_with_polygons_from_text_and_spans(self):         processor = self.processor_class.f...

[View in documentation](test_processing_florence2.py_docs.md)

### `test_post_process_parse_ocr_from_text_and_spans`

Occurrences: 1

Context: ...hrase, EXPECTED_PARSED_TEXT_WITH_PHRASE)      def test_post_process_parse_ocr_from_text_and_spans(self):         processor = self.processor_class.f...

[View in documentation](test_processing_florence2.py_docs.md)

### `test_post_process_parse_phrase_grounding_from_text_and_spans`

Occurrences: 1

Context: ...parsed_small, EXPECTED_PARSED_OCR_SMALL)      def test_post_process_parse_phrase_grounding_from_text_and_spans(self):         processor = self.processor_class.f...

[View in documentation](test_processing_florence2.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_processing_common import ProcessorTesterMixin   if is_torch_availab...

[View in documentation](test_processing_florence2.py_docs.md)

### `test_quantizer_quantize_dequantize`

Occurrences: 1

Context: ...r._construct_prompts("<OCR> extra text")      def test_quantizer_quantize_dequantize(self):         processor = self.processor_class.f...

[View in documentation](test_processing_florence2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...kenizerFast, Florence2Processor from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_processing_florence2.py_docs.md)

### `text_with_phrase`

Occurrences: 4

Context: ...se, EXPECTED_PARSED_TEXT_WITHOUT_PHRASE)          text_with_phrase = (             "</s><s>car<loc_53><loc_334><loc_...

[View in documentation](test_processing_florence2.py_docs.md)

### `text_without_phrase`

Occurrences: 4

Context: ...or_class.from_pretrained(self.tmpdirname)         text_without_phrase = "</s><s><loc_53><loc_334><loc_933><loc_775><loc...

[View in documentation](test_processing_florence2.py_docs.md)

### `torch`

Occurrences: 12

Context: ...TesterMixin   if is_torch_available():     import torch  if is_vision_available():     from transformers ...

[View in documentation](test_processing_florence2.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...port shutil import tempfile import unittest  from transformers import AutoProcessor, BartTokenizerFast, Florence...

[View in documentation](test_processing_florence2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...essor, BartTokenizerFast, Florence2Processor from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_processing_florence2.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_processing_florence2.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...the License. import shutil import tempfile import unittest  from transformers import AutoProcessor, BartToke...

[View in documentation](test_processing_florence2.py_docs.md)

