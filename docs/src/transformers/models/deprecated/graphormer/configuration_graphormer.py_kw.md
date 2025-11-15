# Keywords: configuration_graphormer.py

**File**: `src/transformers/models/deprecated/graphormer/configuration_graphormer.py`
**Keywords extracted**: 57

---

## Keyword Index

### `GraphormerConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class GraphormerConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_graphormer.py_docs.md)

### `GraphormerForGraphClassification`

Occurrences: 2

Context: ...``python             >>> from transformers import GraphormerForGraphClassification, GraphormerConfig              >>> # Initializing...

[View in documentation](configuration_graphormer.py_docs.md)

### `GraphormerModel`

Occurrences: 1

Context: ...guration class to store the configuration of a [`~GraphormerModel`]. It is used to instantiate an     Graphormer mo...

[View in documentation](configuration_graphormer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...8 # Copyright 2022 Microsoft, clefourrier and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_graphormer.py_docs.md)

### `LayerDrop`

Occurrences: 2

Context: ...t`, *optional*, defaults to 0.0):             The LayerDrop probability for the encoder. See the [LayerDrop p...

[View in documentation](configuration_graphormer.py_docs.md)

### `Optional`

Occurrences: 4

Context: ...hormer model configuration"""  from typing import Optional  from ....configuration_utils import PreTrainedCo...

[View in documentation](configuration_graphormer.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...ort Optional  from ....configuration_utils import PreTrainedConfig from ....utils import logging   logger = logging....

[View in documentation](configuration_graphormer.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...gnore_at_inference = ["past_key_values"]      def __init__(         self,         num_classes: int = 1,     ...

[View in documentation](configuration_graphormer.py_docs.md)

### `activation_dropout`

Occurrences: 4

Context: ...ut probability for the attention weights.         activation_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_graphormer.py_docs.md)

### `activation_fn`

Occurrences: 3

Context: ...     apply_graphormer_init: bool = False,         activation_fn: str = "gelu",         embed_scale: Optional[floa...

[View in documentation](configuration_graphormer.py_docs.md)

### `activation_function`

Occurrences: 1

Context: ...s self attentive (False not implemented).         activation_function (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_graphormer.py_docs.md)

### `apply_graphormer_init`

Occurrences: 4

Context: ... post layernorm will be             used.         apply_graphormer_init (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_graphormer.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_graphormer.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...ion: bool = True,         pad_token_id=0,         bos_token_id=1,         eos_token_id=2,         **kwargs,     ...

[View in documentation](configuration_graphormer.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...uration"""  from typing import Optional  from ....configuration_utils import PreTrainedConfig from ....utils import log...

[View in documentation](configuration_graphormer.py_docs.md)

### `edge_type`

Occurrences: 4

Context: ... preprocessing and             collation.         edge_type (`str`, *optional*, defaults to multihop):       ...

[View in documentation](configuration_graphormer.py_docs.md)

### `embed_scale`

Occurrences: 4

Context: ...ntion module - unsupported at the moment.         embed_scale(`float`, *optional*, defaults to None):          ...

[View in documentation](configuration_graphormer.py_docs.md)

### `embedding_dim`

Occurrences: 5

Context: ...lts to 12):             Number of layers.         embedding_dim (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_graphormer.py_docs.md)

### `encoder_normalize_before`

Occurrences: 5

Context: ...  Number of transformer layers to freeze.         encoder_normalize_before (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_graphormer.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...  pad_token_id=0,         bos_token_id=1,         eos_token_id=2,         **kwargs,     ):         self.num_clas...

[View in documentation](configuration_graphormer.py_docs.md)

### `ffn_embedding_dim`

Occurrences: 4

Context: ...ension of the embedding layer in encoder.         ffn_embedding_dim (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_graphormer.py_docs.md)

### `freeze_embeddings`

Occurrences: 4

Context: ...tialisation to the model before training.         freeze_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_graphormer.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         dropout (`float`, *optio...

[View in documentation](configuration_graphormer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ... from ....utils import logging   logger = logging.get_logger(__name__)   class GraphormerConfig(PreTrainedConf...

[View in documentation](configuration_graphormer.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...  self.embedding_dim = embedding_dim         self.hidden_size = embedding_dim         self.ffn_embedding_dim = ...

[View in documentation](configuration_graphormer.py_docs.md)

### `inner_state`

Occurrences: 1

Context: ...            Changes return value of the encoder's inner_state to stacked tensors.          Example:            ...

[View in documentation](configuration_graphormer.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...   ```     """      model_type = "graphormer"     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         ...

[View in documentation](configuration_graphormer.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ils import PreTrainedConfig from ....utils import logging   logger = logging.get_logger(__name__)   class G...

[View in documentation](configuration_graphormer.py_docs.md)

### `max_nodes`

Occurrences: 4

Context: ...            Type of edge relation chosen.         max_nodes (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_graphormer.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...ation = model.config             ```     """      model_type = "graphormer"     keys_to_ignore_at_inference = ...

[View in documentation](configuration_graphormer.py_docs.md)

### `multi_hop`

Occurrences: 1

Context: ...al_pos_max: int = 1024,         edge_type: str = "multi_hop",         max_nodes: int = 512,         share_inp...

[View in documentation](configuration_graphormer.py_docs.md)

### `multi_hop_max_dist`

Occurrences: 4

Context: ...  Number of edge dis in the input graphs.         multi_hop_max_dist (`int`, *optional*, defaults to 20):             ...

[View in documentation](configuration_graphormer.py_docs.md)

### `num_atoms`

Occurrences: 4

Context: ...o n for binary classification of n tasks.         num_atoms (`int`, *optional*, defaults to 512*9):          ...

[View in documentation](configuration_graphormer.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...ten named feed-forward) layer in encoder.         num_attention_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_graphormer.py_docs.md)

### `num_classes`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         num_classes (`int`, *optional*, defaults to 1):             N...

[View in documentation](configuration_graphormer.py_docs.md)

### `num_edge_dis`

Occurrences: 4

Context: ...of out degrees types in the input graphs.         num_edge_dis (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_graphormer.py_docs.md)

### `num_edges`

Occurrences: 4

Context: ...      Number of node types in the graphs.         num_edges (`int`, *optional*, defaults to 512*3):          ...

[View in documentation](configuration_graphormer.py_docs.md)

### `num_hidden_layers`

Occurrences: 3

Context: ...  share_input_output_embed: bool = False,         num_hidden_layers: int = 12,         embedding_dim: int = 768,     ...

[View in documentation](configuration_graphormer.py_docs.md)

### `num_in_degree`

Occurrences: 4

Context: ...      Number of edges types in the graph.         num_in_degree (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_graphormer.py_docs.md)

### `num_layers`

Occurrences: 1

Context: ...coder - careful, True is not implemented.         num_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_graphormer.py_docs.md)

### `num_out_degree`

Occurrences: 4

Context: ... of in degrees types in the input graphs.         num_out_degree (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_graphormer.py_docs.md)

### `num_spatial`

Occurrences: 3

Context: ...= 512,         num_out_degree: int = 512,         num_spatial: int = 512,         num_edge_dis: int = 128,     ...

[View in documentation](configuration_graphormer.py_docs.md)

### `num_trans_layers_to_freeze`

Occurrences: 4

Context: ...  Scaling factor for the node embeddings.         num_trans_layers_to_freeze (`int`, *optional*, defaults to 0):             N...

[View in documentation](configuration_graphormer.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...rue,         self_attention: bool = True,         pad_token_id=0,         bos_token_id=1,         eos_token_id=2...

[View in documentation](configuration_graphormer.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ... "graphormer"     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         self,         num_cl...

[View in documentation](configuration_graphormer.py_docs.md)

### `pre_layernorm`

Occurrences: 4

Context: ...alize features before encoding the graph.         pre_layernorm (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_graphormer.py_docs.md)

### `q_noise`

Occurrences: 5

Context: ...the layer norm before each encoder block.         q_noise (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_graphormer.py_docs.md)

### `qn_block_size`

Occurrences: 4

Context: ... fairseq's documentation on quant_noise).         qn_block_size (`int`, *optional*, defaults to 8):             S...

[View in documentation](configuration_graphormer.py_docs.md)

### `quant_noise`

Occurrences: 1

Context: ...      more detail, see fairseq's documentation on quant_noise).         qn_block_size (`int`, *optional*, defau...

[View in documentation](configuration_graphormer.py_docs.md)

### `self_attention`

Occurrences: 4

Context: ...Number of attention heads in the encoder.         self_attention (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_graphormer.py_docs.md)

### `share_input_output_embed`

Occurrences: 4

Context: ...which can be parsed for the input graphs.         share_input_output_embed (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_graphormer.py_docs.md)

### `spatial_pos_max`

Occurrences: 4

Context: ...nce of multi hop edges between two nodes.         spatial_pos_max (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_graphormer.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ample:             ```python             >>> from transformers import GraphormerForGraphClassification, Graphorm...

[View in documentation](configuration_graphormer.py_docs.md)

### `typing`

Occurrences: 1

Context: ...cense. """Graphormer model configuration"""  from typing import Optional  from ....configuration_utils imp...

[View in documentation](configuration_graphormer.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...tion, if different from the other values.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_graphormer.py_docs.md)

