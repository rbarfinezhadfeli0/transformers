# Keywords: test_tests_fetcher.py

**File**: `tests/repo_utils/test_tests_fetcher.py`
**Keywords extracted**: 154

---

## Keyword Index

### `.configuration_bert`

Occurrences: 2

Context: ... is_torch_available\nfrom transformers.models.bert.configuration_bert import BertConfig\n"                 )           ...

[View in documentation](test_tests_fetcher.py_docs.md)

### `.models.`

Occurrences: 2

Context: ...cached_file, is_torch_available\nfrom transformers.models.bert.configuration_bert import BertConfig\n"      ...

[View in documentation](test_tests_fetcher.py_docs.md)

### `.utils`

Occurrences: 3

Context: ...   f.write(                     "from transformers.utils import cached_file, is_torch_available\nfrom tran...

[View in documentation](test_tests_fetcher.py_docs.md)

### `ArthurZucker`

Occurrences: 3

Context: ...it_deps      @unittest.skip("Broken for now TODO @ArthurZucker")     def test_infer_tests_to_run(self):         ...

[View in documentation](test_tests_fetcher.py_docs.md)

### `BertConfig`

Occurrences: 15

Context: ...s_torch_available from .configuration_bert import BertConfig  class BertModel:     '''     This is the docstri...

[View in documentation](test_tests_fetcher.py_docs.md)

### `BertModel`

Occurrences: 5

Context: ...from .configuration_bert import BertConfig  class BertModel:     '''     This is the docstring.     '''     T...

[View in documentation](test_tests_fetcher.py_docs.md)

### `BertModeln`

Occurrences: 1

Context: ...ue.py",                 "from transformers import BertModeln\n\ncode1",                 repo,             )   ...

[View in documentation](test_tests_fetcher.py_docs.md)

### `CONSTANT`

Occurrences: 1

Context: ... f:                 f.write("from ...utils import CONSTANT\n")              expected_bert_dependencies = [  ...

[View in documentation](test_tests_fetcher.py_docs.md)

### `CaptureStdout`

Occurrences: 2

Context: ...port Repo  from transformers.testing_utils import CaptureStdout   REPO_PATH = os.path.abspath(os.path.dirname(os....

[View in documentation](test_tests_fetcher.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tests_fetcher.py_docs.md)

### `ModelTesterMixin`

Occurrences: 3

Context: ..., {cls}Model\nfrom ...test_modeling_common import ModelTesterMixin\n\ncode"             )      example_dir = tmp_dir...

[View in documentation](test_tests_fetcher.py_docs.md)

### `Path`

Occurrences: 18

Context: ...textlib import contextmanager from pathlib import Path  from git import Repo  from transformers.testing_...

[View in documentation](test_tests_fetcher.py_docs.md)

### `PreTrainedConfig`

Occurrences: 2

Context: ...      f.write("from ...configuration_utils import PreTrainedConfig\ncode")         with open(model_dir / f"modeling_...

[View in documentation](test_tests_fetcher.py_docs.md)

### `PreTrainedModel`

Occurrences: 5

Context: ...ERT_MODEL_FILE = """from ...modeling_utils import PreTrainedModel from ...utils import is_torch_available from .con...

[View in documentation](test_tests_fetcher.py_docs.md)

### `Repo`

Occurrences: 2

Context: ...manager from pathlib import Path  from git import Repo  from transformers.testing_utils import CaptureSt...

[View in documentation](test_tests_fetcher.py_docs.md)

### `T5Config`

Occurrences: 3

Context: ...:                 f.write("from .models.t5 import T5Config, T5Model\n")              model_dir = tmp_folder ...

[View in documentation](test_tests_fetcher.py_docs.md)

### `T5Model`

Occurrences: 3

Context: ...        f.write("from .models.t5 import T5Config, T5Model\n")              model_dir = tmp_folder / "src/tr...

[View in documentation](test_tests_fetcher.py_docs.md)

### `TemporaryDirectory`

Occurrences: 14

Context: ...test_checkout_commit(self):         with tempfile.TemporaryDirectory() as tmp_folder:             tmp_folder = Path(tm...

[View in documentation](test_tests_fetcher.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ... commit.hexsha   class TestFetcherTester(unittest.TestCase):     def test_checkout_commit(self):         wit...

[View in documentation](test_tests_fetcher.py_docs.md)

### `TestFetcherTester`

Occurrences: 1

Context: ...(commit_message)     return commit.hexsha   class TestFetcherTester(unittest.TestCase):     def test_checkout_commit(...

[View in documentation](test_tests_fetcher.py_docs.md)

### `all_examples`

Occurrences: 2

Context: ...o_path(tmp_folder):                 example_deps, all_examples = init_test_examples_dependencies()              ...

[View in documentation](test_tests_fetcher.py_docs.md)

### `all_test`

Occurrences: 1

Context: ...all": True}         assert parse_commit_message("[all_test] commit") == {"skip": False, "no_filter": False, ...

[View in documentation](test_tests_fetcher.py_docs.md)

### `all_tests`

Occurrences: 9

Context: ...ef test_get_all_tests_on_full_repo(self):         all_tests = get_all_tests()         assert "tests/models/al...

[View in documentation](test_tests_fetcher.py_docs.md)

### `bert_edges`

Occurrences: 2

Context: ...ers/__init__.py"} == set(init_edges)              bert_edges = [                 "src/transformers/modeling_ut...

[View in documentation](test_tests_fetcher.py_docs.md)

### `bert_file`

Occurrences: 5

Context: ...anching_point = repo.refs.main.commit             bert_file = BERT_MODELING_FILE             commit_changes(b...

[View in documentation](test_tests_fetcher.py_docs.md)

### `bert_tree`

Occurrences: 2

Context: ...create_reverse_dependency_tree()                  bert_tree = get_tree_starting_at("src/transformers/models/b...

[View in documentation](test_tests_fetcher.py_docs.md)

### `branching_point`

Occurrences: 3

Context: ...  repo = create_tmp_repo(tmp_folder)              branching_point = repo.refs.main.commit             bert_file = B...

[View in documentation](test_tests_fetcher.py_docs.md)

### `cached_file`

Occurrences: 15

Context: ...) as f:         init_lines = ["from .utils import cached_file, is_torch_available"]         init_lines.extend( ...

[View in documentation](test_tests_fetcher.py_docs.md)

### `checkout_commit`

Occurrences: 2

Context: ...402 from tests_fetcher import (  # noqa: E402     checkout_commit,     clean_code,     create_reverse_dependency_ma...

[View in documentation](test_tests_fetcher.py_docs.md)

### `class_names`

Occurrences: 4

Context: ... if models is None:         models = ["bert"]     class_names = [model[0].upper() + model[1:] for model in mode...

[View in documentation](test_tests_fetcher.py_docs.md)

### `clean_code`

Occurrences: 5

Context: ...r import (  # noqa: E402     checkout_commit,     clean_code,     create_reverse_dependency_map,     create_re...

[View in documentation](test_tests_fetcher.py_docs.md)

### `commit_changes`

Occurrences: 8

Context: ...ESTS = tests_fetcher.PATH_TO_REPO / "tests"   def commit_changes(filenames, contents, repo, commit_message="Commit...

[View in documentation](test_tests_fetcher.py_docs.md)

### `commit_message`

Occurrences: 2

Context: ..."   def commit_changes(filenames, contents, repo, commit_message="Commit"):     """     Commit new `contents` to `...

[View in documentation](test_tests_fetcher.py_docs.md)

### `config_utils_tree`

Occurrences: 2

Context: ...ls/bert/modeling_bert.py", edges)                 config_utils_tree = get_tree_starting_at("src/transformers/configur...

[View in documentation](test_tests_fetcher.py_docs.md)

### `configuration_bert`

Occurrences: 27

Context: ...del from ...utils import is_torch_available from .configuration_bert import BertConfig  class BertModel:     '''     T...

[View in documentation](test_tests_fetcher.py_docs.md)

### `configuration_utils`

Occurrences: 10

Context: ..._lines) + "\n")     with open(transformers_dir / "configuration_utils.py", "w") as f:         f.write("from .utils impo...

[View in documentation](test_tests_fetcher.py_docs.md)

### `contextlib`

Occurrences: 1

Context: ...l import sys import tempfile import unittest from contextlib import contextmanager from pathlib import Path  f...

[View in documentation](test_tests_fetcher.py_docs.md)

### `contextmanager`

Occurrences: 2

Context: ...t tempfile import unittest from contextlib import contextmanager from pathlib import Path  from git import Repo  f...

[View in documentation](test_tests_fetcher.py_docs.md)

### `create_head`

Occurrences: 2

Context: ...     repo.index.commit("Initial commit")     repo.create_head("main")     repo.head.reference = repo.refs.main ...

[View in documentation](test_tests_fetcher.py_docs.md)

### `create_reverse_dependency_map`

Occurrences: 3

Context: ...qa: E402     checkout_commit,     clean_code,     create_reverse_dependency_map,     create_reverse_dependency_tree,     diff_is_...

[View in documentation](test_tests_fetcher.py_docs.md)

### `create_reverse_dependency_tree`

Occurrences: 3

Context: ...lean_code,     create_reverse_dependency_map,     create_reverse_dependency_tree,     diff_is_docstring_only,     extract_imports,...

[View in documentation](test_tests_fetcher.py_docs.md)

### `create_tmp_repo`

Occurrences: 20

Context: ...  This is the code. It has been updated """   def create_tmp_repo(tmp_dir, models=None):     """     Creates a repo...

[View in documentation](test_tests_fetcher.py_docs.md)

### `delete_head`

Occurrences: 1

Context: ...    repo.head.reference = repo.refs.main     repo.delete_head("master")     return repo   @contextmanager def p...

[View in documentation](test_tests_fetcher.py_docs.md)

### `diff_is_docstring_only`

Occurrences: 3

Context: ...ency_map,     create_reverse_dependency_tree,     diff_is_docstring_only,     extract_imports,     get_all_tests,     get_...

[View in documentation](test_tests_fetcher.py_docs.md)

### `diff_with_last_commit`

Occurrences: 4

Context: ...nfer_tests_to_run(tmp_folder / "test-output.txt", diff_with_last_commit=True)                 with open(tmp_folder / "tes...

[View in documentation](test_tests_fetcher.py_docs.md)

### `example_deps`

Occurrences: 2

Context: ...ransformer_repo_path(tmp_folder):                 example_deps, all_examples = init_test_examples_dependencies()...

[View in documentation](test_tests_fetcher.py_docs.md)

### `example_dir`

Occurrences: 3

Context: ...port ModelTesterMixin\n\ncode"             )      example_dir = tmp_dir / "examples"     example_dir.mkdir(exis...

[View in documentation](test_tests_fetcher.py_docs.md)

### `example_tests`

Occurrences: 4

Context: ...py", BERT_MODEL_FILE_NEW_CODE, repo)              example_tests = {                 "examples/pytorch/test_pytorc...

[View in documentation](test_tests_fetcher.py_docs.md)

### `example_tests_to_run`

Occurrences: 10

Context: ...xamples_test_list.txt") as f:                     example_tests_to_run = f.read()              assert tests_to_run == "t...

[View in documentation](test_tests_fetcher.py_docs.md)

### `examples_test_list`

Occurrences: 5

Context: ... f.read()                 with open(tmp_folder / "examples_test_list.txt") as f:                     example_tests_to_...

[View in documentation](test_tests_fetcher.py_docs.md)

### `exist_ok`

Occurrences: 12

Context: ...         shutil.rmtree(tmp_dir)     tmp_dir.mkdir(exist_ok=True)     repo = Repo.init(tmp_dir)      if model...

[View in documentation](test_tests_fetcher.py_docs.md)

### `expected_bert_dependencies`

Occurrences: 6

Context: ...         create_tmp_repo(tmp_folder)              expected_bert_dependencies = [                 "src/transformers/modeling_ut...

[View in documentation](test_tests_fetcher.py_docs.md)

### `expected_bert_deps`

Occurrences: 2

Context: ... the inits and don't go down further)             expected_bert_deps = {                 "src/transformers/__init__.py...

[View in documentation](test_tests_fetcher.py_docs.md)

### `expected_bert_imports`

Occurrences: 12

Context: ...         create_tmp_repo(tmp_folder)              expected_bert_imports = [                 ("src/transformers/modeling_u...

[View in documentation](test_tests_fetcher.py_docs.md)

### `expected_bert_tree`

Occurrences: 2

Context: ...mers/configuration_utils.py", edges)              expected_bert_tree = [                 "src/transformers/models/bert...

[View in documentation](test_tests_fetcher.py_docs.md)

### `expected_config_tree`

Occurrences: 2

Context: ...sert bert_tree == expected_bert_tree              expected_config_tree = [                 "src/transformers/configurati...

[View in documentation](test_tests_fetcher.py_docs.md)

### `expected_example_dependencies`

Occurrences: 2

Context: ...         create_tmp_repo(tmp_folder)              expected_example_dependencies = ["src/transformers/models/bert/modeling_bert.py...

[View in documentation](test_tests_fetcher.py_docs.md)

### `expected_example_deps`

Occurrences: 2

Context: ...         create_tmp_repo(tmp_folder)              expected_example_deps = {                 "examples/pytorch/test_pytorc...

[View in documentation](test_tests_fetcher.py_docs.md)

### `expected_examples`

Occurrences: 2

Context: ...y",                 ],             }              expected_examples = {                 "examples/pytorch/test_pytorc...

[View in documentation](test_tests_fetcher.py_docs.md)

### `expected_init_deps`

Occurrences: 6

Context: ...irect deps (and their recursive deps)             expected_init_deps = {                 "src/transformers/utils/__ini...

[View in documentation](test_tests_fetcher.py_docs.md)

### `expected_std_out`

Occurrences: 2

Context: ... last two lines is non-deterministic.             expected_std_out = """src/transformers/models/bert/modeling_bert.p...

[View in documentation](test_tests_fetcher.py_docs.md)

### `expected_test_bert_dependencies`

Occurrences: 2

Context: ..._FILE) == expected_bert_dependencies              expected_test_bert_dependencies = [                 "tests/test_modeling_common.p...

[View in documentation](test_tests_fetcher.py_docs.md)

### `expected_tests`

Occurrences: 6

Context: ...     example_tests_to_run = f.read()              expected_tests = {                 "tests/models/bert/test_model...

[View in documentation](test_tests_fetcher.py_docs.md)

### `expected_utils_imports`

Occurrences: 2

Context: ...t.py", ["BertConfig"]),             ]             expected_utils_imports = [                 ("src/transformers/utils/hub....

[View in documentation](test_tests_fetcher.py_docs.md)

### `extract_imports`

Occurrences: 8

Context: ..._dependency_tree,     diff_is_docstring_only,     extract_imports,     get_all_tests,     get_module_dependencies, ...

[View in documentation](test_tests_fetcher.py_docs.md)

### `filter_models`

Occurrences: 1

Context: ...nfer_tests_to_run(tmp_folder / "test-output.txt", filter_models=False)                 with open(tmp_folder / "te...

[View in documentation](test_tests_fetcher.py_docs.md)

### `framework_dir`

Occurrences: 4

Context: ...xamples"     example_dir.mkdir(exist_ok=True)     framework_dir = example_dir / "pytorch"     framework_dir.mkdir...

[View in documentation](test_tests_fetcher.py_docs.md)

### `get_all_tests`

Occurrences: 3

Context: ... diff_is_docstring_only,     extract_imports,     get_all_tests,     get_module_dependencies,     get_tree_starti...

[View in documentation](test_tests_fetcher.py_docs.md)

### `get_module_dependencies`

Occurrences: 6

Context: ...only,     extract_imports,     get_all_tests,     get_module_dependencies,     get_tree_starting_at,     infer_tests_to_run...

[View in documentation](test_tests_fetcher.py_docs.md)

### `get_tree_starting_at`

Occurrences: 3

Context: ...  get_all_tests,     get_module_dependencies,     get_tree_starting_at,     infer_tests_to_run,     init_test_examples_d...

[View in documentation](test_tests_fetcher.py_docs.md)

### `glue_dir`

Occurrences: 3

Context: ...   f.write("""test_args = "run_glue.py"\n""")     glue_dir = framework_dir / "text-classification"     glue_...

[View in documentation](test_tests_fetcher.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ir / "hub.py", "w") as f:         f.write("import huggingface_hub\n\ncode")     with open(utils_dir / "imports.py",...

[View in documentation](test_tests_fetcher.py_docs.md)

### `infer_tests_to_run`

Occurrences: 7

Context: ...odule_dependencies,     get_tree_starting_at,     infer_tests_to_run,     init_test_examples_dependencies,     parse_c...

[View in documentation](test_tests_fetcher.py_docs.md)

### `init_edges`

Occurrences: 2

Context: ...e = create_reverse_dependency_tree()              init_edges = [                 "src/transformers/utils/hub.p...

[View in documentation](test_tests_fetcher.py_docs.md)

### `init_lines`

Occurrences: 3

Context: ...nsformers_dir / "__init__.py", "w") as f:         init_lines = ["from .utils import cached_file, is_torch_avai...

[View in documentation](test_tests_fetcher.py_docs.md)

### `init_test_examples_dependencies`

Occurrences: 2

Context: ...get_tree_starting_at,     infer_tests_to_run,     init_test_examples_dependencies,     parse_commit_message,     print_tree_deps_of...

[View in documentation](test_tests_fetcher.py_docs.md)

### `initial_sha`

Occurrences: 3

Context: ...   repo = create_tmp_repo(tmp_folder)             initial_sha = repo.head.commit.hexsha             new_sha = c...

[View in documentation](test_tests_fetcher.py_docs.md)

### `is_torch_available`

Occurrences: 17

Context: ...utils import PreTrainedModel from ...utils import is_torch_available from .configuration_bert import BertConfig  class...

[View in documentation](test_tests_fetcher.py_docs.md)

### `logging`

Occurrences: 3

Context: ...            (tmp_folder / "src/transformers/utils/logging.py").touch()             with open(tmp_folder / B...

[View in documentation](test_tests_fetcher.py_docs.md)

### `model_dir`

Occurrences: 13

Context: ...orts.py", "w") as f:         f.write("code")      model_dir = tmp_dir / "src" / "transformers" / "models"    ...

[View in documentation](test_tests_fetcher.py_docs.md)

### `modeling_bert`

Occurrences: 20

Context: ...ERT_MODELING_FILE = "src/transformers/models/bert/modeling_bert.py" BERT_MODEL_FILE = """from ...modeling_utils i...

[View in documentation](test_tests_fetcher.py_docs.md)

### `modeling_code`

Occurrences: 4

Context: ... / f"modeling_{model}.py", "w") as f:             modeling_code = BERT_MODEL_FILE.replace("bert", model).replace(...

[View in documentation](test_tests_fetcher.py_docs.md)

### `modeling_utils`

Occurrences: 11

Context: ...rt/modeling_bert.py" BERT_MODEL_FILE = """from ...modeling_utils import PreTrainedModel from ...utils import is_to...

[View in documentation](test_tests_fetcher.py_docs.md)

### `new_folder`

Occurrences: 2

Context: ...  @contextmanager def patch_transformer_repo_path(new_folder):     """     Temporarily patches the variables d...

[View in documentation](test_tests_fetcher.py_docs.md)

### `new_model`

Occurrences: 1

Context: ...s=models)              branch = repo.create_head("new_model")             branch.checkout()              with...

[View in documentation](test_tests_fetcher.py_docs.md)

### `new_sha`

Occurrences: 3

Context: ...initial_sha = repo.head.commit.hexsha             new_sha = commit_changes(BERT_MODELING_FILE, BERT_MODEL_F...

[View in documentation](test_tests_fetcher.py_docs.md)

### `nmore_code`

Occurrences: 1

Context: ...py",                 """test_args = "run_glue.py"\nmore_code""",                 repo,             )          ...

[View in documentation](test_tests_fetcher.py_docs.md)

### `no_filter`

Occurrences: 14

Context: ...mmit_message("Normal commit") == {"skip": False, "no_filter": False, "test_all": False}          assert parse...

[View in documentation](test_tests_fetcher.py_docs.md)

### `old_repo_path`

Occurrences: 2

Context: ...se a different location for the repo.     """     old_repo_path = tests_fetcher.PATH_TO_REPO     tests_fetcher.PA...

[View in documentation](test_tests_fetcher.py_docs.md)

### `parse_commit_message`

Occurrences: 14

Context: ..._to_run,     init_test_examples_dependencies,     parse_commit_message,     print_tree_deps_of, )   BERT_MODELING_FILE =...

[View in documentation](test_tests_fetcher.py_docs.md)

### `patch_transformer_repo_path`

Occurrences: 25

Context: ...d("master")     return repo   @contextmanager def patch_transformer_repo_path(new_folder):     """     Temporarily patches the ...

[View in documentation](test_tests_fetcher.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...ittest from contextlib import contextmanager from pathlib import Path  from git import Repo  from transform...

[View in documentation](test_tests_fetcher.py_docs.md)

### `print_tree_deps_of`

Occurrences: 3

Context: ...mples_dependencies,     parse_commit_message,     print_tree_deps_of, )   BERT_MODELING_FILE = "src/transformers/model...

[View in documentation](test_tests_fetcher.py_docs.md)

### `relative_to`

Occurrences: 1

Context: ...pected_example_deps                 assert {str(f.relative_to(tmp_folder)) for f in all_examples} == expected_e...

[View in documentation](test_tests_fetcher.py_docs.md)

### `repo_utils`

Occurrences: 2

Context: ...s/models/bert" in all_tests         assert "tests/repo_utils" in all_tests         assert "tests/test_pipeline...

[View in documentation](test_tests_fetcher.py_docs.md)

### `reverse_map`

Occurrences: 6

Context: ...ransformer_repo_path(tmp_folder):                 reverse_map = create_reverse_dependency_map()              # ...

[View in documentation](test_tests_fetcher.py_docs.md)

### `run_glue`

Occurrences: 11

Context: ...s.py", "w") as f:         f.write("""test_args = "run_glue.py"\n""")     glue_dir = framework_dir / "text-cl...

[View in documentation](test_tests_fetcher.py_docs.md)

### `shutil`

Occurrences: 2

Context: ... limitations under the License.  import os import shutil import sys import tempfile import unittest from c...

[View in documentation](test_tests_fetcher.py_docs.md)

### `skip_ci`

Occurrences: 1

Context: ...ll": False}         assert parse_commit_message("[skip_ci] commit") == {"skip": True, "no_filter": False, "...

[View in documentation](test_tests_fetcher.py_docs.md)

### `tempfile`

Occurrences: 15

Context: ...cense.  import os import shutil import sys import tempfile import unittest from contextlib import contextman...

[View in documentation](test_tests_fetcher.py_docs.md)

### `test_all`

Occurrences: 13

Context: ... commit") == {"skip": False, "no_filter": False, "test_all": False}          assert parse_commit_message("[s...

[View in documentation](test_tests_fetcher.py_docs.md)

### `test_args`

Occurrences: 2

Context: ...torch_examples.py", "w") as f:         f.write("""test_args = "run_glue.py"\n""")     glue_dir = framework_di...

[View in documentation](test_tests_fetcher.py_docs.md)

### `test_bert_edges`

Occurrences: 2

Context: ...odeling_bert.py"} == set(bert_edges)              test_bert_edges = [                 "tests/test_modeling_common.p...

[View in documentation](test_tests_fetcher.py_docs.md)

### `test_checkout_commit`

Occurrences: 1

Context: ...ass TestFetcherTester(unittest.TestCase):     def test_checkout_commit(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_tests_fetcher.py_docs.md)

### `test_clean_code`

Occurrences: 1

Context: ....read() == BERT_MODEL_FILE_NEW_DOCSTRING      def test_clean_code(self):         # Clean code removes all strings i...

[View in documentation](test_tests_fetcher.py_docs.md)

### `test_create_reverse_dependency_map`

Occurrences: 1

Context: ... f in all_examples} == expected_examples      def test_create_reverse_dependency_map(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_tests_fetcher.py_docs.md)

### `test_create_reverse_dependency_tree`

Occurrences: 1

Context: ...d_example_dependencies                 )      def test_create_reverse_dependency_tree(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_tests_fetcher.py_docs.md)

### `test_diff_is_docstring_only`

Occurrences: 1

Context: .../test_tests_fetcher.py" not in all_tests      def test_diff_is_docstring_only(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_tests_fetcher.py_docs.md)

### `test_dir`

Occurrences: 8

Context: ...rt", cls)             f.write(modeling_code)      test_dir = tmp_dir / "tests"     test_dir.mkdir(exist_ok=T...

[View in documentation](test_tests_fetcher.py_docs.md)

### `test_extract_imports_absolute`

Occurrences: 1

Context: ..._MODELING_FILE) == expected_bert_imports      def test_extract_imports_absolute(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_tests_fetcher.py_docs.md)

### `test_extract_imports_relative`

Occurrences: 1

Context: ...g_only(repo, branching_point, bert_file)      def test_extract_imports_relative(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_tests_fetcher.py_docs.md)

### `test_get_all_tests`

Occurrences: 1

Context: ...inline comment\ncode") == "code  \ncode"      def test_get_all_tests(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_tests_fetcher.py_docs.md)

### `test_get_all_tests_on_full_repo`

Occurrences: 1

Context: .../bert", "tests/test_modeling_common.py"]      def test_get_all_tests_on_full_repo(self):         all_tests = get_all_tests()       ...

[View in documentation](test_tests_fetcher.py_docs.md)

### `test_get_module_dependencies`

Occurrences: 1

Context: ..._MODELING_FILE) == expected_bert_imports      def test_get_module_dependencies(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_tests_fetcher.py_docs.md)

### `test_get_tree_starting_at`

Occurrences: 1

Context: ...deling_bert.py"} == set(test_bert_edges)      def test_get_tree_starting_at(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_tests_fetcher.py_docs.md)

### `test_infer_tests_to_run`

Occurrences: 1

Context: ...skip("Broken for now TODO @ArthurZucker")     def test_infer_tests_to_run(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_tests_fetcher.py_docs.md)

### `test_infer_tests_to_run_with_examples_modifs`

Occurrences: 1

Context: ...skip("Broken for now TODO @ArthurZucker")     def test_infer_tests_to_run_with_examples_modifs(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_tests_fetcher.py_docs.md)

### `test_infer_tests_to_run_with_test_modifs`

Occurrences: 1

Context: ...skip("Broken for now TODO @ArthurZucker")     def test_infer_tests_to_run_with_test_modifs(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_tests_fetcher.py_docs.md)

### `test_init_test_examples_dependencies`

Occurrences: 1

Context: ...n [expected_std_out, expected_std_out_2]      def test_init_test_examples_dependencies(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_tests_fetcher.py_docs.md)

### `test_model_dir`

Occurrences: 4

Context: ...r model, cls in zip(models, class_names):         test_model_dir = test_dir / "models" / model         test_model_...

[View in documentation](test_tests_fetcher.py_docs.md)

### `test_modeling_`

Occurrences: 2

Context: ...py").touch()         with open(test_model_dir / f"test_modeling_{model}.py", "w") as f:             f.write(      ...

[View in documentation](test_tests_fetcher.py_docs.md)

### `test_modeling_albert`

Occurrences: 1

Context: ... in all_tests         assert "tests/models/albert/test_modeling_albert.py" not in all_tests         assert "tests/repo_u...

[View in documentation](test_tests_fetcher.py_docs.md)

### `test_modeling_bert`

Occurrences: 16

Context: ...       get_module_dependencies("tests/models/bert/test_modeling_bert.py")                     == expected_test_bert_de...

[View in documentation](test_tests_fetcher.py_docs.md)

### `test_modeling_common`

Occurrences: 10

Context: ...ir.mkdir(exist_ok=True)     with open(test_dir / "test_modeling_common.py", "w") as f:         f.write("from transformer...

[View in documentation](test_tests_fetcher.py_docs.md)

### `test_parse_commit_message`

Occurrences: 1

Context: ...amples/pytorch/test_pytorch_examples.py"      def test_parse_commit_message(self):         assert parse_commit_message("Norma...

[View in documentation](test_tests_fetcher.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...ts/repo_utils" in all_tests         assert "tests/test_pipeline_mixin.py" in all_tests         assert "tests/models" no...

[View in documentation](test_tests_fetcher.py_docs.md)

### `test_print_tree_deps_of`

Occurrences: 1

Context: ...= [set(v) for v in expected_config_tree]      def test_print_tree_deps_of(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_tests_fetcher.py_docs.md)

### `test_pytorch_examples`

Occurrences: 12

Context: ...dir(exist_ok=True)     with open(framework_dir / "test_pytorch_examples.py", "w") as f:         f.write("""test_args = "r...

[View in documentation](test_tests_fetcher.py_docs.md)

### `test_tests_fetcher`

Occurrences: 1

Context: ...not in all_tests         assert "tests/repo_utils/test_tests_fetcher.py" not in all_tests      def test_diff_is_docstr...

[View in documentation](test_tests_fetcher.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ort Path  from git import Repo  from transformers.testing_utils import CaptureStdout   REPO_PATH = os.path.abspat...

[View in documentation](test_tests_fetcher.py_docs.md)

### `tests_fetcher`

Occurrences: 18

Context: ....append(os.path.join(REPO_PATH, "utils"))  import tests_fetcher  # noqa: E402 from tests_fetcher import (  # noqa...

[View in documentation](test_tests_fetcher.py_docs.md)

### `tests_to_run`

Occurrences: 8

Context: ...er / "test-output.txt") as f:                     tests_to_run = f.read()                 with open(tmp_folder /...

[View in documentation](test_tests_fetcher.py_docs.md)

### `tmp_dir`

Occurrences: 13

Context: ...de. It has been updated """   def create_tmp_repo(tmp_dir, models=None):     """     Creates a repository i...

[View in documentation](test_tests_fetcher.py_docs.md)

### `tmp_folder`

Occurrences: 114

Context: ...f):         with tempfile.TemporaryDirectory() as tmp_folder:             tmp_folder = Path(tmp_folder)       ...

[View in documentation](test_tests_fetcher.py_docs.md)

### `transformers`

Occurrences: 105

Context: ...m pathlib import Path  from git import Repo  from transformers.testing_utils import CaptureStdout   REPO_PATH = ...

[View in documentation](test_tests_fetcher.py_docs.md)

### `transformers.modeling_utils`

Occurrences: 1

Context: ...ling_common.py", "w") as f:         f.write("from transformers.modeling_utils import PreTrainedModel\ncode")      for model, cl...

[View in documentation](test_tests_fetcher.py_docs.md)

### `transformers.models.bert.configuration_bert`

Occurrences: 2

Context: ...tils import cached_file, is_torch_available\nfrom transformers.models.bert.configuration_bert import BertConfig\n"                 )           ...

[View in documentation](test_tests_fetcher.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...m pathlib import Path  from git import Repo  from transformers.testing_utils import CaptureStdout   REPO_PATH = os.path.abspat...

[View in documentation](test_tests_fetcher.py_docs.md)

### `transformers.utils`

Occurrences: 3

Context: ...               f.write(                     "from transformers.utils import cached_file, is_torch_available\nfrom tran...

[View in documentation](test_tests_fetcher.py_docs.md)

### `transformers_dir`

Occurrences: 5

Context: ...[0].upper() + model[1:] for model in models]      transformers_dir = tmp_dir / "src" / "transformers"     transforme...

[View in documentation](test_tests_fetcher.py_docs.md)

### `unittest`

Occurrences: 5

Context: ...s import shutil import sys import tempfile import unittest from contextlib import contextmanager from pathli...

[View in documentation](test_tests_fetcher.py_docs.md)

### `utils_dir`

Occurrences: 5

Context: ...te("from .utils import cached_file\n\ncode")      utils_dir = tmp_dir / "src" / "transformers" / "utils"     ...

[View in documentation](test_tests_fetcher.py_docs.md)

### `working_dir`

Occurrences: 1

Context: ...    contents = [contents]      folder = Path(repo.working_dir)     for filename, content in zip(filenames, cont...

[View in documentation](test_tests_fetcher.py_docs.md)

