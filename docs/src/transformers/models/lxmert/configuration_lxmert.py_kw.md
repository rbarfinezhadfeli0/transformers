# Keywords: configuration_lxmert.py

**File**: `src/transformers/models/lxmert/configuration_lxmert.py`
**Keywords extracted**: 44

---

## Keyword Index

### `BertModel`

Occurrences: 1

Context: ...bulary size of the *token_type_ids* passed into [`BertModel`].         initializer_range (`float`, *optional*...

[View in documentation](configuration_lxmert.py_docs.md)

### `LxmertConfig`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class LxmertConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_lxmert.py_docs.md)

### `LxmertModel`

Occurrences: 2

Context: ...iguration class to store the configuration of a [`LxmertModel`] or a [`TFLxmertModel`]. It is used     to insta...

[View in documentation](configuration_lxmert.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_lxmert.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...l_type = "lxmert"     attribute_map = {}      def __init__(         self,         vocab_size=30522,         ...

[View in documentation](configuration_lxmert.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_lxmert.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ... objective     """      model_type = "lxmert"     attribute_map = {}      def __init__(         self,         voc...

[View in documentation](configuration_lxmert.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...icense. """LXMERT model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_lxmert.py_docs.md)

### `cross_encoder`

Occurrences: 1

Context: ...   self.num_hidden_layers = {"vision": r_layers, "cross_encoder": x_layers, "language": l_layers}         super()...

[View in documentation](configuration_lxmert.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_lxmert.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class LxmertConfig(PreTrainedConfig):...

[View in documentation](configuration_lxmert.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `Callable`, *optional*, defaults to `"g...

[View in documentation](configuration_lxmert.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"silu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_lxmert.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...ing [`LxmertModel`] or [`TFLxmertModel`].         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_lxmert.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...oken_type_ids* passed into [`BertModel`].         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_lxmert.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`LxmertModel`] or [`TFLxmer...

[View in documentation](configuration_lxmert.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...     pooled-object feature as possessing.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_lxmert.py_docs.md)

### `l_layers`

Occurrences: 5

Context: ...zer for initializing all weight matrices.         l_layers (`int`, *optional*, defaults to 9):             N...

[View in documentation](configuration_lxmert.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class L...

[View in documentation](configuration_lxmert.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         max_position_embeddings (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_lxmert.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...he feature-regression loss objective     """      model_type = "lxmert"     attribute_map = {}      def __init...

[View in documentation](configuration_lxmert.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_lxmert.py_docs.md)

### `num_attr_labels`

Occurrences: 4

Context: ...  pooled-object feature as belonging too.         num_attr_labels (`int`, *optional*, defaults to 400):            ...

[View in documentation](configuration_lxmert.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ....visual_feat_loss = visual_feat_loss         self.num_hidden_layers = {"vision": r_layers, "cross_encoder": x_layers,...

[View in documentation](configuration_lxmert.py_docs.md)

### `num_object_labels`

Occurrences: 4

Context: ...f the datasets             have in total.         num_object_labels (`int`, *optional*, defaults to 1600):           ...

[View in documentation](configuration_lxmert.py_docs.md)

### `num_qa_labels`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         num_qa_labels (`int`, *optional*, defaults to 9500):           ...

[View in documentation](configuration_lxmert.py_docs.md)

### `r_layers`

Occurrences: 5

Context: ...n the Transformer cross modality encoder.         r_layers (`int`, *optional*, defaults to 5):             N...

[View in documentation](configuration_lxmert.py_docs.md)

### `task_mask_lm`

Occurrences: 4

Context: ... describe the image, the label will be 0.         task_mask_lm (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_lxmert.py_docs.md)

### `task_matched`

Occurrences: 4

Context: ...th multiple vision-based loss objectives.         task_matched (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_lxmert.py_docs.md)

### `task_obj_predict`

Occurrences: 4

Context: ... BERT) to the loss             objective.         task_obj_predict (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_lxmert.py_docs.md)

### `task_qa`

Occurrences: 4

Context: ...feature regression to the loss objective.         task_qa (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_lxmert.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...ts to 2):             The vocabulary size of the *token_type_ids* passed into [`BertModel`].         initializer_r...

[View in documentation](configuration_lxmert.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         l_l...

[View in documentation](configuration_lxmert.py_docs.md)

### `type_vocab_size`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         type_vocab_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_lxmert.py_docs.md)

### `visual_attr_loss`

Occurrences: 4

Context: ...late the object-prediction loss objective         visual_attr_loss (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_lxmert.py_docs.md)

### `visual_feat_dim`

Occurrences: 4

Context: ...layers in the Transformer visual encoder.         visual_feat_dim (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_lxmert.py_docs.md)

### `visual_feat_loss`

Occurrences: 4

Context: ...e the attribute-prediction loss objective         visual_feat_loss (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_lxmert.py_docs.md)

### `visual_loss_normalizer`

Occurrences: 4

Context: ...bounding box. i.e., (x, y, width, height)         visual_loss_normalizer (`float`, *optional*, defaults to 6.67):         ...

[View in documentation](configuration_lxmert.py_docs.md)

### `visual_obj_loss`

Occurrences: 4

Context: ... question-answering loss to the objective         visual_obj_loss (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_lxmert.py_docs.md)

### `visual_pos_dim`

Occurrences: 4

Context: ...  the size of each object feature itself.         visual_pos_dim (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_lxmert.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 30522):          ...

[View in documentation](configuration_lxmert.py_docs.md)

### `x_layers`

Occurrences: 5

Context: ...yers in the Transformer language encoder.         x_layers (`int`, *optional*, defaults to 5):             N...

[View in documentation](configuration_lxmert.py_docs.md)

