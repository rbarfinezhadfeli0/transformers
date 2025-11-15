# Keywords: test_pipelines_video_classification.py

**File**: `tests/pipelines/test_pipelines_video_classification.py`
**Keywords extracted**: 40

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_pipelines_video_classification.py_docs.md)

### `MODEL_FOR_VIDEO_CLASSIFICATION_MAPPING`

Occurrences: 2

Context: ...lement, hf_hub_download  from transformers import MODEL_FOR_VIDEO_CLASSIFICATION_MAPPING, VideoMAEImageProcessor from transformers.pipelin...

[View in documentation](test_pipelines_video_classification.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...v class VideoClassificationPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR_VIDEO_CLASSIFICAT...

[View in documentation](test_pipelines_video_classification.py_docs.md)

### `VideoClassificationOutputElement`

Occurrences: 4

Context: ...se.  import unittest  from huggingface_hub import VideoClassificationOutputElement, hf_hub_download  from transformers import MODEL_...

[View in documentation](test_pipelines_video_classification.py_docs.md)

### `VideoClassificationPipeline`

Occurrences: 2

Context: ...ImageProcessor from transformers.pipelines import VideoClassificationPipeline, pipeline from transformers.testing_utils import ...

[View in documentation](test_pipelines_video_classification.py_docs.md)

### `VideoClassificationPipelineTests`

Occurrences: 1

Context: ... @require_torch @require_vision @require_av class VideoClassificationPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR...

[View in documentation](test_pipelines_video_classification.py_docs.md)

### `_load_dataset`

Occurrences: 2

Context: ...e_video_filepath = None      @classmethod     def _load_dataset(cls):         # Lazy loading of the dataset. Beca...

[View in documentation](test_pipelines_video_classification.py_docs.md)

### `compare_pipeline_output_to_hub_spec`

Occurrences: 4

Context: ...line from transformers.testing_utils import (     compare_pipeline_output_to_hub_spec,     is_pipeline_test,     nested_simplify,     r...

[View in documentation](test_pipelines_video_classification.py_docs.md)

### `crop_size`

Occurrences: 1

Context: ...rocessor(             size={"shortest_edge": 10}, crop_size={"height": 10, "width": 10}         )         vid...

[View in documentation](test_pipelines_video_classification.py_docs.md)

### `example_video_filepath`

Occurrences: 4

Context: ...ping = MODEL_FOR_VIDEO_CLASSIFICATION_MAPPING     example_video_filepath = None      @classmethod     def _load_dataset(cl...

[View in documentation](test_pipelines_video_classification.py_docs.md)

### `feature_extractor`

Occurrences: 4

Context: ...nizer=None,         image_processor=None,         feature_extractor=None,         processor=None,         dtype="floa...

[View in documentation](test_pipelines_video_classification.py_docs.md)

### `frame_sampling_rate`

Occurrences: 1

Context: ...model, feature_extractor=small_feature_extractor, frame_sampling_rate=4         )          video_file_path = hf_hub_dow...

[View in documentation](test_pipelines_video_classification.py_docs.md)

### `get_test_pipeline`

Occurrences: 1

Context: ....mp4", repo_type="dataset"             )      def get_test_pipeline(         self,         model,         tokenizer=N...

[View in documentation](test_pipelines_video_classification.py_docs.md)

### `hf_hub_download`

Occurrences: 3

Context: ...face_hub import VideoClassificationOutputElement, hf_hub_download  from transformers import MODEL_FOR_VIDEO_CLASSIF...

[View in documentation](test_pipelines_video_classification.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...tations under the License.  import unittest  from huggingface_hub import VideoClassificationOutputElement, hf_hub_d...

[View in documentation](test_pipelines_video_classification.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...f,         model,         tokenizer=None,         image_processor=None,         feature_extractor=None,         pro...

[View in documentation](test_pipelines_video_classification.py_docs.md)

### `is_pipeline_test`

Occurrences: 2

Context: ...rt (     compare_pipeline_output_to_hub_spec,     is_pipeline_test,     nested_simplify,     require_av,     require...

[View in documentation](test_pipelines_video_classification.py_docs.md)

### `method`

Occurrences: 1

Context: ...azy loading of the dataset. Because it is a class method, it will only be loaded once per pytest process. ...

[View in documentation](test_pipelines_video_classification.py_docs.md)

### `model_mapping`

Occurrences: 1

Context: ...assificationPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR_VIDEO_CLASSIFICATION_MAPPING     exam...

[View in documentation](test_pipelines_video_classification.py_docs.md)

### `nested_simplify`

Occurrences: 3

Context: ...ine_output_to_hub_spec,     is_pipeline_test,     nested_simplify,     require_av,     require_torch,     require_v...

[View in documentation](test_pipelines_video_classification.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...video_filepath = hf_hub_download(                 repo_id="nateraw/video-demo", filename="archery.mp4", rep...

[View in documentation](test_pipelines_video_classification.py_docs.md)

### `repo_type`

Occurrences: 2

Context: ..._id="nateraw/video-demo", filename="archery.mp4", repo_type="dataset"             )      def get_test_pipelin...

[View in documentation](test_pipelines_video_classification.py_docs.md)

### `require_av`

Occurrences: 2

Context: ...c,     is_pipeline_test,     nested_simplify,     require_av,     require_torch,     require_vision, )  from ....

[View in documentation](test_pipelines_video_classification.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...ne_test,     nested_simplify,     require_av,     require_torch,     require_vision, )  from .test_pipelines_comm...

[View in documentation](test_pipelines_video_classification.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ..._simplify,     require_av,     require_torch,     require_vision, )  from .test_pipelines_common import ANY   @is_...

[View in documentation](test_pipelines_video_classification.py_docs.md)

### `run_pipeline_test`

Occurrences: 1

Context: ...       return video_classifier, examples      def run_pipeline_test(self, video_classifier, examples):         for ex...

[View in documentation](test_pipelines_video_classification.py_docs.md)

### `shortest_edge`

Occurrences: 1

Context: ...ctor = VideoMAEImageProcessor(             size={"shortest_edge": 10}, crop_size={"height": 10, "width": 10}     ...

[View in documentation](test_pipelines_video_classification.py_docs.md)

### `small_feature_extractor`

Occurrences: 2

Context: ...ny-random-VideoMAEForVideoClassification"         small_feature_extractor = VideoMAEImageProcessor(             size={"shor...

[View in documentation](test_pipelines_video_classification.py_docs.md)

### `small_model`

Occurrences: 2

Context: ..._torch     def test_small_model_pt(self):         small_model = "hf-internal-testing/tiny-random-VideoMAEForVid...

[View in documentation](test_pipelines_video_classification.py_docs.md)

### `test_pipelines_common`

Occurrences: 1

Context: ...,     require_torch,     require_vision, )  from .test_pipelines_common import ANY   @is_pipeline_test @require_torch @re...

[View in documentation](test_pipelines_video_classification.py_docs.md)

### `test_small_model_pt`

Occurrences: 1

Context: ...icationOutputElement)      @require_torch     def test_small_model_pt(self):         small_model = "hf-internal-testing...

[View in documentation](test_pipelines_video_classification.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...lassificationPipeline, pipeline from transformers.testing_utils import (     compare_pipeline_output_to_hub_spec,...

[View in documentation](test_pipelines_video_classification.py_docs.md)

### `top_k`

Occurrences: 3

Context: ...r=processor,             dtype=dtype,             top_k=2,         )         examples = [             sel...

[View in documentation](test_pipelines_video_classification.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...lassificationOutputElement, hf_hub_download  from transformers import MODEL_FOR_VIDEO_CLASSIFICATION_MAPPING, Vi...

[View in documentation](test_pipelines_video_classification.py_docs.md)

### `transformers.pipelines`

Occurrences: 1

Context: ...ASSIFICATION_MAPPING, VideoMAEImageProcessor from transformers.pipelines import VideoClassificationPipeline, pipeline from...

[View in documentation](test_pipelines_video_classification.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...import VideoClassificationPipeline, pipeline from transformers.testing_utils import (     compare_pipeline_output_to_hub_spec,...

[View in documentation](test_pipelines_video_classification.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest  from huggingface_hub import VideoClassificationO...

[View in documentation](test_pipelines_video_classification.py_docs.md)

### `video_classifier`

Occurrences: 7

Context: ...t32",     ):         self._load_dataset()         video_classifier = VideoClassificationPipeline(             model=...

[View in documentation](test_pipelines_video_classification.py_docs.md)

### `video_file_path`

Occurrences: 4

Context: ...tractor, frame_sampling_rate=4         )          video_file_path = hf_hub_download(repo_id="nateraw/video-demo", f...

[View in documentation](test_pipelines_video_classification.py_docs.md)

