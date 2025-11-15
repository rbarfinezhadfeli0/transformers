# Keywords: processing_pop2piano.py

**File**: `src/transformers/models/pop2piano/processing_pop2piano.py`
**Keywords extracted**: 42

---

## Keyword Index

### `BatchEncoding`

Occurrences: 3

Context: ... ProcessorMixin from ...tokenization_utils import BatchEncoding, PaddingStrategy, TruncationStrategy from ...util...

[View in documentation](processing_pop2piano.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...py as np  from ...feature_extraction_utils import BatchFeature from ...processing_utils import ProcessorMixin fr...

[View in documentation](processing_pop2piano.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_pop2piano.py_docs.md)

### `Optional`

Occurrences: 5

Context: ...s for Pop2Piano."""  import os from typing import Optional, Union  import numpy as np  from ...feature_extra...

[View in documentation](processing_pop2piano.py_docs.md)

### `PaddingStrategy`

Occurrences: 2

Context: ... from ...tokenization_utils import BatchEncoding, PaddingStrategy, TruncationStrategy from ...utils import TensorTy...

[View in documentation](processing_pop2piano.py_docs.md)

### `Pop2PianoProcessor`

Occurrences: 5

Context: ...librosa", "pretty_midi", "scipy", "torch")) class Pop2PianoProcessor(ProcessorMixin):     r"""     Constructs an Pop2P...

[View in documentation](processing_pop2piano.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...port BatchFeature from ...processing_utils import ProcessorMixin from ...tokenization_utils import BatchEncoding, ...

[View in documentation](processing_pop2piano.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...Strategy, TruncationStrategy from ...utils import TensorType from ...utils.import_utils import requires   @req...

[View in documentation](processing_pop2piano.py_docs.md)

### `TruncationStrategy`

Occurrences: 2

Context: ...tion_utils import BatchEncoding, PaddingStrategy, TruncationStrategy from ...utils import TensorType from ...utils.imp...

[View in documentation](processing_pop2piano.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...e is None) and (notes is None):             raise ValueError(                 "You have to specify at least au...

[View in documentation](processing_pop2piano.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...].     See the docstring of [`~Pop2PianoProcessor.__call__`] and [`~Pop2PianoProcessor.decode`] for more inf...

[View in documentation](processing_pop2piano.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...e tokenizer is a required input.     """      def __init__(self, feature_extractor, tokenizer):         supe...

[View in documentation](processing_pop2piano.py_docs.md)

### `batch_decode`

Occurrences: 3

Context: ...s["token_ids"]             return inputs      def batch_decode(         self,         token_ids,         feature...

[View in documentation](processing_pop2piano.py_docs.md)

### `encoded_token_ids`

Occurrences: 3

Context: ...      )         if notes is not None:             encoded_token_ids = self.tokenizer(                 notes=notes,   ...

[View in documentation](processing_pop2piano.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ... not a file")         os.makedirs(save_directory, exist_ok=True)         return super().save_pretrained(save...

[View in documentation](processing_pop2piano.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...feature_extraction_utils import BatchFeature from ...processing_utils impo...

[View in documentation](processing_pop2piano.py_docs.md)

### `feature_extractor`

Occurrences: 4

Context: ...decode`] for more information.      Args:         feature_extractor (`Pop2PianoFeatureExtractor`):             An ins...

[View in documentation](processing_pop2piano.py_docs.md)

### `feature_extractor_output`

Occurrences: 4

Context: ... and tokenizer needs both token_ids and         # feature_extractor_output, we must check for both.         if (audio is Non...

[View in documentation](processing_pop2piano.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...ve_directory, **kwargs)      @classmethod     def from_pretrained(cls, pretrained_model_name_or_path, **kwargs):   ...

[View in documentation](processing_pop2piano.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...egy from ...utils import TensorType from ...utils.import_utils import requires   @requires(backends=("essentia",...

[View in documentation](processing_pop2piano.py_docs.md)

### `max_length`

Occurrences: 3

Context: ...on[bool, str, TruncationStrategy] = None,         max_length: Optional[int] = None,         pad_to_multiple_of...

[View in documentation](processing_pop2piano.py_docs.md)

### `midi_notes`

Occurrences: 1

Context: ...`] method to convert model generated token_ids to midi_notes.          Please refer to the docstring of the ab...

[View in documentation](processing_pop2piano.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...ort os from typing import Optional, Union  import numpy as np  from ...feature_extraction_utils import Ba...

[View in documentation](processing_pop2piano.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 3

Context: ...        max_length: Optional[int] = None,         pad_to_multiple_of: Optional[int] = None,         verbose: bool = Tr...

[View in documentation](processing_pop2piano.py_docs.md)

### `pretrained_model_name_or_path`

Occurrences: 2

Context: ...s)      @classmethod     def from_pretrained(cls, pretrained_model_name_or_path, **kwargs):         args = cls._get_arguments_fro...

[View in documentation](processing_pop2piano.py_docs.md)

### `pretty_midi`

Occurrences: 1

Context: ...res   @requires(backends=("essentia", "librosa", "pretty_midi", "scipy", "torch")) class Pop2PianoProcessor(Pro...

[View in documentation](processing_pop2piano.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ture_extraction_utils import BatchFeature from ...processing_utils import ProcessorMixin from ...tokenization_utils ...

[View in documentation](processing_pop2piano.py_docs.md)

### `requires`

Occurrences: 2

Context: ...port TensorType from ...utils.import_utils import requires   @requires(backends=("essentia", "librosa", "pre...

[View in documentation](processing_pop2piano.py_docs.md)

### `return_midi`

Occurrences: 3

Context: ...  feature_extractor_output: BatchFeature,         return_midi: bool = True,     ) -> BatchEncoding:         """...

[View in documentation](processing_pop2piano.py_docs.md)

### `sampling_rate`

Occurrences: 8

Context: ...y, list[float], list[np.ndarray]] = None,         sampling_rate: Optional[Union[int, list[int]]] = None,         ...

[View in documentation](processing_pop2piano.py_docs.md)

### `save_directory`

Occurrences: 5

Context: ...urn_midi         )      def save_pretrained(self, save_directory, **kwargs):         if os.path.isfile(save_direct...

[View in documentation](processing_pop2piano.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...utput, return_midi=return_midi         )      def save_pretrained(self, save_directory, **kwargs):         if os.pa...

[View in documentation](processing_pop2piano.py_docs.md)

### `steps_per_beat`

Occurrences: 3

Context: ...: Optional[Union[int, list[int]]] = None,         steps_per_beat: int = 2,         resample: Optional[bool] = True...

[View in documentation](processing_pop2piano.py_docs.md)

### `token_ids`

Occurrences: 8

Context: ...   and [`Pop2PianoTokenizer.__call__`] to prepare token_ids from notes.          Please refer to the docstrin...

[View in documentation](processing_pop2piano.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ......processing_utils import ProcessorMixin from ...tokenization_utils import BatchEncoding, PaddingStrategy, Truncation...

[View in documentation](processing_pop2piano.py_docs.md)

### `typing`

Occurrences: 1

Context: ...Processor class for Pop2Piano."""  import os from typing import Optional, Union  import numpy as np  from ...

[View in documentation](processing_pop2piano.py_docs.md)

