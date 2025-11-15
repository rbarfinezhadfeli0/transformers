# Keywords: test_check_copies.py

**File**: `tests/repo_utils/test_check_copies.py`
**Keywords extracted**: 95

---

## Keyword Index

### `BertAttention`

Occurrences: 4

Context: ...Model  def bert_function(x):     return x   class BertAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](test_check_copies.py_docs.md)

### `BertCopy`

Occurrences: 1

Context: ...rs.models.bert.modeling_bert.BertModel with Bert->BertCopy all-casing class BertCopyModel(BertCopyPreTrained...

[View in documentation](test_check_copies.py_docs.md)

### `BertCopyAttention`

Occurrences: 1

Context: ...ers.models.bert.modeling_bert.BertAttention class BertCopyAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](test_check_copies.py_docs.md)

### `BertCopyEncoder`

Occurrences: 1

Context: ...       super().__init__()         self.bertcopy = BertCopyEncoder(config)      @add_docstring(BERTCOPY_DOCSTRING)  ...

[View in documentation](test_check_copies.py_docs.md)

### `BertCopyModel`

Occurrences: 1

Context: ...rt.BertModel with Bert->BertCopy all-casing class BertCopyModel(BertCopyPreTrainedModel):     def __init__(self, ...

[View in documentation](test_check_copies.py_docs.md)

### `BertCopyPreTrainedModel`

Occurrences: 1

Context: ...ith Bert->BertCopy all-casing class BertCopyModel(BertCopyPreTrainedModel):     def __init__(self, config):         super()...

[View in documentation](test_check_copies.py_docs.md)

### `BertDummy`

Occurrences: 3

Context: ...tch.modeling_dummy_bert_match.BertDummyModel with BertDummy->RobertaBertDummy class RobertaBertDummyModel:   ...

[View in documentation](test_check_copies.py_docs.md)

### `BertDummyModel`

Occurrences: 6

Context: ...y(x) """   MOCK_DUMMY_BERT_CODE_MATCH = """ class BertDummyModel:     attr_1 = 1     attr_2 = 2      def __init__(...

[View in documentation](test_check_copies.py_docs.md)

### `BertEncoder`

Occurrences: 1

Context: ...):         super().__init__()         self.bert = BertEncoder(config)      @add_docstring(BERT_DOCSTRING)     d...

[View in documentation](test_check_copies.py_docs.md)

### `BertModel`

Occurrences: 3

Context: ...self, config):         super().__init__()   class BertModel(BertPreTrainedModel):     def __init__(self, conf...

[View in documentation](test_check_copies.py_docs.md)

### `BertPreTrainedModel`

Occurrences: 1

Context: ...ig):         super().__init__()   class BertModel(BertPreTrainedModel):     def __init__(self, config):         super()...

[View in documentation](test_check_copies.py_docs.md)

### `BertPredictionHeadTransform`

Occurrences: 1

Context: ...      super().__init__()         self.transform = BertPredictionHeadTransform(config)          # The output weights are the sam...

[View in documentation](test_check_copies.py_docs.md)

### `CopyCheckTester`

Occurrences: 1

Context: ....TRANSFORMERS_PATH = old_transformer_path   class CopyCheckTester(unittest.TestCase):     def test_find_code_in_tra...

[View in documentation](test_check_copies.py_docs.md)

### `Google`

Occurrences: 8

Context: ...ce.co/transformers/model_doc/albert.html)** (from Google Research and the"             " Toyota Technologi...

[View in documentation](test_check_copies.py_docs.md)

### `HuggingFace`

Occurrences: 3

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_check_copies.py_docs.md)

### `Path`

Occurrences: 3

Context: ...textlib import contextmanager from pathlib import Path   git_repo_path = os.path.abspath(os.path.dirname...

[View in documentation](test_check_copies.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...MOCK_BERT_CODE = """from ...modeling_utils import PreTrainedModel  def bert_function(x):     return x   class BertA...

[View in documentation](test_check_copies.py_docs.md)

### `RobertaBertDummy`

Occurrences: 3

Context: ...g_dummy_bert_match.BertDummyModel with BertDummy->RobertaBertDummy class RobertaBertDummyModel:      attr_1 = 1     ...

[View in documentation](test_check_copies.py_docs.md)

### `RobertaBertDummyModel`

Occurrences: 3

Context: ...DummyModel with BertDummy->RobertaBertDummy class RobertaBertDummyModel:      attr_1 = 1     attr_2 = 2      def __init__...

[View in documentation](test_check_copies.py_docs.md)

### `TemporaryDirectory`

Occurrences: 4

Context: ...code_in_transformers(self):         with tempfile.TemporaryDirectory() as tmp_folder:             create_tmp_repo(tmp_...

[View in documentation](test_check_copies.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...transformer_path   class CopyCheckTester(unittest.TestCase):     def test_find_code_in_transformers(self):  ...

[View in documentation](test_check_copies.py_docs.md)

### `__init__`

Occurrences: 17

Context: ... be manually updated. REFERENCE_CODE = """    def __init__(self, config):         super().__init__()        ...

[View in documentation](test_check_copies.py_docs.md)

### `add_docstring`

Occurrences: 2

Context: ..._()         self.bert = BertEncoder(config)      @add_docstring(BERT_DOCSTRING)     def forward(self, x):        ...

[View in documentation](test_check_copies.py_docs.md)

### `bert_copy_function`

Occurrences: 1

Context: ...rmers.models.bert.modeling_bert.bert_function def bert_copy_function(x):     return x   # Copied from transformers.mod...

[View in documentation](test_check_copies.py_docs.md)

### `bert_function`

Occurrences: 2

Context: ...rom ...modeling_utils import PreTrainedModel  def bert_function(x):     return x   class BertAttention(nn.Module)...

[View in documentation](test_check_copies.py_docs.md)

### `check_copies`

Occurrences: 13

Context: ...end(os.path.join(git_repo_path, "utils"))  import check_copies  # noqa: E402 from check_copies import convert_to...

[View in documentation](test_check_copies.py_docs.md)

### `contextlib`

Occurrences: 1

Context: ...l import sys import tempfile import unittest from contextlib import contextmanager from pathlib import Path   ...

[View in documentation](test_check_copies.py_docs.md)

### `contextmanager`

Occurrences: 2

Context: ...t tempfile import unittest from contextlib import contextmanager from pathlib import Path   git_repo_path = os.pat...

[View in documentation](test_check_copies.py_docs.md)

### `convert_to_localized_md`

Occurrences: 4

Context: ...eck_copies  # noqa: E402 from check_copies import convert_to_localized_md, find_code_in_transformers, is_copy_consistent  #...

[View in documentation](test_check_copies.py_docs.md)

### `converted_md_list`

Occurrences: 6

Context: ...nning 发布。\n"         )          num_models_equal, converted_md_list = convert_to_localized_md(             md_list, l...

[View in documentation](test_check_copies.py_docs.md)

### `converted_md_list_sample`

Occurrences: 4

Context: ...ush Sharma, Radu Soricut 发布。\n"         )         converted_md_list_sample = (             "1. **[ALBERT](https://huggingfac...

[View in documentation](test_check_copies.py_docs.md)

### `create_tmp_repo`

Occurrences: 6

Context: ...ewline="\n") as f:         f.write(content)   def create_tmp_repo(tmp_dir):     """     Creates a mock repository i...

[View in documentation](test_check_copies.py_docs.md)

### `dummy_bert_match`

Occurrences: 2

Context: ...ODE_MATCH = """ # Copied from transformers.models.dummy_bert_match.modeling_dummy_bert_match.BertDummyModel with Ber...

[View in documentation](test_check_copies.py_docs.md)

### `dummy_bert_no_match`

Occurrences: 4

Context: ..._NO_MATCH = """ # Copied from transformers.models.dummy_bert_no_match.modeling_dummy_bert_no_match.BertDummyModel with ...

[View in documentation](test_check_copies.py_docs.md)

### `dummy_roberta_match`

Occurrences: 2

Context: ...bert_match": MOCK_DUMMY_BERT_CODE_MATCH,         "dummy_roberta_match": MOCK_DUMMY_ROBERTA_CODE_MATCH,         "dummy_b...

[View in documentation](test_check_copies.py_docs.md)

### `dummy_roberta_no_match`

Occurrences: 2

Context: ...o_match": MOCK_DUMMY_BERT_CODE_NO_MATCH,         "dummy_roberta_no_match": MOCK_DUMMY_ROBERTA_CODE_NO_MATCH,     }     for...

[View in documentation](test_check_copies.py_docs.md)

### `exist_ok`

Occurrences: 3

Context: ...         shutil.rmtree(tmp_dir)     tmp_dir.mkdir(exist_ok=True)      model_dir = tmp_dir / "src" / "transfo...

[View in documentation](test_check_copies.py_docs.md)

### `existing_common`

Occurrences: 5

Context: ...  def forward(self, c):         return 1      def existing_common(self, c):         return 4      def existing_diff...

[View in documentation](test_check_copies.py_docs.md)

### `existing_diff_not_ignored`

Occurrences: 3

Context: ...isting_common(self, c):         return 4      def existing_diff_not_ignored(self, c):         return 8      def existing_diff...

[View in documentation](test_check_copies.py_docs.md)

### `existing_diff_to_be_ignored`

Occurrences: 5

Context: ...isting_common(self, c):         return 4      def existing_diff_to_be_ignored(self, c):         return 9 """   MOCK_DUMMY_ROBER...

[View in documentation](test_check_copies.py_docs.md)

### `file_to_check`

Occurrences: 13

Context: ...ransformer_repo_path(tmp_folder):                 file_to_check = os.path.join(tmp_folder, *path_to_check)       ...

[View in documentation](test_check_copies.py_docs.md)

### `find_code_in_transformers`

Occurrences: 2

Context: ...from check_copies import convert_to_localized_md, find_code_in_transformers, is_copy_consistent  # noqa: E402   # This is the...

[View in documentation](test_check_copies.py_docs.md)

### `format_model_list`

Occurrences: 3

Context: ...    md_list, localized_md_list, localized_readme["format_model_list"]         )          self.assertFalse(num_models_...

[View in documentation](test_check_copies.py_docs.md)

### `forward`

Occurrences: 13

Context: ...arameter(torch.zeros(config.vocab_size))      def forward(self, hidden_states):         hidden_states = sel...

[View in documentation](test_check_copies.py_docs.md)

### `git_repo_path`

Occurrences: 2

Context: ... import contextmanager from pathlib import Path   git_repo_path = os.path.abspath(os.path.dirname(os.path.dirname...

[View in documentation](test_check_copies.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...ch token.         self.decoder = nn.Linear(config.hidden_size, config.vocab_size, bias=True)         self.bias ...

[View in documentation](test_check_copies.py_docs.md)

### `hidden_states`

Occurrences: 6

Context: ....zeros(config.vocab_size))      def forward(self, hidden_states):         hidden_states = self.transform(hidden_s...

[View in documentation](test_check_copies.py_docs.md)

### `is_copy_consistent`

Occurrences: 7

Context: ...nvert_to_localized_md, find_code_in_transformers, is_copy_consistent  # noqa: E402   # This is the reference code that...

[View in documentation](test_check_copies.py_docs.md)

### `link_changed_md_list`

Occurrences: 2

Context: ...       self.assertTrue(num_models_equal)          link_changed_md_list = (             "1. **[ALBERT](https://huggingfac...

[View in documentation](test_check_copies.py_docs.md)

### `link_unchanged_md_list`

Occurrences: 2

Context: ..., Piyush Sharma, Radu Soricut."         )         link_unchanged_md_list = (             "1. **[ALBERT](https://huggingfac...

[View in documentation](test_check_copies.py_docs.md)

### `localized_md_list`

Occurrences: 2

Context: ...V. Le, Christopher D. Manning."         )         localized_md_list = (             "1. **[ALBERT](https://huggingfac...

[View in documentation](test_check_copies.py_docs.md)

### `localized_readme`

Occurrences: 4

Context: ...  def test_convert_to_localized_md(self):         localized_readme = check_copies.LOCALIZED_READMES["README_zh-hans....

[View in documentation](test_check_copies.py_docs.md)

### `md_list`

Occurrences: 3

Context: ...s.LOCALIZED_READMES["README_zh-hans.md"]          md_list = (             "1. **[ALBERT](https://huggingfac...

[View in documentation](test_check_copies.py_docs.md)

### `model_dir`

Occurrences: 3

Context: ...ee(tmp_dir)     tmp_dir.mkdir(exist_ok=True)      model_dir = tmp_dir / "src" / "transformers" / "models"    ...

[View in documentation](test_check_copies.py_docs.md)

### `model_doc`

Occurrences: 10

Context: ...1. **[ALBERT](https://huggingface.co/transformers/model_doc/albert.html)** (from Google Research and the"    ...

[View in documentation](test_check_copies.py_docs.md)

### `model_subdir`

Occurrences: 3

Context: ... }     for model, code in models.items():         model_subdir = model_dir / model         model_subdir.mkdir(ex...

[View in documentation](test_check_copies.py_docs.md)

### `modeling_bert`

Occurrences: 6

Context: ...he tests. # If BertLMPredictionHead is changed in modeling_bert.py, this code needs to be manually updated. REFER...

[View in documentation](test_check_copies.py_docs.md)

### `modeling_bertcopy`

Occurrences: 1

Context: ... = ["src", "transformers", "models", "bertcopy", "modeling_bertcopy.py"]         with tempfile.TemporaryDirectory() a...

[View in documentation](test_check_copies.py_docs.md)

### `modeling_dummy_bert_match`

Occurrences: 1

Context: ... Copied from transformers.models.dummy_bert_match.modeling_dummy_bert_match.BertDummyModel with BertDummy->RobertaBertDummy c...

[View in documentation](test_check_copies.py_docs.md)

### `modeling_dummy_bert_no_match`

Occurrences: 3

Context: ...pied from transformers.models.dummy_bert_no_match.modeling_dummy_bert_no_match.BertDummyModel with BertDummy->RobertaBertDummy c...

[View in documentation](test_check_copies.py_docs.md)

### `modeling_dummy_roberta_match`

Occurrences: 1

Context: ..."transformers", "models", "dummy_roberta_match", "modeling_dummy_roberta_match.py"]         with tempfile.TemporaryDirectory() a...

[View in documentation](test_check_copies.py_docs.md)

### `modeling_dummy_roberta_no_match`

Occurrences: 1

Context: ...           "dummy_roberta_no_match",             "modeling_dummy_roberta_no_match.py",         ]         with tempfile.TemporaryDir...

[View in documentation](test_check_copies.py_docs.md)

### `modeling_utils`

Occurrences: 2

Context: ...rn hidden_states """  MOCK_BERT_CODE = """from ...modeling_utils import PreTrainedModel  def bert_function(x):    ...

[View in documentation](test_check_copies.py_docs.md)

### `new_folder`

Occurrences: 2

Context: ...  @contextmanager def patch_transformer_repo_path(new_folder):     """     Temporarily patches the variables d...

[View in documentation](test_check_copies.py_docs.md)

### `num_models_equal`

Occurrences: 5

Context: ... Christopher D. Manning 发布。\n"         )          num_models_equal, converted_md_list = convert_to_localized_md(    ...

[View in documentation](test_check_copies.py_docs.md)

### `old_doc_path`

Occurrences: 2

Context: ...""     old_repo_path = check_copies.REPO_PATH     old_doc_path = check_copies.PATH_TO_DOCS     old_transformer_p...

[View in documentation](test_check_copies.py_docs.md)

### `old_repo_path`

Occurrences: 2

Context: ...se a different location for the repo.     """     old_repo_path = check_copies.REPO_PATH     old_doc_path = check...

[View in documentation](test_check_copies.py_docs.md)

### `old_transformer_path`

Occurrences: 2

Context: ...     old_doc_path = check_copies.PATH_TO_DOCS     old_transformer_path = check_copies.TRANSFORMERS_PATH     repo_path = ...

[View in documentation](test_check_copies.py_docs.md)

### `only_in_bert`

Occurrences: 2

Context: ...  def forward(self, c):         return 1      def only_in_bert(self, c):         return 7      def existing_comm...

[View in documentation](test_check_copies.py_docs.md)

### `only_in_roberta_not_ignored`

Occurrences: 1

Context: ...  def forward(self, c):         return 1      def only_in_roberta_not_ignored(self, c):         return 2      def existing_comm...

[View in documentation](test_check_copies.py_docs.md)

### `only_in_roberta_to_be_ignored`

Occurrences: 3

Context: ...= a         self.b = b      # Ignore copy     def only_in_roberta_to_be_ignored(self, c):         return 3      # Copied from tra...

[View in documentation](test_check_copies.py_docs.md)

### `patch_transformer_repo_path`

Occurrences: 6

Context: ...:             f.write(code)   @contextmanager def patch_transformer_repo_path(new_folder):     """     Temporarily patches the ...

[View in documentation](test_check_copies.py_docs.md)

### `path_to_check`

Occurrences: 7

Context: ...)      def test_is_copy_consistent(self):         path_to_check = ["src", "transformers", "models", "bertcopy", "...

[View in documentation](test_check_copies.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...ittest from contextlib import contextmanager from pathlib import Path   git_repo_path = os.path.abspath(os....

[View in documentation](test_check_copies.py_docs.md)

### `reference_code`

Occurrences: 2

Context: ...odels.bert.modeling_bert.BertAttention")          reference_code = (             "class BertAttention(nn.Module):\...

[View in documentation](test_check_copies.py_docs.md)

### `replace_in_file`

Occurrences: 2

Context: ...o_be_ignored(self, c):         return 3 """   def replace_in_file(filename, old, new):     with open(filename, enco...

[View in documentation](test_check_copies.py_docs.md)

### `repo_path`

Occurrences: 4

Context: ...sformer_path = check_copies.TRANSFORMERS_PATH     repo_path = Path(new_folder).resolve()     check_copies.REP...

[View in documentation](test_check_copies.py_docs.md)

### `shutil`

Occurrences: 2

Context: ... limitations under the License.  import os import shutil import sys import tempfile import unittest from c...

[View in documentation](test_check_copies.py_docs.md)

### `tempfile`

Occurrences: 5

Context: ...cense.  import os import shutil import sys import tempfile import unittest from contextlib import contextman...

[View in documentation](test_check_copies.py_docs.md)

### `test_convert_to_localized_md`

Occurrences: 1

Context: ...tEqual(f.read(), EXPECTED_REPLACED_CODE)      def test_convert_to_localized_md(self):         localized_readme = check_copies.LO...

[View in documentation](test_check_copies.py_docs.md)

### `test_find_code_in_transformers`

Occurrences: 1

Context: ...class CopyCheckTester(unittest.TestCase):     def test_find_code_in_transformers(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_check_copies.py_docs.md)

### `test_is_copy_consistent`

Occurrences: 1

Context: ...  self.assertEqual(code, reference_code)      def test_is_copy_consistent(self):         path_to_check = ["src", "transform...

[View in documentation](test_check_copies.py_docs.md)

### `test_is_copy_consistent_with_ignored_match`

Occurrences: 1

Context: ...sertEqual(f.read(), MOCK_BERT_COPY_CODE)      def test_is_copy_consistent_with_ignored_match(self):         path_to_check = ["src", "transform...

[View in documentation](test_check_copies.py_docs.md)

### `test_is_copy_consistent_with_ignored_no_match`

Occurrences: 1

Context: ...             self.assertEqual(diffs, [])      def test_is_copy_consistent_with_ignored_no_match(self):         path_to_check = [             "src...

[View in documentation](test_check_copies.py_docs.md)

### `tmp_dir`

Occurrences: 7

Context: ...f:         f.write(content)   def create_tmp_repo(tmp_dir):     """     Creates a mock repository in a temp...

[View in documentation](test_check_copies.py_docs.md)

### `tmp_folder`

Occurrences: 18

Context: ...f):         with tempfile.TemporaryDirectory() as tmp_folder:             create_tmp_repo(tmp_folder)         ...

[View in documentation](test_check_copies.py_docs.md)

### `transformers.models.bert.modeling_bert.BertAttention`

Occurrences: 1

Context: ...rt_copy_function(x):     return x   # Copied from transformers.models.bert.modeling_bert.BertAttention class BertCopyAttention(nn.Module):     def __ini...

[View in documentation](test_check_copies.py_docs.md)

### `transformers.models.bert.modeling_bert.BertModel`

Occurrences: 1

Context: ...nfig):         super().__init__()   # Copied from transformers.models.bert.modeling_bert.BertModel with Bert->BertCopy all-casing class BertCopyMode...

[View in documentation](test_check_copies.py_docs.md)

### `transformers.models.bert.modeling_bert.bert_function`

Occurrences: 1

Context: ...eling_utils import PreTrainedModel  # Copied from transformers.models.bert.modeling_bert.bert_function def bert_copy_function(x):     return x   # Copie...

[View in documentation](test_check_copies.py_docs.md)

### `transformers.models.dummy_bert_match.modeling_dummy_bert_match.BertDummyModel`

Occurrences: 1

Context: ...MOCK_DUMMY_ROBERTA_CODE_MATCH = """ # Copied from transformers.models.dummy_bert_match.modeling_dummy_bert_match.BertDummyModel with BertDummy->RobertaBertDummy class RobertaBer...

[View in documentation](test_check_copies.py_docs.md)

### `transformers.models.dummy_bert_no_match.modeling_dummy_bert_no_match.BertDummyModel`

Occurrences: 2

Context: ...K_DUMMY_ROBERTA_CODE_NO_MATCH = """ # Copied from transformers.models.dummy_bert_no_match.modeling_dummy_bert_no_match.BertDummyModel with BertDummy->RobertaBertDummy class RobertaBer...

[View in documentation](test_check_copies.py_docs.md)

### `transformers.models.dummy_gpt2.modeling_dummy_gpt2.GPT2DummyModel.forward`

Occurrences: 5

Context: ... self.a = a         self.b = b      # Copied from transformers.models.dummy_gpt2.modeling_dummy_gpt2.GPT2DummyModel.forward     def forward(self, c):         return 1      d...

[View in documentation](test_check_copies.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...s import shutil import sys import tempfile import unittest from contextlib import contextmanager from pathli...

[View in documentation](test_check_copies.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...lf.decoder = nn.Linear(config.hidden_size, config.vocab_size, bias=True)         self.bias = nn.Parameter(torc...

[View in documentation](test_check_copies.py_docs.md)

