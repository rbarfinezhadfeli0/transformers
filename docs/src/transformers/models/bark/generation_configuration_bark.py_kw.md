# Keywords: generation_configuration_bark.py

**File**: `src/transformers/models/bark/generation_configuration_bark.py`
**Keywords extracted**: 61

---

## Keyword Index

### `BarkCoarseGenerationConfig`

Occurrences: 4

Context: ...ate_hz         self.min_eos_p = min_eos_p   class BarkCoarseGenerationConfig(GenerationConfig):     model_type = "coarse_acous...

[View in documentation](generation_configuration_bark.py_docs.md)

### `BarkCoarseModel`

Occurrences: 1

Context: ...Class that holds a generation configuration for [`BarkCoarseModel`].          This configuration inherit from [`Gen...

[View in documentation](generation_configuration_bark.py_docs.md)

### `BarkFineGenerationConfig`

Occurrences: 5

Context: ...f.sliding_window_len = sliding_window_len   class BarkFineGenerationConfig(GenerationConfig):     model_type = "fine_acousti...

[View in documentation](generation_configuration_bark.py_docs.md)

### `BarkFineModel`

Occurrences: 2

Context: ...Class that holds a generation configuration for [`BarkFineModel`].          [`BarkFineModel`] is an autoencoder m...

[View in documentation](generation_configuration_bark.py_docs.md)

### `BarkGenerationConfig`

Occurrences: 4

Context: ... outside         temperature.         """   class BarkGenerationConfig(GenerationConfig):     model_type = "bark"      #...

[View in documentation](generation_configuration_bark.py_docs.md)

### `BarkModel`

Occurrences: 3

Context: ...       hood, it uses `temperature` when used by [`BarkModel`]          This configuration inherit from [`Gene...

[View in documentation](generation_configuration_bark.py_docs.md)

### `BarkSemanticGenerationConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class BarkSemanticGenerationConfig(GenerationConfig):     model_type = "semantic"   ...

[View in documentation](generation_configuration_bark.py_docs.md)

### `BarkSemanticModel`

Occurrences: 1

Context: ...Class that holds a generation configuration for [`BarkSemanticModel`].          This configuration inherit from [`Gen...

[View in documentation](generation_configuration_bark.py_docs.md)

### `GenerationConfig`

Occurrences: 14

Context: ...al  from ...generation.configuration_utils import GenerationConfig from ...utils import logging   logger = logging.g...

[View in documentation](generation_configuration_bark.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...tf-8 # Copyright 2023 The Suno AI Authors and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](generation_configuration_bark.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...              Whether or not to return a [`~utils.ModelOutput`] instead of a plain tuple.             output_hi...

[View in documentation](generation_configuration_bark.py_docs.md)

### `Optional`

Occurrences: 4

Context: ... configuration"""  import copy from typing import Optional  from ...generation.configuration_utils import Ge...

[View in documentation](generation_configuration_bark.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...e to a Python dictionary. Override the default [`~PreTrainedConfig.to_dict`].          Returns:             `dict[st...

[View in documentation](generation_configuration_bark.py_docs.md)

### `__init__`

Occurrences: 7

Context: ...tionConfig):     model_type = "semantic"      def __init__(         self,         eos_token_id=10_000,      ...

[View in documentation](generation_configuration_bark.py_docs.md)

### `bark`

Occurrences: 2

Context: ...rationConfig(GenerationConfig):     model_type = "bark"      # TODO (joao): nested from_dict      def __...

[View in documentation](generation_configuration_bark.py_docs.md)

### `coarse_acoustics`

Occurrences: 1

Context: ...rationConfig(GenerationConfig):     model_type = "coarse_acoustics"      def __init__(         self,         renorma...

[View in documentation](generation_configuration_bark.py_docs.md)

### `coarse_acoustics_config`

Occurrences: 12

Context: ...  semantic_config: Optional[dict] = None,         coarse_acoustics_config: Optional[dict] = None,         fine_acoustics_co...

[View in documentation](generation_configuration_bark.py_docs.md)

### `coarse_infer_token`

Occurrences: 4

Context: ...rate_hz=75,         n_coarse_codebooks=2,         coarse_infer_token=12_050,         max_coarse_input_length=256,     ...

[View in documentation](generation_configuration_bark.py_docs.md)

### `coarse_rate_hz`

Occurrences: 4

Context: ...        coarse_semantic_pad_token=12_048,         coarse_rate_hz=75,         n_coarse_codebooks=2,         coarse_...

[View in documentation](generation_configuration_bark.py_docs.md)

### `coarse_semantic_pad_token`

Occurrences: 4

Context: ...temperature=1.0,         do_sample=False,         coarse_semantic_pad_token=12_048,         coarse_rate_hz=75,         n_coar...

[View in documentation](generation_configuration_bark.py_docs.md)

### `codebook_size`

Occurrences: 4

Context: ...dict] = None,         sample_rate=24_000,         codebook_size=1024,         **kwargs,     ):         """Class t...

[View in documentation](generation_configuration_bark.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...y from typing import Optional  from ...generation.configuration_utils import GenerationConfig from ...utils import logg...

[View in documentation](generation_configuration_bark.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](generation_configuration_bark.py_docs.md)

### `do_sample`

Occurrences: 8

Context: ...ttentions=False,         temperature=1.0,         do_sample=False,         text_encoding_offset=10_048,      ...

[View in documentation](generation_configuration_bark.py_docs.md)

### `eos_token_id`

Occurrences: 5

Context: ...emantic"      def __init__(         self,         eos_token_id=10_000,         renormalize_logits=True,         ...

[View in documentation](generation_configuration_bark.py_docs.md)

### `fine_acoustics`

Occurrences: 1

Context: ...rationConfig(GenerationConfig):     model_type = "fine_acoustics"      def __init__(         self,         tempera...

[View in documentation](generation_configuration_bark.py_docs.md)

### `fine_acoustics_config`

Occurrences: 12

Context: ..._acoustics_config: Optional[dict] = None,         fine_acoustics_config: Optional[dict] = None,         sample_rate=24_00...

[View in documentation](generation_configuration_bark.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ...   model_type = "bark"      # TODO (joao): nested from_dict      def __init__(         self,         semantic...

[View in documentation](generation_configuration_bark.py_docs.md)

### `from_sub_model_configs`

Occurrences: 1

Context: ...ok_size = codebook_size      @classmethod     def from_sub_model_configs(         cls,         semantic_config: BarkSemant...

[View in documentation](generation_configuration_bark.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class BarkSemanticGenerationConfig(Ge...

[View in documentation](generation_configuration_bark.py_docs.md)

### `hidden_states`

Occurrences: 2

Context: ...t to return the hidden states of all layers. See `hidden_states` under returned tensors                 for more ...

[View in documentation](generation_configuration_bark.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import GenerationConfig from ...utils import logging   logger = logging.get_logger(__name__)   class B...

[View in documentation](generation_configuration_bark.py_docs.md)

### `max_coarse_history`

Occurrences: 4

Context: ...050,         max_coarse_input_length=256,         max_coarse_history: int = 630,         sliding_window_len: int = 60,...

[View in documentation](generation_configuration_bark.py_docs.md)

### `max_coarse_input_length`

Occurrences: 4

Context: ...oks=2,         coarse_infer_token=12_050,         max_coarse_input_length=256,         max_coarse_history: int = 630,      ...

[View in documentation](generation_configuration_bark.py_docs.md)

### `max_fine_history_length`

Occurrences: 4

Context: ..._(         self,         temperature=1.0,         max_fine_history_length=512,         max_fine_input_length=1024,         ...

[View in documentation](generation_configuration_bark.py_docs.md)

### `max_fine_input_length`

Occurrences: 4

Context: ...1.0,         max_fine_history_length=512,         max_fine_input_length=1024,         n_fine_codebooks=8,         **kwarg...

[View in documentation](generation_configuration_bark.py_docs.md)

### `max_input_semantic_length`

Occurrences: 4

Context: ..._599,         semantic_vocab_size=10_000,         max_input_semantic_length=256,         semantic_rate_hz=49.9,         min_e...

[View in documentation](generation_configuration_bark.py_docs.md)

### `max_new_tokens`

Occurrences: 4

Context: ...=10_000,         renormalize_logits=True,         max_new_tokens=768,         output_scores=False,         return_...

[View in documentation](generation_configuration_bark.py_docs.md)

### `min_eos_p`

Occurrences: 4

Context: ...ength=256,         semantic_rate_hz=49.9,         min_eos_p=None,         **kwargs,     ):         """Class t...

[View in documentation](generation_configuration_bark.py_docs.md)

### `model_type`

Occurrences: 6

Context: ...rkSemanticGenerationConfig(GenerationConfig):     model_type = "semantic"      def __init__(         self,    ...

[View in documentation](generation_configuration_bark.py_docs.md)

### `n_coarse_codebooks`

Occurrences: 4

Context: ..._token=12_048,         coarse_rate_hz=75,         n_coarse_codebooks=2,         coarse_infer_token=12_050,         max...

[View in documentation](generation_configuration_bark.py_docs.md)

### `n_fine_codebooks`

Occurrences: 4

Context: ...=512,         max_fine_input_length=1024,         n_fine_codebooks=8,         **kwargs,     ):         """Class that...

[View in documentation](generation_configuration_bark.py_docs.md)

### `output_attentions`

Occurrences: 8

Context: ...alse,         output_hidden_states=False,         output_attentions=False,         temperature=1.0,         do_sample...

[View in documentation](generation_configuration_bark.py_docs.md)

### `output_hidden_states`

Occurrences: 8

Context: ...e,         return_dict_in_generate=False,         output_hidden_states=False,         output_attentions=False,         t...

[View in documentation](generation_configuration_bark.py_docs.md)

### `output_scores`

Occurrences: 8

Context: ..._logits=True,         max_new_tokens=768,         output_scores=False,         return_dict_in_generate=False,    ...

[View in documentation](generation_configuration_bark.py_docs.md)

### `renormalize_logits`

Occurrences: 8

Context: ...       self,         eos_token_id=10_000,         renormalize_logits=True,         max_new_tokens=768,         output_...

[View in documentation](generation_configuration_bark.py_docs.md)

### `return_dict_in_generate`

Occurrences: 8

Context: ..._tokens=768,         output_scores=False,         return_dict_in_generate=False,         output_hidden_states=False,       ...

[View in documentation](generation_configuration_bark.py_docs.md)

### `sample_rate`

Occurrences: 4

Context: ..._acoustics_config: Optional[dict] = None,         sample_rate=24_000,         codebook_size=1024,         **kwa...

[View in documentation](generation_configuration_bark.py_docs.md)

### `semantic_config`

Occurrences: 12

Context: ...rom_dict      def __init__(         self,         semantic_config: Optional[dict] = None,         coarse_acoustics_...

[View in documentation](generation_configuration_bark.py_docs.md)

### `semantic_infer_token`

Occurrences: 4

Context: ...t=10_048,         text_pad_token=129_595,         semantic_infer_token=129_599,         semantic_vocab_size=10_000,     ...

[View in documentation](generation_configuration_bark.py_docs.md)

### `semantic_pad_token`

Occurrences: 1

Context: ...self.text_pad_token = text_pad_token         self.semantic_pad_token = eos_token_id         self.semantic_infer_token ...

[View in documentation](generation_configuration_bark.py_docs.md)

### `semantic_rate_hz`

Occurrences: 4

Context: ...0,         max_input_semantic_length=256,         semantic_rate_hz=49.9,         min_eos_p=None,         **kwargs,  ...

[View in documentation](generation_configuration_bark.py_docs.md)

### `semantic_vocab_size`

Occurrences: 4

Context: ...95,         semantic_infer_token=129_599,         semantic_vocab_size=10_000,         max_input_semantic_length=256,   ...

[View in documentation](generation_configuration_bark.py_docs.md)

### `sliding_window_len`

Occurrences: 4

Context: ...6,         max_coarse_history: int = 630,         sliding_window_len: int = 60,         **kwargs,     ):         """Cl...

[View in documentation](generation_configuration_bark.py_docs.md)

### `text_encoding_offset`

Occurrences: 4

Context: ...temperature=1.0,         do_sample=False,         text_encoding_offset=10_048,         text_pad_token=129_595,         s...

[View in documentation](generation_configuration_bark.py_docs.md)

### `text_pad_token`

Occurrences: 4

Context: ...lse,         text_encoding_offset=10_048,         text_pad_token=129_595,         semantic_infer_token=129_599,   ...

[View in documentation](generation_configuration_bark.py_docs.md)

### `to_dict`

Occurrences: 8

Context: ... cls(             semantic_config=semantic_config.to_dict(),             coarse_acoustics_config=coarse_aco...

[View in documentation](generation_configuration_bark.py_docs.md)

### `typing`

Occurrences: 1

Context: ...del generation configuration"""  import copy from typing import Optional  from ...generation.configuration...

[View in documentation](generation_configuration_bark.py_docs.md)

### `validate`

Occurrences: 2

Context: ...self.n_fine_codebooks = n_fine_codebooks      def validate(self, **kwargs):         """         Overrides Ge...

[View in documentation](generation_configuration_bark.py_docs.md)

