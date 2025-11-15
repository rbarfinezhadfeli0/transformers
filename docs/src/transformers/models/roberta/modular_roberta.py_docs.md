# Documentation for `src/transformers/models/roberta/modular_roberta.py`

## File Metadata

- **Full Path**: `src/transformers/models/roberta/modular_roberta.py`
- **File Size**: 31,709 bytes
- **File Type**: .py
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```py
# coding=utf-8
# Copyright 2018 The Google AI Language Team Authors and The HuggingFace Inc. team.
# Copyright (c) 2018, NVIDIA CORPORATION.  All rights reserved.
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
"""PyTorch RoBERTa model."""

from typing import Optional, Union

import torch
import torch.nn as nn
from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss

from ... import initialization as init
from ...activations import gelu
from ...generation import GenerationMixin
from ...modeling_outputs import (
    BaseModelOutputWithPoolingAndCrossAttentions,
    CausalLMOutputWithCrossAttentions,
    MaskedLMOutput,
    MultipleChoiceModelOutput,
    QuestionAnsweringModelOutput,
    SequenceClassifierOutput,
    TokenClassifierOutput,
)
from ...modeling_utils import PreTrainedModel
from ...processing_utils import Unpack
from ...utils import TransformersKwargs, auto_docstring, logging
from ...utils.generic import can_return_tuple
from ..bert.modeling_bert import BertCrossAttention, BertEmbeddings, BertLayer, BertModel, BertSelfAttention
from .configuration_roberta import RobertaConfig


logger = logging.get_logger(__name__)


class RobertaEmbeddings(BertEmbeddings):
    def __init__(self, config):
        super().__init__(config)

        del self.pad_token_id
        del self.position_embeddings

        self.padding_idx = config.pad_token_id
        self.position_embeddings = nn.Embedding(
            config.max_position_embeddings, config.hidden_size, padding_idx=self.padding_idx
        )

    def forward(
        self,
        input_ids: Optional[torch.LongTensor] = None,
        token_type_ids: Optional[torch.LongTensor] = None,
        position_ids: Optional[torch.LongTensor] = None,
        inputs_embeds: Optional[torch.FloatTensor] = None,
        past_key_values_length: int = 0,
    ):
        if position_ids is None:
            if input_ids is not None:
                # Create the position ids from the input token ids. Any padded tokens remain padded.
                position_ids = self.create_position_ids_from_input_ids(
                    input_ids, self.padding_idx, past_key_values_length
                )
            else:
                position_ids = self.create_position_ids_from_inputs_embeds(inputs_embeds, self.padding_idx)

        if input_ids is not None:
            input_shape = input_ids.size()
        else:
            input_shape = inputs_embeds.size()[:-1]

        batch_size, seq_length = input_shape

        # Setting the token_type_ids to the registered buffer in constructor where it is all zeros, which usually occurs
        # when its auto-generated, registered buffer helps users when tracing the model without passing token_type_ids, solves
        # issue #5664
        if token_type_ids is None:
            if hasattr(self, "token_type_ids"):
                # NOTE: We assume either pos ids to have bsz == 1 (broadcastable) or bsz == effective bsz (input_shape[0])
                buffered_token_type_ids = self.token_type_ids.expand(position_ids.shape[0], -1)
                buffered_token_type_ids = torch.gather(buffered_token_type_ids, dim=1, index=position_ids)
                token_type_ids = buffered_token_type_ids.expand(batch_size, seq_length)
            else:
                token_type_ids = torch.zeros(input_shape, dtype=torch.long, device=self.position_ids.device)

        if inputs_embeds is None:
            inputs_embeds = self.word_embeddings(input_ids)
        token_type_embeddings = self.token_type_embeddings(token_type_ids)
        embeddings = inputs_embeds + token_type_embeddings

        position_embeddings = self.position_embeddings(position_ids)
        embeddings = embeddings + position_embeddings

        embeddings = self.LayerNorm(embeddings)
        embeddings = self.dropout(embeddings)
        return embeddings

    @staticmethod
    def create_position_ids_from_inputs_embeds(inputs_embeds, padding_idx):
        """
        We are provided embeddings directly. We cannot infer which are padded so just generate sequential position ids.

        Args:
            inputs_embeds: torch.Tensor

        Returns: torch.Tensor
        """
        input_shape = inputs_embeds.size()[:-1]
        sequence_length = input_shape[1]

        position_ids = torch.arange(
            padding_idx + 1, sequence_length + padding_idx + 1, dtype=torch.long, device=inputs_embeds.device
        )
        return position_ids.unsqueeze(0).expand(input_shape)

    @staticmethod
    def create_position_ids_from_input_ids(input_ids, padding_idx, past_key_values_length=0):
        """
        Replace non-padding symbols with their position numbers. Position numbers begin at padding_idx+1. Padding symbols
        are ignored. This is modified from fairseq's `utils.make_positions`.

        Args:
            x: torch.Tensor x:

        Returns: torch.Tensor
        """
        # The series of casts and type-conversions here are carefully balanced to both work with ONNX export and XLA.
        mask = input_ids.ne(padding_idx).int()
        incremental_indices = (torch.cumsum(mask, dim=1).type_as(mask) + past_key_values_length) * mask
        return incremental_indices.long() + padding_idx


class RobertaSelfAttention(BertSelfAttention):
    pass


class RobertaCrossAttention(BertCrossAttention):
    pass


class RobertaLayer(BertLayer):
    pass


@auto_docstring
class RobertaPreTrainedModel(PreTrainedModel):
    config_class = RobertaConfig
    base_model_prefix = "roberta"
    supports_gradient_checkpointing = True
    _supports_flash_attn = True
    _supports_sdpa = True
    _supports_flex_attn = True
    _supports_attention_backend = True
    _can_record_outputs = {
        "hidden_states": RobertaLayer,
        "attentions": RobertaSelfAttention,
        "cross_attentions": RobertaCrossAttention,
    }

    @torch.no_grad()
    def _init_weights(self, module):
        """Initialize the weights"""
        super()._init_weights(module)
        if isinstance(module, RobertaLMHead):
            init.zeros_(module.bias)


class RobertaModel(BertModel):
    def __init__(self, config, add_pooling_layer=True):
        super().__init__(self, config)


@auto_docstring(
    custom_intro="""
    RoBERTa Model with a `language modeling` head on top for CLM fine-tuning.
    """
)
class RobertaForCausalLM(RobertaPreTrainedModel, GenerationMixin):
    _tied_weights_keys = {
        "lm_head.decoder.weight": "roberta.embeddings.word_embeddings.weight",
        "lm_head.decoder.bias": "lm_head.bias",
    }

    def __init__(self, config):
        super().__init__(config)

        if not config.is_decoder:
            logger.warning("If you want to use `RobertaLMHeadModel` as a standalone, add `is_decoder=True.`")

        self.roberta = RobertaModel(config, add_pooling_layer=False)
        self.lm_head = RobertaLMHead(config)
```

*Note: Showing first 200 lines of 774 total lines. See original file for complete content.*

## High-Level Overview

This file `modular_roberta.py` is located at `src/transformers/models/roberta` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `from typing import Optional, Union`
- `import torch`
- `import torch.nn`
- `from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss`
- `from ... import initialization as init`
- `from ...activations import gelu`
- `from ...generation import GenerationMixin`
- `from ...modeling_outputs import (`
- `from ...modeling_utils import PreTrainedModel`
- `from ...processing_utils import Unpack`
- `from ...utils import TransformersKwargs, auto_docstring, logging`
- `from ...utils.generic import can_return_tuple`
- `from ..bert.modeling_bert import BertCrossAttention, BertEmbeddings, BertLayer, BertModel, BertSelfAttention`
- `from .configuration_roberta import RobertaConfig`

These imports indicate dependencies on other modules and libraries.

### Classes Defined

This file defines the following classes:

- **`RobertaEmbeddings`**: A class implementing specific functionality
- **`RobertaSelfAttention`**: A class implementing specific functionality
- **`RobertaCrossAttention`**: A class implementing specific functionality
- **`RobertaLayer`**: A class implementing specific functionality
- **`RobertaPreTrainedModel`**: A class implementing specific functionality
- **`RobertaModel`**: A class implementing specific functionality
- **`RobertaForCausalLM`**: A class implementing specific functionality
- **`RobertaForMaskedLM`**: A class implementing specific functionality
- **`RobertaLMHead`**: A class implementing specific functionality
- **`RobertaForSequenceClassification`**: A class implementing specific functionality
- **`RobertaForMultipleChoice`**: A class implementing specific functionality
- **`RobertaForTokenClassification`**: A class implementing specific functionality
- **`RobertaClassificationHead`**: A class implementing specific functionality
- **`RobertaForQuestionAnswering`**: A class implementing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from src.transformers.models.roberta.modular_roberta import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `src/transformers/models/roberta/`

This location suggests it is part of the core library source code.

## Performance & Complexity

- **Lines of Code**: 774
- **File Size**: 31,709 bytes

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
4. Verify code coverage with: `pytest --cov=modular_roberta`

## Related Files

- See `src/transformers/models/roberta/index.md` for an index of related files in this folder
- See `src/transformers/models/roberta/doc.md` for folder-level documentation
- See `src/transformers/models/roberta/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`modular_roberta.py_kw.md`](./modular_roberta.py_kw.md)
- **Original source**: `../../src/transformers/models/roberta/modular_roberta.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
