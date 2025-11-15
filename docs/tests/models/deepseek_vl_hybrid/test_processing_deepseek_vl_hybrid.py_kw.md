# Keywords: test_processing_deepseek_vl_hybrid.py

**File**: `tests/models/deepseek_vl_hybrid/test_processing_deepseek_vl_hybrid.py`
**Keywords extracted**: 32

---

## Keyword Index

### `DeepseekVLHybridImageProcessor`

Occurrences: 2

Context: ..._vision_available():     from transformers import DeepseekVLHybridImageProcessor   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sen...

[View in documentation](test_processing_deepseek_vl_hybrid.py_docs.md)

### `DeepseekVLHybridProcessor`

Occurrences: 2

Context: ...empfile import unittest  from transformers import DeepseekVLHybridProcessor, LlamaTokenizer from transformers.testing_utils i...

[View in documentation](test_processing_deepseek_vl_hybrid.py_docs.md)

### `DeepseekVLHybridProcessorTest`

Occurrences: 1

Context: ..._dir("fixtures/test_sentencepiece.model")   class DeepseekVLHybridProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_deepseek_vl_hybrid.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_processing_deepseek_vl_hybrid.py_docs.md)

### `LlamaTokenizer`

Occurrences: 2

Context: ...om transformers import DeepseekVLHybridProcessor, LlamaTokenizer from transformers.testing_utils import get_tests_...

[View in documentation](test_processing_deepseek_vl_hybrid.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_available():     from transformers...

[View in documentation](test_processing_deepseek_vl_hybrid.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ybridProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = DeepseekVLHybridProcessor...

[View in documentation](test_processing_deepseek_vl_hybrid.py_docs.md)

### `add_generation_prompt`

Occurrences: 3

Context: ...sistant' %}Assistant:{% if not (loop.last and not add_generation_prompt and message['content'][0]['type']=='text' and mes...

[View in documentation](test_processing_deepseek_vl_hybrid.py_docs.md)

### `chat_template`

Occurrences: 1

Context: ...e_processor_dict():         return {             "chat_template": "{% set seps = ['\n\n', '<\uff5cend\u2581of\u25...

[View in documentation](test_processing_deepseek_vl_hybrid.py_docs.md)

### `extra_special_tokens`

Occurrences: 1

Context: ...             vocab_file=SAMPLE_VOCAB,             extra_special_tokens={                 "pad_token": "<｜end▁of▁sentence...

[View in documentation](test_processing_deepseek_vl_hybrid.py_docs.md)

### `get_tests_dir`

Occurrences: 2

Context: ...aTokenizer from transformers.testing_utils import get_tests_dir from transformers.utils import is_vision_availabl...

[View in documentation](test_processing_deepseek_vl_hybrid.py_docs.md)

### `image_placeholder`

Occurrences: 2

Context: ...▁of▁sentence｜>",                 "image_token": "<image_placeholder>",             },         )         processor_kwa...

[View in documentation](test_processing_deepseek_vl_hybrid.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...     self.tmpdirname = tempfile.mkdtemp()         image_processor = DeepseekVLHybridImageProcessor()         tokeni...

[View in documentation](test_processing_deepseek_vl_hybrid.py_docs.md)

### `image_token`

Occurrences: 1

Context: ...d_token": "<｜end▁of▁sentence｜>",                 "image_token": "<image_placeholder>",             },         )...

[View in documentation](test_processing_deepseek_vl_hybrid.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...port get_tests_dir from transformers.utils import is_vision_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_deepseek_vl_hybrid.py_docs.md)

### `num_image_tokens`

Occurrences: 1

Context: ...ion_prompt %}Assistant:{% endif %}",             "num_image_tokens": 576,         }  # fmt: skip ...

[View in documentation](test_processing_deepseek_vl_hybrid.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...          extra_special_tokens={                 "pad_token": "<｜end▁of▁sentence｜>",                 "image_t...

[View in documentation](test_processing_deepseek_vl_hybrid.py_docs.md)

### `prepare_processor_dict`

Occurrences: 2

Context: ...     },         )         processor_kwargs = self.prepare_processor_dict()         processor = self.processor_class(      ...

[View in documentation](test_processing_deepseek_vl_hybrid.py_docs.md)

### `processor_class`

Occurrences: 2

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = DeepseekVLHybridProcessor      def setUp(self):...

[View in documentation](test_processing_deepseek_vl_hybrid.py_docs.md)

### `processor_kwargs`

Occurrences: 2

Context: ...e_placeholder>",             },         )         processor_kwargs = self.prepare_processor_dict()         processor...

[View in documentation](test_processing_deepseek_vl_hybrid.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...  **processor_kwargs,         )         processor.save_pretrained(self.tmpdirname)      @staticmethod     def prepa...

[View in documentation](test_processing_deepseek_vl_hybrid.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...cessor_class = DeepseekVLHybridProcessor      def setUp(self):         self.tmpdirname = tempfile.mkdtemp...

[View in documentation](test_processing_deepseek_vl_hybrid.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...sions and # limitations under the License. import tempfile import unittest  from transformers import Deepsee...

[View in documentation](test_processing_deepseek_vl_hybrid.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...formers.utils import is_vision_available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_availa...

[View in documentation](test_processing_deepseek_vl_hybrid.py_docs.md)

### `test_sentencepiece`

Occurrences: 1

Context: ...rocessor   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sentencepiece.model")   class DeepseekVLHybridProcessorTest(Pro...

[View in documentation](test_processing_deepseek_vl_hybrid.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...HybridProcessor, LlamaTokenizer from transformers.testing_utils import get_tests_dir from transformers.utils impo...

[View in documentation](test_processing_deepseek_vl_hybrid.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...he License. import tempfile import unittest  from transformers import DeepseekVLHybridProcessor, LlamaTokenizer ...

[View in documentation](test_processing_deepseek_vl_hybrid.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...rt DeepseekVLHybridProcessor, LlamaTokenizer from transformers.testing_utils import get_tests_dir from transformers.utils impo...

[View in documentation](test_processing_deepseek_vl_hybrid.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...nsformers.testing_utils import get_tests_dir from transformers.utils import is_vision_available  from ...test_processi...

[View in documentation](test_processing_deepseek_vl_hybrid.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...tations under the License. import tempfile import unittest  from transformers import DeepseekVLHybridProcess...

[View in documentation](test_processing_deepseek_vl_hybrid.py_docs.md)

### `vocab_file`

Occurrences: 1

Context: ...)         tokenizer = LlamaTokenizer(             vocab_file=SAMPLE_VOCAB,             extra_special_tokens={ ...

[View in documentation](test_processing_deepseek_vl_hybrid.py_docs.md)

