# Keywords: configuration_xlnet.py

**File**: `src/transformers/models/xlnet/configuration_xlnet.py`
**Keywords extracted**: 56

---

## Keyword Index

### `FutureWarning`

Occurrences: 1

Context: ...al`"                 " instead.",                 FutureWarning,             )             use_mems_eval = kwargs...

[View in documentation](configuration_xlnet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...in and Carnegie Mellon University Authors and the HuggingFace Inc. team. # Copyright (c) 2018, NVIDIA CORPORATI...

[View in documentation](configuration_xlnet.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...d from Transformer-XL documentation         raise NotImplementedError(             f"The model {self.model_type} is one...

[View in documentation](configuration_xlnet.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port warnings  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_xlnet.py_docs.md)

### `Transformer`

Occurrences: 5

Context: ...o 24):             Number of hidden layers in the Transformer encoder.         n_head (`int`, *optional*, defau...

[View in documentation](configuration_xlnet.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...      if d_model % n_head != 0:             raise ValueError(f"'d_model % n_head' ({d_model % n_head}) should ...

[View in documentation](configuration_xlnet.py_docs.md)

### `XLNetConfig`

Occurrences: 5

Context: ...g   logger = logging.get_logger(__name__)   class XLNetConfig(PreTrainedConfig):     """     This is the config...

[View in documentation](configuration_xlnet.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...   "num_hidden_layers": "n_layer",     }      def __init__(         self,         vocab_size=32000,         ...

[View in documentation](configuration_xlnet.py_docs.md)

### `attn_type`

Occurrences: 4

Context: ...d             `"gelu_new"` are supported.         attn_type (`str`, *optional*, defaults to `"bi"`):         ...

[View in documentation](configuration_xlnet.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...t"     keys_to_ignore_at_inference = ["mems"]     attribute_map = {         "n_token": "vocab_size",  # Backward ...

[View in documentation](configuration_xlnet.py_docs.md)

### `bi_data`

Occurrences: 4

Context: ...ch to be cached and reused in the future.         bi_data (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_xlnet.py_docs.md)

### `bos_token_id`

Occurrences: 5

Context: ...     end_n_top=5,         pad_token_id=5,         bos_token_id=1,         eos_token_id=2,         **kwargs,     ...

[View in documentation](configuration_xlnet.py_docs.md)

### `clamp_len`

Occurrences: 5

Context: ...nd `False`             during finetuning.         clamp_len (`int`, *optional*, defaults to -1):             ...

[View in documentation](configuration_xlnet.py_docs.md)

### `cls_index`

Occurrences: 1

Context: ... of all tokens hidden states.                 - `"cls_index"`: Supply a Tensor of classification token positi...

[View in documentation](configuration_xlnet.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ..."XLNet configuration"""  import warnings  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_xlnet.py_docs.md)

### `d_head`

Occurrences: 5

Context: ...del % n_head}) should be equal to 0")         if "d_head" in kwargs:             if kwargs["d_head"] != d_...

[View in documentation](configuration_xlnet.py_docs.md)

### `d_inner`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         d_inner (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_xlnet.py_docs.md)

### `d_model`

Occurrences: 12

Context: ...lling [`XLNetModel`] or [`TFXLNetModel`].         d_model (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_xlnet.py_docs.md)

### `end_n_top`

Occurrences: 4

Context: ...     Used in the SQuAD evaluation script.         end_n_top (`int`, *optional*, defaults to 5):             U...

[View in documentation](configuration_xlnet.py_docs.md)

### `eos_token_id`

Occurrences: 5

Context: ...  pad_token_id=5,         bos_token_id=1,         eos_token_id=2,         **kwargs,     ):         """Constructs...

[View in documentation](configuration_xlnet.py_docs.md)

### `ff_activation`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         ff_activation (`str` or `Callable`, *optional*, defaults to `"g...

[View in documentation](configuration_xlnet.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`, `"relu"`, `"silu"` and             `"gelu_new"` are supported.         attn_type (`str`, *optio...

[View in documentation](configuration_xlnet.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class XLNetConfig(PreTrainedConfig): ...

[View in documentation](configuration_xlnet.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...utputs should have `config.num_labels` or `config.hidden_size` classes.         summary_last_dropout (`float`, ...

[View in documentation](configuration_xlnet.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ..."` for XLNet, `"uni"` for Transformer-XL.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_xlnet.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`XLNetModel`] or [`TFXLNetM...

[View in documentation](configuration_xlnet.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...l.config     ```"""      model_type = "xlnet"     keys_to_ignore_at_inference = ["mems"]     attribute_map = {         "n_token...

[View in documentation](configuration_xlnet.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_xlnet.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class X...

[View in documentation](configuration_xlnet.py_docs.md)

### `max_position_embeddings`

Occurrences: 3

Context: ...id=eos_token_id, **kwargs)      @property     def max_position_embeddings(self):         logger.info(f"The model {self.mode...

[View in documentation](configuration_xlnet.py_docs.md)

### `mem_len`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         mem_len (`int` or `None`, *optional*):             The nu...

[View in documentation](configuration_xlnet.py_docs.md)

### `model_type`

Occurrences: 3

Context: ... >>> configuration = model.config     ```"""      model_type = "xlnet"     keys_to_ignore_at_inference = ["mem...

[View in documentation](configuration_xlnet.py_docs.md)

### `n_head`

Occurrences: 12

Context: ...hidden layers in the Transformer encoder.         n_head (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_xlnet.py_docs.md)

### `n_layer`

Occurrences: 5

Context: ... the encoder layers and the pooler layer.         n_layer (`int`, *optional*, defaults to 24):             ...

[View in documentation](configuration_xlnet.py_docs.md)

### `n_token`

Occurrences: 1

Context: ...ference = ["mems"]     attribute_map = {         "n_token": "vocab_size",  # Backward compatibility        ...

[View in documentation](configuration_xlnet.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...bility         "hidden_size": "d_model",         "num_attention_heads": "n_head",         "num_hidden_layers": "n_layer...

[View in documentation](configuration_xlnet.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...        "num_attention_heads": "n_head",         "num_hidden_layers": "n_layer",     }      def __init__(         sel...

[View in documentation](configuration_xlnet.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...hether the projection outputs should have `config.num_labels` or `config.hidden_size` classes.         summary...

[View in documentation](configuration_xlnet.py_docs.md)

### `pad_token_id`

Occurrences: 5

Context: ...      start_n_top=5,         end_n_top=5,         pad_token_id=5,         bos_token_id=1,         eos_token_id=2...

[View in documentation](configuration_xlnet.py_docs.md)

### `reuse_len`

Occurrences: 4

Context: ...tml#using-the-past) for more information.         reuse_len (`int`, *optional*):             The number of to...

[View in documentation](configuration_xlnet.py_docs.md)

### `same_length`

Occurrences: 4

Context: ...g this attribute to -1 means no clamping.         same_length (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_xlnet.py_docs.md)

### `start_n_top`

Occurrences: 4

Context: ...used after the projection and activation.         start_n_top (`int`, *optional*, defaults to 5):             U...

[View in documentation](configuration_xlnet.py_docs.md)

### `summary_activation`

Occurrences: 4

Context: ...a projection after the vector extraction.         summary_activation (`str`, *optional*):             Argument used wh...

[View in documentation](configuration_xlnet.py_docs.md)

### `summary_last_dropout`

Occurrences: 4

Context: ..._labels` or `config.hidden_size` classes.         summary_last_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_xlnet.py_docs.md)

### `summary_proj_to_labels`

Occurrences: 1

Context: ...other value will result in no activation.         summary_proj_to_labels (`boo`, *optional*, defaults to `True`):         ...

[View in documentation](configuration_xlnet.py_docs.md)

### `summary_type`

Occurrences: 4

Context: ...the same attention length for each token.         summary_type (`str`, *optional*, defaults to "last"):         ...

[View in documentation](configuration_xlnet.py_docs.md)

### `summary_use_proj`

Occurrences: 4

Context: ...mplemented now, use multi-head attention.         summary_use_proj (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_xlnet.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...e             [quickstart](https://huggingface.co/transformers/quickstart.html#using-the-past) for more informat...

[View in documentation](configuration_xlnet.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_xlnet.py_docs.md)

### `use_cache`

Occurrences: 3

Context: ...    self.eos_token_id = eos_token_id          if "use_cache" in kwargs:             warnings.warn(           ...

[View in documentation](configuration_xlnet.py_docs.md)

### `use_mems_eval`

Occurrences: 6

Context: ...     Used in the SQuAD evaluation script.         use_mems_eval (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_xlnet.py_docs.md)

### `use_mems_train`

Occurrences: 7

Context: ...rent memory mechanism in evaluation mode.         use_mems_train (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_xlnet.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 32000):          ...

[View in documentation](configuration_xlnet.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...er the License. """XLNet configuration"""  import warnings  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_xlnet.py_docs.md)

