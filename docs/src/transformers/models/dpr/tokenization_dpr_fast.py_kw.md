# Keywords: tokenization_dpr_fast.py

**File**: `src/transformers/models/dpr/tokenization_dpr_fast.py`
**Keywords extracted**: 86

---

## Keyword Index

### `BatchEncoding`

Occurrences: 3

Context: ...al, Union  from ...tokenization_utils_base import BatchEncoding from ...utils import TensorType, add_end_docstrin...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `BertTokenizerFast`

Occurrences: 10

Context: ...logging from ..bert.tokenization_bert_fast import BertTokenizerFast from .tokenization_dpr import DPRContextEncoderTo...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `CustomDPRReaderTokenizerMixin`

Occurrences: 2

Context: ...art_docstrings(CUSTOM_DPR_READER_DOCSTRING) class CustomDPRReaderTokenizerMixin:     def __call__(         self,         question...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `DPRContextEncoderTokenizer`

Occurrences: 2

Context: ...t BertTokenizerFast from .tokenization_dpr import DPRContextEncoderTokenizer, DPRQuestionEncoderTokenizer, DPRReaderTokenizer ...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `DPRContextEncoderTokenizerFast`

Occurrences: 3

Context: ...txt", "tokenizer_file": "tokenizer.json"}   class DPRContextEncoderTokenizerFast(BertTokenizerFast):     r"""     Construct a "fas...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `DPRQuestionEncoderTokenizerFast`

Occurrences: 3

Context: ...enizer_class = DPRContextEncoderTokenizer   class DPRQuestionEncoderTokenizerFast(BertTokenizerFast):     r"""     Constructs a "fa...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `DPRReader`

Occurrences: 5

Context: ...esponds to the output of the QA classifier of the DPRReader.             - **doc_id**: `int` the id of the pa...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `DPRReaderTokenizerFast`

Occurrences: 3

Context: ...end_docstrings(CUSTOM_DPR_READER_DOCSTRING) class DPRReaderTokenizerFast(CustomDPRReaderTokenizerMixin, BertTokenizerFast)...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `HuggingFace`

Occurrences: 4

Context: ...# coding=utf-8 # Copyright 2018 The HuggingFace Inc. team, The Hugging Face Team. # # Licensed un...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...or DPR."""  import collections from typing import Optional, Union  from ...tokenization_utils_base import Ba...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `PaddingStrategy`

Occurrences: 1

Context: ...sages.         padding (`bool`, `str` or [`~utils.PaddingStrategy`], *optional*, defaults to `False`):             ...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ble values are:                  - `'pt'`: Return PyTorch `torch.Tensor` objects.                 - `'np'`:...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `TensorType`

Occurrences: 3

Context: ...ls_base import BatchEncoding from ...utils import TensorType, add_end_docstrings, add_start_docstrings, loggin...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `TruncationStrategy`

Occurrences: 1

Context: ...tion (`bool`, `str` or [`~tokenization_utils_base.TruncationStrategy`], *optional*, defaults to `False`):             ...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `__call__`

Occurrences: 5

Context: ...ING) class CustomDPRReaderTokenizerMixin:     def __call__(         self,         questions,         titles:...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `_get_best_spans`

Occurrences: 2

Context: ... len(sequence_ids)              best_spans = self._get_best_spans(                 start_logits=start_logits[doc_id...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `add_end_docstrings`

Occurrences: 2

Context: ...rt BatchEncoding from ...utils import TensorType, add_end_docstrings, add_start_docstrings, logging from ..bert.tokeni...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...]         encoded_texts = super().__call__(texts, add_special_tokens=False, padding=False, truncation=False)["input_id...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `add_start_docstrings`

Occurrences: 2

Context: ...m ...utils import TensorType, add_end_docstrings, add_start_docstrings, logging from ..bert.tokenization_bert_fast impor...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `answer_length`

Occurrences: 2

Context: ...score in enumerate(start_logits):             for answer_length, end_score in enumerate(end_logits[start_index : ...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `attention_mask`

Occurrences: 6

Context: ...ist of token ids to be fed to a model.         - `attention_mask`: List of indices specifying which tokens should ...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `best_spans`

Occurrences: 2

Context: ...    sequence_len = len(sequence_ids)              best_spans = self._get_best_spans(                 start_log...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `chosen_span_intervals`

Occurrences: 5

Context: ...scores, key=lambda x: x[1], reverse=True)         chosen_span_intervals = []         for (start_index, end_index), score ...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `collections`

Occurrences: 3

Context: ...ense. """Tokenization classes for DPR."""  import collections from typing import Optional, Union  from ...token...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `decode_best_spans`

Occurrences: 3

Context: ... input strings and other information to give to `.decode_best_spans`.     It converts the strings of a question and d...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `do_not_pad`

Occurrences: 1

Context: ...ument is not provided.             - `False` or `'do_not_pad'` (default): No padding (i.e., can output a batch...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `do_not_truncate`

Occurrences: 1

Context: ...of pairs) is provided.             - `False` or `'do_not_truncate'` (default): No truncation (i.e., can output batc...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `doc_id`

Occurrences: 11

Context: ...anPrediction", ["span_score", "relevance_score", "doc_id", "start_index", "end_index", "text"] )  DPRReade...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `encoded_inputs`

Occurrences: 7

Context: ...ing=False, truncation=False)["input_ids"]         encoded_inputs = {             "input_ids": [                 (e...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `encoded_question_and_title`

Occurrences: 3

Context: ...s = {             "input_ids": [                 (encoded_question_and_title + encoded_text)[:max_length]                 if m...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `encoded_question_and_titles`

Occurrences: 2

Context: ...titles and {len(texts)} texts."         )         encoded_question_and_titles = super().__call__(questions, titles, padding=Fal...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `encoded_text`

Occurrences: 3

Context: ...: [                 (encoded_question_and_title + encoded_text)[:max_length]                 if max_length is no...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `encoded_texts`

Occurrences: 2

Context: ...ing=False, truncation=False)["input_ids"]         encoded_texts = super().__call__(texts, add_special_tokens=Fals...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `end_index`

Occurrences: 15

Context: ...re", "relevance_score", "doc_id", "start_index", "end_index", "text"] )  DPRReaderOutput = collections.namedt...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `end_logits`

Occurrences: 7

Context: ...s.namedtuple("DPRReaderOutput", ["start_logits", "end_logits", "relevance_logits"])   CUSTOM_DPR_READER_DOCSTR...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `end_score`

Occurrences: 2

Context: ...ate(start_logits):             for answer_length, end_score in enumerate(end_logits[start_index : start_index...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...nizer          >>> tokenizer = DPRReaderTokenizer.from_pretrained("facebook/dpr-reader-single-nq-base")         >>>...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...rTokenizer, DPRReaderTokenizer   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vo...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `input_id`

Occurrences: 2

Context: ...ids"]:                 attention_mask.append([int(input_id != self.pad_token_id) for input_id in input_ids])...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `input_ids`

Occurrences: 12

Context: ...sing the tokenizer and vocabulary. The resulting `input_ids` is a matrix of size `(n_passages, sequence_lengt...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `longest_first`

Occurrences: 1

Context: ... the following values:              - `True` or `'longest_first'`: Truncate to a maximum length specified with th...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `max_answer_length`

Occurrences: 8

Context: ...eaderOutput,         num_spans: int = 16,         max_answer_length: int = 64,         num_spans_per_passage: int = 4...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `max_length`

Occurrences: 15

Context: ...uence               if provided).             - `'max_length'`: Pad to a maximum length specified with the arg...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]     slow_tokeni...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `n_passages`

Occurrences: 6

Context: .... The resulting `input_ids` is a matrix of size `(n_passages, sequence_length)`     with the format:      [CLS...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `nbest_spans_predictions`

Occurrences: 4

Context: ...e=True, key=relevance_logits.__getitem__)         nbest_spans_predictions: list[DPRReaderOutput] = []         for doc_id in...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `num_spans`

Occurrences: 3

Context: ...,         reader_output: DPRReaderOutput,         num_spans: int = 16,         max_answer_length: int = 64,  ...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `num_spans_per_passage`

Occurrences: 2

Context: ... 16,         max_answer_length: int = 64,         num_spans_per_passage: int = 4,     ) -> list[DPRSpanPrediction]:      ...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `only_first`

Occurrences: 1

Context: ...           of pairs) is provided.             - `'only_first'`: Truncate to a maximum length specified with th...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `only_second`

Occurrences: 1

Context: ...or a batch of pairs) is provided.             - `'only_second'`: Truncate to a maximum length specified with th...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...      attention_mask.append([int(input_id != self.pad_token_id) for input_id in input_ids])             encoded_...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `passage_offset`

Occurrences: 5

Context: ...n is at the beginning of the sequence             passage_offset = sequence_ids.index(self.sep_token_id, 2) + 1  #...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `predicted_spans`

Occurrences: 2

Context: ...>>> outputs = model(**encoded_inputs)         >>> predicted_spans = tokenizer.decode_best_spans(encoded_inputs, out...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `prev_end_index`

Occurrences: 3

Context: ...               start_index <= prev_start_index <= prev_end_index <= end_index                 or prev_start_index ...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `prev_start_index`

Occurrences: 3

Context: ...           if any(                 start_index <= prev_start_index <= prev_end_index <= end_index                 or...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `reader_input`

Occurrences: 2

Context: ...     def decode_best_spans(         self,         reader_input: BatchEncoding,         reader_output: DPRReaderO...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `reader_output`

Occurrences: 2

Context: ...elf,         reader_input: BatchEncoding,         reader_output: DPRReaderOutput,         num_spans: int = 16,   ...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `relevance_logits`

Occurrences: 5

Context: ...DPRReaderOutput", ["start_logits", "end_logits", "relevance_logits"])   CUSTOM_DPR_READER_DOCSTRING = r"""     Retur...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `relevance_score`

Occurrences: 4

Context: ...edtuple(     "DPRSpanPrediction", ["span_score", "relevance_score", "doc_id", "start_index", "end_index", "text"] )...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `return_attention_mask`

Occurrences: 7

Context: ...'np'`: Return Numpy `np.ndarray` objects.         return_attention_mask (`bool`, *optional*):             Whether or not ...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `return_outputs`

Occurrences: 1

Context: ...    specific tokenizer's default, defined by the `return_outputs` attribute.              [What are attention mask...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `return_tensors`

Occurrences: 9

Context: ... to a maximum length will be deactivated.         return_tensors (`str` or [`~utils.TensorType`], *optional*):    ...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `sep_token_id`

Occurrences: 1

Context: ...         passage_offset = sequence_ids.index(self.sep_token_id, 2) + 1  # second sep id             if sequence_...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `sequence_ids`

Occurrences: 6

Context: ...[]         for doc_id in sorted_docs:             sequence_ids = list(input_ids[doc_id])             # assuming ...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `sequence_len`

Occurrences: 4

Context: ...nce_ids[-1] == self.pad_token_id:                 sequence_len = sequence_ids.index(self.pad_token_id)          ...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...ing `input_ids` is a matrix of size `(n_passages, sequence_length)`     with the format:      [CLS] <question token...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 3

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     slow_tokenizer_class = DPRContextEncoderTokenizer   class DPRQuestionE...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `sorted_docs`

Occurrences: 2

Context: ...       n_passages = len(relevance_logits)         sorted_docs = sorted(range(n_passages), reverse=True, key=rel...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `span_score`

Occurrences: 5

Context: ...ollections.namedtuple(     "DPRSpanPrediction", ["span_score", "relevance_score", "doc_id", "start_index", "en...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `start_index`

Occurrences: 20

Context: ...on", ["span_score", "relevance_score", "doc_id", "start_index", "end_index", "text"] )  DPRReaderOutput = colle...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `start_logits`

Occurrences: 7

Context: ...put = collections.namedtuple("DPRReaderOutput", ["start_logits", "end_logits", "relevance_logits"])   CUSTOM_DPR...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `start_score`

Occurrences: 2

Context: ... """         scores = []         for start_index, start_score in enumerate(start_logits):             for answe...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `text_pair`

Occurrences: 2

Context: ...elif titles is None or texts is None:             text_pair = titles if texts is None else texts             ...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `tokenization_bert_fast`

Occurrences: 1

Context: ...trings, add_start_docstrings, logging from ..bert.tokenization_bert_fast import BertTokenizerFast from .tokenization_dpr i...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `tokenization_dpr`

Occurrences: 1

Context: ...nization_bert_fast import BertTokenizerFast from .tokenization_dpr import DPRContextEncoderTokenizer, DPRQuestionEnc...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `tokenization_utils_base`

Occurrences: 2

Context: ...tions from typing import Optional, Union  from ...tokenization_utils_base import BatchEncoding from ...utils import TensorT...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `tokenizer_file`

Occurrences: 1

Context: ... VOCAB_FILES_NAMES = {"vocab_file": "vocab.txt", "tokenizer_file": "tokenizer.json"}   class DPRContextEncoderToke...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `top_spans`

Occurrences: 4

Context: ..._answer_length=max_answer_length,                 top_spans=num_spans_per_passage,             )             ...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...    Examples:          ```python         >>> from transformers import DPRReader, DPRReaderTokenizer          >>>...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...tion classes for DPR."""  import collections from typing import Optional, Union  from ...tokenization_util...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `vocab_file`

Occurrences: 1

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vocab.txt", "tokenizer_file": "tokenizer.json"...

[View in documentation](tokenization_dpr_fast.py_docs.md)

### `vocab_files_names`

Occurrences: 3

Context: ...documentation concerning parameters.     """      vocab_files_names = VOCAB_FILES_NAMES     slow_tokenizer_class = DP...

[View in documentation](tokenization_dpr_fast.py_docs.md)

