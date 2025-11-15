# Keywords: add_new_model_like.py

**File**: `src/transformers/cli/add_new_model_like.py`
**Keywords extracted**: 176

---

## Keyword Index

### `Annotated`

Occurrences: 2

Context: ... date from pathlib import Path from typing import Annotated, Any, Optional, Union  import typer  from ..model...

[View in documentation](add_new_model_like.py_docs.md)

### `AssignTarget`

Occurrences: 1

Context: ...ntLine(                 body=[m.Assign(targets=[m.AssignTarget(target=m.Name())])]             )             if ...

[View in documentation](add_new_model_like.py_docs.md)

### `CONFIG_MAPPING_NAMES`

Occurrences: 5

Context: ...per  from ..models.auto.configuration_auto import CONFIG_MAPPING_NAMES, MODEL_NAMES_MAPPING from ..models.auto.feature_e...

[View in documentation](add_new_model_like.py_docs.md)

### `CSTVisitor`

Occurrences: 2

Context: ...:     import libcst as cst     from libcst import CSTVisitor     from libcst import matchers as m      class C...

[View in documentation](add_new_model_like.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...ocess import textwrap from collections.abc import Callable from datetime import date from pathlib import Pat...

[View in documentation](add_new_model_like.py_docs.md)

### `ClassDef`

Occurrences: 2

Context: ...False          def visit_ClassDef(self, node: cst.ClassDef) -> None:             """Record class names. We a...

[View in documentation](add_new_model_like.py_docs.md)

### `ClassFinder`

Occurrences: 2

Context: ...r     from libcst import matchers as m      class ClassFinder(CSTVisitor):         """         A visitor to fin...

[View in documentation](add_new_model_like.py_docs.md)

### `FEATURE_EXTRACTOR_MAPPING_NAMES`

Occurrences: 2

Context: ...from ..models.auto.feature_extraction_auto import FEATURE_EXTRACTOR_MAPPING_NAMES from ..models.auto.image_processing_auto import I...

[View in documentation](add_new_model_like.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# Copyright 2021 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](add_new_model_like.py_docs.md)

### `IMAGE_PROCESSOR_MAPPING_NAMES`

Occurrences: 2

Context: ...S from ..models.auto.image_processing_auto import IMAGE_PROCESSOR_MAPPING_NAMES from ..models.auto.processing_auto import PROCESS...

[View in documentation](add_new_model_like.py_docs.md)

### `ModEl`

Occurrences: 1

Context: ...me you would like to appear in the doc (e.g. `NeW ModEl`)? ",         default_value="".join(x.title() for...

[View in documentation](add_new_model_like.py_docs.md)

### `ModelInfos`

Occurrences: 12

Context: ...t_image_processor,     )   ### Core logic   class ModelInfos:     """     Retrieve the basic information about...

[View in documentation](add_new_model_like.py_docs.md)

### `OrderedDict`

Occurrences: 2

Context: ..."),\n',         add_after="CONFIG_MAPPING_NAMES = OrderedDict[str, str](\n    [\n        # Add configs here\n",...

[View in documentation](add_new_model_like.py_docs.md)

### `PROCESSOR_MAPPING_NAMES`

Occurrences: 2

Context: ...G_NAMES from ..models.auto.processing_auto import PROCESSOR_MAPPING_NAMES from ..models.auto.tokenization_auto import TOKEN...

[View in documentation](add_new_model_like.py_docs.md)

### `Path`

Occurrences: 9

Context: ...ble from datetime import date from pathlib import Path from typing import Annotated, Any, Optional, Unio...

[View in documentation](add_new_model_like.py_docs.md)

### `PathLike`

Occurrences: 2

Context: ... def add_content_to_file(file_name: Union[str, os.PathLike], new_content: str, add_after: str):     """     ...

[View in documentation](add_new_model_like.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 1

Context: ...            None if self.fast_tokenizer_class == "PreTrainedTokenizerFast" else self.fast_tokenizer_class             )    ...

[View in documentation](add_new_model_like.py_docs.md)

### `SimpleStatementLine`

Occurrences: 2

Context: ...    def visit_SimpleStatementLine(self, node: cst.SimpleStatementLine):             """Record all public classes inside...

[View in documentation](add_new_model_like.py_docs.md)

### `TOKENIZER_MAPPING_NAMES`

Occurrences: 3

Context: ...NAMES from ..models.auto.tokenization_auto import TOKENIZER_MAPPING_NAMES from ..models.auto.video_processing_auto import V...

[View in documentation](add_new_model_like.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 3

Context: ...p.dedent(         f"""         from typing import TYPE_CHECKING          from ...utils import _LazyModule        ...

[View in documentation](add_new_model_like.py_docs.md)

### `VIDEO_PROCESSOR_MAPPING_NAMES`

Occurrences: 2

Context: ...S from ..models.auto.video_processing_auto import VIDEO_PROCESSOR_MAPPING_NAMES from ..utils import is_libcst_available from .add...

[View in documentation](add_new_model_like.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...me not in CONFIG_MAPPING_NAMES:             raise ValueError(f"{lowercase_name} is not a valid model name")   ...

[View in documentation](add_new_model_like.py_docs.md)

### `_LazyModule`

Occurrences: 2

Context: ...mport TYPE_CHECKING          from ...utils import _LazyModule         from ...utils.import_utils import define_...

[View in documentation](add_new_model_like.py_docs.md)

### `__init__`

Occurrences: 9

Context: ...sses in a python module.         """          def __init__(self):             self.classes: list = []       ...

[View in documentation](add_new_model_like.py_docs.md)

### `_add_new_model_like_internal`

Occurrences: 2

Context: ...st_image_processor,     ) = get_user_input()      _add_new_model_like_internal(         repo_path=Path(repo_path) if repo_path i...

[View in documentation](add_new_model_like.py_docs.md)

### `add_after`

Occurrences: 9

Context: ..._name: Union[str, os.PathLike], new_content: str, add_after: str):     """     A utility to add some content ...

[View in documentation](add_new_model_like.py_docs.md)

### `add_content_to_file`

Occurrences: 6

Context: ...APPING_NAMES.get(self.lowercase_name, None)   def add_content_to_file(file_name: Union[str, os.PathLike], new_content: ...

[View in documentation](add_new_model_like.py_docs.md)

### `add_fast_image_processor`

Occurrences: 7

Context: ...MES from ..utils import is_libcst_available from .add_fast_image_processor import add_fast_image_processor   # We protect th...

[View in documentation](add_new_model_like.py_docs.md)

### `add_fast_tokenizer`

Occurrences: 3

Context: ...sor classes as well     add_tokenizer = False     add_fast_tokenizer = False     add_image_processor = False     add_f...

[View in documentation](add_new_model_like.py_docs.md)

### `add_feature_extractor`

Occurrences: 3

Context: ...essor = False     add_video_processor = False     add_feature_extractor = False     add_processor = False     if old_mode...

[View in documentation](add_new_model_like.py_docs.md)

### `add_image_processor`

Occurrences: 4

Context: ...enizer = False     add_fast_tokenizer = False     add_image_processor = False     add_fast_image_processor = False     ...

[View in documentation](add_new_model_like.py_docs.md)

### `add_model_to_auto_mappings`

Occurrences: 2

Context: ..."utf-8") as f:         f.write(new_content)   def add_model_to_auto_mappings(     repo_path: Path,     old_model_infos: ModelI...

[View in documentation](add_new_model_like.py_docs.md)

### `add_new_model_like`

Occurrences: 1

Context: ...r the License. """.lstrip()  ### Entrypoint   def add_new_model_like(     repo_path: Annotated[         Optional[str],...

[View in documentation](add_new_model_like.py_docs.md)

### `add_processor`

Occurrences: 3

Context: ...sor = False     add_feature_extractor = False     add_processor = False     if old_model_infos.tokenizer_class is...

[View in documentation](add_new_model_like.py_docs.md)

### `add_tokenizer`

Occurrences: 3

Context: ...t to add individual processor classes as well     add_tokenizer = False     add_fast_tokenizer = False     add_im...

[View in documentation](add_new_model_like.py_docs.md)

### `add_video_processor`

Occurrences: 3

Context: ... = False     add_fast_image_processor = False     add_video_processor = False     add_feature_extractor = False     add...

[View in documentation](add_new_model_like.py_docs.md)

### `added_note`

Occurrences: 2

Context: ...t the model will have in the library.     """     added_note = (         "\n\n⚠️ Note that this file is in Mar...

[View in documentation](add_new_model_like.py_docs.md)

### `all_bodies`

Occurrences: 3

Context: ...y subclassing each class     all_imports = ""     all_bodies = ""     all_public_classes = []     for filename...

[View in documentation](add_new_model_like.py_docs.md)

### `all_classes`

Occurrences: 3

Context: ...            The new cased model name.     """     all_classes, public_classes = find_all_classes_from_file(modu...

[View in documentation](add_new_model_like.py_docs.md)

### `all_imports`

Occurrences: 3

Context: ...iginal (old) model, by subclassing each class     all_imports = ""     all_bodies = ""     all_public_classes =...

[View in documentation](add_new_model_like.py_docs.md)

### `all_public_classes`

Occurrences: 6

Context: ...lass     all_imports = ""     all_bodies = ""     all_public_classes = []     for filename, to_add in filenames_to_add...

[View in documentation](add_new_model_like.py_docs.md)

### `all_statement`

Occurrences: 2

Context: ...ss}," for public_class in all_public_classes)     all_statement = textwrap.dedent(         f"""          __all__ ...

[View in documentation](add_new_model_like.py_docs.md)

### `assigned_variable`

Occurrences: 2

Context: ...mple_top_level_assign_structure):                 assigned_variable = node.body[0].targets[0].target.value           ...

[View in documentation](add_new_model_like.py_docs.md)

### `camelcase_name`

Occurrences: 4

Context: ...G_MAPPING_NAMES[self.lowercase_name]         self.camelcase_name = self.config_class.replace("Config", "")        ...

[View in documentation](add_new_model_like.py_docs.md)

### `check_doc_toc`

Occurrences: 1

Context: ...  )     subprocess.run(         ["python", "utils/check_doc_toc.py", "--fix_and_overwrite"], cwd=repo_path, stdou...

[View in documentation](add_new_model_like.py_docs.md)

### `class_doc`

Occurrences: 2

Context: ...forward"         doc_for_classes.append(doc)      class_doc = "\n\n".join(doc_for_classes)      return copyri...

[View in documentation](add_new_model_like.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... import re import subprocess import textwrap from collections.abc import Callable from datetime import date from pa...

[View in documentation](add_new_model_like.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...L_NAMES_MAPPING[self.lowercase_name]         self.config_class = CONFIG_MAPPING_NAMES[self.lowercase_name]      ...

[View in documentation](add_new_model_like.py_docs.md)

### `configuration_auto`

Occurrences: 3

Context: ...Optional, Union  import typer  from ..models.auto.configuration_auto import CONFIG_MAPPING_NAMES, MODEL_NAMES_MAPPING ...

[View in documentation](add_new_model_like.py_docs.md)

### `configuration_xxx`

Occurrences: 5

Context: ...r not. For example, [(`modeling_xxx.px`, True), (`configuration_xxx.py`, True), (`tokenization_xxx.py`, False),...]  ...

[View in documentation](add_new_model_like.py_docs.md)

### `convert_to`

Occurrences: 12

Context: ...str,     default_value: Optional[str] = None,     convert_to: Optional[Callable] = None,     fallback_message:...

[View in documentation](add_new_model_like.py_docs.md)

### `convert_to_bool`

Occurrences: 9

Context: ... print(fallback_message)      return answer   def convert_to_bool(x: str) -> bool:     """     Converts a string to...

[View in documentation](add_new_model_like.py_docs.md)

### `copyright_for_markdown`

Occurrences: 2

Context: ...ly in your Markdown viewer.\n\n-->\n\n"     )     copyright_for_markdown = re.sub(r"# ?", "", COPYRIGHT).replace("coding=u...

[View in documentation](add_new_model_like.py_docs.md)

### `corrected_filenames_to_add`

Occurrences: 10

Context: ...or have the same auto mappings as normal ones     corrected_filenames_to_add = []     for file, to_add in filenames_to_add:   ...

[View in documentation](add_new_model_like.py_docs.md)

### `create_doc_file`

Occurrences: 2

Context: ...         add_after=match,                 )   def create_doc_file(new_paper_name: str, public_classes: list[str]): ...

[View in documentation](add_new_model_like.py_docs.md)

### `create_fast_image_processor`

Occurrences: 9

Context: ...del_paper_name,         filenames_to_add,         create_fast_image_processor,     ) = get_user_input()      _add_new_model_lik...

[View in documentation](add_new_model_like.py_docs.md)

### `create_init_file`

Occurrences: 2

Context: ...tent=new_toc, add_after=old_model_toc     )   def create_init_file(old_lowercase_name: str, new_lowercase_name: str,...

[View in documentation](add_new_model_like.py_docs.md)

### `create_modular_file`

Occurrences: 2

Context: ...rn imports, modular_classes, public_classes   def create_modular_file(     repo_path: Path,     old_model_infos: ModelI...

[View in documentation](add_new_model_like.py_docs.md)

### `create_test_files`

Occurrences: 2

Context: ...    return modular_file, all_public_classes   def create_test_files(     repo_path: Path, old_model_infos: ModelInfos...

[View in documentation](add_new_model_like.py_docs.md)

### `date`

Occurrences: 2

Context: ...lections.abc import Callable from datetime import date from pathlib import Path from typing import Annot...

[View in documentation](add_new_model_like.py_docs.md)

### `datetime`

Occurrences: 1

Context: ...extwrap from collections.abc import Callable from datetime import date from pathlib import Path from typing ...

[View in documentation](add_new_model_like.py_docs.md)

### `default_value`

Occurrences: 8

Context: ...   )   def get_user_field(     question: str,     default_value: Optional[str] = None,     convert_to: Optional[C...

[View in documentation](add_new_model_like.py_docs.md)

### `define_import_structure`

Occurrences: 2

Context: ...yModule         from ...utils.import_utils import define_import_structure           if TYPE_CHECKING:             {imports}...

[View in documentation](add_new_model_like.py_docs.md)

### `definition`

Occurrences: 1

Context: ...es always only appear at top-level (i.e. no class definition in function or similar)"""             self.class...

[View in documentation](add_new_model_like.py_docs.md)

### `difflib`

Occurrences: 2

Context: ...sions and # limitations under the License. import difflib import os import re import subprocess import text...

[View in documentation](add_new_model_like.py_docs.md)

### `doc_file`

Occurrences: 2

Context: ...      f.write(content)      # 7. Add doc file     doc_file = create_doc_file(new_model_paper_name, public_cl...

[View in documentation](add_new_model_like.py_docs.md)

### `doc_for_classes`

Occurrences: 3

Context: ...      """     )      # Add public classes doc     doc_for_classes = []     for class_ in public_classes:         do...

[View in documentation](add_new_model_like.py_docs.md)

### `doc_template`

Occurrences: 2

Context: ...place("coding=utf-8\n", "<!--") + added_note      doc_template = textwrap.dedent(         f"""         # {new_pa...

[View in documentation](add_new_model_like.py_docs.md)

### `exist_ok`

Occurrences: 2

Context: ...lowercase_name     os.makedirs(new_module_folder, exist_ok=True)      # 2. Create and add the modular file  ...

[View in documentation](add_new_model_like.py_docs.md)

### `fallback_message`

Occurrences: 11

Context: ...e,     convert_to: Optional[Callable] = None,     fallback_message: Optional[str] = None, ) -> Any:     """     A ut...

[View in documentation](add_new_model_like.py_docs.md)

### `fast_image_processor_class`

Occurrences: 2

Context: ...e, None          self.image_processor_class, self.fast_image_processor_class = IMAGE_PROCESSOR_MAPPING_NAMES.get(             ...

[View in documentation](add_new_model_like.py_docs.md)

### `fast_tokenizer_class`

Occurrences: 6

Context: ...ING_NAMES:             self.tokenizer_class, self.fast_tokenizer_class = TOKENIZER_MAPPING_NAMES[self.lowercase_name]   ...

[View in documentation](add_new_model_like.py_docs.md)

### `feature_extraction_`

Occurrences: 1

Context: ...rcase_name}.py", add_video_processor),         (f"feature_extraction_{old_lowercase_name}.py", add_feature_extractor), ...

[View in documentation](add_new_model_like.py_docs.md)

### `feature_extraction_auto`

Occurrences: 1

Context: ...ING_NAMES, MODEL_NAMES_MAPPING from ..models.auto.feature_extraction_auto import FEATURE_EXTRACTOR_MAPPING_NAMES from ..mod...

[View in documentation](add_new_model_like.py_docs.md)

### `feature_extractor_class`

Occurrences: 2

Context: ...NAMES.get(self.lowercase_name, None)         self.feature_extractor_class = FEATURE_EXTRACTOR_MAPPING_NAMES.get(self.lowerc...

[View in documentation](add_new_model_like.py_docs.md)

### `file_name`

Occurrences: 4

Context: ...f.lowercase_name, None)   def add_content_to_file(file_name: Union[str, os.PathLike], new_content: str, add_a...

[View in documentation](add_new_model_like.py_docs.md)

### `filenames_to_add`

Occurrences: 29

Context: ...rcase_name,         new_model_paper_name,         filenames_to_add,         create_fast_image_processor,     ) = get...

[View in documentation](add_new_model_like.py_docs.md)

### `find_all_classes_from_file`

Occurrences: 2

Context: ...c__)         """     )     return init_file   def find_all_classes_from_file(module_name: str) -> set:     """     Find the na...

[View in documentation](add_new_model_like.py_docs.md)

### `find_modular_structure`

Occurrences: 2

Context: ...urn visitor.classes, visitor.public_classes   def find_modular_structure(     module_name: str, old_model_infos: ModelInfo...

[View in documentation](add_new_model_like.py_docs.md)

### `fix_and_overwrite`

Occurrences: 1

Context: ...(         ["python", "utils/check_doc_toc.py", "--fix_and_overwrite"], cwd=repo_path, stdout=subprocess.DEVNULL     )...

[View in documentation](add_new_model_like.py_docs.md)

### `get_close_matches`

Occurrences: 1

Context: ... model type.")             near_choices = difflib.get_close_matches(old_model_type, model_types)             if len(n...

[View in documentation](add_new_model_like.py_docs.md)

### `get_user_field`

Occurrences: 11

Context: ...=repo_path, stdout=subprocess.DEVNULL     )   def get_user_field(     question: str,     default_value: Optional[s...

[View in documentation](add_new_model_like.py_docs.md)

### `get_user_input`

Occurrences: 2

Context: ...add,         create_fast_image_processor,     ) = get_user_input()      _add_new_model_like_internal(         repo...

[View in documentation](add_new_model_like.py_docs.md)

### `image_processing`

Occurrences: 2

Context: ...o_add:         if re.search(r"(?:tokenization)|(?:image_processing)_auto_fast.py", file):             previous_file,...

[View in documentation](add_new_model_like.py_docs.md)

### `image_processing_`

Occurrences: 2

Context: ...e_name}_fast.py", add_fast_tokenizer),         (f"image_processing_{old_lowercase_name}.py", add_image_processor),   ...

[View in documentation](add_new_model_like.py_docs.md)

### `image_processing_auto`

Occurrences: 1

Context: ...EATURE_EXTRACTOR_MAPPING_NAMES from ..models.auto.image_processing_auto import IMAGE_PROCESSOR_MAPPING_NAMES from ..model...

[View in documentation](add_new_model_like.py_docs.md)

### `image_processor_class`

Occurrences: 2

Context: ...f.fast_tokenizer_class = None, None          self.image_processor_class, self.fast_image_processor_class = IMAGE_PROCESSO...

[View in documentation](add_new_model_like.py_docs.md)

### `import_location`

Occurrences: 2

Context: ...ses = find_all_classes_from_file(module_name)     import_location = ".".join(module_name.parts[-2:]).replace(".py",...

[View in documentation](add_new_model_like.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ......utils import _LazyModule         from ...utils.import_utils import define_import_structure           if TYPE_...

[View in documentation](add_new_model_like.py_docs.md)

### `information`

Occurrences: 6

Context: ... class ModelInfos:     """     Retrieve the basic information about an existing model classes.     """      def...

[View in documentation](add_new_model_like.py_docs.md)

### `init_file`

Occurrences: 4

Context: ...r file, to_add in filenames_to_add if to_add)     init_file = COPYRIGHT + textwrap.dedent(         f"""      ...

[View in documentation](add_new_model_like.py_docs.md)

### `insert_model_in_doc_toc`

Occurrences: 2

Context: ...ght_for_markdown + doc_template + class_doc   def insert_model_in_doc_toc(     repo_path: Path, old_lowercase_name: str, ne...

[View in documentation](add_new_model_like.py_docs.md)

### `is_file`

Occurrences: 1

Context: ...y not exist             if not original_test_path.is_file():                 continue             with open...

[View in documentation](add_new_model_like.py_docs.md)

### `is_in_class`

Occurrences: 4

Context: ...  self.public_classes: list = []             self.is_in_class = False          def visit_ClassDef(self, node: c...

[View in documentation](add_new_model_like.py_docs.md)

### `is_libcst_available`

Occurrences: 3

Context: ...VIDEO_PROCESSOR_MAPPING_NAMES from ..utils import is_libcst_available from .add_fast_image_processor import add_fast_im...

[View in documentation](add_new_model_like.py_docs.md)

### `leave_ClassDef`

Occurrences: 1

Context: ...             self.is_in_class = True          def leave_ClassDef(self, node: cst.ClassDef):             self.is_in...

[View in documentation](add_new_model_like.py_docs.md)

### `libcst`

Occurrences: 5

Context: ...ing Visitor) if is_libcst_available():     import libcst as cst     from libcst import CSTVisitor     from...

[View in documentation](add_new_model_like.py_docs.md)

### `lowercase_name`

Occurrences: 20

Context: ...ng model classes.     """      def __init__(self, lowercase_name: str):         # Just to make sure it's indeed lo...

[View in documentation](add_new_model_like.py_docs.md)

### `matchers`

Occurrences: 1

Context: ...m libcst import CSTVisitor     from libcst import matchers as m      class ClassFinder(CSTVisitor):         ...

[View in documentation](add_new_model_like.py_docs.md)

### `matching_lines`

Occurrences: 2

Context: ...izer mapping has new lines everywhere             matching_lines = re.findall(                 rf'( {{8,12}}\(\s*"...

[View in documentation](add_new_model_like.py_docs.md)

### `model_doc`

Occurrences: 3

Context: ...read()      old_model_toc = re.search(rf"- local: model_doc/{old_lowercase_name}\n {{8}}title: .*?\n", conten...

[View in documentation](add_new_model_like.py_docs.md)

### `model_init_file`

Occurrences: 3

Context: ...ame=new_lowercase_name)      # 9. Run linters     model_init_file = repo_path / "src" / "transformers" / "models" /...

[View in documentation](add_new_model_like.py_docs.md)

### `model_name`

Occurrences: 1

Context: ...image_processor:         add_fast_image_processor(model_name=new_lowercase_name)      # 9. Run linters     mod...

[View in documentation](add_new_model_like.py_docs.md)

### `model_types`

Occurrences: 3

Context: ...ecessary inputs to add the new model.     """     model_types = list(MODEL_NAMES_MAPPING.keys())      # Get old...

[View in documentation](add_new_model_like.py_docs.md)

### `modeling_xxx`

Occurrences: 5

Context: ...     should add this file or not. For example, [(`modeling_xxx.px`, True), (`configuration_xxx.py`, True), (`tok...

[View in documentation](add_new_model_like.py_docs.md)

### `modular_classes`

Occurrences: 2

Context: ...', '.join(class_ for class_ in all_classes)}"     modular_classes = "\n\n".join(         f"class {class_.replace(ol...

[View in documentation](add_new_model_like.py_docs.md)

### `modular_file`

Occurrences: 4

Context: ..."""     )     # Create the whole modular file     modular_file = COPYRIGHT + all_imports + all_bodies + all_stat...

[View in documentation](add_new_model_like.py_docs.md)

### `modular_model_converter`

Occurrences: 1

Context: ...ion     subprocess.run(         ["python", "utils/modular_model_converter.py", new_lowercase_name], cwd=repo_path, stdout=s...

[View in documentation](add_new_model_like.py_docs.md)

### `module_name`

Occurrences: 9

Context: ...return init_file   def find_all_classes_from_file(module_name: str) -> set:     """     Find the name of all cl...

[View in documentation](add_new_model_like.py_docs.md)

### `module_spec`

Occurrences: 1

Context: ...(__name__, _file, define_import_structure(_file), module_spec=__spec__)         """     )     return init_file ...

[View in documentation](add_new_model_like.py_docs.md)

### `names`

Occurrences: 4

Context: ...st.ClassDef) -> None:             """Record class names. We assume classes always only appear at top-leve...

[View in documentation](add_new_model_like.py_docs.md)

### `near_choices`

Occurrences: 6

Context: ...el_type} is not a valid model type.")             near_choices = difflib.get_close_matches(old_model_type, model...

[View in documentation](add_new_model_like.py_docs.md)

### `new_cased_name`

Occurrences: 11

Context: ..., (`tokenization_xxx.py`, False),...]     """     new_cased_name = "".join(x.title() for x in new_lowercase_name.r...

[View in documentation](add_new_model_like.py_docs.md)

### `new_content`

Occurrences: 10

Context: ...ntent_to_file(file_name: Union[str, os.PathLike], new_content: str, add_after: str):     """     A utility to a...

[View in documentation](add_new_model_like.py_docs.md)

### `new_file`

Occurrences: 3

Context: ...pend((file, to_add))      test_files = {}     for new_file, to_add in corrected_filenames_to_add:         if...

[View in documentation](add_new_model_like.py_docs.md)

### `new_lowercase_name`

Occurrences: 41

Context: ...e.     """     (         old_model_infos,         new_lowercase_name,         new_model_paper_name,         filenames_...

[View in documentation](add_new_model_like.py_docs.md)

### `new_model`

Occurrences: 1

Context: ...name? Please provide it as snake lowercase, e.g. `new_model`?"     )     new_model_paper_name = get_user_fiel...

[View in documentation](add_new_model_like.py_docs.md)

### `new_model_paper_name`

Occurrences: 16

Context: ..._model_infos,         new_lowercase_name,         new_model_paper_name,         filenames_to_add,         create_fast_im...

[View in documentation](add_new_model_like.py_docs.md)

### `new_module_folder`

Occurrences: 6

Context: ...  # 1. We create the folder for our new model     new_module_folder = repo_path / "src" / "transformers" / "models" /...

[View in documentation](add_new_model_like.py_docs.md)

### `new_paper_name`

Occurrences: 4

Context: ...er=match,                 )   def create_doc_file(new_paper_name: str, public_classes: list[str]):     """     Cre...

[View in documentation](add_new_model_like.py_docs.md)

### `new_toc`

Occurrences: 2

Context: ...name}\n {{8}}title: .*?\n", content).group(0)     new_toc = f"      - local: model_doc/{new_lowercase_name}...

[View in documentation](add_new_model_like.py_docs.md)

### `old_cased_name`

Occurrences: 7

Context: ...wercase_name = old_model_infos.lowercase_name     old_cased_name = old_model_infos.camelcase_name     filenames_to...

[View in documentation](add_new_model_like.py_docs.md)

### `old_content`

Occurrences: 2

Context: ...n(file_name, "r", encoding="utf-8") as f:         old_content = f.read()      before, after = old_content.split...

[View in documentation](add_new_model_like.py_docs.md)

### `old_folder_root`

Occurrences: 2

Context: ...wercase_name = old_model_infos.lowercase_name     old_folder_root = repo_path / "src" / "transformers" / "models" /...

[View in documentation](add_new_model_like.py_docs.md)

### `old_lowercase_name`

Occurrences: 29

Context: ..._lowercase_name.replace("-", "_").split("_"))     old_lowercase_name = old_model_infos.lowercase_name     old_cased_na...

[View in documentation](add_new_model_like.py_docs.md)

### `old_model_infos`

Occurrences: 34

Context: ..., based on an existing one.     """     (         old_model_infos,         new_lowercase_name,         new_model_pa...

[View in documentation](add_new_model_like.py_docs.md)

### `old_model_toc`

Occurrences: 2

Context: ..._file, "r") as f:         content = f.read()      old_model_toc = re.search(rf"- local: model_doc/{old_lowercase_...

[View in documentation](add_new_model_like.py_docs.md)

### `old_model_type`

Occurrences: 12

Context: ...e = False     while not valid_model_type:         old_model_type = input(             "What model would you like t...

[View in documentation](add_new_model_like.py_docs.md)

### `original_test_file`

Occurrences: 2

Context: ..._filenames_to_add:         if to_add:             original_test_file = new_file.replace(new_lowercase_name, old_lowerc...

[View in documentation](add_new_model_like.py_docs.md)

### `original_test_path`

Occurrences: 3

Context: ...w_lowercase_name, old_lowercase_name)             original_test_path = repo_path / "tests" / "models" / old_lowercase_...

[View in documentation](add_new_model_like.py_docs.md)

### `paper_name`

Occurrences: 1

Context: ...e_name} is not a valid model name")          self.paper_name = MODEL_NAMES_MAPPING[self.lowercase_name]       ...

[View in documentation](add_new_model_like.py_docs.md)

### `parse_module`

Occurrences: 1

Context: ...       source_code = file.read()     module = cst.parse_module(source_code)     visitor = ClassFinder()     modu...

[View in documentation](add_new_model_like.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...bc import Callable from datetime import date from pathlib import Path from typing import Annotated, Any, Op...

[View in documentation](add_new_model_like.py_docs.md)

### `previous_file`

Occurrences: 4

Context: ...age_processing)_auto_fast.py", file):             previous_file, previous_to_add = corrected_filenames_to_add[-1]...

[View in documentation](add_new_model_like.py_docs.md)

### `previous_to_add`

Occurrences: 4

Context: ..._auto_fast.py", file):             previous_file, previous_to_add = corrected_filenames_to_add[-1]             corr...

[View in documentation](add_new_model_like.py_docs.md)

### `processing_auto`

Occurrences: 1

Context: ... IMAGE_PROCESSOR_MAPPING_NAMES from ..models.auto.processing_auto import PROCESSOR_MAPPING_NAMES from ..models.auto...

[View in documentation](add_new_model_like.py_docs.md)

### `processor_class`

Occurrences: 2

Context: ...NAMES.get(self.lowercase_name, None)         self.processor_class = PROCESSOR_MAPPING_NAMES.get(self.lowercase_name...

[View in documentation](add_new_model_like.py_docs.md)

### `public_class`

Occurrences: 4

Context: ...blic_classes_formatted = "\n            ".join(f"{public_class}," for public_class in all_public_classes)     al...

[View in documentation](add_new_model_like.py_docs.md)

### `public_classes`

Occurrences: 14

Context: ...         self.classes: list = []             self.public_classes: list = []             self.is_in_class = False  ...

[View in documentation](add_new_model_like.py_docs.md)

### `public_classes_formatted`

Occurrences: 2

Context: ...classes)      # Create the __all__ assignment     public_classes_formatted = "\n            ".join(f"{public_class}," for pu...

[View in documentation](add_new_model_like.py_docs.md)

### `read_text`

Occurrences: 1

Context: ... / "transformers" / "models" / "auto" / filename).read_text()             # The regex has to be a bit complex...

[View in documentation](add_new_model_like.py_docs.md)

### `repo_path`

Occurrences: 32

Context: ...p()  ### Entrypoint   def add_new_model_like(     repo_path: Annotated[         Optional[str], typer.Argument...

[View in documentation](add_new_model_like.py_docs.md)

### `simple_top_level_assign_structure`

Occurrences: 2

Context: ...s inside the `__all__` assignment."""             simple_top_level_assign_structure = m.SimpleStatementLine(                 body=[m....

[View in documentation](add_new_model_like.py_docs.md)

### `sort_auto_mappings`

Occurrences: 1

Context: ...EVNULL     )     subprocess.run(["python", "utils/sort_auto_mappings.py"], cwd=repo_path, stdout=subprocess.DEVNULL)  ...

[View in documentation](add_new_model_like.py_docs.md)

### `source_code`

Occurrences: 2

Context: ...ule_name, "r", encoding="utf-8") as file:         source_code = file.read()     module = cst.parse_module(sourc...

[View in documentation](add_new_model_like.py_docs.md)

### `subprocess`

Occurrences: 11

Context: ...icense. import difflib import os import re import subprocess import textwrap from collections.abc import Calla...

[View in documentation](add_new_model_like.py_docs.md)

### `test_code`

Occurrences: 4

Context: ...en(original_test_path, "r") as f:                 test_code = f.read()             # Remove old copyright and...

[View in documentation](add_new_model_like.py_docs.md)

### `test_files`

Occurrences: 5

Context: ...cted_filenames_to_add.append((file, to_add))      test_files = {}     for new_file, to_add in corrected_filena...

[View in documentation](add_new_model_like.py_docs.md)

### `test_lines`

Occurrences: 3

Context: ... Remove old copyright and add new one             test_lines = test_code.split("\n")             idx = 0      ...

[View in documentation](add_new_model_like.py_docs.md)

### `tests_folder`

Occurrences: 6

Context: ...e, filenames_to_add)      # 6. Add test files     tests_folder = repo_path / "tests" / "models" / new_lowercase_...

[View in documentation](add_new_model_like.py_docs.md)

### `textwrap`

Occurrences: 4

Context: ...flib import os import re import subprocess import textwrap from collections.abc import Callable from datetim...

[View in documentation](add_new_model_like.py_docs.md)

### `to_add`

Occurrences: 20

Context: ...   (filename.replace(old_lowercase_name, "auto"), to_add) for filename, to_add in filenames_to_add[1:]    ...

[View in documentation](add_new_model_like.py_docs.md)

### `toc_file`

Occurrences: 2

Context: ...fficial paper name) of the new model.     """     toc_file = repo_path / "docs" / "source" / "en" / "_toctre...

[View in documentation](add_new_model_like.py_docs.md)

### `tokenization_auto`

Occurrences: 1

Context: ...import PROCESSOR_MAPPING_NAMES from ..models.auto.tokenization_auto import TOKENIZER_MAPPING_NAMES from ..models.auto...

[View in documentation](add_new_model_like.py_docs.md)

### `tokenization_xxx`

Occurrences: 5

Context: ...xxx.px`, True), (`configuration_xxx.py`, True), (`tokenization_xxx.py`, False),...]     """     new_cased_name = ""....

[View in documentation](add_new_model_like.py_docs.md)

### `tokenizer_class`

Occurrences: 3

Context: ...name in TOKENIZER_MAPPING_NAMES:             self.tokenizer_class, self.fast_tokenizer_class = TOKENIZER_MAPPING_NA...

[View in documentation](add_new_model_like.py_docs.md)

### `typer`

Occurrences: 2

Context: ...ng import Annotated, Any, Optional, Union  import typer  from ..models.auto.configuration_auto import CON...

[View in documentation](add_new_model_like.py_docs.md)

### `typing`

Occurrences: 2

Context: ...atetime import date from pathlib import Path from typing import Annotated, Any, Optional, Union  import ty...

[View in documentation](add_new_model_like.py_docs.md)

### `valid_answer`

Occurrences: 6

Context: ... question = f"{question} [{default_value}] "      valid_answer = False     while not valid_answer:         answe...

[View in documentation](add_new_model_like.py_docs.md)

### `valid_model_type`

Occurrences: 3

Context: ...MES_MAPPING.keys())      # Get old model type     valid_model_type = False     while not valid_model_type:         o...

[View in documentation](add_new_model_like.py_docs.md)

### `video_processing_`

Occurrences: 1

Context: ...}_fast.py", add_fast_image_processor),         (f"video_processing_{old_lowercase_name}.py", add_video_processor),   ...

[View in documentation](add_new_model_like.py_docs.md)

### `video_processing_auto`

Occurrences: 1

Context: ...import TOKENIZER_MAPPING_NAMES from ..models.auto.video_processing_auto import VIDEO_PROCESSOR_MAPPING_NAMES from ..utils...

[View in documentation](add_new_model_like.py_docs.md)

### `video_processor_class`

Occurrences: 2

Context: ...wercase_name, (None, None)         )         self.video_processor_class = VIDEO_PROCESSOR_MAPPING_NAMES.get(self.lowercas...

[View in documentation](add_new_model_like.py_docs.md)

### `visit_ClassDef`

Occurrences: 1

Context: ...            self.is_in_class = False          def visit_ClassDef(self, node: cst.ClassDef) -> None:             ""...

[View in documentation](add_new_model_like.py_docs.md)

### `visit_SimpleStatementLine`

Occurrences: 1

Context: ...            self.is_in_class = False          def visit_SimpleStatementLine(self, node: cst.SimpleStatementLine):            ...

[View in documentation](add_new_model_like.py_docs.md)

### `which`

Occurrences: 3

Context: ...s.PathLike`):             The name of the file in which we want to insert some content.         new_conte...

[View in documentation](add_new_model_like.py_docs.md)

