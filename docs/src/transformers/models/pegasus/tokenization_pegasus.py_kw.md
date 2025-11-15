# Keywords: tokenization_pegasus.py

**File**: `src/transformers/models/pegasus/tokenization_pegasus.py`
**Keywords extracted**: 72

---

## Keyword Index

### `AddedToken`

Occurrences: 6

Context: ...cepiece as spm  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...utils import logging...

[View in documentation](tokenization_pegasus.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2020 Google and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_pegasus.py_docs.md)

### `IdToPiece`

Occurrences: 2

Context: ...x < self.offset:             return self.sp_model.IdToPiece(index)         token = self.sp_model.IdToPiece(in...

[View in documentation](tokenization_pegasus.py_docs.md)

### `PegasusTokenizer`

Occurrences: 2

Context: ...er   @requires(backends=("sentencepiece",)) class PegasusTokenizer(PreTrainedTokenizer):     r"""     Construct a PE...

[View in documentation](tokenization_pegasus.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...pm  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...utils import logging from ...utils.import...

[View in documentation](tokenization_pegasus.py_docs.md)

### `SentencePiece`

Occurrences: 3

Context: ...r"""     Construct a PEGASUS tokenizer. Based on [SentencePiece](https://github.com/google/sentencepiece).      T...

[View in documentation](tokenization_pegasus.py_docs.md)

### `SentencePieceProcessor`

Occurrences: 3

Context: ..., *optional*):             Will be passed to the `SentencePieceProcessor.__init__()` method. The [Python wrapper for      ...

[View in documentation](tokenization_pegasus.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...onal_special_tokens, list):                 raise TypeError(                     f"additional_special_tokens ...

[View in documentation](tokenization_pegasus.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...l_special_tokens_extended):                 raise ValueError(                     "Please make sure that the p...

[View in documentation](tokenization_pegasus.py_docs.md)

### `__getstate__`

Occurrences: 1

Context: ...ded_tokens_encoder)         return vocab      def __getstate__(self):         state = self.__dict__.copy()      ...

[View in documentation](tokenization_pegasus.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...    Will be passed to the `SentencePieceProcessor.__init__()` method. The [Python wrapper for             Se...

[View in documentation](tokenization_pegasus.py_docs.md)

### `__setstate__`

Occurrences: 1

Context: ...["sp_model"] = None         return state      def __setstate__(self, d):         self.__dict__ = d          # fo...

[View in documentation](tokenization_pegasus.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ...oken)         return sp_id + self.offset      def _convert_id_to_token(self, index: int) -> str:         """Converts an ...

[View in documentation](tokenization_pegasus.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...self.sp_model.encode(text, out_type=str)      def _convert_token_to_id(self, token: str) -> int:         """Converts a t...

[View in documentation](tokenization_pegasus.py_docs.md)

### `_special_token_mask`

Occurrences: 4

Context: ...         """Just EOS"""         return 1      def _special_token_mask(self, seq):         all_special_ids = set(self.al...

[View in documentation](tokenization_pegasus.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ...     self.sp_model.Load(self.vocab_file)      def _tokenize(self, text: str) -> list[str]:         """Take as...

[View in documentation](tokenization_pegasus.py_docs.md)

### `added_tokens_decoder`

Occurrences: 1

Context: ...         self._added_tokens_decoder = kwargs.pop("added_tokens_decoder", {})         self._added_tokens_decoder.update(_...

[View in documentation](tokenization_pegasus.py_docs.md)

### `added_tokens_encoder`

Occurrences: 2

Context: ..._)   # TODO ArthurZ refactor this to only use the added_tokens_encoder   @requires(backends=("sentencepiece",)) class Pe...

[View in documentation](tokenization_pegasus.py_docs.md)

### `additional_special_tokens`

Occurrences: 16

Context: ...ttps://huggingface.co/papers/1912.08777).         additional_special_tokens (`List[str]`, *optional*):             Additional...

[View in documentation](tokenization_pegasus.py_docs.md)

### `additional_special_tokens_extended`

Occurrences: 8

Context: ...l_special_tokens)}"                 )             additional_special_tokens_extended = (                 ([mask_token_sent] + addition...

[View in documentation](tokenization_pegasus.py_docs.md)

### `all_special_ids`

Occurrences: 4

Context: ...      def _special_token_mask(self, seq):         all_special_ids = set(self.all_special_ids)  # call it once inste...

[View in documentation](tokenization_pegasus.py_docs.md)

### `all_special_tokens`

Occurrences: 1

Context: ... sentencepiece model             if token in self.all_special_tokens:                 out_string += self.sp_model.deco...

[View in documentation](tokenization_pegasus.py_docs.md)

### `already_has_special_tokens`

Occurrences: 2

Context: ..._ids_0: list, token_ids_1: Optional[list] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """Get ...

[View in documentation](tokenization_pegasus.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_...

[View in documentation](tokenization_pegasus.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ...en_mask(token_ids_0 + token_ids_1) + [1]      def build_inputs_with_special_tokens(self, token_ids_0, token_ids_1=None) -> list[int]...

[View in documentation](tokenization_pegasus.py_docs.md)

### `content_spiece_model`

Occurrences: 2

Context: ...open(out_vocab_file, "wb") as fi:                 content_spiece_model = self.sp_model.serialized_model_proto()         ...

[View in documentation](tokenization_pegasus.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...ab(self) -> dict[str, int]:         vocab = {self.convert_ids_to_tokens(i): i for i in range(self.vocab_size)}         vo...

[View in documentation](tokenization_pegasus.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ...ndex - self.offset)         return token      def convert_tokens_to_string(self, tokens):         """Converts a sequence of ...

[View in documentation](tokenization_pegasus.py_docs.md)

### `copyfile`

Occurrences: 2

Context: ...s under the License. import os from shutil import copyfile from typing import Any, Optional  import sentence...

[View in documentation](tokenization_pegasus.py_docs.md)

### `current_sub_tokens`

Occurrences: 5

Context: ...of tokens (string) in a single string."""         current_sub_tokens = []         out_string = ""         for token in...

[View in documentation](tokenization_pegasus.py_docs.md)

### `enable_sampling`

Occurrences: 1

Context: ...other things,             to set:              - `enable_sampling`: Enable subword regularization.             - `n...

[View in documentation](tokenization_pegasus.py_docs.md)

### `eos_token`

Occurrences: 5

Context: ... batching sequences of different lengths.         eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_pegasus.py_docs.md)

### `eos_token_id`

Occurrences: 2

Context: ...1 is None:             return token_ids_0 + [self.eos_token_id]         # We don't expect to process pairs, but ...

[View in documentation](tokenization_pegasus.py_docs.md)

### `filename_prefix`

Occurrences: 3

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_pegasus.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...{"vocab_file": "spiece.model"}   logger = logging.get_logger(__name__)   # TODO ArthurZ refactor this to only ...

[View in documentation](tokenization_pegasus.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 1

Context: ... in all_special_ids else 0 for x in seq]      def get_special_tokens_mask(         self, token_ids_0: list, token_ids_1: Op...

[View in documentation](tokenization_pegasus.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ... return len(self.sp_model) + self.offset      def get_vocab(self) -> dict[str, int]:         vocab = {self.co...

[View in documentation](tokenization_pegasus.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...enizer from ...utils import logging from ...utils.import_utils import requires   SPIECE_UNDERLINE = "▁"  VOCAB_F...

[View in documentation](tokenization_pegasus.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...mes = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         se...

[View in documentation](tokenization_pegasus.py_docs.md)

### `logging`

Occurrences: 2

Context: ...edToken, PreTrainedTokenizer from ...utils import logging from ...utils.import_utils import requires   SPIE...

[View in documentation](tokenization_pegasus.py_docs.md)

### `mask_token`

Occurrences: 5

Context: ...set to be this             token instead.         mask_token (`str`, *optional*, defaults to `"<mask_2>"`):   ...

[View in documentation](tokenization_pegasus.py_docs.md)

### `mask_token_sent`

Occurrences: 13

Context: ...ttps://huggingface.co/papers/1912.08777).         mask_token_sent (`str`, *optional*, defaults to `"<mask_1>"`):   ...

[View in documentation](tokenization_pegasus.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init...

[View in documentation](tokenization_pegasus.py_docs.md)

### `nbest_size`

Occurrences: 6

Context: ...g`: Enable subword regularization.             - `nbest_size`: Sampling parameters for unigram. Invalid for BP...

[View in documentation](tokenization_pegasus.py_docs.md)

### `num_special_tokens_to_add`

Occurrences: 1

Context: ...okens)         return out_string.strip()      def num_special_tokens_to_add(self, pair=False):         """Just EOS"""        ...

[View in documentation](tokenization_pegasus.py_docs.md)

### `out_string`

Occurrences: 4

Context: ...tring."""         current_sub_tokens = []         out_string = ""         for token in tokens:             # m...

[View in documentation](tokenization_pegasus.py_docs.md)

### `out_type`

Occurrences: 1

Context: ...ords"""         return self.sp_model.encode(text, out_type=str)      def _convert_token_to_id(self, token: s...

[View in documentation](tokenization_pegasus.py_docs.md)

### `out_vocab_file`

Occurrences: 5

Context: ...hould be a directory")             return         out_vocab_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_pegasus.py_docs.md)

### `pad_token`

Occurrences: 5

Context: ...ary necessary to instantiate a tokenizer.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_pegasus.py_docs.md)

### `piece_to_id`

Occurrences: 1

Context: ...using the vocab."""         sp_id = self.sp_model.piece_to_id(token)         return sp_id + self.offset      de...

[View in documentation](tokenization_pegasus.py_docs.md)

### `pretrain_parsing_ops`

Occurrences: 1

Context: ...830367bcf411193d2b5eca2f2f90f3f9260ca/pegasus/ops/pretrain_parsing_ops.cc#L66)             that uses the tokens 2 - 104 ...

[View in documentation](tokenization_pegasus.py_docs.md)

### `requires`

Occurrences: 2

Context: ... import logging from ...utils.import_utils import requires   SPIECE_UNDERLINE = "▁"  VOCAB_FILES_NAMES = {"v...

[View in documentation](tokenization_pegasus.py_docs.md)

### `save_directory`

Occurrences: 4

Context: ...self.eos_token_id]      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_pegasus.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...ds_0 + token_ids_1 + [self.eos_token_id]      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_pegasus.py_docs.md)

### `sentencepiece`

Occurrences: 6

Context: ...copyfile from typing import Any, Optional  import sentencepiece as spm  from ...tokenization_utils import AddedTo...

[View in documentation](tokenization_pegasus.py_docs.md)

### `sep_token`

Occurrences: 1

Context: ...d of sequence.             The token used is the `sep_token`.              </Tip>          unk_token (`str`, ...

[View in documentation](tokenization_pegasus.py_docs.md)

### `serialized_model_proto`

Occurrences: 1

Context: ...             content_spiece_model = self.sp_model.serialized_model_proto()                 fi.write(content_spiece_model) ...

[View in documentation](tokenization_pegasus.py_docs.md)

### `shutil`

Occurrences: 1

Context: ...d # limitations under the License. import os from shutil import copyfile from typing import Any, Optional ...

[View in documentation](tokenization_pegasus.py_docs.md)

### `sp_id`

Occurrences: 2

Context: ... token (str) to an id using the vocab."""         sp_id = self.sp_model.piece_to_id(token)         return...

[View in documentation](tokenization_pegasus.py_docs.md)

### `sp_model`

Occurrences: 13

Context: ...        self.vocab_file = vocab_file         self.sp_model = spm.SentencePieceProcessor(**self.sp_model_kwar...

[View in documentation](tokenization_pegasus.py_docs.md)

### `sp_model_kwargs`

Occurrences: 11

Context: ...s the tokens 2 - 104 only for pretraining         sp_model_kwargs (`dict`, *optional*):             Will be passed ...

[View in documentation](tokenization_pegasus.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...y, Optional  import sentencepiece as spm  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...ut...

[View in documentation](tokenization_pegasus.py_docs.md)

### `typing`

Occurrences: 1

Context: ...cense. import os from shutil import copyfile from typing import Any, Optional  import sentencepiece as spm...

[View in documentation](tokenization_pegasus.py_docs.md)

### `unk_token`

Occurrences: 4

Context: ... is the `sep_token`.              </Tip>          unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_pegasus.py_docs.md)

### `unk_token_id`

Occurrences: 1

Context: ...ide list comp         all_special_ids.remove(self.unk_token_id)  # <unk> is only sometimes special          retu...

[View in documentation](tokenization_pegasus.py_docs.md)

### `unk_x`

Occurrences: 1

Context: ...orrectly"                     f" shifted list of <unk_x> tokens. Found {additional_special_tokens_extende...

[View in documentation](tokenization_pegasus.py_docs.md)

### `vocab_file`

Occurrences: 12

Context: ...s   SPIECE_UNDERLINE = "▁"  VOCAB_FILES_NAMES = {"vocab_file": "spiece.model"}   logger = logging.get_logger(_...

[View in documentation](tokenization_pegasus.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...tions for               BPE-dropout.     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_pegasus.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...       **kwargs,         )      @property     def vocab_size(self) -> int:         return len(self.sp_model) +...

[View in documentation](tokenization_pegasus.py_docs.md)

