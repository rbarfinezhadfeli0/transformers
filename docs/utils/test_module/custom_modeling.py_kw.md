# Keywords: custom_modeling.py

**File**: `utils/test_module/custom_modeling.py`
**Keywords extracted**: 13

---

## Keyword Index

### `CustomConfig`

Occurrences: 2

Context: ...reTrainedModel  from .custom_configuration import CustomConfig   class CustomModel(PreTrainedModel):     config_...

[View in documentation](custom_modeling.py_docs.md)

### `CustomModel`

Occurrences: 1

Context: ....custom_configuration import CustomConfig   class CustomModel(PreTrainedModel):     config_class = CustomConfig...

[View in documentation](custom_modeling.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...import torch  from transformers import PreTrainedModel  from .custom_configuration import CustomConfig  ...

[View in documentation](custom_modeling.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...dModel):     config_class = CustomConfig      def __init__(self, config):         super().__init__(config)  ...

[View in documentation](custom_modeling.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...(self, x):         return self.linear(x)      def _init_weights(self, module):         pass ...

[View in documentation](custom_modeling.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...mConfig   class CustomModel(PreTrainedModel):     config_class = CustomConfig      def __init__(self, config):  ...

[View in documentation](custom_modeling.py_docs.md)

### `custom_configuration`

Occurrences: 1

Context: ...  from transformers import PreTrainedModel  from .custom_configuration import CustomConfig   class CustomModel(PreTraine...

[View in documentation](custom_modeling.py_docs.md)

### `forward`

Occurrences: 1

Context: ...ig.hidden_size)         self.post_init()      def forward(self, x):         return self.linear(x)      def ...

[View in documentation](custom_modeling.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...fig)         self.linear = torch.nn.Linear(config.hidden_size, config.hidden_size)         self.post_init()    ...

[View in documentation](custom_modeling.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...fig.hidden_size, config.hidden_size)         self.post_init()      def forward(self, x):         return self....

[View in documentation](custom_modeling.py_docs.md)

### `torch`

Occurrences: 2

Context: ...import torch  from transformers import PreTrainedModel  from ....

[View in documentation](custom_modeling.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...import torch  from transformers import PreTrainedModel  from .custom_configuratio...

[View in documentation](custom_modeling.py_docs.md)

