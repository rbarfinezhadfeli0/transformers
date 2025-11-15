# Keywords: tokenization_tapas.py

**File**: `src/transformers/models/tapas/tokenization_tapas.py`
**Keywords extracted**: 375

---

## Keyword Index

### `BasicTokenizer`

Occurrences: 5

Context: ...asic_tokenize:             self.basic_tokenizer = BasicTokenizer(                 do_lower_case=do_lower_case,    ...

[View in documentation](tokenization_tapas.py_docs.md)

### `BatchEncoding`

Occurrences: 11

Context: ...ODE_KWARGS_DOCSTRING,     VERY_LARGE_INTEGER,     BatchEncoding,     EncodedInput,     PreTokenizedInput,     Tex...

[View in documentation](tokenization_tapas.py_docs.md)

### `BertTokenizer`

Occurrences: 1

Context: ...trained"                 " model use `tokenizer = BertTokenizer.from_pretrained(PRETRAINED_MODEL_NAME)`"         ...

[View in documentation](tokenization_tapas.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...re import unicodedata from collections.abc import Callable, Generator from dataclasses import dataclass from...

[View in documentation](tokenization_tapas.py_docs.md)

### `DataFrame`

Occurrences: 14

Context: ...   def __call__(         self,         table: "pd.DataFrame",         queries: Optional[             Union[  ...

[View in documentation](tokenization_tapas.py_docs.md)

### `DynSp`

Occurrences: 2

Context: ...patterns()  _MAX_DATE_NGRAM_SIZE = 5  # Following DynSp: # https://github.com/Microsoft/DynSP/blob/master...

[View in documentation](tokenization_tapas.py_docs.md)

### `EncodedInput`

Occurrences: 12

Context: ...G,     VERY_LARGE_INTEGER,     BatchEncoding,     EncodedInput,     PreTokenizedInput,     TextInput, ) from ......

[View in documentation](tokenization_tapas.py_docs.md)

### `ExplicitEnum`

Occurrences: 2

Context: ...nizedInput,     TextInput, ) from ...utils import ExplicitEnum, PaddingStrategy, TensorType, add_end_docstrings,...

[View in documentation](tokenization_tapas.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...ng=utf-8 # Copyright 2020 Google Research and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_tapas.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...  if not is_pandas_available():             raise ImportError("Pandas is required for the TAPAS tokenizer.")   ...

[View in documentation](tokenization_tapas.py_docs.md)

### `NotImplementedError`

Occurrences: 4

Context: ...is_split_into_words" in kwargs:             raise NotImplementedError("Currently TapasTokenizer only supports questions...

[View in documentation](tokenization_tapas.py_docs.md)

### `NumericValue`

Occurrences: 9

Context: ...     day: Optional[int] = None   @dataclass class NumericValue:     float_value: Optional[float] = None     date...

[View in documentation](tokenization_tapas.py_docs.md)

### `NumericValueSpan`

Occurrences: 3

Context: ...   date: Optional[Date] = None   @dataclass class NumericValueSpan:     begin_index: Optional[int] = None     end_in...

[View in documentation](tokenization_tapas.py_docs.md)

### `Optional`

Occurrences: 89

Context: ...m dataclasses import dataclass from typing import Optional, Union  import numpy as np  from ...tokenization_...

[View in documentation](tokenization_tapas.py_docs.md)

### `OrderedDict`

Occurrences: 2

Context: ...ile into a dictionary."""     vocab = collections.OrderedDict()     with open(vocab_file, "r", encoding="utf-8"...

[View in documentation](tokenization_tapas.py_docs.md)

### `PaddingStrategy`

Occurrences: 24

Context: ...  TextInput, ) from ...utils import ExplicitEnum, PaddingStrategy, TensorType, add_end_docstrings, is_pandas_availa...

[View in documentation](tokenization_tapas.py_docs.md)

### `PreTokenizedInput`

Occurrences: 11

Context: ...INTEGER,     BatchEncoding,     EncodedInput,     PreTokenizedInput,     TextInput, ) from ...utils import ExplicitEn...

[View in documentation](tokenization_tapas.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 4

Context: ...rt numpy as np  from ...tokenization_utils import PreTrainedTokenizer, _is_control, _is_punctuation, _is_whitespace fro...

[View in documentation](tokenization_tapas.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 2

Context: ...one deriving from "                 "transformers.PreTrainedTokenizerFast."             )          return self._batch_encod...

[View in documentation](tokenization_tapas.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ble values are:                  - `'pt'`: Return PyTorch `torch.Tensor` objects.                 - `'np'`:...

[View in documentation](tokenization_tapas.py_docs.md)

### `Relation`

Occurrences: 6

Context: ...lations:                 assert relation.value >= Relation.EQ.value                 relation_set_index += 2 ...

[View in documentation](tokenization_tapas.py_docs.md)

### `SerializedExample`

Occurrences: 2

Context: ...TokenCoordinates]   @dataclass(frozen=True) class SerializedExample:     tokens: list[str]     column_ids: list[int] ...

[View in documentation](tokenization_tapas.py_docs.md)

### `TableValue`

Occurrences: 11

Context: ...to_fit"     DO_NOT_TRUNCATE = "do_not_truncate"   TableValue = collections.namedtuple("TokenValue", ["token", ...

[View in documentation](tokenization_tapas.py_docs.md)

### `TapasForQuestionAnswering`

Occurrences: 1

Context: ...ld=0.5):         """         Converts logits of [`TapasForQuestionAnswering`] to actual predicted answer coordinates and opti...

[View in documentation](tokenization_tapas.py_docs.md)

### `TapasTokenizer`

Occurrences: 9

Context: ...ssible values for the `truncation` argument in [`~TapasTokenizer.__call__`]. Useful for tab-completion in an IDE. ...

[View in documentation](tokenization_tapas.py_docs.md)

### `TapasTruncationStrategy`

Occurrences: 22

Context: ...FILES_NAMES = {"vocab_file": "vocab.txt"}   class TapasTruncationStrategy(ExplicitEnum):     """     Possible values for th...

[View in documentation](tokenization_tapas.py_docs.md)

### `TensorType`

Occurrences: 10

Context: ...om ...utils import ExplicitEnum, PaddingStrategy, TensorType, add_end_docstrings, is_pandas_available, logging...

[View in documentation](tokenization_tapas.py_docs.md)

### `TextInput`

Occurrences: 19

Context: ...ing,     EncodedInput,     PreTokenizedInput,     TextInput, ) from ...utils import ExplicitEnum, PaddingStra...

[View in documentation](tokenization_tapas.py_docs.md)

### `TokenCoordinates`

Occurrences: 4

Context: ...n_id", "row_id"])   @dataclass(frozen=True) class TokenCoordinates:     column_index: int     row_index: int     tok...

[View in documentation](tokenization_tapas.py_docs.md)

### `TokenValue`

Occurrences: 1

Context: ..._truncate"   TableValue = collections.namedtuple("TokenValue", ["token", "column_id", "row_id"])   @dataclass(...

[View in documentation](tokenization_tapas.py_docs.md)

### `TokenizedTable`

Occurrences: 10

Context: ...ndex: int     token_index: int   @dataclass class TokenizedTable:     rows: list[list[list[str]]]     selected_tok...

[View in documentation](tokenization_tapas.py_docs.md)

### `ValueError`

Occurrences: 25

Context: ...not os.path.isfile(vocab_file):             raise ValueError(                 f"Can't find a vocabulary file a...

[View in documentation](tokenization_tapas.py_docs.md)

### `WordPiece`

Occurrences: 3

Context: ...   r"""     Construct a TAPAS tokenizer. Based on WordPiece. Flattens a table and one or more related sentenc...

[View in documentation](tokenization_tapas.py_docs.md)

### `WordPieceTokenizer`

Occurrences: 1

Context: ...f a piece of text. For sub-word tokenization, see WordPieceTokenizer.          Args:             never_split (`List[st...

[View in documentation](tokenization_tapas.py_docs.md)

### `WordpieceTokenizer`

Occurrences: 3

Context: ...             )         self.wordpiece_tokenizer = WordpieceTokenizer(vocab=self.vocab, unk_token=str(unk_token))      ...

[View in documentation](tokenization_tapas.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...or the `truncation` argument in [`~TapasTokenizer.__call__`]. Useful for tab-completion in an IDE.     """  ...

[View in documentation](tokenization_tapas.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...   vocab_files_names = VOCAB_FILES_NAMES      def __init__(         self,         vocab_file,         do_low...

[View in documentation](tokenization_tapas.py_docs.md)

### `_batch_encode_plus`

Occurrences: 2

Context: ...okenizerFast."             )          return self._batch_encode_plus(             table=table,             queries=que...

[View in documentation](tokenization_tapas.py_docs.md)

### `_batch_prepare_for_model`

Occurrences: 2

Context: ...ppend(query_tokens)          batch_outputs = self._batch_prepare_for_model(             table,             queries,         ...

[View in documentation](tokenization_tapas.py_docs.md)

### `_clean_text`

Occurrences: 2

Context: ...r_split else self.never_split         text = self._clean_text(text)          # This was added on November 1st, ...

[View in documentation](tokenization_tapas.py_docs.md)

### `_consolidate_numeric_values`

Occurrences: 2

Context: ... in valid_indexes)      return _sort_key_fn   def _consolidate_numeric_values(row_index_to_values, min_consolidation_fraction, ...

[View in documentation](tokenization_tapas.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ...t(token, self.vocab.get(self.unk_token))      def _convert_id_to_token(self, index):         """Converts an index (integ...

[View in documentation](tokenization_tapas.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...kenize(text)         return split_tokens      def _convert_token_to_id(self, token):         """Converts a token (str) i...

[View in documentation](tokenization_tapas.py_docs.md)

### `_encode_plus`

Occurrences: 2

Context: ...okenizerFast."             )          return self._encode_plus(             table=table,             query=query...

[View in documentation](tokenization_tapas.py_docs.md)

### `_find_answer_coordinates_from_answer_text`

Occurrences: 2

Context: ...        return index         return None      def _find_answer_coordinates_from_answer_text(         self,         tokenized_table,         a...

[View in documentation](tokenization_tapas.py_docs.md)

### `_find_answer_ids_from_answer_texts`

Occurrences: 2

Context: ...index=token_index,                     )      def _find_answer_ids_from_answer_texts(         self,         column_ids,         row_id...

[View in documentation](tokenization_tapas.py_docs.md)

### `_find_tokens`

Occurrences: 2

Context: ...ordinates(answer_coordinates))         )      def _find_tokens(self, text, segment):         """Return start ind...

[View in documentation](tokenization_tapas.py_docs.md)

### `_get_all_answer_ids`

Occurrences: 2

Context: ...        return answer_ids, missing_count      def _get_all_answer_ids(self, column_ids, row_ids, answer_coordinates):  ...

[View in documentation](tokenization_tapas.py_docs.md)

### `_get_all_answer_ids_from_coordinates`

Occurrences: 3

Context: ...max_length:             inputs.append(0)      def _get_all_answer_ids_from_coordinates(         self,         column_ids,         row_id...

[View in documentation](tokenization_tapas.py_docs.md)

### `_get_all_types`

Occurrences: 3

Context: ...alueError(f"Unknown type: {numeric_value}")   def _get_all_types(numeric_values):     return {_get_value_type(valu...

[View in documentation](tokenization_tapas.py_docs.md)

### `_get_answer_ids`

Occurrences: 2

Context: ...         break         return answer_ids      def _get_answer_ids(self, column_ids, row_ids, answer_coordinates):  ...

[View in documentation](tokenization_tapas.py_docs.md)

### `_get_cell_token_indexes`

Occurrences: 7

Context: ...alue         return table_numeric_values      def _get_cell_token_indexes(self, column_ids, row_ids, column_id, row_id):   ...

[View in documentation](tokenization_tapas.py_docs.md)

### `_get_cell_token_probs`

Occurrences: 2

Context: ...ated to converting logits to predictions      def _get_cell_token_probs(self, probabilities, segment_ids, row_ids, column...

[View in documentation](tokenization_tapas.py_docs.md)

### `_get_column_values`

Occurrences: 6

Context: ...,             row_ids=row_ids,         )      def _get_column_values(self, table, col_index):         table_numeric_va...

[View in documentation](tokenization_tapas.py_docs.md)

### `_get_max_num_tokens`

Occurrences: 2

Context: ...    while True:                 num_tokens = self._get_max_num_tokens(                     query_tokens, tokenized_tabl...

[View in documentation](tokenization_tapas.py_docs.md)

### `_get_mean_cell_probs`

Occurrences: 2

Context: ...ment_id == 1:                 yield i, p      def _get_mean_cell_probs(self, probabilities, segment_ids, row_ids, column...

[View in documentation](tokenization_tapas.py_docs.md)

### `_get_num_columns`

Occurrences: 2

Context: ...ategy.DO_NOT_TRUNCATE)         num_columns = self._get_num_columns(raw_table)         _, _, num_tokens = self._get_t...

[View in documentation](tokenization_tapas.py_docs.md)

### `_get_num_rows`

Occurrences: 2

Context: ...args["prev_answer_text"]          num_rows = self._get_num_rows(raw_table, truncation != TapasTruncationStrategy....

[View in documentation](tokenization_tapas.py_docs.md)

### `_get_numeric_column_ranks`

Occurrences: 2

Context: ...):          column_ranks, inv_column_ranks = self._get_numeric_column_ranks(column_ids, row_ids, raw_table)         numeric_r...

[View in documentation](tokenization_tapas.py_docs.md)

### `_get_numeric_relations`

Occurrences: 2

Context: ..._ids, raw_table)         numeric_relations = self._get_numeric_relations(raw_query, column_ids, row_ids, raw_table)       ...

[View in documentation](tokenization_tapas.py_docs.md)

### `_get_numeric_sort_key_fn`

Occurrences: 3

Context: ... - rank          return ranks, inv_ranks      def _get_numeric_sort_key_fn(self, table_numeric_values, value):         """  ...

[View in documentation](tokenization_tapas.py_docs.md)

### `_get_numeric_value_from_date`

Occurrences: 2

Context: ... 1700 _MAX_YEAR = 2016  _INF = float("INF")   def _get_numeric_value_from_date(date, mask):     """Converts date (datetime Pytho...

[View in documentation](tokenization_tapas.py_docs.md)

### `_get_numeric_value_from_float`

Occurrences: 5

Context: ...."""     return span[1] - span[0], -span[0]   def _get_numeric_value_from_float(value):     """Converts float (Python) to a Numer...

[View in documentation](tokenization_tapas.py_docs.md)

### `_get_numeric_values`

Occurrences: 4

Context: ...er_coordinates)             numeric_values = self._get_numeric_values(raw_table, column_ids, row_ids)             numer...

[View in documentation](tokenization_tapas.py_docs.md)

### `_get_numeric_values_scale`

Occurrences: 2

Context: ... row_ids)             numeric_values_scale = self._get_numeric_values_scale(raw_table, column_ids, row_ids)              enco...

[View in documentation](tokenization_tapas.py_docs.md)

### `_get_question_tokens`

Occurrences: 3

Context: ...verbose,             **kwargs,         )      def _get_question_tokens(self, query):         """Tokenizes the query, tak...

[View in documentation](tokenization_tapas.py_docs.md)

### `_get_span_length_key`

Occurrences: 2

Context: ....day     return NumericValue(date=new_date)   def _get_span_length_key(span):     """Sorts span by decreasing length fir...

[View in documentation](tokenization_tapas.py_docs.md)

### `_get_table_boundaries`

Occurrences: 3

Context: ...olumns(raw_table)         _, _, num_tokens = self._get_table_boundaries(tokenized_table)          if truncation != TapasT...

[View in documentation](tokenization_tapas.py_docs.md)

### `_get_table_cost`

Occurrences: 2

Context: ...um_rows, max_num_columns, max_num_tokens      def _get_table_cost(self, table, num_columns, num_rows, num_tokens): ...

[View in documentation](tokenization_tapas.py_docs.md)

### `_get_table_values`

Occurrences: 4

Context: ...tion             )         table_data = list(self._get_table_values(tokenized_table, num_columns, num_rows, num_token...

[View in documentation](tokenization_tapas.py_docs.md)

### `_get_token_budget`

Occurrences: 2

Context: ...         return len(question_tokens) + 2      def _get_token_budget(self, question_tokens, max_length=None):         ...

[View in documentation](tokenization_tapas.py_docs.md)

### `_get_truncated_table_rows`

Occurrences: 2

Context: ...TRUNCATE:             num_rows, num_tokens = self._get_truncated_table_rows(                 query_tokens, tokenized_table, n...

[View in documentation](tokenization_tapas.py_docs.md)

### `_get_value_as_primitive_value`

Occurrences: 4

Context: ...alueError(f"Unknown type: {numeric_value}")   def _get_value_as_primitive_value(numeric_value):     """Maps a NumericValue proto ...

[View in documentation](tokenization_tapas.py_docs.md)

### `_get_value_type`

Occurrences: 3

Context: ...  NUMBER_TYPE = "number" DATE_TYPE = "date"   def _get_value_type(numeric_value):     if numeric_value.float_value ...

[View in documentation](tokenization_tapas.py_docs.md)

### `_is_chinese_char`

Occurrences: 2

Context: ...t:             cp = ord(char)             if self._is_chinese_char(cp):                 output.append(" ")          ...

[View in documentation](tokenization_tapas.py_docs.md)

### `_is_inner_wordpiece`

Occurrences: 2

Context: ...w_ids: list[int]     segment_ids: list[int]   def _is_inner_wordpiece(token: str):     return token.startswith("##")   ...

[View in documentation](tokenization_tapas.py_docs.md)

### `_pad`

Occurrences: 1

Context: ...s, row_ids, answer_coordinates_question)      def _pad(         self,         encoded_inputs: Union[dict...

[View in documentation](tokenization_tapas.py_docs.md)

### `_pad_to_seq_length`

Occurrences: 1

Context: ...es)          return numeric_values_scale      def _pad_to_seq_length(self, inputs):         while len(inputs) > self.m...

[View in documentation](tokenization_tapas.py_docs.md)

### `_parse_date`

Occurrences: 2

Context: ... expressions such as '18th of february 1655'. def _parse_date(text):     """Attempts to format a text as a stan...

[View in documentation](tokenization_tapas.py_docs.md)

### `_parse_number`

Occurrences: 3

Context: ...Error:             continue     return None   def _parse_number(text):     """Parses simple cardinal and ordinals...

[View in documentation](tokenization_tapas.py_docs.md)

### `_process_date_pattern`

Occurrences: 2

Context: ... # Month as a zero-padded decimal number. )   def _process_date_pattern(dp):     """Compute a regex for each date pattern...

[View in documentation](tokenization_tapas.py_docs.md)

### `_process_date_patterns`

Occurrences: 2

Context: ...attern, mask, re.compile("^" + regex + "$")   def _process_date_patterns():     return tuple(_process_date_pattern(dp) for...

[View in documentation](tokenization_tapas.py_docs.md)

### `_question_encoding_cost`

Occurrences: 2

Context: ...cted_tokens=token_coordinates,         )      def _question_encoding_cost(self, question_tokens):         # Two extra spots...

[View in documentation](tokenization_tapas.py_docs.md)

### `_run_split_on_punc`

Occurrences: 2

Context: ...cents(token)             split_tokens.extend(self._run_split_on_punc(token, never_split))          output_tokens = whi...

[View in documentation](tokenization_tapas.py_docs.md)

### `_run_strip_accents`

Occurrences: 3

Context: ...s not False:                         token = self._run_strip_accents(token)                 elif self.strip_accents:  ...

[View in documentation](tokenization_tapas.py_docs.md)

### `_serialize`

Occurrences: 1

Context: ...tokens, segment_ids, column_ids, row_ids      def _serialize(         self,         question_tokens,         t...

[View in documentation](tokenization_tapas.py_docs.md)

### `_serialize_text`

Occurrences: 2

Context: ..."Too many rows")         return num_rows      def _serialize_text(self, question_tokens):         """Serializes tex...

[View in documentation](tokenization_tapas.py_docs.md)

### `_sort_key_fn`

Occurrences: 2

Context: ...(f"No common value in {numeric_values}")      def _sort_key_fn(numeric_value):         value = _get_value_as_pri...

[View in documentation](tokenization_tapas.py_docs.md)

### `_to_coordinates`

Occurrences: 2

Context: ...er_ids_from_coordinates.         """          def _to_coordinates(answer_coordinates_question):             return ...

[View in documentation](tokenization_tapas.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ...self.vocab, **self.added_tokens_encoder)      def _tokenize(self, text):         if format_text(text) == EMPT...

[View in documentation](tokenization_tapas.py_docs.md)

### `_tokenize_chinese_chars`

Occurrences: 2

Context: ...f.tokenize_chinese_chars:             text = self._tokenize_chinese_chars(text)         # prevents treating the same charac...

[View in documentation](tokenization_tapas.py_docs.md)

### `_tokenize_table`

Occurrences: 3

Context: ...  ) -> BatchEncoding:         table_tokens = self._tokenize_table(table)          queries_tokens = []         for i...

[View in documentation](tokenization_tapas.py_docs.md)

### `add_end_docstrings`

Occurrences: 6

Context: ...import ExplicitEnum, PaddingStrategy, TensorType, add_end_docstrings, is_pandas_available, logging   if is_pandas_avai...

[View in documentation](tokenization_tapas.py_docs.md)

### `add_numeric_table_values`

Occurrences: 2

Context: ...n in terms of numeric values          raw_table = add_numeric_table_values(raw_table)         raw_query = add_numeric_values...

[View in documentation](tokenization_tapas.py_docs.md)

### `add_numeric_values_to_question`

Occurrences: 2

Context: ...meric_table_values(raw_table)         raw_query = add_numeric_values_to_question(raw_query)          # SECOND: add numeric-related...

[View in documentation](tokenization_tapas.py_docs.md)

### `add_special_tokens`

Occurrences: 33

Context: ...US_ADDITIONAL_KWARGS_DOCSTRING = r"""             add_special_tokens (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_tapas.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...cab(self):         return dict(self.vocab, **self.added_tokens_encoder)      def _tokenize(self, text):         if forma...

[View in documentation](tokenization_tapas.py_docs.md)

### `additional_special_tokens`

Occurrences: 8

Context: ...one,         model_max_length: int = 512,         additional_special_tokens: Optional[list[str]] = None,         clean_up_tok...

[View in documentation](tokenization_tapas.py_docs.md)

### `all_answers`

Occurrences: 3

Context: ...column_ids)         found_answers = set()         all_answers = set()         for answers in answers_list:     ...

[View in documentation](tokenization_tapas.py_docs.md)

### `all_special_tokens`

Occurrences: 1

Context: ...f.basic_tokenizer.tokenize(text, never_split=self.all_special_tokens):                 # If the token is part of the n...

[View in documentation](tokenization_tapas.py_docs.md)

### `all_values`

Occurrences: 3

Context: ...e_numeric_values:             return None         all_values = list(table_numeric_values.values())         all...

[View in documentation](tokenization_tapas.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_tapas.py_docs.md)

### `answer_coordinates`

Occurrences: 52

Context: ...edInput],             ]         ] = None,         answer_coordinates: Optional[Union[list[tuple], list[list[tuple]]]] ...

[View in documentation](tokenization_tapas.py_docs.md)

### `answer_coordinates_question`

Occurrences: 4

Context: ...dinates.         """          def _to_coordinates(answer_coordinates_question):             return [(coords[1], coords[0]) for ...

[View in documentation](tokenization_tapas.py_docs.md)

### `answer_coords`

Occurrences: 2

Context: ...swer_text)):             raw_query, query_tokens, answer_coords, answer_txt = example             outputs = self....

[View in documentation](tokenization_tapas.py_docs.md)

### `answer_ids`

Occurrences: 8

Context: ...f answer coordinates to token indexes."""         answer_ids = [0] * len(column_ids)         found_answers = s...

[View in documentation](tokenization_tapas.py_docs.md)

### `answer_text`

Occurrences: 47

Context: ...[list[tuple], list[list[tuple]]]] = None,         answer_text: Optional[Union[list[TextInput], list[list[TextIn...

[View in documentation](tokenization_tapas.py_docs.md)

### `answer_texts`

Occurrences: 3

Context: ...        row_ids,         tokenized_table,         answer_texts,     ):         """Maps question with answer text...

[View in documentation](tokenization_tapas.py_docs.md)

### `answer_texts_question`

Occurrences: 2

Context: ...r_ids(self, column_ids, row_ids, tokenized_table, answer_texts_question, answer_coordinates_question):         if self.up...

[View in documentation](tokenization_tapas.py_docs.md)

### `answer_txt`

Occurrences: 2

Context: ...          raw_query, query_tokens, answer_coords, answer_txt = example             outputs = self.prepare_for_...

[View in documentation](tokenization_tapas.py_docs.md)

### `answers_list`

Occurrences: 3

Context: ...elf,         column_ids,         row_ids,         answers_list,     ):         """Maps lists of answer coordinat...

[View in documentation](tokenization_tapas.py_docs.md)

### `attention_mask`

Occurrences: 12

Context: ...ask is None:             return_attention_mask = "attention_mask" in self.model_input_names          if return_att...

[View in documentation](tokenization_tapas.py_docs.md)

### `attribute`

Occurrences: 1

Context: ...           Default value is picked from the class attribute of the same name.             return_attention_ma...

[View in documentation](tokenization_tapas.py_docs.md)

### `basic_tokenizer`

Occurrences: 4

Context: ...ze         if do_basic_tokenize:             self.basic_tokenizer = BasicTokenizer(                 do_lower_case=d...

[View in documentation](tokenization_tapas.py_docs.md)

### `batch_encode_plus`

Occurrences: 2

Context: ...)          if is_batched:             return self.batch_encode_plus(                 table=table,                 que...

[View in documentation](tokenization_tapas.py_docs.md)

### `batch_outputs`

Occurrences: 13

Context: ...     queries_tokens.append(query_tokens)          batch_outputs = self._batch_prepare_for_model(             tabl...

[View in documentation](tokenization_tapas.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...`].             logits (`torch.Tensor` of shape `(batch_size, sequence_length)`):                 Tensor conta...

[View in documentation](tokenization_tapas.py_docs.md)

### `begin_index`

Occurrences: 14

Context: ...]                 if indexes:                     begin_index = coordinates.token_index + indexes[0]           ...

[View in documentation](tokenization_tapas.py_docs.md)

### `both`

Occurrences: 5

Context: ...   raise ValueError("With TAPAS, you must provide both question IDs and table IDs.")          return [se...

[View in documentation](tokenization_tapas.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 2

Context: ...en(query_ids) + 1) + list(table_row_ids)      def build_inputs_with_special_tokens(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_tapas.py_docs.md)

### `cell_classification_threshold`

Occurrences: 3

Context: ..._predictions(self, data, logits, logits_agg=None, cell_classification_threshold=0.5):         """         Converts logits of [`Ta...

[View in documentation](tokenization_tapas.py_docs.md)

### `cell_coords_to_prob`

Occurrences: 2

Context: ...eight == 0:                 continue              cell_coords_to_prob = self._get_mean_cell_probs(                 prob...

[View in documentation](tokenization_tapas.py_docs.md)

### `cell_indices_to_relations`

Occurrences: 3

Context: ... cell has with any value in the question.         cell_indices_to_relations = collections.defaultdict(set)         if questio...

[View in documentation](tokenization_tapas.py_docs.md)

### `cell_prob`

Occurrences: 3

Context: ...for row in range(max_height):                     cell_prob = cell_coords_to_prob.get((col, row), None)      ...

[View in documentation](tokenization_tapas.py_docs.md)

### `cell_probs`

Occurrences: 2

Context: ...w)].append(prob)         return {coords: np.array(cell_probs).mean() for coords, cell_probs in coords_to_probs...

[View in documentation](tokenization_tapas.py_docs.md)

### `cell_token_index`

Occurrences: 2

Context: ...lation.value - Relation.EQ.value)             for cell_token_index in self._get_cell_token_indexes(column_ids, row_i...

[View in documentation](tokenization_tapas.py_docs.md)

### `cell_trim_length`

Occurrences: 11

Context: ...or `lowercase` (as in the original BERT).         cell_trim_length (`int`, *optional*, defaults to -1):             ...

[View in documentation](tokenization_tapas.py_docs.md)

### `cell_value`

Occurrences: 2

Context: ...  continue                         for row_index, cell_value in table_numeric_values.items():                 ...

[View in documentation](tokenization_tapas.py_docs.md)

### `class`

Occurrences: 16

Context: ... # limitations under the License. """Tokenization class for TAPAS model."""  import collections import da...

[View in documentation](tokenization_tapas.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 4

Context: ...ms of tokens (will be skipped otherwise).         clean_up_tokenization_spaces (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_tapas.py_docs.md)

### `cls_token`

Occurrences: 5

Context: ... batching sequences of different lengths.         cls_token (`str`, *optional*, defaults to `"[CLS]"`):      ...

[View in documentation](tokenization_tapas.py_docs.md)

### `cls_token_id`

Occurrences: 1

Context: ...estion IDs and table IDs.")          return [self.cls_token_id] + token_ids_0 + [self.sep_token_id] + token_ids_...

[View in documentation](tokenization_tapas.py_docs.md)

### `col_index`

Occurrences: 26

Context: ...       )      def _get_column_values(self, table, col_index):         table_numeric_values = {}         for r...

[View in documentation](tokenization_tapas.py_docs.md)

### `collections`

Occurrences: 11

Context: ..."""Tokenization class for TAPAS model."""  import collections import datetime import enum import itertools impo...

[View in documentation](tokenization_tapas.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... math import os import re import unicodedata from collections.abc import Callable, Generator from dataclasses impor...

[View in documentation](tokenization_tapas.py_docs.md)

### `column_id`

Occurrences: 6

Context: ...= collections.namedtuple("TokenValue", ["token", "column_id", "row_id"])   @dataclass(frozen=True) class Toke...

[View in documentation](tokenization_tapas.py_docs.md)

### `column_ids`

Occurrences: 59

Context: ...lass SerializedExample:     tokens: list[str]     column_ids: list[int]     row_ids: list[int]     segment_ids...

[View in documentation](tokenization_tapas.py_docs.md)

### `column_ids_example`

Occurrences: 3

Context: ...         row_ids_example = row_ids[i]             column_ids_example = column_ids[i]              max_width = column_i...

[View in documentation](tokenization_tapas.py_docs.md)

### `column_index`

Occurrences: 23

Context: ...ataclass(frozen=True) class TokenCoordinates:     column_index: int     row_index: int     token_index: int   @d...

[View in documentation](tokenization_tapas.py_docs.md)

### `column_ranks`

Occurrences: 6

Context: ...ds`,     `column_ids`, `row_ids`, `prev_labels`, `column_ranks`, `inv_column_ranks` and `numeric_relations`:    ...

[View in documentation](tokenization_tapas.py_docs.md)

### `column_values`

Occurrences: 2

Context: ...ndex, column in enumerate(table.columns):         column_values = _consolidate_numeric_values(             _get_c...

[View in documentation](tokenization_tapas.py_docs.md)

### `constants.py`

Occurrences: 2

Context: ... Gold mine or Aqua should be used.   # taken from constants.py of the original implementation # URL: https://git...

[View in documentation](tokenization_tapas.py_docs.md)

### `convert_logits_to_predictions`

Occurrences: 1

Context: ..., cell_probs in coords_to_probs.items()}      def convert_logits_to_predictions(self, data, logits, logits_agg=None, cell_classif...

[View in documentation](tokenization_tapas.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 2

Context: ... num_rows, num_tokens))          query_ids = self.convert_tokens_to_ids(query_tokens)         table_ids = list(zip(*table...

[View in documentation](tokenization_tapas.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ...ids_to_tokens.get(index, self.unk_token)      def convert_tokens_to_string(self, tokens):         """Converts a sequence of ...

[View in documentation](tokenization_tapas.py_docs.md)

### `coordinate_answer_ids`

Occurrences: 4

Context: ... )                 indexes.sort()                 coordinate_answer_ids = []                 if indexes:                 ...

[View in documentation](tokenization_tapas.py_docs.md)

### `coords_to_probs`

Occurrences: 3

Context: ...ity per cell, aggregating over tokens."""         coords_to_probs = collections.defaultdict(list)         for i, pr...

[View in documentation](tokenization_tapas.py_docs.md)

### `create_attention_mask_from_sequences`

Occurrences: 2

Context: ... index += 1         return (vocab_file,)      def create_attention_mask_from_sequences(self, query_ids: list[int], table_values: list[Ta...

[View in documentation](tokenization_tapas.py_docs.md)

### `create_column_token_type_ids_from_sequences`

Occurrences: 2

Context: ...n(query_ids) + 1) + [1] * len(table_ids)      def create_column_token_type_ids_from_sequences(         self, query_ids: list[int], table_values...

[View in documentation](tokenization_tapas.py_docs.md)

### `create_row_token_type_ids_from_sequences`

Occurrences: 2

Context: ...query_ids) + 1) + list(table_column_ids)      def create_row_token_type_ids_from_sequences(         self, query_ids: list[int], table_values...

[View in documentation](tokenization_tapas.py_docs.md)

### `create_segment_token_type_ids_from_sequences`

Occurrences: 2

Context: ... len(query_ids) + 1 + len(table_values))      def create_segment_token_type_ids_from_sequences(         self, query_ids: list[int], table_values...

[View in documentation](tokenization_tapas.py_docs.md)

### `cur_substr`

Occurrences: 4

Context: ...                 end = len(chars)                 cur_substr = None                 while start < end:        ...

[View in documentation](tokenization_tapas.py_docs.md)

### `dataclass`

Occurrences: 9

Context: ...mport Callable, Generator from dataclasses import dataclass from typing import Optional, Union  import numpy ...

[View in documentation](tokenization_tapas.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...m collections.abc import Callable, Generator from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](tokenization_tapas.py_docs.md)

### `datetime`

Occurrences: 5

Context: ...ss for TAPAS model."""  import collections import datetime import enum import itertools import math import o...

[View in documentation](tokenization_tapas.py_docs.md)

### `debug_info`

Occurrences: 7

Context: ...(row_index_to_values, min_consolidation_fraction, debug_info):     """     Finds the most common numeric value...

[View in documentation](tokenization_tapas.py_docs.md)

### `deprecation_warnings`

Occurrences: 2

Context: ...l_max_length and verbose:             if not self.deprecation_warnings.get("sequence-length-is-longer-than-the-specified...

[View in documentation](tokenization_tapas.py_docs.md)

### `do_basic_tokenize`

Occurrences: 10

Context: ...t to lowercase the input when tokenizing.         do_basic_tokenize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_tapas.py_docs.md)

### `do_lower_case`

Occurrences: 13

Context: ...          File containing the vocabulary.         do_lower_case (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_tapas.py_docs.md)

### `do_not_pad`

Occurrences: 1

Context: ...t is not provided.                 - `False` or `'do_not_pad'` (default): No padding (i.e., can output a batch...

[View in documentation](tokenization_tapas.py_docs.md)

### `do_not_truncate`

Occurrences: 2

Context: ...O_FIT = "drop_rows_to_fit"     DO_NOT_TRUNCATE = "do_not_truncate"   TableValue = collections.namedtuple("TokenValu...

[View in documentation](tokenization_tapas.py_docs.md)

### `do_split_on_punc`

Occurrences: 5

Context: ...or `lowercase` (as in the original BERT).         do_split_on_punc (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_tapas.py_docs.md)

### `drop_rows_to_fit`

Occurrences: 5

Context: ...etion in an IDE.     """      DROP_ROWS_TO_FIT = "drop_rows_to_fit"     DO_NOT_TRUNCATE = "do_not_truncate"   TableV...

[View in documentation](tokenization_tapas.py_docs.md)

### `empty_token`

Occurrences: 7

Context: ...oken which the model will try to predict.         empty_token (`str`, *optional*, defaults to `"[EMPTY]"`):    ...

[View in documentation](tokenization_tapas.py_docs.md)

### `encode`

Occurrences: 4

Context: ...lts to `True`):                 Whether or not to encode the sequences with the special tokens relative to...

[View in documentation](tokenization_tapas.py_docs.md)

### `encode_plus`

Occurrences: 3

Context: ...          )         else:             return self.encode_plus(                 table=table,                 que...

[View in documentation](tokenization_tapas.py_docs.md)

### `encoded_inputs`

Occurrences: 65

Context: ...ted to a table to be encoded.         """         encoded_inputs = self.encode_plus(             table,           ...

[View in documentation](tokenization_tapas.py_docs.md)

### `end_index`

Occurrences: 13

Context: ...ates.token_index + indexes[0]                     end_index = begin_index + len(answer_text)                 ...

[View in documentation](tokenization_tapas.py_docs.md)

### `enum`

Occurrences: 2

Context: ...el."""  import collections import datetime import enum import itertools import math import os import re ...

[View in documentation](tokenization_tapas.py_docs.md)

### `field_regex`

Occurrences: 2

Context: ...regex = regex.replace(" ", r"\s+")     for field, field_regex in _FIELD_TO_REGEX:         regex = regex.replace...

[View in documentation](tokenization_tapas.py_docs.md)

### `filename_prefix`

Occurrences: 5

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         ind...

[View in documentation](tokenization_tapas.py_docs.md)

### `filter_invalid_unicode`

Occurrences: 4

Context: ...umber_annotation_utils.py and 2 functions (namely filter_invalid_unicode # and filter_invalid_unicode_from_table) from tex...

[View in documentation](tokenization_tapas.py_docs.md)

### `filter_invalid_unicode_from_table`

Occurrences: 3

Context: ... 2 functions (namely filter_invalid_unicode # and filter_invalid_unicode_from_table) from text_utils.py of the original implementatio...

[View in documentation](tokenization_tapas.py_docs.md)

### `float_value`

Occurrences: 10

Context: ...ot None:                         if numeric_value.float_value is None:                             continue    ...

[View in documentation](tokenization_tapas.py_docs.md)

### `format_text`

Occurrences: 2

Context: ...coder)      def _tokenize(self, text):         if format_text(text) == EMPTY_TEXT:             return [self.add...

[View in documentation](tokenization_tapas.py_docs.md)

### `found_answers`

Occurrences: 3

Context: ...       answer_ids = [0] * len(column_ids)         found_answers = set()         all_answers = set()         for a...

[View in documentation](tokenization_tapas.py_docs.md)

### `from`

Occurrences: 33

Context: ...mport math import os import re import unicodedata from collections.abc import Callable, Generator from d...

[View in documentation](tokenization_tapas.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...           " model use `tokenizer = BertTokenizer.from_pretrained(PRETRAINED_MODEL_NAME)`"             )         se...

[View in documentation](tokenization_tapas.py_docs.md)

### `get_all_spans`

Occurrences: 4

Context: ...om number_utils.py as well as 2 functions (namely get_all_spans and normalize_for_match) # from text_utils.py of ...

[View in documentation](tokenization_tapas.py_docs.md)

### `get_answer_ids`

Occurrences: 3

Context: ...ids)         else:             prev_labels = self.get_answer_ids(                 column_ids, row_ids, table_data,...

[View in documentation](tokenization_tapas.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...able():     import pandas as pd  logger = logging.get_logger(__name__)   VOCAB_FILES_NAMES = {"vocab_file": "v...

[View in documentation](tokenization_tapas.py_docs.md)

### `get_numeric_relation`

Occurrences: 2

Context: ...s.items():                             relation = get_numeric_relation(value, cell_value, sort_key_fn)                  ...

[View in documentation](tokenization_tapas.py_docs.md)

### `get_numeric_sort_key_fn`

Occurrences: 3

Context: ...                try:                     key_fn = get_numeric_sort_key_fn(table_numeric_values.values())                 ex...

[View in documentation](tokenization_tapas.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 3

Context: ...ds_0 + [self.sep_token_id] + token_ids_1      def get_special_tokens_mask(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_tapas.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...ze(self):         return len(self.vocab)      def get_vocab(self):         return dict(self.vocab, **self.add...

[View in documentation](tokenization_tapas.py_docs.md)

### `ids_to_tokens`

Occurrences: 2

Context: ... self.vocab = load_vocab(vocab_file)         self.ids_to_tokens = collections.OrderedDict([(ids, tok) for tok, id...

[View in documentation](tokenization_tapas.py_docs.md)

### `in_pattern`

Occurrences: 2

Context: ...    text = re.sub(r"Sept\b", "Sep", text)     for in_pattern, mask, regex in _PROCESSED_DATE_PATTERNS:        ...

[View in documentation](tokenization_tapas.py_docs.md)

### `index_to_values`

Occurrences: 3

Context: ...e column to get the numeric values of     """     index_to_values = {}     for row_index, row in table.iterrows(): ...

[View in documentation](tokenization_tapas.py_docs.md)

### `inner_value`

Occurrences: 2

Context: ...isinstance(value, tuple)         for tuple_index, inner_value in enumerate(value):             if inner_value i...

[View in documentation](tokenization_tapas.py_docs.md)

### `input_ids`

Occurrences: 23

Context: ...kwargs,         )          return encoded_inputs["input_ids"]      @add_end_docstrings(ENCODE_KWARGS_DOCSTRIN...

[View in documentation](tokenization_tapas.py_docs.md)

### `inv_column_ranks`

Occurrences: 6

Context: ..._ids`, `row_ids`, `prev_labels`, `column_ranks`, `inv_column_ranks` and `numeric_relations`:      - segment_ids: ind...

[View in documentation](tokenization_tapas.py_docs.md)

### `inv_ranks`

Occurrences: 3

Context: ...""          ranks = [0] * len(column_ids)         inv_ranks = [0] * len(column_ids)          # original code ...

[View in documentation](tokenization_tapas.py_docs.md)

### `is_bad`

Occurrences: 3

Context: ....unk_token)                 continue              is_bad = False             start = 0             sub_tok...

[View in documentation](tokenization_tapas.py_docs.md)

### `is_batched`

Occurrences: 2

Context: ...              " example). "             )         is_batched = isinstance(queries, (list, tuple))          if ...

[View in documentation](tokenization_tapas.py_docs.md)

### `is_invalid`

Occurrences: 4

Context: ..._index, cell in enumerate(row):             cell, is_invalid = filter_invalid_unicode(cell)             if is_...

[View in documentation](tokenization_tapas.py_docs.md)

### `is_pandas_available`

Occurrences: 3

Context: ... PaddingStrategy, TensorType, add_end_docstrings, is_pandas_available, logging   if is_pandas_available():     import p...

[View in documentation](tokenization_tapas.py_docs.md)

### `is_part_of_batch`

Occurrences: 3

Context: ...truncation)          encoded_inputs = {}          is_part_of_batch = False         prev_answer_coordinates, prev_ans...

[View in documentation](tokenization_tapas.py_docs.md)

### `is_split_into_words`

Occurrences: 3

Context: ...a maximum length will be deactivated.             is_split_into_words (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_tapas.py_docs.md)

### `itertools`

Occurrences: 2

Context: ...rt collections import datetime import enum import itertools import math import os import re import unicodedat...

[View in documentation](tokenization_tapas.py_docs.md)

### `key_fn`

Occurrences: 2

Context: ...ontinue                  try:                     key_fn = get_numeric_sort_key_fn(table_numeric_values.va...

[View in documentation](tokenization_tapas.py_docs.md)

### `level`

Occurrences: 2

Context: ...        Tensor containing the logits at the token level.             logits_agg (`torch.Tensor` of shape ...

[View in documentation](tokenization_tapas.py_docs.md)

### `load_vocab`

Occurrences: 2

Context: ...en: str):     return token.startswith("##")   def load_vocab(vocab_file):     """Loads a vocabulary file into ...

[View in documentation](tokenization_tapas.py_docs.md)

### `log_every_n`

Occurrences: 1

Context: ...) * min_consolidation_fraction:         # logging.log_every_n(logging.INFO, f'Can\'t consolidate types: {debug_...

[View in documentation](tokenization_tapas.py_docs.md)

### `logits_agg`

Occurrences: 7

Context: ...convert_logits_to_predictions(self, data, logits, logits_agg=None, cell_classification_threshold=0.5):        ...

[View in documentation](tokenization_tapas.py_docs.md)

### `logits_aggregation`

Occurrences: 1

Context: ...h_size`, *optional*, returned when               `logits_aggregation` is provided): Predicted aggregation operator ind...

[View in documentation](tokenization_tapas.py_docs.md)

### `mask_token`

Occurrences: 4

Context: ... sequence when built with special tokens.         mask_token (`str`, *optional*, defaults to `"[MASK]"`):     ...

[View in documentation](tokenization_tapas.py_docs.md)

### `math`

Occurrences: 2

Context: ...port datetime import enum import itertools import math import os import re import unicodedata from colle...

[View in documentation](tokenization_tapas.py_docs.md)

### `max_column_id`

Occurrences: 9

Context: ...    used with `truncation` set to `True`.         max_column_id (`int`, *optional*):             Max column id to...

[View in documentation](tokenization_tapas.py_docs.md)

### `max_count`

Occurrences: 4

Context: ...s))     if not type_counts:         return {}     max_count = max(type_counts.values())     if max_count < le...

[View in documentation](tokenization_tapas.py_docs.md)

### `max_height`

Occurrences: 3

Context: ... max_width = column_ids_example.max()             max_height = row_ids_example.max()              if max_width...

[View in documentation](tokenization_tapas.py_docs.md)

### `max_input_chars_per_word`

Occurrences: 4

Context: ...ion."""      def __init__(self, vocab, unk_token, max_input_chars_per_word=100):         self.vocab = vocab         self.unk...

[View in documentation](tokenization_tapas.py_docs.md)

### `max_length`

Occurrences: 59

Context: ...       sequence if provided).                 - `'max_length'`: Pad to a maximum length specified with the arg...

[View in documentation](tokenization_tapas.py_docs.md)

### `max_ngram_length`

Occurrences: 6

Context: ...n None     return value   def get_all_spans(text, max_ngram_length):     """     Split a text into all possible ngra...

[View in documentation](tokenization_tapas.py_docs.md)

### `max_num_columns`

Occurrences: 6

Context: ...and tokens."""         max_num_tokens = 0         max_num_columns = 0         max_num_rows = 0         for tc in ta...

[View in documentation](tokenization_tapas.py_docs.md)

### `max_num_rows`

Occurrences: 6

Context: ...um_tokens = 0         max_num_columns = 0         max_num_rows = 0         for tc in table.selected_tokens:     ...

[View in documentation](tokenization_tapas.py_docs.md)

### `max_num_tokens`

Occurrences: 9

Context: ...al number of rows, columns and tokens."""         max_num_tokens = 0         max_num_columns = 0         max_num_r...

[View in documentation](tokenization_tapas.py_docs.md)

### `max_question_length`

Occurrences: 8

Context: ...ms of tokens (will be skipped otherwise).         max_question_length (`int`, *optional*):             Maximum length o...

[View in documentation](tokenization_tapas.py_docs.md)

### `max_row_id`

Occurrences: 10

Context: ...*):             Max column id to extract.         max_row_id (`int`, *optional*):             Max row id to ex...

[View in documentation](tokenization_tapas.py_docs.md)

### `max_type`

Occurrences: 3

Context: ...:         assert DATE_TYPE in valid_types         max_type = DATE_TYPE     else:         max_type = next(ite...

[View in documentation](tokenization_tapas.py_docs.md)

### `max_width`

Occurrences: 3

Context: ...  column_ids_example = column_ids[i]              max_width = column_ids_example.max()             max_height...

[View in documentation](tokenization_tapas.py_docs.md)

### `min_consolidation_fraction`

Occurrences: 7

Context: ... _consolidate_numeric_values(row_index_to_values, min_consolidation_fraction, debug_info):     """     Finds the most common n...

[View in documentation](tokenization_tapas.py_docs.md)

### `min_question_length`

Occurrences: 8

Context: ... answer coordinates from the answer text.         min_question_length (`int`, *optional*):             Minimum length o...

[View in documentation](tokenization_tapas.py_docs.md)

### `missing_count`

Occurrences: 4

Context: ...))                 answer_ids[index] = 1          missing_count = len(all_answers) - len(found_answers)         r...

[View in documentation](tokenization_tapas.py_docs.md)

### `model`

Occurrences: 29

Context: ...nder the License. """Tokenization class for TAPAS model."""  import collections import datetime import en...

[View in documentation](tokenization_tapas.py_docs.md)

### `model_input_names`

Occurrences: 3

Context: ... return_token_type_ids = "token_type_ids" in self.model_input_names         if return_attention_mask is None:        ...

[View in documentation](tokenization_tapas.py_docs.md)

### `model_max_length`

Occurrences: 13

Context: ...h=None,         max_question_length=None,         model_max_length: int = 512,         additional_special_tokens: Op...

[View in documentation](tokenization_tapas.py_docs.md)

### `multiple`

Occurrences: 3

Context: ...                If set will pad the sequence to a multiple of the provided value. This is especially useful ...

[View in documentation](tokenization_tapas.py_docs.md)

### `needs_to_be_padded`

Occurrences: 2

Context: ...o_multiple_of) + 1) * pad_to_multiple_of          needs_to_be_padded = (             padding_strategy != PaddingStrate...

[View in documentation](tokenization_tapas.py_docs.md)

### `never_split`

Occurrences: 27

Context: ...o do basic tokenization before WordPiece.         never_split (`Iterable`, *optional*):             Collection ...

[View in documentation](tokenization_tapas.py_docs.md)

### `new_date`

Occurrences: 5

Context: ...ise ValueError(f"Invalid year: {date.year}")      new_date = Date()     if mask.year:         new_date.year ...

[View in documentation](tokenization_tapas.py_docs.md)

### `new_row_index_to_value`

Occurrences: 3

Context: ...:         max_type = next(iter(valid_types))      new_row_index_to_value = {}     for index, values in row_index_to_values...

[View in documentation](tokenization_tapas.py_docs.md)

### `normalize_for_match`

Occurrences: 4

Context: ... as well as 2 functions (namely get_all_spans and normalize_for_match) # from text_utils.py of the original implementat...

[View in documentation](tokenization_tapas.py_docs.md)

### `num_aggregation_labels`

Occurrences: 1

Context: ...logits_agg (`torch.Tensor` of shape `(batch_size, num_aggregation_labels)`, *optional*):                 Tensor containing...

[View in documentation](tokenization_tapas.py_docs.md)

### `num_batch`

Occurrences: 2

Context: ...oordinates for every example in the batch         num_batch = input_ids.shape[0]         predicted_answer_coo...

[View in documentation](tokenization_tapas.py_docs.md)

### `num_columns`

Occurrences: 22

Context: ... TapasTruncationStrategy.DO_NOT_TRUNCATE)         num_columns = self._get_num_columns(raw_table)         _, _, ...

[View in documentation](tokenization_tapas.py_docs.md)

### `num_indices`

Occurrences: 3

Context: ..., row_ids, col_index, row_index))                 num_indices = len(indices)                 if num_indices > 1...

[View in documentation](tokenization_tapas.py_docs.md)

### `num_rows`

Occurrences: 27

Context: ...answer_text = kwargs["prev_answer_text"]          num_rows = self._get_num_rows(raw_table, truncation != Tap...

[View in documentation](tokenization_tapas.py_docs.md)

### `num_tokens`

Occurrences: 18

Context: ... = self._get_num_columns(raw_table)         _, _, num_tokens = self._get_table_boundaries(tokenized_table)    ...

[View in documentation](tokenization_tapas.py_docs.md)

### `number_annotation_utils`

Occurrences: 4

Context: ...       input for the key param of the sort(). See number_annotation_utils._get_numeric_sort_key_fn for details          Arg...

[View in documentation](tokenization_tapas.py_docs.md)

### `number_annotation_utils.py`

Occurrences: 3

Context: ...numeric_value_spans   # Below: all functions from number_annotation_utils.py and 2 functions (namely filter_invalid_unicode # ...

[View in documentation](tokenization_tapas.py_docs.md)

### `number_utils`

Occurrences: 2

Context: ...cValueSpan]] = None   # Below: all functions from number_utils.py as well as 2 functions (namely get_all_spans a...

[View in documentation](tokenization_tapas.py_docs.md)

### `number_utils.py`

Occurrences: 2

Context: ...cValueSpan]] = None   # Below: all functions from number_utils.py as well as 2 functions (namely get_all_spans and ...

[View in documentation](tokenization_tapas.py_docs.md)

### `numeric_relations`

Occurrences: 9

Context: ..._labels`, `column_ranks`, `inv_column_ranks` and `numeric_relations`:      - segment_ids: indicate whether a token be...

[View in documentation](tokenization_tapas.py_docs.md)

### `numeric_spans`

Occurrences: 7

Context: ...e:             for numeric_value_span in question.numeric_spans:                 for value in numeric_value_span....

[View in documentation](tokenization_tapas.py_docs.md)

### `numeric_value`

Occurrences: 26

Context: ...        cell = row[col_index]             if cell.numeric_value is not None:                 table_numeric_values...

[View in documentation](tokenization_tapas.py_docs.md)

### `numeric_value_span`

Occurrences: 2

Context: ...s not None and table is not None:             for numeric_value_span in question.numeric_spans:                 for va...

[View in documentation](tokenization_tapas.py_docs.md)

### `numeric_value_spans`

Occurrences: 3

Context: ...ort(key=lambda span_value: span_value[0][0])      numeric_value_spans = []     for span, values in selected_spans:     ...

[View in documentation](tokenization_tapas.py_docs.md)

### `numeric_values`

Occurrences: 23

Context: ...ata, answer_text, answer_coordinates)             numeric_values = self._get_numeric_values(raw_table, column_ids,...

[View in documentation](tokenization_tapas.py_docs.md)

### `numeric_values_scale`

Occurrences: 13

Context: ...alues(raw_table, column_ids, row_ids)             numeric_values_scale = self._get_numeric_values_scale(raw_table, colum...

[View in documentation](tokenization_tapas.py_docs.md)

### `numpy`

Occurrences: 4

Context: ...aclass from typing import Optional, Union  import numpy as np  from ...tokenization_utils import PreTrain...

[View in documentation](tokenization_tapas.py_docs.md)

### `orig_tokens`

Occurrences: 2

Context: ...text = unicodedata.normalize("NFC", text)         orig_tokens = whitespace_tokenize(unicode_normalized_text)   ...

[View in documentation](tokenization_tapas.py_docs.md)

### `original_text`

Occurrences: 4

Context: ...ricValue] = None   @dataclass class Question:     original_text: str  # The original raw question string.     tex...

[View in documentation](tokenization_tapas.py_docs.md)

### `other_value`

Occurrences: 6

Context: ...index_to_values   def get_numeric_relation(value, other_value, sort_key_fn):     """Compares two values and ret...

[View in documentation](tokenization_tapas.py_docs.md)

### `out_string`

Occurrences: 2

Context: ...of tokens (string) in a single string."""         out_string = " ".join(tokens).replace(" ##", "").strip()    ...

[View in documentation](tokenization_tapas.py_docs.md)

### `output_tokens`

Occurrences: 7

Context: ...._run_split_on_punc(token, never_split))          output_tokens = whitespace_tokenize(" ".join(split_tokens))    ...

[View in documentation](tokenization_tapas.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 32

Context: ...eful for NER or token classification.             pad_to_multiple_of (`int`, *optional*):                 If set will ...

[View in documentation](tokenization_tapas.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ... of a sequence built with special tokens.         pad_token (`str`, *optional*, defaults to `"[PAD]"`):      ...

[View in documentation](tokenization_tapas.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ...input_ids"] = encoded_inputs["input_ids"] + [self.pad_token_id] * difference             elif padding_side == "l...

[View in documentation](tokenization_tapas.py_docs.md)

### `pad_token_type_id`

Occurrences: 2

Context: ...        encoded_inputs["token_type_ids"] + [[self.pad_token_type_id] * 7] * difference                     )         ...

[View in documentation](tokenization_tapas.py_docs.md)

### `padding_side`

Occurrences: 34

Context: ...pad_to_multiple_of: Optional[int] = None,         padding_side: Optional[str] = None,         return_tensors: Op...

[View in documentation](tokenization_tapas.py_docs.md)

### `padding_strategy`

Occurrences: 4

Context: ...        max_length: Optional[int] = None,         padding_strategy: PaddingStrategy = PaddingStrategy.DO_NOT_PAD,   ...

[View in documentation](tokenization_tapas.py_docs.md)

### `pandas`

Occurrences: 1

Context: ...e, logging   if is_pandas_available():     import pandas as pd  logger = logging.get_logger(__name__)   VO...

[View in documentation](tokenization_tapas.py_docs.md)

### `parse_text`

Occurrences: 3

Context: ...:         return text     return EMPTY_TEXT   def parse_text(text):     """     Extracts longest number and da...

[View in documentation](tokenization_tapas.py_docs.md)

### `predicted_aggregation_indices`

Occurrences: 3

Context: ...ll, i.e. (row index, column index).             - predicted_aggregation_indices (`list[int]`of length `batch_size`, *optional*, r...

[View in documentation](tokenization_tapas.py_docs.md)

### `predicted_answer_coordinates`

Occurrences: 5

Context: ... elements depending on the inputs:              - predicted_answer_coordinates (`list[list[[tuple]]` of length `batch_size`): Pr...

[View in documentation](tokenization_tapas.py_docs.md)

### `prediction_utils`

Occurrences: 1

Context: ...4df7aa988573350278b44c4dbe3f71b/tapas/experiments/prediction_utils.py#L288).          Args:             data (`dict`...

[View in documentation](tokenization_tapas.py_docs.md)

### `prepare_for_model`

Occurrences: 5

Context: ...dding         special tokens using the tokenizer `prepare_for_model` method.          Args:             token_ids_0 (...

[View in documentation](tokenization_tapas.py_docs.md)

### `prepend_batch_axis`

Occurrences: 7

Context: ...       return_tensors=return_tensors,             prepend_batch_axis=True,             return_attention_mask=return_at...

[View in documentation](tokenization_tapas.py_docs.md)

### `prev_answer_coordinates`

Occurrences: 7

Context: ...                 verbose=verbose,                 prev_answer_coordinates=answer_coordinates[index - 1] if index != 0 else ...

[View in documentation](tokenization_tapas.py_docs.md)

### `prev_answer_text`

Occurrences: 7

Context: ...dex - 1] if index != 0 else None,                 prev_answer_text=answer_text[index - 1] if index != 0 else None,  ...

[View in documentation](tokenization_tapas.py_docs.md)

### `prev_labels`

Occurrences: 7

Context: ...der: `segment_ids`,     `column_ids`, `row_ids`, `prev_labels`, `column_ranks`, `inv_column_ranks` and `numeric...

[View in documentation](tokenization_tapas.py_docs.md)

### `probabilities_example`

Occurrences: 2

Context: ...[]         for i in range(num_batch):             probabilities_example = probabilities[i].tolist()             segment_i...

[View in documentation](tokenization_tapas.py_docs.md)

### `queries_tokens`

Occurrences: 6

Context: ...ble_tokens = self._tokenize_table(table)          queries_tokens = []         for idx, query in enumerate(queries)...

[View in documentation](tokenization_tapas.py_docs.md)

### `query_ids`

Occurrences: 20

Context: ...   def create_attention_mask_from_sequences(self, query_ids: list[int], table_values: list[TableValue]) -> li...

[View in documentation](tokenization_tapas.py_docs.md)

### `query_tokens`

Occurrences: 19

Context: ...ount the max and min question length."""          query_tokens = self.tokenize(query)         if self.max_questi...

[View in documentation](tokenization_tapas.py_docs.md)

### `question_tokens`

Occurrences: 11

Context: ...         )      def _question_encoding_cost(self, question_tokens):         # Two extra spots of SEP and CLS.      ...

[View in documentation](tokenization_tapas.py_docs.md)

### `raw_queries`

Occurrences: 2

Context: ... self,         raw_table: "pd.DataFrame",         raw_queries: Union[             list[TextInput],             ...

[View in documentation](tokenization_tapas.py_docs.md)

### `raw_query`

Occurrences: 7

Context: ...s, answer_coordinates, answer_text)):             raw_query, query_tokens, answer_coords, answer_txt = exampl...

[View in documentation](tokenization_tapas.py_docs.md)

### `raw_table`

Occurrences: 12

Context: ...f _batch_prepare_for_model(         self,         raw_table: "pd.DataFrame",         raw_queries: Union[     ...

[View in documentation](tokenization_tapas.py_docs.md)

### `relation_set_index`

Occurrences: 3

Context: ...in cell_indices_to_relations.items():             relation_set_index = 0             for relation in relations:       ...

[View in documentation](tokenization_tapas.py_docs.md)

### `return_attention_mask`

Occurrences: 35

Context: ...rn_token_type_ids: Optional[bool] = None,         return_attention_mask: Optional[bool] = None,         return_overflowin...

[View in documentation](tokenization_tapas.py_docs.md)

### `return_length`

Occurrences: 22

Context: ...    return_offsets_mapping: bool = False,         return_length: bool = False,         verbose: bool = True,     ...

[View in documentation](tokenization_tapas.py_docs.md)

### `return_offset_mapping`

Occurrences: 2

Context: ...      raise NotImplementedError(                 "return_offset_mapping is not available when using Python tokenizers. " ...

[View in documentation](tokenization_tapas.py_docs.md)

### `return_offsets_mapping`

Occurrences: 17

Context: ...return_special_tokens_mask: bool = False,         return_offsets_mapping: bool = False,         return_length: bool = Fals...

[View in documentation](tokenization_tapas.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 13

Context: ...rn_attention_mask: Optional[bool] = None,         return_overflowing_tokens: bool = False,         return_special_tokens_mask...

[View in documentation](tokenization_tapas.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 22

Context: ... return_overflowing_tokens: bool = False,         return_special_tokens_mask: bool = False,         return_offsets_mapping: bo...

[View in documentation](tokenization_tapas.py_docs.md)

### `return_tensors`

Occurrences: 26

Context: ... compute capability `>= 7.5` (Volta).             return_tensors (`str` or [`~utils.TensorType`], *optional*):    ...

[View in documentation](tokenization_tapas.py_docs.md)

### `return_token_type_ids`

Occurrences: 28

Context: ... Optional[Union[str, TensorType]] = None,         return_token_type_ids: Optional[bool] = None,         return_attention_...

[View in documentation](tokenization_tapas.py_docs.md)

### `row_id`

Occurrences: 6

Context: ....namedtuple("TokenValue", ["token", "column_id", "row_id"])   @dataclass(frozen=True) class TokenCoordinat...

[View in documentation](tokenization_tapas.py_docs.md)

### `row_ids`

Occurrences: 52

Context: ...  tokens: list[str]     column_ids: list[int]     row_ids: list[int]     segment_ids: list[int]   def _is_i...

[View in documentation](tokenization_tapas.py_docs.md)

### `row_ids_example`

Occurrences: 3

Context: ... segment_ids_example = segment_ids[i]             row_ids_example = row_ids[i]             column_ids_example = col...

[View in documentation](tokenization_tapas.py_docs.md)

### `row_index`

Occurrences: 48

Context: ...class TokenCoordinates:     column_index: int     row_index: int     token_index: int   @dataclass class Toke...

[View in documentation](tokenization_tapas.py_docs.md)

### `row_index_to_values`

Occurrences: 6

Context: ...rn _sort_key_fn   def _consolidate_numeric_values(row_index_to_values, min_consolidation_fraction, debug_info):     """...

[View in documentation](tokenization_tapas.py_docs.md)

### `save_directory`

Occurrences: 4

Context: ... return out_string      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_tapas.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...", "").strip()         return out_string      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_tapas.py_docs.md)

### `seg_index`

Occurrences: 2

Context: ...ge(1 + len(text) - len(segment)):             for seg_index, seg_token in enumerate(segment):                ...

[View in documentation](tokenization_tapas.py_docs.md)

### `seg_token`

Occurrences: 2

Context: ...text) - len(segment)):             for seg_index, seg_token in enumerate(segment):                 if text[in...

[View in documentation](tokenization_tapas.py_docs.md)

### `segment_id`

Occurrences: 2

Context: ...for i, p in enumerate(probabilities):             segment_id = segment_ids[i]             col = column_ids[i] ...

[View in documentation](tokenization_tapas.py_docs.md)

### `segment_ids`

Occurrences: 22

Context: ... column_ids: list[int]     row_ids: list[int]     segment_ids: list[int]   def _is_inner_wordpiece(token: str):...

[View in documentation](tokenization_tapas.py_docs.md)

### `segment_ids_example`

Occurrences: 2

Context: ...s_example = probabilities[i].tolist()             segment_ids_example = segment_ids[i]             row_ids_example = ro...

[View in documentation](tokenization_tapas.py_docs.md)

### `selected_span`

Occurrences: 3

Context: ...ns = []     for span, value in spans:         for selected_span, _ in selected_spans:             if selected_spa...

[View in documentation](tokenization_tapas.py_docs.md)

### `selected_spans`

Occurrences: 5

Context: ...span_length_key(span_value[0]), reverse=True)     selected_spans = []     for span, value in spans:         for se...

[View in documentation](tokenization_tapas.py_docs.md)

### `selected_tokens`

Occurrences: 4

Context: ...kenizedTable:     rows: list[list[list[str]]]     selected_tokens: list[TokenCoordinates]   @dataclass(frozen=True)...

[View in documentation](tokenization_tapas.py_docs.md)

### `sep_token`

Occurrences: 5

Context: ...set to be this             token instead.         sep_token (`str`, *optional*, defaults to `"[SEP]"`):      ...

[View in documentation](tokenization_tapas.py_docs.md)

### `sep_token_id`

Occurrences: 1

Context: ... return [self.cls_token_id] + token_ids_0 + [self.sep_token_id] + token_ids_1      def get_special_tokens_mask( ...

[View in documentation](tokenization_tapas.py_docs.md)

### `seq_len`

Occurrences: 1

Context: ...w ids and column ids of batch. Shape (batch_size, seq_len)         input_ids = data["input_ids"]         se...

[View in documentation](tokenization_tapas.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...    logits (`torch.Tensor` of shape `(batch_size, sequence_length)`):                 Tensor containing the logits ...

[View in documentation](tokenization_tapas.py_docs.md)

### `sort_key_fn`

Occurrences: 6

Context: ...lues(table, column_index)                         sort_key_fn = self._get_numeric_sort_key_fn(table_numeric_val...

[View in documentation](tokenization_tapas.py_docs.md)

### `span_dict`

Occurrences: 8

Context: ... List of longest numeric value spans.     """     span_dict = collections.defaultdict(list)     for match in ...

[View in documentation](tokenization_tapas.py_docs.md)

### `span_text`

Occurrences: 8

Context: ... match in _NUMBER_PATTERN.finditer(text):         span_text = text[match.start() : match.end()]         numbe...

[View in documentation](tokenization_tapas.py_docs.md)

### `span_value`

Occurrences: 4

Context: ...     spans = sorted(span_dict.items(), key=lambda span_value: _get_span_length_key(span_value[0]), reverse=Tru...

[View in documentation](tokenization_tapas.py_docs.md)

### `special_tokens_mask`

Occurrences: 8

Context: ...d_special_tokens:                 encoded_inputs["special_tokens_mask"] = self.get_special_tokens_mask(query_ids, table...

[View in documentation](tokenization_tapas.py_docs.md)

### `split_tokens`

Occurrences: 8

Context: ...eturn [self.additional_special_tokens[0]]         split_tokens = []         if self.do_basic_tokenize:          ...

[View in documentation](tokenization_tapas.py_docs.md)

### `start_index`

Occurrences: 2

Context: ...or not text[index + 1].isalnum():             for start_index in start_indexes[-max_ngram_length:]:            ...

[View in documentation](tokenization_tapas.py_docs.md)

### `start_indexes`

Occurrences: 3

Context: ...    Spans, tuples of begin-end index.     """     start_indexes = []     for index, char in enumerate(text):     ...

[View in documentation](tokenization_tapas.py_docs.md)

### `start_new_word`

Occurrences: 4

Context: ...         chars = list(text)         i = 0         start_new_word = True         output = []         while i < len(...

[View in documentation](tokenization_tapas.py_docs.md)

### `strip_accents`

Occurrences: 12

Context: ...om/huggingface/transformers/issues/328)).         strip_accents (`bool`, *optional*):             Whether or not ...

[View in documentation](tokenization_tapas.py_docs.md)

### `strip_column_names`

Occurrences: 7

Context: ...nal*):             Max row id to extract.         strip_column_names (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_tapas.py_docs.md)

### `sub_tokens`

Occurrences: 3

Context: ... is_bad = False             start = 0             sub_tokens = []             while start < len(chars):       ...

[View in documentation](tokenization_tapas.py_docs.md)

### `table.`

Occurrences: 25

Context: ...   # tokenize cell values         for idx, row in table.iterrows():             tokenized_row = []        ...

[View in documentation](tokenization_tapas.py_docs.md)

### `table_column_ids`

Occurrences: 2

Context: ...column token type IDs values.         """         table_column_ids = list(zip(*table_values))[1] if table_values els...

[View in documentation](tokenization_tapas.py_docs.md)

### `table_data`

Occurrences: 10

Context: ...ncation_strategy=truncation             )         table_data = list(self._get_table_values(tokenized_table, nu...

[View in documentation](tokenization_tapas.py_docs.md)

### `table_id`

Occurrences: 6

Context: ...: add table id support     if not hasattr(table, "table_id"):         table.table_id = 0      for row_index,...

[View in documentation](tokenization_tapas.py_docs.md)

### `table_ids`

Occurrences: 8

Context: ...egment token type IDs values.         """         table_ids = list(zip(*table_values))[0] if table_values els...

[View in documentation](tokenization_tapas.py_docs.md)

### `table_numeric_values`

Occurrences: 16

Context: ...et_column_values(self, table, col_index):         table_numeric_values = {}         for row_index, row in table.iterrows...

[View in documentation](tokenization_tapas.py_docs.md)

### `table_numeric_values_inv`

Occurrences: 4

Context: ...in table_numeric_values.items()}                  table_numeric_values_inv = collections.defaultdict(list)                 f...

[View in documentation](tokenization_tapas.py_docs.md)

### `table_row_ids`

Occurrences: 2

Context: ...he row token type IDs values.         """         table_row_ids = list(zip(*table_values))[2] if table_values els...

[View in documentation](tokenization_tapas.py_docs.md)

### `table_tokens`

Occurrences: 4

Context: ...        **kwargs,     ) -> BatchEncoding:         table_tokens = self._tokenize_table(table)          queries_to...

[View in documentation](tokenization_tapas.py_docs.md)

### `table_values`

Occurrences: 15

Context: ...n_mask_from_sequences(self, query_ids: list[int], table_values: list[TableValue]) -> list[int]:         """     ...

[View in documentation](tokenization_tapas.py_docs.md)

### `tensor_type`

Occurrences: 2

Context: ...     batch_outputs = BatchEncoding(batch_outputs, tensor_type=return_tensors)          return batch_outputs    ...

[View in documentation](tokenization_tapas.py_docs.md)

### `text_utils`

Occurrences: 4

Context: ...ely get_all_spans and normalize_for_match) # from text_utils.py of the original implementation. URL's: # - htt...

[View in documentation](tokenization_tapas.py_docs.md)

### `text_utils.py`

Occurrences: 4

Context: ...ely get_all_spans and normalize_for_match) # from text_utils.py of the original implementation. URL's: # - https:...

[View in documentation](tokenization_tapas.py_docs.md)

### `tf_example_utils`

Occurrences: 1

Context: ...] * len(column_ids)          # original code from tf_example_utils.py of the original implementation         if tabl...

[View in documentation](tokenization_tapas.py_docs.md)

### `tf_example_utils.py`

Occurrences: 1

Context: ...] * len(column_ids)          # original code from tf_example_utils.py of the original implementation         if table i...

[View in documentation](tokenization_tapas.py_docs.md)

### `token`

Occurrences: 97

Context: ...bleValue = collections.namedtuple("TokenValue", ["token", "column_id", "row_id"])   @dataclass(frozen=Tru...

[View in documentation](tokenization_tapas.py_docs.md)

### `token_budget`

Occurrences: 2

Context: ... that can be squeezed into the budget."""         token_budget = self._get_token_budget(question_tokens, max_len...

[View in documentation](tokenization_tapas.py_docs.md)

### `token_coordinates`

Occurrences: 3

Context: ...    tokenized_rows.append(tokenized_row)          token_coordinates = []         for row_index, row in enumerate(toke...

[View in documentation](tokenization_tapas.py_docs.md)

### `token_index`

Occurrences: 15

Context: ...tes:     column_index: int     row_index: int     token_index: int   @dataclass class TokenizedTable:     rows:...

[View in documentation](tokenization_tapas.py_docs.md)

### `token_type_ids`

Occurrences: 17

Context: ...ise ValueError(                 "Asking to return token_type_ids while setting add_special_tokens to False "      ...

[View in documentation](tokenization_tapas.py_docs.md)

### `token_types`

Occurrences: 4

Context: ...np.exp(-logits)) * data["attention_mask"]         token_types = [             "segment_ids",             "colum...

[View in documentation](tokenization_tapas.py_docs.md)

### `tokenization_bert`

Occurrences: 2

Context: ...dictions   # Copied from transformers.models.bert.tokenization_bert.BasicTokenizer class BasicTokenizer:     """     ...

[View in documentation](tokenization_tapas.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...tokenization_utils import PreTrainedTokenizer, _is_control, _is_punc...

[View in documentation](tokenization_tapas.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ..._control, _is_punctuation, _is_whitespace from ...tokenization_utils_base import (     ENCODE_KWARGS_DOCSTRING,     VERY_LA...

[View in documentation](tokenization_tapas.py_docs.md)

### `tokenize`

Occurrences: 17

Context: ...g it on whitespace)                 which it will tokenize. This is useful for NER or token classification. ...

[View in documentation](tokenization_tapas.py_docs.md)

### `tokenize_chinese_chars`

Occurrences: 11

Context: ... values include "", "n/a", "nan" and "?".         tokenize_chinese_chars (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_tapas.py_docs.md)

### `tokenized_row`

Occurrences: 7

Context: ....         """         tokenized_rows = []         tokenized_row = []         # tokenize column headers         fo...

[View in documentation](tokenization_tapas.py_docs.md)

### `tokenized_rows`

Occurrences: 5

Context: ...able`: TokenizedTable object.         """         tokenized_rows = []         tokenized_row = []         # tokeniz...

[View in documentation](tokenization_tapas.py_docs.md)

### `tokenized_table`

Occurrences: 22

Context: ...          table,             queries,             tokenized_table=table_tokens,             queries_tokens=queries_...

[View in documentation](tokenization_tapas.py_docs.md)

### `transformers.models.bert.tokenization_bert.BasicTokenizer`

Occurrences: 1

Context: ... converting logits to predictions   # Copied from transformers.models.bert.tokenization_bert.BasicTokenizer class BasicTokenizer:     """     Constructs a Ba...

[View in documentation](tokenization_tapas.py_docs.md)

### `transformers.models.bert.tokenization_bert.WordpieceTokenizer`

Occurrences: 1

Context: ...r)         return "".join(output)   # Copied from transformers.models.bert.tokenization_bert.WordpieceTokenizer class WordpieceTokenizer:     """Runs WordPiece t...

[View in documentation](tokenization_tapas.py_docs.md)

### `truncation_strategy`

Occurrences: 9

Context: ...kenized_table, num_rows, num_columns, max_length, truncation_strategy=truncation             )         table_data = lis...

[View in documentation](tokenization_tapas.py_docs.md)

### `tuple_index`

Occurrences: 2

Context: ...      assert isinstance(value, tuple)         for tuple_index, inner_value in enumerate(value):             if ...

[View in documentation](tokenization_tapas.py_docs.md)

### `type_counts`

Occurrences: 5

Context: ...list if values can't be consolidated.     """     type_counts = collections.Counter()     for numeric_values in...

[View in documentation](tokenization_tapas.py_docs.md)

### `typing`

Occurrences: 1

Context: ... Generator from dataclasses import dataclass from typing import Optional, Union  import numpy as np  from ...

[View in documentation](tokenization_tapas.py_docs.md)

### `unicode_normalized_text`

Occurrences: 2

Context: ...nicode codepoints as different characters         unicode_normalized_text = unicodedata.normalize("NFC", text)         orig...

[View in documentation](tokenization_tapas.py_docs.md)

### `unicodedata`

Occurrences: 4

Context: ... itertools import math import os import re import unicodedata from collections.abc import Callable, Generator f...

[View in documentation](tokenization_tapas.py_docs.md)

### `unique_values`

Occurrences: 3

Context: ...ues_inv[value].append(row_index)                  unique_values = sorted(table_numeric_values_inv.keys())        ...

[View in documentation](tokenization_tapas.py_docs.md)

### `unk_token`

Occurrences: 13

Context: ...when             `do_basic_tokenize=True`         unk_token (`str`, *optional*, defaults to `"[UNK]"`):      ...

[View in documentation](tokenization_tapas.py_docs.md)

### `update_answer_coordinates`

Occurrences: 7

Context: ...dd empty strings instead of column names.         update_answer_coordinates (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_tapas.py_docs.md)

### `valid_indexes`

Occurrences: 4

Context: ...s the primitive type     # is a float triple.     valid_indexes = set(range(_DATE_TUPLE_SIZE))      for numeric_v...

[View in documentation](tokenization_tapas.py_docs.md)

### `valid_query`

Occurrences: 4

Context: ...  # Input type checking for clearer error         valid_query = False          # Check that query has a valid t...

[View in documentation](tokenization_tapas.py_docs.md)

### `valid_types`

Occurrences: 5

Context: ...values} {max_count}', 100)         return {}      valid_types = set()     for value_type, count in type_counts....

[View in documentation](tokenization_tapas.py_docs.md)

### `value_tuple`

Occurrences: 5

Context: ...t None:         date = numeric_value.date         value_tuple = [None, None, None]         # All dates fields a...

[View in documentation](tokenization_tapas.py_docs.md)

### `value_type`

Occurrences: 4

Context: ...f"No common value type in {numeric_values}")      value_type = next(iter(value_types))     if value_type == NU...

[View in documentation](tokenization_tapas.py_docs.md)

### `value_types`

Occurrences: 3

Context: ... a common type or are not comparable.     """     value_types = _get_all_types(numeric_values)     if len(value...

[View in documentation](tokenization_tapas.py_docs.md)

### `values_scale`

Occurrences: 1

Context: ..._ranks, inv_column_ranks, numeric_values, numeric values_scale and numeric_relations in # prepare_for_model of T...

[View in documentation](tokenization_tapas.py_docs.md)

### `vocab_file`

Occurrences: 14

Context: ...ging.get_logger(__name__)   VOCAB_FILES_NAMES = {"vocab_file": "vocab.txt"}   class TapasTruncationStrategy(Ex...

[View in documentation](tokenization_tapas.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...facts like             extra spaces.     """      vocab_files_names = VOCAB_FILES_NAMES      def __init__(         se...

[View in documentation](tokenization_tapas.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...ic_tokenizer.do_lower_case      @property     def vocab_size(self):         return len(self.vocab)      def ge...

[View in documentation](tokenization_tapas.py_docs.md)

### `whitespace_tokenize`

Occurrences: 4

Context: ...      vocab[token] = index     return vocab   def whitespace_tokenize(text):     """Runs basic whitespace cleaning and ...

[View in documentation](tokenization_tapas.py_docs.md)

### `word_begin_index`

Occurrences: 5

Context: ...         token = cell[tc.token_index]             word_begin_index = tc.token_index             # Don't add partial ...

[View in documentation](tokenization_tapas.py_docs.md)

### `wordpiece_tokenizer`

Occurrences: 3

Context: ...accents=strip_accents,             )         self.wordpiece_tokenizer = WordpieceTokenizer(vocab=self.vocab, unk_token=...

[View in documentation](tokenization_tapas.py_docs.md)

