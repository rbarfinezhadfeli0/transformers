# Keywords: tokenization_openai.py

**File**: `src/transformers/models/openai/tokenization_openai.py`
**Keywords extracted**: 74

---

## Keyword Index

### `BasicTokenizer`

Occurrences: 7

Context: ...d from transformers.models.bert.tokenization_bert.BasicTokenizer class BasicTokenizer:     """     Constructs a Ba...

[View in documentation](tokenization_openai.py_docs.md)

### `English`

Occurrences: 5

Context: ...ese         # models. This is also applied to the English models now, but it doesn't         # matter since...

[View in documentation](tokenization_openai.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2018 The Open AI Team Authors and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_openai.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...     self.fix_text = ftfy.fix_text         except ImportError:             logger.warning("ftfy or spacy is not...

[View in documentation](tokenization_openai.py_docs.md)

### `OpenAIGPTTokenizer`

Occurrences: 2

Context: ...\n]+", " ", text)     return text.strip()   class OpenAIGPTTokenizer(PreTrainedTokenizer):     """     Construct a GPT...

[View in documentation](tokenization_openai.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...s import re import unicodedata from typing import Optional  from ...tokenization_utils import PreTrainedToke...

[View in documentation](tokenization_openai.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 4

Context: ...mport Optional  from ...tokenization_utils import PreTrainedTokenizer, _is_control, _is_punctuation, _is_whitespace fro...

[View in documentation](tokenization_openai.py_docs.md)

### `SpaCy`

Occurrences: 3

Context: ...rities:      - lowercases all inputs,     - uses `SpaCy` tokenizer and `ftfy` for pre-BPE tokenization if...

[View in documentation](tokenization_openai.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...  j = word.index(first, i)                 except ValueError:                     new_word.extend(word[i:])   ...

[View in documentation](tokenization_openai.py_docs.md)

### `WordPieceTokenizer`

Occurrences: 1

Context: ...f a piece of text. For sub-word tokenization, see WordPieceTokenizer.          Args:             never_split (`List[st...

[View in documentation](tokenization_openai.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...the words, such as contractions.     """      def __init__(         self,         do_lower_case=True,       ...

[View in documentation](tokenization_openai.py_docs.md)

### `_clean_text`

Occurrences: 2

Context: ...r_split else self.never_split         text = self._clean_text(text)          # This was added on November 1st, ...

[View in documentation](tokenization_openai.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ...token, self.encoder.get(self.unk_token))      def _convert_id_to_token(self, index):         """Converts an id in a toke...

[View in documentation](tokenization_openai.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...split(" ")))         return split_tokens      def _convert_token_to_id(self, token):         """Converts a token (str) i...

[View in documentation](tokenization_openai.py_docs.md)

### `_is_chinese_char`

Occurrences: 2

Context: ...t:             cp = ord(char)             if self._is_chinese_char(cp):                 output.append(" ")          ...

[View in documentation](tokenization_openai.py_docs.md)

### `_run_split_on_punc`

Occurrences: 2

Context: ...cents(token)             split_tokens.extend(self._run_split_on_punc(token, never_split))          output_tokens = whi...

[View in documentation](tokenization_openai.py_docs.md)

### `_run_strip_accents`

Occurrences: 3

Context: ...s not False:                         token = self._run_strip_accents(token)                 elif self.strip_accents:  ...

[View in documentation](tokenization_openai.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ....cache[token] = word         return word      def _tokenize(self, text):         """Tokenize a string."""    ...

[View in documentation](tokenization_openai.py_docs.md)

### `_tokenize_chinese_chars`

Occurrences: 2

Context: ...f.tokenize_chinese_chars:             text = self._tokenize_chinese_chars(text)         # prevents treating the same charac...

[View in documentation](tokenization_openai.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...b(self):         return dict(self.encoder, **self.added_tokens_encoder)      def bpe(self, token):         word = tuple(...

[View in documentation](tokenization_openai.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(self, vocab_file, merges_file...

[View in documentation](tokenization_openai.py_docs.md)

### `bpe_ranks`

Occurrences: 4

Context: ...(merge.split()) for merge in merges]         self.bpe_ranks = dict(zip(merges, range(len(merges))))         s...

[View in documentation](tokenization_openai.py_docs.md)

### `bpe_tokens`

Occurrences: 2

Context: ...  writer.write("#version: 0.2\n")             for bpe_tokens, token_index in sorted(self.bpe_ranks.items(), ke...

[View in documentation](tokenization_openai.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ... self.decoder.get(index, self.unk_token)      def convert_tokens_to_string(self, tokens):         """Converts a sequence of ...

[View in documentation](tokenization_openai.py_docs.md)

### `do_basic_tokenize`

Occurrences: 1

Context: ...okenization. Only has an effect when             `do_basic_tokenize=True`         tokenize_chinese_chars (`bool`, *op...

[View in documentation](tokenization_openai.py_docs.md)

### `do_lower_case`

Occurrences: 7

Context: ...plitting, lower casing, etc.).      Args:         do_lower_case (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_openai.py_docs.md)

### `do_split_on_punc`

Occurrences: 5

Context: ...or `lowercase` (as in the original BERT).         do_split_on_punc (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_openai.py_docs.md)

### `ensure_ascii`

Occurrences: 1

Context: ...son.dumps(self.encoder, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          index = 0         with op...

[View in documentation](tokenization_openai.py_docs.md)

### `filename_prefix`

Occurrences: 5

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_openai.py_docs.md)

### `fix_text`

Occurrences: 5

Context: ...       self.nlp = _nlp.tokenizer             self.fix_text = ftfy.fix_text         except ImportError:      ...

[View in documentation](tokenization_openai.py_docs.md)

### `ftfy`

Occurrences: 6

Context: ...ses all inputs,     - uses `SpaCy` tokenizer and `ftfy` for pre-BPE tokenization if they are installed, ...

[View in documentation](tokenization_openai.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...e from ...utils import logging   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {     "vocab_file"...

[View in documentation](tokenization_openai.py_docs.md)

### `get_pairs`

Occurrences: 3

Context: ...append(char)         return "".join(output)   def get_pairs(word):     """     Return set of symbol pairs in ...

[View in documentation](tokenization_openai.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...(self):         return len(self.encoder)      def get_vocab(self):         return dict(self.encoder, **self.a...

[View in documentation](tokenization_openai.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...mes = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(self, vocab...

[View in documentation](tokenization_openai.py_docs.md)

### `json`

Occurrences: 4

Context: ...""Tokenization classes for OpenAI GPT."""  import json import os import re import unicodedata from typin...

[View in documentation](tokenization_openai.py_docs.md)

### `level`

Occurrences: 1

Context: ...poses. Now implemented directly at the base class level (see                 [`PreTrainedTokenizer.tokeni...

[View in documentation](tokenization_openai.py_docs.md)

### `logging`

Occurrences: 2

Context: ..._punctuation, _is_whitespace from ...utils import logging   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_openai.py_docs.md)

### `merge_file`

Occurrences: 4

Context: ...VOCAB_FILES_NAMES["vocab_file"]         )         merge_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_openai.py_docs.md)

### `merges_file`

Occurrences: 5

Context: ...ES_NAMES = {     "vocab_file": "vocab.json",     "merges_file": "merges.txt", }   # Copied from transformers.mo...

[View in documentation](tokenization_openai.py_docs.md)

### `merges_handle`

Occurrences: 2

Context: ...      with open(merges_file, encoding="utf-8") as merges_handle:             merges = merges_handle.read().split(...

[View in documentation](tokenization_openai.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init...

[View in documentation](tokenization_openai.py_docs.md)

### `never_split`

Occurrences: 18

Context: ...t to lowercase the input when tokenizing.         never_split (`Iterable`, *optional*):             Collection ...

[View in documentation](tokenization_openai.py_docs.md)

### `new_word`

Occurrences: 8

Context: ...ak             first, second = bigram             new_word = []             i = 0             while i < len(...

[View in documentation](tokenization_openai.py_docs.md)

### `orig_tokens`

Occurrences: 2

Context: ...text = unicodedata.normalize("NFC", text)         orig_tokens = whitespace_tokenize(unicode_normalized_text)   ...

[View in documentation](tokenization_openai.py_docs.md)

### `out_string`

Occurrences: 2

Context: ...of tokens (string) in a single string."""         out_string = "".join(tokens).replace("</w>", " ").strip()   ...

[View in documentation](tokenization_openai.py_docs.md)

### `output_tokens`

Occurrences: 2

Context: ...._run_split_on_punc(token, never_split))          output_tokens = whitespace_tokenize(" ".join(split_tokens))    ...

[View in documentation](tokenization_openai.py_docs.md)

### `prev_char`

Occurrences: 3

Context: ...length     strings)     """     pairs = set()     prev_char = word[0]     for char in word[1:]:         pairs...

[View in documentation](tokenization_openai.py_docs.md)

### `save_directory`

Occurrences: 5

Context: ... return out_string      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_openai.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ..., " ").strip()         return out_string      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_openai.py_docs.md)

### `sort_keys`

Occurrences: 1

Context: ...       f.write(json.dumps(self.encoder, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          index ...

[View in documentation](tokenization_openai.py_docs.md)

### `spacy.lang.en`

Occurrences: 1

Context: ...    try:             import ftfy             from spacy.lang.en import English              _nlp = English()     ...

[View in documentation](tokenization_openai.py_docs.md)

### `split_tokens`

Occurrences: 7

Context: ...tespace_tokenize(unicode_normalized_text)         split_tokens = []         for token in orig_tokens:           ...

[View in documentation](tokenization_openai.py_docs.md)

### `start_new_word`

Occurrences: 4

Context: ...         chars = list(text)         i = 0         start_new_word = True         output = []         while i < len(...

[View in documentation](tokenization_openai.py_docs.md)

### `strip_accents`

Occurrences: 6

Context: ...om/huggingface/transformers/issues/328)).         strip_accents (`bool`, *optional*):             Whether or not ...

[View in documentation](tokenization_openai.py_docs.md)

### `text_standardize`

Occurrences: 2

Context: ...)         prev_char = char     return pairs   def text_standardize(text):     """     fixes some issues the spacy to...

[View in documentation](tokenization_openai.py_docs.md)

### `token_index`

Occurrences: 3

Context: ...te("#version: 0.2\n")             for bpe_tokens, token_index in sorted(self.bpe_ranks.items(), key=lambda kv: ...

[View in documentation](tokenization_openai.py_docs.md)

### `tokenization_bert`

Occurrences: 2

Context: ....txt", }   # Copied from transformers.models.bert.tokenization_bert.whitespace_tokenize def whitespace_tokenize(text)...

[View in documentation](tokenization_openai.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ... unicodedata from typing import Optional  from ...tokenization_utils import PreTrainedTokenizer, _is_control, _is_punc...

[View in documentation](tokenization_openai.py_docs.md)

### `tokenize`

Occurrences: 4

Context: ...efaults to `True`):             Whether or not to tokenize Chinese characters.              This should like...

[View in documentation](tokenization_openai.py_docs.md)

### `tokenize_chinese_chars`

Occurrences: 5

Context: ...when             `do_basic_tokenize=True`         tokenize_chinese_chars (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_openai.py_docs.md)

### `transformers.models.bert.tokenization_bert.BasicTokenizer`

Occurrences: 1

Context: ... = text.split()     return tokens   # Copied from transformers.models.bert.tokenization_bert.BasicTokenizer class BasicTokenizer:     """     Constructs a Ba...

[View in documentation](tokenization_openai.py_docs.md)

### `transformers.models.bert.tokenization_bert.whitespace_tokenize`

Occurrences: 1

Context: ...   "merges_file": "merges.txt", }   # Copied from transformers.models.bert.tokenization_bert.whitespace_tokenize def whitespace_tokenize(text):     """Runs basic ...

[View in documentation](tokenization_openai.py_docs.md)

### `typing`

Occurrences: 1

Context: ... json import os import re import unicodedata from typing import Optional  from ...tokenization_utils impor...

[View in documentation](tokenization_openai.py_docs.md)

### `unicode_normalized_text`

Occurrences: 2

Context: ...nicode codepoints as different characters         unicode_normalized_text = unicodedata.normalize("NFC", text)         orig...

[View in documentation](tokenization_openai.py_docs.md)

### `unicodedata`

Occurrences: 4

Context: ...I GPT."""  import json import os import re import unicodedata from typing import Optional  from ...tokenization...

[View in documentation](tokenization_openai.py_docs.md)

### `unk_token`

Occurrences: 6

Context: ...r`):             Path to the merges file.         unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_openai.py_docs.md)

### `vocab_file`

Occurrences: 8

Context: ....get_logger(__name__)  VOCAB_FILES_NAMES = {     "vocab_file": "vocab.json",     "merges_file": "merges.txt", ...

[View in documentation](tokenization_openai.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...o be this             token instead.     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_openai.py_docs.md)

### `vocab_handle`

Occurrences: 2

Context: ...       with open(vocab_file, encoding="utf-8") as vocab_handle:             self.encoder = json.load(vocab_handl...

[View in documentation](tokenization_openai.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...self):         return True      @property     def vocab_size(self):         return len(self.encoder)      def ...

[View in documentation](tokenization_openai.py_docs.md)

### `whitespace_tokenize`

Occurrences: 4

Context: ...d from transformers.models.bert.tokenization_bert.whitespace_tokenize def whitespace_tokenize(text):     """Runs basic ...

[View in documentation](tokenization_openai.py_docs.md)

