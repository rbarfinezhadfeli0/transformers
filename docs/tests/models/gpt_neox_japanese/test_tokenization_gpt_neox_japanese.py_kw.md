# Keywords: test_tokenization_gpt_neox_japanese.py

**File**: `tests/models/gpt_neox_japanese/test_tokenization_gpt_neox_japanese.py`
**Keywords extracted**: 54

---

## Keyword Index

### `GPTNeoXJapaneseTokenizationTest`

Occurrences: 1

Context: ... TokenizerTesterMixin   @require_tokenizers class GPTNeoXJapaneseTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...seTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "abeja/gpt-neox-japane...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...rs, slow  from ...test_tokenization_common import TokenizerTesterMixin   @require_tokenizers class GPTNeoXJapaneseTokeni...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `add_prefix_space`

Occurrences: 1

Context: ...rom_pretrained_kwargs = {"do_clean_text": False, "add_prefix_space": False}      @classmethod     def setUpClass(cls...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `add_special_tokens`

Occurrences: 3

Context: ...izer)         ids = tokenizer.encode(output_text, add_special_tokens=False)         text = tokenizer.decode(ids, clean...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 2

Context: ...kens=False)          encoded_sentence = tokenizer.build_inputs_with_special_tokens(ids_1)         encoded_pair = tokenizer.build_inp...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...okens=False)         text = tokenizer.decode(ids, clean_up_tokenization_spaces=False)         return text, ids      def test_pre...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 2

Context: ..., 8, 0, 3, 5, 4, 6]         input_ids = tokenizer.convert_tokens_to_ids(tokens)         self.assertListEqual(input_ids, e...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `do_clean_text`

Occurrences: 1

Context: ..._tokenizer = False     from_pretrained_kwargs = {"do_clean_text": False, "add_prefix_space": False}      @classme...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `emoji_file`

Occurrences: 3

Context: ...ame, VOCAB_FILES_NAMES["vocab_file"])         cls.emoji_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `emoji_inv`

Occurrences: 1

Context: ...kens = {"emoji": {"\ud83d\ude00": "<|emoji1|>"}, "emoji_inv": {"<|emoji1|>": "\ud83d\ude00"}}  # 😀         cl...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `emoji_tokens`

Occurrences: 2

Context: ...",             "<|endoftext|>",         ]         emoji_tokens = {"emoji": {"\ud83d\ude00": "<|emoji1|>"}, "emoj...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `emoji_writer`

Occurrences: 2

Context: ...kens]))         with open(cls.emoji_file, "w") as emoji_writer:             emoji_writer.write(json.dumps(emoji_...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `encoded_pair`

Occurrences: 2

Context: ...r.build_inputs_with_special_tokens(ids_1)         encoded_pair = tokenizer.build_inputs_with_special_tokens(ids_...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `encoded_sentence`

Occurrences: 2

Context: ...e("どういたしまして。", add_special_tokens=False)          encoded_sentence = tokenizer.build_inputs_with_special_tokens(ids_...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `expected_ids`

Occurrences: 4

Context: ... conversion to ids without special tokens         expected_ids = [0, 2, 5, 4, 6, 8, 0, 3, 5, 4, 6]         input...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `expected_token`

Occurrences: 2

Context: ...       input_text = "こんにちは、世界。　こんばんは、㔺界。"         expected_token = ["こん", "にちは", "、", "世界", "。", "<SP>", "こん", "ばん...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...mpdirname         return GPTNeoXJapaneseTokenizer.from_pretrained(pretrained_name, **kwargs)      def get_input_out...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "abeja/gpt-neox-japanese-2.7b"     tokenizer_cl...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `from_pretrained_kwargs`

Occurrences: 1

Context: ...neseTokenizer     test_rust_tokenizer = False     from_pretrained_kwargs = {"do_clean_text": False, "add_prefix_space": Fa...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `get_clean_sequence`

Occurrences: 1

Context: ..."         return input_text, output_text      def get_clean_sequence(self, tokenizer):         input_text, output_text...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `get_input_output_texts`

Occurrences: 2

Context: ...om_pretrained(pretrained_name, **kwargs)      def get_input_output_texts(self, tokenizer):         input_text = "こんにちは、世界。...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `get_tokenizer`

Occurrences: 2

Context: ...on.dumps(emoji_tokens))      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs):         kwa...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `gpt_neox_japanese`

Occurrences: 1

Context: ...port os import unittest  from transformers.models.gpt_neox_japanese.tokenization_gpt_neox_japanese import (     VOCAB...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `input_ids`

Occurrences: 4

Context: ...d_ids = [0, 2, 5, 4, 6, 8, 0, 3, 5, 4, 6]         input_ids = tokenizer.convert_tokens_to_ids(tokens)        ...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `input_text`

Occurrences: 5

Context: ... get_input_output_texts(self, tokenizer):         input_text = "こんにちは、世界。 \nこんばんは、㔺界。😀"         output_text = ...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `input_tokens`

Occurrences: 2

Context: ...ing conversion to ids with special tokens         input_tokens = tokens + [tokenizer.unk_token]         expected...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `json`

Occurrences: 2

Context: ...ons and # limitations under the License.   import json import os import unittest  from transformers.mode...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `output_text`

Occurrences: 4

Context: ...    input_text = "こんにちは、世界。 \nこんばんは、㔺界。😀"         output_text = "こんにちは、世界。 \nこんばんは、世界。😀"         return input_t...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `pretrained_name`

Occurrences: 4

Context: ...ns))      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs):         kwargs.update(cls.specia...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...kenizer, ) from transformers.testing_utils import require_tokenizers, slow  from ...test_tokenization_common import To...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ...d_prefix_space": False}      @classmethod     def setUpClass(cls):         super().setUpClass()          vocab...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `special_tokens_map`

Occurrences: 2

Context: ... {"<|emoji1|>": "\ud83d\ude00"}}  # 😀         cls.special_tokens_map = {"unk_token": "<unk>"}          cls.vocab_file ...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `test_conversion_reversible`

Occurrences: 1

Context: ...pair == ids_1 + ids_2      @unittest.skip     def test_conversion_reversible(self):         # Intentionally convert some words...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ...f):         pass  # TODO add if relevant      def test_full_tokenizer(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `test_maximum_encoding_length_pair_input`

Occurrences: 1

Context: ...f):         pass  # TODO add if relevant      def test_maximum_encoding_length_pair_input(self):         pass  # TODO add if relevant      ...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `test_maximum_encoding_length_single_input`

Occurrences: 1

Context: ...f):         pass  # TODO add if relevant      def test_maximum_encoding_length_single_input(self):         pass  # TODO add if relevant      ...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `test_padding_different_model_input_name`

Occurrences: 1

Context: ...(reason="tokenizer has no padding token")     def test_padding_different_model_input_name(self):         pass ...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `test_pretokenized_inputs`

Occurrences: 1

Context: ...n_spaces=False)         return text, ids      def test_pretokenized_inputs(self):         pass  # TODO add if relevant      ...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 1

Context: ...   tokenizer_class = GPTNeoXJapaneseTokenizer     test_rust_tokenizer = False     from_pretrained_kwargs = {"do_clean_t...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `test_sequence_builders`

Occurrences: 1

Context: ...Equal(input_ids, expected_ids)      @slow     def test_sequence_builders(self):         tokenizer = self.tokenizer_class.f...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...ng_utils import require_tokenizers, slow  from ...test_tokenization_common import TokenizerTesterMixin   @require_tokenizers...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...    GPTNeoXJapaneseTokenizer, ) from transformers.testing_utils import require_tokenizers, slow  from ...test_tok...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `tokenization_gpt_neox_japanese`

Occurrences: 1

Context: ...ttest  from transformers.models.gpt_neox_japanese.tokenization_gpt_neox_japanese import (     VOCAB_FILES_NAMES,     GPTNeoXJapane...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `tokenizer_class`

Occurrences: 2

Context: ...retrained_id = "abeja/gpt-neox-japanese-2.7b"     tokenizer_class = GPTNeoXJapaneseTokenizer     test_rust_tokenize...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `transformers.models.gpt_neox_japanese.tokenization_gpt_neox_japanese`

Occurrences: 1

Context: ...se.   import json import os import unittest  from transformers.models.gpt_neox_japanese.tokenization_gpt_neox_japanese import (     VOCAB_FILES_NAMES,     GPTNeoXJapane...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...FILES_NAMES,     GPTNeoXJapaneseTokenizer, ) from transformers.testing_utils import require_tokenizers, slow  from ...test_tok...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...under the License.   import json import os import unittest  from transformers.models.gpt_neox_japanese.token...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `unk_token`

Occurrences: 2

Context: ...\ude00"}}  # 😀         cls.special_tokens_map = {"unk_token": "<unk>"}          cls.vocab_file = os.path.join...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `vocab_file`

Occurrences: 3

Context: ..._tokens_map = {"unk_token": "<unk>"}          cls.vocab_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `vocab_tokens`

Occurrences: 2

Context: ...Class(cls):         super().setUpClass()          vocab_tokens = [             "こん",             "こんに",         ...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

### `vocab_writer`

Occurrences: 2

Context: ...th open(cls.vocab_file, "w", encoding="utf-8") as vocab_writer:             vocab_writer.write("".join([x + "\n"...

[View in documentation](test_tokenization_gpt_neox_japanese.py_docs.md)

