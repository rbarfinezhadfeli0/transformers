# Keywords: test_feature_extraction_common.py

**File**: `tests/test_feature_extraction_common.py`
**Keywords extracted**: 26

---

## Keyword Index

### `FeatureExtractionSavingTestMixin`

Occurrences: 1

Context: ...import check_json_file_has_correct_format   class FeatureExtractionSavingTestMixin:     test_cast_dtype = None      def test_feat_ex...

[View in documentation](test_feature_extraction_common.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_feature_extraction_common.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ...(**self.feat_extract_dict)          with tempfile.TemporaryDirectory() as tmpdirname:             json_file_path = os....

[View in documentation](test_feature_extraction_common.py_docs.md)

### `check_json_file_has_correct_format`

Occurrences: 2

Context: ... tempfile  from transformers.testing_utils import check_json_file_has_correct_format   class FeatureExtractionSavingTestMixin:     tes...

[View in documentation](test_feature_extraction_common.py_docs.md)

### `feat_extract`

Occurrences: 5

Context: ...f test_feat_extract_to_json_string(self):         feat_extract = self.feature_extraction_class(**self.feat_extra...

[View in documentation](test_feature_extraction_common.py_docs.md)

### `feat_extract_dict`

Occurrences: 4

Context: ...at_extract = self.feature_extraction_class(**self.feat_extract_dict)         obj = json.loads(feat_extract.to_json_st...

[View in documentation](test_feature_extraction_common.py_docs.md)

### `feat_extract_first`

Occurrences: 6

Context: ...def test_feat_extract_to_json_file(self):         feat_extract_first = self.feature_extraction_class(**self.feat_extra...

[View in documentation](test_feature_extraction_common.py_docs.md)

### `feat_extract_second`

Occurrences: 4

Context: ...ct_first.to_json_file(json_file_path)             feat_extract_second = self.feature_extraction_class.from_json_file(js...

[View in documentation](test_feature_extraction_common.py_docs.md)

### `feature_extraction_class`

Occurrences: 6

Context: ...to_json_string(self):         feat_extract = self.feature_extraction_class(**self.feat_extract_dict)         obj = json.load...

[View in documentation](test_feature_extraction_common.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ...at_extract_second = self.feature_extraction_class.from_json_file(json_file_path)          self.assertEqual(feat_ex...

[View in documentation](test_feature_extraction_common.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...at_extract_second = self.feature_extraction_class.from_pretrained(tmpdirname)          self.assertEqual(feat_extrac...

[View in documentation](test_feature_extraction_common.py_docs.md)

### `json`

Occurrences: 3

Context: ...ons and # limitations under the License.   import json import os import tempfile  from transformers.test...

[View in documentation](test_feature_extraction_common.py_docs.md)

### `json_file_path`

Occurrences: 3

Context: ...e.TemporaryDirectory() as tmpdirname:             json_file_path = os.path.join(tmpdirname, "feat_extract.json")  ...

[View in documentation](test_feature_extraction_common.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...name:             saved_file = feat_extract_first.save_pretrained(tmpdirname)[0]             check_json_file_has_co...

[View in documentation](test_feature_extraction_common.py_docs.md)

### `saved_file`

Occurrences: 2

Context: ...e.TemporaryDirectory() as tmpdirname:             saved_file = feat_extract_first.save_pretrained(tmpdirname)[...

[View in documentation](test_feature_extraction_common.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ...under the License.   import json import os import tempfile  from transformers.testing_utils import check_jso...

[View in documentation](test_feature_extraction_common.py_docs.md)

### `test_cast_dtype`

Occurrences: 1

Context: ...mat   class FeatureExtractionSavingTestMixin:     test_cast_dtype = None      def test_feat_extract_to_json_string(...

[View in documentation](test_feature_extraction_common.py_docs.md)

### `test_feat_extract_from_and_save_pretrained`

Occurrences: 1

Context: ...to_dict(), feat_extract_first.to_dict())      def test_feat_extract_from_and_save_pretrained(self):         feat_extract_first = self.feature_...

[View in documentation](test_feature_extraction_common.py_docs.md)

### `test_feat_extract_to_json_file`

Occurrences: 1

Context: ...       self.assertEqual(obj[key], value)      def test_feat_extract_to_json_file(self):         feat_extract_first = self.feature_...

[View in documentation](test_feature_extraction_common.py_docs.md)

### `test_feat_extract_to_json_string`

Occurrences: 1

Context: ...ingTestMixin:     test_cast_dtype = None      def test_feat_extract_to_json_string(self):         feat_extract = self.feature_extrac...

[View in documentation](test_feature_extraction_common.py_docs.md)

### `test_init_without_params`

Occurrences: 1

Context: ...to_dict(), feat_extract_first.to_dict())      def test_init_without_params(self):         feat_extract = self.feature_extrac...

[View in documentation](test_feature_extraction_common.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...json import os import tempfile  from transformers.testing_utils import check_json_file_has_correct_format   class...

[View in documentation](test_feature_extraction_common.py_docs.md)

### `to_dict`

Occurrences: 4

Context: ...th)          self.assertEqual(feat_extract_second.to_dict(), feat_extract_first.to_dict())      def test_fe...

[View in documentation](test_feature_extraction_common.py_docs.md)

### `to_json_file`

Occurrences: 1

Context: ...eat_extract.json")             feat_extract_first.to_json_file(json_file_path)             feat_extract_second =...

[View in documentation](test_feature_extraction_common.py_docs.md)

### `to_json_string`

Occurrences: 1

Context: ...tract_dict)         obj = json.loads(feat_extract.to_json_string())         for key, value in self.feat_extract_di...

[View in documentation](test_feature_extraction_common.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...se.   import json import os import tempfile  from transformers.testing_utils import check_json_file_has_correct_format   class...

[View in documentation](test_feature_extraction_common.py_docs.md)

