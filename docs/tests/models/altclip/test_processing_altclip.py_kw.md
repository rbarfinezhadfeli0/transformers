# Keywords: test_processing_altclip.py

**File**: `tests/models/altclip/test_processing_altclip.py`
**Keywords extracted**: 22

---

## Keyword Index

### `AltCLIPProcessor`

Occurrences: 2

Context: ...empfile import unittest  from transformers import AltCLIPProcessor, CLIPImageProcessor, XLMRobertaTokenizer, XLMRobe...

[View in documentation](test_processing_altclip.py_docs.md)

### `AltClipProcessorTest`

Occurrences: 1

Context: ...port ProcessorTesterMixin   @require_vision class AltClipProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_altclip.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_processing_altclip.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ...ire_vision  from ...test_processing_common import ProcessorTesterMixin   @require_vision class AltClipProcessorTest(Proc...

[View in documentation](test_processing_altclip.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...tClipProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = AltCLIPProcessor      @cl...

[View in documentation](test_processing_altclip.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...ocessor()         tokenizer = XLMRobertaTokenizer.from_pretrained(cls.model_id)          processor = cls.processor_...

[View in documentation](test_processing_altclip.py_docs.md)

### `get_image_processor`

Occurrences: 1

Context: ...from_pretrained(self.model_id, **kwargs)      def get_image_processor(self, **kwargs):         return CLIPImageProcesso...

[View in documentation](test_processing_altclip.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 1

Context: ...from_pretrained(self.model_id, **kwargs)      def get_rust_tokenizer(self, **kwargs):         return XLMRobertaTokeniz...

[View in documentation](test_processing_altclip.py_docs.md)

### `get_tokenizer`

Occurrences: 1

Context: ...rocessor.save_pretrained(cls.tmpdirname)      def get_tokenizer(self, **kwargs):         return XLMRobertaTokeniz...

[View in documentation](test_processing_altclip.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...      cls.tmpdirname = tempfile.mkdtemp()         image_processor = CLIPImageProcessor()         tokenizer = XLMRob...

[View in documentation](test_processing_altclip.py_docs.md)

### `model_id`

Occurrences: 5

Context: ...@classmethod     def setUpClass(cls):         cls.model_id = "BAAI/AltCLIP"         cls.tmpdirname = tempfil...

[View in documentation](test_processing_altclip.py_docs.md)

### `processor_class`

Occurrences: 2

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = AltCLIPProcessor      @classmethod     def setU...

[View in documentation](test_processing_altclip.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...enizerFast from transformers.testing_utils import require_vision  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_altclip.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...ss(image_processor, tokenizer)          processor.save_pretrained(cls.tmpdirname)      def get_tokenizer(self, **kw...

[View in documentation](test_processing_altclip.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...lass = AltCLIPProcessor      @classmethod     def setUpClass(cls):         cls.model_id = "BAAI/AltCLIP"      ...

[View in documentation](test_processing_altclip.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...ons and # limitations under the License.   import tempfile import unittest  from transformers import AltCLIP...

[View in documentation](test_processing_altclip.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...mers.testing_utils import require_vision  from ...test_processing_common import ProcessorTesterMixin   @require_vision cla...

[View in documentation](test_processing_altclip.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...enizer, XLMRobertaTokenizerFast from transformers.testing_utils import require_vision  from ...test_processing_co...

[View in documentation](test_processing_altclip.py_docs.md)

### `transformers`

Occurrences: 2

Context: ... License.   import tempfile import unittest  from transformers import AltCLIPProcessor, CLIPImageProcessor, XLMR...

[View in documentation](test_processing_altclip.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...XLMRobertaTokenizer, XLMRobertaTokenizerFast from transformers.testing_utils import require_vision  from ...test_processing_co...

[View in documentation](test_processing_altclip.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...tions under the License.   import tempfile import unittest  from transformers import AltCLIPProcessor, CLIPI...

[View in documentation](test_processing_altclip.py_docs.md)

