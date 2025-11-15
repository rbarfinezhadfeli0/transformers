# Keywords: tokenization_xlm_roberta.py

**File**: `src/transformers/models/xlm_roberta/tokenization_xlm_roberta.py`
**Keywords extracted**: 71

---

## Keyword Index

### `AddedToken`

Occurrences: 2

Context: ...cepiece as spm  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...utils import logging...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...in and Carnegie Mellon University Authors and the HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `IdToPiece`

Occurrences: 1

Context: ...ids_to_tokens[index]         return self.sp_model.IdToPiece(index - self.fairseq_offset)      def convert_tok...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `LoadFromSerializedProto`

Occurrences: 1

Context: ...sor(**self.sp_model_kwargs)         self.sp_model.LoadFromSerializedProto(self.sp_model_proto)      def build_inputs_with_s...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `PieceToId`

Occurrences: 1

Context: ...kens_to_ids[token]         spm_id = self.sp_model.PieceToId(token)          # Need to return unknown token if...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...pm  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...utils import logging from ...utils.import...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `RobertaTokenizer`

Occurrences: 1

Context: ...(PreTrainedTokenizer):     """     Adapted from [`RobertaTokenizer`] and [`XLNetTokenizer`]. Based on     [SentenceP...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `SentencePiece`

Occurrences: 3

Context: ...Tokenizer`] and [`XLNetTokenizer`]. Based on     [SentencePiece](https://github.com/google/sentencepiece).      T...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `SentencePieceProcessor`

Occurrences: 4

Context: ..., *optional*):             Will be passed to the `SentencePieceProcessor.__init__()` method. The [Python wrapper for      ...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `XLMRobertaTokenizer`

Occurrences: 2

Context: ..."}   @requires(backends=("sentencepiece",)) class XLMRobertaTokenizer(PreTrainedTokenizer):     """     Adapted from [`...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `__getstate__`

Occurrences: 1

Context: ..._kwargs,             **kwargs,         )      def __getstate__(self):         state = self.__dict__.copy()      ...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...    Will be passed to the `SentencePieceProcessor.__init__()` method. The [Python wrapper for             Se...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `__setstate__`

Occurrences: 1

Context: ...lized_model_proto()         return state      def __setstate__(self, d):         self.__dict__ = d          # fo...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ..._offset if spm_id else self.unk_token_id      def _convert_id_to_token(self, index):         """Converts an index (integ...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...self.sp_model.encode(text, out_type=str)      def _convert_token_to_id(self, token):         """Converts a token (str) i...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ...ded_tokens_encoder)         return vocab      def _tokenize(self, text: str) -> list[str]:         # TODO che...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...range(self.vocab_size)}         vocab.update(self.added_tokens_encoder)         return vocab      def _tokenize(self, te...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `bos_token`

Occurrences: 4

Context: ...             Path to the vocabulary file.         bos_token (`str`, *optional*, defaults to `"<s>"`):        ...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ...FromSerializedProto(self.sp_model_proto)      def build_inputs_with_special_tokens(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `cls_token`

Occurrences: 5

Context: ...g of             sequence. The token used is the `cls_token`.              </Tip>          eos_token (`str`, ...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `cls_token_id`

Occurrences: 3

Context: ... if token_ids_1 is None:             return [self.cls_token_id] + token_ids_0 + [self.sep_token_id]         cls ...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `content_spiece_model`

Occurrences: 2

Context: ...open(out_vocab_file, "wb") as fi:                 content_spiece_model = self.sp_model.serialized_model_proto()         ...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...n      def get_vocab(self):         vocab = {self.convert_ids_to_tokens(i): i for i in range(self.vocab_size)}         vo...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ...l.IdToPiece(index - self.fairseq_offset)      def convert_tokens_to_string(self, tokens):         """Converts a sequence of ...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `copyfile`

Occurrences: 2

Context: ...M-RoBERTa model."""  import os from shutil import copyfile from typing import Any, Optional  import sentence...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `create_token_type_ids_from_sequences`

Occurrences: 1

Context: ... [1, 1] + ([0] * len(token_ids_1)) + [1]      def create_token_type_ids_from_sequences(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `enable_sampling`

Occurrences: 1

Context: ...other things,             to set:              - `enable_sampling`: Enable subword regularization.             - `n...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ... is the `cls_token`.              </Tip>          eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `fairseq_ids_to_tokens`

Occurrences: 3

Context: ...self.sp_model) + self.fairseq_offset         self.fairseq_ids_to_tokens = {v: k for k, v in self.fairseq_tokens_to_ids.it...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `fairseq_offset`

Occurrences: 5

Context: ...ocab and position 3 in the spm vocab         self.fairseq_offset = 1          self.fairseq_tokens_to_ids["<mask>"]...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `fairseq_tokens_to_ids`

Occurrences: 5

Context: ...o-id alignment for the first 4 token         self.fairseq_tokens_to_ids = {"<s>": 0, "<pad>": 1, "</s>": 2, "<unk>": 3}  ...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `filename_prefix`

Occurrences: 3

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s.import_utils import requires   logger = logging.get_logger(__name__)  SPIECE_UNDERLINE = "▁"  VOCAB_FILES_NA...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 2

Context: ...en_ids_0 + sep + sep + token_ids_1 + sep      def get_special_tokens_mask(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...irseq_offset + 1  # Add the <mask> token      def get_vocab(self):         vocab = {self.convert_ids_to_token...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...enizer from ...utils import logging from ...utils.import_utils import requires   logger = logging.get_logger(__n...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...mes = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         se...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `logging`

Occurrences: 2

Context: ...edToken, PreTrainedTokenizer from ...utils import logging from ...utils.import_utils import requires   logg...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `mask_token`

Occurrences: 8

Context: ... batching sequences of different lengths.         mask_token (`str`, *optional*, defaults to `"<mask>"`):     ...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `multiple`

Occurrences: 1

Context: ...oken, which is used when building a sequence from multiple sequences, e.g. two sequences for             seq...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `nbest_size`

Occurrences: 6

Context: ...g`: Enable subword regularization.             - `nbest_size`: Sampling parameters for unigram. Invalid for BP...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `out_string`

Occurrences: 2

Context: ...ngs for sub-words) in a single string."""         out_string = "".join(tokens).replace(SPIECE_UNDERLINE, " ")....

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `out_type`

Occurrences: 1

Context: ...es here         return self.sp_model.encode(text, out_type=str)      def _convert_token_to_id(self, token): ...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `out_vocab_file`

Occurrences: 5

Context: ...hould be a directory")             return         out_vocab_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ...set to be this             token instead.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `prepare_for_model`

Occurrences: 1

Context: ...dding         special tokens using the tokenizer `prepare_for_model` method.          Args:             token_ids_0 (...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `requires`

Occurrences: 2

Context: ... import logging from ...utils.import_utils import requires   logger = logging.get_logger(__name__)  SPIECE_U...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `save_directory`

Occurrences: 4

Context: ... return out_string      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ..., " ").strip()         return out_string      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `sentencepiece`

Occurrences: 5

Context: ...copyfile from typing import Any, Optional  import sentencepiece as spm  from ...tokenization_utils import AddedTo...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `sep_token`

Occurrences: 5

Context: ...d of sequence.             The token used is the `sep_token`.              </Tip>          sep_token (`str`, ...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `sep_token_id`

Occurrences: 3

Context: ... return [self.cls_token_id] + token_ids_0 + [self.sep_token_id]         cls = [self.cls_token_id]         sep = ...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `serialized_model_proto`

Occurrences: 2

Context: ...e         state["sp_model_proto"] = self.sp_model.serialized_model_proto()         return state      def __setstate__(self...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `shutil`

Occurrences: 1

Context: ...classes for XLM-RoBERTa model."""  import os from shutil import copyfile from typing import Any, Optional ...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `sp_model`

Occurrences: 13

Context: ...            BPE-dropout.      Attributes:         sp_model (`SentencePieceProcessor`):             The *Sent...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `sp_model_kwargs`

Occurrences: 11

Context: ...oken which the model will try to predict.         sp_model_kwargs (`dict`, *optional*):             Will be passed ...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `sp_model_proto`

Occurrences: 2

Context: ...)         state["sp_model"] = None         state["sp_model_proto"] = self.sp_model.serialized_model_proto()       ...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `spm_id`

Occurrences: 3

Context: ... return self.fairseq_tokens_to_ids[token]         spm_id = self.sp_model.PieceToId(token)          # Need ...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...y, Optional  import sentencepiece as spm  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...ut...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `typing`

Occurrences: 1

Context: ...l."""  import os from shutil import copyfile from typing import Any, Optional  import sentencepiece as spm...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `unk_token`

Occurrences: 4

Context: ... sequence when built with special tokens.         unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `unk_token_id`

Occurrences: 1

Context: ... spm_id + self.fairseq_offset if spm_id else self.unk_token_id      def _convert_id_to_token(self, index):      ...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `vocab_file`

Occurrences: 11

Context: ..._)  SPIECE_UNDERLINE = "▁"  VOCAB_FILES_NAMES = {"vocab_file": "sentencepiece.bpe.model"}   @requires(backends...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...conversion (string, tokens and IDs).     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...+ token_ids_1 + sep) * [0]      @property     def vocab_size(self):         return len(self.sp_model) + self.f...

[View in documentation](tokenization_xlm_roberta.py_docs.md)

