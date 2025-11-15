# Keywords: test_pipelines_image_segmentation.py

**File**: `tests/pipelines/test_pipelines_image_segmentation.py`
**Keywords extracted**: 69

---

## Keyword Index

### `AutoImageProcessor`

Occurrences: 4

Context: ...     MODEL_FOR_SEMANTIC_SEGMENTATION_MAPPING,     AutoImageProcessor,     AutoModelForImageSegmentation,     AutoModel...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `AutoModelForImageSegmentation`

Occurrences: 3

Context: ...SEGMENTATION_MAPPING,     AutoImageProcessor,     AutoModelForImageSegmentation,     AutoModelForInstanceSegmentation,     DetrFo...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `AutoModelForInstanceSegmentation`

Occurrences: 2

Context: ...Processor,     AutoModelForImageSegmentation,     AutoModelForInstanceSegmentation,     DetrForSegmentation,     ImageSegmentationPi...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `DetrForSegmentation`

Occurrences: 3

Context: ...tation,     AutoModelForInstanceSegmentation,     DetrForSegmentation,     ImageSegmentationPipeline,     MaskFormerFor...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `Image`

Occurrences: 25

Context: ...Y   if is_vision_available():     from PIL import Image else:      class Image:         @staticmethod    ...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `ImageSegmentationOutputElement`

Occurrences: 2

Context: ...s import load_dataset from huggingface_hub import ImageSegmentationOutputElement from huggingface_hub.utils import insecure_hashli...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `ImageSegmentationPipeline`

Occurrences: 3

Context: ...nstanceSegmentation,     DetrForSegmentation,     ImageSegmentationPipeline,     MaskFormerForInstanceSegmentation,     is_vi...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `ImageSegmentationPipelineTests`

Occurrences: 1

Context: ...require_vision @require_timm @require_torch class ImageSegmentationPipelineTests(unittest.TestCase):     model_mapping = dict(    ...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `MaskFormerForInstanceSegmentation`

Occurrences: 2

Context: ...rSegmentation,     ImageSegmentationPipeline,     MaskFormerForInstanceSegmentation,     is_vision_available,     pipeline, ) from tr...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...=image_processor,         )         with tempfile.TemporaryDirectory() as tmpdirname:             image_segmenter.save...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...rch class ImageSegmentationPipelineTests(unittest.TestCase):     model_mapping = dict(         (list(MODEL_F...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...e should error out         with self.assertRaises(ValueError) as e:             pipe("http://images.cocodatase...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `_load_dataset`

Occurrences: 2

Context: ...  )     _dataset = None      @classmethod     def _load_dataset(cls):         # Lazy loading of the dataset. Beca...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...trForSegmentation):             # We need to test batch_size with images with the same size.             # Det...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `compare_pipeline_output_to_hub_spec`

Occurrences: 2

Context: ...e, ) from transformers.testing_utils import (     compare_pipeline_output_to_hub_spec,     is_pipeline_test,     nested_simplify,     r...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `datasets`

Occurrences: 7

Context: ...import io import tempfile import unittest  import datasets import httpx import numpy as np from datasets imp...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `expected_masks`

Occurrences: 13

Context: ...put]          # page links (to visualize)         expected_masks = [             "https://huggingface.co/datasets/...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: ...nizer=None,         image_processor=None,         feature_extractor=None,         processor=None,         dtype="floa...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `fixtures_image_utils`

Occurrences: 2

Context: ...     # https://hf.co/datasets/hf-internal-testing/fixtures_image_utils/discussions/1             cls._dataset = datasets...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `follow_redirects`

Occurrences: 1

Context: ...           Image.open(io.BytesIO(httpx.get(image, follow_redirects=True).content)) for image in expected_masks      ...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...c"          model = AutoModelForImageSegmentation.from_pretrained(model_id)         image_processor = AutoImageProc...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `get_test_pipeline`

Occurrences: 1

Context: ...est", revision="refs/pr/1"             )      def get_test_pipeline(         self,         model,         tokenizer=N...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `hashimage`

Occurrences: 2

Context: ...def open(*args, **kwargs):             pass   def hashimage(image: Image) -> str:     m = insecure_hashlib.md...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `httpx`

Occurrences: 2

Context: ... tempfile import unittest  import datasets import httpx import numpy as np from datasets import load_data...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `huggingface_hub`

Occurrences: 2

Context: ...umpy as np from datasets import load_dataset from huggingface_hub import ImageSegmentationOutputElement from huggin...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `huggingface_hub.utils`

Occurrences: 1

Context: ...ce_hub import ImageSegmentationOutputElement from huggingface_hub.utils import insecure_hashlib  from transformers import...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `image_processor`

Occurrences: 12

Context: ...f,         model,         tokenizer=None,         image_processor=None,         feature_extractor=None,         pro...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `image_segmenter`

Occurrences: 31

Context: ...sor=None,         dtype="float32",     ):         image_segmenter = ImageSegmentationPipeline(             model=mo...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `insecure_hashlib`

Occurrences: 2

Context: ...onOutputElement from huggingface_hub.utils import insecure_hashlib  from transformers import (     MODEL_FOR_IMAGE_S...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `is_pipeline_test`

Occurrences: 2

Context: ...rt (     compare_pipeline_output_to_hub_spec,     is_pipeline_test,     nested_simplify,     require_timm,     requi...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...eline,     MaskFormerForInstanceSegmentation,     is_vision_available,     pipeline, ) from transformers.testing_utils ...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `load_dataset`

Occurrences: 4

Context: ...ort httpx import numpy as np from datasets import load_dataset from huggingface_hub import ImageSegmentationOutp...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `mask_threshold`

Occurrences: 6

Context: ...9769.png",             threshold=0.0,             mask_threshold=0,             overlap_mask_area_threshold=0,    ...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `mask_to_test_readable`

Occurrences: 13

Context: ...ge.tobytes())     return m.hexdigest()[:10]   def mask_to_test_readable(mask: Image) -> dict:     npimg = np.array(mask) ...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `mask_to_test_readable_only_shape`

Occurrences: 2

Context: ...hite_pixels": white_pixels, "shape": shape}   def mask_to_test_readable_only_shape(mask: Image) -> dict:     npimg = np.array(mask) ...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `method`

Occurrences: 1

Context: ...azy loading of the dataset. Because it is a class method, it will only be loaded once per pytest process. ...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `model_id`

Occurrences: 17

Context: ...ef test_small_model_pt_no_panoptic(self):         model_id = "hf-internal-testing/tiny-random-mobilevit"    ...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `model_mapping`

Occurrences: 1

Context: ...SegmentationPipelineTests(unittest.TestCase):     model_mapping = dict(         (list(MODEL_FOR_IMAGE_SEGMENTATIO...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `modeling_mobilevit`

Occurrences: 2

Context: ...ass"             " 'transformers.models.mobilevit.modeling_mobilevit.MobileViTForSemanticSegmentation'>",         )   ...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `nested_simplify`

Occurrences: 14

Context: ...ine_output_to_hub_spec,     is_pipeline_test,     nested_simplify,     require_timm,     require_torch,     require...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...ort unittest  import datasets import httpx import numpy as np from datasets import load_dataset from hugg...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `open`

Occurrences: 2

Context: ...   class Image:         @staticmethod         def open(*args, **kwargs):             pass   def hashimag...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `output_element`

Occurrences: 2

Context: ...    for single_output in outputs:             for output_element in single_output:                 compare_pipelin...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `output_masks`

Occurrences: 9

Context: ...7/000000039769.jpg", subtask="semantic")          output_masks = [o["mask"] for o in output]          # page lin...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `overlap_mask_area_threshold`

Occurrences: 7

Context: ...ld=0.0,             mask_threshold=0,             overlap_mask_area_threshold=0,         )         self.assertIsInstance(output...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `require_timm`

Occurrences: 2

Context: ...c,     is_pipeline_test,     nested_simplify,     require_timm,     require_torch,     require_vision,     slow,...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `require_torch`

Occurrences: 9

Context: ..._test,     nested_simplify,     require_timm,     require_torch,     require_vision,     slow, )  from .test_pipe...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...implify,     require_timm,     require_torch,     require_vision,     slow, )  from .test_pipelines_common import ...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `run_pipeline_test`

Occurrences: 1

Context: ...amples/COCO/000000039769.png",         ]      def run_pipeline_test(self, image_segmenter, examples):         self._l...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...tory() as tmpdirname:             image_segmenter.save_pretrained(tmpdirname)             pipeline(task="image-segm...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `single_output`

Occurrences: 2

Context: ...m) for item in outputs]}",         )          for single_output in outputs:             for output_element in sin...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...# limitations under the License. import io import tempfile import unittest  import datasets import httpx imp...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `test_integration_torch_image_segmentation`

Occurrences: 1

Context: ...,         )      @require_torch     @slow     def test_integration_torch_image_segmentation(self):         model_id = "facebook/detr-resnet-5...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `test_maskformer`

Occurrences: 1

Context: ...,         )      @require_torch     @slow     def test_maskformer(self):         threshold = 0.8         model_id =...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `test_oneformer`

Occurrences: 1

Context: ...,         )      @require_torch     @slow     def test_oneformer(self):         image_segmenter = pipeline(model="...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `test_pipelines_common`

Occurrences: 1

Context: ...ire_torch,     require_vision,     slow, )  from .test_pipelines_common import ANY   if is_vision_available():     from P...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `test_save_load`

Occurrences: 1

Context: ...             },             ],         )      def test_save_load(self):         model_id = "hf-internal-testing/ti...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `test_small_model_pt`

Occurrences: 1

Context: ...ntation'>",         )      @require_torch     def test_small_model_pt(self):         model_id = "hf-internal-testing/ti...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `test_small_model_pt_no_panoptic`

Occurrences: 1

Context: ...ntationOutputElement)      @require_torch     def test_small_model_pt_no_panoptic(self):         model_id = "hf-internal-testing/ti...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `test_small_model_pt_semantic`

Occurrences: 1

Context: ...         ],         )      @require_torch     def test_small_model_pt_semantic(self):         model_id = "hf-internal-testing/ti...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `test_threshold`

Occurrences: 1

Context: ...,         )      @require_torch     @slow     def test_threshold(self):         model_id = "facebook/detr-resnet-5...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...sion_available,     pipeline, ) from transformers.testing_utils import (     compare_pipeline_output_to_hub_spec,...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `tests_samples`

Occurrences: 8

Context: ... image_segmenter, [             "./tests/fixtures/tests_samples/COCO/000000039769.png",             "./tests/fixt...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ggingface_hub.utils import insecure_hashlib  from transformers import (     MODEL_FOR_IMAGE_SEGMENTATION_MAPPING...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...on,     is_vision_available,     pipeline, ) from transformers.testing_utils import (     compare_pipeline_output_to_hub_spec,...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...der the License. import io import tempfile import unittest  import datasets import httpx import numpy as np ...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

### `white_pixels`

Occurrences: 53

Context: ...k: Image) -> dict:     npimg = np.array(mask)     white_pixels = (npimg == 255).sum()     shape = npimg.shape   ...

[View in documentation](test_pipelines_image_segmentation.py_docs.md)

