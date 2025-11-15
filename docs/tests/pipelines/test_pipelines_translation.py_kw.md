# Keywords: test_pipelines_translation.py

**File**: `tests/pipelines/test_pipelines_translation.py`
**Keywords extracted**: 38

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_pipelines_translation.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...line_test class TranslationPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR_SEQ_TO_SEQ_CAUSAL...

[View in documentation](test_pipelines_translation.py_docs.md)

### `TranslationNewFormatPipelineTests`

Occurrences: 1

Context: ...               }             ],         )   class TranslationNewFormatPipelineTests(unittest.TestCase):     @require_torch     @slow ...

[View in documentation](test_pipelines_translation.py_docs.md)

### `TranslationPipeline`

Occurrences: 3

Context: ...artConfig,     MBartForConditionalGeneration,     TranslationPipeline,     pipeline, ) from transformers.testing_utils ...

[View in documentation](test_pipelines_translation.py_docs.md)

### `TranslationPipelineTests`

Occurrences: 1

Context: ...lines_common import ANY   @is_pipeline_test class TranslationPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR...

[View in documentation](test_pipelines_translation.py_docs.md)

### `UserWarning`

Occurrences: 1

Context: ...nplaten/t5-tiny-random"         with pytest.warns(UserWarning, match=r".*translation_en_to_de.*"):             ...

[View in documentation](test_pipelines_translation.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...ault for this pair         with self.assertRaises(ValueError):             pipeline(task="translation_cn_to_ar...

[View in documentation](test_pipelines_translation.py_docs.md)

### `feature_extractor`

Occurrences: 5

Context: ...nizer=None,         image_processor=None,         feature_extractor=None,         processor=None,         dtype="floa...

[View in documentation](test_pipelines_translation.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...f):         model = MBartForConditionalGeneration.from_pretrained("facebook/mbart-large-50-many-to-many-mmt")      ...

[View in documentation](test_pipelines_translation.py_docs.md)

### `get_test_pipeline`

Occurrences: 1

Context: ...= MODEL_FOR_SEQ_TO_SEQ_CAUSAL_LM_MAPPING      def get_test_pipeline(         self,         model,         tokenizer=N...

[View in documentation](test_pipelines_translation.py_docs.md)

### `image_processor`

Occurrences: 5

Context: ...f,         model,         tokenizer=None,         image_processor=None,         feature_extractor=None,         pro...

[View in documentation](test_pipelines_translation.py_docs.md)

### `is_pipeline_test`

Occurrences: 2

Context: ...ipeline, ) from transformers.testing_utils import is_pipeline_test, require_torch, slow  from .test_pipelines_common...

[View in documentation](test_pipelines_translation.py_docs.md)

### `lang_code_to_id`

Occurrences: 1

Context: ...:             src_lang, tgt_lang = list(tokenizer.lang_code_to_id.keys())[:2]             translator = TranslationP...

[View in documentation](test_pipelines_translation.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...    outputs = translator("This is a test string", max_length=20)         self.assertEqual(             outputs...

[View in documentation](test_pipelines_translation.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ...               tgt_lang=tgt_lang,                 max_new_tokens=20,             )         else:             trans...

[View in documentation](test_pipelines_translation.py_docs.md)

### `model_mapping`

Occurrences: 1

Context: ... TranslationPipelineTests(unittest.TestCase):     model_mapping = MODEL_FOR_SEQ_TO_SEQ_CAUSAL_LM_MAPPING      def...

[View in documentation](test_pipelines_translation.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...tions under the License.  import unittest  import pytest  from transformers import (     MODEL_FOR_SEQ_TO_...

[View in documentation](test_pipelines_translation.py_docs.md)

### `require_torch`

Occurrences: 8

Context: ...ansformers.testing_utils import is_pipeline_test, require_torch, slow  from .test_pipelines_common import ANY   @...

[View in documentation](test_pipelines_translation.py_docs.md)

### `run_pipeline_test`

Occurrences: 1

Context: ...ator, ["Some string", "Some other text"]      def run_pipeline_test(self, translator, _):         outputs = translato...

[View in documentation](test_pipelines_translation.py_docs.md)

### `src_lang`

Occurrences: 11

Context: ...sinstance(model.config, MBartConfig):             src_lang, tgt_lang = list(tokenizer.lang_code_to_id.keys()...

[View in documentation](test_pipelines_translation.py_docs.md)

### `test_default_translations`

Occurrences: 1

Context: ...t.TestCase):     @require_torch     @slow     def test_default_translations(self):         # We don't provide a default for t...

[View in documentation](test_pipelines_translation.py_docs.md)

### `test_en_to_de_pt`

Occurrences: 1

Context: ...         ],         )      @require_torch     def test_en_to_de_pt(self):         translator = pipeline("translation...

[View in documentation](test_pipelines_translation.py_docs.md)

### `test_multilingual_translation`

Occurrences: 1

Context: ...ng"], "de")      @require_torch     @slow     def test_multilingual_translation(self):         model = MBartForConditionalGenerat...

[View in documentation](test_pipelines_translation.py_docs.md)

### `test_pipelines_common`

Occurrences: 1

Context: ...port is_pipeline_test, require_torch, slow  from .test_pipelines_common import ANY   @is_pipeline_test class TranslationP...

[View in documentation](test_pipelines_translation.py_docs.md)

### `test_small_model_pt`

Occurrences: 1

Context: ...on_text": ANY(str)}])      @require_torch     def test_small_model_pt(self):         translator = pipeline("translation...

[View in documentation](test_pipelines_translation.py_docs.md)

### `test_translation_default_language_selection`

Occurrences: 1

Context: ...ms["tgt_lang"], "ar")      @require_torch     def test_translation_default_language_selection(self):         model = "patrickvonplaten/t5-tiny-...

[View in documentation](test_pipelines_translation.py_docs.md)

### `test_translation_on_odd_language`

Occurrences: 1

Context: ...ext": "هذا إختبار"}])      @require_torch     def test_translation_on_odd_language(self):         model = "patrickvonplaten/t5-tiny-...

[View in documentation](test_pipelines_translation.py_docs.md)

### `test_translation_with_no_language_no_model_fails`

Occurrences: 1

Context: ...ms["tgt_lang"], "de")      @require_torch     def test_translation_with_no_language_no_model_fails(self):         with self.assertRaises(ValueError)...

[View in documentation](test_pipelines_translation.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...lationPipeline,     pipeline, ) from transformers.testing_utils import is_pipeline_test, require_torch, slow  fro...

[View in documentation](test_pipelines_translation.py_docs.md)

### `tgt_lang`

Occurrences: 11

Context: ...model.config, MBartConfig):             src_lang, tgt_lang = list(tokenizer.lang_code_to_id.keys())[:2]     ...

[View in documentation](test_pipelines_translation.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...he License.  import unittest  import pytest  from transformers import (     MODEL_FOR_SEQ_TO_SEQ_CAUSAL_LM_MAPPI...

[View in documentation](test_pipelines_translation.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...on,     TranslationPipeline,     pipeline, ) from transformers.testing_utils import is_pipeline_test, require_torch, slow  fro...

[View in documentation](test_pipelines_translation.py_docs.md)

### `translation_cn_to_ar`

Occurrences: 2

Context: ...ertRaises(ValueError):             pipeline(task="translation_cn_to_ar")          # but we do for this one         trans...

[View in documentation](test_pipelines_translation.py_docs.md)

### `translation_en_to_de`

Occurrences: 4

Context: ...en_to_de_pt(self):         translator = pipeline("translation_en_to_de", model="patrickvonplaten/t5-tiny-random")       ...

[View in documentation](test_pipelines_translation.py_docs.md)

### `translation_en_to_ro`

Occurrences: 1

Context: ...ll_model_pt(self):         translator = pipeline("translation_en_to_ro", model="patrickvonplaten/t5-tiny-random")       ...

[View in documentation](test_pipelines_translation.py_docs.md)

### `translation_text`

Occurrences: 9

Context: ...ome string")         self.assertEqual(outputs, [{"translation_text": ANY(str)}])          outputs = translator(["Som...

[View in documentation](test_pipelines_translation.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ions and # limitations under the License.  import unittest  import pytest  from transformers import (     MO...

[View in documentation](test_pipelines_translation.py_docs.md)

