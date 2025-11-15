# Keywords: test_processing_donut.py

**File**: `tests/models/donut/test_processing_donut.py`
**Keywords extracted**: 30

---

## Keyword Index

### `DonutImageProcessor`

Occurrences: 2

Context: ...empfile import unittest  from transformers import DonutImageProcessor, DonutProcessor, XLMRobertaTokenizerFast  from .....

[View in documentation](test_processing_donut.py_docs.md)

### `DonutProcessor`

Occurrences: 4

Context: ...st  from transformers import DonutImageProcessor, DonutProcessor, XLMRobertaTokenizerFast  from ...test_processing...

[View in documentation](test_processing_donut.py_docs.md)

### `DonutProcessorTest`

Occurrences: 1

Context: ...essing_common import ProcessorTesterMixin   class DonutProcessorTest(ProcessorTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_processing_donut.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_processing_donut.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ...enizerFast  from ...test_processing_common import ProcessorTesterMixin   class DonutProcessorTest(ProcessorTesterMixin, ...

[View in documentation](test_processing_donut.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...DonutProcessorTest(ProcessorTesterMixin, unittest.TestCase):     from_pretrained_id = "naver-clova-ix/donut-...

[View in documentation](test_processing_donut.py_docs.md)

### `actual_json`

Occurrences: 2

Context: ...          "<s_empty></s_empty>"         )         actual_json = self.processor.token2json(sequence)          se...

[View in documentation](test_processing_donut.py_docs.md)

### `expected_json`

Occurrences: 2

Context: ...pdirname)      def test_token2json(self):         expected_json = {             "name": "John Doe",             "...

[View in documentation](test_processing_donut.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...lass(cls):         cls.processor = DonutProcessor.from_pretrained(cls.from_pretrained_id)         cls.tmpdirname = ...

[View in documentation](test_processing_donut.py_docs.md)

### `from_pretrained_id`

Occurrences: 3

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     from_pretrained_id = "naver-clova-ix/donut-base"     processor_class...

[View in documentation](test_processing_donut.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...     cls.tmpdirname = tempfile.mkdtemp()          image_processor = DonutImageProcessor()         tokenizer = XLMRo...

[View in documentation](test_processing_donut.py_docs.md)

### `processor_class`

Occurrences: 1

Context: ...m_pretrained_id = "naver-clova-ix/donut-base"     processor_class = DonutProcessor      @classmethod     def setUpC...

[View in documentation](test_processing_donut.py_docs.md)

### `s_age`

Occurrences: 2

Context: ...quence = (             "<s_name>John Doe</s_name><s_age>99</s_age><s_city>Atlanta</s_city>"             "...

[View in documentation](test_processing_donut.py_docs.md)

### `s_city`

Occurrences: 2

Context: ...      "<s_name>John Doe</s_name><s_age>99</s_age><s_city>Atlanta</s_city>"             "<s_state>GA</s_sta...

[View in documentation](test_processing_donut.py_docs.md)

### `s_empty`

Occurrences: 2

Context: ...text\nwith\nnewlines</s_multiline>"             "<s_empty></s_empty>"         )         actual_json = self....

[View in documentation](test_processing_donut.py_docs.md)

### `s_multiline`

Occurrences: 2

Context: ...name>JD</s_nickname></s_nicknames>"             "<s_multiline>text\nwith\nnewlines</s_multiline>"             "...

[View in documentation](test_processing_donut.py_docs.md)

### `s_name`

Occurrences: 2

Context: ..."",         }          sequence = (             "<s_name>John Doe</s_name><s_age>99</s_age><s_city>Atlanta...

[View in documentation](test_processing_donut.py_docs.md)

### `s_nickname`

Occurrences: 4

Context: ...ne>123-4567</s_phone>"             "<s_nicknames><s_nickname>Johnny</s_nickname>"             "<sep/><s_nickna...

[View in documentation](test_processing_donut.py_docs.md)

### `s_nicknames`

Occurrences: 2

Context: .../s_zip><s_phone>123-4567</s_phone>"             "<s_nicknames><s_nickname>Johnny</s_nickname>"             "<se...

[View in documentation](test_processing_donut.py_docs.md)

### `s_phone`

Occurrences: 2

Context: ...       "<s_state>GA</s_state><s_zip>30301</s_zip><s_phone>123-4567</s_phone>"             "<s_nicknames><s_...

[View in documentation](test_processing_donut.py_docs.md)

### `s_state`

Occurrences: 2

Context: ...99</s_age><s_city>Atlanta</s_city>"             "<s_state>GA</s_state><s_zip>30301</s_zip><s_phone>123-4567...

[View in documentation](test_processing_donut.py_docs.md)

### `s_zip`

Occurrences: 2

Context: ...anta</s_city>"             "<s_state>GA</s_state><s_zip>30301</s_zip><s_phone>123-4567</s_phone>"        ...

[View in documentation](test_processing_donut.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...or(image_processor, tokenizer)          processor.save_pretrained(cls.tmpdirname)      def test_token2json(self):  ...

[View in documentation](test_processing_donut.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ..._class = DonutProcessor      @classmethod     def setUpClass(cls):         cls.processor = DonutProcessor.from...

[View in documentation](test_processing_donut.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...ons and # limitations under the License.   import tempfile import unittest  from transformers import DonutIm...

[View in documentation](test_processing_donut.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ... DonutProcessor, XLMRobertaTokenizerFast  from ...test_processing_common import ProcessorTesterMixin   class DonutProcesso...

[View in documentation](test_processing_donut.py_docs.md)

### `test_token2json`

Occurrences: 1

Context: ...rocessor.save_pretrained(cls.tmpdirname)      def test_token2json(self):         expected_json = {             "nam...

[View in documentation](test_processing_donut.py_docs.md)

### `transformers`

Occurrences: 1

Context: ... License.   import tempfile import unittest  from transformers import DonutImageProcessor, DonutProcessor, XLMRo...

[View in documentation](test_processing_donut.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...tions under the License.   import tempfile import unittest  from transformers import DonutImageProcessor, Do...

[View in documentation](test_processing_donut.py_docs.md)

