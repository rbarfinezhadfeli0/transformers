# Keywords: test_pipelines_image_text_to_text.py

**File**: `tests/pipelines/test_pipelines_image_text_to_text.py`
**Keywords extracted**: 43

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_pipelines_image_text_to_text.py_docs.md)

### `Image`

Occurrences: 3

Context: ...Y   if is_vision_available():     from PIL import Image else:      class Image:         @staticmethod    ...

[View in documentation](test_pipelines_image_text_to_text.py_docs.md)

### `ImageTextToTextPipeline`

Occurrences: 2

Context: ...sion_available from transformers.pipelines import ImageTextToTextPipeline, pipeline from transformers.testing_utils import ...

[View in documentation](test_pipelines_image_text_to_text.py_docs.md)

### `ImageTextToTextPipelineTests`

Occurrences: 1

Context: ...   pass   @is_pipeline_test @require_vision class ImageTextToTextPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR...

[View in documentation](test_pipelines_image_text_to_text.py_docs.md)

### `MODEL_FOR_IMAGE_TEXT_TO_TEXT_MAPPING`

Occurrences: 2

Context: ... base64 import unittest  from transformers import MODEL_FOR_IMAGE_TEXT_TO_TEXT_MAPPING, is_vision_available from transformers.pipelines ...

[View in documentation](test_pipelines_image_text_to_text.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ision class ImageTextToTextPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR_IMAGE_TEXT_TO_TEX...

[View in documentation](test_pipelines_image_text_to_text.py_docs.md)

### `base64`

Occurrences: 3

Context: ...ions and # limitations under the License.  import base64 import unittest  from transformers import MODEL_F...

[View in documentation](test_pipelines_image_text_to_text.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ...hed = pipe([image, image], text=[prompt, prompt], batch_size=2, max_new_tokens=10)         self.assertEqual(ou...

[View in documentation](test_pipelines_image_text_to_text.py_docs.md)

### `generated_text`

Occurrences: 12

Context: ...      [                 {"input_text": ANY(str), "generated_text": ANY(str)},             ],         )      @requi...

[View in documentation](test_pipelines_image_text_to_text.py_docs.md)

### `get_test_pipeline`

Occurrences: 1

Context: ...g = MODEL_FOR_IMAGE_TEXT_TO_TEXT_MAPPING      def get_test_pipeline(self, model, tokenizer, processor, image_processo...

[View in documentation](test_pipelines_image_text_to_text.py_docs.md)

### `image_chicago`

Occurrences: 2

Context: ...tatue-of-Liberty-Island-New-York-Bay.jpg"         image_chicago = "https://cdn.britannica.com/59/94459-050-DBA424...

[View in documentation](test_pipelines_image_text_to_text.py_docs.md)

### `image_file`

Occurrences: 2

Context: ...es/tests_samples/COCO/000000039769.png", "rb") as image_file:             base64_image = base64.b64encode(imag...

[View in documentation](test_pipelines_image_text_to_text.py_docs.md)

### `image_ny`

Occurrences: 2

Context: ..."llava-hf/llava-interleave-qwen-0.5b-hf")         image_ny = "https://cdn.britannica.com/61/93061-050-99147D...

[View in documentation](test_pipelines_image_text_to_text.py_docs.md)

### `image_processor`

Occurrences: 1

Context: ..._test_pipeline(self, model, tokenizer, processor, image_processor, dtype="float32"):         pipe = ImageTextToText...

[View in documentation](test_pipelines_image_text_to_text.py_docs.md)

### `image_token`

Occurrences: 4

Context: ...rocessor, dtype=dtype, max_new_tokens=10)         image_token = getattr(processor.tokenizer, "image_token", "")...

[View in documentation](test_pipelines_image_text_to_text.py_docs.md)

### `image_url`

Occurrences: 4

Context: ...               {                         "type": "image_url",                         "image_url": {         ...

[View in documentation](test_pipelines_image_text_to_text.py_docs.md)

### `input_text`

Occurrences: 10

Context: ...         outputs,             [                 {"input_text": ANY(str), "generated_text": ANY(str)},         ...

[View in documentation](test_pipelines_image_text_to_text.py_docs.md)

### `is_pipeline_test`

Occurrences: 2

Context: ...line from transformers.testing_utils import (     is_pipeline_test,     require_torch,     require_vision,     slow,...

[View in documentation](test_pipelines_image_text_to_text.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...mers import MODEL_FOR_IMAGE_TEXT_TO_TEXT_MAPPING, is_vision_available from transformers.pipelines import ImageTextToTex...

[View in documentation](test_pipelines_image_text_to_text.py_docs.md)

### `max_new_tokens`

Occurrences: 8

Context: ...ne(model=model, processor=processor, dtype=dtype, max_new_tokens=10)         image_token = getattr(processor.token...

[View in documentation](test_pipelines_image_text_to_text.py_docs.md)

### `model_mapping`

Occurrences: 1

Context: ...geTextToTextPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR_IMAGE_TEXT_TO_TEXT_MAPPING      def g...

[View in documentation](test_pipelines_image_text_to_text.py_docs.md)

### `open`

Occurrences: 3

Context: ...   class Image:         @staticmethod         def open(*args, **kwargs):             pass   @is_pipeline...

[View in documentation](test_pipelines_image_text_to_text.py_docs.md)

### `outputs_batched`

Occurrences: 2

Context: ...text=[prompt, prompt], max_new_tokens=10)         outputs_batched = pipe([image, image], text=[prompt, prompt], bat...

[View in documentation](test_pipelines_image_text_to_text.py_docs.md)

### `require_torch`

Occurrences: 9

Context: ....testing_utils import (     is_pipeline_test,     require_torch,     require_vision,     slow, )  from .test_pipe...

[View in documentation](test_pipelines_image_text_to_text.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...rt (     is_pipeline_test,     require_torch,     require_vision,     slow, )  from .test_pipelines_common import ...

[View in documentation](test_pipelines_image_text_to_text.py_docs.md)

### `return_full_text`

Occurrences: 4

Context: ... = pipe([image_ny, image_chicago], text=messages, return_full_text=True, max_new_tokens=10)         self.assertEqual...

[View in documentation](test_pipelines_image_text_to_text.py_docs.md)

### `run_pipeline_test`

Occurrences: 1

Context: ...         ]         return pipe, examples      def run_pipeline_test(self, pipe, examples):         outputs = pipe(exa...

[View in documentation](test_pipelines_image_text_to_text.py_docs.md)

### `test_consistent_batching_behaviour`

Occurrences: 1

Context: ...         ],         )      @require_torch     def test_consistent_batching_behaviour(self):         pipe = pipeline("image-text-to-tex...

[View in documentation](test_pipelines_image_text_to_text.py_docs.md)

### `test_model_pt_chat_template`

Occurrences: 1

Context: ...ts_batched)      @slow     @require_torch     def test_model_pt_chat_template(self):         pipe = pipeline("image-text-to-tex...

[View in documentation](test_pipelines_image_text_to_text.py_docs.md)

### `test_model_pt_chat_template_continue_final_message`

Occurrences: 1

Context: ...,         )      @slow     @require_torch     def test_model_pt_chat_template_continue_final_message(self):         pipe = pipeline("image-text-to-tex...

[View in documentation](test_pipelines_image_text_to_text.py_docs.md)

### `test_model_pt_chat_template_image_url`

Occurrences: 1

Context: ...,         )      @slow     @require_torch     def test_model_pt_chat_template_image_url(self):         pipe = pipeline("image-text-to-tex...

[View in documentation](test_pipelines_image_text_to_text.py_docs.md)

### `test_model_pt_chat_template_image_url_base64`

Occurrences: 1

Context: ...of a city")      @slow     @require_torch     def test_model_pt_chat_template_image_url_base64(self):         with open("./tests/fixtures/tests_...

[View in documentation](test_pipelines_image_text_to_text.py_docs.md)

### `test_model_pt_chat_template_new_text`

Occurrences: 1

Context: ...,         )      @slow     @require_torch     def test_model_pt_chat_template_new_text(self):         pipe = pipeline("image-text-to-tex...

[View in documentation](test_pipelines_image_text_to_text.py_docs.md)

### `test_pipelines_common`

Occurrences: 1

Context: ...ire_torch,     require_vision,     slow, )  from .test_pipelines_common import ANY   if is_vision_available():     from P...

[View in documentation](test_pipelines_image_text_to_text.py_docs.md)

### `test_small_model_pt_token`

Occurrences: 1

Context: ...         ],         )      @require_torch     def test_small_model_pt_token(self):         pipe = pipeline("image-text-to-tex...

[View in documentation](test_pipelines_image_text_to_text.py_docs.md)

### `test_small_model_pt_token_text_only`

Occurrences: 1

Context: ...         ],         )      @require_torch     def test_small_model_pt_token_text_only(self):         pipe = pipeline("image-text-to-tex...

[View in documentation](test_pipelines_image_text_to_text.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ageTextToTextPipeline, pipeline from transformers.testing_utils import (     is_pipeline_test,     require_torch,...

[View in documentation](test_pipelines_image_text_to_text.py_docs.md)

### `tests_samples`

Occurrences: 5

Context: ...           "images": Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png"),                 "text": ...

[View in documentation](test_pipelines_image_text_to_text.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...the License.  import base64 import unittest  from transformers import MODEL_FOR_IMAGE_TEXT_TO_TEXT_MAPPING, is_v...

[View in documentation](test_pipelines_image_text_to_text.py_docs.md)

### `transformers.pipelines`

Occurrences: 1

Context: ...GE_TEXT_TO_TEXT_MAPPING, is_vision_available from transformers.pipelines import ImageTextToTextPipeline, pipeline from tra...

[View in documentation](test_pipelines_image_text_to_text.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...nes import ImageTextToTextPipeline, pipeline from transformers.testing_utils import (     is_pipeline_test,     require_torch,...

[View in documentation](test_pipelines_image_text_to_text.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...itations under the License.  import base64 import unittest  from transformers import MODEL_FOR_IMAGE_TEXT_TO...

[View in documentation](test_pipelines_image_text_to_text.py_docs.md)

