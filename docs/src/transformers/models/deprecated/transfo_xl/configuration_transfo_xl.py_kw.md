# Keywords: configuration_transfo_xl.py

**File**: `src/transformers/models/deprecated/transfo_xl/configuration_transfo_xl.py`
**Keywords extracted**: 44

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...in and Carnegie Mellon University Authors and the HuggingFace Inc. team. # Copyright (c) 2018, NVIDIA CORPORATI...

[View in documentation](configuration_transfo_xl.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ... to `False`):             Whether or not to apply LayerNorm to the input instead of the output in the blocks....

[View in documentation](configuration_transfo_xl.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...d from Transformer-XL documentation         raise NotImplementedError(             f"The model {self.model_type} is one...

[View in documentation](configuration_transfo_xl.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...iguration"""  from ....configuration_utils import PreTrainedConfig from ....utils import logging   logger = logging....

[View in documentation](configuration_transfo_xl.py_docs.md)

### `TransfoXLConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class TransfoXLConfig(PreTrainedConfig):     """     This is the config...

[View in documentation](configuration_transfo_xl.py_docs.md)

### `Transformer`

Occurrences: 8

Context: ...rmissions and # limitations under the License. """Transformer XL configuration"""  from ....configuration_utils...

[View in documentation](configuration_transfo_xl.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...   "num_hidden_layers": "n_layer",     }      def __init__(         self,         vocab_size=267735,        ...

[View in documentation](configuration_transfo_xl.py_docs.md)

### `attn_type`

Occurrences: 4

Context: ... all but first projs, False not to share.         attn_type (`int`, *optional*, defaults to 0):             A...

[View in documentation](configuration_transfo_xl.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...l"     keys_to_ignore_at_inference = ["mems"]     attribute_map = {         "n_token": "vocab_size",         "hid...

[View in documentation](configuration_transfo_xl.py_docs.md)

### `clamp_len`

Occurrences: 5

Context: ...   Length of the retained previous heads.         clamp_len (`int`, *optional*, defaults to 1000):           ...

[View in documentation](configuration_transfo_xl.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...nse. """Transformer XL configuration"""  from ....configuration_utils import PreTrainedConfig from ....utils import log...

[View in documentation](configuration_transfo_xl.py_docs.md)

### `d_embed`

Occurrences: 4

Context: ...ensionality of the model's hidden states.         d_embed (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_transfo_xl.py_docs.md)

### `d_head`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         d_head (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_transfo_xl.py_docs.md)

### `d_inner`

Occurrences: 4

Context: ...     Dimensionality of the model's heads.         d_inner (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_transfo_xl.py_docs.md)

### `d_model`

Occurrences: 5

Context: ...        Cutoffs for the adaptive softmax.         d_model (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_transfo_xl.py_docs.md)

### `div_val`

Occurrences: 4

Context: ... 4096):             Inner dimension in FF         div_val (`int`, *optional*, defaults to 4):             D...

[View in documentation](configuration_transfo_xl.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ... to use in the layer normalization layers         eos_token_id (`int`, *optional*, defaults to 0):             E...

[View in documentation](configuration_transfo_xl.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ... from ....utils import logging   logger = logging.get_logger(__name__)   class TransfoXLConfig(PreTrainedConfi...

[View in documentation](configuration_transfo_xl.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...map = {         "n_token": "vocab_size",         "hidden_size": "d_model",         "num_attention_heads": "n_he...

[View in documentation](configuration_transfo_xl.py_docs.md)

### `init_range`

Occurrences: 6

Context: ...            Parameter initializer to use.         init_range (`float`, *optional*, defaults to 0.01):         ...

[View in documentation](configuration_transfo_xl.py_docs.md)

### `init_std`

Occurrences: 6

Context: ...0.01):             Parameters initialized by N(0, init_std)         init_std (`float`, *optional*, defaults ...

[View in documentation](configuration_transfo_xl.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`TransfoXLModel`] or [`TFTr...

[View in documentation](configuration_transfo_xl.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...fig     ```"""      model_type = "transfo-xl"     keys_to_ignore_at_inference = ["mems"]     attribute_map = {         "n_token...

[View in documentation](configuration_transfo_xl.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 4

Context: ... Parameters initialized by N(0, init_std)         layer_norm_epsilon (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_transfo_xl.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ils import PreTrainedConfig from ....utils import logging   logger = logging.get_logger(__name__)   class T...

[View in documentation](configuration_transfo_xl.py_docs.md)

### `max_position_embeddings`

Occurrences: 3

Context: ...id=eos_token_id, **kwargs)      @property     def max_position_embeddings(self):         # Message copied from Transformer-...

[View in documentation](configuration_transfo_xl.py_docs.md)

### `mem_len`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         mem_len (`int`, *optional*, defaults to 1600):           ...

[View in documentation](configuration_transfo_xl.py_docs.md)

### `model_type`

Occurrences: 3

Context: ... >>> configuration = model.config     ```"""      model_type = "transfo-xl"     keys_to_ignore_at_inference = ...

[View in documentation](configuration_transfo_xl.py_docs.md)

### `n_head`

Occurrences: 5

Context: ...         Dimensionality of the embeddings         n_head (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_transfo_xl.py_docs.md)

### `n_layer`

Occurrences: 5

Context: ...nput instead of the output in the blocks.         n_layer (`int`, *optional*, defaults to 18):             ...

[View in documentation](configuration_transfo_xl.py_docs.md)

### `n_token`

Occurrences: 1

Context: ...ference = ["mems"]     attribute_map = {         "n_token": "vocab_size",         "hidden_size": "d_model",...

[View in documentation](configuration_transfo_xl.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...size",         "hidden_size": "d_model",         "num_attention_heads": "n_head",         "num_hidden_layers": "n_layer...

[View in documentation](configuration_transfo_xl.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...        "num_attention_heads": "n_head",         "num_hidden_layers": "n_layer",     }      def __init__(         sel...

[View in documentation](configuration_transfo_xl.py_docs.md)

### `pre_lnorm`

Occurrences: 4

Context: ...dent value for adaptive input and softmax         pre_lnorm (`boolean`, *optional*, defaults to `False`):    ...

[View in documentation](configuration_transfo_xl.py_docs.md)

### `proj_init_std`

Occurrences: 4

Context: ...nitialized by U(-init_range, init_range).         proj_init_std (`float`, *optional*, defaults to 0.01):         ...

[View in documentation](configuration_transfo_xl.py_docs.md)

### `proj_share_all_but_first`

Occurrences: 3

Context: ...o use the same attn length for all tokens         proj_share_all_but_first (`boolean`, *optional*, defaults to `True`):     ...

[View in documentation](configuration_transfo_xl.py_docs.md)

### `same_length`

Occurrences: 4

Context: ... the same pos embeddings after clamp_len.         same_length (`boolean`, *optional*, defaults to `True`):     ...

[View in documentation](configuration_transfo_xl.py_docs.md)

### `sample_softmax`

Occurrences: 4

Context: ...2 for Vaswani et al, 3 for Al Rfou et al.         sample_softmax (`int`, *optional*, defaults to -1):             ...

[View in documentation](configuration_transfo_xl.py_docs.md)

### `tie_projs`

Occurrences: 2

Context: ...    if proj_share_all_but_first:             self.tie_projs = [False] + [True] * len(self.cutoffs)         el...

[View in documentation](configuration_transfo_xl.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...en id.      Examples:      ```python     >>> from transformers import TransfoXLConfig, TransfoXLModel      >>> #...

[View in documentation](configuration_transfo_xl.py_docs.md)

### `untie_r`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         untie_r (`boolean`, *optional*, defaults to `True`):     ...

[View in documentation](configuration_transfo_xl.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 267735):         ...

[View in documentation](configuration_transfo_xl.py_docs.md)

