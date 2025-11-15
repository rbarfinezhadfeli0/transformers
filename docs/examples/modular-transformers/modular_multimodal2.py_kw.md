# Keywords: modular_multimodal2.py

**File**: `examples/modular-transformers/modular_multimodal2.py`
**Keywords extracted**: 17

---

## Keyword Index

### `ModuleList`

Occurrences: 1

Context: ...super().__init__(config)         self.layers = nn.ModuleList([Multimodal2VisionEncoderLayer(config) for _ in r...

[View in documentation](modular_multimodal2.py_docs.md)

### `Multimodal2VisionAttention`

Occurrences: 1

Context: ...formers.utils import add_start_docstrings   class Multimodal2VisionAttention(CLIPAttention):     pass   class Multimodal2Visio...

[View in documentation](modular_multimodal2.py_docs.md)

### `Multimodal2VisionEncoder`

Occurrences: 2

Context: ...  self.mlp = Multimodal2VisionMLP(config)   class Multimodal2VisionEncoder(CLIPEncoder):     def __init__(self, config):    ...

[View in documentation](modular_multimodal2.py_docs.md)

### `Multimodal2VisionEncoderLayer`

Occurrences: 3

Context: ...s Multimodal2VisionMLP(CLIPMLP):     pass   class Multimodal2VisionEncoderLayer(CLIPEncoderLayer):     def __init__(self, config)...

[View in documentation](modular_multimodal2.py_docs.md)

### `Multimodal2VisionMLP`

Occurrences: 3

Context: ...2VisionAttention(CLIPAttention):     pass   class Multimodal2VisionMLP(CLIPMLP):     pass   class Multimodal2VisionEncod...

[View in documentation](modular_multimodal2.py_docs.md)

### `Multimodal2VisionModel`

Occurrences: 2

Context: ..."Vision" prefixes, we cannot simply use ``` class Multimodal2VisionModel(CLIPVisionModel):     pass ``` with the hope that...

[View in documentation](modular_multimodal2.py_docs.md)

### `Multimodal2VisionPreTrainedModel`

Occurrences: 2

Context: ...ncoder = Multimodal2VisionEncoder(config)   class Multimodal2VisionPreTrainedModel(CLIPPreTrainedModel):     def _init_weights(self,...

[View in documentation](modular_multimodal2.py_docs.md)

### `Multimodal2VisionTransformer`

Occurrences: 2

Context: ... that the encoder arg should use it as well class Multimodal2VisionTransformer(CLIPVisionTransformer):     def __init__(self, co...

[View in documentation](modular_multimodal2.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...dal2VisionEncoderLayer(CLIPEncoderLayer):     def __init__(self, config):         super().__init__()        ...

[View in documentation](modular_multimodal2.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...sionPreTrainedModel(CLIPPreTrainedModel):     def _init_weights(self, module):         if isinstance(module, Mult...

[View in documentation](modular_multimodal2.py_docs.md)

### `add_start_docstrings`

Occurrences: 2

Context: ...sionTransformer, ) from transformers.utils import add_start_docstrings   class Multimodal2VisionAttention(CLIPAttention)...

[View in documentation](modular_multimodal2.py_docs.md)

### `modeling_clip`

Occurrences: 1

Context: ...om torch import nn  from transformers.models.clip.modeling_clip import (     CLIPMLP,     CLIPAttention,     CLIP...

[View in documentation](modular_multimodal2.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...2VisionEncoderLayer(config) for _ in range(config.num_hidden_layers)])   # Finally here the `Vision` part was correct...

[View in documentation](modular_multimodal2.py_docs.md)

### `torch`

Occurrences: 1

Context: ...ular, but is unfortunately unavoidable. """  from torch import nn  from transformers.models.clip.modeling...

[View in documentation](modular_multimodal2.py_docs.md)

### `transformers.models.clip.modeling_clip`

Occurrences: 1

Context: ...tely unavoidable. """  from torch import nn  from transformers.models.clip.modeling_clip import (     CLIPMLP,     CLIPAttention,     CLIP...

[View in documentation](modular_multimodal2.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...LIPVisionModel,     CLIPVisionTransformer, ) from transformers.utils import add_start_docstrings   class Multimodal2Vi...

[View in documentation](modular_multimodal2.py_docs.md)

### `vision_model`

Occurrences: 1

Context: ...ART_DOCSTRING = "doc"   # Here the only arg `self.vision_model = CLIPVisionTransformer(config)` in CLIPVisionMod...

[View in documentation](modular_multimodal2.py_docs.md)

