# Keywords: tokenization_layoutlmv3.py

**File**: `src/transformers/models/layoutlmv3/tokenization_layoutlmv3.py`
**Keywords extracted**: 182

---

## Keyword Index

### `AddedToken`

Occurrences: 8

Context: ...rt regex as re  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...tokenization_utils_b...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `BatchEncoding`

Occurrences: 12

Context: ...izer from ...tokenization_utils_base import (     BatchEncoding,     EncodedInput,     PreTokenizedInput,     Tex...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 1

Context: ...ch is the `ignore_index` of PyTorch's             CrossEntropyLoss.         only_label_first_subword (`bool`, *optio...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `EncodedInput`

Occurrences: 2

Context: ...zation_utils_base import (     BatchEncoding,     EncodedInput,     PreTokenizedInput,     TextInput,     TextIn...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `LayoutLMv3Tokenizer`

Occurrences: 4

Context: ...        prev_char = char     return pairs   class LayoutLMv3Tokenizer(PreTrainedTokenizer):     r"""     Construct a La...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `NotImplementedError`

Occurrences: 2

Context: ...     if return_offsets_mapping:             raise NotImplementedError(                 "return_offset_mapping is not av...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `Optional`

Occurrences: 89

Context: ...rom functools import lru_cache from typing import Optional, Union  import regex as re  from ...tokenization_...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `PaddingStrategy`

Occurrences: 24

Context: ...r,     TruncationStrategy, ) from ...utils import PaddingStrategy, TensorType, add_end_docstrings, logging   logger...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `PreTokenizedInput`

Occurrences: 15

Context: ...import (     BatchEncoding,     EncodedInput,     PreTokenizedInput,     TextInput,     TextInputPair,     Truncation...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...re  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...tokenization_utils_base import (     Batc...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 2

Context: ...one deriving from "                 "transformers.PreTrainedTokenizerFast."             )          batch_outputs = self._ba...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ...ble values are:                  - `'pt'`: Return PyTorch `torch.Tensor` objects.                 - `'np'`:...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `RobertaTokenizer`

Occurrences: 11

Context: ... transformers.models.roberta.tokenization_roberta.RobertaTokenizer.vocab_size     def vocab_size(self):         retu...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `TensorType`

Occurrences: 10

Context: ...Strategy, ) from ...utils import PaddingStrategy, TensorType, add_end_docstrings, logging   logger = logging.g...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `TextInput`

Occurrences: 9

Context: ...ing,     EncodedInput,     PreTokenizedInput,     TextInput,     TextInputPair,     TruncationStrategy, ) fro...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `TextInputPair`

Occurrences: 3

Context: ...dInput,     PreTokenizedInput,     TextInput,     TextInputPair,     TruncationStrategy, ) from ...utils import P...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `TruncationStrategy`

Occurrences: 26

Context: ...nizedInput,     TextInput,     TextInputPair,     TruncationStrategy, ) from ...utils import PaddingStrategy, TensorTy...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `ValueError`

Occurrences: 12

Context: ...  j = word.index(first, i)                 except ValueError:                     new_word.extend(word[i:])   ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `WordPiece`

Occurrences: 1

Context: ...Mv2, but RoBERTa-like BPE tokenization instead of WordPiece."""  import json import os from functools import ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `__call__`

Occurrences: 3

Context: ...tlmv2.tokenization_layoutlmv2.LayoutLMv2Tokenizer.__call__     def __call__(         self,         text: Uni...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... ["input_ids", "attention_mask", "bbox"]      def __init__(         self,         vocab_file,         merges...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `_batch_encode_plus`

Occurrences: 3

Context: ...         **kwargs,         )          return self._batch_encode_plus(             batch_text_or_text_pairs=batch_text_...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `_batch_prepare_for_model`

Occurrences: 3

Context: ...ast."             )          batch_outputs = self._batch_prepare_for_model(             batch_text_or_text_pairs=batch_text_...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `_convert_id_to_token`

Occurrences: 2

Context: ...els.roberta.tokenization_roberta.RobertaTokenizer._convert_id_to_token     def _convert_id_to_token(self, index):       ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `_convert_token_to_id`

Occurrences: 2

Context: ...els.roberta.tokenization_roberta.RobertaTokenizer._convert_token_to_id     def _convert_token_to_id(self, token):       ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `_encode_plus`

Occurrences: 3

Context: ...         **kwargs,         )          return self._encode_plus(             text=text,             boxes=boxes, ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `_is_valid_text_input`

Occurrences: 2

Context: ...Input type checking for clearer error         def _is_valid_text_input(t):             if isinstance(t, str):           ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `_pad`

Occurrences: 2

Context: ...tlmv2.tokenization_layoutlmv2.LayoutLMv2Tokenizer._pad     def _pad(         self,         encoded_input...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `_tokenize`

Occurrences: 2

Context: ...els.roberta.tokenization_roberta.RobertaTokenizer._tokenize     def _tokenize(self, text):         """Tokeniz...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `add_end_docstrings`

Occurrences: 7

Context: ...from ...utils import PaddingStrategy, TensorType, add_end_docstrings, logging   logger = logging.get_logger(__name__) ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `add_prefix_space`

Occurrences: 10

Context: ...oken which the model will try to predict.         add_prefix_space (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `add_special_tokens`

Occurrences: 32

Context: ...UTLMV3_ENCODE_KWARGS_DOCSTRING = r"""             add_special_tokens (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `added_tokens_encoder`

Occurrences: 2

Context: ...ct(self.encoder).copy()         vocab.update(self.added_tokens_encoder)         return vocab      # Copied from transfor...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `attention_mask`

Occurrences: 10

Context: ...onal word labels to     token-level `input_ids`, `attention_mask`, `token_type_ids`, `bbox`, and optional `labels`...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `attribute`

Occurrences: 1

Context: ...           Default value is picked from the class attribute of the same name.             return_attention_ma...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `batch_encode_plus`

Occurrences: 3

Context: ...ol(text_pair is not None)             return self.batch_encode_plus(                 batch_text_or_text_pairs=batch_t...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `batch_ids_pairs`

Occurrences: 1

Context: ...or overflowing tokens.          Args:             batch_ids_pairs: list of tokenized input ids or input ids pairs  ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `batch_outputs`

Occurrences: 13

Context: ....PreTrainedTokenizerFast."             )          batch_outputs = self._batch_prepare_for_model(             batc...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `batch_text_or_text_pair`

Occurrences: 4

Context: ...ip(batch_text_or_text_pairs, boxes)):             batch_text_or_text_pair, boxes_example = example             outputs = se...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `batch_text_or_text_pairs`

Occurrences: 11

Context: ... {len(text_pair)}."                 )             batch_text_or_text_pairs = list(zip(text, text_pair)) if text_pair is not ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `bos_token`

Occurrences: 8

Context: ....html#bytes.decode) for more information.         bos_token (`str`, *optional*, defaults to `"<s>"`):        ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `boxes_example`

Occurrences: 4

Context: ...ount of examples")             for words_example, boxes_example in zip(words, boxes):                 if len(word...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `bpe_merges`

Occurrences: 5

Context: ..., encoding="utf-8") as merges_handle:             bpe_merges = merges_handle.read().split("\n")[1:-1]         ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `bpe_ranks`

Occurrences: 4

Context: ...ge.split()) for merge in bpe_merges]         self.bpe_ranks = dict(zip(bpe_merges, range(len(bpe_merges))))  ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `bpe_token`

Occurrences: 2

Context: ...spaces in our case)             bpe_tokens.extend(bpe_token for bpe_token in self.bpe(token).split(" "))     ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `bpe_tokens`

Occurrences: 5

Context: ..., text):         """Tokenize a string."""         bpe_tokens = []         for token in re.findall(self.pat, te...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 3

Context: ...els.roberta.tokenization_roberta.RobertaTokenizer.build_inputs_with_special_tokens     def build_inputs_with_special_tokens(        ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `byte_decoder`

Occurrences: 2

Context: ...lf.byte_encoder = bytes_to_unicode()         self.byte_decoder = {v: k for k, v in self.byte_encoder.items()}   ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `byte_encoder`

Occurrences: 3

Context: ...  # how to handle errors in decoding         self.byte_encoder = bytes_to_unicode()         self.byte_decoder = ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `bytes_to_unicode`

Occurrences: 3

Context: ... transformers.models.roberta.tokenization_roberta.bytes_to_unicode def bytes_to_unicode():     """     Returns list ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `cls_token`

Occurrences: 9

Context: ...g of             sequence. The token used is the `cls_token`.              </Tip>          eos_token (`str`, ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `cls_token_box`

Occurrences: 7

Context: ...ginning of words by the preceding space).         cls_token_box (`list[int]`, *optional*, defaults to `[0, 0, 0, ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `cls_token_id`

Occurrences: 3

Context: ... if token_ids_1 is None:             return [self.cls_token_id] + token_ids_0 + [self.sep_token_id]         cls ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 4

Context: ...       # Create ids + pair_ids         ids = self.convert_tokens_to_ids(tokens)         pair_ids = self.convert_tokens_to...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 2

Context: ...els.roberta.tokenization_roberta.RobertaTokenizer.convert_tokens_to_string     def convert_tokens_to_string(self, tokens):  ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `create_token_type_ids_from_sequences`

Occurrences: 3

Context: ...els.roberta.tokenization_roberta.RobertaTokenizer.create_token_type_ids_from_sequences     def create_token_type_ids_from_sequences(    ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `do_not_pad`

Occurrences: 2

Context: ...t is not provided.                 - `False` or `'do_not_pad'` (default): No padding (i.e., can output a batch...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `do_not_truncate`

Occurrences: 3

Context: ...airs) is provided.                 - `False` or `'do_not_truncate'` (default): No truncation (i.e., can output batc...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `encode`

Occurrences: 5

Context: ...lts to `True`):                 Whether or not to encode the sequences with the special tokens relative to...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `encode_plus`

Occurrences: 4

Context: ...          )         else:             return self.encode_plus(                 text=text,                 text_...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `encoded_inputs`

Occurrences: 55

Context: ...ue,         **kwargs,     ) -> list[int]:         encoded_inputs = self.encode_plus(             text=text,       ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `ensure_ascii`

Occurrences: 1

Context: ...son.dumps(self.encoder, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          index = 0         with op...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `eos_token`

Occurrences: 8

Context: ... is the `cls_token`.              </Tip>          eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `error_msg`

Occurrences: 4

Context: ...kens_to_remove]             else:                 error_msg = (                     f"We need to remove {num_...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `file_utils`

Occurrences: 2

Context: ...r model.             padding (`bool`, `str` or [`~file_utils.PaddingStrategy`], *optional*, defaults to `False...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `filename_prefix`

Occurrences: 5

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `functools`

Occurrences: 1

Context: ...tead of WordPiece."""  import json import os from functools import lru_cache from typing import Optional, Uni...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...e, add_end_docstrings, logging   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {     "vocab_file"...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `get_pairs`

Occurrences: 4

Context: ... transformers.models.roberta.tokenization_roberta.get_pairs def get_pairs(word):     """     Return set of sy...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 4

Context: ...els.roberta.tokenization_roberta.RobertaTokenizer.get_special_tokens_mask     def get_special_tokens_mask(         self, to...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `get_vocab`

Occurrences: 2

Context: ...els.roberta.tokenization_roberta.RobertaTokenizer.get_vocab     def get_vocab(self):         vocab = dict(sel...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...r padding tokens. Defaults to -100, which is the `ignore_index` of PyTorch's             CrossEntropyLoss.      ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `input_ids`

Occurrences: 6

Context: ...oxes and optional word labels to     token-level `input_ids`, `attention_mask`, `token_type_ids`, `bbox`, and...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `is_batched`

Occurrences: 4

Context: ... )          if text_pair is not None:             is_batched = isinstance(text, (list, tuple))         else:  ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `is_pair`

Occurrences: 12

Context: ...)) if text_pair is not None else text             is_pair = bool(text_pair is not None)             return ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `is_split_into_words`

Occurrences: 2

Context: ...[0]      def prepare_for_tokenization(self, text, is_split_into_words=False, **kwargs):         add_prefix_space = kwar...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `json`

Occurrences: 4

Context: ...BPE tokenization instead of WordPiece."""  import json import os from functools import lru_cache from ty...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `len_ids`

Occurrences: 2

Context: ...        pair = bool(pair_ids is not None)         len_ids = len(ids)         len_pair_ids = len(pair_ids) i...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `len_pair_ids`

Occurrences: 2

Context: ...s is not None)         len_ids = len(ids)         len_pair_ids = len(pair_ids) if pair else 0         total_len ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `longest_first`

Occurrences: 10

Context: ... following values:                  - `True` or `'longest_first'`: Truncate to a maximum length specified with th...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `lru_cache`

Occurrences: 2

Context: ...."""  import json import os from functools import lru_cache from typing import Optional, Union  import regex ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `mask_token`

Occurrences: 8

Context: ... batching sequences of different lengths.         mask_token (`str`, *optional*, defaults to `"<mask>"`):     ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `max_length`

Occurrences: 68

Context: ...       sequence if provided).                 - `'max_length'`: Pad to a maximum length specified with the arg...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `merge_file`

Occurrences: 4

Context: ...VOCAB_FILES_NAMES["vocab_file"]         )         merge_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `merges_file`

Occurrences: 5

Context: ...ES_NAMES = {     "vocab_file": "vocab.json",     "merges_file": "merges.txt", }   LAYOUTLMV3_ENCODE_KWARGS_DOCS...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `merges_handle`

Occurrences: 2

Context: ...      with open(merges_file, encoding="utf-8") as merges_handle:             bpe_merges = merges_handle.read().sp...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `model`

Occurrences: 32

Context: ...quences with the special tokens relative to their model.             padding (`bool`, `str` or [`~file_ut...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `model_input_names`

Occurrences: 7

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask", "bbox"]      de...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `multiple`

Occurrences: 4

Context: ...                If set will pad the sequence to a multiple of the provided value. This is especially useful ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `needs_to_be_padded`

Occurrences: 2

Context: ...o_multiple_of) + 1) * pad_to_multiple_of          needs_to_be_padded = padding_strategy != PaddingStrategy.DO_NOT_PAD ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `new_word`

Occurrences: 8

Context: ...ak             first, second = bigram             new_word = []             i = 0             while i < len(...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `no_split_token`

Occurrences: 2

Context: ...0].isspace())             and sum(text.startswith(no_split_token) for no_split_token in self.added_tokens_encoder)...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `num_special_tokens_to_add`

Occurrences: 1

Context: ...       total_len = len_ids + len_pair_ids + (self.num_special_tokens_to_add(pair=pair) if add_special_tokens else 0)         ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `num_tokens_to_remove`

Occurrences: 16

Context: ...s,                 labels=labels,                 num_tokens_to_remove=total_len - max_length,                 truncatio...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `num_truncated_tokens`

Occurrences: 1

Context: ... = overflowing_labels             encoded_inputs["num_truncated_tokens"] = total_len - max_length          # Add special...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `only_first`

Occurrences: 5

Context: ... batch of pairs) is provided.                 - `'only_first'`: Truncate to a maximum length specified with th...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `only_label_first_subword`

Occurrences: 7

Context: ...f PyTorch's             CrossEntropyLoss.         only_label_first_subword (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `only_second`

Occurrences: 5

Context: ... batch of pairs) is provided.                 - `'only_second'`: Truncate to a maximum length specified with th...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `overflowing_labels`

Occurrences: 7

Context: ...= []         overflowing_token_boxes = []         overflowing_labels = []         if truncation_strategy != Truncation...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `overflowing_token_boxes`

Occurrences: 8

Context: ...ce length         overflowing_tokens = []         overflowing_token_boxes = []         overflowing_labels = []         if t...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `overflowing_tokens`

Occurrences: 8

Context: ... # Truncation: Handle max sequence length         overflowing_tokens = []         overflowing_token_boxes = []        ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `pad_to_max_length`

Occurrences: 3

Context: ...ackward compatibility for 'truncation_strategy', 'pad_to_max_length'         padding_strategy, truncation_strategy, m...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 41

Context: ...nes the number of overlapping tokens.             pad_to_multiple_of (`int`, *optional*):                 If set will ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `pad_token`

Occurrences: 8

Context: ...set to be this             token instead.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `pad_token_box`

Occurrences: 9

Context: ...g box to use for the special [SEP] token.         pad_token_box (`list[int]`, *optional*, defaults to `[0, 0, 0, ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ...lf.model_input_names[0]] = required_input + [self.pad_token_id] * difference             elif padding_side == "l...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `pad_token_label`

Occurrences: 11

Context: ...g box to use for the special [PAD] token.         pad_token_label (`int`, *optional*, defaults to -100):           ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `pad_token_type_id`

Occurrences: 2

Context: ...         encoded_inputs["token_type_ids"] + [self.pad_token_type_id] * difference                     )              ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `padding_side`

Occurrences: 37

Context: ...pad_to_multiple_of: Optional[int] = None,         padding_side: Optional[str] = None,         return_tensors: Op...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `padding_strategy`

Occurrences: 20

Context: ...truncation_strategy', 'pad_to_max_length'         padding_strategy, truncation_strategy, max_length, kwargs = self._...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `pair_ids`

Occurrences: 30

Context: ...[box] * len(word_tokens))          # Create ids + pair_ids         ids = self.convert_tokens_to_ids(tokens) ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `pair_token_boxes`

Occurrences: 19

Context: ...pair_tokens = []         token_boxes = []         pair_token_boxes = []         labels = []          if text_pair is...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `pair_tokens`

Occurrences: 4

Context: ... **kwargs,         )          tokens = []         pair_tokens = []         token_boxes = []         pair_token_...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `prepare_for_model`

Occurrences: 4

Context: ...dding         special tokens using the tokenizer `prepare_for_model` method.          Args:             token_ids_0 (...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `prepare_for_tokenization`

Occurrences: 1

Context: ...0 + sep + sep + token_ids_1 + sep) * [0]      def prepare_for_tokenization(self, text, is_split_into_words=False, **kwargs):...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `prepend_batch_axis`

Occurrences: 5

Context: ...whole batch to tensors at the end                 prepend_batch_axis=False,                 verbose=verbose,          ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `prev_char`

Occurrences: 3

Context: ...le-length strings).     """     pairs = set()     prev_char = word[0]     for char in word[1:]:         pairs...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `regex`

Occurrences: 1

Context: ..._cache from typing import Optional, Union  import regex as re  from ...tokenization_utils import AddedTok...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `required_input`

Occurrences: 7

Context: ...ttention_mask" in self.model_input_names          required_input = encoded_inputs[self.model_input_names[0]]      ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `return_attention_mask`

Occurrences: 37

Context: ...rn_token_type_ids: Optional[bool] = None,         return_attention_mask: Optional[bool] = None,         return_overflowin...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `return_length`

Occurrences: 25

Context: ...    return_offsets_mapping: bool = False,         return_length: bool = False,         verbose: bool = True,     ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `return_offset_mapping`

Occurrences: 2

Context: ...      raise NotImplementedError(                 "return_offset_mapping is not available when using Python tokenizers. " ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `return_offsets_mapping`

Occurrences: 19

Context: ...return_special_tokens_mask: bool = False,         return_offsets_mapping: bool = False,         return_length: bool = Fals...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 28

Context: ...overflowing tokens returned when                 `return_overflowing_tokens=True` will contain some tokens from the end of th...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 25

Context: ... return_overflowing_tokens: bool = False,         return_special_tokens_mask: bool = False,         return_offsets_mapping: bo...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `return_tensors`

Occurrences: 27

Context: ... compute capability `>= 7.5` (Volta).             return_tensors (`str` or [`~file_utils.TensorType`], *optional*)...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `return_token_type_ids`

Occurrences: 29

Context: ... Optional[Union[str, TensorType]] = None,         return_token_type_ids: Optional[bool] = None,         return_attention_...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `save_directory`

Occurrences: 5

Context: ...zer.save_vocabulary     def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `save_vocabulary`

Occurrences: 2

Context: ...els.roberta.tokenization_roberta.RobertaTokenizer.save_vocabulary     def save_vocabulary(self, save_directory: str...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `sep_token`

Occurrences: 9

Context: ...d of sequence.             The token used is the `sep_token`.              </Tip>          sep_token (`str`, ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `sep_token_box`

Occurrences: 9

Context: ...g box to use for the special [CLS] token.         sep_token_box (`list[int]`, *optional*, defaults to `[0, 0, 0, ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `sep_token_id`

Occurrences: 3

Context: ... return [self.cls_token_id] + token_ids_0 + [self.sep_token_id]         cls = [self.cls_token_id]         sep = ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `sort_keys`

Occurrences: 1

Context: ...       f.write(json.dumps(self.encoder, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          index ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `special_tokens_mask`

Occurrences: 8

Context: ...d_special_tokens:                 encoded_inputs["special_tokens_mask"] = self.get_special_tokens_mask(ids, pair_ids)  ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `tensor_type`

Occurrences: 2

Context: ...     batch_outputs = BatchEncoding(batch_outputs, tensor_type=return_tensors)          return batch_outputs    ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `text_pair`

Occurrences: 34

Context: ...ist[TextInput], list[PreTokenizedInput]],         text_pair: Optional[Union[PreTokenizedInput, list[PreTokeni...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `token_boxes`

Occurrences: 24

Context: ...     tokens = []         pair_tokens = []         token_boxes = []         pair_token_boxes = []         labels...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `token_index`

Occurrences: 3

Context: ...te("#version: 0.2\n")             for bpe_tokens, token_index in sorted(self.bpe_ranks.items(), key=lambda kv: ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `token_type_ids`

Occurrences: 13

Context: ...o     token-level `input_ids`, `attention_mask`, `token_type_ids`, `bbox`, and optional `labels` (for token     cl...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `tokenization_roberta`

Occurrences: 13

Context: ...u_cache # Copied from transformers.models.roberta.tokenization_roberta.bytes_to_unicode def bytes_to_unicode():     """ ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...port Optional, Union  import regex as re  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...to...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `tokenization_utils_base`

Occurrences: 4

Context: ...ls import AddedToken, PreTrainedTokenizer from ...tokenization_utils_base import (     BatchEncoding,     EncodedInput,    ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `total_len`

Occurrences: 4

Context: ...n_pair_ids = len(pair_ids) if pair else 0         total_len = len_ids + len_pair_ids + (self.num_special_toke...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `transformers.models.layoutlmv2.tokenization_layoutlmv2.LayoutLMv2Tokenizer.__call__`

Occurrences: 1

Context: ...US_ADDITIONAL_KWARGS_DOCSTRING)     # Copied from transformers.models.layoutlmv2.tokenization_layoutlmv2.LayoutLMv2Tokenizer.__call__     def __call__(         self,         text: Uni...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `transformers.models.layoutlmv2.tokenization_layoutlmv2.LayoutLMv2Tokenizer._batch_encode_plus`

Occurrences: 1

Context: ...           **kwargs,         )      # Copied from transformers.models.layoutlmv2.tokenization_layoutlmv2.LayoutLMv2Tokenizer._batch_encode_plus     def _batch_encode_plus(         self,        ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `transformers.models.layoutlmv2.tokenization_layoutlmv2.LayoutLMv2Tokenizer._batch_prepare_for_model`

Occurrences: 1

Context: ...US_ADDITIONAL_KWARGS_DOCSTRING)     # Copied from transformers.models.layoutlmv2.tokenization_layoutlmv2.LayoutLMv2Tokenizer._batch_prepare_for_model     def _batch_prepare_for_model(         self,  ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `transformers.models.layoutlmv2.tokenization_layoutlmv2.LayoutLMv2Tokenizer._encode_plus`

Occurrences: 1

Context: ...           **kwargs,         )      # Copied from transformers.models.layoutlmv2.tokenization_layoutlmv2.LayoutLMv2Tokenizer._encode_plus     def _encode_plus(         self,         text:...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `transformers.models.layoutlmv2.tokenization_layoutlmv2.LayoutLMv2Tokenizer._pad`

Occurrences: 1

Context: ... overflowing_labels,         )      # Copied from transformers.models.layoutlmv2.tokenization_layoutlmv2.LayoutLMv2Tokenizer._pad     def _pad(         self,         encoded_input...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `transformers.models.layoutlmv2.tokenization_layoutlmv2.LayoutLMv2Tokenizer.batch_encode_plus`

Occurrences: 1

Context: ...US_ADDITIONAL_KWARGS_DOCSTRING)     # Copied from transformers.models.layoutlmv2.tokenization_layoutlmv2.LayoutLMv2Tokenizer.batch_encode_plus     def batch_encode_plus(         self,         ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `transformers.models.layoutlmv2.tokenization_layoutlmv2.LayoutLMv2Tokenizer.encode`

Occurrences: 1

Context: ...UTLMV3_ENCODE_KWARGS_DOCSTRING)     # Copied from transformers.models.layoutlmv2.tokenization_layoutlmv2.LayoutLMv2Tokenizer.encode     def encode(         self,         text: Union...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `transformers.models.layoutlmv2.tokenization_layoutlmv2.LayoutLMv2Tokenizer.encode_plus`

Occurrences: 1

Context: ...US_ADDITIONAL_KWARGS_DOCSTRING)     # Copied from transformers.models.layoutlmv2.tokenization_layoutlmv2.LayoutLMv2Tokenizer.encode_plus     def encode_plus(         self,         text: ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `transformers.models.layoutlmv2.tokenization_layoutlmv2.LayoutLMv2Tokenizer.truncate_sequences`

Occurrences: 1

Context: ...          return batch_outputs      # Copied from transformers.models.layoutlmv2.tokenization_layoutlmv2.LayoutLMv2Tokenizer.truncate_sequences     def truncate_sequences(         self,        ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `transformers.models.roberta.tokenization_roberta.RobertaTokenizer._convert_id_to_token`

Occurrences: 1

Context: ...f.encoder.get(self.unk_token))      # Copied from transformers.models.roberta.tokenization_roberta.RobertaTokenizer._convert_id_to_token     def _convert_id_to_token(self, index):       ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `transformers.models.roberta.tokenization_roberta.RobertaTokenizer._convert_token_to_id`

Occurrences: 1

Context: ... "))         return bpe_tokens      # Copied from transformers.models.roberta.tokenization_roberta.RobertaTokenizer._convert_token_to_id     def _convert_token_to_id(self, token):       ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `transformers.models.roberta.tokenization_roberta.RobertaTokenizer._tokenize`

Occurrences: 1

Context: ...en] = word         return word      # Copied from transformers.models.roberta.tokenization_roberta.RobertaTokenizer._tokenize     def _tokenize(self, text):         """Tokeniz...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `transformers.models.roberta.tokenization_roberta.RobertaTokenizer.bpe`

Occurrences: 1

Context: ..._encoder)         return vocab      # Copied from transformers.models.roberta.tokenization_roberta.RobertaTokenizer.bpe     def bpe(self, token):         if token in sel...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `transformers.models.roberta.tokenization_roberta.RobertaTokenizer.build_inputs_with_special_tokens`

Occurrences: 1

Context: ... return vocab_file, merge_file      # Copied from transformers.models.roberta.tokenization_roberta.RobertaTokenizer.build_inputs_with_special_tokens     def build_inputs_with_special_tokens(        ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `transformers.models.roberta.tokenization_roberta.RobertaTokenizer.convert_tokens_to_string`

Occurrences: 1

Context: ...return self.decoder.get(index)      # Copied from transformers.models.roberta.tokenization_roberta.RobertaTokenizer.convert_tokens_to_string     def convert_tokens_to_string(self, tokens):  ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `transformers.models.roberta.tokenization_roberta.RobertaTokenizer.create_token_type_ids_from_sequences`

Occurrences: 1

Context: ...([0] * len(token_ids_1)) + [1]      # Copied from transformers.models.roberta.tokenization_roberta.RobertaTokenizer.create_token_type_ids_from_sequences     def create_token_type_ids_from_sequences(    ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `transformers.models.roberta.tokenization_roberta.RobertaTokenizer.get_special_tokens_mask`

Occurrences: 1

Context: ... sep + sep + token_ids_1 + sep      # Copied from transformers.models.roberta.tokenization_roberta.RobertaTokenizer.get_special_tokens_mask     def get_special_tokens_mask(         self, to...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `transformers.models.roberta.tokenization_roberta.RobertaTokenizer.get_vocab`

Occurrences: 1

Context: ...      return len(self.encoder)      # Copied from transformers.models.roberta.tokenization_roberta.RobertaTokenizer.get_vocab     def get_vocab(self):         vocab = dict(sel...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `transformers.models.roberta.tokenization_roberta.RobertaTokenizer.save_vocabulary`

Occurrences: 1

Context: ...lf.errors)         return text      # Copied from transformers.models.roberta.tokenization_roberta.RobertaTokenizer.save_vocabulary     def save_vocabulary(self, save_directory: str...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `transformers.models.roberta.tokenization_roberta.RobertaTokenizer.vocab_size`

Occurrences: 1

Context: ...wargs,         )      @property     # Copied from transformers.models.roberta.tokenization_roberta.RobertaTokenizer.vocab_size     def vocab_size(self):         return len(self...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `transformers.models.roberta.tokenization_roberta.bytes_to_unicode`

Occurrences: 1

Context: ....ndarray` objects. """   @lru_cache # Copied from transformers.models.roberta.tokenization_roberta.bytes_to_unicode def bytes_to_unicode():     """     Returns list ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `transformers.models.roberta.tokenization_roberta.get_pairs`

Occurrences: 1

Context: ... cs]     return dict(zip(bs, cs))   # Copied from transformers.models.roberta.tokenization_roberta.get_pairs def get_pairs(word):     """     Return set of sy...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `truncate_sequences`

Occurrences: 3

Context: ...         overflowing_labels,             ) = self.truncate_sequences(                 ids,                 token_boxes...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `truncation_strategy`

Occurrences: 34

Context: ...chEncoding:         # Backward compatibility for 'truncation_strategy', 'pad_to_max_length'         padding_strategy, t...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `typing`

Occurrences: 1

Context: ...on import os from functools import lru_cache from typing import Optional, Union  import regex as re  from ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `unk_token`

Occurrences: 9

Context: ... sequence when built with special tokens.         unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `vocab_file`

Occurrences: 8

Context: ....get_logger(__name__)  VOCAB_FILES_NAMES = {     "vocab_file": "vocab.json",     "merges_file": "merges.txt", ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...d, in case word labels are provided.     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `vocab_handle`

Occurrences: 2

Context: ...       with open(vocab_file, encoding="utf-8") as vocab_handle:             self.encoder = json.load(vocab_handl...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...els.roberta.tokenization_roberta.RobertaTokenizer.vocab_size     def vocab_size(self):         return len(self...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `window_len`

Occurrences: 7

Context: ... len(ids) > num_tokens_to_remove:                 window_len = min(len(ids), stride + num_tokens_to_remove)   ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `word_labels`

Occurrences: 29

Context: ...st[int]], list[list[list[int]]]]] = None,         word_labels: Optional[Union[list[int], list[list[int]]]] = No...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `word_tokens`

Occurrences: 11

Context: ...                     continue                     word_tokens = self.tokenize(word)                     tokens....

[View in documentation](tokenization_layoutlmv3.py_docs.md)

### `words_example`

Occurrences: 2

Context: ...for an equal amount of examples")             for words_example, boxes_example in zip(words, boxes):             ...

[View in documentation](tokenization_layoutlmv3.py_docs.md)

