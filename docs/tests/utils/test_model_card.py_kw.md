# Keywords: test_model_card.py

**File**: `tests/utils/test_model_card.py`
**Keywords extracted**: 36

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2019 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_model_card.py_docs.md)

### `ModelCard`

Occurrences: 7

Context: ...port unittest  from transformers.modelcard import ModelCard, TrainingSummary   class ModelCardTester(unittest...

[View in documentation](test_model_card.py_docs.md)

### `ModelCardTester`

Occurrences: 1

Context: ...delcard import ModelCard, TrainingSummary   class ModelCardTester(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_model_card.py_docs.md)

### `SentencePiece`

Occurrences: 1

Context: ...    "Preprocessing": (                     "Using SentencePiece vocabulary of size 52k tokens. See details on"   ...

[View in documentation](test_model_card.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ...rom_dict(self.inputs_dict)          with tempfile.TemporaryDirectory() as tmpdirname:             filename = os.path.j...

[View in documentation](test_model_card.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ... TrainingSummary   class ModelCardTester(unittest.TestCase):     def setUp(self):         self.inputs_dict =...

[View in documentation](test_model_card.py_docs.md)

### `TrainingSummary`

Occurrences: 2

Context: ...st  from transformers.modelcard import ModelCard, TrainingSummary   class ModelCardTester(unittest.TestCase):     d...

[View in documentation](test_model_card.py_docs.md)

### `caveats_and_recommendations`

Occurrences: 1

Context: ...ns"))         self.assertTrue(hasattr(modelcard, "caveats_and_recommendations"))      def test_model_card_to_json_string(self):...

[View in documentation](test_model_card.py_docs.md)

### `create_metadata`

Occurrences: 1

Context: ...         metadata = TrainingSummary("Model name").create_metadata()         self.assertTrue("library_name" in metad...

[View in documentation](test_model_card.py_docs.md)

### `ethical_considerations`

Occurrences: 1

Context: ...es"))         self.assertTrue(hasattr(modelcard, "ethical_considerations"))         self.assertTrue(hasattr(modelcard, "ca...

[View in documentation](test_model_card.py_docs.md)

### `evaluation_data`

Occurrences: 2

Context: ...      "metrics": "BLEU and ROUGE-1",             "evaluation_data": {                 "Datasets": {"BLEU": "My-grea...

[View in documentation](test_model_card.py_docs.md)

### `from_dict`

Occurrences: 4

Context: ...n_properties(self):         modelcard = ModelCard.from_dict(self.inputs_dict)         self.assertTrue(hasattr...

[View in documentation](test_model_card.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ...lename)             model_card_second = ModelCard.from_json_file(filename)          self.assertEqual(model_card_se...

[View in documentation](test_model_card.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...irname)             model_card_second = ModelCard.from_pretrained(tmpdirname)          self.assertEqual(model_card_...

[View in documentation](test_model_card.py_docs.md)

### `inputs_dict`

Occurrences: 6

Context: ...test.TestCase):     def setUp(self):         self.inputs_dict = {             "model_details": {               ...

[View in documentation](test_model_card.py_docs.md)

### `intended_use`

Occurrences: 1

Context: ...ls"))         self.assertTrue(hasattr(modelcard, "intended_use"))         self.assertTrue(hasattr(modelcard, "fa...

[View in documentation](test_model_card.py_docs.md)

### `json`

Occurrences: 3

Context: ...ons and # limitations under the License.   import json import os import tempfile import unittest  from t...

[View in documentation](test_model_card.py_docs.md)

### `library_name`

Occurrences: 2

Context: ...name").create_metadata()         self.assertTrue("library_name" in metadata)         self.assertTrue(metadata["l...

[View in documentation](test_model_card.py_docs.md)

### `model_card_first`

Occurrences: 6

Context: ...  def test_model_card_to_json_file(self):         model_card_first = ModelCard.from_dict(self.inputs_dict)          ...

[View in documentation](test_model_card.py_docs.md)

### `model_card_second`

Occurrences: 4

Context: ...del_card_first.to_json_file(filename)             model_card_second = ModelCard.from_json_file(filename)          sel...

[View in documentation](test_model_card.py_docs.md)

### `model_details`

Occurrences: 2

Context: ...(self):         self.inputs_dict = {             "model_details": {                 "Organization": "testing",   ...

[View in documentation](test_model_card.py_docs.md)

### `quantitative_analyses`

Occurrences: 2

Context: ...3"                 ),             },             "quantitative_analyses": {"BLEU": 55.1, "ROUGE-1": 76},         }      d...

[View in documentation](test_model_card.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...ory() as tmpdirname:             model_card_first.save_pretrained(tmpdirname)             model_card_second = Model...

[View in documentation](test_model_card.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...class ModelCardTester(unittest.TestCase):     def setUp(self):         self.inputs_dict = {             "...

[View in documentation](test_model_card.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ...under the License.   import json import os import tempfile import unittest  from transformers.modelcard impo...

[View in documentation](test_model_card.py_docs.md)

### `test_model_card_common_properties`

Occurrences: 1

Context: ...{"BLEU": 55.1, "ROUGE-1": 76},         }      def test_model_card_common_properties(self):         modelcard = ModelCard.from_dict(se...

[View in documentation](test_model_card.py_docs.md)

### `test_model_card_from_and_save_pretrained`

Occurrences: 1

Context: ...d.to_dict(), model_card_first.to_dict())      def test_model_card_from_and_save_pretrained(self):         model_card_first = ModelCard.from_...

[View in documentation](test_model_card.py_docs.md)

### `test_model_card_to_json_file`

Occurrences: 1

Context: ...       self.assertEqual(obj[key], value)      def test_model_card_to_json_file(self):         model_card_first = ModelCard.from_...

[View in documentation](test_model_card.py_docs.md)

### `test_model_card_to_json_string`

Occurrences: 1

Context: ...delcard, "caveats_and_recommendations"))      def test_model_card_to_json_string(self):         modelcard = ModelCard.from_dict(se...

[View in documentation](test_model_card.py_docs.md)

### `test_model_summary_modelcard_base_metadata`

Occurrences: 1

Context: ...d.to_dict(), model_card_first.to_dict())      def test_model_summary_modelcard_base_metadata(self):         metadata = TrainingSummary("Model ...

[View in documentation](test_model_card.py_docs.md)

### `to_dict`

Occurrences: 4

Context: ...name)          self.assertEqual(model_card_second.to_dict(), model_card_first.to_dict())      def test_mode...

[View in documentation](test_model_card.py_docs.md)

### `to_json_file`

Occurrences: 1

Context: ...e, "modelcard.json")             model_card_first.to_json_file(filename)             model_card_second = ModelCa...

[View in documentation](test_model_card.py_docs.md)

### `to_json_string`

Occurrences: 1

Context: ...f.inputs_dict)         obj = json.loads(modelcard.to_json_string())         for key, value in self.inputs_dict.ite...

[View in documentation](test_model_card.py_docs.md)

### `training_data`

Occurrences: 2

Context: ...o/papers/1810.03993",             },             "training_data": {                 "Dataset": "English Wikipedia...

[View in documentation](test_model_card.py_docs.md)

### `transformers.modelcard`

Occurrences: 1

Context: ...n import os import tempfile import unittest  from transformers.modelcard import ModelCard, TrainingSummary   class ModelCa...

[View in documentation](test_model_card.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...e.   import json import os import tempfile import unittest  from transformers.modelcard import ModelCard, Tr...

[View in documentation](test_model_card.py_docs.md)

