# Keywords: test_pipelines_mask_generation.py

**File**: `tests/pipelines/test_pipelines_mask_generation.py`
**Keywords extracted**: 40

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_pipelines_mask_generation.py_docs.md)

### `Image`

Occurrences: 4

Context: ...e   if is_vision_available():     from PIL import Image else:      class Image:         @staticmethod    ...

[View in documentation](test_pipelines_mask_generation.py_docs.md)

### `MODEL_FOR_MASK_GENERATION_MAPPING`

Occurrences: 5

Context: ... insecure_hashlib  from transformers import (     MODEL_FOR_MASK_GENERATION_MAPPING,     is_torch_available,     is_vision_available,...

[View in documentation](test_pipelines_mask_generation.py_docs.md)

### `MaskGenerationPipeline`

Occurrences: 2

Context: ...   pipeline, ) from transformers.pipelines import MaskGenerationPipeline from transformers.testing_utils import (     Expe...

[View in documentation](test_pipelines_mask_generation.py_docs.md)

### `MaskGenerationPipelineTests`

Occurrences: 1

Context: ...ipeline_test @require_vision @require_torch class MaskGenerationPipelineTests(unittest.TestCase):     model_mapping = dict(list...

[View in documentation](test_pipelines_mask_generation.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ..._torch class MaskGenerationPipelineTests(unittest.TestCase):     model_mapping = dict(list(MODEL_FOR_MASK_GE...

[View in documentation](test_pipelines_mask_generation.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: ...nizer=None,         image_processor=None,         feature_extractor=None,         processor=None,         dtype="floa...

[View in documentation](test_pipelines_mask_generation.py_docs.md)

### `get_expectation`

Occurrences: 1

Context: ...shape': (480, 640)}, 'scores': 0.8872}         }).get_expectation()          self.assertEqual(             nested_s...

[View in documentation](test_pipelines_mask_generation.py_docs.md)

### `get_test_pipeline`

Occurrences: 1

Context: ...DEL_FOR_MASK_GENERATION_MAPPING else [])      def get_test_pipeline(         self,         model,         tokenizer=N...

[View in documentation](test_pipelines_mask_generation.py_docs.md)

### `hashimage`

Occurrences: 2

Context: ...def open(*args, **kwargs):             pass   def hashimage(image: Image) -> str:     m = insecure_hashlib.md...

[View in documentation](test_pipelines_mask_generation.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...icense.  import unittest  import numpy as np from huggingface_hub.utils import insecure_hashlib  from transformers ...

[View in documentation](test_pipelines_mask_generation.py_docs.md)

### `huggingface_hub.utils`

Occurrences: 1

Context: ...icense.  import unittest  import numpy as np from huggingface_hub.utils import insecure_hashlib  from transformers import...

[View in documentation](test_pipelines_mask_generation.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...f,         model,         tokenizer=None,         image_processor=None,         feature_extractor=None,         pro...

[View in documentation](test_pipelines_mask_generation.py_docs.md)

### `image_segmenter`

Occurrences: 6

Context: ...sor=None,         dtype="float32",     ):         image_segmenter = MaskGenerationPipeline(             model=model...

[View in documentation](test_pipelines_mask_generation.py_docs.md)

### `insecure_hashlib`

Occurrences: 2

Context: ...ort numpy as np from huggingface_hub.utils import insecure_hashlib  from transformers import (     MODEL_FOR_MASK_GE...

[View in documentation](test_pipelines_mask_generation.py_docs.md)

### `is_pipeline_test`

Occurrences: 2

Context: ...mers.testing_utils import (     Expectations,     is_pipeline_test,     nested_simplify,     require_torch,     requ...

[View in documentation](test_pipelines_mask_generation.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...port (     MODEL_FOR_MASK_GENERATION_MAPPING,     is_torch_available,     is_vision_available,     pipeline, ) from tr...

[View in documentation](test_pipelines_mask_generation.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...K_GENERATION_MAPPING,     is_torch_available,     is_vision_available,     pipeline, ) from transformers.pipelines impo...

[View in documentation](test_pipelines_mask_generation.py_docs.md)

### `last_output`

Occurrences: 2

Context: ...utputs["scores"][i]}]          # fmt: off         last_output = Expectations({             ("xpu", None): {'mas...

[View in documentation](test_pipelines_mask_generation.py_docs.md)

### `mask_generator`

Occurrences: 1

Context: ...r: Implement me")     def run_pipeline_test(self, mask_generator, examples):         pass      @slow     @require_...

[View in documentation](test_pipelines_mask_generation.py_docs.md)

### `mask_to_test_readable`

Occurrences: 3

Context: ...ge.tobytes())     return m.hexdigest()[:10]   def mask_to_test_readable(mask: Image) -> dict:     npimg = np.array(mask) ...

[View in documentation](test_pipelines_mask_generation.py_docs.md)

### `model_id`

Occurrences: 2

Context: ...h     @slow     def test_threshold(self):         model_id = "facebook/sam-vit-huge"         image_segmenter...

[View in documentation](test_pipelines_mask_generation.py_docs.md)

### `model_mapping`

Occurrences: 1

Context: ...skGenerationPipelineTests(unittest.TestCase):     model_mapping = dict(list(MODEL_FOR_MASK_GENERATION_MAPPING.ite...

[View in documentation](test_pipelines_mask_generation.py_docs.md)

### `nested_simplify`

Occurrences: 3

Context: ...ort (     Expectations,     is_pipeline_test,     nested_simplify,     require_torch,     require_vision,     slow,...

[View in documentation](test_pipelines_mask_generation.py_docs.md)

### `new_output`

Occurrences: 6

Context: ...tch=256)          # Shortening by hashing         new_output = []         for i, o in enumerate(outputs["masks...

[View in documentation](test_pipelines_mask_generation.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...tions under the License.  import unittest  import numpy as np from huggingface_hub.utils import insecure_...

[View in documentation](test_pipelines_mask_generation.py_docs.md)

### `open`

Occurrences: 1

Context: ...   class Image:         @staticmethod         def open(*args, **kwargs):             pass   def hashimag...

[View in documentation](test_pipelines_mask_generation.py_docs.md)

### `points_per_batch`

Occurrences: 2

Context: ...images.cocodataset.org/val2017/000000039769.jpg", points_per_batch=256)          # Shortening by hashing         new...

[View in documentation](test_pipelines_mask_generation.py_docs.md)

### `pred_iou_thresh`

Occurrences: 1

Context: ...images.cocodataset.org/val2017/000000039769.jpg", pred_iou_thresh=1, points_per_batch=256         )          # Shor...

[View in documentation](test_pipelines_mask_generation.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...s,     is_pipeline_test,     nested_simplify,     require_torch,     require_vision,     slow, )   if is_torch_av...

[View in documentation](test_pipelines_mask_generation.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...test,     nested_simplify,     require_torch,     require_vision,     slow, )   if is_torch_available():     from ...

[View in documentation](test_pipelines_mask_generation.py_docs.md)

### `run_pipeline_test`

Occurrences: 1

Context: ...skip(reason="TODO @Arthur: Implement me")     def run_pipeline_test(self, mask_generator, examples):         pass    ...

[View in documentation](test_pipelines_mask_generation.py_docs.md)

### `test_small_model_pt`

Occurrences: 1

Context: ...       pass      @slow     @require_torch     def test_small_model_pt(self):         image_segmenter = pipeline("mask-g...

[View in documentation](test_pipelines_mask_generation.py_docs.md)

### `test_threshold`

Occurrences: 1

Context: ...  # fmt: on      @require_torch     @slow     def test_threshold(self):         model_id = "facebook/sam-vit-huge"...

[View in documentation](test_pipelines_mask_generation.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...s import MaskGenerationPipeline from transformers.testing_utils import (     Expectations,     is_pipeline_test, ...

[View in documentation](test_pipelines_mask_generation.py_docs.md)

### `tests_samples`

Occurrences: 2

Context: ... image_segmenter, [             "./tests/fixtures/tests_samples/COCO/000000039769.png",             "./tests/fixt...

[View in documentation](test_pipelines_mask_generation.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ggingface_hub.utils import insecure_hashlib  from transformers import (     MODEL_FOR_MASK_GENERATION_MAPPING,  ...

[View in documentation](test_pipelines_mask_generation.py_docs.md)

### `transformers.pipelines`

Occurrences: 1

Context: ...le,     is_vision_available,     pipeline, ) from transformers.pipelines import MaskGenerationPipeline from transformers.t...

[View in documentation](test_pipelines_mask_generation.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...mers.pipelines import MaskGenerationPipeline from transformers.testing_utils import (     Expectations,     is_pipeline_test, ...

[View in documentation](test_pipelines_mask_generation.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ions and # limitations under the License.  import unittest  import numpy as np from huggingface_hub.utils im...

[View in documentation](test_pipelines_mask_generation.py_docs.md)

