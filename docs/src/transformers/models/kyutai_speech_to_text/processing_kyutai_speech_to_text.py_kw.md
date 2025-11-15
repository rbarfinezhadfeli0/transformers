# Keywords: processing_kyutai_speech_to_text.py

**File**: `src/transformers/models/kyutai_speech_to_text/processing_kyutai_speech_to_text.py`
**Keywords extracted**: 16

---

## Keyword Index

### `EncodecFeatureExtractor`

Occurrences: 1

Context: ...   Constructs a Moshi ASR processor which wraps [`EncodecFeatureExtractor`] and     [`PreTrainedTokenizerFast`] into a sing...

[View in documentation](processing_kyutai_speech_to_text.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](processing_kyutai_speech_to_text.py_docs.md)

### `KyutaiSpeechToTextProcessor`

Occurrences: 3

Context: ..._kwargs": {"return_tensors": "pt"},     }   class KyutaiSpeechToTextProcessor(ProcessorMixin):     r"""     Constructs a Moshi ...

[View in documentation](processing_kyutai_speech_to_text.py_docs.md)

### `KyutaiSpeechToTextProcessorKwargs`

Occurrences: 2

Context: ...s import ProcessingKwargs, ProcessorMixin   class KyutaiSpeechToTextProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](processing_kyutai_speech_to_text.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 1

Context: ...which wraps [`EncodecFeatureExtractor`] and     [`PreTrainedTokenizerFast`] into a single processor that inherits both the ...

[View in documentation](processing_kyutai_speech_to_text.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...er the License.   from ...processing_utils import ProcessingKwargs, ProcessorMixin   class KyutaiSpeechToTextProcess...

[View in documentation](processing_kyutai_speech_to_text.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...from ...processing_utils import ProcessingKwargs, ProcessorMixin   class KyutaiSpeechToTextProcessorKwargs(Process...

[View in documentation](processing_kyutai_speech_to_text.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...args = KyutaiSpeechToTextProcessorKwargs      def __init__(self, feature_extractor, tokenizer):         supe...

[View in documentation](processing_kyutai_speech_to_text.py_docs.md)

### `audio_kwargs`

Occurrences: 1

Context: ...gKwargs, total=False):     _defaults = {         "audio_kwargs": {             "sampling_rate": 24000,         }...

[View in documentation](processing_kyutai_speech_to_text.py_docs.md)

### `common_kwargs`

Occurrences: 1

Context: ...      "sampling_rate": 24000,         },         "common_kwargs": {"return_tensors": "pt"},     }   class KyutaiS...

[View in documentation](processing_kyutai_speech_to_text.py_docs.md)

### `feature_extractor`

Occurrences: 2

Context: ...eechToTextProcessorKwargs      def __init__(self, feature_extractor, tokenizer):         super().__init__(feature_ext...

[View in documentation](processing_kyutai_speech_to_text.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ns and # limitations under the License.   from ...processing_utils import ProcessingKwargs, ProcessorMixin   class K...

[View in documentation](processing_kyutai_speech_to_text.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...te": 24000,         },         "common_kwargs": {"return_tensors": "pt"},     }   class KyutaiSpeechToTextProcesso...

[View in documentation](processing_kyutai_speech_to_text.py_docs.md)

### `sampling_rate`

Occurrences: 1

Context: ...faults = {         "audio_kwargs": {             "sampling_rate": 24000,         },         "common_kwargs": {"re...

[View in documentation](processing_kyutai_speech_to_text.py_docs.md)

### `valid_processor_kwargs`

Occurrences: 1

Context: ...__call__`] for more     information.     """      valid_processor_kwargs = KyutaiSpeechToTextProcessorKwargs      def __in...

[View in documentation](processing_kyutai_speech_to_text.py_docs.md)

