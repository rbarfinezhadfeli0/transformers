# Keywords: test_import_structure.py

**File**: `tests/utils/test_import_structure.py`
**Keywords extracted**: 65

---

## Keyword Index

### `AlbertConfig`

Occurrences: 2

Context: ...          frozenset(): {"configuration_albert": {"AlbertConfig"}},                     frozenset({"torch"}): {  ...

[View in documentation](test_import_structure.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...rt os import unittest from collections.abc import Callable from pathlib import Path  import pytest  from tra...

[View in documentation](test_import_structure.py_docs.md)

### `DetaConfig`

Occurrences: 2

Context: ...            frozenset(): {"configuration_deta": {"DetaConfig"}},                         frozenset({"vision"})...

[View in documentation](test_import_structure.py_docs.md)

### `DetaForObjectDetection`

Occurrences: 2

Context: ... {                             "modeling_deta": {"DetaForObjectDetection", "DetaModel", "DetaPreTrainedModel"}            ...

[View in documentation](test_import_structure.py_docs.md)

### `DetaImageProcessor`

Occurrences: 2

Context: ...rozenset({"vision"}): {"image_processing_deta": {"DetaImageProcessor"}},                     },                 },    ...

[View in documentation](test_import_structure.py_docs.md)

### `DetaModel`

Occurrences: 2

Context: ...     "modeling_deta": {"DetaForObjectDetection", "DetaModel", "DetaPreTrainedModel"}                         ...

[View in documentation](test_import_structure.py_docs.md)

### `DetaPreTrainedModel`

Occurrences: 2

Context: ...g_deta": {"DetaForObjectDetection", "DetaModel", "DetaPreTrainedModel"}                         },                     ...

[View in documentation](test_import_structure.py_docs.md)

### `DummyConfig`

Occurrences: 2

Context: ...{                 frozenset(): {"dummy_config": {"DummyConfig"}},                 "albert": {                  ...

[View in documentation](test_import_structure.py_docs.md)

### `DummyObject`

Occurrences: 2

Context: ... {             frozenset(): {"dummy_non_model": {"DummyObject"}},             "models": {                 froze...

[View in documentation](test_import_structure.py_docs.md)

### `LlamaConfig`

Occurrences: 2

Context: ...           frozenset(): {"configuration_llama": {"LlamaConfig"}},                     frozenset({"torch"}): {  ...

[View in documentation](test_import_structure.py_docs.md)

### `Path`

Occurrences: 3

Context: ...llections.abc import Callable from pathlib import Path  import pytest  from transformers.utils.import_ut...

[View in documentation](test_import_structure.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...p("\"', "))   class TestImportStructures(unittest.TestCase):     base_transformers_path = Path(__file__).par...

[View in documentation](test_import_structure.py_docs.md)

### `TestImportStructures`

Occurrences: 1

Context: ...(lines[__all__line_index].strip("\"', "))   class TestImportStructures(unittest.TestCase):     base_transformers_path = ...

[View in documentation](test_import_structure.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...f _all is None:                             raise ValueError(f"{module} doesn't have __all__ defined.")       ...

[View in documentation](test_import_structure.py_docs.md)

### `VersionComparison`

Occurrences: 4

Context: ...mers.utils.import_utils import (     Backend,     VersionComparison,     define_import_structure,     spread_import_s...

[View in documentation](test_import_structure.py_docs.md)

### `backend_agnostic_import_structure`

Occurrences: 5

Context: ...(self.models_path / architecture)                 backend_agnostic_import_structure = {}                 for module_object_mapping in...

[View in documentation](test_import_structure.py_docs.md)

### `base_transformers_path`

Occurrences: 2

Context: ...lass TestImportStructures(unittest.TestCase):     base_transformers_path = Path(__file__).parent.parent.parent     models_...

[View in documentation](test_import_structure.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...import os import unittest from collections.abc import Callable from pathlib import Path  import ...

[View in documentation](test_import_structure.py_docs.md)

### `configuration_albert`

Occurrences: 2

Context: ...   "albert": {                     frozenset(): {"configuration_albert": {"AlbertConfig"}},                     frozense...

[View in documentation](test_import_structure.py_docs.md)

### `configuration_deta`

Occurrences: 2

Context: ...        },                         frozenset(): {"configuration_deta": {"DetaConfig"}},                         frozen...

[View in documentation](test_import_structure.py_docs.md)

### `configuration_llama`

Occurrences: 2

Context: ...    "llama": {                     frozenset(): {"configuration_llama": {"LlamaConfig"}},                     frozenset...

[View in documentation](test_import_structure.py_docs.md)

### `configuration_transfo_xl`

Occurrences: 2

Context: ...      frozenset(): {                             "configuration_transfo_xl": {"TransfoXLConfig"},                           ...

[View in documentation](test_import_structure.py_docs.md)

### `define_import_structure`

Occurrences: 4

Context: ... import (     Backend,     VersionComparison,     define_import_structure,     spread_import_structure, )   import_structur...

[View in documentation](test_import_structure.py_docs.md)

### `dummy_config`

Occurrences: 2

Context: ...       "models": {                 frozenset(): {"dummy_config": {"DummyConfig"}},                 "albert": {  ...

[View in documentation](test_import_structure.py_docs.md)

### `dummy_non_model`

Occurrences: 2

Context: ...l_import_structure = {             frozenset(): {"dummy_non_model": {"DummyObject"}},             "models": {      ...

[View in documentation](test_import_structure.py_docs.md)

### `error_message`

Occurrences: 2

Context: ... have __all__ defined.")                          error_message = (                             f"self.models_pat...

[View in documentation](test_import_structure.py_docs.md)

### `failing_export`

Occurrences: 1

Context: ...ozenset({"random_item_that_should_not_exist"}): {"failing_export": {"A0"}},             frozenset({"torch"}): {   ...

[View in documentation](test_import_structure.py_docs.md)

### `fetch__all__`

Occurrences: 2

Context: ...Path(__file__).parent / "import_structures"   def fetch__all__(file_content):     """     Returns the content of...

[View in documentation](test_import_structure.py_docs.md)

### `file_content`

Occurrences: 2

Context: ...).parent / "import_structures"   def fetch__all__(file_content):     """     Returns the content of the __all__ ...

[View in documentation](test_import_structure.py_docs.md)

### `from_string`

Occurrences: 1

Context: ...name == package_name     assert VersionComparison.from_string(backend.version_comparison) == version_comparison...

[View in documentation](test_import_structure.py_docs.md)

### `ground_truth_spread_import_structure`

Occurrences: 2

Context: ...             },             },         }          ground_truth_spread_import_structure = {             frozenset(): {                 "d...

[View in documentation](test_import_structure.py_docs.md)

### `image_processing_deta`

Occurrences: 2

Context: ...                         frozenset({"vision"}): {"image_processing_deta": {"DetaImageProcessor"}},                     },...

[View in documentation](test_import_structure.py_docs.md)

### `import_structure`

Occurrences: 8

Context: ...ls_path))      def test_definition(self):         import_structure = define_import_structure(import_structures)     ...

[View in documentation](test_import_structure.py_docs.md)

### `import_structure_raw_register`

Occurrences: 2

Context: ...] = {             frozenset(): {                 "import_structure_raw_register": {"A0", "A4", "a0"},                 "import_str...

[View in documentation](test_import_structure.py_docs.md)

### `import_structure_raw_register_with_versions`

Occurrences: 7

Context: ...      },             frozenset({"torch>=2.5"}): {"import_structure_raw_register_with_versions": {"D0", "d0"}},             frozenset({"torch>2....

[View in documentation](test_import_structure.py_docs.md)

### `import_structure_register_with_comments`

Occurrences: 2

Context: ...w_register": {"A0", "A4", "a0"},                 "import_structure_register_with_comments": {"B0", "b0"},             },             frozen...

[View in documentation](test_import_structure.py_docs.md)

### `import_structure_register_with_duplicates`

Occurrences: 1

Context: ..., "A2", "A3", "a1", "a2", "a3"},                 "import_structure_register_with_duplicates": {"C0", "C1", "C2", "C3", "c0", "c1", "c2", "c3"...

[View in documentation](test_import_structure.py_docs.md)

### `import_structures`

Occurrences: 3

Context: ...mport_structure,     spread_import_structure, )   import_structures = Path(__file__).parent / "import_structures"   d...

[View in documentation](test_import_structure.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...port Path  import pytest  from transformers.utils.import_utils import (     Backend,     VersionComparison,     ...

[View in documentation](test_import_structure.py_docs.md)

### `initial_import_structure`

Occurrences: 2

Context: ...cated.transfo_xl.{frozensets}         """         initial_import_structure = {             frozenset(): {"dummy_non_model": ...

[View in documentation](test_import_structure.py_docs.md)

### `line_index`

Occurrences: 3

Context: ... """     lines = file_content.split("\n")     for line_index in range(len(lines)):         line = lines[line_i...

[View in documentation](test_import_structure.py_docs.md)

### `modeling_albert`

Occurrences: 2

Context: ... frozenset({"torch"}): {                         "modeling_albert": {                             "AlbertForMaskedL...

[View in documentation](test_import_structure.py_docs.md)

### `modeling_deta`

Occurrences: 2

Context: ...zenset({"torch"}): {                             "modeling_deta": {"DetaForObjectDetection", "DetaModel", "DetaPr...

[View in documentation](test_import_structure.py_docs.md)

### `modeling_llama`

Occurrences: 2

Context: ... frozenset({"torch"}): {                         "modeling_llama": {                             "LlamaForCausalLM...

[View in documentation](test_import_structure.py_docs.md)

### `modeling_transfo_xl`

Occurrences: 2

Context: ...zenset({"torch"}): {                             "modeling_transfo_xl": {                                 "TransfoXLMod...

[View in documentation](test_import_structure.py_docs.md)

### `models_import_structure`

Occurrences: 1

Context: ...mers_path / "src" / "transformers" / "models"     models_import_structure = spread_import_structure(define_import_structure...

[View in documentation](test_import_structure.py_docs.md)

### `models_path`

Occurrences: 7

Context: ...rs_path = Path(__file__).parent.parent.parent     models_path = base_transformers_path / "src" / "transformers"...

[View in documentation](test_import_structure.py_docs.md)

### `module_object_mapping`

Occurrences: 2

Context: ...gnostic_import_structure = {}                 for module_object_mapping in import_structure.values():                    ...

[View in documentation](test_import_structure.py_docs.md)

### `newly_spread_import_structure`

Occurrences: 2

Context: ...eta": {"DetaImageProcessor"}},         }          newly_spread_import_structure = spread_import_structure(initial_import_structur...

[View in documentation](test_import_structure.py_docs.md)

### `package_name`

Occurrences: 4

Context: ...ructure)   @pytest.mark.parametrize(     "backend,package_name,version_comparison,version",     [         pytest...

[View in documentation](test_import_structure.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...nittest from collections.abc import Callable from pathlib import Path  import pytest  from transformers.uti...

[View in documentation](test_import_structure.py_docs.md)

### `pytest`

Occurrences: 4

Context: ... import Callable from pathlib import Path  import pytest  from transformers.utils.import_utils import (   ...

[View in documentation](test_import_structure.py_docs.md)

### `random_item_that_should_not_exist`

Occurrences: 1

Context: ...0", "b0"},             },             frozenset({"random_item_that_should_not_exist"}): {"failing_export": {"A0"}},             froze...

[View in documentation](test_import_structure.py_docs.md)

### `spread_import_structure`

Occurrences: 3

Context: ...rsionComparison,     define_import_structure,     spread_import_structure, )   import_structures = Path(__file__).parent / ...

[View in documentation](test_import_structure.py_docs.md)

### `structures`

Occurrences: 1

Context: ...o test that varying levels of depth across import structures are         respected.          In this instance,...

[View in documentation](test_import_structure.py_docs.md)

### `test_backend_specification`

Occurrences: 1

Context: ...onComparison.EQUAL.value, "0.19.1"),     ], ) def test_backend_specification(backend: Backend, package_name: str, version_comp...

[View in documentation](test_import_structure.py_docs.md)

### `test_definition`

Occurrences: 1

Context: ...re(define_import_structure(models_path))      def test_definition(self):         import_structure = define_import_s...

[View in documentation](test_import_structure.py_docs.md)

### `test_import_spread`

Occurrences: 1

Context: ...jects), sorted(_all), msg=error_message)      def test_import_spread(self):         """         This test is specifica...

[View in documentation](test_import_structure.py_docs.md)

### `test_transformers_specific_model_import`

Occurrences: 1

Context: ...s, import_structure[_frozenset][module])      def test_transformers_specific_model_import(self):         """         This test ensures that...

[View in documentation](test_import_structure.py_docs.md)

### `tokenization_transfo_xl`

Occurrences: 2

Context: ...{"TransfoXLConfig"},                             "tokenization_transfo_xl": {"TransfoXLCorpus", "TransfoXLTokenizer"},     ...

[View in documentation](test_import_structure.py_docs.md)

### `transfo_xl`

Occurrences: 5

Context: ...s.albert.{frozensets}         - models.deprecated.transfo_xl.{frozensets}         """         initial_import_s...

[View in documentation](test_import_structure.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ...ble from pathlib import Path  import pytest  from transformers.utils.import_utils import (     Backend,     VersionComparison,     ...

[View in documentation](test_import_structure.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...import os import unittest from collections.abc import Callable from pathlib...

[View in documentation](test_import_structure.py_docs.md)

### `valid_frozensets`

Occurrences: 5

Context: ...efine_import_structure(import_structures)         valid_frozensets: dict[frozenset | frozenset[str], dict[str, set[s...

[View in documentation](test_import_structure.py_docs.md)

### `version_comparison`

Occurrences: 4

Context: ...ytest.mark.parametrize(     "backend,package_name,version_comparison,version",     [         pytest.param(Backend("tor...

[View in documentation](test_import_structure.py_docs.md)

