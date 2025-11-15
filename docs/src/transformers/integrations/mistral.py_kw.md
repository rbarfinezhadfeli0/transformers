# Keywords: mistral.py

**File**: `src/transformers/integrations/mistral.py`
**Keywords extracted**: 41

---

## Keyword Index

### `ByteLevel`

Occurrences: 3

Context: ...d", invert=False),                 pre_tokenizers.ByteLevel(add_prefix_space=self.add_prefix_space, use_regex...

[View in documentation](mistral.py_docs.md)

### `LlamaTokenizerFast`

Occurrences: 2

Context: ...izers.models import BPE  from transformers import LlamaTokenizerFast from transformers.convert_slow_tokenizer import b...

[View in documentation](mistral.py_docs.md)

### `MistralConverter`

Occurrences: 2

Context: ...rt_slow_tokenizer import bytes_to_unicode   class MistralConverter:     """     A general tiktoken converter.     ""...

[View in documentation](mistral.py_docs.md)

### `MistralTokenizer`

Occurrences: 2

Context: ...m mistral_common.tokens.tokenizers.mistral import MistralTokenizer      # Load directly using their lib     mistral_...

[View in documentation](mistral.py_docs.md)

### `Regex`

Occurrences: 2

Context: ...from tokenizers import Regex, Tokenizer, decoders, pre_tokenizers, processors ...

[View in documentation](mistral.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...   A general tiktoken converter.     """      def __init__(         self,         vocab=None,         patter...

[View in documentation](mistral.py_docs.md)

### `add_prefix_space`

Occurrences: 5

Context: ...{N}]+[\r\n]*|\s*[\r\n]+|\s+(?!\S)|\s+""",         add_prefix_space=False,         additional_special_tokens=None,   ...

[View in documentation](mistral.py_docs.md)

### `add_special_tokens`

Occurrences: 2

Context: ....decoder = decoders.ByteLevel()         tokenizer.add_special_tokens(self.additional_special_tokens)          tokenize...

[View in documentation](mistral.py_docs.md)

### `additional_special_tokens`

Occurrences: 7

Context: ...)|\s+""",         add_prefix_space=False,         additional_special_tokens=None,         **kwargs,     ):         self.vocab...

[View in documentation](mistral.py_docs.md)

### `all_special`

Occurrences: 5

Context: ...okenizer.tokenizer._tekken_token2id_nospecial     all_special = [         token.value if hasattr(token, "value"...

[View in documentation](mistral.py_docs.md)

### `bpe_ranks`

Occurrences: 7

Context: ...ocab_merges_from_model(self, vocab: str):         bpe_ranks = vocab         byte_encoder = bytes_to_unicode()...

[View in documentation](mistral.py_docs.md)

### `byte_encoder`

Occurrences: 2

Context: ...f, vocab: str):         bpe_ranks = vocab         byte_encoder = bytes_to_unicode()          def token_bytes_to_...

[View in documentation](mistral.py_docs.md)

### `bytes_to_unicode`

Occurrences: 2

Context: ...t from transformers.convert_slow_tokenizer import bytes_to_unicode   class MistralConverter:     """     A general t...

[View in documentation](mistral.py_docs.md)

### `convert_slow_tokenizer`

Occurrences: 1

Context: ...rmers import LlamaTokenizerFast from transformers.convert_slow_tokenizer import bytes_to_unicode   class MistralConverter:...

[View in documentation](mistral.py_docs.md)

### `convert_tekken_tokenizer`

Occurrences: 1

Context: ...im_offsets=False)          return tokenizer   def convert_tekken_tokenizer(tokenizer_file: str):     """Convert a "tekken" t...

[View in documentation](mistral.py_docs.md)

### `converted`

Occurrences: 2

Context: ...e_merges = True         return tokenizer      def converted(self) -> Tokenizer:         tokenizer = self.toke...

[View in documentation](mistral.py_docs.md)

### `extract_vocab_merges_from_model`

Occurrences: 2

Context: ...ecial_tokens = additional_special_tokens      def extract_vocab_merges_from_model(self, vocab: str):         bpe_ranks = vocab     ...

[View in documentation](mistral.py_docs.md)

### `from_file`

Occurrences: 1

Context: ...heir lib     mistral_tokenizer = MistralTokenizer.from_file(tokenizer_file)      # Extract vocab and special ...

[View in documentation](mistral.py_docs.md)

### `fuse_unk`

Occurrences: 1

Context: ...  tokenizer = Tokenizer(BPE(vocab_scores, merges, fuse_unk=False))         if hasattr(tokenizer.model, "igno...

[View in documentation](mistral.py_docs.md)

### `ignore_merges`

Occurrences: 2

Context: ..._unk=False))         if hasattr(tokenizer.model, "ignore_merges"):             tokenizer.model.ignore_merges = Tr...

[View in documentation](mistral.py_docs.md)

### `instruct_tokenizer`

Occurrences: 2

Context: ... and special tokens     vocab = mistral_tokenizer.instruct_tokenizer.tokenizer._tekken_token2id_nospecial     all_spec...

[View in documentation](mistral.py_docs.md)

### `mistral_common`

Occurrences: 1

Context: ...ken format -- need to use the Converter      from mistral_common.tokens.tokenizers.mistral import MistralTokenizer...

[View in documentation](mistral.py_docs.md)

### `mistral_common.tokens.tokenizers.mistral`

Occurrences: 1

Context: ...ken format -- need to use the Converter      from mistral_common.tokens.tokenizers.mistral import MistralTokenizer      # Load directly usin...

[View in documentation](mistral.py_docs.md)

### `mistral_tokenizer`

Occurrences: 3

Context: ...okenizer      # Load directly using their lib     mistral_tokenizer = MistralTokenizer.from_file(tokenizer_file)     ...

[View in documentation](mistral.py_docs.md)

### `piece_l`

Occurrences: 4

Context: ...ndex in range(1, len(token)):                     piece_l, piece_r = token[:index], token[index:]          ...

[View in documentation](mistral.py_docs.md)

### `piece_r`

Occurrences: 4

Context: ...ange(1, len(token)):                     piece_l, piece_r = token[:index], token[index:]                   ...

[View in documentation](mistral.py_docs.md)

### `post_processor`

Occurrences: 1

Context: ...elf.additional_special_tokens)          tokenizer.post_processor = processors.ByteLevel(trim_offsets=False)       ...

[View in documentation](mistral.py_docs.md)

### `pre_tokenizer`

Occurrences: 1

Context: ...   tokenizer = self.tokenizer()         tokenizer.pre_tokenizer = pre_tokenizers.Sequence(             [         ...

[View in documentation](mistral.py_docs.md)

### `pre_tokenizers`

Occurrences: 4

Context: ...rom tokenizers import Regex, Tokenizer, decoders, pre_tokenizers, processors from tokenizers.models import BPE  fr...

[View in documentation](mistral.py_docs.md)

### `specials_tokens`

Occurrences: 3

Context: ...tokenizer.tokenizer._all_special_tokens     ]     specials_tokens = {token: all_special.index(token) for token in a...

[View in documentation](mistral.py_docs.md)

### `token_bytes_to_string`

Occurrences: 4

Context: ...   byte_encoder = bytes_to_unicode()          def token_bytes_to_string(b):             return "".join([byte_encoder[ord(...

[View in documentation](mistral.py_docs.md)

### `tokenizer`

Occurrences: 18

Context: ... in merges]         return vocab, merges      def tokenizer(self):         vocab_scores, merges = self.extrac...

[View in documentation](mistral.py_docs.md)

### `tokenizer_file`

Occurrences: 2

Context: ...  return tokenizer   def convert_tekken_tokenizer(tokenizer_file: str):     """Convert a "tekken" tokenizer to a f...

[View in documentation](mistral.py_docs.md)

### `tokenizer_object`

Occurrences: 1

Context: ...nvert     tokenizer = LlamaTokenizerFast(         tokenizer_object=MistralConverter(vocab=vocab, additional_special_...

[View in documentation](mistral.py_docs.md)

### `tokenizers`

Occurrences: 3

Context: ...from tokenizers import Regex, Tokenizer, decoders, pre_tokenizers...

[View in documentation](mistral.py_docs.md)

### `tokenizers.models`

Occurrences: 1

Context: ...enizer, decoders, pre_tokenizers, processors from tokenizers.models import BPE  from transformers import LlamaTokeniz...

[View in documentation](mistral.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...rocessors from tokenizers.models import BPE  from transformers import LlamaTokenizerFast from transformers.conve...

[View in documentation](mistral.py_docs.md)

### `transformers.convert_slow_tokenizer`

Occurrences: 1

Context: ... from transformers import LlamaTokenizerFast from transformers.convert_slow_tokenizer import bytes_to_unicode   class MistralConverter:...

[View in documentation](mistral.py_docs.md)

### `trim_offsets`

Occurrences: 1

Context: ...  tokenizer.post_processor = processors.ByteLevel(trim_offsets=False)          return tokenizer   def convert_te...

[View in documentation](mistral.py_docs.md)

### `use_regex`

Occurrences: 1

Context: ...ByteLevel(add_prefix_space=self.add_prefix_space, use_regex=False),             ]         )         tokenizer...

[View in documentation](mistral.py_docs.md)

### `vocab_scores`

Occurrences: 2

Context: ...n vocab, merges      def tokenizer(self):         vocab_scores, merges = self.extract_vocab_merges_from_model(se...

[View in documentation](mistral.py_docs.md)

