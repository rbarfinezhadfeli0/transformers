# Keywords: test_processing_llama4.py

**File**: `tests/models/llama4/test_processing_llama4.py`
**Keywords extracted**: 30

---

## Keyword Index

### `AutoProcessor`

Occurrences: 3

Context: ...empfile import unittest  from transformers import AutoProcessor, Llama4Processor, PreTrainedTokenizerFast from tr...

[View in documentation](test_processing_llama4.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_llama4.py_docs.md)

### `Llama4ImageProcessorFast`

Occurrences: 2

Context: ..._vision_available():     from transformers import Llama4ImageProcessorFast   @require_vision class Llama4ProcessorTest(Proce...

[View in documentation](test_processing_llama4.py_docs.md)

### `Llama4ProcessorTest`

Occurrences: 1

Context: ... Llama4ImageProcessorFast   @require_vision class Llama4ProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_llama4.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 2

Context: ...ansformers import AutoProcessor, Llama4Processor, PreTrainedTokenizerFast from transformers.testing_utils import require_vi...

[View in documentation](test_processing_llama4.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_available():     from transformers...

[View in documentation](test_processing_llama4.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...lama4ProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = Llama4Processor      @cla...

[View in documentation](test_processing_llama4.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ... 20})         tokenizer = PreTrainedTokenizerFast.from_pretrained("unsloth/Llama-3.2-11B-Vision-Instruct-unsloth-bn...

[View in documentation](test_processing_llama4.py_docs.md)

### `get_image_processor`

Occurrences: 1

Context: ...ned(self.tmpdirname, **kwargs).tokenizer      def get_image_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_llama4.py_docs.md)

### `get_tokenizer`

Occurrences: 1

Context: ... cls.image_token = processor.image_token      def get_tokenizer(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_llama4.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...     cls.tmpdirname = tempfile.mkdtemp()          image_processor = Llama4ImageProcessorFast(max_patches=1, size={"...

[View in documentation](test_processing_llama4.py_docs.md)

### `image_token`

Occurrences: 2

Context: ...essor.save_pretrained(cls.tmpdirname)         cls.image_token = processor.image_token      def get_tokenizer(se...

[View in documentation](test_processing_llama4.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ort require_vision from transformers.utils import is_vision_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_llama4.py_docs.md)

### `max_patches`

Occurrences: 1

Context: ...       image_processor = Llama4ImageProcessorFast(max_patches=1, size={"height": 20, "width": 20})         toke...

[View in documentation](test_processing_llama4.py_docs.md)

### `prepare_processor_dict`

Occurrences: 1

Context: ...unsloth-bnb-4bit")         processor_kwargs = cls.prepare_processor_dict()         processor = Llama4Processor(image_proce...

[View in documentation](test_processing_llama4.py_docs.md)

### `processor_class`

Occurrences: 1

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = Llama4Processor      @classmethod     def setUp...

[View in documentation](test_processing_llama4.py_docs.md)

### `processor_kwargs`

Occurrences: 2

Context: ....2-11B-Vision-Instruct-unsloth-bnb-4bit")         processor_kwargs = cls.prepare_processor_dict()         processor ...

[View in documentation](test_processing_llama4.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...enizerFast from transformers.testing_utils import require_vision from transformers.utils import is_vision_availabl...

[View in documentation](test_processing_llama4.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ... tokenizer, **processor_kwargs)         processor.save_pretrained(cls.tmpdirname)         cls.image_token = process...

[View in documentation](test_processing_llama4.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...class = Llama4Processor      @classmethod     def setUpClass(cls):         cls.tmpdirname = tempfile.mkdtemp()...

[View in documentation](test_processing_llama4.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...ions and # limitations under the License.  import shutil import tempfile import unittest  from transformer...

[View in documentation](test_processing_llama4.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...kwargs).image_processor      @classmethod     def tearDownClass(cls):         shutil.rmtree(cls.tmpdirname) ...

[View in documentation](test_processing_llama4.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...itations under the License.  import shutil import tempfile import unittest  from transformers import AutoPro...

[View in documentation](test_processing_llama4.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...formers.utils import is_vision_available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_availa...

[View in documentation](test_processing_llama4.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...cessor, PreTrainedTokenizerFast from transformers.testing_utils import require_vision from transformers.utils imp...

[View in documentation](test_processing_llama4.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...port shutil import tempfile import unittest  from transformers import AutoProcessor, Llama4Processor, PreTrained...

[View in documentation](test_processing_llama4.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...or, Llama4Processor, PreTrainedTokenizerFast from transformers.testing_utils import require_vision from transformers.utils imp...

[View in documentation](test_processing_llama4.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...sformers.testing_utils import require_vision from transformers.utils import is_vision_available  from ...test_processi...

[View in documentation](test_processing_llama4.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...he License.  import shutil import tempfile import unittest  from transformers import AutoProcessor, Llama4Pr...

[View in documentation](test_processing_llama4.py_docs.md)

