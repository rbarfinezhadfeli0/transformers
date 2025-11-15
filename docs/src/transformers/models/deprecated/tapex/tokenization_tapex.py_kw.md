# Keywords: tokenization_tapex.py

**File**: `src/transformers/models/deprecated/tapex/tokenization_tapex.py`
**Keywords extracted**: 176

---

## Keyword Index

### `AddedToken`

Occurrences: 8

Context: ...ndas_available from ....tokenization_utils import AddedToken, PreTrainedTokenizer from ....tokenization_utils_...

[View in documentation](tokenization_tapex.py_docs.md)

### `BatchEncoding`

Occurrences: 17

Context: ...zation_utils_base import ENCODE_KWARGS_DOCSTRING, BatchEncoding, TextInput, TruncationStrategy from ....utils imp...

[View in documentation](tokenization_tapex.py_docs.md)

### `DataFrame`

Occurrences: 20

Context: ... __call__(         self,         table: Union["pd.DataFrame", list["pd.DataFrame"]] = None,         query: Op...

[View in documentation](tokenization_tapex.py_docs.md)

### `ENCODE_KWARGS_DOCSTRING`

Occurrences: 6

Context: ...Tokenizer from ....tokenization_utils_base import ENCODE_KWARGS_DOCSTRING, BatchEncoding, TextInput, TruncationStrategy fro...

[View in documentation](tokenization_tapex.py_docs.md)

### `ExplicitEnum`

Occurrences: 2

Context: ...n  import regex as re  from ....file_utils import ExplicitEnum, PaddingStrategy, TensorType, add_end_docstrings,...

[View in documentation](tokenization_tapex.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...utf-8 # Copyright 2022 Microsoft Research and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](tokenization_tapex.py_docs.md)

### `IndexedRowTableLinearize`

Occurrences: 2

Context: ...        prev_char = char     return pairs   class IndexedRowTableLinearize:     """     FORMAT: col: col1 | col2 | col 3 row...

[View in documentation](tokenization_tapex.py_docs.md)

### `NotImplementedError`

Occurrences: 3

Context: ...     if return_offsets_mapping:             raise NotImplementedError(                 "return_offset_mapping is not av...

[View in documentation](tokenization_tapex.py_docs.md)

### `Optional`

Occurrences: 93

Context: ...rom functools import lru_cache from typing import Optional, Union  import regex as re  from ....file_utils i...

[View in documentation](tokenization_tapex.py_docs.md)

### `PaddingStrategy`

Occurrences: 23

Context: ...x as re  from ....file_utils import ExplicitEnum, PaddingStrategy, TensorType, add_end_docstrings, is_pandas_availa...

[View in documentation](tokenization_tapex.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...le from ....tokenization_utils import AddedToken, PreTrainedTokenizer from ....tokenization_utils_base import ENCODE_KW...

[View in documentation](tokenization_tapex.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ...one deriving from "                 "transformers.PreTrainedTokenizerFast."             )          if isinstance(table, pd....

[View in documentation](tokenization_tapex.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ble values are:                  - `'pt'`: Return PyTorch `torch.Tensor` objects.                 - `'np'`:...

[View in documentation](tokenization_tapex.py_docs.md)

### `TableLinearize`

Occurrences: 3

Context: ...ontent: dict):         """         Given a table, TableLinearize aims at converting it into a flatten sequence wit...

[View in documentation](tokenization_tapex.py_docs.md)

### `TapasTokenizer`

Occurrences: 1

Context: ...ssible values for the `truncation` argument in [`~TapasTokenizer.__call__`]. Useful for tab-completion in an IDE. ...

[View in documentation](tokenization_tapex.py_docs.md)

### `TapexTokenizer`

Occurrences: 2

Context: ..."row " + str(row_index) + " : " + row_str   class TapexTokenizer(PreTrainedTokenizer):     r"""     Construct a TA...

[View in documentation](tokenization_tapex.py_docs.md)

### `TapexTruncationStrategy`

Occurrences: 6

Context: ...vocab.json", "merges_file": "merges.txt"}   class TapexTruncationStrategy(ExplicitEnum):     """     Possible values for th...

[View in documentation](tokenization_tapex.py_docs.md)

### `TensorType`

Occurrences: 15

Context: ....file_utils import ExplicitEnum, PaddingStrategy, TensorType, add_end_docstrings, is_pandas_available from ......

[View in documentation](tokenization_tapex.py_docs.md)

### `TextInput`

Occurrences: 12

Context: ...se import ENCODE_KWARGS_DOCSTRING, BatchEncoding, TextInput, TruncationStrategy from ....utils import logging...

[View in documentation](tokenization_tapex.py_docs.md)

### `TruncationStrategy`

Occurrences: 18

Context: ...NCODE_KWARGS_DOCSTRING, BatchEncoding, TextInput, TruncationStrategy from ....utils import logging   if is_pandas_avai...

[View in documentation](tokenization_tapex.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...  j = word.index(first, i)                 except ValueError:                     new_word.extend(word[i:])   ...

[View in documentation](tokenization_tapex.py_docs.md)

### `__call__`

Occurrences: 5

Context: ...or the `truncation` argument in [`~TapasTokenizer.__call__`]. Useful for tab-completion in an IDE.     """  ...

[View in documentation](tokenization_tapex.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..._names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_file,         merges...

[View in documentation](tokenization_tapex.py_docs.md)

### `_batch_encode_plus`

Occurrences: 2

Context: ...         **kwargs,         )          return self._batch_encode_plus(             table=table,             query=query...

[View in documentation](tokenization_tapex.py_docs.md)

### `_batch_prepare_for_model`

Occurrences: 2

Context: ...query] * len(table)          batch_outputs = self._batch_prepare_for_model(             table=table,             query=query...

[View in documentation](tokenization_tapex.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ...token, self.encoder.get(self.unk_token))      def _convert_id_to_token(self, index):         """Converts an index (integ...

[View in documentation](tokenization_tapex.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...n).split(" "))         return bpe_tokens      def _convert_token_to_id(self, token):         """Converts a token (str) i...

[View in documentation](tokenization_tapex.py_docs.md)

### `_encode_plus`

Occurrences: 2

Context: ...         **kwargs,         )          return self._encode_plus(             table=table,             query=query...

[View in documentation](tokenization_tapex.py_docs.md)

### `_target_batch_encode_plus`

Occurrences: 2

Context: ...         **kwargs,         )          return self._target_batch_encode_plus(             answer=answer,             add_speci...

[View in documentation](tokenization_tapex.py_docs.md)

### `_target_encode_plus`

Occurrences: 2

Context: ...         **kwargs,         )          return self._target_encode_plus(             answer=answer,             add_speci...

[View in documentation](tokenization_tapex.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ....cache[token] = word         return word      def _tokenize(self, text):         """Tokenize a string."""    ...

[View in documentation](tokenization_tapex.py_docs.md)

### `add_end_docstrings`

Occurrences: 6

Context: ...import ExplicitEnum, PaddingStrategy, TensorType, add_end_docstrings, is_pandas_available from ....tokenization_utils ...

[View in documentation](tokenization_tapex.py_docs.md)

### `add_prefix_space`

Occurrences: 10

Context: ...oken which the model will try to predict.         add_prefix_space (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_tapex.py_docs.md)

### `add_special_tokens`

Occurrences: 51

Context: ...US_ADDITIONAL_KWARGS_DOCSTRING = r"""             add_special_tokens (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_tapex.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...b(self):         return dict(self.encoder, **self.added_tokens_encoder)      def bpe(self, token):         if token in s...

[View in documentation](tokenization_tapex.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_tapex.py_docs.md)

### `ans_ex`

Occurrences: 2

Context: ...t = set()         else:             answer_set = {ans_ex.lower() for ans_ex in answer}         # add quest...

[View in documentation](tokenization_tapex.py_docs.md)

### `answer_set`

Occurrences: 4

Context: ...f answer is None or len(answer) == 0:             answer_set = set()         else:             answer_set = {a...

[View in documentation](tokenization_tapex.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_...

[View in documentation](tokenization_tapex.py_docs.md)

### `batch_encode_plus`

Occurrences: 2

Context: ...)          if is_batched:             return self.batch_encode_plus(                 table=table,                 que...

[View in documentation](tokenization_tapex.py_docs.md)

### `batch_outputs`

Occurrences: 20

Context: ...            query = [query] * len(table)          batch_outputs = self._batch_prepare_for_model(             tabl...

[View in documentation](tokenization_tapex.py_docs.md)

### `bos_token`

Occurrences: 8

Context: ....html#bytes.decode) for more information.         bos_token (`str`, *optional*, defaults to `"<s>"`):        ...

[View in documentation](tokenization_tapex.py_docs.md)

### `bpe_merges`

Occurrences: 5

Context: ..., encoding="utf-8") as merges_handle:             bpe_merges = merges_handle.read().split("\n")[1:-1]         ...

[View in documentation](tokenization_tapex.py_docs.md)

### `bpe_ranks`

Occurrences: 4

Context: ...ge.split()) for merge in bpe_merges]         self.bpe_ranks = dict(zip(bpe_merges, range(len(bpe_merges))))  ...

[View in documentation](tokenization_tapex.py_docs.md)

### `bpe_token`

Occurrences: 2

Context: ...spaces in our case)             bpe_tokens.extend(bpe_token for bpe_token in self.bpe(token).split(" "))     ...

[View in documentation](tokenization_tapex.py_docs.md)

### `bpe_tokens`

Occurrences: 5

Context: ..., text):         """Tokenize a string."""         bpe_tokens = []         for token in re.findall(self.pat, te...

[View in documentation](tokenization_tapex.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ...e_linearize = IndexedRowTableLinearize()      def build_inputs_with_special_tokens(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_tapex.py_docs.md)

### `byte_decoder`

Occurrences: 2

Context: ...lf.byte_encoder = bytes_to_unicode()         self.byte_decoder = {v: k for k, v in self.byte_encoder.items()}   ...

[View in documentation](tokenization_tapex.py_docs.md)

### `byte_encoder`

Occurrences: 3

Context: ...  # how to handle errors in decoding         self.byte_encoder = bytes_to_unicode()         self.byte_decoder = ...

[View in documentation](tokenization_tapex.py_docs.md)

### `bytes_to_unicode`

Occurrences: 2

Context: ... Numpy `np.ndarray` objects. """   @lru_cache def bytes_to_unicode():     """     Returns list of utf-8 byte and a m...

[View in documentation](tokenization_tapex.py_docs.md)

### `cell_mapping`

Occurrences: 4

Context: ...iginal cell if it is in the final answer?         cell_mapping = {}         for row in table_content["rows"]:   ...

[View in documentation](tokenization_tapex.py_docs.md)

### `cell_value`

Occurrences: 10

Context: ...str = ""         row_cell_values = []         for cell_value in row:             if isinstance(cell_value, int...

[View in documentation](tokenization_tapex.py_docs.md)

### `cls_token`

Occurrences: 9

Context: ...g of             sequence. The token used is the `cls_token`.              </Tip>          eos_token (`str`, ...

[View in documentation](tokenization_tapex.py_docs.md)

### `cls_token_id`

Occurrences: 3

Context: ... if token_ids_1 is None:             return [self.cls_token_id] + token_ids_0 + [self.sep_token_id]         cls ...

[View in documentation](tokenization_tapex.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 4

Context: ... self.prepare_for_model(                 ids=self.convert_tokens_to_ids(tokens),                 add_special_tokens=add_s...

[View in documentation](tokenization_tapex.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 2

Context: ..."         return self.decoder.get(index)      def convert_tokens_to_string(self, tokens):         """Converts a sequence of ...

[View in documentation](tokenization_tapex.py_docs.md)

### `create_token_type_ids_from_sequences`

Occurrences: 1

Context: ... [1, 1] + ([0] * len(token_ids_1)) + [1]      def create_token_type_ids_from_sequences(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_tapex.py_docs.md)

### `delete_ratio`

Occurrences: 4

Context: ...sion; otherwise will be empty         """         delete_ratio, remain_token_len = self.estimate_delete_ratio(ta...

[View in documentation](tokenization_tapex.py_docs.md)

### `delete_unrelated_rows`

Occurrences: 2

Context: ...    # randomly delete unrelated rows         self.delete_unrelated_rows(table_content, question, answer, delete_ratio)   ...

[View in documentation](tokenization_tapex.py_docs.md)

### `do_lower_case`

Occurrences: 10

Context: ...r`):             Path to the merges file.         do_lower_case (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_tapex.py_docs.md)

### `do_not_pad`

Occurrences: 1

Context: ...t is not provided.                 - `False` or `'do_not_pad'` (default): No padding (i.e., can output a batch...

[View in documentation](tokenization_tapex.py_docs.md)

### `do_not_truncate`

Occurrences: 1

Context: ...airs) is provided.                 - `False` or `'do_not_truncate'` (default): No truncation (i.e., can output batc...

[View in documentation](tokenization_tapex.py_docs.md)

### `drop_items`

Occurrences: 2

Context: ...    ]         # select some cases to drop         drop_items = min(len(truncated_unrelated_indices), int(len(t...

[View in documentation](tokenization_tapex.py_docs.md)

### `drop_row_indices`

Occurrences: 4

Context: ...n(table_content["rows"]) * delete_ratio))         drop_row_indices = random.choices(truncated_unrelated_indices, k=d...

[View in documentation](tokenization_tapex.py_docs.md)

### `drop_rows_to_fit`

Occurrences: 2

Context: ...etion in an IDE.     """      DROP_ROWS_TO_FIT = "drop_rows_to_fit"   TAPEX_ENCODE_PLUS_ADDITIONAL_KWARGS_DOCSTRING ...

[View in documentation](tokenization_tapex.py_docs.md)

### `encode`

Occurrences: 3

Context: ...lts to `True`):                 Whether or not to encode the sequences with the special tokens relative to...

[View in documentation](tokenization_tapex.py_docs.md)

### `encode_plus`

Occurrences: 3

Context: ...          )         else:             return self.encode_plus(                 table=table,                 que...

[View in documentation](tokenization_tapex.py_docs.md)

### `encoded_inputs`

Occurrences: 2

Context: ...therwise refer to `__call__`.         """         encoded_inputs = self.encode_plus(             table,           ...

[View in documentation](tokenization_tapex.py_docs.md)

### `encoded_outputs`

Occurrences: 2

Context: ...ueries for training the model         """         encoded_outputs = self.target_encode_plus(             answer=ans...

[View in documentation](tokenization_tapex.py_docs.md)

### `ensure_ascii`

Occurrences: 1

Context: ...son.dumps(self.encoder, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          index = 0         with op...

[View in documentation](tokenization_tapex.py_docs.md)

### `eos_token`

Occurrences: 8

Context: ... is the `cls_token`.              </Tip>          eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_tapex.py_docs.md)

### `estimate_delete_ratio`

Occurrences: 2

Context: ..."""         delete_ratio, remain_token_len = self.estimate_delete_ratio(table_content, question, max_length)         # ra...

[View in documentation](tokenization_tapex.py_docs.md)

### `file_utils`

Occurrences: 3

Context: ...ort Optional, Union  import regex as re  from ....file_utils import ExplicitEnum, PaddingStrategy, TensorType,...

[View in documentation](tokenization_tapex.py_docs.md)

### `filename_prefix`

Occurrences: 5

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_tapex.py_docs.md)

### `functools`

Occurrences: 1

Context: ...PEX."""  import json import os import random from functools import lru_cache from typing import Optional, Uni...

[View in documentation](tokenization_tapex.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ble():     import pandas as pd   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vo...

[View in documentation](tokenization_tapex.py_docs.md)

### `get_pairs`

Occurrences: 3

Context: ...) for n in cs]     return dict(zip(bs, cs))   def get_pairs(word):     """     Return set of symbol pairs in ...

[View in documentation](tokenization_tapex.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 2

Context: ...en_ids_0 + sep + sep + token_ids_1 + sep      def get_special_tokens_mask(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_tapex.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...(self):         return len(self.encoder)      def get_vocab(self):         return dict(self.encoder, **self.a...

[View in documentation](tokenization_tapex.py_docs.md)

### `header_string`

Occurrences: 2

Context: ...         # calculate the tokens of header         header_string = self.table_linearize.process_header(table_conte...

[View in documentation](tokenization_tapex.py_docs.md)

### `header_tokens`

Occurrences: 2

Context: ...e.process_header(table_content["header"])         header_tokens = self.tokenize(header_string, add_special_tokens...

[View in documentation](tokenization_tapex.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...mes = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         se...

[View in documentation](tokenization_tapex.py_docs.md)

### `is_batched`

Occurrences: 4

Context: ...ple), `list[str]` (batch of examples). ")         is_batched = isinstance(table, (list, tuple)) or isinstance(...

[View in documentation](tokenization_tapex.py_docs.md)

### `is_pandas_available`

Occurrences: 2

Context: ... PaddingStrategy, TensorType, add_end_docstrings, is_pandas_available from ....tokenization_utils import AddedToken, Pr...

[View in documentation](tokenization_tapex.py_docs.md)

### `is_split_into_words`

Occurrences: 2

Context: ...[0]      def prepare_for_tokenization(self, text, is_split_into_words=False, **kwargs):         add_prefix_space = kwar...

[View in documentation](tokenization_tapex.py_docs.md)

### `joint_input`

Occurrences: 2

Context: ...r = " " if query and linear_table else ""         joint_input = (query + separator + linear_table) if query els...

[View in documentation](tokenization_tapex.py_docs.md)

### `json`

Occurrences: 4

Context: ...se. """Tokenization classes for TAPEX."""  import json import os import random from functools import lru...

[View in documentation](tokenization_tapex.py_docs.md)

### `linear_table`

Occurrences: 7

Context: ...            # step 3: linearize table             linear_table = self.table_linearize.process_table(table_conten...

[View in documentation](tokenization_tapex.py_docs.md)

### `logging`

Occurrences: 3

Context: ...xtInput, TruncationStrategy from ....utils import logging   if is_pandas_available():     import pandas as ...

[View in documentation](tokenization_tapex.py_docs.md)

### `longest_first`

Occurrences: 1

Context: ...ows from the table.                 - `True` or `'longest_first'`: Truncate to a maximum length specified with th...

[View in documentation](tokenization_tapex.py_docs.md)

### `lower_row`

Occurrences: 3

Context: ... in enumerate(table_content["rows"]):             lower_row = {str(cell).lower() for cell in row}            ...

[View in documentation](tokenization_tapex.py_docs.md)

### `lru_cache`

Occurrences: 2

Context: ...son import os import random from functools import lru_cache from typing import Optional, Union  import regex ...

[View in documentation](tokenization_tapex.py_docs.md)

### `mask_token`

Occurrences: 8

Context: ... batching sequences of different lengths.         mask_token (`str`, *optional*, defaults to `"<mask>"`):     ...

[View in documentation](tokenization_tapex.py_docs.md)

### `max_cell_length`

Occurrences: 9

Context: ...ginning of words by the preceding space).         max_cell_length (`int`, *optional*, defaults to 15):             ...

[View in documentation](tokenization_tapex.py_docs.md)

### `max_length`

Occurrences: 84

Context: ...       sequence if provided).                 - `'max_length'`: Pad to a maximum length specified with the arg...

[View in documentation](tokenization_tapex.py_docs.md)

### `maximum_keep_rows`

Occurrences: 3

Context: ...      # guarantee the result < max_length         maximum_keep_rows = 0         for ind, row_example in enumerate(tab...

[View in documentation](tokenization_tapex.py_docs.md)

### `merge_file`

Occurrences: 4

Context: ...VOCAB_FILES_NAMES["vocab_file"]         )         merge_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_tapex.py_docs.md)

### `merges_file`

Occurrences: 7

Context: ...VOCAB_FILES_NAMES = {"vocab_file": "vocab.json", "merges_file": "merges.txt"}   class TapexTruncationStrategy(E...

[View in documentation](tokenization_tapex.py_docs.md)

### `merges_handle`

Occurrences: 2

Context: ...      with open(merges_file, encoding="utf-8") as merges_handle:             bpe_merges = merges_handle.read().sp...

[View in documentation](tokenization_tapex.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init...

[View in documentation](tokenization_tapex.py_docs.md)

### `multiple`

Occurrences: 5

Context: ...                If set will pad the sequence to a multiple of the provided value. This is especially useful ...

[View in documentation](tokenization_tapex.py_docs.md)

### `new_word`

Occurrences: 8

Context: ...ak             first, second = bigram             new_word = []             i = 0             while i < len(...

[View in documentation](tokenization_tapex.py_docs.md)

### `only_first`

Occurrences: 1

Context: ... batch of pairs) is provided.                 - `'only_first'`: Truncate to a maximum length specified with th...

[View in documentation](tokenization_tapex.py_docs.md)

### `only_second`

Occurrences: 1

Context: ... batch of pairs) is provided.                 - `'only_second'`: Truncate to a maximum length specified with th...

[View in documentation](tokenization_tapex.py_docs.md)

### `pad_to_max_length`

Occurrences: 4

Context: ...ackward compatibility for 'truncation_strategy', 'pad_to_max_length'         padding_strategy, truncation_strategy, m...

[View in documentation](tokenization_tapex.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 53

Context: ...nes the number of overlapping tokens.             pad_to_multiple_of (`int`, *optional*):                 If set will ...

[View in documentation](tokenization_tapex.py_docs.md)

### `pad_token`

Occurrences: 8

Context: ...set to be this             token instead.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_tapex.py_docs.md)

### `padding_strategy`

Occurrences: 23

Context: ...truncation_strategy', 'pad_to_max_length'         padding_strategy, truncation_strategy, max_length, kwargs = self._...

[View in documentation](tokenization_tapex.py_docs.md)

### `pandas`

Occurrences: 1

Context: ...rt logging   if is_pandas_available():     import pandas as pd   logger = logging.get_logger(__name__)  VO...

[View in documentation](tokenization_tapex.py_docs.md)

### `prepare_for_model`

Occurrences: 5

Context: ...dding         special tokens using the tokenizer `prepare_for_model` method.             token_ids_0 (`list[int]`):  ...

[View in documentation](tokenization_tapex.py_docs.md)

### `prepare_for_tokenization`

Occurrences: 1

Context: ...0 + sep + sep + token_ids_1 + sep) * [0]      def prepare_for_tokenization(self, text, is_split_into_words=False, **kwargs):...

[View in documentation](tokenization_tapex.py_docs.md)

### `prepare_table_query`

Occurrences: 3

Context: ...ip(table, query, answer):             text = self.prepare_table_query(                 _table, _query, _answer, truncat...

[View in documentation](tokenization_tapex.py_docs.md)

### `prepend_batch_axis`

Occurrences: 4

Context: ...whole batch to tensors at the end                 prepend_batch_axis=False,                 verbose=verbose,          ...

[View in documentation](tokenization_tapex.py_docs.md)

### `prev_char`

Occurrences: 3

Context: ...ength     strings).     """     pairs = set()     prev_char = word[0]     for char in word[1:]:         pairs...

[View in documentation](tokenization_tapex.py_docs.md)

### `process_header`

Occurrences: 3

Context: ...        # process header         table_str = self.process_header(table_content["header"]) + " "         # process ...

[View in documentation](tokenization_tapex.py_docs.md)

### `process_row`

Occurrences: 4

Context: ... row 1 instead of 0             table_str += self.process_row(row_example, row_index=i + 1) + " "         retur...

[View in documentation](tokenization_tapex.py_docs.md)

### `process_table`

Occurrences: 2

Context: ...: val1 | val2 | val3 row 2 : ...     """      def process_table(self, table_content: dict):         """         G...

[View in documentation](tokenization_tapex.py_docs.md)

### `question_set`

Occurrences: 2

Context: ...      answer_set.update(question.split())         question_set = set(question.strip("?!.,").split(" "))         ...

[View in documentation](tokenization_tapex.py_docs.md)

### `question_tokens`

Occurrences: 2

Context: ... will only be pre-prepended into question         question_tokens = self.tokenize(question, add_special_tokens=True...

[View in documentation](tokenization_tapex.py_docs.md)

### `random`

Occurrences: 2

Context: ...asses for TAPEX."""  import json import os import random from functools import lru_cache from typing impor...

[View in documentation](tokenization_tapex.py_docs.md)

### `regex`

Occurrences: 1

Context: ..._cache from typing import Optional, Union  import regex as re  from ....file_utils import ExplicitEnum, P...

[View in documentation](tokenization_tapex.py_docs.md)

### `related_indices`

Occurrences: 3

Context: ...         truncated_unrelated_indices = []         related_indices = []         if answer is None or len(answer) == ...

[View in documentation](tokenization_tapex.py_docs.md)

### `remain_token_len`

Occurrences: 8

Context: ...e will be empty         """         delete_ratio, remain_token_len = self.estimate_delete_ratio(table_content, quest...

[View in documentation](tokenization_tapex.py_docs.md)

### `retain_cell_value`

Occurrences: 2

Context: ...ry_tokens[: self.max_cell_length]                 retain_cell_value = self.convert_tokens_to_string(retain_tokens)   ...

[View in documentation](tokenization_tapex.py_docs.md)

### `retain_tokens`

Occurrences: 2

Context: ..._tokens) >= self.max_cell_length:                 retain_tokens = try_tokens[: self.max_cell_length]             ...

[View in documentation](tokenization_tapex.py_docs.md)

### `return_attention_mask`

Occurrences: 44

Context: ...rn_token_type_ids: Optional[bool] = None,         return_attention_mask: Optional[bool] = None,         return_overflowin...

[View in documentation](tokenization_tapex.py_docs.md)

### `return_length`

Occurrences: 42

Context: ...    return_offsets_mapping: bool = False,         return_length: bool = False,         verbose: bool = True,     ...

[View in documentation](tokenization_tapex.py_docs.md)

### `return_offset_mapping`

Occurrences: 3

Context: ...      raise NotImplementedError(                 "return_offset_mapping is not available when using Python tokenizers. " ...

[View in documentation](tokenization_tapex.py_docs.md)

### `return_offsets_mapping`

Occurrences: 34

Context: ...return_special_tokens_mask: bool = False,         return_offsets_mapping: bool = False,         return_length: bool = Fals...

[View in documentation](tokenization_tapex.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 37

Context: ...overflowing tokens returned when                 `return_overflowing_tokens=True` will contain some tokens from the end of th...

[View in documentation](tokenization_tapex.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 42

Context: ... return_overflowing_tokens: bool = False,         return_special_tokens_mask: bool = False,         return_offsets_mapping: bo...

[View in documentation](tokenization_tapex.py_docs.md)

### `return_tensors`

Occurrences: 49

Context: ... compute capability `>= 7.5` (Volta).             return_tensors (`str` or [`~file_utils.TensorType`], *optional*)...

[View in documentation](tokenization_tapex.py_docs.md)

### `return_token_type_ids`

Occurrences: 42

Context: ... Optional[Union[str, TensorType]] = None,         return_token_type_ids: Optional[bool] = None,         return_attention_...

[View in documentation](tokenization_tapex.py_docs.md)

### `row_cell_values`

Occurrences: 4

Context: ...symbols.         """         row_str = ""         row_cell_values = []         for cell_value in row:             i...

[View in documentation](tokenization_tapex.py_docs.md)

### `row_example`

Occurrences: 6

Context: ...er"]) + " "         # process rows         for i, row_example in enumerate(table_content["rows"]):             ...

[View in documentation](tokenization_tapex.py_docs.md)

### `row_index`

Occurrences: 3

Context: ...       table_str += self.process_row(row_example, row_index=i + 1) + " "         return table_str.strip()    ...

[View in documentation](tokenization_tapex.py_docs.md)

### `row_max_len`

Occurrences: 2

Context: ... = set(question.strip("?!.,").split(" "))         row_max_len = len(table_content["rows"])         for _row_idx...

[View in documentation](tokenization_tapex.py_docs.md)

### `row_str`

Occurrences: 3

Context: ...equence with special symbols.         """         row_str = ""         row_cell_values = []         for cel...

[View in documentation](tokenization_tapex.py_docs.md)

### `save_directory`

Occurrences: 5

Context: ...       return text      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_tapex.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ... errors=self.errors)         return text      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_tapex.py_docs.md)

### `sep_token`

Occurrences: 9

Context: ...d of sequence.             The token used is the `sep_token`.              </Tip>          sep_token (`str`, ...

[View in documentation](tokenization_tapex.py_docs.md)

### `sep_token_id`

Occurrences: 3

Context: ... return [self.cls_token_id] + token_ids_0 + [self.sep_token_id]         cls = [self.cls_token_id]         sep = ...

[View in documentation](tokenization_tapex.py_docs.md)

### `sort_keys`

Occurrences: 1

Context: ...       f.write(json.dumps(self.encoder, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          index ...

[View in documentation](tokenization_tapex.py_docs.md)

### `source_call_func`

Occurrences: 2

Context: ...    if table is not None:             return self.source_call_func(                 table=table,                 que...

[View in documentation](tokenization_tapex.py_docs.md)

### `table_content`

Occurrences: 29

Context: ... row 2 : ...     """      def process_table(self, table_content: dict):         """         Given a table, TableL...

[View in documentation](tokenization_tapex.py_docs.md)

### `table_linearize`

Occurrences: 5

Context: ...lf.max_cell_length = max_cell_length         self.table_linearize = IndexedRowTableLinearize()      def build_input...

[View in documentation](tokenization_tapex.py_docs.md)

### `table_str`

Occurrences: 3

Context: ...f.PROMPT_MESSAGE         # process header         table_str = self.process_header(table_content["header"]) + ...

[View in documentation](tokenization_tapex.py_docs.md)

### `target_batch_encode_plus`

Occurrences: 2

Context: ...)          if is_batched:             return self.target_batch_encode_plus(                 answer=answer,                 a...

[View in documentation](tokenization_tapex.py_docs.md)

### `target_call_func`

Occurrences: 2

Context: ... elif answer is not None:             return self.target_call_func(                 answer=answer,                 a...

[View in documentation](tokenization_tapex.py_docs.md)

### `target_encode`

Occurrences: 1

Context: ...     return BatchEncoding(batch_outputs)      def target_encode(         self,         answer: str,         add_s...

[View in documentation](tokenization_tapex.py_docs.md)

### `target_encode_plus`

Occurrences: 3

Context: ...          )         else:             return self.target_encode_plus(                 answer=answer,                 a...

[View in documentation](tokenization_tapex.py_docs.md)

### `tensor_type`

Occurrences: 2

Context: ...     batch_outputs = BatchEncoding(batch_outputs, tensor_type=return_tensors)          return batch_outputs    ...

[View in documentation](tokenization_tapex.py_docs.md)

### `token_index`

Occurrences: 3

Context: ...te("#version: 0.2\n")             for bpe_tokens, token_index in sorted(self.bpe_ranks.items(), key=lambda kv: ...

[View in documentation](tokenization_tapex.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ... add_end_docstrings, is_pandas_available from ....tokenization_utils import AddedToken, PreTrainedTokenizer from ....t...

[View in documentation](tokenization_tapex.py_docs.md)

### `tokenization_utils_base`

Occurrences: 2

Context: ...s import AddedToken, PreTrainedTokenizer from ....tokenization_utils_base import ENCODE_KWARGS_DOCSTRING, BatchEncoding, Te...

[View in documentation](tokenization_tapex.py_docs.md)

### `truncate_cell`

Occurrences: 6

Context: ...   for i, cell in enumerate(row):                 truncate_cell = self.truncate_cell(cell)                 if tru...

[View in documentation](tokenization_tapex.py_docs.md)

### `truncate_table_cells`

Occurrences: 2

Context: ...truncation_strategy is set to it             self.truncate_table_cells(table_content, query, answer)             if trun...

[View in documentation](tokenization_tapex.py_docs.md)

### `truncate_table_rows`

Occurrences: 2

Context: ...onStrategy.DROP_ROWS_TO_FIT:                 self.truncate_table_rows(table_content, query, answer, max_length=max_leng...

[View in documentation](tokenization_tapex.py_docs.md)

### `truncated_unrelated_indices`

Occurrences: 6

Context: ...is used only during training.         """         truncated_unrelated_indices = []         related_indices = []         if answ...

[View in documentation](tokenization_tapex.py_docs.md)

### `truncation_strategy`

Occurrences: 34

Context: ...        """         # Backward compatibility for 'truncation_strategy', 'pad_to_max_length'         padding_strategy, t...

[View in documentation](tokenization_tapex.py_docs.md)

### `try_tokens`

Occurrences: 3

Context: ...         if cell_value.strip() != "":             try_tokens = self.tokenize(cell_value)             if len(tr...

[View in documentation](tokenization_tapex.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport random from functools import lru_cache from typing import Optional, Union  import regex as re  from ...

[View in documentation](tokenization_tapex.py_docs.md)

### `unk_token`

Occurrences: 9

Context: ... sequence when built with special tokens.         unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_tapex.py_docs.md)

### `used_token_len`

Occurrences: 2

Context: ...kens and see how many can be accommodated         used_token_len = len(question_tokens) + len(header_tokens)      ...

[View in documentation](tokenization_tapex.py_docs.md)

### `valid_query`

Occurrences: 4

Context: ...clearer error         valid_table = False         valid_query = False          # Check that table have a valid ...

[View in documentation](tokenization_tapex.py_docs.md)

### `valid_table`

Occurrences: 4

Context: ...  # Input type checking for clearer error         valid_table = False         valid_query = False          # Ch...

[View in documentation](tokenization_tapex.py_docs.md)

### `value_string`

Occurrences: 5

Context: ... in enumerate(table_content["rows"]):             value_string = self.table_linearize.process_row(row_example, i...

[View in documentation](tokenization_tapex.py_docs.md)

### `value_token_len`

Occurrences: 6

Context: ...ize.process_row(row_example, ind + 1)             value_token_len = len(self.tokenize(value_string))             # ...

[View in documentation](tokenization_tapex.py_docs.md)

### `vocab_file`

Occurrences: 10

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vocab.json", "merges_file": "merges.txt"}   cl...

[View in documentation](tokenization_tapex.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ... truncation             takes place.     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_tapex.py_docs.md)

### `vocab_handle`

Occurrences: 2

Context: ...       with open(vocab_file, encoding="utf-8") as vocab_handle:             self.encoder = json.load(vocab_handl...

[View in documentation](tokenization_tapex.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...     return (text, kwargs)      @property     def vocab_size(self):         return len(self.encoder)      def ...

[View in documentation](tokenization_tapex.py_docs.md)

