# Keywords: configuration_xlstm.py

**File**: `src/transformers/models/xlstm/configuration_xlstm.py`
**Keywords extracted**: 64

---

## Keyword Index

### `BackendModeType`

Occurrences: 4

Context: ...    from xlstm.xlstm_large.model import (         BackendModeType,         ChunkwiseKernelType,         DtypeType, ...

[View in documentation](configuration_xlstm.py_docs.md)

### `ChunkwiseKernelType`

Occurrences: 4

Context: ...e.model import (         BackendModeType,         ChunkwiseKernelType,         DtypeType,         SequenceKernelType,  ...

[View in documentation](configuration_xlstm.py_docs.md)

### `DtypeType`

Occurrences: 6

Context: ...endModeType,         ChunkwiseKernelType,         DtypeType,         SequenceKernelType,         StepKernelTy...

[View in documentation](configuration_xlstm.py_docs.md)

### `Literal`

Occurrences: 8

Context: ...xternal_xlstm = True else:     from typing import Literal      BackendModeType = Literal["train", "train_wi...

[View in documentation](configuration_xlstm.py_docs.md)

### `Optional`

Occurrences: 4

Context: ...   """xLSTM configuration."""  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_xlstm.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...utils import is_xlstm_available, logging ...

[View in documentation](configuration_xlstm.py_docs.md)

### `SequenceKernelType`

Occurrences: 4

Context: ...  ChunkwiseKernelType,         DtypeType,         SequenceKernelType,         StepKernelType,         WeightModeType, ...

[View in documentation](configuration_xlstm.py_docs.md)

### `StepKernelType`

Occurrences: 4

Context: ...   DtypeType,         SequenceKernelType,         StepKernelType,         WeightModeType,         round_up_to_next...

[View in documentation](configuration_xlstm.py_docs.md)

### `WeightModeType`

Occurrences: 3

Context: ...quenceKernelType,         StepKernelType,         WeightModeType,         round_up_to_next_multiple_of,         xL...

[View in documentation](configuration_xlstm.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...fig     ```"""      model_type = "xlstm"      def __init__(         self,         vocab_size: int = 50304,  ...

[View in documentation](configuration_xlstm.py_docs.md)

### `add_out_norm`

Occurrences: 6

Context: ...e word embeddings to the lm head weights.         add_out_norm (bool, optional, *optional*, defaults to `True`):...

[View in documentation](configuration_xlstm.py_docs.md)

### `autocast_kernel_dtype`

Occurrences: 6

Context: ...nternally. Needed as True for generation.         autocast_kernel_dtype (DtypeType, optional, *optional*, defaults to `"b...

[View in documentation](configuration_xlstm.py_docs.md)

### `bos_token_id`

Occurrences: 6

Context: ...      Pad token id needed for generation.         bos_token_id (int, optional, *optional*, defaults to 0):      ...

[View in documentation](configuration_xlstm.py_docs.md)

### `chunk_size`

Occurrences: 6

Context: ...ode (inference is needed for generation).         chunk_size (int, optional, *optional*, defaults to 64):     ...

[View in documentation](configuration_xlstm.py_docs.md)

### `chunkwise_kernel`

Occurrences: 6

Context: ...    Scale factor for the value dimension.         chunkwise_kernel (ChunkwiseKernelType, optional, *optional*, defau...

[View in documentation](configuration_xlstm.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...uration."""  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...utils import is_x...

[View in documentation](configuration_xlstm.py_docs.md)

### `embedding_dim`

Occurrences: 7

Context: ...ality of the embeddings or hidden states.         embedding_dim (int, optional, *optional*, defaults to 4096):   ...

[View in documentation](configuration_xlstm.py_docs.md)

### `eos_token_id`

Occurrences: 6

Context: ...      BOS token id needed for generation.         eos_token_id (int, optional, *optional*, defaults to 2):      ...

[View in documentation](configuration_xlstm.py_docs.md)

### `external_xlstm`

Occurrences: 3

Context: ...multiple_of,         xLSTMLargeConfig,     )      external_xlstm = True else:     from typing import Literal      ...

[View in documentation](configuration_xlstm.py_docs.md)

### `ffn_proj_factor`

Occurrences: 6

Context: ...    Kernel dtype for states in inference.         ffn_proj_factor (float, optional, *optional*, defaults to 2.667):...

[View in documentation](configuration_xlstm.py_docs.md)

### `ffn_round_up_to_multiple_of`

Occurrences: 6

Context: ...up projection gated Feed Forward network.         ffn_round_up_to_multiple_of (int, optional, *optional*, defaults to 64):     ...

[View in documentation](configuration_xlstm.py_docs.md)

### `gate_soft_cap`

Occurrences: 6

Context: ...up projection gated Feed Forward network.         gate_soft_cap (float, optional, *optional*, defaults to 15.0): ...

[View in documentation](configuration_xlstm.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...f)      external_xlstm = False   logger = logging.get_logger(__name__)   class xLSTMConfig(PreTrainedConfig): ...

[View in documentation](configuration_xlstm.py_docs.md)

### `hidde_size`

Occurrences: 1

Context: ...sionality of the embeddings or hidden states, use hidde_size if None.         num_hidden_layers (int, optional...

[View in documentation](configuration_xlstm.py_docs.md)

### `hidden_size`

Occurrences: 9

Context: ...Defaults to the GPT2-NeoX tokenizer size.         hidden_size (int, optional, *optional*, defaults to 4096):   ...

[View in documentation](configuration_xlstm.py_docs.md)

### `inference_state_dtype`

Occurrences: 6

Context: ...    Epsilon for the mLSTM cell post norm.         inference_state_dtype (DtypeType, optional, *optional*, defaults to `"f...

[View in documentation](configuration_xlstm.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`xLSTMModel`]. Defaults to ...

[View in documentation](configuration_xlstm.py_docs.md)

### `is_xlstm_available`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import is_xlstm_available, logging   if is_xlstm_available():     from xlst...

[View in documentation](configuration_xlstm.py_docs.md)

### `max_inference_chunksize`

Occurrences: 4

Context: ...      EOS token id needed for generation.         max_inference_chunksize (int, optional, *optional*, defaults to 16384):  ...

[View in documentation](configuration_xlstm.py_docs.md)

### `mlstm_layer`

Occurrences: 3

Context: ...= True,         norm_eps: float = 1e-6,         # mlstm_layer         qk_dim_factor: float = 0.5,         v_dim...

[View in documentation](configuration_xlstm.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "xlstm"      def __init__(         self,       ...

[View in documentation](configuration_xlstm.py_docs.md)

### `multiple_of`

Occurrences: 7

Context: ...d"]      def round_up_to_next_multiple_of(x: int, multiple_of: int) -> int:         """Rounds up x to the next ...

[View in documentation](configuration_xlstm.py_docs.md)

### `native_autograd`

Occurrences: 4

Context: ...hunkwiseKernelType = Literal[         "chunkwise--native_autograd",         "parallel--native_autograd",     ]     ...

[View in documentation](configuration_xlstm.py_docs.md)

### `native_sequence__native`

Occurrences: 3

Context: ...16", "float16"]     SequenceKernelType = Literal["native_sequence__native"]     StepKernelType = Literal["native"]     Weig...

[View in documentation](configuration_xlstm.py_docs.md)

### `norm_eps`

Occurrences: 6

Context: ... norm after the blocks before the LMHead.         norm_eps (float, optional, *optional*, defaults to 1e-06):...

[View in documentation](configuration_xlstm.py_docs.md)

### `num_blocks`

Occurrences: 7

Context: ...     Number of blocks of the xLSTM model.         num_blocks (int, optional, *optional*, defaults to 32):     ...

[View in documentation](configuration_xlstm.py_docs.md)

### `num_heads`

Occurrences: 8

Context: ...STM model, use num_hidden_layers if None.         num_heads (int, optional, *optional*, defaults to 8):      ...

[View in documentation](configuration_xlstm.py_docs.md)

### `num_hidden_layers`

Occurrences: 8

Context: ...or hidden states, use hidde_size if None.         num_hidden_layers (int, optional, *optional*, defaults to 32):     ...

[View in documentation](configuration_xlstm.py_docs.md)

### `output_logit_soft_cap`

Occurrences: 6

Context: ...o 15.0):             Gate soft cap scale.         output_logit_soft_cap (float, optional, *optional*, defaults to 30.0): ...

[View in documentation](configuration_xlstm.py_docs.md)

### `pad_token_id`

Occurrences: 6

Context: ...   Whether to use the cache (xLSTMCache).         pad_token_id (int, optional, *optional*, defaults to 1):      ...

[View in documentation](configuration_xlstm.py_docs.md)

### `qk_dim`

Occurrences: 2

Context: ...       **kwargs,         )      @property     def qk_dim(self):         return round_up_to_next_multiple_o...

[View in documentation](configuration_xlstm.py_docs.md)

### `qk_dim_factor`

Occurrences: 7

Context: ...     Norm eps for RMSNorm and Layer Norm.         qk_dim_factor (float, optional, *optional*, defaults to 0.5):  ...

[View in documentation](configuration_xlstm.py_docs.md)

### `qk_head_dim`

Occurrences: 1

Context: ... multiple_of=64,         )      @property     def qk_head_dim(self):         return self.qk_dim // self.num_hea...

[View in documentation](configuration_xlstm.py_docs.md)

### `return_last_states`

Occurrences: 6

Context: ... to 64):             Internal chunk size.         return_last_states (bool, optional, *optional*, defaults to `True`):...

[View in documentation](configuration_xlstm.py_docs.md)

### `round_up_to_next_multiple_of`

Occurrences: 4

Context: ...  StepKernelType,         WeightModeType,         round_up_to_next_multiple_of,         xLSTMLargeConfig,     )      external_xl...

[View in documentation](configuration_xlstm.py_docs.md)

### `sequence_kernel`

Occurrences: 6

Context: ...ernel type for chunkwise processing mode.         sequence_kernel (SequenceKernelType, optional, *optional*, defaul...

[View in documentation](configuration_xlstm.py_docs.md)

### `step_kernel`

Occurrences: 6

Context: ...Kernel type for sequence processing mode.         step_kernel (StepKernelType, optional, *optional*, defaults t...

[View in documentation](configuration_xlstm.py_docs.md)

### `tie_word_embeddings`

Occurrences: 6

Context: ...eduction op to be done in fp32 precision.         tie_word_embeddings (bool, optional, *optional*, defaults to `False`)...

[View in documentation](configuration_xlstm.py_docs.md)

### `to_xlstm_block_config`

Occurrences: 1

Context: ...     return self.v_dim // self.num_heads      def to_xlstm_block_config(self):         if external_xlstm:             ret...

[View in documentation](configuration_xlstm.py_docs.md)

### `train_with_padding`

Occurrences: 1

Context: ... Literal      BackendModeType = Literal["train", "train_with_padding", "inference"]     ChunkwiseKernelType = Literal[...

[View in documentation](configuration_xlstm.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...memory.      Example:      ```python     >>> from transformers import xLSTMConfig, xLSTMModel      >>> # Initial...

[View in documentation](configuration_xlstm.py_docs.md)

### `typing`

Occurrences: 2

Context: ...r the License.   """xLSTM configuration."""  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_xlstm.py_docs.md)

### `use_bias`

Occurrences: 6

Context: ...Number of heads for the xLSTM Layer/Cell.         use_bias (bool, optional, *optional*, defaults to `False`)...

[View in documentation](configuration_xlstm.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...r layers are separated or fused (single).         use_cache (bool, optional, *optional*, defaults to `True`):...

[View in documentation](configuration_xlstm.py_docs.md)

### `v_dim`

Occurrences: 2

Context: ... multiple_of=64,         )      @property     def v_dim(self):         return round_up_to_next_multiple_o...

[View in documentation](configuration_xlstm.py_docs.md)

### `v_dim_factor`

Occurrences: 7

Context: ...e factor for the query and key dimension.         v_dim_factor (float, optional, *optional*, defaults to 1.0):  ...

[View in documentation](configuration_xlstm.py_docs.md)

### `v_head_dim`

Occurrences: 1

Context: ...f.qk_dim // self.num_heads      @property     def v_head_dim(self):         return self.v_dim // self.num_head...

[View in documentation](configuration_xlstm.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...onfig`] for more information.       Args:         vocab_size (int, optional, *optional*, defaults to 50304):  ...

[View in documentation](configuration_xlstm.py_docs.md)

### `weight_mode`

Occurrences: 6

Context: ...             Output logit soft cap scale.         weight_mode (`Literal`, *optional*, defaults to `"single"`): ...

[View in documentation](configuration_xlstm.py_docs.md)

### `xLSTMConfig`

Occurrences: 4

Context: ...e   logger = logging.get_logger(__name__)   class xLSTMConfig(PreTrainedConfig):     """     This is the config...

[View in documentation](configuration_xlstm.py_docs.md)

### `xlstm.xlstm_large.model`

Occurrences: 1

Context: ...able, logging   if is_xlstm_available():     from xlstm.xlstm_large.model import (         BackendModeType,         Chunkwi...

[View in documentation](configuration_xlstm.py_docs.md)

### `xlstm_large`

Occurrences: 1

Context: ...logging   if is_xlstm_available():     from xlstm.xlstm_large.model import (         BackendModeType,         C...

[View in documentation](configuration_xlstm.py_docs.md)

