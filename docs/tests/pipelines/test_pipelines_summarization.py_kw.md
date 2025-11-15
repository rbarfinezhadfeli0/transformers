# Keywords: test_pipelines_summarization.py

**File**: `tests/pipelines/test_pipelines_summarization.py`
**Keywords extracted**: 33

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_pipelines_summarization.py_docs.md)

### `ProphetNetConfig`

Occurrences: 1

Context: ...Config",             "M2M100Config",             "ProphetNetConfig",  # positional embeddings up to a fixed maximum ...

[View in documentation](test_pipelines_summarization.py_docs.md)

### `SummarizationPipeline`

Occurrences: 2

Context: ...(     MODEL_FOR_SEQ_TO_SEQ_CAUSAL_LM_MAPPING,     SummarizationPipeline,     pipeline, ) from transformers.testing_utils ...

[View in documentation](test_pipelines_summarization.py_docs.md)

### `SummarizationPipelineTests`

Occurrences: 1

Context: ...lines_common import ANY   @is_pipeline_test class SummarizationPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR...

[View in documentation](test_pipelines_summarization.py_docs.md)

### `SwitchTransformersConfig`

Occurrences: 1

Context: ...     model_can_handle_longer_seq = [             "SwitchTransformersConfig",             "T5Config",             "LongT5Conf...

[View in documentation](test_pipelines_summarization.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ne_test class SummarizationPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR_SEQ_TO_SEQ_CAUSAL...

[View in documentation](test_pipelines_summarization.py_docs.md)

### `TruncationStrategy`

Occurrences: 2

Context: ...evice from transformers.tokenization_utils import TruncationStrategy  from .test_pipelines_common import ANY   @is_pip...

[View in documentation](test_pipelines_summarization.py_docs.md)

### `cnn_article`

Occurrences: 2

Context: ...ask="summarization", device=torch_device)         cnn_article = (             " (CNN)The Palestinian Authority ...

[View in documentation](test_pipelines_summarization.py_docs.md)

### `expected_cnn_summary`

Occurrences: 2

Context: ...mi contributed to this report."         )         expected_cnn_summary = (             " The Palestinian Authority becom...

[View in documentation](test_pipelines_summarization.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: ...nizer=None,         image_processor=None,         feature_extractor=None,         processor=None,         dtype="floa...

[View in documentation](test_pipelines_summarization.py_docs.md)

### `get_test_pipeline`

Occurrences: 1

Context: ...= MODEL_FOR_SEQ_TO_SEQ_CAUSAL_LM_MAPPING      def get_test_pipeline(         self,         model,         tokenizer=N...

[View in documentation](test_pipelines_summarization.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...f,         model,         tokenizer=None,         image_processor=None,         feature_extractor=None,         pro...

[View in documentation](test_pipelines_summarization.py_docs.md)

### `is_pipeline_test`

Occurrences: 2

Context: ...ipeline, ) from transformers.testing_utils import is_pipeline_test, require_torch, slow, torch_device from transform...

[View in documentation](test_pipelines_summarization.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...um_beams=2,             min_length=2,             max_length=5,         )         self.assertEqual(outputs, [{...

[View in documentation](test_pipelines_summarization.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ...r=processor,             dtype=dtype,             max_new_tokens=20,         )         return summarizer, ["(CNN)T...

[View in documentation](test_pipelines_summarization.py_docs.md)

### `min_length`

Occurrences: 1

Context: ...ly became ",             num_beams=2,             min_length=2,             max_length=5,         )         se...

[View in documentation](test_pipelines_summarization.py_docs.md)

### `model_can_handle_longer_seq`

Occurrences: 2

Context: ..., LongT5, etc) can handle long sequences.         model_can_handle_longer_seq = [             "SwitchTransformersConfig",      ...

[View in documentation](test_pipelines_summarization.py_docs.md)

### `model_mapping`

Occurrences: 1

Context: ...ummarizationPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR_SEQ_TO_SEQ_CAUSAL_LM_MAPPING      def...

[View in documentation](test_pipelines_summarization.py_docs.md)

### `num_beams`

Occurrences: 1

Context: ...tinian Authority officially became ",             num_beams=2,             min_length=2,             max_leng...

[View in documentation](test_pipelines_summarization.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...ansformers.testing_utils import is_pipeline_test, require_torch, slow, torch_device from transformers.tokenizatio...

[View in documentation](test_pipelines_summarization.py_docs.md)

### `run_pipeline_test`

Occurrences: 1

Context: ...y officially became", "Some other text"]      def run_pipeline_test(self, summarizer, _):         model = summarizer....

[View in documentation](test_pipelines_summarization.py_docs.md)

### `summary_text`

Occurrences: 4

Context: ...lly became")         self.assertEqual(outputs, [{"summary_text": ANY(str)}])          outputs = summarizer(     ...

[View in documentation](test_pipelines_summarization.py_docs.md)

### `test_integration_torch_summarization`

Occurrences: 1

Context: ...,         )      @require_torch     @slow     def test_integration_torch_summarization(self):         summarizer = pipeline(task="summar...

[View in documentation](test_pipelines_summarization.py_docs.md)

### `test_pipelines_common`

Occurrences: 1

Context: ...kenization_utils import TruncationStrategy  from .test_pipelines_common import ANY   @is_pipeline_test class Summarizatio...

[View in documentation](test_pipelines_summarization.py_docs.md)

### `test_small_model_pt`

Occurrences: 1

Context: ...nStrategy.ONLY_FIRST)      @require_torch     def test_small_model_pt(self):         summarizer = pipeline(task="summar...

[View in documentation](test_pipelines_summarization.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...zationPipeline,     pipeline, ) from transformers.testing_utils import is_pipeline_test, require_torch, slow, tor...

[View in documentation](test_pipelines_summarization.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...quire_torch, slow, torch_device from transformers.tokenization_utils import TruncationStrategy  from .test_pipelines_c...

[View in documentation](test_pipelines_summarization.py_docs.md)

### `torch_device`

Occurrences: 2

Context: ...ils import is_pipeline_test, require_torch, slow, torch_device from transformers.tokenization_utils import Trunc...

[View in documentation](test_pipelines_summarization.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...tations under the License.  import unittest  from transformers import (     MODEL_FOR_SEQ_TO_SEQ_CAUSAL_LM_MAPPI...

[View in documentation](test_pipelines_summarization.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...,     SummarizationPipeline,     pipeline, ) from transformers.testing_utils import is_pipeline_test, require_torch, slow, tor...

[View in documentation](test_pipelines_summarization.py_docs.md)

### `transformers.tokenization_utils`

Occurrences: 1

Context: ...line_test, require_torch, slow, torch_device from transformers.tokenization_utils import TruncationStrategy  from .test_pipelines_c...

[View in documentation](test_pipelines_summarization.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest  from transformers import (     MODEL_FOR_SEQ_TO_...

[View in documentation](test_pipelines_summarization.py_docs.md)

