# Keywords: configuration_gpt_neo.py

**File**: `src/transformers/models/gpt_neo/configuration_gpt_neo.py`
**Keywords extracted**: 53

---

## Keyword Index

### `GPTNeoConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class GPTNeoConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...ion_layers) != self.num_layers:             raise ValueError(                 "Configuration for convolutional...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ads", "num_hidden_layers": "num_layers"}      def __init__(         self,         vocab_size=50257,         ...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `activation_function`

Occurrences: 4

Context: ...f the sliding window for local attention.         activation_function (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `attention_layers`

Occurrences: 6

Context: ...lf.attention_types = attention_types         self.attention_layers = self.expand_attention_types_params(attention_ty...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `attention_type`

Occurrences: 2

Context: ...ch layer in a `List` of the following format `[[["attention_type"],             num_layerss]]` e.g. for a 24 layer...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `attention_types`

Occurrences: 9

Context: ...hidden layers in the Transformer encoder.         attention_types (`List`, *optional*, defaults to `[[['global', 'l...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     attribute_map = {"num_attention_heads": "num_heads", "num_hidde...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `bos_token_id`

Occurrences: 6

Context: ...    relevant if `config.is_decoder=True`.         bos_token_id (`int`, *optional*, defaults to 50256):          ...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `classifier_dropout`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         classifier_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...cense. """GPT Neo model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `custom_get_block_length_and_num_blocks`

Occurrences: 1

Context: ...sion + 1))      return sliced.permute(perm)   def custom_get_block_length_and_num_blocks(seq_length, window_size):     """     Custom impl...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `custom_unfold`

Occurrences: 1

Context: ...s.extend(item[0])         return attentions   def custom_unfold(input, dimension, size, step):     """Custom torc...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `divisor_indices`

Occurrences: 2

Context: ...ers = torch.remainder(seq_length, candidates)     divisor_indices = remainders == 0     divisors = candidates[divis...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `embed_dropout`

Occurrences: 4

Context: ...al dropout used in the attention pattern.         embed_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `eos_token_id`

Occurrences: 6

Context: ...ning of sentence token in the vocabulary.         eos_token_id (`int`, *optional*, defaults to 50256):          ...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `expand_attention_types_params`

Occurrences: 2

Context: ...ention_types         self.attention_layers = self.expand_attention_types_params(attention_types)          if len(self.attention_l...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `gelu_new`

Occurrences: 3

Context: ...n (`str` or `function`, *optional*, defaults to `"gelu_new"`):             The non-linear activation functio...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class GPTNeoConfig(PreTrainedConfig):...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `gpt_neo`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "gpt_neo"     keys_to_ignore_at_inference = ["past_key_val...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         hidden_size (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...n used by the layer normalization layers.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `inputs_ids`

Occurrences: 2

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`GPTNeoModel`]. Vocabulary ...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 8192):           ...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         bos_token_id (`int`, *optional*, d...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...config     ```"""      model_type = "gpt_neo"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {"num_a...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `largest_divisor`

Occurrences: 3

Context: ... 0     divisors = candidates[divisor_indices]     largest_divisor = torch.max(divisors)     return largest_divisor,...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 4

Context: ...      dropout ratio for the hidden layer.         layer_norm_epsilon (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class G...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `low_indices`

Occurrences: 2

Context: ... = len(shape)     sizedim = shape[dimension]      low_indices = torch.arange(0, sizedim, step)     min_length =...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...to the forward method of [`GPTNeoModel`].         max_position_embeddings (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `min_length`

Occurrences: 2

Context: ... low_indices = torch.arange(0, sizedim, step)     min_length = torch.div(sizedim - size, step, rounding_mode="...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "gpt_neo"     keys_to_ignore_at_inference = ["p...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...rence = ["past_key_values"]     attribute_map = {"num_attention_heads": "num_heads", "num_hidden_layers": "num_layers"}...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `num_heads`

Occurrences: 5

Context: ...ttention_type` from `["global", "local"]`         num_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...ibute_map = {"num_attention_heads": "num_heads", "num_hidden_layers": "num_layers"}      def __init__(         self, ...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `num_layers`

Occurrences: 9

Context: ... the encoder layers and the pooler layer.         num_layers (`int`, *optional*, defaults to 24):             ...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `num_layerss`

Occurrences: 1

Context: ...llowing format `[[["attention_type"],             num_layerss]]` e.g. for a 24 layer model `[[["global"], 24]]`...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...e = "gpt_neo"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {"num_attention_heads": "nu...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `resid_dropout`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         resid_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `rounding_mode`

Occurrences: 2

Context: ...     min_length = torch.div(sizedim - size, step, rounding_mode="floor") + 1     indices = torch.arange(size) + l...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `seq_length`

Occurrences: 3

Context: ...erm)   def custom_get_block_length_and_num_blocks(seq_length, window_size):     """     Custom implementation ...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `torch`

Occurrences: 10

Context: ...fold(input, dimension, size, step):     """Custom torch.Tensor.unfold implementation to enable the export...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...bulary.      Example:      ```python     >>> from transformers import GPTNeoConfig, GPTNeoModel      >>> # Initi...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         use...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 50257):          ...

[View in documentation](configuration_gpt_neo.py_docs.md)

### `window_size`

Occurrences: 6

Context: ...orward) layer in the Transformer encoder.         window_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_gpt_neo.py_docs.md)

