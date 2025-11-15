# Keywords: test_configuration_utils.py

**File**: `tests/utils/test_configuration_utils.py`
**Keywords extracted**: 149

---

## Keyword Index

### `AutoConfig`

Occurrences: 12

Context: ...port Path  import httpx  from transformers import AutoConfig, BertConfig, Florence2Config, GPT2Config from tra...

[View in documentation](test_configuration_utils.py_docs.md)

### `BertConfig`

Occurrences: 17

Context: ...mport httpx  from transformers import AutoConfig, BertConfig, Florence2Config, GPT2Config from transformers.co...

[View in documentation](test_configuration_utils.py_docs.md)

### `BertModel`

Occurrences: 1

Context: ...ove_invalid_values": True,     "architectures": ["BertModel"],     "finetuning_task": "translation",     "id2...

[View in documentation](test_configuration_utils.py_docs.md)

### `BertTokenizerFast`

Occurrences: 1

Context: ...abel2id": {"label": "0"},     "tokenizer_class": "BertTokenizerFast",     "prefix": "prefix",     "bos_token_id": 6, ...

[View in documentation](test_configuration_utils.py_docs.md)

### `ConfigPushToHubTester`

Occurrences: 1

Context: ...m_type": "regression", }   @is_staging_test class ConfigPushToHubTester(unittest.TestCase):     @classmethod     def setU...

[View in documentation](test_configuration_utils.py_docs.md)

### `ConfigTestUtils`

Occurrences: 1

Context: ...elf.assertEqual(new_config.attribute, 42)   class ConfigTestUtils(unittest.TestCase):     def test_config_from_stri...

[View in documentation](test_configuration_utils.py_docs.md)

### `CustomConfig`

Occurrences: 5

Context: ..."))  from test_module.custom_configuration import CustomConfig  # noqa E402   config_common_kwargs = {     "retu...

[View in documentation](test_configuration_utils.py_docs.md)

### `FakeConfig`

Occurrences: 1

Context: ...instance check because the new_config is from the FakeConfig class of a dynamic module             self.assert...

[View in documentation](test_configuration_utils.py_docs.md)

### `FutureWarning`

Occurrences: 1

Context: ...2."""         # Loading config should not raise a FutureWarning. It was the case before.         with warnings.ca...

[View in documentation](test_configuration_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2019 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_configuration_utils.py_docs.md)

### `LlavaForConditionalGeneration`

Occurrences: 1

Context: ....from_pretrained("hf-internal-testing/tiny-random-LlavaForConditionalGeneration")         self.assertEqual(config.get_text_config...

[View in documentation](test_configuration_utils.py_docs.md)

### `Path`

Occurrences: 2

Context: ....mock as mock import warnings from pathlib import Path  import httpx  from transformers import AutoConfi...

[View in documentation](test_configuration_utils.py_docs.md)

### `PreTrainedConfig`

Occurrences: 9

Context: ...nfig from transformers.configuration_utils import PreTrainedConfig from transformers.testing_utils import TOKEN, Tem...

[View in documentation](test_configuration_utils.py_docs.md)

### `TOKEN`

Occurrences: 2

Context: ...inedConfig from transformers.testing_utils import TOKEN, TemporaryHubRepo, is_staging_test, require_torch...

[View in documentation](test_configuration_utils.py_docs.md)

### `TemporaryDirectory`

Occurrences: 5

Context: ...hub via save_pretrained             with tempfile.TemporaryDirectory() as tmp_dir:                 config.save_pretrai...

[View in documentation](test_configuration_utils.py_docs.md)

### `TemporaryHubRepo`

Occurrences: 6

Context: ...fig from transformers.testing_utils import TOKEN, TemporaryHubRepo, is_staging_test, require_torch   sys.path.append...

[View in documentation](test_configuration_utils.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...staging_test class ConfigPushToHubTester(unittest.TestCase):     @classmethod     def setUpClass(cls):      ...

[View in documentation](test_configuration_utils.py_docs.md)

### `UserWarning`

Occurrences: 1

Context: ...y() as tmp_dir:             with self.assertWarns(UserWarning) as cm:                 config.save_pretrained(tm...

[View in documentation](test_configuration_utils.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...if len(keys_with_defaults) > 0:             raise ValueError(                 "The following keys are set with...

[View in documentation](test_configuration_utils.py_docs.md)

### `add_cross_attention`

Occurrences: 1

Context: ...rue,     "cross_attention_hidden_size": 128,     "add_cross_attention": True,     "tie_encoder_decoder": True,     "max...

[View in documentation](test_configuration_utils.py_docs.md)

### `assert_called`

Occurrences: 1

Context: ... call the fake head request             mock_head.assert_called()      def test_local_versioning(self):         c...

[View in documentation](test_configuration_utils.py_docs.md)

### `auto_map`

Occurrences: 2

Context: ...._token)              # This has added the proper auto_map field to the config             self.assertDictEq...

[View in documentation](test_configuration_utils.py_docs.md)

### `bad_words_ids`

Occurrences: 1

Context: ...": 5,     "encoder_no_repeat_ngram_size": 5,     "bad_words_ids": [1, 2, 3],     "num_return_sequences": 3,     "...

[View in documentation](test_configuration_utils.py_docs.md)

### `base_config`

Occurrences: 3

Context: ...t_config_common_kwargs_is_complete(self):         base_config = PreTrainedConfig()         missing_keys = [key ...

[View in documentation](test_configuration_utils.py_docs.md)

### `begin_suppress_tokens`

Occurrences: 1

Context: ...": (5, 1.01),     "suppress_tokens": [0, 1],     "begin_suppress_tokens": 2,     "task_specific_params": {"translation": ...

[View in documentation](test_configuration_utils.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ..."BertTokenizerFast",     "prefix": "prefix",     "bos_token_id": 6,     "pad_token_id": 7,     "eos_token_id": 8...

[View in documentation](test_configuration_utils.py_docs.md)

### `catch_warnings`

Occurrences: 1

Context: ...ng. It was the case before.         with warnings.catch_warnings():             warnings.simplefilter("error")    ...

[View in documentation](test_configuration_utils.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 1

Context: ...": [1, 2, 3],     "num_return_sequences": 3,     "chunk_size_feed_forward": 5,     "output_scores": True,     "return_dict_...

[View in documentation](test_configuration_utils.py_docs.md)

### `config_common_kwargs`

Occurrences: 5

Context: ..._configuration import CustomConfig  # noqa E402   config_common_kwargs = {     "return_dict": False,     "output_hidden_...

[View in documentation](test_configuration_utils.py_docs.md)

### `configuration_files`

Occurrences: 2

Context: ...ogle-bert/bert-base-cased")         configuration.configuration_files = ["config.4.0.0.json"]          with tempfile.Te...

[View in documentation](test_configuration_utils.py_docs.md)

### `configuration_utils`

Occurrences: 3

Context: ...ig, Florence2Config, GPT2Config from transformers.configuration_utils import PreTrainedConfig from transformers.testing...

[View in documentation](test_configuration_utils.py_docs.md)

### `cross_attention_hidden_size`

Occurrences: 1

Context: ..._embeddings": False,     "is_decoder": True,     "cross_attention_hidden_size": 128,     "add_cross_attention": True,     "tie_...

[View in documentation](test_configuration_utils.py_docs.md)

### `custom_configuration`

Occurrences: 2

Context: ...arent.parent.parent / "utils"))  from test_module.custom_configuration import CustomConfig  # noqa E402   config_common_...

[View in documentation](test_configuration_utils.py_docs.md)

### `decoder_config`

Occurrences: 4

Context: ...fig, "decoder_layers", None) is not None)         decoder_config = config.get_text_config(decoder=True)         se...

[View in documentation](test_configuration_utils.py_docs.md)

### `decoder_layers`

Occurrences: 5

Context: ...nfig(), config)         # both encoder_layers and decoder_layers exist         self.assertTrue(getattr(config, "en...

[View in documentation](test_configuration_utils.py_docs.md)

### `decoder_start_token_id`

Occurrences: 1

Context: ...   "eos_token_id": 8,     "sep_token_id": 9,     "decoder_start_token_id": 10,     "exponential_decay_length_penalty": (5,...

[View in documentation](test_configuration_utils.py_docs.md)

### `diversity_penalty`

Occurrences: 1

Context: ...   "num_beams": 3,     "num_beam_groups": 3,     "diversity_penalty": 0.5,     "temperature": 2.0,     "top_k": 10,  ...

[View in documentation](test_configuration_utils.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...,     "max_length": 50,     "min_length": 3,     "do_sample": True,     "early_stopping": True,     "num_beam...

[View in documentation](test_configuration_utils.py_docs.md)

### `early_stopping`

Occurrences: 1

Context: ...     "min_length": 3,     "do_sample": True,     "early_stopping": True,     "num_beams": 3,     "num_beam_groups"...

[View in documentation](test_configuration_utils.py_docs.md)

### `encoder_config`

Occurrences: 4

Context: ...ne) is None)  # encoder_layers is removed         encoder_config = config.get_text_config(encoder=True)         se...

[View in documentation](test_configuration_utils.py_docs.md)

### `encoder_layers`

Occurrences: 5

Context: ...(config.get_text_config(), config)         # both encoder_layers and decoder_layers exist         self.assertTrue(...

[View in documentation](test_configuration_utils.py_docs.md)

### `encoder_no_repeat_ngram_size`

Occurrences: 1

Context: ...enalty": 0.8,     "no_repeat_ngram_size": 5,     "encoder_no_repeat_ngram_size": 5,     "bad_words_ids": [1, 2, 3],     "num_ret...

[View in documentation](test_configuration_utils.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...   "bos_token_id": 6,     "pad_token_id": 7,     "eos_token_id": 8,     "sep_token_id": 9,     "decoder_start_to...

[View in documentation](test_configuration_utils.py_docs.md)

### `exponential_decay_length_penalty`

Occurrences: 1

Context: ...en_id": 9,     "decoder_start_token_id": 10,     "exponential_decay_length_penalty": (5, 1.01),     "suppress_tokens": [0, 1],     "...

[View in documentation](test_configuration_utils.py_docs.md)

### `finetuning_task`

Occurrences: 1

Context: ...": True,     "architectures": ["BertModel"],     "finetuning_task": "translation",     "id2label": {0: "label"},   ...

[View in documentation](test_configuration_utils.py_docs.md)

### `forced_bos_token_id`

Occurrences: 1

Context: ...: True,     "return_dict_in_generate": True,     "forced_bos_token_id": 2,     "forced_eos_token_id": 3,     "remove_in...

[View in documentation](test_configuration_utils.py_docs.md)

### `forced_eos_token_id`

Occurrences: 1

Context: ...nerate": True,     "forced_bos_token_id": 2,     "forced_eos_token_id": 3,     "remove_invalid_values": True,     "arch...

[View in documentation](test_configuration_utils.py_docs.md)

### `from_pretrained`

Occurrences: 22

Context: ...self._token)              new_config = BertConfig.from_pretrained(tmp_repo.repo_id)             for k, v in config....

[View in documentation](test_configuration_utils.py_docs.md)

### `get_text_config`

Occurrences: 10

Context: ...test_get_text_config(self):         """Tests the `get_text_config` method."""         # 1. model with only text inp...

[View in documentation](test_configuration_utils.py_docs.md)

### `hidden_size`

Occurrences: 10

Context: ...nfig = BertConfig(                 vocab_size=99, hidden_size=32, num_hidden_layers=5, num_attention_heads=4, i...

[View in documentation](test_configuration_utils.py_docs.md)

### `httpx`

Occurrences: 3

Context: ... import warnings from pathlib import Path  import httpx  from transformers import AutoConfig, BertConfig,...

[View in documentation](test_configuration_utils.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...e=32, num_hidden_layers=5, num_attention_heads=4, intermediate_size=37             )             config.push_to_hub(t...

[View in documentation](test_configuration_utils.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ..."float16",     "tie_word_embeddings": False,     "is_decoder": True,     "cross_attention_hidden_size": 128,  ...

[View in documentation](test_configuration_utils.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...           "_output_attentions",                 "is_encoder_decoder",                 "_name_or_path",               ...

[View in documentation](test_configuration_utils.py_docs.md)

### `is_staging_test`

Occurrences: 2

Context: ...ers.testing_utils import TOKEN, TemporaryHubRepo, is_staging_test, require_torch   sys.path.append(str(Path(__file_...

[View in documentation](test_configuration_utils.py_docs.md)

### `json`

Occurrences: 8

Context: ...sions and # limitations under the License. import json import os import shutil import sys import tempfil...

[View in documentation](test_configuration_utils.py_docs.md)

### `keys_with_defaults`

Occurrences: 3

Context: ...ormers_version",             ],         )         keys_with_defaults = [key for key, value in config_common_kwargs.ite...

[View in documentation](test_configuration_utils.py_docs.md)

### `length_penalty`

Occurrences: 1

Context: ...ical_p": 0.2,     "repetition_penalty": 0.8,     "length_penalty": 0.8,     "no_repeat_ngram_size": 5,     "encode...

[View in documentation](test_configuration_utils.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...ion": True,     "tie_encoder_decoder": True,     "max_length": 50,     "min_length": 3,     "do_sample": True,...

[View in documentation](test_configuration_utils.py_docs.md)

### `min_length`

Occurrences: 7

Context: ...ncoder_decoder": True,     "max_length": 50,     "min_length": 3,     "do_sample": True,     "early_stopping":...

[View in documentation](test_configuration_utils.py_docs.md)

### `missing_keys`

Occurrences: 2

Context: ...         base_config = PreTrainedConfig()         missing_keys = [key for key in base_config.__dict__ if key not...

[View in documentation](test_configuration_utils.py_docs.md)

### `mock_head`

Occurrences: 2

Context: ...x.Client.request", return_value=response_mock) as mock_head:             _ = BertConfig.from_pretrained("hf-i...

[View in documentation](test_configuration_utils.py_docs.md)

### `n_embd`

Occurrences: 7

Context: ...nfig records and verify they were updated         n_embd = c.n_embd + 1  # int         resid_pdrop = c.res...

[View in documentation](test_configuration_utils.py_docs.md)

### `new_config`

Occurrences: 12

Context: ...tmp_repo.repo_id, token=self._token)              new_config = BertConfig.from_pretrained(tmp_repo.repo_id)   ...

[View in documentation](test_configuration_utils.py_docs.md)

### `new_configuration`

Occurrences: 6

Context: ...he version of Transformers is > 4.0.0             new_configuration = AutoConfig.from_pretrained(tmp_dir)            ...

[View in documentation](test_configuration_utils.py_docs.md)

### `new_transformers`

Occurrences: 3

Context: ...test-two-configs"          import transformers as new_transformers          new_transformers.configuration_utils.__v...

[View in documentation](test_configuration_utils.py_docs.md)

### `no_repeat_ngram_size`

Occurrences: 1

Context: ...on_penalty": 0.8,     "length_penalty": 0.8,     "no_repeat_ngram_size": 5,     "encoder_no_repeat_ngram_size": 5,     "...

[View in documentation](test_configuration_utils.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...cab_size=99, hidden_size=32, num_hidden_layers=5, num_attention_heads=4, intermediate_size=37             )            ...

[View in documentation](test_configuration_utils.py_docs.md)

### `num_beam_groups`

Occurrences: 1

Context: ... "early_stopping": True,     "num_beams": 3,     "num_beam_groups": 3,     "diversity_penalty": 0.5,     "temperatu...

[View in documentation](test_configuration_utils.py_docs.md)

### `num_beams`

Occurrences: 1

Context: ...o_sample": True,     "early_stopping": True,     "num_beams": 3,     "num_beam_groups": 3,     "diversity_pen...

[View in documentation](test_configuration_utils.py_docs.md)

### `num_hidden_layers`

Occurrences: 7

Context: ...g(                 vocab_size=99, hidden_size=32, num_hidden_layers=5, num_attention_heads=4, intermediate_size=37   ...

[View in documentation](test_configuration_utils.py_docs.md)

### `num_return_sequences`

Occurrences: 1

Context: ...am_size": 5,     "bad_words_ids": [1, 2, 3],     "num_return_sequences": 3,     "chunk_size_feed_forward": 5,     "outpu...

[View in documentation](test_configuration_utils.py_docs.md)

### `old_configuration`

Occurrences: 2

Context: ...onfiguration_utils.__version__ = "v3.0.0"         old_configuration = old_transformers.models.auto.AutoConfig.from_pr...

[View in documentation](test_configuration_utils.py_docs.md)

### `old_transformers`

Occurrences: 3

Context: ... module it's used.         import transformers as old_transformers          old_transformers.configuration_utils.__v...

[View in documentation](test_configuration_utils.py_docs.md)

### `output_attentions`

Occurrences: 1

Context: ...t": False,     "output_hidden_states": True,     "output_attentions": True,     "dtype": "float16",     "tie_word_emb...

[View in documentation](test_configuration_utils.py_docs.md)

### `output_hidden_states`

Occurrences: 1

Context: ..._common_kwargs = {     "return_dict": False,     "output_hidden_states": True,     "output_attentions": True,     "dtype...

[View in documentation](test_configuration_utils.py_docs.md)

### `output_scores`

Occurrences: 1

Context: ...ences": 3,     "chunk_size_feed_forward": 5,     "output_scores": True,     "return_dict_in_generate": True,     ...

[View in documentation](test_configuration_utils.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...  "prefix": "prefix",     "bos_token_id": 6,     "pad_token_id": 7,     "eos_token_id": 8,     "sep_token_id": 9...

[View in documentation](test_configuration_utils.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...import unittest.mock as mock import warnings from pathlib import Path  import httpx  from transformers impo...

[View in documentation](test_configuration_utils.py_docs.md)

### `problem_type`

Occurrences: 1

Context: ...fic_params": {"translation": "some_params"},     "problem_type": "regression", }   @is_staging_test class Config...

[View in documentation](test_configuration_utils.py_docs.md)

### `push_to_hub`

Occurrences: 5

Context: ...rmediate_size=37             )             config.push_to_hub(tmp_repo.repo_id, token=self._token)             ...

[View in documentation](test_configuration_utils.py_docs.md)

### `raise_for_status`

Occurrences: 1

Context: ... response_mock.headers = {}         response_mock.raise_for_status.side_effect = httpx.HTTPStatusError(             ...

[View in documentation](test_configuration_utils.py_docs.md)

### `register_for_auto_class`

Occurrences: 1

Context: ...elf._token) as tmp_repo:             CustomConfig.register_for_auto_class()             config = CustomConfig(attribute=42)...

[View in documentation](test_configuration_utils.py_docs.md)

### `remove_invalid_values`

Occurrences: 1

Context: ..._token_id": 2,     "forced_eos_token_id": 3,     "remove_invalid_values": True,     "architectures": ["BertModel"],     "...

[View in documentation](test_configuration_utils.py_docs.md)

### `repetition_penalty`

Occurrences: 1

Context: ... 10,     "top_p": 0.7,     "typical_p": 0.2,     "repetition_penalty": 0.8,     "length_penalty": 0.8,     "no_repeat_...

[View in documentation](test_configuration_utils.py_docs.md)

### `repo_id`

Occurrences: 12

Context: ...        )             config.push_to_hub(tmp_repo.repo_id, token=self._token)              new_config = Ber...

[View in documentation](test_configuration_utils.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ... import TOKEN, TemporaryHubRepo, is_staging_test, require_torch   sys.path.append(str(Path(__file__).parent.paren...

[View in documentation](test_configuration_utils.py_docs.md)

### `resid_pdrop`

Occurrences: 7

Context: ...ated         n_embd = c.n_embd + 1  # int         resid_pdrop = c.resid_pdrop + 1.0  # float         scale_attn...

[View in documentation](test_configuration_utils.py_docs.md)

### `response_mock`

Occurrences: 6

Context: ... HTTP head request to emulate server down         response_mock = mock.Mock()         response_mock.status_code =...

[View in documentation](test_configuration_utils.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...nfig  # noqa E402   config_common_kwargs = {     "return_dict": False,     "output_hidden_states": True,     "o...

[View in documentation](test_configuration_utils.py_docs.md)

### `return_dict_in_generate`

Occurrences: 1

Context: ...feed_forward": 5,     "output_scores": True,     "return_dict_in_generate": True,     "forced_bos_token_id": 2,     "forced...

[View in documentation](test_configuration_utils.py_docs.md)

### `return_unused_kwargs`

Occurrences: 1

Context: ...uto.AutoConfig.from_pretrained(             repo, return_unused_kwargs=True         )         self.assertEqual(new_confi...

[View in documentation](test_configuration_utils.py_docs.md)

### `return_value`

Occurrences: 2

Context: ...=mock.Mock()         )         response_mock.json.return_value = {}          # Download this model to make sure ...

[View in documentation](test_configuration_utils.py_docs.md)

### `save_pretrained`

Occurrences: 8

Context: ...ze=37             )             # Push to hub via save_pretrained             with tempfile.TemporaryDirectory() as...

[View in documentation](test_configuration_utils.py_docs.md)

### `scale_attn_weights`

Occurrences: 7

Context: ...esid_pdrop = c.resid_pdrop + 1.0  # float         scale_attn_weights = not c.scale_attn_weights  # bool         summar...

[View in documentation](test_configuration_utils.py_docs.md)

### `sep_token_id`

Occurrences: 1

Context: ...   "pad_token_id": 7,     "eos_token_id": 8,     "sep_token_id": 9,     "decoder_start_token_id": 10,     "expon...

[View in documentation](test_configuration_utils.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...ster(unittest.TestCase):     @classmethod     def setUpClass(cls):         cls._token = TOKEN      def test_pu...

[View in documentation](test_configuration_utils.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...s under the License. import json import os import shutil import sys import tempfile import unittest import...

[View in documentation](test_configuration_utils.py_docs.md)

### `side_effect`

Occurrences: 1

Context: ...aders = {}         response_mock.raise_for_status.side_effect = httpx.HTTPStatusError(             "failed", re...

[View in documentation](test_configuration_utils.py_docs.md)

### `some_params`

Occurrences: 1

Context: ...: 2,     "task_specific_params": {"translation": "some_params"},     "problem_type": "regression", }   @is_stag...

[View in documentation](test_configuration_utils.py_docs.md)

### `status_code`

Occurrences: 1

Context: ...response_mock = mock.Mock()         response_mock.status_code = 500         response_mock.headers = {}         ...

[View in documentation](test_configuration_utils.py_docs.md)

### `summary_type`

Occurrences: 7

Context: ...eights = not c.scale_attn_weights  # bool         summary_type = c.summary_type + "foo"  # str         c.update_...

[View in documentation](test_configuration_utils.py_docs.md)

### `suppress_tokens`

Occurrences: 1

Context: ...xponential_decay_length_penalty": (5, 1.01),     "suppress_tokens": [0, 1],     "begin_suppress_tokens": 2,     "ta...

[View in documentation](test_configuration_utils.py_docs.md)

### `task_specific_params`

Occurrences: 1

Context: ...ns": [0, 1],     "begin_suppress_tokens": 2,     "task_specific_params": {"translation": "some_params"},     "problem_ty...

[View in documentation](test_configuration_utils.py_docs.md)

### `tempfile`

Occurrences: 6

Context: ...rt json import os import shutil import sys import tempfile import unittest import unittest.mock as mock impo...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_bc_torch_dtype`

Occurrences: 1

Context: ...der_layers is removed      @require_torch     def test_bc_torch_dtype(self):         import torch          config = Pre...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_cached_files_are_used_when_internet_is_down`

Occurrences: 1

Context: ...t")         self.assertIsNotNone(config)      def test_cached_files_are_used_when_internet_is_down(self):         # A mock response for an HTTP head...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_config_common_kwargs_is_complete`

Occurrences: 1

Context: ..._type, "mismatch for key: summary_type")      def test_config_common_kwargs_is_complete(self):         base_config = PreTrainedConfig()  ...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_config_from_string`

Occurrences: 1

Context: ...class ConfigTestUtils(unittest.TestCase):     def test_config_from_string(self):         c = GPT2Config()          # attemp...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...et with the default values in"                 " `test_configuration_common.config_common_kwargs` pick another value for them...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_from_pretrained_subfolder`

Occurrences: 1

Context: ...ig.__class__.__name__, "CLIPTextConfig")      def test_from_pretrained_subfolder(self):         config = BertConfig.from_pretraine...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_get_non_default_generation_parameters`

Occurrences: 1

Context: ....assertIn("min_length", str(cm.warning))      def test_get_non_default_generation_parameters(self):         config = BertConfig()         self...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_get_text_config`

Occurrences: 1

Context: ...fig.from_pretrained("bert-base-uncased")      def test_get_text_config(self):         """Tests the `get_text_config` met...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_loading_config_do_not_raise_future_warnings`

Occurrences: 1

Context: ...on_default_generation_parameters()) > 0)      def test_loading_config_do_not_raise_future_warnings(self):         """Regression test for https://git...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_local_versioning`

Occurrences: 1

Context: ...st             mock_head.assert_called()      def test_local_versioning(self):         configuration = AutoConfig.from_pr...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_module`

Occurrences: 1

Context: ...(__file__).parent.parent.parent / "utils"))  from test_module.custom_configuration import CustomConfig  # noqa ...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_module.custom_configuration`

Occurrences: 1

Context: ...(__file__).parent.parent.parent / "utils"))  from test_module.custom_configuration import CustomConfig  # noqa E402   config_common_...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_nested_config_load_from_dict`

Occurrences: 1

Context: ...oin(keys_with_defaults)}."             )      def test_nested_config_load_from_dict(self):         config = AutoConfig.from_pretraine...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_push_to_hub`

Occurrences: 1

Context: ...UpClass(cls):         cls._token = TOKEN      def test_push_to_hub(self):         with TemporaryHubRepo(token=self._...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_push_to_hub_dynamic_config`

Occurrences: 1

Context: ...f.assertEqual(v, getattr(new_config, k))      def test_push_to_hub_dynamic_config(self):         with TemporaryHubRepo(token=self._...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_push_to_hub_in_organization`

Occurrences: 1

Context: ...f.assertEqual(v, getattr(new_config, k))      def test_push_to_hub_in_organization(self):         with TemporaryHubRepo(namespace="v...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_push_to_hub_in_organization_via_save_pretrained`

Occurrences: 1

Context: ...f.assertEqual(v, getattr(new_config, k))      def test_push_to_hub_in_organization_via_save_pretrained(self):         with TemporaryHubRepo(namespace="v...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_push_to_hub_via_save_pretrained`

Occurrences: 1

Context: ...f.assertEqual(v, getattr(new_config, k))      def test_push_to_hub_via_save_pretrained(self):         with TemporaryHubRepo(token=self._...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_repo_versioning_before`

Occurrences: 1

Context: ...qual(new_configuration.hidden_size, 768)      def test_repo_versioning_before(self):         # This repo has two configuration ...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_saving_config_with_custom_generation_kwargs_raises_warning`

Occurrences: 1

Context: ...qual(old_configuration.hidden_size, 768)      def test_saving_config_with_custom_generation_kwargs_raises_warning(self):         config = BertConfig(min_length=3) ...

[View in documentation](test_configuration_utils.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...n_utils import PreTrainedConfig from transformers.testing_utils import TOKEN, TemporaryHubRepo, is_staging_test, ...

[View in documentation](test_configuration_utils.py_docs.md)

### `text_config`

Occurrences: 7

Context: ...     "hf-internal-testing/tiny-random-CLIPModel", text_config={"num_hidden_layers": 2}         )         self.a...

[View in documentation](test_configuration_utils.py_docs.md)

### `tie_encoder_decoder`

Occurrences: 1

Context: ...size": 128,     "add_cross_attention": True,     "tie_encoder_decoder": True,     "max_length": 50,     "min_length": 3...

[View in documentation](test_configuration_utils.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...t_attentions": True,     "dtype": "float16",     "tie_word_embeddings": False,     "is_decoder": True,     "cross_atten...

[View in documentation](test_configuration_utils.py_docs.md)

### `tmp_dir`

Occurrences: 14

Context: ...            with tempfile.TemporaryDirectory() as tmp_dir:                 config.save_pretrained(tmp_dir, ...

[View in documentation](test_configuration_utils.py_docs.md)

### `tmp_repo`

Occurrences: 15

Context: ...      with TemporaryHubRepo(token=self._token) as tmp_repo:             config = BertConfig(                ...

[View in documentation](test_configuration_utils.py_docs.md)

### `to_dict`

Occurrences: 5

Context: ...(tmp_repo.repo_id)             for k, v in config.to_dict().items():                 if k != "transformers_...

[View in documentation](test_configuration_utils.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ...0: "label"},     "label2id": {"label": "0"},     "tokenizer_class": "BertTokenizerFast",     "prefix": "prefix",   ...

[View in documentation](test_configuration_utils.py_docs.md)

### `top_k`

Occurrences: 1

Context: ...rsity_penalty": 0.5,     "temperature": 2.0,     "top_k": 10,     "top_p": 0.7,     "typical_p": 0.2,    ...

[View in documentation](test_configuration_utils.py_docs.md)

### `top_p`

Occurrences: 1

Context: ....5,     "temperature": 2.0,     "top_k": 10,     "top_p": 0.7,     "typical_p": 0.2,     "repetition_pena...

[View in documentation](test_configuration_utils.py_docs.md)

### `torch`

Occurrences: 5

Context: ...    def test_bc_torch_dtype(self):         import torch          config = PreTrainedConfig(dtype="bfloat1...

[View in documentation](test_configuration_utils.py_docs.md)

### `torch_dtype`

Occurrences: 3

Context: ...orch.bfloat16)          config = PreTrainedConfig(torch_dtype="bfloat16")         self.assertEqual(config.dtype...

[View in documentation](test_configuration_utils.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...ings from pathlib import Path  import httpx  from transformers import AutoConfig, BertConfig, Florence2Config, G...

[View in documentation](test_configuration_utils.py_docs.md)

### `transformers.configuration_utils`

Occurrences: 1

Context: ...fig, BertConfig, Florence2Config, GPT2Config from transformers.configuration_utils import PreTrainedConfig from transformers.testing...

[View in documentation](test_configuration_utils.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ....configuration_utils import PreTrainedConfig from transformers.testing_utils import TOKEN, TemporaryHubRepo, is_staging_test, ...

[View in documentation](test_configuration_utils.py_docs.md)

### `transformers_version`

Occurrences: 5

Context: ...onfig.to_dict().items():                 if k != "transformers_version":                     self.assertEqual(v, getattr...

[View in documentation](test_configuration_utils.py_docs.md)

### `trust_remote_code`

Occurrences: 1

Context: ...ig = AutoConfig.from_pretrained(tmp_repo.repo_id, trust_remote_code=True)             # Can't make an isinstance chec...

[View in documentation](test_configuration_utils.py_docs.md)

### `typical_p`

Occurrences: 1

Context: ...re": 2.0,     "top_k": 10,     "top_p": 0.7,     "typical_p": 0.2,     "repetition_penalty": 0.8,     "length...

[View in documentation](test_configuration_utils.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...s import shutil import sys import tempfile import unittest import unittest.mock as mock import warnings from...

[View in documentation](test_configuration_utils.py_docs.md)

### `unittest.mock`

Occurrences: 1

Context: ...import sys import tempfile import unittest import unittest.mock as mock import warnings from pathlib import Path ...

[View in documentation](test_configuration_utils.py_docs.md)

### `update_from_string`

Occurrences: 1

Context: ...ry_type = c.summary_type + "foo"  # str         c.update_from_string(             f"n_embd={n_embd},resid_pdrop={resid...

[View in documentation](test_configuration_utils.py_docs.md)

### `valid_org`

Occurrences: 2

Context: ...n(self):         with TemporaryHubRepo(namespace="valid_org", token=self._token) as tmp_repo:             con...

[View in documentation](test_configuration_utils.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...             config = BertConfig(                 vocab_size=99, hidden_size=32, num_hidden_layers=5, num_atte...

[View in documentation](test_configuration_utils.py_docs.md)

### `warnings`

Occurrences: 3

Context: ...port unittest import unittest.mock as mock import warnings from pathlib import Path  import httpx  from tran...

[View in documentation](test_configuration_utils.py_docs.md)

