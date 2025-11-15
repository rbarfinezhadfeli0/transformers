# Keywords: modular_arcee.py

**File**: `src/transformers/models/arcee/modular_arcee.py`
**Keywords extracted**: 68

---

## Keyword Index

### `ArceeConfig`

Occurrences: 4

Context: ...P   logger = logging.get_logger(__name__)   class ArceeConfig(LlamaConfig):     r"""     This is the configurat...

[View in documentation](modular_arcee.py_docs.md)

### `ArceeForCausalLM`

Occurrences: 2

Context: ...o_docstring(checkpoint="arcee-ai/AFM-4.5B") class ArceeForCausalLM(LlamaForCausalLM):     pass   @auto_docstring(che...

[View in documentation](modular_arcee.py_docs.md)

### `ArceeForQuestionAnswering`

Occurrences: 2

Context: ...o_docstring(checkpoint="arcee-ai/AFM-4.5B") class ArceeForQuestionAnswering(LlamaForQuestionAnswering):     pass   @auto_docs...

[View in documentation](modular_arcee.py_docs.md)

### `ArceeForSequenceClassification`

Occurrences: 2

Context: ...o_docstring(checkpoint="arcee-ai/AFM-4.5B") class ArceeForSequenceClassification(LlamaForSequenceClassification):     pass   @auto...

[View in documentation](modular_arcee.py_docs.md)

### `ArceeForTokenClassification`

Occurrences: 2

Context: ...o_docstring(checkpoint="arcee-ai/AFM-4.5B") class ArceeForTokenClassification(LlamaForTokenClassification):     pass   __all__ ...

[View in documentation](modular_arcee.py_docs.md)

### `ArceeMLP`

Occurrences: 1

Context: ...       )          del self.pretraining_tp   class ArceeMLP(NemotronMLP):     pass   @auto_docstring(checkpoi...

[View in documentation](modular_arcee.py_docs.md)

### `ArceeModel`

Occurrences: 5

Context: ...iguration class to store the configuration of a [`ArceeModel`]. It is used to instantiate an Arcee     model a...

[View in documentation](modular_arcee.py_docs.md)

### `ArceePreTrainedModel`

Occurrences: 1

Context: ...sification",     "ArceeModel",  # noqa: F822     "ArceePreTrainedModel",  # noqa: F822 ] ...

[View in documentation](modular_arcee.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 Arcee AI and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modular_arcee.py_docs.md)

### `LlamaConfig`

Occurrences: 2

Context: ...arameters from ..llama.configuration_llama import LlamaConfig from ..llama.modeling_llama import (     LlamaFor...

[View in documentation](modular_arcee.py_docs.md)

### `LlamaForQuestionAnswering`

Occurrences: 2

Context: ...modeling_llama import (     LlamaForCausalLM,     LlamaForQuestionAnswering,     LlamaForSequenceClassification,     LlamaFor...

[View in documentation](modular_arcee.py_docs.md)

### `LlamaForSequenceClassification`

Occurrences: 2

Context: ...maForCausalLM,     LlamaForQuestionAnswering,     LlamaForSequenceClassification,     LlamaForTokenClassification, ) from ..nemotr...

[View in documentation](modular_arcee.py_docs.md)

### `LlamaForTokenClassification`

Occurrences: 2

Context: ...nswering,     LlamaForSequenceClassification,     LlamaForTokenClassification, ) from ..nemotron.modeling_nemotron import Nemot...

[View in documentation](modular_arcee.py_docs.md)

### `NemotronMLP`

Occurrences: 2

Context: ...ation, ) from ..nemotron.modeling_nemotron import NemotronMLP   logger = logging.get_logger(__name__)   class A...

[View in documentation](modular_arcee.py_docs.md)

### `Optional`

Occurrences: 21

Context: ...e. """PyTorch Arcee model."""  from typing import Optional  from transformers.utils import auto_docstring, l...

[View in documentation](modular_arcee.py_docs.md)

### `PreTrainedConfig`

Occurrences: 2

Context: ... below.      Configuration objects inherit from [`PreTrainedConfig`] and can be used to control the model outputs. R...

[View in documentation](modular_arcee.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Arcee model."""  from typing import Optional  fro...

[View in documentation](modular_arcee.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...ring, logging  from ...modeling_rope_utils import RopeParameters from ..llama.configuration_llama import LlamaConf...

[View in documentation](modular_arcee.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ayers.*.mlp.down_proj": "rowwise",     }      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](modular_arcee.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         attention_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_arcee.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_arcee.py_docs.md)

### `auto_docstring`

Occurrences: 5

Context: ...g import Optional  from transformers.utils import auto_docstring, logging  from ...modeling_rope_utils import Rope...

[View in documentation](modular_arcee.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ...l.config     ```"""      model_type = "arcee"     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise...

[View in documentation](modular_arcee.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...optional*):             Padding token id.         bos_token_id (`int`, *optional*, defaults to 128000):         ...

[View in documentation](modular_arcee.py_docs.md)

### `configuration_llama`

Occurrences: 1

Context: ...ing_rope_utils import RopeParameters from ..llama.configuration_llama import LlamaConfig from ..llama.modeling_llama im...

[View in documentation](modular_arcee.py_docs.md)

### `down_proj`

Occurrences: 2

Context: ...`):             Whether to use a bias in up_proj, down_proj and gate_proj layers in the MLP layers.         h...

[View in documentation](modular_arcee.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...            Beginning of stream token id.         eos_token_id (`int`, *optional*, defaults to 128001):         ...

[View in documentation](modular_arcee.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...  Whether to use a bias in up_proj, down_proj and gate_proj layers in the MLP layers.         head_dim (`int`...

[View in documentation](modular_arcee.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ng_nemotron import NemotronMLP   logger = logging.get_logger(__name__)   class ArceeConfig(LlamaConfig):     r...

[View in documentation](modular_arcee.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...j and gate_proj layers in the MLP layers.         head_dim (`int`, *optional*):             The attention he...

[View in documentation](modular_arcee.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...ult to             `num_attention_heads`.         hidden_act (`str` or `function`, *optional*, defaults to `"r...

[View in documentation](modular_arcee.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...s_ids` passed when calling [`ArceeModel`]         hidden_size (`int`, *optional*, defaults to 2560):           ...

[View in documentation](modular_arcee.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...FM-4.5B-Base supports up to 16384 tokens.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](modular_arcee.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`ArceeModel`]         hidde...

[View in documentation](modular_arcee.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 18432):          ...

[View in documentation](modular_arcee.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*): ...

[View in documentation](modular_arcee.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...n.q_proj": "colwise",         "layers.*.self_attn.k_proj": "colwise",         "layers.*.self_attn.v_proj":...

[View in documentation](modular_arcee.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...`, *optional*):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](modular_arcee.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 4096):           ...

[View in documentation](modular_arcee.py_docs.md)

### `mlp_bias`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         mlp_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_arcee.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "arcee"     base_model_tp_plan = {         "lay...

[View in documentation](modular_arcee.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ...nfiguration_llama import LlamaConfig from ..llama.modeling_llama import (     LlamaForCausalLM,     LlamaForQuesti...

[View in documentation](modular_arcee.py_docs.md)

### `modeling_nemotron`

Occurrences: 1

Context: ...   LlamaForTokenClassification, ) from ..nemotron.modeling_nemotron import NemotronMLP   logger = logging.get_logger(...

[View in documentation](modular_arcee.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...ers.utils import auto_docstring, logging  from ...modeling_rope_utils import RopeParameters from ..llama.configuration_...

[View in documentation](modular_arcee.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...hidden layers in the Transformer decoder.         num_attention_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](modular_arcee.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](modular_arcee.py_docs.md)

### `num_key_value_heads`

Occurrences: 6

Context: ...tention layer in the Transformer decoder.         num_key_value_heads (`int`, *optional*):             This is the numb...

[View in documentation](modular_arcee.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...n.v_proj": "colwise",         "layers.*.self_attn.o_proj": "rowwise",         "layers.*.mlp.up_proj": "col...

[View in documentation](modular_arcee.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*):             Padding token id...

[View in documentation](modular_arcee.py_docs.md)

### `pretraining_tp`

Occurrences: 1

Context: ...            **kwargs,         )          del self.pretraining_tp   class ArceeMLP(NemotronMLP):     pass   @auto_d...

[View in documentation](modular_arcee.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k_proj":...

[View in documentation](modular_arcee.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](modular_arcee.py_docs.md)

### `rope_parameters`

Occurrences: 4

Context: ...         Whether to tie weight embeddings         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](modular_arcee.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](modular_arcee.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...cee"     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k...

[View in documentation](modular_arcee.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...001):             End of stream token id.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_arcee.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...rcee model."""  from typing import Optional  from transformers.utils import auto_docstring, logging  from ...mod...

[View in documentation](modular_arcee.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...rcee model."""  from typing import Optional  from transformers.utils import auto_docstring, logging  from ...modeling_...

[View in documentation](modular_arcee.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](modular_arcee.py_docs.md)

### `typing`

Occurrences: 1

Context: ...der the License. """PyTorch Arcee model."""  from typing import Optional  from transformers.utils import a...

[View in documentation](modular_arcee.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ...to `False`):             Whether to use a bias in up_proj, down_proj and gate_proj layers in the MLP layers...

[View in documentation](modular_arcee.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_arcee.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...n.k_proj": "colwise",         "layers.*.self_attn.v_proj": "colwise",         "layers.*.self_attn.o_proj":...

[View in documentation](modular_arcee.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 32000):          ...

[View in documentation](modular_arcee.py_docs.md)

