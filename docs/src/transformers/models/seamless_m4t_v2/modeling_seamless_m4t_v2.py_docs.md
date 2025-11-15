# Documentation for `src/transformers/models/seamless_m4t_v2/modeling_seamless_m4t_v2.py`

## File Metadata

- **Full Path**: `src/transformers/models/seamless_m4t_v2/modeling_seamless_m4t_v2.py`
- **File Size**: 203,194 bytes
- **File Type**: .py
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```py
# coding=utf-8
# Copyright 2023 The HuggingFace Inc. team. All rights reserved.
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
"""PyTorch SeamlessM4Tv2 model."""

import copy
import math
from dataclasses import dataclass
from typing import Optional, Union

import torch
from torch import Tensor, nn
from torch.nn import CrossEntropyLoss

from ... import initialization as init
from ...activations import ACT2FN
from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache
from ...generation import GenerationMixin
from ...integrations.deepspeed import is_deepspeed_zero3_enabled
from ...integrations.fsdp import is_fsdp_managed_module
from ...modeling_attn_mask_utils import _prepare_4d_attention_mask, _prepare_4d_causal_attention_mask
from ...modeling_layers import GradientCheckpointingLayer
from ...modeling_outputs import (
    BaseModelOutput,
    BaseModelOutputWithPastAndCrossAttentions,
    Seq2SeqLMOutput,
    Seq2SeqModelOutput,
    Wav2Vec2BaseModelOutput,
)
from ...modeling_utils import PreTrainedModel
from ...utils import ModelOutput, auto_docstring, logging
from .configuration_seamless_m4t_v2 import SeamlessM4Tv2Config


logger = logging.get_logger(__name__)

SEAMLESS_M4T_V2_COMMON_CUSTOM_ARGS = r"""
    input_features (`torch.FloatTensor` of shape `(batch_size, sequence_length, num_banks)`):
        Input audio features. This should be returned by the [`SeamlessM4TFeatureExtractor`] class or the
        [`SeamlessM4TProcessor`] class. See [`SeamlessM4TFeatureExtractor.__call__`] for details.
    decoder_input_ids (`torch.LongTensor` of shape `(batch_size, target_sequence_length)`, *optional*):
        Indices of decoder input sequence tokens in the vocabulary.

        Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and
        [`PreTrainedTokenizer.__call__`] for details.

        [What are decoder input IDs?](../glossary#decoder-input-ids)

        Bart uses the `eos_token_id` as the starting token for `decoder_input_ids` generation. If `past_key_values`
        is used, optionally only the last `decoder_input_ids` have to be input (see `past_key_values`).

        For translation and summarization training, `decoder_input_ids` should be provided. If no
        `decoder_input_ids` is provided, the model will create this tensor by shifting the `input_ids` to the right
        for denoising pre-training following the paper.
    decoder_attention_mask (`torch.LongTensor` of shape `(batch_size, target_sequence_length)`, *optional*):
        Default behavior: generate a tensor that ignores pad tokens in `decoder_input_ids`. Causal mask will also
        be used by default.

        If you want to change padding behavior, you should read [`modeling_bart._prepare_decoder_attention_mask`]
        and modify to your needs. See diagram 1 in [the paper](https://huggingface.co/papers/1910.13461) for more
        information on the default strategy.
    inputs_embeds (`torch.FloatTensor` of shape`(batch_size, sequence_length, hidden_size)`, *optional*):
        Optionally, instead of passing `input_ids` you can choose to directly pass an embedded representation. This
        is useful if you want more control over how to convert `input_ids` indices into associated vectors than the
        model's internal embedding lookup matrix.
"""


@dataclass
@auto_docstring(
    custom_intro="""
    Class defining the generated outputs from [`SeamlessM4Tv2Model`], [`SeamlessM4Tv2ForTextToText`],
    [`SeamlessM4Tv2ForTextToSpeech`], [`SeamlessM4Tv2ForSpeechToSpeech`] and [`SeamlessM4Tv2ForTextToSpeech`].
    """
)
# Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TGenerationOutput with SeamlessM4T->SeamlessM4Tv2
class SeamlessM4Tv2GenerationOutput(ModelOutput):
    r"""
    waveform (`torch.FloatTensor` of shape `(batch_size, sequence_length)`):
        The final audio waveform predicted by the model.
    waveform_lengths (`torch.IntTensor` of shape `(batch_size,)`, *optional*):
        The length in samples of each element in the `waveform` batch.
    sequences (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):
        The generated translated sequences. This is the output of the text-to-text or the speech-to-text models.
        The second dimension (sequence_length) is either equal to `max_length` or shorter if all batches finished
        early due to the `eos_token_id`.
    unit_sequences (`torch.LongTensor` of shape `(batch_size, unit_sequence_length)`, *optional*):
        The generated translated unit sequences. This is the output of the text-to-units model. The second
        dimension (unit_sequence_length) is either equal to `t2u_max_length` or shorter if all batches finished
        early due to the `t2u_eos_token_id`.
    """

    waveform: Optional[torch.FloatTensor] = None
    waveform_lengths: Optional[torch.IntTensor] = None
    sequences: Optional[tuple[torch.FloatTensor]] = None
    unit_sequences: Optional[tuple[torch.FloatTensor]] = None


@dataclass
@auto_docstring(
    custom_intro="""
    Class defining the outputs from [`SeamlessM4Tv2TextToUnitDecoder`].
    """
)
class SeamlessM4Tv2TextToUnitDecoderOutput(ModelOutput):
    r"""
    padding_mask (`torch.Tensor` of shape `(batch_size, sequence_length)`, *optional*):
        Indicates which inputs are to be ignored due to padding, where elements are either 1 for *not masked* or 0
        for *masked*
    """

    last_hidden_state: Optional[torch.FloatTensor] = None
    hidden_states: Optional[tuple[torch.FloatTensor]] = None
    attentions: Optional[tuple[torch.FloatTensor]] = None
    padding_mask: Optional[torch.Tensor] = None


@dataclass
@auto_docstring(
    custom_intro="""
    Class defining the outputs from [`SeamlessM4Tv2TextToUnitForConditionalGeneration`] and
        [`SeamlessM4Tv2TextToUnitModel`].
    """
)
class SeamlessM4Tv2TextToUnitOutput(ModelOutput):
    r"""
    last_hidden_state (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):
        Sequence of hidden-states at the output of the last layer of the decoder of the model.

        If `past_key_values` is used only the last hidden-state of the sequences of shape `(batch_size, 1,
        hidden_size)` is output.
    padding_mask (`torch.Tensor` of shape `(batch_size, sequence_length)`, *optional*):
        Indicates which inputs are to be ignored due to padding, where elements are either 1 for *not masked* or 0
        for *masked*
    loss (`torch.FloatTensor` of shape `(1,)`, *optional*, returned when `labels` is provided):
        Language modeling loss.
    """

    last_hidden_state: Optional[torch.FloatTensor] = None
    padding_mask: Optional[torch.Tensor] = None
    decoder_hidden_states: Optional[tuple[torch.FloatTensor]] = None
    decoder_attentions: Optional[tuple[torch.FloatTensor]] = None
    encoder_last_hidden_state: Optional[torch.FloatTensor] = None
    encoder_hidden_states: Optional[tuple[torch.FloatTensor]] = None
    encoder_attentions: Optional[tuple[torch.FloatTensor]] = None
    loss: Optional[torch.FloatTensor] = None


############ UTILS ################


# Copied from transformers.models.bart.modeling_bart.shift_tokens_right
def shift_tokens_right(input_ids: torch.Tensor, pad_token_id: int, decoder_start_token_id: int):
    """
    Shift input ids one token to the right.
    """
    shifted_input_ids = input_ids.new_zeros(input_ids.shape)
    shifted_input_ids[:, 1:] = input_ids[:, :-1].clone()
    shifted_input_ids[:, 0] = decoder_start_token_id

    if pad_token_id is None:
        raise ValueError("self.model.config.pad_token_id has to be defined.")
    # replace possible -100 values in labels by `pad_token_id`
    shifted_input_ids.masked_fill_(shifted_input_ids == -100, pad_token_id)

    return shifted_input_ids


def _compute_new_attention_mask(hidden_states: torch.Tensor, seq_lens: torch.Tensor):
    """
    Computes an attention mask of the form `(batch, seq_len)` with an attention for each element in the batch that
    stops at the corresponding element in `seq_lens`.

    Args:
        hidden_states (`torch.FloatTensor` of shape `(batch, seq_len, *)`):
            The sequences to mask, where `*` is any number of sequence-specific dimensions including none.
        seq_lens (`torch.Tensor` of shape `(batch)`:
            Each element represents the length of the sequence at the same index in `hidden_states`

    Returns:
        `torch.FloatTensor`: The float attention mask of shape `(batch, seq_len)`
    """
    batch_size, mask_seq_len = hidden_states.shape[:2]

    indices = torch.arange(mask_seq_len, device=seq_lens.device).expand(batch_size, -1)

    bool_mask = indices >= seq_lens.unsqueeze(1).expand(-1, mask_seq_len)

    mask = hidden_states.new_ones((batch_size, mask_seq_len))
```

*Note: Showing first 200 lines of 4343 total lines. See original file for complete content.*

## High-Level Overview

This file `modeling_seamless_m4t_v2.py` is located at `src/transformers/models/seamless_m4t_v2` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import copy`
- `import math`
- `from dataclasses import dataclass`
- `from typing import Optional, Union`
- `import torch`
- `from torch import Tensor, nn`
- `from torch.nn import CrossEntropyLoss`
- `from ... import initialization as init`
- `from ...activations import ACT2FN`
- `from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache`
- `from ...generation import GenerationMixin`
- `from ...integrations.deepspeed import is_deepspeed_zero3_enabled`
- `from ...integrations.fsdp import is_fsdp_managed_module`
- `from ...modeling_attn_mask_utils import _prepare_4d_attention_mask, _prepare_4d_causal_attention_mask`
- `from ...modeling_layers import GradientCheckpointingLayer`
- `from ...modeling_outputs import (`
- `from ...modeling_utils import PreTrainedModel`
- `from ...utils import ModelOutput, auto_docstring, logging`
- `from .configuration_seamless_m4t_v2 import SeamlessM4Tv2Config`

These imports indicate dependencies on other modules and libraries.

### Classes Defined

This file defines the following classes:

- **`SeamlessM4Tv2GenerationOutput`**: A class implementing specific functionality
- **`SeamlessM4Tv2TextToUnitDecoderOutput`**: A class implementing specific functionality
- **`SeamlessM4Tv2TextToUnitOutput`**: A class implementing specific functionality
- **`SeamlessM4Tv2ConformerFeatureProjection`**: A class implementing specific functionality
- **`SeamlessM4Tv2ConformerFeedForward`**: A class implementing specific functionality
- **`SeamlessM4Tv2ConformerConvolutionModule`**: A class implementing specific functionality
- **`SeamlessM4Tv2ConformerSelfAttention`**: A class implementing specific functionality
- **`SeamlessM4Tv2ConformerEncoderLayer`**: A class implementing specific functionality
- **`SeamlessM4Tv2ConformerEncoder`**: A class implementing specific functionality
- **`SeamlessM4Tv2ConformerAdapterLayer`**: A class implementing specific functionality
- **`SeamlessM4Tv2ConformerAdapter`**: A class implementing specific functionality
- **`SeamlessM4Tv2ScaledWordEmbedding`**: A class implementing specific functionality
- **`SeamlessM4Tv2SinusoidalPositionalEmbedding`**: A class implementing specific functionality
- **`SeamlessM4Tv2Attention`**: A class implementing specific functionality
- **`SeamlessM4Tv2FeedForwardNetwork`**: A class implementing specific functionality
- **`SeamlessM4Tv2EncoderLayer`**: A class implementing specific functionality
- **`SeamlessM4Tv2DecoderLayer`**: A class implementing specific functionality
- **`SeamlessM4Tv2TextToUnitDecoderLayer`**: A class implementing specific functionality
- **`SeamlessM4Tv2PreTrainedModel`**: A class implementing specific functionality
- **`SeamlessM4Tv2SpeechEncoder`**: A class implementing specific functionality
- **`SeamlessM4Tv2Encoder`**: A class implementing specific functionality
- **`SeamlessM4Tv2Decoder`**: A class implementing specific functionality
- **`SeamlessM4Tv2TextToUnitDecoder`**: A class implementing specific functionality
- **`SeamlessM4Tv2TextToUnitModel`**: A class implementing specific functionality
- **`SeamlessM4Tv2TextToUnitForConditionalGeneration`**: A class implementing specific functionality
- **`HifiGanResidualBlock`**: A class implementing specific functionality
- **`SeamlessM4Tv2VariancePredictor`**: A class implementing specific functionality
- **`SeamlessM4Tv2HifiGan`**: A class implementing specific functionality
- **`SeamlessM4Tv2CodeHifiGan`**: A class implementing specific functionality
- **`SeamlessM4Tv2ForTextToText`**: A class implementing specific functionality
- **`SeamlessM4Tv2ForSpeechToText`**: A class implementing specific functionality
- **`SeamlessM4Tv2ForTextToSpeech`**: A class implementing specific functionality
- **`SeamlessM4Tv2ForSpeechToSpeech`**: A class implementing specific functionality
- **`SeamlessM4Tv2Model`**: A class implementing specific functionality

### Functions Defined

This file defines the following functions:

- **`shift_tokens_right()`**: Function providing specific functionality
- **`_compute_new_attention_mask()`**: Function providing specific functionality
- **`format_speech_generation_kwargs()`**: Function providing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from src.transformers.models.seamless_m4t_v2.modeling_seamless_m4t_v2 import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `src/transformers/models/seamless_m4t_v2/`

This location suggests it is part of the core library source code.

## Performance & Complexity

- **Lines of Code**: 4,343
- **File Size**: 203,194 bytes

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
4. Verify code coverage with: `pytest --cov=modeling_seamless_m4t_v2`

## Related Files

- See `src/transformers/models/seamless_m4t_v2/index.md` for an index of related files in this folder
- See `src/transformers/models/seamless_m4t_v2/doc.md` for folder-level documentation
- See `src/transformers/models/seamless_m4t_v2/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`modeling_seamless_m4t_v2.py_kw.md`](./modeling_seamless_m4t_v2.py_kw.md)
- **Original source**: `../../src/transformers/models/seamless_m4t_v2/modeling_seamless_m4t_v2.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
