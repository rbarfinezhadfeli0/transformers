# Keywords: configuration_tapas.py

**File**: `src/transformers/models/tapas/configuration_tapas.py`
**Keywords extracted**: 54

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...ng=utf-8 # Copyright 2020 Google Research and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](configuration_tapas.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...utils.py  """  from ...configuration_utils import PreTrainedConfig   class TapasConfig(PreTrainedConfig):     r"""  ...

[View in documentation](configuration_tapas.py_docs.md)

### `TapasConfig`

Occurrences: 4

Context: ...nfiguration_utils import PreTrainedConfig   class TapasConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_tapas.py_docs.md)

### `TapasModel`

Occurrences: 5

Context: ...iguration class to store the configuration of a [`TapasModel`]. It is used to instantiate a TAPAS     model ac...

[View in documentation](configuration_tapas.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...fig     ```"""      model_type = "tapas"      def __init__(         self,         vocab_size=30522,         ...

[View in documentation](configuration_tapas.py_docs.md)

### `aggregation_labels`

Occurrences: 7

Context: ...ny (strong or weak) supervision on cells.         aggregation_labels (`dict[int, label]`, *optional*):             The...

[View in documentation](configuration_tapas.py_docs.md)

### `aggregation_loss_weight`

Occurrences: 4

Context: ...mber of aggregation operators to predict.         aggregation_loss_weight (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_tapas.py_docs.md)

### `aggregation_temperature`

Occurrences: 4

Context: ...he skewness of cell logits probabilities.         aggregation_temperature (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_tapas.py_docs.md)

### `allow_empty_column_selection`

Occurrences: 4

Context: ...o only select cells from a single column.         allow_empty_column_selection (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_tapas.py_docs.md)

### `answer_loss_cutoff`

Occurrences: 4

Context: ... aggregation is predicted for an example.         answer_loss_cutoff (`float`, *optional*):             Ignore example...

[View in documentation](configuration_tapas.py_docs.md)

### `answer_loss_importance`

Occurrences: 4

Context: ...nly supervision for aggregation examples.         answer_loss_importance (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_tapas.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_tapas.py_docs.md)

### `average_approximation_function`

Occurrences: 4

Context: ... Gumbel-Softmax to aggregation selection.         average_approximation_function (`string`, *optional*, defaults to `"ratio"`):   ...

[View in documentation](configuration_tapas.py_docs.md)

### `average_logits_per_cell`

Occurrences: 4

Context: ...):             Maximum number of columns.         average_logits_per_cell (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_tapas.py_docs.md)

### `cell_selection_preference`

Occurrences: 4

Context: ...     `"first_order"` or `"second_order"`.         cell_selection_preference (`float`, *optional*):             Preference for...

[View in documentation](configuration_tapas.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: .../master/tapas/utils/hparam_utils.py  """  from ...configuration_utils import PreTrainedConfig   class TapasConfig(PreTr...

[View in documentation](configuration_tapas.py_docs.md)

### `disable_per_token_loss`

Occurrences: 4

Context: ... (i.e. use relative position embeddings).         disable_per_token_loss (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_tapas.py_docs.md)

### `first_order`

Occurrences: 1

Context: ...supervision case. One of `"ratio"`,             `"first_order"` or `"second_order"`.         cell_selection_pre...

[View in documentation](configuration_tapas.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ..., `"gelu"`,             `"relu"`, `"swish"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_tapas.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `Callable`, *optional*, defaults to `"g...

[View in documentation](configuration_tapas.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...`"swish"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_tapas.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ..._ids` passed when calling [`TapasModel`].         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_tapas.py_docs.md)

### `hparam_utils`

Occurrences: 3

Context: ...perparameters are taken from run_task_main.py and hparam_utils.py of the original implementation. URLS:  - https...

[View in documentation](configuration_tapas.py_docs.md)

### `huber_loss_delta`

Occurrences: 4

Context: ...imum of the predicted and expected value.         huber_loss_delta (`float`, *optional*):             Delta paramete...

[View in documentation](configuration_tapas.py_docs.md)

### `init_cell_selection_weights_to_zero`

Occurrences: 4

Context: ...hether to allow not to select any column.         init_cell_selection_weights_to_zero (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_tapas.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ..._ids` passed when calling [`TapasModel`].         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_tapas.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`TapasModel`].         hidd...

[View in documentation](configuration_tapas.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_tapas.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_tapas.py_docs.md)

### `max_num_columns`

Occurrences: 4

Context: ... 64):             Maximum number of rows.         max_num_columns (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_tapas.py_docs.md)

### `max_num_rows`

Occurrences: 4

Context: ...ples with answer loss larger than cutoff.         max_num_rows (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_tapas.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...ut ratio for the attention probabilities.         max_position_embeddings (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_tapas.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "tapas"      def __init__(         self,       ...

[View in documentation](configuration_tapas.py_docs.md)

### `no_aggregation_label_index`

Occurrences: 4

Context: ...NE", 1: "SUM", 2: "AVERAGE", 3: "COUNT"}`         no_aggregation_label_index (`int`, *optional*):             If the aggregati...

[View in documentation](configuration_tapas.py_docs.md)

### `num_aggregation_labels`

Occurrences: 4

Context: ...:             Weight for positive labels.         num_aggregation_labels (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_tapas.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_tapas.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_tapas.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...range=0.02,         layer_norm_eps=1e-12,         pad_token_id=0,         positive_label_weight=10.0,         nu...

[View in documentation](configuration_tapas.py_docs.md)

### `positive_label_weight`

Occurrences: 4

Context: ...n used by the layer normalization layers.         positive_label_weight (`float`, *optional*, defaults to 10.0):         ...

[View in documentation](configuration_tapas.py_docs.md)

### `reset_position_index_per_cell`

Occurrences: 4

Context: ...o that the initial probabilities are 50%.         reset_position_index_per_cell (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_tapas.py_docs.md)

### `run_task_main`

Occurrences: 3

Context: ...added parameters.  Hyperparameters are taken from run_task_main.py and hparam_utils.py of the original implementa...

[View in documentation](configuration_tapas.py_docs.md)

### `run_task_main.py`

Occurrences: 3

Context: ...added parameters.  Hyperparameters are taken from run_task_main.py and hparam_utils.py of the original implementatio...

[View in documentation](configuration_tapas.py_docs.md)

### `second_order`

Occurrences: 1

Context: ...ne of `"ratio"`,             `"first_order"` or `"second_order"`.         cell_selection_preference (`float`, *o...

[View in documentation](configuration_tapas.py_docs.md)

### `select_one_column`

Occurrences: 4

Context: ...      Whether to average logits per cell.         select_one_column (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_tapas.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ..., 10]`):             The vocabulary sizes of the `token_type_ids` passed when calling [`TapasModel`].         init...

[View in documentation](configuration_tapas.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...odels.       Example:      ```python     >>> from transformers import TapasModel, TapasConfig      >>> # Initial...

[View in documentation](configuration_tapas.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_tapas.py_docs.md)

### `type_vocab_sizes`

Occurrences: 5

Context: ...just in case (e.g., 512 or 1024 or 2048).         type_vocab_sizes (`list[int]`, *optional*, defaults to `[3, 256, 2...

[View in documentation](configuration_tapas.py_docs.md)

### `use_answer_as_supervision`

Occurrences: 4

Context: ...portance weight for the aggregation loss.         use_answer_as_supervision (`bool`, *optional*):             Whether to use ...

[View in documentation](configuration_tapas.py_docs.md)

### `use_gumbel_for_aggregation`

Occurrences: 4

Context: ...o apply Gumbel-Softmax to cell selection.         use_gumbel_for_aggregation (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_tapas.py_docs.md)

### `use_gumbel_for_cells`

Occurrences: 4

Context: ...to control the skewness of probabilities.         use_gumbel_for_cells (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_tapas.py_docs.md)

### `use_normalized_answer_loss`

Occurrences: 4

Context: ...mportance weight for the regression loss.         use_normalized_answer_loss (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_tapas.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...le-research/tapas/tree/master.      Args:         vocab_size (`int`, *optional*, defaults to 30522):          ...

[View in documentation](configuration_tapas.py_docs.md)

