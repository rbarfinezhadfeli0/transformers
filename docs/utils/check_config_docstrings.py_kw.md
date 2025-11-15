# Keywords: check_config_docstrings.py

**File**: `utils/check_config_docstrings.py`
**Keywords extracted**: 29

---

## Keyword Index

### `DecisionTransformerConfig`

Occurrences: 1

Context: ...TO_IGNORE_FOR_DOCSTRING_CHECKPOINT_CHECK = {     "DecisionTransformerConfig",     "EncoderDecoderConfig",     "MusicgenConfig...

[View in documentation](check_config_docstrings.py_docs.md)

### `EncoderDecoderConfig`

Occurrences: 1

Context: ...T_CHECK = {     "DecisionTransformerConfig",     "EncoderDecoderConfig",     "MusicgenConfig",     "RagConfig",     "Spe...

[View in documentation](check_config_docstrings.py_docs.md)

### `GraniteConfig`

Occurrences: 1

Context: ...onTextDualEncoderConfig",     "LlamaConfig",     "GraniteConfig",     "GraniteMoeConfig",     "GraniteMoeHybridCo...

[View in documentation](check_config_docstrings.py_docs.md)

### `GraniteMoeConfig`

Occurrences: 1

Context: ...ig",     "LlamaConfig",     "GraniteConfig",     "GraniteMoeConfig",     "GraniteMoeHybridConfig",     "Qwen3MoeConf...

[View in documentation](check_config_docstrings.py_docs.md)

### `GraniteMoeHybridConfig`

Occurrences: 1

Context: ...    "GraniteConfig",     "GraniteMoeConfig",     "GraniteMoeHybridConfig",     "Qwen3MoeConfig",     "GraniteSpeechConfig"...

[View in documentation](check_config_docstrings.py_docs.md)

### `GraniteSpeechConfig`

Occurrences: 1

Context: ...aniteMoeHybridConfig",     "Qwen3MoeConfig",     "GraniteSpeechConfig", }   def get_checkpoint_from_config_class(config...

[View in documentation](check_config_docstrings.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](check_config_docstrings.py_docs.md)

### `LlamaConfig`

Occurrences: 1

Context: ...rConfig",     "VisionTextDualEncoderConfig",     "LlamaConfig",     "GraniteConfig",     "GraniteMoeConfig",   ...

[View in documentation](check_config_docstrings.py_docs.md)

### `MusicgenConfig`

Occurrences: 1

Context: ...nsformerConfig",     "EncoderDecoderConfig",     "MusicgenConfig",     "RagConfig",     "SpeechEncoderDecoderConfi...

[View in documentation](check_config_docstrings.py_docs.md)

### `RagConfig`

Occurrences: 1

Context: ...EncoderDecoderConfig",     "MusicgenConfig",     "RagConfig",     "SpeechEncoderDecoderConfig",     "TimmBack...

[View in documentation](check_config_docstrings.py_docs.md)

### `SpeechEncoderDecoderConfig`

Occurrences: 1

Context: ...fig",     "MusicgenConfig",     "RagConfig",     "SpeechEncoderDecoderConfig",     "TimmBackboneConfig",     "TimmWrapperConfi...

[View in documentation](check_config_docstrings.py_docs.md)

### `TimmBackboneConfig`

Occurrences: 1

Context: ...agConfig",     "SpeechEncoderDecoderConfig",     "TimmBackboneConfig",     "TimmWrapperConfig",     "VisionEncoderDeco...

[View in documentation](check_config_docstrings.py_docs.md)

### `TimmWrapperConfig`

Occurrences: 1

Context: ...derDecoderConfig",     "TimmBackboneConfig",     "TimmWrapperConfig",     "VisionEncoderDecoderConfig",     "VisionTe...

[View in documentation](check_config_docstrings.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...sorted(configs_without_checkpoint))         raise ValueError(             f"The following configurations don't...

[View in documentation](check_config_docstrings.py_docs.md)

### `VisionEncoderDecoderConfig`

Occurrences: 1

Context: ...immBackboneConfig",     "TimmWrapperConfig",     "VisionEncoderDecoderConfig",     "VisionTextDualEncoderConfig",     "LlamaCo...

[View in documentation](check_config_docstrings.py_docs.md)

### `VisionTextDualEncoderConfig`

Occurrences: 1

Context: ...erConfig",     "VisionEncoderDecoderConfig",     "VisionTextDualEncoderConfig",     "LlamaConfig",     "GraniteConfig",     "Gr...

[View in documentation](check_config_docstrings.py_docs.md)

### `check_config_docstrings`

Occurrences: 1

Context: ... root of the repo with the command # python utils/check_config_docstrings.py PATH_TO_TRANSFORMERS = "src/transformers"   # ...

[View in documentation](check_config_docstrings.py_docs.md)

### `check_config_docstrings_have_checkpoints`

Occurrences: 2

Context: ...me             break      return checkpoint   def check_config_docstrings_have_checkpoints():     configs_without_checkpoint = []      for c...

[View in documentation](check_config_docstrings.py_docs.md)

### `ckpt_link`

Occurrences: 4

Context: ...ogle-bert/bert-base-uncased')`     for ckpt_name, ckpt_link in checkpoints:         # allow the link to end w...

[View in documentation](check_config_docstrings.py_docs.md)

### `ckpt_link_from_name`

Occurrences: 2

Context: ...t name corresponds to the checkpoint link         ckpt_link_from_name = f"https://huggingface.co/{ckpt_name}"         i...

[View in documentation](check_config_docstrings.py_docs.md)

### `ckpt_name`

Occurrences: 3

Context: ...gface.co/google-bert/bert-base-uncased')`     for ckpt_name, ckpt_link in checkpoints:         # allow the li...

[View in documentation](check_config_docstrings.py_docs.md)

### `config_class`

Occurrences: 8

Context: ...ind the checkpoint mentioned in the docstring of `config_class`. # For example, `[google-bert/bert-base-uncased]...

[View in documentation](check_config_docstrings.py_docs.md)

### `config_source`

Occurrences: 2

Context: ...t = None      # source code of `config_class`     config_source = inspect.getsource(config_class)     checkpoints...

[View in documentation](check_config_docstrings.py_docs.md)

### `configs_without_checkpoint`

Occurrences: 4

Context: ...f check_config_docstrings_have_checkpoints():     configs_without_checkpoint = []      for config_class in list(CONFIG_MAPPING...

[View in documentation](check_config_docstrings.py_docs.md)

### `configuration_auto`

Occurrences: 1

Context: ...RMERS)  CONFIG_MAPPING = transformers.models.auto.configuration_auto.CONFIG_MAPPING  # Regex pattern used to find the ...

[View in documentation](check_config_docstrings.py_docs.md)

### `direct_transformers_import`

Occurrences: 2

Context: ...inspect import re  from transformers.utils import direct_transformers_import   # All paths are set with the intent you should ...

[View in documentation](check_config_docstrings.py_docs.md)

### `get_checkpoint_from_config_class`

Occurrences: 2

Context: ...en3MoeConfig",     "GraniteSpeechConfig", }   def get_checkpoint_from_config_class(config_class):     checkpoint = None      # sourc...

[View in documentation](check_config_docstrings.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...ions and # limitations under the License.  import inspect import re  from transformers.utils import direct_...

[View in documentation](check_config_docstrings.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...nder the License.  import inspect import re  from transformers.utils import direct_transformers_import   # All paths a...

[View in documentation](check_config_docstrings.py_docs.md)

