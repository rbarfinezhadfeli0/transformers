# Keywords: tokenization_blenderbot.py

**File**: `src/transformers/models/blenderbot/tokenization_blenderbot.py`
**Keywords extracted**: 88

---

## Keyword Index

### `AddedToken`

Occurrences: 8

Context: ...rt regex as re  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...utils import logging...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `BlenderbotTokenizer`

Occurrences: 4

Context: ...        prev_char = char     return pairs   class BlenderbotTokenizer(PreTrainedTokenizer):     """     Constructs a Bl...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...=utf-8 # Copyright 2021 The Facebook Inc. and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `Optional`

Occurrences: 7

Context: ...rom functools import lru_cache from typing import Optional  import regex as re  from ...tokenization_utils i...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...re  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...utils import logging   logger = logging.g...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `RobertaTokenizer`

Occurrences: 12

Context: ... transformers.models.roberta.tokenization_roberta.RobertaTokenizer.__init__ with Roberta->Blenderbot, RoBERTa->Blend...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...  j = word.index(first, i)                 except ValueError:                     new_word.extend(word[i:])   ...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...els.roberta.tokenization_roberta.RobertaTokenizer.__init__ with Roberta->Blenderbot, RoBERTa->Blenderbot    ...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `_convert_id_to_token`

Occurrences: 2

Context: ...els.roberta.tokenization_roberta.RobertaTokenizer._convert_id_to_token with Roberta->Blenderbot, RoBERTa->Blenderbot    ...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `_convert_token_to_id`

Occurrences: 2

Context: ...els.roberta.tokenization_roberta.RobertaTokenizer._convert_token_to_id with Roberta->Blenderbot, RoBERTa->Blenderbot    ...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `_tokenize`

Occurrences: 2

Context: ...els.roberta.tokenization_roberta.RobertaTokenizer._tokenize with Roberta->Blenderbot, RoBERTa->Blenderbot    ...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `add_prefix_space`

Occurrences: 12

Context: ...ained("facebook/blenderbot-3B")     >>> tokenizer.add_prefix_space = False     >>> tokenizer("Hello world")["input_i...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...ct(self.encoder).copy()         vocab.update(self.added_tokens_encoder)         return vocab      # Copied from transfor...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      # Copied from transformers.models.roberta....

[View in documentation](tokenization_blenderbot.py_docs.md)

### `bos_token`

Occurrences: 8

Context: ....html#bytes.decode) for more information.         bos_token (`str`, *optional*, defaults to `"<s>"`):        ...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `bpe_merges`

Occurrences: 5

Context: ..., encoding="utf-8") as merges_handle:             bpe_merges = merges_handle.read().split("\n")[1:-1]         ...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `bpe_ranks`

Occurrences: 4

Context: ...ge.split()) for merge in bpe_merges]         self.bpe_ranks = dict(zip(bpe_merges, range(len(bpe_merges))))  ...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `bpe_token`

Occurrences: 2

Context: ...spaces in our case)             bpe_tokens.extend(bpe_token for bpe_token in self.bpe(token).split(" "))     ...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `bpe_tokens`

Occurrences: 5

Context: ..., text):         """Tokenize a string."""         bpe_tokens = []         for token in re.findall(self.pat, te...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ..." " + text         return (text, kwargs)      def build_inputs_with_special_tokens(self, token_ids_0: list[int], token_ids_1: Option...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `byte_decoder`

Occurrences: 2

Context: ...lf.byte_encoder = bytes_to_unicode()         self.byte_decoder = {v: k for k, v in self.byte_encoder.items()}   ...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `byte_encoder`

Occurrences: 3

Context: ...  # how to handle errors in decoding         self.byte_encoder = bytes_to_unicode()         self.byte_decoder = ...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `bytes_to_unicode`

Occurrences: 3

Context: ... transformers.models.roberta.tokenization_roberta.bytes_to_unicode def bytes_to_unicode():     """     Returns list ...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `cls_token`

Occurrences: 9

Context: ...g of             sequence. The token used is the `cls_token`.              </Tip>          eos_token (`str`, ...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `cls_token_id`

Occurrences: 1

Context: ...    sep = [self.sep_token_id]         cls = [self.cls_token_id]          if token_ids_1 is None:             ret...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 2

Context: ...els.roberta.tokenization_roberta.RobertaTokenizer.convert_tokens_to_string with Roberta->Blenderbot, RoBERTa->Blenderbot    ...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `create_token_type_ids_from_sequences`

Occurrences: 2

Context: ...els.roberta.tokenization_roberta.RobertaTokenizer.create_token_type_ids_from_sequences with Roberta->Blenderbot, RoBERTa->Blenderbot    ...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `ensure_ascii`

Occurrences: 1

Context: ...son.dumps(self.encoder, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          index = 0         with op...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `eos_token`

Occurrences: 8

Context: ... is the `cls_token`.              </Tip>          eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...s.         """         return token_ids_0 + [self.eos_token_id]   __all__ = ["BlenderbotTokenizer"] ...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `filename_prefix`

Occurrences: 5

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...okenizer      >>> tokenizer = BlenderbotTokenizer.from_pretrained("facebook/blenderbot-3B")     >>> tokenizer.add_p...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `functools`

Occurrences: 1

Context: ...ss for Blenderbot."""  import json import os from functools import lru_cache from typing import Optional  imp...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...r from ...utils import logging   logger = logging.get_logger(__name__)   VOCAB_FILES_NAMES = {     "vocab_file...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `get_pairs`

Occurrences: 4

Context: ... transformers.models.roberta.tokenization_roberta.get_pairs def get_pairs(word):     """     Return set of sy...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 3

Context: ...els.roberta.tokenization_roberta.RobertaTokenizer.get_special_tokens_mask with Roberta->Blenderbot, RoBERTa->Blenderbot    ...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `get_vocab`

Occurrences: 2

Context: ...els.roberta.tokenization_roberta.RobertaTokenizer.get_vocab with Roberta->Blenderbot, RoBERTa->Blenderbot    ...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...x_space = False     >>> tokenizer("Hello world")["input_ids"]     [47, 921, 86, 1085, 2]      >>> tokenizer("...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `is_split_into_words`

Occurrences: 3

Context: ...e in performance.      <Tip>      When used with `is_split_into_words=True`, this tokenizer will add a space before eac...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `json`

Occurrences: 6

Context: ... """Tokenization class for Blenderbot."""  import json import os from functools import lru_cache from ty...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `logging`

Occurrences: 2

Context: ...edToken, PreTrainedTokenizer from ...utils import logging   logger = logging.get_logger(__name__)   VOCAB_F...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `lru_cache`

Occurrences: 2

Context: ...."""  import json import os from functools import lru_cache from typing import Optional  import regex as re  ...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `mask_token`

Occurrences: 8

Context: ... batching sequences of different lengths.         mask_token (`str`, *optional*, defaults to `"<mask>"`):     ...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `merge_file`

Occurrences: 4

Context: ...VOCAB_FILES_NAMES["vocab_file"]         )         merge_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `merges_file`

Occurrences: 5

Context: ...ES_NAMES = {     "vocab_file": "vocab.json",     "merges_file": "merges.txt",     "tokenizer_config_file": "tok...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `merges_handle`

Occurrences: 2

Context: ...      with open(merges_file, encoding="utf-8") as merges_handle:             bpe_merges = merges_handle.read().sp...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      # Copied f...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `multiple`

Occurrences: 1

Context: ...oken, which is used when building a sequence from multiple sequences, e.g. two sequences for             seq...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `new_word`

Occurrences: 8

Context: ...ak             first, second = bigram             new_word = []             i = 0             while i < len(...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `pad_token`

Occurrences: 8

Context: ...set to be this             token instead.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `prepare_for_model`

Occurrences: 1

Context: ...dding         special tokens using the tokenizer `prepare_for_model` method.          Args:             token_ids_0 (...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `prepare_for_tokenization`

Occurrences: 2

Context: ...els.roberta.tokenization_roberta.RobertaTokenizer.prepare_for_tokenization with Roberta->Blenderbot, RoBERTa->Blenderbot    ...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `prev_char`

Occurrences: 3

Context: ...le-length strings).     """     pairs = set()     prev_char = word[0]     for char in word[1:]:         pairs...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `regex`

Occurrences: 1

Context: ...ort lru_cache from typing import Optional  import regex as re  from ...tokenization_utils import AddedTok...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `save_directory`

Occurrences: 5

Context: ...RoBERTa->Blenderbot     def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `save_vocabulary`

Occurrences: 2

Context: ...els.roberta.tokenization_roberta.RobertaTokenizer.save_vocabulary with Roberta->Blenderbot, RoBERTa->Blenderbot    ...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `sep_token`

Occurrences: 9

Context: ...d of sequence.             The token used is the `sep_token`.              </Tip>          sep_token (`str`, ...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `sep_token_id`

Occurrences: 1

Context: ...`: List of zeros.         """         sep = [self.sep_token_id]         cls = [self.cls_token_id]          if to...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `sort_keys`

Occurrences: 1

Context: ...       f.write(json.dumps(self.encoder, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          index ...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `token_index`

Occurrences: 3

Context: ...te("#version: 0.2\n")             for bpe_tokens, token_index in sorted(self.bpe_ranks.items(), key=lambda kv: ...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `tokenization_roberta`

Occurrences: 14

Context: ...u_cache # Copied from transformers.models.roberta.tokenization_roberta.bytes_to_unicode def bytes_to_unicode():     """ ...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...ping import Optional  import regex as re  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...ut...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `tokenizer_config`

Occurrences: 1

Context: ...ile": "merges.txt",     "tokenizer_config_file": "tokenizer_config.json", }   @lru_cache # Copied from transformers....

[View in documentation](tokenization_blenderbot.py_docs.md)

### `tokenizer_config_file`

Occurrences: 1

Context: ...ocab.json",     "merges_file": "merges.txt",     "tokenizer_config_file": "tokenizer_config.json", }   @lru_cache # Copie...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `transformers`

Occurrences: 15

Context: ...enizer_config.json", }   @lru_cache # Copied from transformers.models.roberta.tokenization_roberta.bytes_to_unic...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `transformers.models.roberta.tokenization_roberta.RobertaTokenizer.__init__`

Occurrences: 1

Context: ..."input_ids", "attention_mask"]      # Copied from transformers.models.roberta.tokenization_roberta.RobertaTokenizer.__init__ with Roberta->Blenderbot, RoBERTa->Blenderbot    ...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `transformers.models.roberta.tokenization_roberta.RobertaTokenizer._convert_id_to_token`

Occurrences: 1

Context: ...f.encoder.get(self.unk_token))      # Copied from transformers.models.roberta.tokenization_roberta.RobertaTokenizer._convert_id_to_token with Roberta->Blenderbot, RoBERTa->Blenderbot    ...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `transformers.models.roberta.tokenization_roberta.RobertaTokenizer._convert_token_to_id`

Occurrences: 1

Context: ... "))         return bpe_tokens      # Copied from transformers.models.roberta.tokenization_roberta.RobertaTokenizer._convert_token_to_id with Roberta->Blenderbot, RoBERTa->Blenderbot    ...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `transformers.models.roberta.tokenization_roberta.RobertaTokenizer._tokenize`

Occurrences: 1

Context: ...en] = word         return word      # Copied from transformers.models.roberta.tokenization_roberta.RobertaTokenizer._tokenize with Roberta->Blenderbot, RoBERTa->Blenderbot    ...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `transformers.models.roberta.tokenization_roberta.RobertaTokenizer.bpe`

Occurrences: 1

Context: ..._encoder)         return vocab      # Copied from transformers.models.roberta.tokenization_roberta.RobertaTokenizer.bpe with Roberta->Blenderbot, RoBERTa->Blenderbot    ...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `transformers.models.roberta.tokenization_roberta.RobertaTokenizer.convert_tokens_to_string`

Occurrences: 1

Context: ...return self.decoder.get(index)      # Copied from transformers.models.roberta.tokenization_roberta.RobertaTokenizer.convert_tokens_to_string with Roberta->Blenderbot, RoBERTa->Blenderbot    ...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `transformers.models.roberta.tokenization_roberta.RobertaTokenizer.create_token_type_ids_from_sequences`

Occurrences: 1

Context: ...([0] * len(token_ids_1)) + [1]      # Copied from transformers.models.roberta.tokenization_roberta.RobertaTokenizer.create_token_type_ids_from_sequences with Roberta->Blenderbot, RoBERTa->Blenderbot    ...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `transformers.models.roberta.tokenization_roberta.RobertaTokenizer.get_special_tokens_mask`

Occurrences: 1

Context: ... return vocab_file, merge_file      # Copied from transformers.models.roberta.tokenization_roberta.RobertaTokenizer.get_special_tokens_mask with Roberta->Blenderbot, RoBERTa->Blenderbot    ...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `transformers.models.roberta.tokenization_roberta.RobertaTokenizer.get_vocab`

Occurrences: 1

Context: ...      return len(self.encoder)      # Copied from transformers.models.roberta.tokenization_roberta.RobertaTokenizer.get_vocab with Roberta->Blenderbot, RoBERTa->Blenderbot    ...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `transformers.models.roberta.tokenization_roberta.RobertaTokenizer.prepare_for_tokenization`

Occurrences: 1

Context: ...sep + token_ids_1 + sep) * [0]      # Copied from transformers.models.roberta.tokenization_roberta.RobertaTokenizer.prepare_for_tokenization with Roberta->Blenderbot, RoBERTa->Blenderbot    ...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `transformers.models.roberta.tokenization_roberta.RobertaTokenizer.save_vocabulary`

Occurrences: 1

Context: ...lf.errors)         return text      # Copied from transformers.models.roberta.tokenization_roberta.RobertaTokenizer.save_vocabulary with Roberta->Blenderbot, RoBERTa->Blenderbot    ...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `transformers.models.roberta.tokenization_roberta.RobertaTokenizer.vocab_size`

Occurrences: 1

Context: ...wargs,         )      @property     # Copied from transformers.models.roberta.tokenization_roberta.RobertaTokenizer.vocab_size with Roberta->Blenderbot, RoBERTa->Blenderbot    ...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `transformers.models.roberta.tokenization_roberta.bytes_to_unicode`

Occurrences: 1

Context: ...enizer_config.json", }   @lru_cache # Copied from transformers.models.roberta.tokenization_roberta.bytes_to_unicode def bytes_to_unicode():     """     Returns list ...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `transformers.models.roberta.tokenization_roberta.get_pairs`

Occurrences: 1

Context: ... cs]     return dict(zip(bs, cs))   # Copied from transformers.models.roberta.tokenization_roberta.get_pairs def get_pairs(word):     """     Return set of sy...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `typing`

Occurrences: 1

Context: ...on import os from functools import lru_cache from typing import Optional  import regex as re  from ...toke...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `unk_token`

Occurrences: 9

Context: ... sequence when built with special tokens.         unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `vocab_file`

Occurrences: 8

Context: ...get_logger(__name__)   VOCAB_FILES_NAMES = {     "vocab_file": "vocab.json",     "merges_file": "merges.txt", ...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...ng of words by the preceding space).     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `vocab_handle`

Occurrences: 2

Context: ...       with open(vocab_file, encoding="utf-8") as vocab_handle:             self.encoder = json.load(vocab_handl...

[View in documentation](tokenization_blenderbot.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...els.roberta.tokenization_roberta.RobertaTokenizer.vocab_size with Roberta->Blenderbot, RoBERTa->Blenderbot    ...

[View in documentation](tokenization_blenderbot.py_docs.md)

