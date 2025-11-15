# Keywords: configuration_flaubert.py

**File**: `src/transformers/models/flaubert/configuration_flaubert.py`
**Keywords extracted**: 54

---

## Keyword Index

### `FlaubertConfig`

Occurrences: 3

Context: ...g   logger = logging.get_logger(__name__)   class FlaubertConfig(PreTrainedConfig):     """     This is the config...

[View in documentation](configuration_flaubert.py_docs.md)

### `FlaubertModel`

Occurrences: 2

Context: ...iguration class to store the configuration of a [`FlaubertModel`] or a [`TFFlaubertModel`]. It is     used to ins...

[View in documentation](configuration_flaubert.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...opyright 2019-present CNRS, Facebook Inc. and the HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](configuration_flaubert.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_flaubert.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ze",  # For backward compatibility     }      def __init__(         self,         pre_norm=False,         la...

[View in documentation](configuration_flaubert.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_flaubert.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...anguage.     """      model_type = "flaubert"     attribute_map = {         "hidden_size": "emb_dim",         "nu...

[View in documentation](configuration_flaubert.py_docs.md)

### `bos_index`

Occurrences: 4

Context: ...n used by the layer normalization layers.         bos_index (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_flaubert.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...       lang_id=0,         pad_token_id=2,         bos_token_id=0,         **kwargs,     ):         """Constructs...

[View in documentation](configuration_flaubert.py_docs.md)

### `cls_index`

Occurrences: 1

Context: ... of all tokens hidden states.                 - `"cls_index"`: Supply a Tensor of classification token positi...

[View in documentation](configuration_flaubert.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...he License. """Flaubert configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_flaubert.py_docs.md)

### `emb_dim`

Occurrences: 5

Context: ...[`FlaubertModel`] or [`TFFlaubertModel`].         emb_dim (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_flaubert.py_docs.md)

### `embed_init_std`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         embed_init_std (`float`, *optional*, defaults to 2048^-0.5):    ...

[View in documentation](configuration_flaubert.py_docs.md)

### `end_n_top`

Occurrences: 4

Context: ...     Used in the SQuAD evaluation script.         end_n_top (`int`, *optional*, defaults to 5):             U...

[View in documentation](configuration_flaubert.py_docs.md)

### `eos_index`

Occurrences: 4

Context: ...ning of sentence token in the vocabulary.         eos_index (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_flaubert.py_docs.md)

### `flaubert_base_uncased`

Occurrences: 2

Context: ...nfiguration to that of the FlauBERT     [flaubert/flaubert_base_uncased](https://huggingface.co/flaubert/flaubert_base_un...

[View in documentation](configuration_flaubert.py_docs.md)

### `gelu_activation`

Occurrences: 4

Context: ...t probability for the attention mechanism         gelu_activation (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_flaubert.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class FlaubertConfig(PreTrainedConfig...

[View in documentation](configuration_flaubert.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...utputs should have `config.num_labels` or `config.hidden_size` classes.         summary_first_dropout (`float`,...

[View in documentation](configuration_flaubert.py_docs.md)

### `init_std`

Occurrences: 4

Context: ... for initializing the embedding matrices.         init_std (`int`, *optional*, defaults to 50257):          ...

[View in documentation](configuration_flaubert.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by             the `inputs_ids` passed when calling [`FlaubertModel`] or [`TFFla...

[View in documentation](configuration_flaubert.py_docs.md)

### `is_encoder`

Occurrences: 4

Context: ...x of the masking token in the vocabulary.         is_encoder(`bool`, *optional*, defaults to `True`):         ...

[View in documentation](configuration_flaubert.py_docs.md)

### `lang_id`

Occurrences: 4

Context: ...s when generating text in an MLM context.         lang_id (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_flaubert.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...xcept the             embedding matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_flaubert.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class F...

[View in documentation](configuration_flaubert.py_docs.md)

### `mask_index`

Occurrences: 4

Context: ...x of the unknown token in the vocabulary.         mask_index (`int`, *optional*, defaults to 5):             T...

[View in documentation](configuration_flaubert.py_docs.md)

### `mask_token_id`

Occurrences: 4

Context: ...     Used in the SQuAD evaluation script.         mask_token_id (`int`, *optional*, defaults to 0):             M...

[View in documentation](configuration_flaubert.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...formation             on how to use them.         max_position_embeddings (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_flaubert.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...generating text in a given language.     """      model_type = "flaubert"     attribute_map = {         "hidde...

[View in documentation](configuration_flaubert.py_docs.md)

### `n_head`

Occurrences: 1

Context: ...hidden layers in the Transformer encoder.         n_head (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_flaubert.py_docs.md)

### `n_heads`

Occurrences: 4

Context: ...size": "emb_dim",         "num_attention_heads": "n_heads",         "num_hidden_layers": "n_layers",       ...

[View in documentation](configuration_flaubert.py_docs.md)

### `n_langs`

Occurrences: 4

Context: ...yer for the prediction             layer.         n_langs (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_flaubert.py_docs.md)

### `n_layer`

Occurrences: 1

Context: ... the encoder layers and the pooler layer.         n_layer (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_flaubert.py_docs.md)

### `n_layers`

Occurrences: 4

Context: ..._heads": "n_heads",         "num_hidden_layers": "n_layers",         "n_words": "vocab_size",  # For backwar...

[View in documentation](configuration_flaubert.py_docs.md)

### `n_words`

Occurrences: 4

Context: ...        "num_hidden_layers": "n_layers",         "n_words": "vocab_size",  # For backward compatibility    ...

[View in documentation](configuration_flaubert.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...ap = {         "hidden_size": "emb_dim",         "num_attention_heads": "n_heads",         "num_hidden_layers": "n_laye...

[View in documentation](configuration_flaubert.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...       "num_attention_heads": "n_heads",         "num_hidden_layers": "n_layers",         "n_words": "vocab_size",  #...

[View in documentation](configuration_flaubert.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...hether the projection outputs should have `config.num_labels` or `config.hidden_size` classes.         summary...

[View in documentation](configuration_flaubert.py_docs.md)

### `pad_index`

Occurrences: 4

Context: ... end of sentence token in the vocabulary.         pad_index (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_flaubert.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...      mask_token_id=0,         lang_id=0,         pad_token_id=2,         bos_token_id=0,         **kwargs,     ...

[View in documentation](configuration_flaubert.py_docs.md)

### `pre_norm`

Occurrences: 4

Context: ...Config`] for more information.      Args:         pre_norm (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_flaubert.py_docs.md)

### `sinusoidal_embeddings`

Occurrences: 4

Context: ...se a *gelu* activation instead of *relu*.         sinusoidal_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_flaubert.py_docs.md)

### `start_n_top`

Occurrences: 4

Context: ...used after the projection and activation.         start_n_top (`int`, *optional*, defaults to 5):             U...

[View in documentation](configuration_flaubert.py_docs.md)

### `summary_activation`

Occurrences: 4

Context: ...a projection after the vector extraction.         summary_activation (`str`, *optional*):             Argument used wh...

[View in documentation](configuration_flaubert.py_docs.md)

### `summary_first_dropout`

Occurrences: 4

Context: ..._labels` or `config.hidden_size` classes.         summary_first_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_flaubert.py_docs.md)

### `summary_proj_to_labels`

Occurrences: 4

Context: ...other value will result in no activation.         summary_proj_to_labels (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_flaubert.py_docs.md)

### `summary_type`

Occurrences: 4

Context: ...oder or decoder as seen in Vaswani et al.         summary_type (`string`, *optional*, defaults to "first"):     ...

[View in documentation](configuration_flaubert.py_docs.md)

### `summary_use_proj`

Occurrences: 4

Context: ...mplemented now, use multi-head attention.         summary_use_proj (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_flaubert.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 2

Context: ...^-0.5):             The standard deviation of the truncated_normal_initializer for initializing the embedding matrices.         ...

[View in documentation](configuration_flaubert.py_docs.md)

### `unk_index`

Occurrences: 4

Context: ...x of the padding token in the vocabulary.         unk_index (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_flaubert.py_docs.md)

### `use_lang_emb`

Occurrences: 4

Context: ...handles. Set to 1 for monolingual models.         use_lang_emb (`bool`, *optional*, defaults to `True`)         ...

[View in documentation](configuration_flaubert.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...           Structured Dropout. ICLR 2020)         vocab_size (`int`, *optional*, defaults to 30145):          ...

[View in documentation](configuration_flaubert.py_docs.md)

