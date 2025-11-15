# Keywords: test_pipelines_fill_mask.py

**File**: `tests/pipelines/test_pipelines_fill_mask.py`
**Keywords extracted**: 53

---

## Keyword Index

### `FillMaskPipeline`

Occurrences: 9

Context: ... transformers import MODEL_FOR_MASKED_LM_MAPPING, FillMaskPipeline, pipeline from transformers.pipelines import Pipe...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `FillMaskPipelineTests`

Occurrences: 1

Context: ...lines_common import ANY   @is_pipeline_test class FillMaskPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `MODEL_FOR_MASKED_LM_MAPPING`

Occurrences: 2

Context: ...port gc import unittest  from transformers import MODEL_FOR_MASKED_LM_MAPPING, FillMaskPipeline, pipeline from transformers.pip...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `PipelineException`

Occurrences: 2

Context: ...line, pipeline from transformers.pipelines import PipelineException from transformers.testing_utils import (     back...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ean-up as much as possible GPU memory occupied by PyTorch         gc.collect()         if is_torch_availabl...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ipeline_test class FillMaskPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR_MASKED_LM_MAPPING...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...     ],         )          with self.assertRaises(ValueError):             fill_masker([None])         # No ma...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `backend_empty_cache`

Occurrences: 2

Context: ...tion from transformers.testing_utils import (     backend_empty_cache,     is_pipeline_test,     is_torch_available,   ...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `dummy_str`

Occurrences: 4

Context: ...n_str": " Te"},             ],         )          dummy_str = "Lorem ipsum dolor sit amet, consectetur adipis...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: ...nizer=None,         image_processor=None,         feature_extractor=None,         processor=None,         dtype="floa...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `fill_mask_with_duplicate_targets_and_top_k`

Occurrences: 2

Context: ...test_top_k_targets(model, tokenizer)         self.fill_mask_with_duplicate_targets_and_top_k(model, tokenizer)         self.fill_mask_with_mul...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `fill_mask_with_multiple_masks`

Occurrences: 2

Context: ..._targets_and_top_k(model, tokenizer)         self.fill_mask_with_multiple_masks(model, tokenizer)      def run_test_targets(self,...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `fill_masker`

Occurrences: 30

Context: ...token, (probably reformer or wav2vec2)")          fill_masker = FillMaskPipeline(             model=model,     ...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `get_test_pipeline`

Occurrences: 1

Context: ...    self.run_pipeline_test(unmasker, [])      def get_test_pipeline(         self,         model,         tokenizer=N...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `get_vocab`

Occurrences: 4

Context: ...elf, model, tokenizer):         vocab = tokenizer.get_vocab()         targets = sorted(vocab.keys())[:2]     ...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...f,         model,         tokenizer=None,         image_processor=None,         feature_extractor=None,         pro...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `is_pipeline_test`

Occurrences: 2

Context: ...sting_utils import (     backend_empty_cache,     is_pipeline_test,     is_torch_available,     nested_simplify,    ...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...   backend_empty_cache,     is_pipeline_test,     is_torch_available,     nested_simplify,     require_torch,     requ...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `mask_token`

Occurrences: 21

Context: ...ples = [             f"This is another {tokenizer.mask_token} test",         ]         return fill_masker, exa...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `mask_token_id`

Occurrences: 1

Context: ...     ):         if tokenizer is None or tokenizer.mask_token_id is None:             self.skipTest(reason="The pr...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `model_mapping`

Occurrences: 1

Context: ...ass FillMaskPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR_MASKED_LM_MAPPING      def tearDown(s...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `nested_simplify`

Occurrences: 15

Context: ...    is_pipeline_test,     is_torch_available,     nested_simplify,     require_torch,     require_torch_accelerator...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...er.pad_token_id = None         unmasker.tokenizer.pad_token = None         self.run_pipeline_test(unmasker, [...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...y-distilroberta-base")         unmasker.tokenizer.pad_token_id = None         unmasker.tokenizer.pad_token = Non...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `processed_targets`

Occurrences: 4

Context: ...["token"] for el in outputs}, target_ids)         processed_targets = [tokenizer.decode([x]) for x in target_ids]    ...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...     is_torch_available,     nested_simplify,     require_torch,     require_torch_accelerator,     slow,     tor...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...able,     nested_simplify,     require_torch,     require_torch_accelerator,     slow,     torch_device, )  from .test_pipeli...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `run_large_test`

Occurrences: 2

Context: ...ilbert/distilroberta-base", top_k=2)         self.run_large_test(unmasker)      def run_large_test(self, unmasker)...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `run_pipeline_test`

Occurrences: 2

Context: ... unmasker.tokenizer.pad_token = None         self.run_pipeline_test(unmasker, [])      def get_test_pipeline(        ...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `run_test_targets`

Occurrences: 2

Context: ...elf.run_test_top_k(model, tokenizer)         self.run_test_targets(model, tokenizer)         self.run_test_top_k_tar...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `run_test_top_k`

Occurrences: 2

Context: ...             fill_masker("This is")          self.run_test_top_k(model, tokenizer)         self.run_test_targets(m...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `run_test_top_k_targets`

Occurrences: 2

Context: ...f.run_test_targets(model, tokenizer)         self.run_test_top_k_targets(model, tokenizer)         self.fill_mask_with_dup...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `target_ids`

Occurrences: 6

Context: ...str": ANY(str)},             ],         )         target_ids = {vocab[el] for el in targets}         self.asse...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `target_scores`

Occurrences: 2

Context: ...kenizer.mask_token}", targets=tokens)             target_scores = [top_mask["score"] for top_mask in unmasked_tar...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `tearDown`

Occurrences: 2

Context: ...el_mapping = MODEL_FOR_MASKED_LM_MAPPING      def tearDown(self):         super().tearDown()         # clean...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `test_fp16_casting`

Occurrences: 1

Context: ...        )      @require_torch_accelerator     def test_fp16_casting(self):         pipe = pipeline(             "fill...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `test_large_model_pt`

Occurrences: 1

Context: ...onse, list)      @slow     @require_torch     def test_large_model_pt(self):         unmasker = pipeline(task="fill-mas...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `test_model_no_pad_pt`

Occurrences: 1

Context: ...         ],         )      @require_torch     def test_model_no_pad_pt(self):         unmasker = pipeline(task="fill-mas...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `test_pipelines_common`

Occurrences: 1

Context: ...accelerator,     slow,     torch_device, )  from .test_pipelines_common import ANY   @is_pipeline_test class FillMaskPipe...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `test_small_model_pt`

Occurrences: 1

Context: ...y_cache(torch_device)      @require_torch     def test_small_model_pt(self):         unmasker = pipeline(task="fill-mas...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...elines import PipelineException from transformers.testing_utils import (     backend_empty_cache,     is_pipeline...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `token_str`

Occurrences: 60

Context: ...name is Maul", "score": 2.2e-05, "token": 35676, "token_str": " Maul"},                 {"sequence": "My name...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `tokenizer_kwargs`

Occurrences: 1

Context: ...     "My name is <mask>" + dummy_str,             tokenizer_kwargs={"truncation": True},         )         simplifie...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `top_k`

Occurrences: 12

Context: ...mask", model="sshleifer/tiny-distilroberta-base", top_k=2)          outputs = unmasker("My name is <mask>...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `top_mask`

Occurrences: 6

Context: ....mask_token}", targets=targets)         tokens = [top_mask["token_str"] for top_mask in outputs]         sco...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `torch_device`

Occurrences: 3

Context: ...rch,     require_torch_accelerator,     slow,     torch_device, )  from .test_pipelines_common import ANY   @is_...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...der the License.  import gc import unittest  from transformers import MODEL_FOR_MASKED_LM_MAPPING, FillMaskPipel...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `transformers.pipelines`

Occurrences: 1

Context: ...ASKED_LM_MAPPING, FillMaskPipeline, pipeline from transformers.pipelines import PipelineException from transformers.testin...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...nsformers.pipelines import PipelineException from transformers.testing_utils import (     backend_empty_cache,     is_pipeline...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `unittest`

Occurrences: 2

Context: ... limitations under the License.  import gc import unittest  from transformers import MODEL_FOR_MASKED_LM_MAP...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

### `unmasked_targets`

Occurrences: 2

Context: ...      if set(tokens) == set(targets):             unmasked_targets = fill_masker(f"This is a {tokenizer.mask_token}"...

[View in documentation](test_pipelines_fill_mask.py_docs.md)

