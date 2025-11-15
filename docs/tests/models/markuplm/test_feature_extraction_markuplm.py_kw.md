# Keywords: test_feature_extraction_markuplm.py

**File**: `tests/models/markuplm/test_feature_extraction_markuplm.py`
**Keywords extracted**: 28

---

## Keyword Index

### `FeatureExtractionSavingTestMixin`

Occurrences: 2

Context: ...le  from ...test_feature_extraction_common import FeatureExtractionSavingTestMixin   if is_bs4_available():     from transformers im...

[View in documentation](test_feature_extraction_markuplm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_feature_extraction_markuplm.py_docs.md)

### `MarkupLMFeatureExtractionTest`

Occurrences: 1

Context: ...tml_string_1, html_string_2]   @require_bs4 class MarkupLMFeatureExtractionTest(FeatureExtractionSavingTestMixin, unittest.TestCa...

[View in documentation](test_feature_extraction_markuplm.py_docs.md)

### `MarkupLMFeatureExtractionTester`

Occurrences: 2

Context: ...nsformers import MarkupLMFeatureExtractor   class MarkupLMFeatureExtractionTester:     def __init__(self, parent):         self.par...

[View in documentation](test_feature_extraction_markuplm.py_docs.md)

### `MarkupLMFeatureExtractor`

Occurrences: 2

Context: ... is_bs4_available():     from transformers import MarkupLMFeatureExtractor   class MarkupLMFeatureExtractionTester:     def ...

[View in documentation](test_feature_extraction_markuplm.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...onTest(FeatureExtractionSavingTestMixin, unittest.TestCase):     feature_extraction_class = MarkupLMFeatureE...

[View in documentation](test_feature_extraction_markuplm.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...   class MarkupLMFeatureExtractionTester:     def __init__(self, parent):         self.parent = parent      ...

[View in documentation](test_feature_extraction_markuplm.py_docs.md)

### `expected_nodes`

Occurrences: 5

Context: ...xtractor(html_string)          # fmt: off         expected_nodes = [['sample document', 'Goog', 'This is one heade...

[View in documentation](test_feature_extraction_markuplm.py_docs.md)

### `expected_xpaths`

Occurrences: 5

Context: ...', 'Traveler', 'name', 'is', 'John Doe']]         expected_xpaths = [['/html/head/title', '/html/body/a', '/html/bo...

[View in documentation](test_feature_extraction_markuplm.py_docs.md)

### `feat_extract_dict`

Occurrences: 1

Context: ...tureExtractionTester(self)      @property     def feat_extract_dict(self):         return self.feature_extract_tester...

[View in documentation](test_feature_extraction_markuplm.py_docs.md)

### `feature_extract_tester`

Occurrences: 2

Context: ...le() else None      def setUp(self):         self.feature_extract_tester = MarkupLMFeatureExtractionTester(self)      @pro...

[View in documentation](test_feature_extraction_markuplm.py_docs.md)

### `feature_extraction_class`

Occurrences: 2

Context: ...xtractionSavingTestMixin, unittest.TestCase):     feature_extraction_class = MarkupLMFeatureExtractor if is_bs4_available() ...

[View in documentation](test_feature_extraction_markuplm.py_docs.md)

### `feature_extractor`

Occurrences: 4

Context: ...()      def test_call(self):         # Initialize feature_extractor         feature_extractor = self.feature_extracti...

[View in documentation](test_feature_extraction_markuplm.py_docs.md)

### `get_html_strings`

Occurrences: 3

Context: ..._feat_extract_dict(self):         return {}   def get_html_strings():     html_string_1 = """<HTML>      <HEAD>     ...

[View in documentation](test_feature_extraction_markuplm.py_docs.md)

### `html_string`

Occurrences: 2

Context: ...class()          # Test not batched input         html_string = get_html_strings()[0]         encoding = featur...

[View in documentation](test_feature_extraction_markuplm.py_docs.md)

### `html_strings`

Occurrences: 2

Context: ... expected_xpaths)          # Test batched         html_strings = get_html_strings()         encoding = feature_e...

[View in documentation](test_feature_extraction_markuplm.py_docs.md)

### `is_bs4_available`

Occurrences: 3

Context: ...import require_bs4 from transformers.utils import is_bs4_available  from ...test_feature_extraction_common import Fe...

[View in documentation](test_feature_extraction_markuplm.py_docs.md)

### `prepare_feat_extract_dict`

Occurrences: 2

Context: ...f, parent):         self.parent = parent      def prepare_feat_extract_dict(self):         return {}   def get_html_strings()...

[View in documentation](test_feature_extraction_markuplm.py_docs.md)

### `require_bs4`

Occurrences: 2

Context: ... unittest  from transformers.testing_utils import require_bs4 from transformers.utils import is_bs4_available  ...

[View in documentation](test_feature_extraction_markuplm.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...xtractor if is_bs4_available() else None      def setUp(self):         self.feature_extract_tester = Mark...

[View in documentation](test_feature_extraction_markuplm.py_docs.md)

### `test_call`

Occurrences: 1

Context: ...tract_tester.prepare_feat_extract_dict()      def test_call(self):         # Initialize feature_extractor    ...

[View in documentation](test_feature_extraction_markuplm.py_docs.md)

### `test_feature_extraction_common`

Occurrences: 1

Context: ...ansformers.utils import is_bs4_available  from ...test_feature_extraction_common import FeatureExtractionSavingTestMixin   if is_b...

[View in documentation](test_feature_extraction_markuplm.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...the License.   import unittest  from transformers.testing_utils import require_bs4 from transformers.utils import...

[View in documentation](test_feature_extraction_markuplm.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...ations under the License.   import unittest  from transformers.testing_utils import require_bs4 from transformer...

[View in documentation](test_feature_extraction_markuplm.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ations under the License.   import unittest  from transformers.testing_utils import require_bs4 from transformers.utils import...

[View in documentation](test_feature_extraction_markuplm.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...ransformers.testing_utils import require_bs4 from transformers.utils import is_bs4_available  from ...test_feature_ext...

[View in documentation](test_feature_extraction_markuplm.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ons and # limitations under the License.   import unittest  from transformers.testing_utils import require_b...

[View in documentation](test_feature_extraction_markuplm.py_docs.md)

