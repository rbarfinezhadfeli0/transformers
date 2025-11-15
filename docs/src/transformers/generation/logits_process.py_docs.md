# Documentation for `src/transformers/generation/logits_process.py`

## File Metadata

- **Full Path**: `src/transformers/generation/logits_process.py`
- **File Size**: 157,292 bytes
- **File Type**: .py
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```py
# coding=utf-8
# Copyright 2024 The HuggingFace Inc. team and Google DeepMind.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import inspect
import math
from collections.abc import Callable, Iterable
from typing import TYPE_CHECKING, Optional, Union

import numpy as np
import torch

from ..pytorch_utils import isin_mps_friendly
from ..utils import add_start_docstrings
from ..utils.logging import get_logger


# TODO (joao): We shouldn't need this, but there would be a circular import
if TYPE_CHECKING:
    from ..generation.configuration_utils import GenerationConfig

logger = get_logger(__name__)


LOGITS_PROCESSOR_INPUTS_DOCSTRING = r"""
    Args:
        input_ids (`torch.LongTensor` of shape `(batch_size, sequence_length)`):
            Indices of input sequence tokens in the vocabulary. [What are input IDs?](../glossary#input-ids)
        scores (`torch.FloatTensor` of shape `(batch_size, config.vocab_size)`):
            Prediction scores of a language modeling head. These can be logits for each vocabulary when not using beam
            search or log softmax for each vocabulary token when using beam search

    Return:
        `torch.FloatTensor` of shape `(batch_size, config.vocab_size)`: The processed prediction scores.

"""


class LogitsProcessor:
    """Abstract base class for all logit processors that can be applied during generation."""

    @add_start_docstrings(LOGITS_PROCESSOR_INPUTS_DOCSTRING)
    def __call__(self, input_ids: torch.LongTensor, scores: torch.FloatTensor) -> torch.FloatTensor:
        raise NotImplementedError(
            f"{self.__class__} is an abstract class. Only classes inheriting this class can be called."
        )


class LogitsProcessorList(list):
    """
    This class can be used to create a list of [`LogitsProcessor`] to subsequently process a `scores` input tensor.
    This class inherits from list and adds a specific *__call__* method to apply each [`LogitsProcessor`] to the
    inputs.
    """

    def __call__(self, input_ids: torch.LongTensor, scores: torch.FloatTensor, **kwargs) -> torch.FloatTensor:
        r"""
        Args:
            input_ids (`torch.LongTensor` of shape `(batch_size, sequence_length)`):
                Indices of input sequence tokens in the vocabulary. [What are input IDs?](../glossary#input-ids)
            scores (`torch.FloatTensor` of shape `(batch_size, config.vocab_size)`):
                Prediction scores of a language modeling head. These can be logits for each vocabulary when not using
                beam search or log softmax for each vocabulary token when using beam search
            kwargs (`dict[str, Any]`, *optional*):
                Additional kwargs that are specific to a logits processor.

        Return:
            `torch.FloatTensor` of shape `(batch_size, config.vocab_size)`:
                The processed prediction scores.

        """
        for processor in self:
            function_args = inspect.signature(processor.__call__).parameters
            if len(function_args) > 2:
                if not all(arg in kwargs for arg in list(function_args.keys())[2:]):
                    raise ValueError(
                        f"Make sure that all the required parameters: {list(function_args.keys())} for "
                        f"{processor.__class__} are passed to the logits processor."
                    )
                scores = processor(input_ids, scores, **kwargs)
            else:
                scores = processor(input_ids, scores)

        return scores


class MinLengthLogitsProcessor(LogitsProcessor):
    r"""
    [`LogitsProcessor`] enforcing a min-length by setting EOS probability to 0. Note that, for decoder-only models
    like most LLMs, the length includes the prompt.

    Args:
        min_length (`int`):
            The minimum length below which the score of `eos_token_id` is set to `-float("Inf")`.
        eos_token_id (`Union[int, list[int], torch.Tensor]`):
            The id(s) of the *end-of-sequence* token.
        device (`str`, *optional*, defaults to `"cpu"`):
            The device to allocate the tensors.

    Examples:

    ```python
    >>> from transformers import AutoModelForCausalLM, AutoTokenizer

    >>> tokenizer = AutoTokenizer.from_pretrained("bigscience/bloomz-560m")
    >>> model = AutoModelForCausalLM.from_pretrained("bigscience/bloomz-560m")

    >>> inputs = tokenizer("A number:", return_tensors="pt")
    >>> gen_out = model.generate(**inputs)
    >>> print(tokenizer.batch_decode(gen_out, skip_special_tokens=True)[0])
    A number: one

    >>> # setting `min_length` to a value smaller than the uncontrolled output length has no impact
    >>> gen_out = model.generate(**inputs, min_length=3)
    >>> print(tokenizer.batch_decode(gen_out, skip_special_tokens=True)[0])
    A number: one

    >>> # setting a larger `min_length` will force the model to generate beyond its natural ending point, which is not
    >>> # necessarily incorrect
    >>> gen_out = model.generate(**inputs, min_length=10)
    >>> print(tokenizer.batch_decode(gen_out, skip_special_tokens=True)[0])
    A number: one thousand, nine hundred and ninety-four
    ```
    """

    def __init__(self, min_length: int, eos_token_id: Union[int, list[int], torch.Tensor], device: str = "cpu"):
        if not isinstance(min_length, int) or min_length < 0:
            raise ValueError(f"`min_length` has to be a non-negative integer, but is {min_length}")

        if not isinstance(eos_token_id, torch.Tensor):
            if isinstance(eos_token_id, int):
                eos_token_id = [eos_token_id]
            eos_token_id = torch.tensor(eos_token_id, device=device)

        self.min_length = min_length
        self.eos_token_id = eos_token_id

    @add_start_docstrings(LOGITS_PROCESSOR_INPUTS_DOCSTRING)
    def __call__(self, input_ids: torch.LongTensor, scores: torch.FloatTensor) -> torch.FloatTensor:
        vocab_tensor = torch.arange(scores.shape[-1], device=scores.device)
        eos_token_mask = isin_mps_friendly(vocab_tensor, self.eos_token_id)
        scores_processed = scores.clone()
        if input_ids.shape[-1] < self.min_length:
            scores_processed = torch.where(eos_token_mask, -math.inf, scores)
        return scores_processed


class MinNewTokensLengthLogitsProcessor(LogitsProcessor):
    r"""
    [`LogitsProcessor`] enforcing a min-length of new tokens by setting EOS (End-Of-Sequence) token probability to 0.
    Contrarily to [`MinLengthLogitsProcessor`], this processor ignores the prompt.

    Args:
        prompt_length_to_skip (`int`):
            The input tokens length. Not a valid argument when used with `generate` as it will automatically assign the
            input length.
        min_new_tokens (`int`):
            The minimum *new* tokens length below which the score of `eos_token_id` is set to `-float("Inf")`.
        eos_token_id (`Union[int, list[int], torch.Tensor]`):
            The id(s) of the *end-of-sequence* token.
        device (`str`, *optional*, defaults to `"cpu"`):
            The device to allocate the tensors.

    Examples:

    ```python
    >>> from transformers import AutoModelForCausalLM, AutoTokenizer

    >>> tokenizer = AutoTokenizer.from_pretrained("bigscience/bloomz-560m")
    >>> model = AutoModelForCausalLM.from_pretrained("bigscience/bloomz-560m")

    >>> inputs = tokenizer(["A number:"], return_tensors="pt")
    >>> gen_out = model.generate(**inputs)
    >>> print(tokenizer.batch_decode(gen_out, skip_special_tokens=True)[0])
    A number: one

    >>> # setting `min_new_tokens` will force the model to generate beyond its natural ending point, which is not
    >>> # necessarily incorrect
    >>> gen_out = model.generate(**inputs, min_new_tokens=2)
    >>> print(tokenizer.batch_decode(gen_out, skip_special_tokens=True)[0])
    A number: one thousand
    ```
    """

    def __init__(
        self,
        prompt_length_to_skip: int,
        min_new_tokens: int,
        eos_token_id: Union[int, list[int], torch.Tensor],
```

*Note: Showing first 200 lines of 3345 total lines. See original file for complete content.*

## High-Level Overview

This file `logits_process.py` is located at `src/transformers/generation` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import inspect`
- `import math`
- `from collections.abc import Callable, Iterable`
- `from typing import TYPE_CHECKING, Optional, Union`
- `import numpy`
- `import torch`
- `from ..pytorch_utils import isin_mps_friendly`
- `from ..utils import add_start_docstrings`
- `from ..utils.logging import get_logger`

These imports indicate dependencies on other modules and libraries.

### Classes Defined

This file defines the following classes:

- **`LogitsProcessor`**: A class implementing specific functionality
- **`LogitsProcessorList`**: A class implementing specific functionality
- **`MinLengthLogitsProcessor`**: A class implementing specific functionality
- **`MinNewTokensLengthLogitsProcessor`**: A class implementing specific functionality
- **`TemperatureLogitsWarper`**: A class implementing specific functionality
- **`RepetitionPenaltyLogitsProcessor`**: A class implementing specific functionality
- **`EncoderRepetitionPenaltyLogitsProcessor`**: A class implementing specific functionality
- **`TopPLogitsWarper`**: A class implementing specific functionality
- **`TopKLogitsWarper`**: A class implementing specific functionality
- **`TopHLogitsWarper`**: A class implementing specific functionality
- **`MinPLogitsWarper`**: A class implementing specific functionality
- **`TypicalLogitsWarper`**: A class implementing specific functionality
- **`EpsilonLogitsWarper`**: A class implementing specific functionality
- **`EtaLogitsWarper`**: A class implementing specific functionality
- **`NoRepeatNGramLogitsProcessor`**: A class implementing specific functionality
- **`EncoderNoRepeatNGramLogitsProcessor`**: A class implementing specific functionality
- **`SequenceBiasLogitsProcessor`**: A class implementing specific functionality
- **`NoBadWordsLogitsProcessor`**: A class implementing specific functionality
- **`PrefixConstrainedLogitsProcessor`**: A class implementing specific functionality
- **`HammingDiversityLogitsProcessor`**: A class implementing specific functionality
- **`ForcedBOSTokenLogitsProcessor`**: A class implementing specific functionality
- **`ForcedEOSTokenLogitsProcessor`**: A class implementing specific functionality
- **`InfNanRemoveLogitsProcessor`**: A class implementing specific functionality
- **`ExponentialDecayLengthPenalty`**: A class implementing specific functionality
- **`LogitNormalization`**: A class implementing specific functionality
- **`SuppressTokensAtBeginLogitsProcessor`**: A class implementing specific functionality
- **`SuppressTokensLogitsProcessor`**: A class implementing specific functionality
- **`WhisperTimeStampLogitsProcessor`**: A class implementing specific functionality
- **`WhisperNoSpeechDetection`**: A class implementing specific functionality
- **`ClassifierFreeGuidanceLogitsProcessor`**: A class implementing specific functionality
- **`AlternatingCodebooksLogitsProcessor`**: A class implementing specific functionality
- **`UnbatchedClassifierFreeGuidanceLogitsProcessor`**: A class implementing specific functionality
- **`BarkEosPrioritizerLogitsProcessor`**: A class implementing specific functionality
- **`WatermarkLogitsProcessor`**: A class implementing specific functionality
- **`SynthIDTextWatermarkState`**: A class implementing specific functionality
- **`SynthIDTextWatermarkLogitsProcessor`**: A class implementing specific functionality
- **`DiaClassifierFreeGuidanceLogitsProcessor`**: A class implementing specific functionality
- **`DiaEOSChannelFilterLogitsProcessor`**: A class implementing specific functionality
- **`DiaEOSDelayPatternLogitsProcessor`**: A class implementing specific functionality

### Functions Defined

This file defines the following functions:

- **`_get_ngrams()`**: Function providing specific functionality
- **`_get_generated_ngrams()`**: Function providing specific functionality
- **`_calc_banned_ngram_tokens()`**: Function providing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from src.transformers.generation.logits_process import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `src/transformers/generation/`

This location suggests it is part of the core library source code.

## Performance & Complexity

- **Lines of Code**: 3,345
- **File Size**: 157,292 bytes

For Python files, performance characteristics depend on:
- Algorithm complexity in functions
- Data structure choices
- External library dependencies
- I/O operations

Review specific functions for detailed complexity analysis.

## Security & Safety Considerations

**Potential security considerations found:**

- Potential sensitive data handling

*Note: These are potential concerns that should be reviewed in context.*

## Alternatives & Variants

This Python implementation could potentially be rewritten using:
- Different algorithmic approaches for better performance
- Alternative libraries or frameworks
- Different design patterns (OOP, functional, etc.)
- Type hints and modern Python features for better maintainability

## Testing & Usage Notes

To test this module:

1. Write unit tests covering all functions and classes
2. Use pytest or unittest framework
3. Run tests with: `pytest tests/` (if test files exist)
4. Verify code coverage with: `pytest --cov=logits_process`

## Related Files

- See `src/transformers/generation/index.md` for an index of related files in this folder
- See `src/transformers/generation/doc.md` for folder-level documentation
- See `src/transformers/generation/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`logits_process.py_kw.md`](./logits_process.py_kw.md)
- **Original source**: `../../src/transformers/generation/logits_process.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
