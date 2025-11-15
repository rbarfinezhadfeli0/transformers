# Keywords: test_tokenization_utils.py

**File**: `tests/tokenization/test_tokenization_utils.py`
**Keywords extracted**: 128

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 3

Context: ...mport numpy as np  from transformers import (     AutoTokenizer,     BatchEncoding,     BertTokenizer,     BertTo...

[View in documentation](test_tokenization_utils.py_docs.md)

### `BatchEncoding`

Occurrences: 5

Context: ...from transformers import (     AutoTokenizer,     BatchEncoding,     BertTokenizer,     BertTokenizerFast,     Ll...

[View in documentation](test_tokenization_utils.py_docs.md)

### `BertTokenizer`

Occurrences: 7

Context: ...mport (     AutoTokenizer,     BatchEncoding,     BertTokenizer,     BertTokenizerFast,     LlamaTokenizerFast,  ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `BertTokenizerFast`

Occurrences: 6

Context: ...enizer,     BatchEncoding,     BertTokenizer,     BertTokenizerFast,     LlamaTokenizerFast,     PreTrainedTokenizer,...

[View in documentation](test_tokenization_utils.py_docs.md)

### `CaptureStderr`

Occurrences: 3

Context: ...izer from transformers.testing_utils import (     CaptureStderr,     require_sentencepiece,     require_tokenizer...

[View in documentation](test_tokenization_utils.py_docs.md)

### `GPT2Tokenizer`

Occurrences: 2

Context: ...transformers.models.gpt2.tokenization_gpt2 import GPT2Tokenizer from transformers.testing_utils import (     Capt...

[View in documentation](test_tokenization_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2018 HuggingFace Inc.. # # Licensed under the Apache License, Vers...

[View in documentation](test_tokenization_utils.py_docs.md)

### `LlamaTokenizerFast`

Occurrences: 5

Context: ...ng,     BertTokenizer,     BertTokenizerFast,     LlamaTokenizerFast,     PreTrainedTokenizer,     PreTrainedTokenizer...

[View in documentation](test_tokenization_utils.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...   BertTokenizerFast,     LlamaTokenizerFast,     PreTrainedTokenizer,     PreTrainedTokenizerFast,     TensorType,    ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 6

Context: ... LlamaTokenizerFast,     PreTrainedTokenizer,     PreTrainedTokenizerFast,     TensorType,     TokenSpan,     is_tokenizers...

[View in documentation](test_tokenization_utils.py_docs.md)

### `TemporaryDirectory`

Occurrences: 3

Context: ...BUTES, special_tokens_list)         with tempfile.TemporaryDirectory() as tmpdirname:             llama_tokenizer.save...

[View in documentation](test_tokenization_utils.py_docs.md)

### `TensorType`

Occurrences: 5

Context: ...rainedTokenizer,     PreTrainedTokenizerFast,     TensorType,     TokenSpan,     is_tokenizers_available, ) fr...

[View in documentation](test_tokenization_utils.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ort WordPiece   class TokenizerUtilsTest(unittest.TestCase):     def check_tokenizer_from_pretrained(self, t...

[View in documentation](test_tokenization_utils.py_docs.md)

### `TokenSpan`

Occurrences: 3

Context: ...     PreTrainedTokenizerFast,     TensorType,     TokenSpan,     is_tokenizers_available, ) from transformers...

[View in documentation](test_tokenization_utils.py_docs.md)

### `Tokenizer`

Occurrences: 6

Context: ...     import tokenizers     from tokenizers import Tokenizer     from tokenizers.models import WordPiece   cla...

[View in documentation](test_tokenization_utils.py_docs.md)

### `TokenizerUtilsTest`

Occurrences: 1

Context: ...  from tokenizers.models import WordPiece   class TokenizerUtilsTest(unittest.TestCase):     def check_tokenizer_from_...

[View in documentation](test_tokenization_utils.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... you?"},         ]         with self.assertRaises(ValueError):             tokenizer.encode_message_with_chat_...

[View in documentation](test_tokenization_utils.py_docs.md)

### `WordPiece`

Occurrences: 3

Context: ...mport Tokenizer     from tokenizers.models import WordPiece   class TokenizerUtilsTest(unittest.TestCase):   ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...ncode_message_with_chat_template(conversation[0], add_generation_prompt=True) ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `add_tokens`

Occurrences: 2

Context: ...-bert/bert-base-cased")                 tokenizer.add_tokens(["ஐ"], special_tokens=True)                  # te...

[View in documentation](test_tokenization_utils.py_docs.md)

### `added_tokens_decoder`

Occurrences: 2

Context: ...                added_tokens_size = len(tokenizer.added_tokens_decoder)                 self.assertEqual(len(tokenizer),...

[View in documentation](test_tokenization_utils.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...1)                 self.assertEqual(len(tokenizer.added_tokens_encoder), added_tokens_size + 1)      @require_sentencepi...

[View in documentation](test_tokenization_utils.py_docs.md)

### `added_tokens_size`

Occurrences: 3

Context: ...m_pretrained("bert-base-uncased")                 added_tokens_size = len(tokenizer.added_tokens_decoder)            ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `additional_special_tokens`

Occurrences: 1

Context: ...ls_token",             "mask_token",             "additional_special_tokens",         ]         llama_tokenizer = LlamaTokeni...

[View in documentation](test_tokenization_utils.py_docs.md)

### `all_special_tokens`

Occurrences: 1

Context: ...enizer)              for special_tok in tokenizer.all_special_tokens:                 self.assertIsInstance(special_to...

[View in documentation](test_tokenization_utils.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ...nce         whole_conversation_tokens = tokenizer.apply_chat_template(conversation, tokenize=True, return_dict=False)  ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `bert_tokenizer`

Occurrences: 4

Context: ...test_instantiation_from_tokenizers(self):         bert_tokenizer = Tokenizer(WordPiece(unk_token="[UNK]"))        ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `boi_token`

Occurrences: 3

Context: ...a_tokenizer.extra_special_tokens = {             "boi_token": "<image_start>",             "eoi_token": "<ima...

[View in documentation](test_tokenization_utils.py_docs.md)

### `bos_token`

Occurrences: 1

Context: ...lf):         special_tokens_list = [             "bos_token",             "eos_token",             "unk_token...

[View in documentation](test_tokenization_utils.py_docs.md)

### `check_tokenizer_from_pretrained`

Occurrences: 2

Context: ...ss TokenizerUtilsTest(unittest.TestCase):     def check_tokenizer_from_pretrained(self, tokenizer_class):         s3_models = list(...

[View in documentation](test_tokenization_utils.py_docs.md)

### `cls_token`

Occurrences: 1

Context: ...sep_token",             "pad_token",             "cls_token",             "mask_token",             "addition...

[View in documentation](test_tokenization_utils.py_docs.md)

### `conversation_history`

Occurrences: 1

Context: ...enizer.encode_message_with_chat_template(message, conversation_history=conversation[:i])          self.assertEqual(whole...

[View in documentation](test_tokenization_utils.py_docs.md)

### `convert_slow_tokenizer`

Occurrences: 1

Context: ...protobuf  # noqa: F401          from transformers.convert_slow_tokenizer import import_protobuf  # noqa: F401          # N...

[View in documentation](test_tokenization_utils.py_docs.md)

### `convert_to_tensors`

Occurrences: 6

Context: ..., "labels": [0, 1]})         tensor_batch = batch.convert_to_tensors(tensor_type="np")         self.assertEqual(tensor...

[View in documentation](test_tokenization_utils.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 3

Context: ..., str)                 special_tok_id = tokenizer.convert_tokens_to_ids(special_tok)                 self.assertIsInstanc...

[View in documentation](test_tokenization_utils.py_docs.md)

### `decoded_flat`

Occurrences: 6

Context: ...                  token_id = 2300                 decoded_flat = tokenizer.decode(token_id)                 deco...

[View in documentation](test_tokenization_utils.py_docs.md)

### `decoded_list`

Occurrences: 6

Context: ...flat = tokenizer.decode(token_id)                 decoded_list = tokenizer.decode([token_id])                  s...

[View in documentation](test_tokenization_utils.py_docs.md)

### `decoded_sent`

Occurrences: 12

Context: ... tokenizer(sentence)["input_ids"]                 decoded_sent = tokenizer.decode(ids, skip_special_tokens=True)...

[View in documentation](test_tokenization_utils.py_docs.md)

### `encode_message_with_chat_template`

Occurrences: 2

Context: ...te(conversation):             tokens += tokenizer.encode_message_with_chat_template(message, conversation_history=conversation[:i])  ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `eoi_token`

Occurrences: 3

Context: ...       "boi_token": "<image_start>",             "eoi_token": "<image_end>",             "image_token": "<ima...

[View in documentation](test_tokenization_utils.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...ns_list = [             "bos_token",             "eos_token",             "unk_token",             "sep_token...

[View in documentation](test_tokenization_utils.py_docs.md)

### `extra_special_tokens`

Occurrences: 4

Context: ...ed("huggyllama/llama-7b")         llama_tokenizer.extra_special_tokens = {             "boi_token": "<image_start>",    ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `from_pretrained`

Occurrences: 15

Context: ...dels[:1]:             tokenizer = tokenizer_class.from_pretrained(model_name)             self.assertIsNotNone(toke...

[View in documentation](test_tokenization_utils.py_docs.md)

### `image_end`

Occurrences: 2

Context: ...ken": "<image_start>",             "eoi_token": "<image_end>",             "image_token": "<image>",         ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `image_start`

Occurrences: 2

Context: ...tra_special_tokens = {             "boi_token": "<image_start>",             "eoi_token": "<image_end>",       ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `image_token`

Occurrences: 7

Context: ...         "eoi_token": "<image_end>",             "image_token": "<image>",         }         self.assertListEqu...

[View in documentation](test_tokenization_utils.py_docs.md)

### `image_token_id`

Occurrences: 3

Context: ...dal_special_tokens_list)              # We set an image_token_id before, so we can get an "image_token" as str tha...

[View in documentation](test_tokenization_utils.py_docs.md)

### `import_protobuf`

Occurrences: 2

Context: ...  from transformers.convert_slow_tokenizer import import_protobuf  # noqa: F401          # Now this will try to imp...

[View in documentation](test_tokenization_utils.py_docs.md)

### `input_ids`

Occurrences: 16

Context: ...ding_accepts_tensors(self):         features = [{"input_ids": np.array([0, 1, 2])}, {"input_ids": np.array([0...

[View in documentation](test_tokenization_utils.py_docs.md)

### `is_fast`

Occurrences: 2

Context: ...ssertFalse(tokenizer_p("Small example to_encode").is_fast)          with self.subTest("Rust Tokenizer"):   ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...  encoded = tokenizer_r(["Test", "\xad", "test"], is_split_into_words=True)          self.assertEqual(encoded.word_to_t...

[View in documentation](test_tokenization_utils.py_docs.md)

### `is_tokenizers_available`

Occurrences: 2

Context: ...TokenizerFast,     TensorType,     TokenSpan,     is_tokenizers_available, ) from transformers.models.gpt2.tokenization_gpt...

[View in documentation](test_tokenization_utils.py_docs.md)

### `last_item_id`

Occurrences: 3

Context: ...sertEqual(decoded_list, "[PAD]")                  last_item_id = tokenizer.vocab_size - 1                 decode...

[View in documentation](test_tokenization_utils.py_docs.md)

### `llama_tokenizer`

Occurrences: 4

Context: ...   "additional_special_tokens",         ]         llama_tokenizer = LlamaTokenizerFast.from_pretrained("huggyllama/...

[View in documentation](test_tokenization_utils.py_docs.md)

### `loaded_tokenizer`

Occurrences: 7

Context: ...heck we have extra special tokens set             loaded_tokenizer = LlamaTokenizerFast.from_pretrained(tmpdirname) ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `loaded_tokenizer_with_extra_tokens`

Occurrences: 2

Context: ...tokenizer.save_pretrained(tmpdirname)             loaded_tokenizer_with_extra_tokens = LlamaTokenizerFast.from_pretrained(tmpdirname) ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `mask_token`

Occurrences: 1

Context: ...pad_token",             "cls_token",             "mask_token",             "additional_special_tokens",       ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `max_model_input_sizes`

Occurrences: 1

Context: ..._class):         s3_models = list(tokenizer_class.max_model_input_sizes.keys())         for model_name in s3_models[:1]: ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...r_class.max_model_input_sizes.keys())         for model_name in s3_models[:1]:             tokenizer = tokeniz...

[View in documentation](test_tokenization_utils.py_docs.md)

### `multimodal_special_tokens_list`

Occurrences: 2

Context: ...nizerFast.from_pretrained(tmpdirname)             multimodal_special_tokens_list = special_tokens_list + ["boi_token", "eoi_token"...

[View in documentation](test_tokenization_utils.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...import os import tempfile import unittest  import numpy as np  from transformers import (     AutoTokeniz...

[View in documentation](test_tokenization_utils.py_docs.md)

### `pad_id`

Occurrences: 3

Context: ... single special token alone, skip                 pad_id = 0                 decoded_sent = tokenizer.deco...

[View in documentation](test_tokenization_utils.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...unk_token",             "sep_token",             "pad_token",             "cls_token",             "mask_toke...

[View in documentation](test_tokenization_utils.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...batch["input_ids"].tolist(), [[0, 1, 2, tokenizer.pad_token_id], [0, 1, 2, 3]])         batch = tokenizer.pad(fe...

[View in documentation](test_tokenization_utils.py_docs.md)

### `post_processor`

Occurrences: 1

Context: ..., length=1000, vocab_size=50)          _tokenizer.post_processor = None         tokenizer = PreTrainedTokenizerFas...

[View in documentation](test_tokenization_utils.py_docs.md)

### `pre_tokenizer`

Occurrences: 1

Context: ...ab": 3}, merges=[("a", "b")]))         _tokenizer.pre_tokenizer = None          tokenizer = PreTrainedTokenizerFa...

[View in documentation](test_tokenization_utils.py_docs.md)

### `prepend_batch_axis`

Occurrences: 2

Context: ...atch = batch.convert_to_tensors(tensor_type="np", prepend_batch_axis=True)         self.assertEqual(tensor_batch["inpu...

[View in documentation](test_tokenization_utils.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ...ers.testing_utils import (     CaptureStderr,     require_sentencepiece,     require_tokenizers,     require_torch,     s...

[View in documentation](test_tokenization_utils.py_docs.md)

### `require_tokenizers`

Occurrences: 7

Context: ...    CaptureStderr,     require_sentencepiece,     require_tokenizers,     require_torch,     slow, )   if is_tokenizer...

[View in documentation](test_tokenization_utils.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...equire_sentencepiece,     require_tokenizers,     require_torch,     slow, )   if is_tokenizers_available():     ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ....apply_chat_template(conversation, tokenize=True, return_dict=False)          # Now, test the message-by-messag...

[View in documentation](test_tokenization_utils.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...    batch = tokenizer.pad(features, padding=True, return_tensors="np")         self.assertTrue(isinstance(batch["i...

[View in documentation](test_tokenization_utils.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...tory() as tmpdirname:             llama_tokenizer.save_pretrained(tmpdirname)              # load back and check we...

[View in documentation](test_tokenization_utils.py_docs.md)

### `sentencepiece`

Occurrences: 1

Context: ...st_sentencepiece_cohabitation(self):         from sentencepiece import sentencepiece_model_pb2 as _original_proto...

[View in documentation](test_tokenization_utils.py_docs.md)

### `sentencepiece_model_pb2`

Occurrences: 1

Context: ...bitation(self):         from sentencepiece import sentencepiece_model_pb2 as _original_protobuf  # noqa: F401          from...

[View in documentation](test_tokenization_utils.py_docs.md)

### `sep_token`

Occurrences: 1

Context: ...eos_token",             "unk_token",             "sep_token",             "pad_token",             "cls_token...

[View in documentation](test_tokenization_utils.py_docs.md)

### `skip_file`

Occurrences: 1

Context: ...# limitations under the License. """ ruff: isort: skip_file """  import os import tempfile import unittest  i...

[View in documentation](test_tokenization_utils.py_docs.md)

### `skip_special_tokens`

Occurrences: 6

Context: ...             decoded_sent = tokenizer.decode(ids, skip_special_tokens=True)                 self.assertEqual(decoded_se...

[View in documentation](test_tokenization_utils.py_docs.md)

### `special_tok`

Occurrences: 3

Context: ...(tokenizer, PreTrainedTokenizer)              for special_tok in tokenizer.all_special_tokens:                 ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `special_tok_id`

Occurrences: 2

Context: ...ssertIsInstance(special_tok, str)                 special_tok_id = tokenizer.convert_tokens_to_ids(special_tok)   ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `special_tokens`

Occurrences: 1

Context: ...sed")                 tokenizer.add_tokens(["ஐ"], special_tokens=True)                  # test special token with ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `special_tokens_list`

Occurrences: 3

Context: ...st_extra_special_tokens_multimodal(self):         special_tokens_list = [             "bos_token",             "eos_tok...

[View in documentation](test_tokenization_utils.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ... """ ruff: isort: skip_file """  import os import tempfile import unittest  import numpy as np  from transfo...

[View in documentation](test_tokenization_utils.py_docs.md)

### `tensor_batch`

Occurrences: 14

Context: ...[1, 2, 3], [4, 5, 6]], "labels": [0, 1]})         tensor_batch = batch.convert_to_tensors(tensor_type="np")     ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `tensor_type`

Occurrences: 6

Context: ...)         tensor_batch = batch.convert_to_tensors(tensor_type="np")         self.assertEqual(tensor_batch["inpu...

[View in documentation](test_tokenization_utils.py_docs.md)

### `test_batch_encoding_is_fast`

Occurrences: 1

Context: ...ensorType.NUMPY)      @require_tokenizers     def test_batch_encoding_is_fast(self):         tokenizer_p = BertTokenizer.from_p...

[View in documentation](test_tokenization_utils.py_docs.md)

### `test_batch_encoding_with_labels`

Occurrences: 1

Context: ...to_tokens(2), TokenSpan(start=2, end=3))      def test_batch_encoding_with_labels(self):         batch = BatchEncoding({"inputs": [...

[View in documentation](test_tokenization_utils.py_docs.md)

### `test_batch_encoding_with_labels_pt`

Occurrences: 1

Context: ...labels"].shape, (1,))      @require_torch     def test_batch_encoding_with_labels_pt(self):         batch = BatchEncoding({"inputs": [...

[View in documentation](test_tokenization_utils.py_docs.md)

### `test_batch_encoding_word_to_tokens`

Occurrences: 1

Context: ...ncode").is_fast)      @require_tokenizers     def test_batch_encoding_word_to_tokens(self):         tokenizer_r = BertTokenizerFast.fr...

[View in documentation](test_tokenization_utils.py_docs.md)

### `test_decoding_single_token`

Occurrences: 1

Context: ..., [0, 1, 2, 3]])      @require_tokenizers     def test_decoding_single_token(self):         for tokenizer_class in [BertTokeni...

[View in documentation](test_tokenization_utils.py_docs.md)

### `test_decoding_skip_special_tokens`

Occurrences: 1

Context: ..._ids("<image>"))      @require_tokenizers     def test_decoding_skip_special_tokens(self):         for tokenizer_class in [BertTokeni...

[View in documentation](test_tokenization_utils.py_docs.md)

### `test_encode_message`

Occurrences: 1

Context: ...xt_iterator, length=1000, vocab_size=50)      def test_encode_message(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_tokenization_utils.py_docs.md)

### `test_encode_message_raises_on_add_generation_prompt`

Occurrences: 1

Context: ...Equal(whole_conversation_tokens, tokens)      def test_encode_message_raises_on_add_generation_prompt(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_tokenization_utils.py_docs.md)

### `test_extra_special_tokens_multimodal`

Occurrences: 1

Context: ...   self.assertEqual(decoded_list, "##：")      def test_extra_special_tokens_multimodal(self):         special_tokens_list = [           ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `test_instantiation_from_tokenizers`

Occurrences: 1

Context: ..., [0, 1, 2, 3]])      @require_tokenizers     def test_instantiation_from_tokenizers(self):         bert_tokenizer = Tokenizer(WordPie...

[View in documentation](test_tokenization_utils.py_docs.md)

### `test_instantiation_from_tokenizers_json_file`

Occurrences: 1

Context: ...=bert_tokenizer)      @require_tokenizers     def test_instantiation_from_tokenizers_json_file(self):         bert_tokenizer = Tokenizer(WordPie...

[View in documentation](test_tokenization_utils.py_docs.md)

### `test_len_tokenizer`

Occurrences: 1

Context: ...path.join(tmpdirname, "tokenizer.json"))      def test_len_tokenizer(self):         for tokenizer_class in [BertTokeni...

[View in documentation](test_tokenization_utils.py_docs.md)

### `test_padding_accepts_tensors`

Occurrences: 1

Context: ...qual(tensor_batch["labels"].shape, (1,))      def test_padding_accepts_tensors(self):         features = [{"input_ids": np.array...

[View in documentation](test_tokenization_utils.py_docs.md)

### `test_padding_accepts_tensors_pt`

Occurrences: 1

Context: ...ecoded_sent, "[PAD]")      @require_torch     def test_padding_accepts_tensors_pt(self):         import torch          features = [...

[View in documentation](test_tokenization_utils.py_docs.md)

### `test_pretrained_tokenizers`

Occurrences: 1

Context: ...sInstance(special_tok_id, int)      @slow     def test_pretrained_tokenizers(self):         self.check_tokenizer_from_pretrain...

[View in documentation](test_tokenization_utils.py_docs.md)

### `test_sentencepiece_cohabitation`

Occurrences: 1

Context: ...ens_size + 1)      @require_sentencepiece     def test_sentencepiece_cohabitation(self):         from sentencepiece import sentence...

[View in documentation](test_tokenization_utils.py_docs.md)

### `test_tensor_type_from_str`

Occurrences: 1

Context: ...tokenizer_from_pretrained(GPT2Tokenizer)      def test_tensor_type_from_str(self):         self.assertEqual(TensorType("pt"),...

[View in documentation](test_tokenization_utils.py_docs.md)

### `test_token`

Occurrences: 1

Context: ...ab_size)                  tokenizer.add_tokens(["<test_token>"])                 self.assertEqual(len(tokenize...

[View in documentation](test_tokenization_utils.py_docs.md)

### `test_training_new_tokenizer_edge_cases`

Occurrences: 1

Context: ...eady imported.         import_protobuf()      def test_training_new_tokenizer_edge_cases(self):         _tokenizer = Tokenizer(tokenizers....

[View in documentation](test_tokenization_utils.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ation_gpt2 import GPT2Tokenizer from transformers.testing_utils import (     CaptureStderr,     require_sentencep...

[View in documentation](test_tokenization_utils.py_docs.md)

### `text_iterator`

Occurrences: 3

Context: ...(1000))         tokenizer.train_new_from_iterator(text_iterator=toy_text_iterator, length=1000, vocab_size=50)   ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `to_encode`

Occurrences: 2

Context: ...      self.assertFalse(tokenizer_p("Small example to_encode").is_fast)          with self.subTest("Rust Token...

[View in documentation](test_tokenization_utils.py_docs.md)

### `token_id`

Occurrences: 6

Context: ...d("google-bert/bert-base-cased")                  token_id = 2300                 decoded_flat = tokenizer.d...

[View in documentation](test_tokenization_utils.py_docs.md)

### `tokenizer_class`

Occurrences: 13

Context: ...e):     def check_tokenizer_from_pretrained(self, tokenizer_class):         s3_models = list(tokenizer_class.max_mo...

[View in documentation](test_tokenization_utils.py_docs.md)

### `tokenizer_file`

Occurrences: 1

Context: ...nizer.json"))             PreTrainedTokenizerFast(tokenizer_file=os.path.join(tmpdirname, "tokenizer.json"))      ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `tokenizer_object`

Occurrences: 4

Context: ...k_token="[UNK]"))         PreTrainedTokenizerFast(tokenizer_object=bert_tokenizer)      @require_tokenizers     def ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `tokenizer_p`

Occurrences: 2

Context: ...   def test_batch_encoding_is_fast(self):         tokenizer_p = BertTokenizer.from_pretrained("google-bert/bert...

[View in documentation](test_tokenization_utils.py_docs.md)

### `tokenizer_r`

Occurrences: 4

Context: ...pretrained("google-bert/bert-base-cased")         tokenizer_r = BertTokenizerFast.from_pretrained("google-bert/...

[View in documentation](test_tokenization_utils.py_docs.md)

### `tokenizers`

Occurrences: 4

Context: ...low, )   if is_tokenizers_available():     import tokenizers     from tokenizers import Tokenizer     from tok...

[View in documentation](test_tokenization_utils.py_docs.md)

### `tokenizers.models`

Occurrences: 2

Context: ...ers     from tokenizers import Tokenizer     from tokenizers.models import WordPiece   class TokenizerUtilsTest(unitt...

[View in documentation](test_tokenization_utils.py_docs.md)

### `torch`

Occurrences: 5

Context: ..._padding_accepts_tensors_pt(self):         import torch          features = [{"input_ids": torch.tensor([...

[View in documentation](test_tokenization_utils.py_docs.md)

### `toy_text_iterator`

Occurrences: 6

Context: ...okenizerFast(tokenizer_object=_tokenizer)         toy_text_iterator = ("a" for _ in range(1000))         tokenizer.tr...

[View in documentation](test_tokenization_utils.py_docs.md)

### `train_new_from_iterator`

Occurrences: 3

Context: ...or = ("a" for _ in range(1000))         tokenizer.train_new_from_iterator(text_iterator=toy_text_iterator, length=1000, voc...

[View in documentation](test_tokenization_utils.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...empfile import unittest  import numpy as np  from transformers import (     AutoTokenizer,     BatchEncoding,   ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `transformers.convert_slow_tokenizer`

Occurrences: 1

Context: ...as _original_protobuf  # noqa: F401          from transformers.convert_slow_tokenizer import import_protobuf  # noqa: F401          # N...

[View in documentation](test_tokenization_utils.py_docs.md)

### `transformers.models.gpt2.tokenization_gpt2`

Occurrences: 1

Context: ...   TokenSpan,     is_tokenizers_available, ) from transformers.models.gpt2.tokenization_gpt2 import GPT2Tokenizer from transformers.testing_ut...

[View in documentation](test_tokenization_utils.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ....gpt2.tokenization_gpt2 import GPT2Tokenizer from transformers.testing_utils import (     CaptureStderr,     require_sentencep...

[View in documentation](test_tokenization_utils.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...: skip_file """  import os import tempfile import unittest  import numpy as np  from transformers import (  ...

[View in documentation](test_tokenization_utils.py_docs.md)

### `unk_token`

Occurrences: 3

Context: ...bos_token",             "eos_token",             "unk_token",             "sep_token",             "pad_token...

[View in documentation](test_tokenization_utils.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...[PAD]")                  last_item_id = tokenizer.vocab_size - 1                 decoded_flat = tokenizer.deco...

[View in documentation](test_tokenization_utils.py_docs.md)

### `whole_conversation_tokens`

Occurrences: 2

Context: ... we encode the whole conversation at once         whole_conversation_tokens = tokenizer.apply_chat_template(conversation, tok...

[View in documentation](test_tokenization_utils.py_docs.md)

### `word_to_tokens`

Occurrences: 3

Context: ...nto_words=True)          self.assertEqual(encoded.word_to_tokens(0), TokenSpan(start=1, end=2))         self.asser...

[View in documentation](test_tokenization_utils.py_docs.md)

