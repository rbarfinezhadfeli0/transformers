# Keywords: custom_pipeline.py

**File**: `utils/test_module/custom_pipeline.py`
**Keywords extracted**: 17

---

## Keyword Index

### `PairClassificationPipeline`

Occurrences: 1

Context: .../ shifted_exp.sum(axis=-1, keepdims=True)   class PairClassificationPipeline(Pipeline):     def _sanitize_parameters(self, **k...

[View in documentation](custom_pipeline.py_docs.md)

### `Pipeline`

Occurrences: 2

Context: ...import numpy as np  from transformers import Pipeline   def softmax(outputs):     maxes = np.max(output...

[View in documentation](custom_pipeline.py_docs.md)

### `_forward`

Occurrences: 1

Context: ...t_pair=second_text, return_tensors="pt")      def _forward(self, model_inputs):         return self.model(**...

[View in documentation](custom_pipeline.py_docs.md)

### `_sanitize_parameters`

Occurrences: 1

Context: ...ass PairClassificationPipeline(Pipeline):     def _sanitize_parameters(self, **kwargs):         preprocess_kwargs = {}  ...

[View in documentation](custom_pipeline.py_docs.md)

### `best_class`

Occurrences: 3

Context: ...         probabilities = softmax(logits)          best_class = np.argmax(probabilities)         label = self.m...

[View in documentation](custom_pipeline.py_docs.md)

### `model_inputs`

Occurrences: 2

Context: ...ext, return_tensors="pt")      def _forward(self, model_inputs):         return self.model(**model_inputs)      ...

[View in documentation](custom_pipeline.py_docs.md)

### `model_outputs`

Occurrences: 2

Context: ....model(**model_inputs)      def postprocess(self, model_outputs):         logits = model_outputs.logits[0].numpy(...

[View in documentation](custom_pipeline.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...import numpy as np  from transformers import Pipeline   def so...

[View in documentation](custom_pipeline.py_docs.md)

### `postprocess`

Occurrences: 1

Context: ...       return self.model(**model_inputs)      def postprocess(self, model_outputs):         logits = model_outp...

[View in documentation](custom_pipeline.py_docs.md)

### `preprocess`

Occurrences: 1

Context: ...        return preprocess_kwargs, {}, {}      def preprocess(self, text, second_text=None):         return sel...

[View in documentation](custom_pipeline.py_docs.md)

### `preprocess_kwargs`

Occurrences: 3

Context: ...def _sanitize_parameters(self, **kwargs):         preprocess_kwargs = {}         if "second_text" in kwargs:         ...

[View in documentation](custom_pipeline.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...eturn self.tokenizer(text, text_pair=second_text, return_tensors="pt")      def _forward(self, model_inputs):     ...

[View in documentation](custom_pipeline.py_docs.md)

### `second_text`

Occurrences: 5

Context: ...args):         preprocess_kwargs = {}         if "second_text" in kwargs:             preprocess_kwargs["second...

[View in documentation](custom_pipeline.py_docs.md)

### `shifted_exp`

Occurrences: 3

Context: ...xes = np.max(outputs, axis=-1, keepdims=True)     shifted_exp = np.exp(outputs - maxes)     return shifted_exp ...

[View in documentation](custom_pipeline.py_docs.md)

### `softmax`

Occurrences: 2

Context: ...py as np  from transformers import Pipeline   def softmax(outputs):     maxes = np.max(outputs, axis=-1, ke...

[View in documentation](custom_pipeline.py_docs.md)

### `text_pair`

Occurrences: 1

Context: ...d_text=None):         return self.tokenizer(text, text_pair=second_text, return_tensors="pt")      def _forwa...

[View in documentation](custom_pipeline.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...import numpy as np  from transformers import Pipeline   def softmax(outputs):     maxes...

[View in documentation](custom_pipeline.py_docs.md)

