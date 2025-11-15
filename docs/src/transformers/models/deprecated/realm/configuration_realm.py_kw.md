# Keywords: configuration_realm.py

**File**: `src/transformers/models/deprecated/realm/configuration_realm.py`
**Keywords extracted**: 44

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...=utf-8 # Copyright 2022 The REALM authors and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](configuration_realm.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...guration."""  from ....configuration_utils import PreTrainedConfig from ....utils import logging   logger = logging....

[View in documentation](configuration_realm.py_docs.md)

### `RealmConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class RealmConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_realm.py_docs.md)

### `RealmEmbedder`

Occurrences: 5

Context: ...ion class to store the configuration of      1. [`RealmEmbedder`]     2. [`RealmScorer`]     3. [`RealmKnowledgeA...

[View in documentation](configuration_realm.py_docs.md)

### `RealmKnowledgeAugEncoder`

Occurrences: 4

Context: ...[`RealmEmbedder`]     2. [`RealmScorer`]     3. [`RealmKnowledgeAugEncoder`]     4. [`RealmRetriever`]     5. [`RealmReader`...

[View in documentation](configuration_realm.py_docs.md)

### `RealmReader`

Occurrences: 3

Context: ...geAugEncoder`]     4. [`RealmRetriever`]     5. [`RealmReader`]     6. [`RealmForOpenQA`]      It is used to in...

[View in documentation](configuration_realm.py_docs.md)

### `RealmRetriever`

Occurrences: 1

Context: ...er`]     3. [`RealmKnowledgeAugEncoder`]     4. [`RealmRetriever`]     5. [`RealmReader`]     6. [`RealmForOpenQA`...

[View in documentation](configuration_realm.py_docs.md)

### `RealmScorer`

Occurrences: 4

Context: ...nfiguration of      1. [`RealmEmbedder`]     2. [`RealmScorer`]     3. [`RealmKnowledgeAugEncoder`]     4. [`Re...

[View in documentation](configuration_realm.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...fig     ```"""      model_type = "realm"      def __init__(         self,         vocab_size=30522,         ...

[View in documentation](configuration_realm.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_realm.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...r_beam_size=5000,         pad_token_id=1,         bos_token_id=0,         eos_token_id=2,         **kwargs,     ...

[View in documentation](configuration_realm.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...cense. """REALM model configuration."""  from ....configuration_utils import PreTrainedConfig from ....utils import log...

[View in documentation](configuration_realm.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...  pad_token_id=1,         bos_token_id=0,         eos_token_id=2,         **kwargs,     ):         super().__ini...

[View in documentation](configuration_realm.py_docs.md)

### `gelu_new`

Occurrences: 3

Context: ...t (`str` or `function`, *optional*, defaults to `"gelu_new"`):             The non-linear activation functio...

[View in documentation](configuration_realm.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ... from ....utils import logging   logger = logging.get_logger(__name__)   class RealmConfig(PreTrainedConfig): ...

[View in documentation](configuration_realm.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_realm.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_realm.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...ncoder`], or             [`RealmReader`].         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_realm.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...nowledgeAugEncoder`], or [`RealmReader`].         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_realm.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`RealmEmbedder`], [`RealmSc...

[View in documentation](configuration_realm.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... RealmScorer or RealmKnowledgeAugEncoder.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_realm.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_realm.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ils import PreTrainedConfig from ....utils import logging   logger = logging.get_logger(__name__)   class R...

[View in documentation](configuration_realm.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         max_position_embeddings (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_realm.py_docs.md)

### `max_span_width`

Occurrences: 4

Context: ...         Dimension of the reader's spans.         max_span_width (`int`, *optional*, defaults to 10):             ...

[View in documentation](configuration_realm.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "realm"      def __init__(         self,       ...

[View in documentation](configuration_realm.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_realm.py_docs.md)

### `num_block_records`

Occurrences: 4

Context: ...   Maximum sequence length of the reader.         num_block_records (`int`, *optional*, defaults to 13353718):       ...

[View in documentation](configuration_realm.py_docs.md)

### `num_candidates`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         num_candidates (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_realm.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...on of the retriever(embedder) projection.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_realm.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...3353718,         searcher_beam_size=5000,         pad_token_id=1,         bos_token_id=0,         eos_token_id=2...

[View in documentation](configuration_realm.py_docs.md)

### `reader_beam_size`

Occurrences: 5

Context: ... the reader's layer normalization layers.         reader_beam_size (`int`, *optional*, defaults to 5):             B...

[View in documentation](configuration_realm.py_docs.md)

### `reader_layer_norm_eps`

Occurrences: 4

Context: ...            Max span width of the reader.         reader_layer_norm_eps (`float`, *optional*, defaults to 1e-3):         ...

[View in documentation](configuration_realm.py_docs.md)

### `reader_seq_len`

Occurrences: 4

Context: ... 5):             Beam size of the reader.         reader_seq_len (`int`, *optional*, defaults to 288+32):         ...

[View in documentation](configuration_realm.py_docs.md)

### `retriever_proj_size`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         retriever_proj_size (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_realm.py_docs.md)

### `searcher_beam_size`

Occurrences: 5

Context: ...18):             Number of block records.         searcher_beam_size (`int`, *optional*, defaults to 5000):           ...

[View in documentation](configuration_realm.py_docs.md)

### `span_hidden_size`

Occurrences: 4

Context: ...n used by the layer normalization layers.         span_hidden_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_realm.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...ts to 2):             The vocabulary size of the `token_type_ids` passed when calling [`RealmEmbedder`], [`RealmSc...

[View in documentation](configuration_realm.py_docs.md)

### `transformers`

Occurrences: 1

Context: ..._size*.      Example:      ```python     >>> from transformers import RealmConfig, RealmEmbedder      >>> # Init...

[View in documentation](configuration_realm.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_realm.py_docs.md)

### `type_vocab_size`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         type_vocab_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_realm.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 30522):          ...

[View in documentation](configuration_realm.py_docs.md)

