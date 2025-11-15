# Keywords: test_pipelines_image_to_text.py

**File**: `tests/pipelines/test_pipelines_image_to_text.py`
**Keywords extracted**: 49

---

## Keyword Index

### `BlipForConditionalGeneration`

Occurrences: 2

Context: ...-to-text", model="hf-internal-testing/tiny-random-BlipForConditionalGeneration")         image = "./tests/fixtures/tests_samples...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

### `Dataset`

Occurrences: 2

Context: ...th(prompt))          from torch.utils.data import Dataset          class MyDataset(Dataset):             de...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

### `Image`

Occurrences: 8

Context: ...Y   if is_vision_available():     from PIL import Image else:      class Image:         @staticmethod    ...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

### `ImageToTextPipeline`

Occurrences: 2

Context: ...sion_available from transformers.pipelines import ImageToTextPipeline, pipeline from transformers.testing_utils import ...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

### `ImageToTextPipelineTests`

Occurrences: 1

Context: ...   pass   @is_pipeline_test @require_vision class ImageToTextPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

### `MODEL_FOR_VISION_2_SEQ_MAPPING`

Occurrences: 2

Context: ... unittest  import httpx  from transformers import MODEL_FOR_VISION_2_SEQ_MAPPING, is_vision_available from transformers.pipelines ...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

### `MyDataset`

Occurrences: 2

Context: ...om torch.utils.data import Dataset          class MyDataset(Dataset):             def __len__(self):         ...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...re_vision class ImageToTextPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR_VISION_2_SEQ_MAPP...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ... of a volcano"}])          with self.assertRaises(ValueError):             outputs = pipe([image, image], prom...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

### `__getitem__`

Occurrences: 1

Context: ...(self):                 return 5              def __getitem__(self, i):                 return "./tests/fixture...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

### `__len__`

Occurrences: 1

Context: ...        class MyDataset(Dataset):             def __len__(self):                 return 5              def ...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...    outputs = pipe([image, image], prompt=prompt, batch_size=2)         self.assertTrue(outputs[0][0]["generat...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: ...nizer=None,         image_processor=None,         feature_extractor=None,         processor=None,         dtype="floa...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

### `follow_redirects`

Occurrences: 5

Context: ...     image = Image.open(io.BytesIO(httpx.get(url, follow_redirects=True).content))          outputs = pipe(image)   ...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

### `generate_kwargs`

Occurrences: 1

Context: ...demo.jpg",             prompt=prompt,             generate_kwargs={"max_new_tokens": 200},         )         self.a...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

### `generated_text`

Occurrences: 22

Context: ...        outputs,             [                 [{"generated_text": ANY(str)}],                 [{"generated_text":...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

### `get_test_pipeline`

Occurrences: 1

Context: ...mapping = MODEL_FOR_VISION_2_SEQ_MAPPING      def get_test_pipeline(         self,         model,         tokenizer=N...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

### `httpx`

Occurrences: 6

Context: ...er the License. import io import unittest  import httpx  from transformers import MODEL_FOR_VISION_2_SEQ_...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...f,         model,         tokenizer=None,         image_processor=None,         feature_extractor=None,         pro...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

### `is_pipeline_test`

Occurrences: 2

Context: ...line from transformers.testing_utils import (     is_pipeline_test,     require_torch,     require_vision,     slow,...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ansformers import MODEL_FOR_VISION_2_SEQ_MAPPING, is_vision_available from transformers.pipelines import ImageToTextPip...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

### `max_new_tokens`

Occurrences: 5

Context: ...r=processor,             dtype=dtype,             max_new_tokens=20,         )         examples = [             Im...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

### `model_mapping`

Occurrences: 1

Context: ... ImageToTextPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR_VISION_2_SEQ_MAPPING      def get_tes...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

### `nougat_paper`

Occurrences: 1

Context: ...datasets/Xenova/transformers.js-docs/resolve/main/nougat_paper.png")          self.assertEqual(             outp...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

### `open`

Occurrences: 7

Context: ...   class Image:         @staticmethod         def open(*args, **kwargs):             pass   @is_pipeline...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

### `require_torch`

Occurrences: 12

Context: ....testing_utils import (     is_pipeline_test,     require_torch,     require_vision,     slow, )  from .test_pipe...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...rt (     is_pipeline_test,     require_torch,     require_vision,     slow, )  from .test_pipelines_common import ...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

### `run_pipeline_test`

Occurrences: 1

Context: ...         ]         return pipe, examples      def run_pipeline_test(self, pipe, examples):         outputs = pipe(exa...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

### `test_conditional_generation_llava`

Occurrences: 1

Context: ... image processing in the model/pipeline")     def test_conditional_generation_llava(self):         pipe = pipeline("image-to-text", m...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

### `test_conditional_generation_pt_blip`

Occurrences: 1

Context: ...racter."}])      @slow     @require_torch     def test_conditional_generation_pt_blip(self):         pipe = pipeline("image-to-text", m...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

### `test_conditional_generation_pt_git`

Occurrences: 1

Context: ...t, prompt])      @slow     @require_torch     def test_conditional_generation_pt_git(self):         pipe = pipeline("image-to-text", m...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

### `test_conditional_generation_pt_pix2struct`

Occurrences: 1

Context: ...t, prompt])      @slow     @require_torch     def test_conditional_generation_pt_pix2struct(self):         pipe = pipeline("image-to-text", m...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

### `test_consistent_batching_behaviour`

Occurrences: 1

Context: ...].startswith(prompt))      @require_torch     def test_consistent_batching_behaviour(self):         pipe = pipeline(             "imag...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

### `test_generation_pt_blip`

Occurrences: 1

Context: ...,         )      @slow     @require_torch     def test_generation_pt_blip(self):         pipe = pipeline("image-to-text", m...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

### `test_generation_pt_git`

Occurrences: 1

Context: ...e shirt"}])      @slow     @require_torch     def test_generation_pt_git(self):         pipe = pipeline("image-to-text", m...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

### `test_large_model_pt`

Occurrences: 1

Context: ...th(prompt))      @slow     @require_torch     def test_large_model_pt(self):         pipe = pipeline("image-to-text", m...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

### `test_nougat`

Occurrences: 1

Context: ...,         )      @slow     @require_torch     def test_nougat(self):         pipe = pipeline("image-to-text", "...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

### `test_pipelines_common`

Occurrences: 1

Context: ...ire_torch,     require_vision,     slow, )  from .test_pipelines_common import ANY   if is_vision_available():     from P...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

### `test_small_model_pt`

Occurrences: 1

Context: ...         ],         )      @require_torch     def test_small_model_pt(self):         pipe = pipeline("image-to-text", m...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

### `test_small_model_pt_conditional`

Occurrences: 1

Context: ...         ],         )      @require_torch     def test_small_model_pt_conditional(self):         pipe = pipeline("image-to-text", m...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...t ImageToTextPipeline, pipeline from transformers.testing_utils import (     is_pipeline_test,     require_torch,...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

### `tests_samples`

Occurrences: 7

Context: ...ples = [             Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png"),             "./tests/fix...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

### `torch.utils.data`

Occurrences: 1

Context: ...enerated_text"].startswith(prompt))          from torch.utils.data import Dataset          class MyDataset(Dataset):...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

### `transformers`

Occurrences: 8

Context: ...se. import io import unittest  import httpx  from transformers import MODEL_FOR_VISION_2_SEQ_MAPPING, is_vision_...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

### `transformers.pipelines`

Occurrences: 1

Context: ...OR_VISION_2_SEQ_MAPPING, is_vision_available from transformers.pipelines import ImageToTextPipeline, pipeline from transfo...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...pelines import ImageToTextPipeline, pipeline from transformers.testing_utils import (     is_pipeline_test,     require_torch,...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...# limitations under the License. import io import unittest  import httpx  from transformers import MODEL_FOR...

[View in documentation](test_pipelines_image_to_text.py_docs.md)

