# Keywords: test_modeling_shieldgemma2.py

**File**: `tests/models/shieldgemma2/test_modeling_shieldgemma2.py`
**Keywords extracted**: 25

---

## Keyword Index

### `BitsAndBytesConfig`

Occurrences: 2

Context: ...s from PIL import Image  from transformers import BitsAndBytesConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_shieldgemma2.py_docs.md)

### `BytesIO`

Occurrences: 2

Context: ... Gemma3 model."""  import unittest from io import BytesIO  import requests from PIL import Image  from tran...

[View in documentation](test_modeling_shieldgemma2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_shieldgemma2.py_docs.md)

### `Image`

Occurrences: 2

Context: ...o import BytesIO  import requests from PIL import Image  from transformers import BitsAndBytesConfig, is_...

[View in documentation](test_modeling_shieldgemma2.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Gemma3 model."""  import unittest from io import ...

[View in documentation](test_modeling_shieldgemma2.py_docs.md)

### `ShieldGemma2ForImageClassification`

Occurrences: 2

Context: ...s_torch_available():     from transformers import ShieldGemma2ForImageClassification, ShieldGemma2Processor   @slow @require_torch_acc...

[View in documentation](test_modeling_shieldgemma2.py_docs.md)

### `ShieldGemma2IntegrationTest`

Occurrences: 1

Context: ...quire_torch_accelerator @require_read_token class ShieldGemma2IntegrationTest(unittest.TestCase):     def tearDown(self):      ...

[View in documentation](test_modeling_shieldgemma2.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ..._token class ShieldGemma2IntegrationTest(unittest.TestCase):     def tearDown(self):         cleanup(torch_d...

[View in documentation](test_modeling_shieldgemma2.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...4b-it"          processor = ShieldGemma2Processor.from_pretrained(model_id, padding_side="left")         url = "htt...

[View in documentation](test_modeling_shieldgemma2.py_docs.md)

### `gc_collect`

Occurrences: 1

Context: ...def tearDown(self):         cleanup(torch_device, gc_collect=True)      def test_model(self):         model_id...

[View in documentation](test_modeling_shieldgemma2.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...age  from transformers import BitsAndBytesConfig, is_torch_available from transformers.testing_utils import (     clea...

[View in documentation](test_modeling_shieldgemma2.py_docs.md)

### `model_id`

Occurrences: 3

Context: ..._collect=True)      def test_model(self):         model_id = "google/shieldgemma-2-4b-it"          processor...

[View in documentation](test_modeling_shieldgemma2.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...= ShieldGemma2Processor.from_pretrained(model_id, padding_side="left")         url = "https://huggingface.co/dat...

[View in documentation](test_modeling_shieldgemma2.py_docs.md)

### `quantization_config`

Occurrences: 1

Context: ...sification.from_pretrained(             model_id, quantization_config=BitsAndBytesConfig(load_in_4bit=True)         )  ...

[View in documentation](test_modeling_shieldgemma2.py_docs.md)

### `requests`

Occurrences: 2

Context: ..."  import unittest from io import BytesIO  import requests from PIL import Image  from transformers import B...

[View in documentation](test_modeling_shieldgemma2.py_docs.md)

### `require_read_token`

Occurrences: 2

Context: ...nsformers.testing_utils import (     cleanup,     require_read_token,     require_torch_accelerator,     slow,     tor...

[View in documentation](test_modeling_shieldgemma2.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...import (     cleanup,     require_read_token,     require_torch_accelerator,     slow,     torch_device, )   if is_torch_avai...

[View in documentation](test_modeling_shieldgemma2.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...    )          inputs = processor(images=[image], return_tensors="pt").to(torch_device)         output = model(**i...

[View in documentation](test_modeling_shieldgemma2.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...Gemma2IntegrationTest(unittest.TestCase):     def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_shieldgemma2.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def test_model(self):         model_id = "google/shieldgemma-2-4...

[View in documentation](test_modeling_shieldgemma2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...BytesConfig, is_torch_available from transformers.testing_utils import (     cleanup,     require_read_token,    ...

[View in documentation](test_modeling_shieldgemma2.py_docs.md)

### `torch_device`

Occurrences: 3

Context: ...ken,     require_torch_accelerator,     slow,     torch_device, )   if is_torch_available():     from transforme...

[View in documentation](test_modeling_shieldgemma2.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...esIO  import requests from PIL import Image  from transformers import BitsAndBytesConfig, is_torch_available fro...

[View in documentation](test_modeling_shieldgemma2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...mport BitsAndBytesConfig, is_torch_available from transformers.testing_utils import (     cleanup,     require_read_token,    ...

[View in documentation](test_modeling_shieldgemma2.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ng suite for the PyTorch Gemma3 model."""  import unittest from io import BytesIO  import requests from PIL ...

[View in documentation](test_modeling_shieldgemma2.py_docs.md)

