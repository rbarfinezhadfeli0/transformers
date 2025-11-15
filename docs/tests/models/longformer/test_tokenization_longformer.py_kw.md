# Keywords: test_tokenization_longformer.py

**File**: `tests/models/longformer/test_tokenization_longformer.py`
**Keywords extracted**: 89

---

## Keyword Index

### `AddedToken`

Occurrences: 2

Context: ...port os import unittest  from transformers import AddedToken, LongformerTokenizer, LongformerTokenizerFast fro...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `LongformerTokenizationTest`

Occurrences: 1

Context: ...96,Roberta->Longformer,roberta->longformer, class LongformerTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `LongformerTokenizer`

Occurrences: 2

Context: ...rt unittest  from transformers import AddedToken, LongformerTokenizer, LongformerTokenizerFast from transformers.models...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `LongformerTokenizerFast`

Occurrences: 2

Context: ...nsformers import AddedToken, LongformerTokenizer, LongformerTokenizerFast from transformers.models.longformer.tokenization_...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `RobertaTokenizationTest`

Occurrences: 1

Context: ...om tests.models.roberta.test_tokenization_roberta.RobertaTokenizationTest with FacebookAI/roberta-base->allenai/longformer-...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `Sennrich`

Occurrences: 1

Context: ...     super().setUpClass()          # Adapted from Sennrich et al. 2015 and https://github.com/rsennrich/subw...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...erTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "allenai/longformer-ba...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...rs, slow  from ...test_tokenization_common import TokenizerTesterMixin   @require_tokenizers # Copied from tests.models....

[View in documentation](test_tokenization_longformer.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 3

Context: ....models.longformer.tokenization_longformer import VOCAB_FILES_NAMES from transformers.testing_utils import require_to...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `add_prefix_space`

Occurrences: 21

Context: ..."]         tokens = tokenizer.tokenize(text)  # , add_prefix_space=True)         self.assertListEqual(tokens, bpe_to...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `add_special_tokens`

Occurrences: 21

Context: ....assertListEqual(tokenizer.encode("Hello world!", add_special_tokens=False), [0, 31414, 232, 328, 2])         self.ass...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `attention_mask`

Occurrences: 5

Context: ...m(tokens_p["token_type_ids"]))                  # attention_mask should put 1 everywhere, so sum over length shoul...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `backend_tokenizer`

Occurrences: 2

Context: ...     pre_tokenizer_state = json.loads(tokenizer_r.backend_tokenizer.pre_tokenizer.__getstate__())             post_pr...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `bos_token`

Occurrences: 1

Context: ...encoding)          tokenizer.add_special_tokens({"bos_token": "<s>"})         encoded = tokenizer.encode(sequ...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `bpe_tokens`

Occurrences: 2

Context: ..._tokens_map)         text = "lower newer"         bpe_tokens = ["l", "o", "w", "er", "\u0120", "n", "e", "w", ...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 2

Context: ...e         )          encoded_sentence = tokenizer.build_inputs_with_special_tokens(text)         encoded_pair = tokenizer.build_inpu...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `byte_encoder`

Occurrences: 1

Context: ...his sequence."         space_encoding = tokenizer.byte_encoder[b" "[0]]          # Testing encoder arguments    ...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 7

Context: ...refix_space=False)         first_char = tokenizer.convert_ids_to_tokens(encoded[0])[0]         self.assertNotEqual(first_...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 2

Context: ...2, 15, 19]         self.assertListEqual(tokenizer.convert_tokens_to_ids(input_tokens), input_bpe_tokens)      def longfor...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `encode_plus`

Occurrences: 2

Context: ...sentence."                 tokens_r = tokenizer_r.encode_plus(sentence, add_special_tokens=True, return_token_t...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `encoded_pair`

Occurrences: 2

Context: ...er.build_inputs_with_special_tokens(text)         encoded_pair = tokenizer.build_inputs_with_special_tokens(text...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `encoded_pair_from_decode`

Occurrences: 2

Context: ...ns=True, add_prefix_space=False         )         encoded_pair_from_decode = tokenizer.encode(             "sequence builder...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `encoded_sentence`

Occurrences: 2

Context: ...s=True, add_prefix_space=False         )          encoded_sentence = tokenizer.build_inputs_with_special_tokens(text...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `encoded_text_from_decode`

Occurrences: 2

Context: ...quence build", add_special_tokens=False)          encoded_text_from_decode = tokenizer.encode(             "sequence builder...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `first_char`

Occurrences: 10

Context: ...ial_tokens=False, add_prefix_space=False)         first_char = tokenizer.convert_ids_to_tokens(encoded[0])[0] ...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...cls.tmpdirname         return cls.tokenizer_class.from_pretrained(pretrained_name, **kwargs)      @classmethod     ...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "allenai/longformer-base-4096"     # Ignore cop...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `get_input_output_texts`

Occurrences: 1

Context: ...om_pretrained(pretrained_name, **kwargs)      def get_input_output_texts(self, tokenizer):         input_text = "lower new...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 10

Context: ...trained_name, **kwargs)      @classmethod     def get_rust_tokenizer(cls, pretrained_name=None, **kwargs):         kwa...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `get_tokenizer`

Occurrences: 4

Context: ...rite("\n".join(merges))      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs):         kwa...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `input_bpe_tokens`

Occurrences: 2

Context: ...t_tokens = tokens + [tokenizer.unk_token]         input_bpe_tokens = [0, 1, 2, 15, 10, 9, 3, 2, 15, 19]         self...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `input_ids`

Occurrences: 4

Context: ...str = tokenizer_r.convert_ids_to_tokens(tokens_r["input_ids"])                 tokens_p_str = tokenizer_p.con...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `input_text`

Occurrences: 2

Context: ... get_input_output_texts(self, tokenizer):         input_text = "lower newer"         output_text = "lower newe...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `input_tokens`

Occurrences: 2

Context: ...self.assertListEqual(tokens, bpe_tokens)          input_tokens = tokens + [tokenizer.unk_token]         input_bp...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `itertools`

Occurrences: 2

Context: ...ng suite for the Longformer tokenizer."""  import itertools import json import os import unittest  from trans...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `json`

Occurrences: 4

Context: ...Longformer tokenizer."""  import itertools import json import os import unittest  from transformers impo...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `longformer_dict_integration_testing`

Occurrences: 1

Context: ..._to_ids(input_tokens), input_bpe_tokens)      def longformer_dict_integration_testing(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `mask_ind`

Occurrences: 3

Context: ...         )  # mask token has a left space         mask_ind = tokenizer.convert_tokens_to_ids(mask)          ...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `mask_loc`

Occurrences: 4

Context: ...     encoded = tokenizer.encode(sequence)         mask_loc = encoded.index(mask_ind)         first_char = to...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `mask_token`

Occurrences: 1

Context: ...      tokenizer.add_special_tokens(             {"mask_token": AddedToken(mask, lstrip=True, rstrip=False)}   ...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `merges_file`

Occurrences: 4

Context: ...ame, VOCAB_FILES_NAMES["vocab_file"])         cls.merges_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `offset_mapping`

Occurrences: 16

Context: ...=False)                 self.assertEqual(encoding.offset_mapping[0], (0, len(text_of_1_token)))                 se...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `output_text`

Occurrences: 2

Context: ...izer):         input_text = "lower newer"         output_text = "lower newer"         return input_text, output...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `post_processor`

Occurrences: 1

Context: ..._state = json.loads(tokenizer_r.backend_tokenizer.post_processor.__getstate__())              self.assertEqual(pre...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `post_processor_state`

Occurrences: 3

Context: ...kenizer.pre_tokenizer.__getstate__())             post_processor_state = json.loads(tokenizer_r.backend_tokenizer.post_p...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `pre_tokenizer`

Occurrences: 1

Context: ..._state = json.loads(tokenizer_r.backend_tokenizer.pre_tokenizer.__getstate__())             post_processor_state ...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `pre_tokenizer_state`

Occurrences: 2

Context: ...m_offsets=trim_offsets             )              pre_tokenizer_state = json.loads(tokenizer_r.backend_tokenizer.pre_to...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `pretrained_name`

Occurrences: 23

Context: ...es))      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs):         kwargs.update(cls.specia...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...ILES_NAMES from transformers.testing_utils import require_tokenizers, slow  from ...test_tokenization_common import To...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `return_offsets_mapping`

Occurrences: 8

Context: ...   )                 encoding = tokenizer_r(text, return_offsets_mapping=True, add_special_tokens=False)                 s...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `return_token_type_ids`

Occurrences: 2

Context: ..._r.encode_plus(sentence, add_special_tokens=True, return_token_type_ids=True)                 tokens_p = tokenizer_p.enco...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 3

Context: ...ormerTokenizer     test_slow_tokenizer = True     rust_tokenizer_class = LongformerTokenizerFast     test_rust_tokenizer...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `sequence_nospace`

Occurrences: 2

Context: ...      sequence = "Encode <mask> sequence"         sequence_nospace = "Encode <mask>sequence"          encoded = toke...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ...t_rust_tokenizer = True      @classmethod     def setUpClass(cls):         super().setUpClass()          # Ada...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `space_encoding`

Occurrences: 6

Context: ...       sequence = "Encode this sequence."         space_encoding = tokenizer.byte_encoder[b" "[0]]          # Test...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `special_tokens_map`

Occurrences: 4

Context: ..."\u0120l o", "\u0120lo w", "e r", ""]         cls.special_tokens_map = {"unk_token": "<unk>"}          cls.vocab_file ...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `test_change_add_prefix_space_and_trim_offsets_args`

Occurrences: 1

Context: ...entence", ".", "</s>"]                 )      def test_change_add_prefix_space_and_trim_offsets_args(self):         for trim_offsets, add_prefix_space...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `test_embedded_special_tokens`

Occurrences: 1

Context: ..._pretokenized_inputs(self):         pass      def test_embedded_special_tokens(self):         for tokenizer, pretrained_name, kw...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ..."         return input_text, output_text      def test_full_tokenizer(self):         tokenizer = self.tokenizer_class(s...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `test_offsets_mapping_with_different_add_prefix_space_and_trim_space_arguments`

Occurrences: 1

Context: ...sor_state["trim_offsets"], trim_offsets)      def test_offsets_mapping_with_different_add_prefix_space_and_trim_space_arguments(self):         # Test which aims to verify that t...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `test_pretokenized_inputs`

Occurrences: 1

Context: ...char, space_encoding)      @unittest.skip     def test_pretokenized_inputs(self):         pass      def test_embedded_specia...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 1

Context: ...ust_tokenizer_class = LongformerTokenizerFast     test_rust_tokenizer = True      @classmethod     def setUpClass(cls):...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `test_sequence_builders`

Occurrences: 1

Context: ...69, 46078, 1588, 2],         )      @slow     def test_sequence_builders(self):         tokenizer = self.tokenizer_class.f...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `test_slow_tokenizer`

Occurrences: 1

Context: ...opy     tokenizer_class = LongformerTokenizer     test_slow_tokenizer = True     rust_tokenizer_class = LongformerToken...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `test_space_encoding`

Occurrences: 1

Context: ...encoded_pair == encoded_pair_from_decode      def test_space_encoding(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...ng_utils import require_tokenizers, slow  from ...test_tokenization_common import TokenizerTesterMixin   @require_tokenizers...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `test_tokenization_roberta`

Occurrences: 1

Context: ...ire_tokenizers # Copied from tests.models.roberta.test_tokenization_roberta.RobertaTokenizationTest with FacebookAI/roberta-b...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...former import VOCAB_FILES_NAMES from transformers.testing_utils import require_tokenizers, slow  from ...test_tok...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `tests.models.roberta.test_tokenization_roberta.RobertaTokenizationTest`

Occurrences: 1

Context: ...erTesterMixin   @require_tokenizers # Copied from tests.models.roberta.test_tokenization_roberta.RobertaTokenizationTest with FacebookAI/roberta-base->allenai/longformer-...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `token_type_ids`

Occurrences: 3

Context: ...e, return_token_type_ids=True)                  # token_type_ids should put 0 everywhere                 self.asse...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `tokenization_longformer`

Occurrences: 1

Context: ...TokenizerFast from transformers.models.longformer.tokenization_longformer import VOCAB_FILES_NAMES from transformers.testin...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `tokenizer_class`

Occurrences: 4

Context: ...lenai/longformer-base-4096"     # Ignore copy     tokenizer_class = LongformerTokenizer     test_slow_tokenizer = T...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `tokenizer_p`

Occurrences: 3

Context: ...enizer(pretrained_name, **kwargs)                 tokenizer_p = self.get_tokenizer(pretrained_name, **kwargs)  ...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `tokenizer_r`

Occurrences: 22

Context: ....__name__} ({pretrained_name})"):                 tokenizer_r = self.get_rust_tokenizer(pretrained_name, **kwar...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `tokenizers_list`

Occurrences: 2

Context: ...   for tokenizer, pretrained_name, kwargs in self.tokenizers_list:             with self.subTest(f"{tokenizer.__cla...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `tokens_p`

Occurrences: 6

Context: ...True, return_token_type_ids=True)                 tokens_p = tokenizer_p.encode_plus(sentence, add_special_t...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `tokens_p_str`

Occurrences: 2

Context: ..._to_tokens(tokens_r["input_ids"])                 tokens_p_str = tokenizer_p.convert_ids_to_tokens(tokens_p["inp...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `tokens_r`

Occurrences: 6

Context: ... = "A, <mask> AllenNLP sentence."                 tokens_r = tokenizer_r.encode_plus(sentence, add_special_t...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `tokens_r_str`

Occurrences: 2

Context: ...ntion_mask"]),                 )                  tokens_r_str = tokenizer_r.convert_ids_to_tokens(tokens_r["inp...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...tools import json import os import unittest  from transformers import AddedToken, LongformerTokenizer, Longforme...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `transformers.models.longformer.tokenization_longformer`

Occurrences: 1

Context: ...LongformerTokenizer, LongformerTokenizerFast from transformers.models.longformer.tokenization_longformer import VOCAB_FILES_NAMES from transformers.testin...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...nization_longformer import VOCAB_FILES_NAMES from transformers.testing_utils import require_tokenizers, slow  from ...test_tok...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `trim_offsets`

Occurrences: 14

Context: ...ix_space_and_trim_offsets_args(self):         for trim_offsets, add_prefix_space in itertools.product([True, Fal...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...""  import itertools import json import os import unittest  from transformers import AddedToken, LongformerT...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `unk_token`

Occurrences: 2

Context: ...w", "e r", ""]         cls.special_tokens_map = {"unk_token": "<unk>"}          cls.vocab_file = os.path.join...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `use_fast`

Occurrences: 9

Context: ..._rust_tokenizer(                 self.tmpdirname, use_fast=True, add_prefix_space=add_prefix_space, trim_off...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `vocab_file`

Occurrences: 4

Context: ..._tokens_map = {"unk_token": "<unk>"}          cls.vocab_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_longformer.py_docs.md)

### `vocab_tokens`

Occurrences: 2

Context: ...120wider",             "<unk>",         ]         vocab_tokens = dict(zip(vocab, range(len(vocab))))         mer...

[View in documentation](test_tokenization_longformer.py_docs.md)

