# Keywords: configuration_esm.py

**File**: `src/transformers/models/esm/configuration_esm.py`
**Keywords extracted**: 82

---

## Keyword Index

### `EsmConfig`

Occurrences: 4

Context: ...elf.trunk.to_dict()         return output   class EsmConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_esm.py_docs.md)

### `EsmFoldConfig`

Occurrences: 5

Context: ...o_dict()         return output   @dataclass class EsmFoldConfig:     esm_type: Optional[str] = None     fp16_esm:...

[View in documentation](configuration_esm.py_docs.md)

### `EsmModel`

Occurrences: 2

Context: ...:      ```python     >>> from transformers import EsmModel, EsmConfig      >>> # Initializing a ESM facebook...

[View in documentation](configuration_esm.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2022 Meta and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_esm.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...asses import asdict, dataclass from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_esm.py_docs.md)

### `PreTrainedConfig`

Occurrences: 6

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_esm.py_docs.md)

### `PretrainedConfig`

Occurrences: 2

Context: ...e to a Python dictionary. Override the default [`~PretrainedConfig.to_dict`].          Returns:             `dict[st...

[View in documentation](configuration_esm.py_docs.md)

### `StructureModuleConfig`

Occurrences: 4

Context: ...= logging.get_logger(__name__)   @dataclass class StructureModuleConfig:     """     Args:         sequence_dim:         ...

[View in documentation](configuration_esm.py_docs.md)

### `TrunkConfig`

Occurrences: 4

Context: ...):         return asdict(self)   @dataclass class TrunkConfig:     num_blocks: int = 48     sequence_state_dim:...

[View in documentation](configuration_esm.py_docs.md)

### `ValueError`

Occurrences: 8

Context: ...     if self.max_recycles <= 0:             raise ValueError(f"`max_recycles` should be positive, got {self.ma...

[View in documentation](configuration_esm.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...figs = {"esmfold_config": EsmFoldConfig}      def __init__(         self,         vocab_size=None,         m...

[View in documentation](configuration_esm.py_docs.md)

### `__post_init__`

Occurrences: 2

Context: ...e_module: "StructureModuleConfig" = None      def __post_init__(self):         if self.structure_module is None: ...

[View in documentation](configuration_esm.py_docs.md)

### `asdict`

Occurrences: 4

Context: ...M model configuration"""  from dataclasses import asdict, dataclass from typing import Optional  from ...c...

[View in documentation](configuration_esm.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_esm.py_docs.md)

### `bypass_lm`

Occurrences: 1

Context: ...dropout: float = 0      embed_aa: bool = True     bypass_lm: bool = False      lddt_head_hid_dim: int = 128  ...

[View in documentation](configuration_esm.py_docs.md)

### `chunk_size`

Occurrences: 1

Context: ...point: bool = False     max_recycles: int = 4     chunk_size: Optional[int] = 128     structure_module: "Struc...

[View in documentation](configuration_esm.py_docs.md)

### `class`

Occurrences: 5

Context: ...ogger = logging.get_logger(__name__)   @dataclass class StructureModuleConfig:     """     Args:         ...

[View in documentation](configuration_esm.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...t, dataclass from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_esm.py_docs.md)

### `cpu_grad_checkpoint`

Occurrences: 1

Context: ... dropout: float = 0     layer_drop: float = 0     cpu_grad_checkpoint: bool = False     max_recycles: int = 4     chunk...

[View in documentation](configuration_esm.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ... the License. """ESM model configuration"""  from dataclasses import asdict, dataclass from typing import Optio...

[View in documentation](configuration_esm.py_docs.md)

### `dropout_rate`

Occurrences: 2

Context: ...er of value points to generate during IPA         dropout_rate:             Dropout rate used throughout the lay...

[View in documentation](configuration_esm.py_docs.md)

### `emb_layer_norm_before`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         emb_layer_norm_before (`bool`, *optional*):             Whether to appl...

[View in documentation](configuration_esm.py_docs.md)

### `embed_aa`

Occurrences: 1

Context: ...ool = False     esm_input_dropout: float = 0      embed_aa: bool = True     bypass_lm: bool = False      ldd...

[View in documentation](configuration_esm.py_docs.md)

### `esm_ablate_pairwise`

Occurrences: 1

Context: ...ool = True     use_esm_attn_map: bool = False     esm_ablate_pairwise: bool = False     esm_ablate_sequence: bool = Fal...

[View in documentation](configuration_esm.py_docs.md)

### `esm_ablate_sequence`

Occurrences: 1

Context: ...= False     esm_ablate_pairwise: bool = False     esm_ablate_sequence: bool = False     esm_input_dropout: float = 0   ...

[View in documentation](configuration_esm.py_docs.md)

### `esm_input_dropout`

Occurrences: 1

Context: ...= False     esm_ablate_sequence: bool = False     esm_input_dropout: float = 0      embed_aa: bool = True     bypass_...

[View in documentation](configuration_esm.py_docs.md)

### `esm_type`

Occurrences: 1

Context: ...turn output   @dataclass class EsmFoldConfig:     esm_type: Optional[str] = None     fp16_esm: bool = True  ...

[View in documentation](configuration_esm.py_docs.md)

### `esmfold_config`

Occurrences: 16

Context: ...``"""      model_type = "esm"     sub_configs = {"esmfold_config": EsmFoldConfig}      def __init__(         self,...

[View in documentation](configuration_esm.py_docs.md)

### `from`

Occurrences: 9

Context: ...under the License. """ESM model configuration"""  from dataclasses import asdict, dataclass from typing ...

[View in documentation](configuration_esm.py_docs.md)

### `get_default_vocab_list`

Occurrences: 2

Context: ...2 vocabulary!")                 self.vocab_list = get_default_vocab_list()             else:                 self.vocab_li...

[View in documentation](configuration_esm.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   @dataclass class StructureModuleConfi...

[View in documentation](configuration_esm.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_esm.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...e use this instead of the attention mask.         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_esm.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_esm.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`ESMModel`].         mask_t...

[View in documentation](configuration_esm.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_esm.py_docs.md)

### `ipa_dim`

Occurrences: 2

Context: ...    Pair representation channel dimension         ipa_dim:             IPA hidden channel dimension        ...

[View in documentation](configuration_esm.py_docs.md)

### `is_decoder`

Occurrences: 2

Context: ... Choose either `"absolute"` or "rotary"`.         is_decoder (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_esm.py_docs.md)

### `is_folding_model`

Occurrences: 4

Context: ...before=None,         token_dropout=False,         is_folding_model=False,         esmfold_config=None,         vocab...

[View in documentation](configuration_esm.py_docs.md)

### `layer_drop`

Occurrences: 1

Context: ...osition_bins: int = 32     dropout: float = 0     layer_drop: float = 0     cpu_grad_checkpoint: bool = False ...

[View in documentation](configuration_esm.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_esm.py_docs.md)

### `lddt_head_hid_dim`

Occurrences: 1

Context: ..._aa: bool = True     bypass_lm: bool = False      lddt_head_hid_dim: int = 128     trunk: "TrunkConfig" = None      d...

[View in documentation](configuration_esm.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](configuration_esm.py_docs.md)

### `mask_token_id`

Occurrences: 4

Context: ...ts_ids` passed when calling [`ESMModel`].         mask_token_id (`int`, *optional*):             The index of the...

[View in documentation](configuration_esm.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         max_position_embeddings (`int`, *optional*, defaults to 1026):           ...

[View in documentation](configuration_esm.py_docs.md)

### `max_recycles`

Occurrences: 4

Context: ...oat = 0     cpu_grad_checkpoint: bool = False     max_recycles: int = 4     chunk_size: Optional[int] = 128     ...

[View in documentation](configuration_esm.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "esm"     sub_configs = {"esmfold_config": EsmF...

[View in documentation](configuration_esm.py_docs.md)

### `num_angles`

Occurrences: 2

Context: ...     Number of blocks in the angle resnet         num_angles:             Number of angles to generate in the ...

[View in documentation](configuration_esm.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_esm.py_docs.md)

### `num_blocks`

Occurrences: 3

Context: ...   Dropout rate used throughout the layer         num_blocks:             Number of structure module blocks   ...

[View in documentation](configuration_esm.py_docs.md)

### `num_heads_ipa`

Occurrences: 2

Context: ... 23 lines 11-14) hidden channel dimension         num_heads_ipa:             Number of IPA heads         num_qk_p...

[View in documentation](configuration_esm.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_esm.py_docs.md)

### `num_qk_points`

Occurrences: 2

Context: ...eads_ipa:             Number of IPA heads         num_qk_points:             Number of query/key points to genera...

[View in documentation](configuration_esm.py_docs.md)

### `num_resnet_blocks`

Occurrences: 2

Context: ...esentation transition (Alg. 23 lines 8-9)         num_resnet_blocks:             Number of blocks in the angle resnet...

[View in documentation](configuration_esm.py_docs.md)

### `num_transition_layers`

Occurrences: 2

Context: ...        Number of structure module blocks         num_transition_layers:             Number of layers in the single repre...

[View in documentation](configuration_esm.py_docs.md)

### `num_v_points`

Occurrences: 2

Context: ...f query/key points to generate during IPA         num_v_points:             Number of value points to generate d...

[View in documentation](configuration_esm.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...depending on the number of masked tokens.         pad_token_id (`int`, *optional*):             The index of the...

[View in documentation](configuration_esm.py_docs.md)

### `pairwise_dim`

Occurrences: 2

Context: ...  Single representation channel dimension         pairwise_dim:             Pair representation channel dimensio...

[View in documentation](configuration_esm.py_docs.md)

### `pairwise_head_width`

Occurrences: 5

Context: ...: int = 128     sequence_head_width: int = 32     pairwise_head_width: int = 32     position_bins: int = 32     dropout...

[View in documentation](configuration_esm.py_docs.md)

### `pairwise_num_heads`

Occurrences: 4

Context: ...nce_state_dim // self.sequence_head_width         pairwise_num_heads = self.pairwise_state_dim // self.pairwise_head_w...

[View in documentation](configuration_esm.py_docs.md)

### `pairwise_state_dim`

Occurrences: 14

Context: ...: int = 48     sequence_state_dim: int = 1024     pairwise_state_dim: int = 128     sequence_head_width: int = 32     ...

[View in documentation](configuration_esm.py_docs.md)

### `position_bins`

Occurrences: 1

Context: ...h: int = 32     pairwise_head_width: int = 32     position_bins: int = 32     dropout: float = 0     layer_drop: ...

[View in documentation](configuration_esm.py_docs.md)

### `position_embedding_type`

Occurrences: 4

Context: ...n used by the layer normalization layers.         position_embedding_type (`str`, *optional*, defaults to `"absolute"`):   ...

[View in documentation](configuration_esm.py_docs.md)

### `resnet_dim`

Occurrences: 2

Context: ...             IPA hidden channel dimension         resnet_dim:             Angle resnet (Alg. 23 lines 11-14) h...

[View in documentation](configuration_esm.py_docs.md)

### `sequence_dim`

Occurrences: 2

Context: ... StructureModuleConfig:     """     Args:         sequence_dim:             Single representation channel dimens...

[View in documentation](configuration_esm.py_docs.md)

### `sequence_head_width`

Occurrences: 5

Context: ... int = 1024     pairwise_state_dim: int = 128     sequence_head_width: int = 32     pairwise_head_width: int = 32     p...

[View in documentation](configuration_esm.py_docs.md)

### `sequence_num_heads`

Occurrences: 4

Context: ...self.pairwise_state_dim}."             )          sequence_num_heads = self.sequence_state_dim // self.sequence_head_w...

[View in documentation](configuration_esm.py_docs.md)

### `sequence_state_dim`

Occurrences: 11

Context: ...s class TrunkConfig:     num_blocks: int = 48     sequence_state_dim: int = 1024     pairwise_state_dim: int = 128    ...

[View in documentation](configuration_esm.py_docs.md)

### `structure_module`

Occurrences: 8

Context: ...: int = 4     chunk_size: Optional[int] = 128     structure_module: "StructureModuleConfig" = None      def __post_i...

[View in documentation](configuration_esm.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...del.config     ```"""      model_type = "esm"     sub_configs = {"esmfold_config": EsmFoldConfig}      def __in...

[View in documentation](configuration_esm.py_docs.md)

### `to_dict`

Occurrences: 11

Context: ...silon: float = 1e-8     inf: float = 1e5      def to_dict(self):         return asdict(self)   @dataclass c...

[View in documentation](configuration_esm.py_docs.md)

### `token_dropout`

Occurrences: 4

Context: ... but before the main stem of the network.         token_dropout (`bool`, defaults to `False`):             When t...

[View in documentation](configuration_esm.py_docs.md)

### `trans_scale_factor`

Occurrences: 2

Context: ...of angles to generate in the angle resnet         trans_scale_factor:             Scale of single representation trans...

[View in documentation](configuration_esm.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...opout.      Examples:      ```python     >>> from transformers import EsmModel, EsmConfig      >>> # Initializin...

[View in documentation](configuration_esm.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_esm.py_docs.md)

### `typing`

Occurrences: 1

Context: ..."  from dataclasses import asdict, dataclass from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_esm.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...`False`, the model is used as an encoder.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_esm.py_docs.md)

### `use_esm_attn_map`

Occurrences: 3

Context: ...ptional[str] = None     fp16_esm: bool = True     use_esm_attn_map: bool = False     esm_ablate_pairwise: bool = Fal...

[View in documentation](configuration_esm.py_docs.md)

### `vocab_list`

Occurrences: 7

Context: ...model=False,         esmfold_config=None,         vocab_list=None,         **kwargs,     ):         super().__...

[View in documentation](configuration_esm.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*):             Vocabulary size ...

[View in documentation](configuration_esm.py_docs.md)

