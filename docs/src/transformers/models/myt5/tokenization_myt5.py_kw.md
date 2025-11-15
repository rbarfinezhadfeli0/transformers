# Keywords: tokenization_myt5.py

**File**: `src/transformers/models/myt5/tokenization_myt5.py`
**Keywords extracted**: 85

---

## Keyword Index

### `AddedToken`

Occurrences: 4

Context: ...ptional, Union  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...utils import logging...

[View in documentation](tokenization_myt5.py_docs.md)

### `ByteRewriter`

Occurrences: 3

Context: ..._NAMES = {"vocab_file": "byte_maps.json"}   class ByteRewriter:     """     Byte rewriter class for MyT5 tokeniz...

[View in documentation](tokenization_myt5.py_docs.md)

### `MyT5Tokenizer`

Occurrences: 3

Context: ...art = b_end + 1          return out_bytes   class MyT5Tokenizer(PreTrainedTokenizer):     """     Construct a MyT...

[View in documentation](tokenization_myt5.py_docs.md)

### `Optional`

Occurrences: 8

Context: ...collections import defaultdict from typing import Optional, Union  from ...tokenization_utils import AddedTo...

[View in documentation](tokenization_myt5.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...on  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...utils import logging   logger = logging.g...

[View in documentation](tokenization_myt5.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...nstance(rewriting_rules, dict):             raise TypeError(                 f"rewriting_rules should be eith...

[View in documentation](tokenization_myt5.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... extra_tokens != extra_ids:                 raise ValueError(                     f"Both extra_ids ({extra_ids...

[View in documentation](tokenization_myt5.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...ing rules.      """      LEAF = "[LEAF]"      def __init__(self, rewriting_rules: Union[str, dict[str, str]]...

[View in documentation](tokenization_myt5.py_docs.md)

### `_add_eos_if_not_present`

Occurrences: 3

Context: ...) + [1] + ([0] * len(token_ids_1)) + [1]      def _add_eos_if_not_present(self, token_ids: list[int]) -> list[int]:        ...

[View in documentation](tokenization_myt5.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ...) + self.offset          return token_id      def _convert_id_to_token(self, index):         """Converts an index (integ...

[View in documentation](tokenization_myt5.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...cal_encode(tokens)         return tokens      def _convert_token_to_id(self, token):         """Converts a token (str) i...

[View in documentation](tokenization_myt5.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ...        return token_ids_0 + token_ids_1      def _tokenize(self, text: str, **kwargs) -> list[str]:         ...

[View in documentation](tokenization_myt5.py_docs.md)

### `add_leaf`

Occurrences: 2

Context: ...truct_hash_tree(reverse_rewriting_rules)      def add_leaf(self, hash_tree: dict[str, Union[dict, list[str]]...

[View in documentation](tokenization_myt5.py_docs.md)

### `added_tokens_decoder`

Occurrences: 3

Context: ...for token in tokens:             if token in self.added_tokens_decoder:                 out_tokens.append(self.added_tok...

[View in documentation](tokenization_myt5.py_docs.md)

### `added_tokens_encoder`

Occurrences: 3

Context: ...ab_size + self.offset)}         vocab.update(self.added_tokens_encoder)         return vocab      # Copied from transfor...

[View in documentation](tokenization_myt5.py_docs.md)

### `additional_special_tokens`

Occurrences: 12

Context: ...913c833/t5/data/preprocessors.py#L2117)).         additional_special_tokens (`list[str]`, *optional*):             Additional...

[View in documentation](tokenization_myt5.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_myt5.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ....     """      model_input_names = ["input_ids", "attention_mask"]     vocab_files_names = VOCAB_FILES_NAMES      ...

[View in documentation](tokenization_myt5.py_docs.md)

### `b_end`

Occurrences: 4

Context: ...       out_bytes = []         b_start = 0         b_end = 0          while b_start < len(in_bytes):      ...

[View in documentation](tokenization_myt5.py_docs.md)

### `b_start`

Occurrences: 5

Context: ...uence.         """         out_bytes = []         b_start = 0         b_end = 0          while b_start < le...

[View in documentation](tokenization_myt5.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 2

Context: ...rmers.models.byt5.tokenization_byt5.ByT5Tokenizer.build_inputs_with_special_tokens     def build_inputs_with_special_tokens(        ...

[View in documentation](tokenization_myt5.py_docs.md)

### `byte_in_list`

Occurrences: 2

Context: ...te sequence to the hash tree.         """         byte_in_list = byte_in_sequence.split(" ")         byte_out_li...

[View in documentation](tokenization_myt5.py_docs.md)

### `byte_in_sequence`

Occurrences: 2

Context: ...lf, hash_tree: dict[str, Union[dict, list[str]]], byte_in_sequence: str, byte_out_sequence: str):         """       ...

[View in documentation](tokenization_myt5.py_docs.md)

### `byte_maps`

Occurrences: 5

Context: ...r(__name__)   VOCAB_FILES_NAMES = {"vocab_file": "byte_maps.json"}   class ByteRewriter:     """     Byte rew...

[View in documentation](tokenization_myt5.py_docs.md)

### `byte_out_list`

Occurrences: 2

Context: ...yte_in_list = byte_in_sequence.split(" ")         byte_out_list = byte_out_sequence.split(" ")          tree_poin...

[View in documentation](tokenization_myt5.py_docs.md)

### `byte_out_sequence`

Occurrences: 2

Context: ..., Union[dict, list[str]]], byte_in_sequence: str, byte_out_sequence: str):         """         Add a leaf with the ou...

[View in documentation](tokenization_myt5.py_docs.md)

### `byte_sequence`

Occurrences: 2

Context: ... return hash_tree      def search_hash_tree(self, byte_sequence: list[str]) -> Union[None, list[str]]:         ""...

[View in documentation](tokenization_myt5.py_docs.md)

### `collections`

Occurrences: 1

Context: ...5."""  import json import os import warnings from collections import defaultdict from typing import Optional, U...

[View in documentation](tokenization_myt5.py_docs.md)

### `construct_hash_tree`

Occurrences: 3

Context: ...s)}"             )          self.hash_tree = self.construct_hash_tree(rewriting_rules)         reverse_rewriting_rules ...

[View in documentation](tokenization_myt5.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...ab     def get_vocab(self):         vocab = {self.convert_ids_to_tokens(i): i for i in range(self.vocab_size + self.offse...

[View in documentation](tokenization_myt5.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ...es, reverse=True)         return indices      def convert_tokens_to_string(self, tokens):         """Converts a sequence of ...

[View in documentation](tokenization_myt5.py_docs.md)

### `create_token_type_ids_from_sequences`

Occurrences: 1

Context: ...  return token_ids + [self.eos_token_id]      def create_token_type_ids_from_sequences(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_myt5.py_docs.md)

### `cur_leaf`

Occurrences: 3

Context: ...           elif j == b_start:                     cur_leaf = [b]                     b_end = j              ...

[View in documentation](tokenization_myt5.py_docs.md)

### `decompose_map`

Occurrences: 1

Context: ...decompose_rewriter = ByteRewriter(self.byte_maps["decompose_map"])         self.merge_rewriter = ByteRewriter(sel...

[View in documentation](tokenization_myt5.py_docs.md)

### `decompose_rewriter`

Occurrences: 3

Context: ... = json.load(open(vocab_file, "r"))          self.decompose_rewriter = ByteRewriter(self.byte_maps["decompose_map"])  ...

[View in documentation](tokenization_myt5.py_docs.md)

### `defaultdict`

Occurrences: 2

Context: ...import os import warnings from collections import defaultdict from typing import Optional, Union  from ...token...

[View in documentation](tokenization_myt5.py_docs.md)

### `ensure_ascii`

Occurrences: 1

Context: ...writer.write(json.dumps(self.byte_maps, indent=2, ensure_ascii=False))         return (vocab_file,)   __all__ = ...

[View in documentation](tokenization_myt5.py_docs.md)

### `eos_token`

Occurrences: 10

Context: ...file containing the byte rewriting rules.         eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_myt5.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...  if len(token_ids) > 0 and token_ids[-1] == self.eos_token_id:             warnings.warn(                 f"Thi...

[View in documentation](tokenization_myt5.py_docs.md)

### `extra_id`

Occurrences: 2

Context: ...         # Check that we have the right number of extra_id special tokens             extra_tokens = len(set...

[View in documentation](tokenization_myt5.py_docs.md)

### `extra_id_`

Occurrences: 2

Context: ...els. These tokens are             accessible as "<extra_id_{%d}>" where "{%d}" is a number between 0 and extr...

[View in documentation](tokenization_myt5.py_docs.md)

### `extra_ids`

Occurrences: 12

Context: ... batching sequences of different lengths.         extra_ids (`int`, *optional*, defaults to 125):            ...

[View in documentation](tokenization_myt5.py_docs.md)

### `extra_tokens`

Occurrences: 2

Context: ...ght number of extra_id special tokens             extra_tokens = len(set(filter(lambda x: bool("extra_id" in str...

[View in documentation](tokenization_myt5.py_docs.md)

### `filename_prefix`

Occurrences: 5

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_myt5.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...r from ...utils import logging   logger = logging.get_logger(__name__)   VOCAB_FILES_NAMES = {"vocab_file": "b...

[View in documentation](tokenization_myt5.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 3

Context: ...rmers.models.byt5.tokenization_byt5.ByT5Tokenizer.get_special_tokens_mask     def get_special_tokens_mask(         self, to...

[View in documentation](tokenization_myt5.py_docs.md)

### `get_vocab`

Occurrences: 2

Context: ...rmers.models.byt5.tokenization_byt5.ByT5Tokenizer.get_vocab     def get_vocab(self):         vocab = {self.co...

[View in documentation](tokenization_myt5.py_docs.md)

### `hash_tree`

Occurrences: 9

Context: ...pe(rewriting_rules)}"             )          self.hash_tree = self.construct_hash_tree(rewriting_rules)      ...

[View in documentation](tokenization_myt5.py_docs.md)

### `in_bytes`

Occurrences: 5

Context: ...e_pointer[self.LEAF]      def rewrite_bytes(self, in_bytes: list[str], reverse=False) -> list[str]:         ...

[View in documentation](tokenization_myt5.py_docs.md)

### `in_sequence`

Occurrences: 2

Context: ...       hash_tree[b][self.LEAF] = [b]          for in_sequence, out_sequence in rewriting_rules.items():        ...

[View in documentation](tokenization_myt5.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...the tokenizer.     """      model_input_names = ["input_ids", "attention_mask"]     vocab_files_names = VOCAB...

[View in documentation](tokenization_myt5.py_docs.md)

### `json`

Occurrences: 7

Context: ... """Tokenization class for model MyT5."""  import json import os import warnings from collections import...

[View in documentation](tokenization_myt5.py_docs.md)

### `logging`

Occurrences: 2

Context: ...edToken, PreTrainedTokenizer from ...utils import logging   logger = logging.get_logger(__name__)   VOCAB_F...

[View in documentation](tokenization_myt5.py_docs.md)

### `merge_map`

Occurrences: 1

Context: ...elf.merge_rewriter = ByteRewriter(self.byte_maps["merge_map"])          super().__init__(             eos_tok...

[View in documentation](tokenization_myt5.py_docs.md)

### `merge_rewriter`

Occurrences: 3

Context: ...ter(self.byte_maps["decompose_map"])         self.merge_rewriter = ByteRewriter(self.byte_maps["merge_map"])      ...

[View in documentation](tokenization_myt5.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...pecial tokens used by the tokenizer.     """      model_input_names = ["input_ids", "attention_mask"]     vocab_files...

[View in documentation](tokenization_myt5.py_docs.md)

### `morphological_decode`

Occurrences: 2

Context: ...s, reverse=False)         return indices      def morphological_decode(self, indices: list[str]) -> list[str]:         #...

[View in documentation](tokenization_myt5.py_docs.md)

### `morphological_encode`

Occurrences: 2

Context: ... i in text.encode("utf-8")]         tokens = self.morphological_encode(tokens)         return tokens      def _convert_t...

[View in documentation](tokenization_myt5.py_docs.md)

### `out_bytes`

Occurrences: 3

Context: ... The rewritten byte sequence.         """         out_bytes = []         b_start = 0         b_end = 0       ...

[View in documentation](tokenization_myt5.py_docs.md)

### `out_sequence`

Occurrences: 2

Context: ...ree[b][self.LEAF] = [b]          for in_sequence, out_sequence in rewriting_rules.items():             self.add_...

[View in documentation](tokenization_myt5.py_docs.md)

### `out_tokens`

Occurrences: 7

Context: ... single string."""         bstring = b""          out_tokens = []         for token in tokens:             if ...

[View in documentation](tokenization_myt5.py_docs.md)

### `pad_token`

Occurrences: 9

Context: ...set to be this             token instead.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_myt5.py_docs.md)

### `prepare_for_model`

Occurrences: 1

Context: ...dding         special tokens using the tokenizer `prepare_for_model` method.          Args:             token_ids_0 (...

[View in documentation](tokenization_myt5.py_docs.md)

### `reverse_hash_tree`

Occurrences: 2

Context: ...for k, v in rewriting_rules.items()}         self.reverse_hash_tree = self.construct_hash_tree(reverse_rewriting_rule...

[View in documentation](tokenization_myt5.py_docs.md)

### `reverse_rewriting_rules`

Occurrences: 2

Context: ...self.construct_hash_tree(rewriting_rules)         reverse_rewriting_rules = {v: k for k, v in rewriting_rules.items()}     ...

[View in documentation](tokenization_myt5.py_docs.md)

### `rewrite_bytes`

Occurrences: 5

Context: ...          return tree_pointer[self.LEAF]      def rewrite_bytes(self, in_bytes: list[str], reverse=False) -> list...

[View in documentation](tokenization_myt5.py_docs.md)

### `rewriting_rules`

Occurrences: 12

Context: ...from a set of rewriting rules.      Args:         rewriting_rules (`str` or `dict[str, str]`):             A path t...

[View in documentation](tokenization_myt5.py_docs.md)

### `save_directory`

Occurrences: 4

Context: ...     return string      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_myt5.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ..., errors="ignore")         return string      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_myt5.py_docs.md)

### `search_hash_tree`

Occurrences: 1

Context: ... out_sequence)          return hash_tree      def search_hash_tree(self, byte_sequence: list[str]) -> Union[None, li...

[View in documentation](tokenization_myt5.py_docs.md)

### `token_id`

Occurrences: 3

Context: ...ocab."""          if len(token) != 2:             token_id = None         else:             token_id = int(t...

[View in documentation](tokenization_myt5.py_docs.md)

### `token_ids`

Occurrences: 5

Context: ..._1)) + [1]      def _add_eos_if_not_present(self, token_ids: list[int]) -> list[int]:         """Do not add e...

[View in documentation](tokenization_myt5.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...tdict from typing import Optional, Union  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...ut...

[View in documentation](tokenization_myt5.py_docs.md)

### `transformers.models.byt5.tokenization_byt5.ByT5Tokenizer.build_inputs_with_special_tokens`

Occurrences: 1

Context: ...eos + token_ids_1 + eos) * [0]      # Copied from transformers.models.byt5.tokenization_byt5.ByT5Tokenizer.build_inputs_with_special_tokens     def build_inputs_with_special_tokens(        ...

[View in documentation](tokenization_myt5.py_docs.md)

### `transformers.models.byt5.tokenization_byt5.ByT5Tokenizer.get_special_tokens_mask`

Occurrences: 1

Context: ..._encoder)         return vocab      # Copied from transformers.models.byt5.tokenization_byt5.ByT5Tokenizer.get_special_tokens_mask     def get_special_tokens_mask(         self, to...

[View in documentation](tokenization_myt5.py_docs.md)

### `transformers.models.byt5.tokenization_byt5.ByT5Tokenizer.get_vocab`

Occurrences: 1

Context: ...   return self._utf_vocab_size      # Copied from transformers.models.byt5.tokenization_byt5.ByT5Tokenizer.get_vocab     def get_vocab(self):         vocab = {self.co...

[View in documentation](tokenization_myt5.py_docs.md)

### `tree_pointer`

Occurrences: 17

Context: ..._out_list = byte_out_sequence.split(" ")          tree_pointer = hash_tree         for b in byte_in_list:       ...

[View in documentation](tokenization_myt5.py_docs.md)

### `typing`

Occurrences: 1

Context: ...warnings from collections import defaultdict from typing import Optional, Union  from ...tokenization_util...

[View in documentation](tokenization_myt5.py_docs.md)

### `unk_token`

Occurrences: 9

Context: ...:             The end of sequence token.          unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_myt5.py_docs.md)

### `vocab_file`

Occurrences: 9

Context: ...ging.get_logger(__name__)   VOCAB_FILES_NAMES = {"vocab_file": "byte_maps.json"}   class ByteRewriter:     """...

[View in documentation](tokenization_myt5.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...input_names = ["input_ids", "attention_mask"]     vocab_files_names = VOCAB_FILES_NAMES      def __init__(         se...

[View in documentation](tokenization_myt5.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...       **kwargs,         )      @property     def vocab_size(self):         return self._utf_vocab_size      #...

[View in documentation](tokenization_myt5.py_docs.md)

### `warnings`

Occurrences: 2

Context: ... for model MyT5."""  import json import os import warnings from collections import defaultdict from typing i...

[View in documentation](tokenization_myt5.py_docs.md)

