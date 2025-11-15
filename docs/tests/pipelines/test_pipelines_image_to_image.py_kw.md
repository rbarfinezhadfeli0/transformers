# Keywords: test_pipelines_image_to_image.py

**File**: `tests/pipelines/test_pipelines_image_to_image.py`
**Keywords extracted**: 25

---

## Keyword Index

### `AutoImageProcessor`

Occurrences: 2

Context: ...mport (     MODEL_FOR_IMAGE_TO_IMAGE_MAPPING,     AutoImageProcessor,     AutoModelForImageToImage,     ImageToImagePi...

[View in documentation](test_pipelines_image_to_image.py_docs.md)

### `AutoModelForImageToImage`

Occurrences: 2

Context: ...AGE_TO_IMAGE_MAPPING,     AutoImageProcessor,     AutoModelForImageToImage,     ImageToImagePipeline,     is_vision_availabl...

[View in documentation](test_pipelines_image_to_image.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_pipelines_image_to_image.py_docs.md)

### `Image`

Occurrences: 7

Context: ...)   if is_vision_available():     from PIL import Image  else:      class Image:         @staticmethod   ...

[View in documentation](test_pipelines_image_to_image.py_docs.md)

### `ImageToImagePipeline`

Occurrences: 2

Context: ...ImageProcessor,     AutoModelForImageToImage,     ImageToImagePipeline,     is_vision_available,     pipeline, ) from tr...

[View in documentation](test_pipelines_image_to_image.py_docs.md)

### `ImageToImagePipelineTests`

Occurrences: 1

Context: ...ipeline_test @require_torch @require_vision class ImageToImagePipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR...

[View in documentation](test_pipelines_image_to_image.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...e_vision class ImageToImagePipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR_IMAGE_TO_IMAGE_MA...

[View in documentation](test_pipelines_image_to_image.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...r-x2-64"         model = AutoModelForImageToImage.from_pretrained(model_id)         image_processor = AutoImageProc...

[View in documentation](test_pipelines_image_to_image.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...ForImageToImage.from_pretrained(model_id)         image_processor = AutoImageProcessor.from_pretrained(model_id)   ...

[View in documentation](test_pipelines_image_to_image.py_docs.md)

### `is_pipeline_test`

Occurrences: 2

Context: ...e, ) from transformers.testing_utils import (     is_pipeline_test,     require_torch,     require_vision,     slow,...

[View in documentation](test_pipelines_image_to_image.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...delForImageToImage,     ImageToImagePipeline,     is_vision_available,     pipeline, ) from transformers.testing_utils ...

[View in documentation](test_pipelines_image_to_image.py_docs.md)

### `model_id`

Occurrences: 5

Context: ...def test_pipeline(self, dtype="float32"):         model_id = "caidas/swin2SR-classical-sr-x2-64"         ups...

[View in documentation](test_pipelines_image_to_image.py_docs.md)

### `model_mapping`

Occurrences: 1

Context: ...ImageToImagePipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR_IMAGE_TO_IMAGE_MAPPING     examples =...

[View in documentation](test_pipelines_image_to_image.py_docs.md)

### `open`

Occurrences: 2

Context: ...   class Image:         @staticmethod         def open(*args, **kwargs):             pass   @is_pipeline...

[View in documentation](test_pipelines_image_to_image.py_docs.md)

### `require_torch`

Occurrences: 5

Context: ....testing_utils import (     is_pipeline_test,     require_torch,     require_vision,     slow, )   if is_vision_a...

[View in documentation](test_pipelines_image_to_image.py_docs.md)

### `require_vision`

Occurrences: 5

Context: ...rt (     is_pipeline_test,     require_torch,     require_vision,     slow, )   if is_vision_available():     from...

[View in documentation](test_pipelines_image_to_image.py_docs.md)

### `test_pipeline`

Occurrences: 2

Context: ...quire_torch     @require_vision     @slow     def test_pipeline(self, dtype="float32"):         model_id = "caida...

[View in documentation](test_pipelines_image_to_image.py_docs.md)

### `test_pipeline_fp16`

Occurrences: 1

Context: ...quire_torch     @require_vision     @slow     def test_pipeline_fp16(self):         self.test_pipeline(dtype="float16"...

[View in documentation](test_pipelines_image_to_image.py_docs.md)

### `test_pipeline_model_processor`

Occurrences: 1

Context: ...quire_torch     @require_vision     @slow     def test_pipeline_model_processor(self):         model_id = "caidas/swin2SR-classic...

[View in documentation](test_pipelines_image_to_image.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...sion_available,     pipeline, ) from transformers.testing_utils import (     is_pipeline_test,     require_torch,...

[View in documentation](test_pipelines_image_to_image.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...examples = [         Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png"),         "http://images.c...

[View in documentation](test_pipelines_image_to_image.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...tations under the License.  import unittest  from transformers import (     MODEL_FOR_IMAGE_TO_IMAGE_MAPPING,   ...

[View in documentation](test_pipelines_image_to_image.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ne,     is_vision_available,     pipeline, ) from transformers.testing_utils import (     is_pipeline_test,     require_torch,...

[View in documentation](test_pipelines_image_to_image.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest  from transformers import (     MODEL_FOR_IMAGE_T...

[View in documentation](test_pipelines_image_to_image.py_docs.md)

### `upscaled_list`

Occurrences: 10

Context: ...e-to-image", model=model_id, dtype=dtype)         upscaled_list = upscaler(self.examples)          self.assertEqu...

[View in documentation](test_pipelines_image_to_image.py_docs.md)

