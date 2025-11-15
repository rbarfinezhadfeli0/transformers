# Keywords: test_pipelines_text2text_generation.py

**File**: `tests/pipelines/test_pipelines_text2text_generation.py`
**Keywords extracted**: 33

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_pipelines_text2text_generation.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...t class Text2TextGenerationPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR_SEQ_TO_SEQ_CAUSAL...

[View in documentation](test_pipelines_text2text_generation.py_docs.md)

### `Text2TextGenerationPipelineTests`

Occurrences: 1

Context: ...ble():     import torch   @is_pipeline_test class Text2TextGenerationPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR...

[View in documentation](test_pipelines_text2text_generation.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...     ],         )          with self.assertRaises(TypeError):             generator(4)      @require_torch   ...

[View in documentation](test_pipelines_text2text_generation.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...at !", "Something else"], num_return_sequences=2, batch_size=2, do_sample=True         )         self.assertEq...

[View in documentation](test_pipelines_text2text_generation.py_docs.md)

### `do_sample`

Occurrences: 6

Context: ...at !", "Something else"], num_return_sequences=2, do_sample=True)         self.assertEqual(             outpu...

[View in documentation](test_pipelines_text2text_generation.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...r.tokenizer.pad_token_id = generator.model.config.eos_token_id         generator.tokenizer.pad_token = "<pad>"  ...

[View in documentation](test_pipelines_text2text_generation.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: ...nizer=None,         image_processor=None,         feature_extractor=None,         processor=None,         dtype="floa...

[View in documentation](test_pipelines_text2text_generation.py_docs.md)

### `generated_text`

Occurrences: 14

Context: ...hing there")         self.assertEqual(outputs, [{"generated_text": ANY(str)}])         # These are encoder decoder...

[View in documentation](test_pipelines_text2text_generation.py_docs.md)

### `generated_token_ids`

Occurrences: 6

Context: ...         outputs,             [                 {"generated_token_ids": ANY(torch.Tensor)},                 {"generated...

[View in documentation](test_pipelines_text2text_generation.py_docs.md)

### `get_test_pipeline`

Occurrences: 1

Context: ...= MODEL_FOR_SEQ_TO_SEQ_CAUSAL_LM_MAPPING      def get_test_pipeline(         self,         model,         tokenizer=N...

[View in documentation](test_pipelines_text2text_generation.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...f,         model,         tokenizer=None,         image_processor=None,         feature_extractor=None,         pro...

[View in documentation](test_pipelines_text2text_generation.py_docs.md)

### `is_pipeline_test`

Occurrences: 2

Context: ...ipeline, ) from transformers.testing_utils import is_pipeline_test, require_torch from transformers.utils import is_...

[View in documentation](test_pipelines_text2text_generation.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...est, require_torch from transformers.utils import is_torch_available  from .test_pipelines_common import ANY   if is_t...

[View in documentation](test_pipelines_text2text_generation.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ...r=processor,             dtype=dtype,             max_new_tokens=20,         )         return generator, ["Somethi...

[View in documentation](test_pipelines_text2text_generation.py_docs.md)

### `model_mapping`

Occurrences: 1

Context: ...xtGenerationPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR_SEQ_TO_SEQ_CAUSAL_LM_MAPPING      def...

[View in documentation](test_pipelines_text2text_generation.py_docs.md)

### `num_beams`

Occurrences: 2

Context: ...el="patrickvonplaten/t5-tiny-random",             num_beams=1,             max_new_tokens=9,         )       ...

[View in documentation](test_pipelines_text2text_generation.py_docs.md)

### `num_return_sequences`

Occurrences: 8

Context: ... generator(["This is great !", "Something else"], num_return_sequences=2, do_sample=True)         self.assertEqual(     ...

[View in documentation](test_pipelines_text2text_generation.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...l.config.eos_token_id         generator.tokenizer.pad_token = "<pad>"         outputs = generator(           ...

[View in documentation](test_pipelines_text2text_generation.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...         ],         )         generator.tokenizer.pad_token_id = generator.model.config.eos_token_id         gen...

[View in documentation](test_pipelines_text2text_generation.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...ansformers.testing_utils import is_pipeline_test, require_torch from transformers.utils import is_torch_available...

[View in documentation](test_pipelines_text2text_generation.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ... a test", do_sample=True, num_return_sequences=2, return_tensors=True)         self.assertEqual(             outpu...

[View in documentation](test_pipelines_text2text_generation.py_docs.md)

### `run_pipeline_test`

Occurrences: 1

Context: ...["Something to write", "Something else"]      def run_pipeline_test(self, generator, _):         outputs = generator(...

[View in documentation](test_pipelines_text2text_generation.py_docs.md)

### `target_outputs`

Occurrences: 2

Context: ...num_beams=num_return_sequences,         )         target_outputs = [             {"generated_text": "Beide Beide B...

[View in documentation](test_pipelines_text2text_generation.py_docs.md)

### `test_pipelines_common`

Occurrences: 1

Context: ...ansformers.utils import is_torch_available  from .test_pipelines_common import ANY   if is_torch_available():     import ...

[View in documentation](test_pipelines_text2text_generation.py_docs.md)

### `test_small_model_pt`

Occurrences: 1

Context: ...         generator(4)      @require_torch     def test_small_model_pt(self):         generator = pipeline(             ...

[View in documentation](test_pipelines_text2text_generation.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rationPipeline,     pipeline, ) from transformers.testing_utils import is_pipeline_test, require_torch from trans...

[View in documentation](test_pipelines_text2text_generation.py_docs.md)

### `torch`

Occurrences: 7

Context: ... import ANY   if is_torch_available():     import torch   @is_pipeline_test class Text2TextGenerationPipe...

[View in documentation](test_pipelines_text2text_generation.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...tations under the License.  import unittest  from transformers import (     MODEL_FOR_SEQ_TO_SEQ_CAUSAL_LM_MAPPI...

[View in documentation](test_pipelines_text2text_generation.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...Text2TextGenerationPipeline,     pipeline, ) from transformers.testing_utils import is_pipeline_test, require_torch from trans...

[View in documentation](test_pipelines_text2text_generation.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...utils import is_pipeline_test, require_torch from transformers.utils import is_torch_available  from .test_pipelines_c...

[View in documentation](test_pipelines_text2text_generation.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest  from transformers import (     MODEL_FOR_SEQ_TO_...

[View in documentation](test_pipelines_text2text_generation.py_docs.md)

