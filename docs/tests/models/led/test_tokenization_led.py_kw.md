# Keywords: test_tokenization_led.py

**File**: `tests/models/led/test_tokenization_led.py`
**Keywords extracted**: 70

---

## Keyword Index

### `BatchEncoding`

Occurrences: 3

Context: ... import cached_property  from transformers import BatchEncoding, LEDTokenizer, LEDTokenizerFast from transformers...

[View in documentation](test_tokenization_led.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_led.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...estTokenizationLED(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "allenai/led-base-1638...

[View in documentation](test_tokenization_led.py_docs.md)

### `TestTokenizationLED`

Occurrences: 1

Context: ... TokenizerTesterMixin   @require_tokenizers class TestTokenizationLED(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_led.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...re_torch  from ...test_tokenization_common import TokenizerTesterMixin   @require_tokenizers class TestTokenizationLED(T...

[View in documentation](test_tokenization_led.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 3

Context: ...m transformers.models.led.tokenization_led import VOCAB_FILES_NAMES from transformers.testing_utils import require_to...

[View in documentation](test_tokenization_led.py_docs.md)

### `add_special_tokens`

Occurrences: 2

Context: ...     tokens_r = tokenizer_r.encode_plus(sentence, add_special_tokens=True, return_token_type_ids=True)                ...

[View in documentation](test_tokenization_led.py_docs.md)

### `attention_mask`

Occurrences: 6

Context: ...shape)             self.assertEqual((2, 9), batch.attention_mask.shape)             result = batch.input_ids.tolis...

[View in documentation](test_tokenization_led.py_docs.md)

### `bos_token_id`

Occurrences: 2

Context: ...    self.assertTrue((input_ids[:, 0] == tokenizer.bos_token_id).all().item())             self.assertTrue((label...

[View in documentation](test_tokenization_led.py_docs.md)

### `cached_property`

Occurrences: 3

Context: ...n import os import unittest from functools import cached_property  from transformers import BatchEncoding, LEDToken...

[View in documentation](test_tokenization_led.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 2

Context: ...    )                  tokens_r_str = tokenizer_r.convert_ids_to_tokens(tokens_r["input_ids"])                 tokens_p_s...

[View in documentation](test_tokenization_led.py_docs.md)

### `decoder_attention_mask`

Occurrences: 1

Context: ...In("labels", batch)             self.assertNotIn("decoder_attention_mask", batch)      @require_torch     def test_tokeniz...

[View in documentation](test_tokenization_led.py_docs.md)

### `default_tokenizer`

Occurrences: 7

Context: ...wer", "lower newer"      @cached_property     def default_tokenizer(self):         return LEDTokenizer.from_pretraine...

[View in documentation](test_tokenization_led.py_docs.md)

### `default_tokenizer_fast`

Occurrences: 7

Context: ...ai/led-base-16384")      @cached_property     def default_tokenizer_fast(self):         return LEDTokenizerFast.from_pretr...

[View in documentation](test_tokenization_led.py_docs.md)

### `encode_plus`

Occurrences: 2

Context: ...sentence."                 tokens_r = tokenizer_r.encode_plus(sentence, add_special_tokens=True, return_token_t...

[View in documentation](test_tokenization_led.py_docs.md)

### `encoded_output`

Occurrences: 4

Context: ..., 0, 0, 0], [0, 0, 0, 0, 0, -1, -1]]              encoded_output = tokenizer(src_text, padding=False)             ...

[View in documentation](test_tokenization_led.py_docs.md)

### `eos_token_id`

Occurrences: 2

Context: ...   self.assertTrue((input_ids[:, -1] == tokenizer.eos_token_id).all().item())             self.assertTrue((label...

[View in documentation](test_tokenization_led.py_docs.md)

### `expected_global_attention_mask`

Occurrences: 2

Context: ...ry of the text.", "Another summary."]             expected_global_attention_mask = [[0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, -1, -1]...

[View in documentation](test_tokenization_led.py_docs.md)

### `expected_src_tokens`

Occurrences: 3

Context: ..., "Another paragraph for summarization."]         expected_src_tokens = [0, 250, 251, 17818, 13, 39186, 1938, 4, 2]    ...

[View in documentation](test_tokenization_led.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...cls.tmpdirname         return cls.tokenizer_class.from_pretrained(pretrained_name, **kwargs)      @classmethod     ...

[View in documentation](test_tokenization_led.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...LED(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "allenai/led-base-16384"     tokenizer_class = ...

[View in documentation](test_tokenization_led.py_docs.md)

### `functools`

Occurrences: 1

Context: ...cense. import json import os import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_tokenization_led.py_docs.md)

### `get_input_output_texts`

Occurrences: 1

Context: ...om_pretrained(pretrained_name, **kwargs)      def get_input_output_texts(self, tokenizer):         return "lower newer", "...

[View in documentation](test_tokenization_led.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 2

Context: ...trained_name, **kwargs)      @classmethod     def get_rust_tokenizer(cls, pretrained_name=None, **kwargs):         kwa...

[View in documentation](test_tokenization_led.py_docs.md)

### `get_tokenizer`

Occurrences: 2

Context: ...rite("\n".join(merges))      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs):         kwa...

[View in documentation](test_tokenization_led.py_docs.md)

### `global_attention_mask`

Occurrences: 2

Context: ..._text, padding=False)             encoded_output["global_attention_mask"] = [[0] * len(x) for x in encoded_output["input_...

[View in documentation](test_tokenization_led.py_docs.md)

### `input_ids`

Occurrences: 15

Context: ...ding)              self.assertEqual((2, 9), batch.input_ids.shape)             self.assertEqual((2, 9), batch...

[View in documentation](test_tokenization_led.py_docs.md)

### `json`

Occurrences: 2

Context: ...sions and # limitations under the License. import json import os import unittest from functools import c...

[View in documentation](test_tokenization_led.py_docs.md)

### `max_length`

Occurrences: 3

Context: ...er_fast]:             batch = tokenizer(src_text, max_length=len(expected_src_tokens), padding=True, return_te...

[View in documentation](test_tokenization_led.py_docs.md)

### `merges_file`

Occurrences: 3

Context: ...ame, VOCAB_FILES_NAMES["vocab_file"])         cls.merges_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_led.py_docs.md)

### `pretrained_name`

Occurrences: 12

Context: ...es))      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs):         kwargs.update(cls.specia...

[View in documentation](test_tokenization_led.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...ILES_NAMES from transformers.testing_utils import require_tokenizers, require_torch  from ...test_tokenization_common ...

[View in documentation](test_tokenization_led.py_docs.md)

### `require_torch`

Occurrences: 7

Context: ...sformers.testing_utils import require_tokenizers, require_torch  from ...test_tokenization_common import Tokenize...

[View in documentation](test_tokenization_led.py_docs.md)

### `return_tensors`

Occurrences: 6

Context: ...ax_length=len(expected_src_tokens), padding=True, return_tensors="pt")             self.assertIsInstance(batch, Ba...

[View in documentation](test_tokenization_led.py_docs.md)

### `return_token_type_ids`

Occurrences: 2

Context: ..._r.encode_plus(sentence, add_special_tokens=True, return_token_type_ids=True)                 tokens_p = tokenizer_p.enco...

[View in documentation](test_tokenization_led.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 2

Context: ...ase-16384"     tokenizer_class = LEDTokenizer     rust_tokenizer_class = LEDTokenizerFast     test_rust_tokenizer = True...

[View in documentation](test_tokenization_led.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ...t_rust_tokenizer = True      @classmethod     def setUpClass(cls):         super().setUpClass()          vocab...

[View in documentation](test_tokenization_led.py_docs.md)

### `special_tokens_map`

Occurrences: 3

Context: ..."\u0120l o", "\u0120lo w", "e r", ""]         cls.special_tokens_map = {"unk_token": "<unk>"}          cls.vocab_file ...

[View in documentation](test_tokenization_led.py_docs.md)

### `src_text`

Occurrences: 8

Context: ...e_torch     def test_prepare_batch(self):         src_text = ["A long paragraph for summarization.", "Anothe...

[View in documentation](test_tokenization_led.py_docs.md)

### `test_embedded_special_tokens`

Occurrences: 1

Context: ..._pretokenized_inputs(self):         pass      def test_embedded_special_tokens(self):         for tokenizer, pretrained_name, kw...

[View in documentation](test_tokenization_led.py_docs.md)

### `test_global_attention_mask`

Occurrences: 1

Context: ...ken_id).all().item())      @require_torch     def test_global_attention_mask(self):         for tokenizer in [self.default_tok...

[View in documentation](test_tokenization_led.py_docs.md)

### `test_prepare_batch`

Occurrences: 1

Context: ...enai/led-base-16384")      @require_torch     def test_prepare_batch(self):         src_text = ["A long paragraph for ...

[View in documentation](test_tokenization_led.py_docs.md)

### `test_prepare_batch_empty_target_text`

Occurrences: 1

Context: ...d_src_tokens, result)      @require_torch     def test_prepare_batch_empty_target_text(self):         src_text = ["A long paragraph for ...

[View in documentation](test_tokenization_led.py_docs.md)

### `test_prepare_batch_not_longer_than_maxlen`

Occurrences: 1

Context: ...input_ids"].shape[1])      @require_torch     def test_prepare_batch_not_longer_than_maxlen(self):         for tokenizer in [self.default_tok...

[View in documentation](test_tokenization_led.py_docs.md)

### `test_pretokenized_inputs`

Occurrences: 1

Context: ...lobal_attention_mask)      @unittest.skip     def test_pretokenized_inputs(self):         pass      def test_embedded_specia...

[View in documentation](test_tokenization_led.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 1

Context: ...r     rust_tokenizer_class = LEDTokenizerFast     test_rust_tokenizer = True      @classmethod     def setUpClass(cls):...

[View in documentation](test_tokenization_led.py_docs.md)

### `test_special_tokens`

Occurrences: 1

Context: ...ids.shape, (2, 5122))      @require_torch     def test_special_tokens(self):         src_text = ["A long paragraph for ...

[View in documentation](test_tokenization_led.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...import require_tokenizers, require_torch  from ...test_tokenization_common import TokenizerTesterMixin   @require_tokenizers...

[View in documentation](test_tokenization_led.py_docs.md)

### `test_tokenizer_as_target_length`

Occurrences: 1

Context: ...tention_mask", batch)      @require_torch     def test_tokenizer_as_target_length(self):         tgt_text = [             "Summary ...

[View in documentation](test_tokenization_led.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...on_led import VOCAB_FILES_NAMES from transformers.testing_utils import require_tokenizers, require_torch  from .....

[View in documentation](test_tokenization_led.py_docs.md)

### `text_target`

Occurrences: 2

Context: ..._tokenizer_fast]:             targets = tokenizer(text_target=tgt_text, max_length=32, padding="max_length", re...

[View in documentation](test_tokenization_led.py_docs.md)

### `tgt_text`

Occurrences: 4

Context: ...ef test_tokenizer_as_target_length(self):         tgt_text = [             "Summary of the text.",          ...

[View in documentation](test_tokenization_led.py_docs.md)

### `token_type_ids`

Occurrences: 2

Context: ...e)                 self.assertEqual(sum(tokens_r["token_type_ids"]), sum(tokens_p["token_type_ids"]))             ...

[View in documentation](test_tokenization_led.py_docs.md)

### `tokenization_led`

Occurrences: 1

Context: ...er, LEDTokenizerFast from transformers.models.led.tokenization_led import VOCAB_FILES_NAMES from transformers.testin...

[View in documentation](test_tokenization_led.py_docs.md)

### `tokenizer_class`

Occurrences: 2

Context: ...from_pretrained_id = "allenai/led-base-16384"     tokenizer_class = LEDTokenizer     rust_tokenizer_class = LEDToke...

[View in documentation](test_tokenization_led.py_docs.md)

### `tokenizer_p`

Occurrences: 3

Context: ...enizer(pretrained_name, **kwargs)                 tokenizer_p = self.get_tokenizer(pretrained_name, **kwargs)  ...

[View in documentation](test_tokenization_led.py_docs.md)

### `tokenizer_r`

Occurrences: 3

Context: ....__name__} ({pretrained_name})"):                 tokenizer_r = self.get_rust_tokenizer(pretrained_name, **kwar...

[View in documentation](test_tokenization_led.py_docs.md)

### `tokenizers_list`

Occurrences: 1

Context: ...   for tokenizer, pretrained_name, kwargs in self.tokenizers_list:             with self.subTest(f"{tokenizer.__cla...

[View in documentation](test_tokenization_led.py_docs.md)

### `tokens_p`

Occurrences: 6

Context: ...True, return_token_type_ids=True)                 tokens_p = tokenizer_p.encode_plus(sentence, add_special_t...

[View in documentation](test_tokenization_led.py_docs.md)

### `tokens_p_str`

Occurrences: 2

Context: ..._to_tokens(tokens_r["input_ids"])                 tokens_p_str = tokenizer_p.convert_ids_to_tokens(tokens_p["inp...

[View in documentation](test_tokenization_led.py_docs.md)

### `tokens_r`

Occurrences: 6

Context: ... = "A, <mask> AllenNLP sentence."                 tokens_r = tokenizer_r.encode_plus(sentence, add_special_t...

[View in documentation](test_tokenization_led.py_docs.md)

### `tokens_r_str`

Occurrences: 2

Context: ...ntion_mask"]),                 )                  tokens_r_str = tokenizer_r.convert_ids_to_tokens(tokens_r["inp...

[View in documentation](test_tokenization_led.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...ttest from functools import cached_property  from transformers import BatchEncoding, LEDTokenizer, LEDTokenizerF...

[View in documentation](test_tokenization_led.py_docs.md)

### `transformers.models.led.tokenization_led`

Occurrences: 1

Context: ...atchEncoding, LEDTokenizer, LEDTokenizerFast from transformers.models.led.tokenization_led import VOCAB_FILES_NAMES from transformers.testin...

[View in documentation](test_tokenization_led.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ed.tokenization_led import VOCAB_FILES_NAMES from transformers.testing_utils import require_tokenizers, require_torch  from .....

[View in documentation](test_tokenization_led.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...s under the License. import json import os import unittest from functools import cached_property  from trans...

[View in documentation](test_tokenization_led.py_docs.md)

### `unk_token`

Occurrences: 1

Context: ...w", "e r", ""]         cls.special_tokens_map = {"unk_token": "<unk>"}          cls.vocab_file = os.path.join...

[View in documentation](test_tokenization_led.py_docs.md)

### `vocab_file`

Occurrences: 3

Context: ..._tokens_map = {"unk_token": "<unk>"}          cls.vocab_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_led.py_docs.md)

### `vocab_tokens`

Occurrences: 2

Context: ...120wider",             "<unk>",         ]         vocab_tokens = dict(zip(vocab, range(len(vocab))))         mer...

[View in documentation](test_tokenization_led.py_docs.md)

