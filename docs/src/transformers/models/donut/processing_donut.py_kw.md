# Keywords: processing_donut.py

**File**: `src/transformers/models/donut/processing_donut.py`
**Keywords extracted**: 47

---

## Keyword Index

### `AutoImageProcessor`

Occurrences: 2

Context: ...l mode, this method forwards all its arguments to AutoImageProcessor's         [`~AutoImageProcessor.__call__`] and re...

[View in documentation](processing_donut.py_docs.md)

### `DonutImageProcessor`

Occurrences: 3

Context: ...utProcessor`] offers all the functionalities of [`DonutImageProcessor`] and     [`XLMRobertaTokenizer`/`XLMRobertaToken...

[View in documentation](processing_donut.py_docs.md)

### `DonutProcessor`

Occurrences: 6

Context: ...}   logger = logging.get_logger(__name__)   class DonutProcessor(ProcessorMixin):     r"""     Constructs a Donut ...

[View in documentation](processing_donut.py_docs.md)

### `DonutProcessorKwargs`

Occurrences: 3

Context: ...t, TextInput from ...utils import logging   class DonutProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](processing_donut.py_docs.md)

### `DonutTokenizer`

Occurrences: 2

Context: ...essor`] this method forwards all its arguments to DonutTokenizer's         [`~DonutTokenizer.__call__`]. Please re...

[View in documentation](processing_donut.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_donut.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...mport Optional, Union  from ...image_utils import ImageInput from ...processing_utils import ProcessingKwargs,...

[View in documentation](processing_donut.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...lass for Donut. """  import re from typing import Optional, Union  from ...image_utils import ImageInput fro...

[View in documentation](processing_donut.py_docs.md)

### `PreTokenizedInput`

Occurrences: 2

Context: ...in, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import logging   class D...

[View in documentation](processing_donut.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...import ImageInput from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_util...

[View in documentation](processing_donut.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import Pr...

[View in documentation](processing_donut.py_docs.md)

### `TextInput`

Occurrences: 2

Context: ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import logging   class DonutProcess...

[View in documentation](processing_donut.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...mages is None and text is None:             raise ValueError("You need to specify either an `images` or `text`...

[View in documentation](processing_donut.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...RobertaTokenizerFast`]. See the [`~DonutProcessor.__call__`] and     [`~DonutProcessor.decode`] for more inf...

[View in documentation](processing_donut.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...e tokenizer is a required input.     """      def __init__(self, image_processor=None, tokenizer=None, **kwa...

[View in documentation](processing_donut.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...         output_kwargs["text_kwargs"].setdefault("add_special_tokens", False)             encodings = self.tokenizer(t...

[View in documentation](processing_donut.py_docs.md)

### `added_vocab`

Occurrences: 8

Context: ...ef token2json(self, tokens, is_inner_value=False, added_vocab=None):         """         Convert a (generated) ...

[View in documentation](processing_donut.py_docs.md)

### `as_target_processor`

Occurrences: 1

Context: ... If used in the context         [`~DonutProcessor.as_target_processor`] this method forwards all its arguments to Donut...

[View in documentation](processing_donut.py_docs.md)

### `end_token`

Occurrences: 7

Context: ...        key_escaped = re.escape(key)              end_token = re.search(rf"</s_{key_escaped}>", tokens, re.IG...

[View in documentation](processing_donut.py_docs.md)

### `end_token_escaped`

Occurrences: 2

Context: ..._escaped = re.escape(start_token)                 end_token_escaped = re.escape(end_token)                 content = ...

[View in documentation](processing_donut.py_docs.md)

### `get_added_vocab`

Occurrences: 1

Context: ...is None:             added_vocab = self.tokenizer.get_added_vocab()          output = {}          while tokens:    ...

[View in documentation](processing_donut.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...tal=False):     _defaults = {}   logger = logging.get_logger(__name__)   class DonutProcessor(ProcessorMixin):...

[View in documentation](processing_donut.py_docs.md)

### `image_processor`

Occurrences: 5

Context: ...decode`] for more information.      Args:         image_processor ([`DonutImageProcessor`], *optional*):           ...

[View in documentation](processing_donut.py_docs.md)

### `image_processor_input_names`

Occurrences: 2

Context: ...property     def model_input_names(self):         image_processor_input_names = self.image_processor.model_input_names         ...

[View in documentation](processing_donut.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...rt re from typing import Optional, Union  from ...image_utils import ImageInput from ...processing_utils import...

[View in documentation](processing_donut.py_docs.md)

### `images_kwargs`

Occurrences: 1

Context: ...s = self.image_processor(images, **output_kwargs["images_kwargs"])         if text is not None:             if im...

[View in documentation](processing_donut.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )          if imag...

[View in documentation](processing_donut.py_docs.md)

### `input_ids`

Occurrences: 4

Context: ...  else:             inputs["labels"] = encodings["input_ids"]  # for BC             inputs["input_ids"] = enc...

[View in documentation](processing_donut.py_docs.md)

### `is_inner_value`

Occurrences: 5

Context: ...ds", "labels"])      def token2json(self, tokens, is_inner_value=False, added_vocab=None):         """         Con...

[View in documentation](processing_donut.py_docs.md)

### `key_escaped`

Occurrences: 2

Context: ...= start_token[len("<s_") : -len(">")]             key_escaped = re.escape(key)              end_token = re.sear...

[View in documentation](processing_donut.py_docs.md)

### `logging`

Occurrences: 2

Context: ...PreTokenizedInput, TextInput from ...utils import logging   class DonutProcessorKwargs(ProcessingKwargs, to...

[View in documentation](processing_donut.py_docs.md)

### `model_input_names`

Occurrences: 2

Context: ...             return inputs      @property     def model_input_names(self):         image_processor_input_names = self...

[View in documentation](processing_donut.py_docs.md)

### `output_kwargs`

Occurrences: 4

Context: ...n `images` or `text` input to process.")          output_kwargs = self._merge_kwargs(             DonutProcessorK...

[View in documentation](processing_donut.py_docs.md)

### `potential_start`

Occurrences: 3

Context: ... risk, so do it manually in two parts             potential_start = re.search(r"<s_", tokens, re.IGNORECASE)       ...

[View in documentation](processing_donut.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...on  from ...image_utils import ImageInput from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack f...

[View in documentation](processing_donut.py_docs.md)

### `start_token`

Occurrences: 8

Context: ..._start is None:                 break             start_token = tokens[potential_start.start() :]             i...

[View in documentation](processing_donut.py_docs.md)

### `start_token_escaped`

Occurrences: 2

Context: ...    end_token = end_token.group()                 start_token_escaped = re.escape(start_token)                 end_toke...

[View in documentation](processing_donut.py_docs.md)

### `text_kwargs`

Occurrences: 2

Context: ...mages is not None:                 output_kwargs["text_kwargs"].setdefault("add_special_tokens", False)        ...

[View in documentation](processing_donut.py_docs.md)

### `text_sequence`

Occurrences: 1

Context: ...e:             return [] if is_inner_value else {"text_sequence": tokens}   __all__ = ["DonutProcessor"] ...

[View in documentation](processing_donut.py_docs.md)

### `token2json`

Occurrences: 3

Context: ...r_input_names + ["input_ids", "labels"])      def token2json(self, tokens, is_inner_value=False, added_vocab=N...

[View in documentation](processing_donut.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ... ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils...

[View in documentation](processing_donut.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...gs(             DonutProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_donut.py_docs.md)

### `typing`

Occurrences: 1

Context: ..."" Processor class for Donut. """  import re from typing import Optional, Union  from ...image_utils impor...

[View in documentation](processing_donut.py_docs.md)

