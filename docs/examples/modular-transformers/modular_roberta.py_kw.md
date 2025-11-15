# Keywords: modular_roberta.py

**File**: `examples/modular-transformers/modular_roberta.py`
**Keywords extracted**: 13

---

## Keyword Index

### `BertEmbeddings`

Occurrences: 2

Context: ...rom transformers.models.bert.modeling_bert import BertEmbeddings, BertModel   class RobertaEmbeddings(BertEmbeddin...

[View in documentation](modular_roberta.py_docs.md)

### `BertModel`

Occurrences: 2

Context: ....models.bert.modeling_bert import BertEmbeddings, BertModel   class RobertaEmbeddings(BertEmbeddings):     de...

[View in documentation](modular_roberta.py_docs.md)

### `RobertaEmbeddings`

Occurrences: 1

Context: ...ing_bert import BertEmbeddings, BertModel   class RobertaEmbeddings(BertEmbeddings):     def __init__(self, config): ...

[View in documentation](modular_roberta.py_docs.md)

### `RobertaModel`

Occurrences: 1

Context: ...idden_size, config.pad_token_id         )   class RobertaModel(BertModel):     def __init__(self, config, add_po...

[View in documentation](modular_roberta.py_docs.md)

### `__init__`

Occurrences: 4

Context: ... class RobertaEmbeddings(BertEmbeddings):     def __init__(self, config):         super().__init__(config)  ...

[View in documentation](modular_roberta.py_docs.md)

### `add_pooling_layer`

Occurrences: 1

Context: ...aModel(BertModel):     def __init__(self, config, add_pooling_layer=True):         super().__init__(self, config) ...

[View in documentation](modular_roberta.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...           config.max_position_embeddings, config.hidden_size, config.pad_token_id         )   class RobertaMod...

[View in documentation](modular_roberta.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...ion_embeddings = nn.Embedding(             config.max_position_embeddings, config.hidden_size, config.pad_token_id         ...

[View in documentation](modular_roberta.py_docs.md)

### `modeling_bert`

Occurrences: 1

Context: ...ort torch.nn as nn  from transformers.models.bert.modeling_bert import BertEmbeddings, BertModel   class RobertaE...

[View in documentation](modular_roberta.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...g):         super().__init__(config)         self.pad_token_id = config.pad_token_id         self.position_embed...

[View in documentation](modular_roberta.py_docs.md)

### `position_embeddings`

Occurrences: 1

Context: ...f.pad_token_id = config.pad_token_id         self.position_embeddings = nn.Embedding(             config.max_position_e...

[View in documentation](modular_roberta.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...import torch.nn as nn  from transformers.models.bert.modeling_ber...

[View in documentation](modular_roberta.py_docs.md)

### `transformers.models.bert.modeling_bert`

Occurrences: 1

Context: ...import torch.nn as nn  from transformers.models.bert.modeling_bert import BertEmbeddings, BertModel   class RobertaE...

[View in documentation](modular_roberta.py_docs.md)

