# Keywords: modular_model_converter.py

**File**: `utils/modular_model_converter.py`
**Keywords extracted**: 447

---

## Keyword Index

### `AbsoluteImportTransformer`

Occurrences: 2

Context: ...rations import (     EXCLUDED_EXTERNAL_FILES,     AbsoluteImportTransformer,     RelativeImportTransformer,     convert_relat...

[View in documentation](modular_model_converter.py_docs.md)

### `AnnAssign`

Occurrences: 2

Context: ...lif m.matches(node, m.SimpleStatementLine(body=[m.AnnAssign()])):             original_modeling_class_attribu...

[View in documentation](modular_model_converter.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Same arg as both positional and optional,...

[View in documentation](modular_model_converter.py_docs.md)

### `AssignTarget`

Occurrences: 4

Context: ...tementLine(             body=[m.Assign(targets=[m.AssignTarget(target=m.Name())])]         )         simple_top_...

[View in documentation](modular_model_converter.py_docs.md)

### `BaseStatement`

Occurrences: 1

Context: ...ew_body      def is_call_to_super(self, node: cst.BaseStatement, func_name: str):         """Check whether `node`...

[View in documentation](modular_model_converter.py_docs.md)

### `CONFIG_MAPPING_NAMES`

Occurrences: 6

Context: ...ransformers.models.auto.configuration_auto import CONFIG_MAPPING_NAMES   logger = logging.get_logger(__name__)   AUTO_GE...

[View in documentation](modular_model_converter.py_docs.md)

### `CamelCase`

Occurrences: 1

Context: ...In this case, the cased old model did not respect CamelCase and was all UPPERCASE, so we need to rely on next...

[View in documentation](modular_model_converter.py_docs.md)

### `ClassDef`

Occurrences: 9

Context: ...ping import find_priority_list from libcst import ClassDef, CSTVisitor from libcst import matchers as m from...

[View in documentation](modular_model_converter.py_docs.md)

### `ClassDependencyMapper`

Occurrences: 3

Context: ...GEX_TO_KEEP_IF_NOT_NONE = [r"_DOCSTRING"]   class ClassDependencyMapper(CSTVisitor):     """A visitor which is designed t...

[View in documentation](modular_model_converter.py_docs.md)

### `ColPaliForRetrieval`

Occurrences: 1

Context: ...e the new name of the class (in case we use e.g. `ColPaliForRetrieval` inheriting from `PaliGemmaForConditionalGenerati...

[View in documentation](modular_model_converter.py_docs.md)

### `Config`

Occurrences: 10

Context: ...urn CONFIG_MAPPING_NAMES[lowercase_name].replace("Config", "")     elif alt_lowercase_name in CONFIG_MAPPI...

[View in documentation](modular_model_converter.py_docs.md)

### `Counter`

Occurrences: 2

Context: ...mport ABC, abstractmethod from collections import Counter, defaultdict, deque from functools import partial...

[View in documentation](modular_model_converter.py_docs.md)

### `FastImageProcessorKwargs`

Occurrences: 1

Context: ...deoProcessorInitKwargs": "video_processing",     "FastImageProcessorKwargs": "image_processing.*_fast",     "ImageProcessorK...

[View in documentation](modular_model_converter.py_docs.md)

### `FeatureExtractor`

Occurrences: 1

Context: ... "ImageProcessorKwargs": "image_processing",     "FeatureExtractor": "feature_extraction",     "ProcessorKwargs": "p...

[View in documentation](modular_model_converter.py_docs.md)

### `FunctionDef`

Occurrences: 8

Context: ...         original_modeling_methods: dict[str, cst.FunctionDef],         modular_methods: dict[str, cst.Function...

[View in documentation](modular_model_converter.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 1

Context: ...   or (full_parent_class_name == "nn.Module" and "GradientCheckpointingLayer" in self.new_bases)                 or (         ...

[View in documentation](modular_model_converter.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modular_model_converter.py_docs.md)

### `ImageProcessor`

Occurrences: 1

Context: ...okenization",     "Processor": "processing",     "ImageProcessor": "image_processing",     "ImageProcessorFast": "...

[View in documentation](modular_model_converter.py_docs.md)

### `ImageProcessorFast`

Occurrences: 1

Context: ...",     "ImageProcessor": "image_processing",     "ImageProcessorFast": "image_processing.*_fast",  # "*" indicates whe...

[View in documentation](modular_model_converter.py_docs.md)

### `ImageProcessorKwargs`

Occurrences: 1

Context: ...ProcessorKwargs": "image_processing.*_fast",     "ImageProcessorKwargs": "image_processing",     "FeatureExtractor": "fe...

[View in documentation](modular_model_converter.py_docs.md)

### `ImagesKwargs`

Occurrences: 1

Context: ...ocessing",     "VideosKwargs": "processing",     "ImagesKwargs": "processing",     "TextKwargs": "processing", }...

[View in documentation](modular_model_converter.py_docs.md)

### `ImportFrom`

Occurrences: 6

Context: ...(node, m.SimpleStatementLine(body=[m.Import() | m.ImportFrom()])):                 self.imports.append(node)  ...

[View in documentation](modular_model_converter.py_docs.md)

### `IndentedBlock`

Occurrences: 2

Context: ...ody = updated_node.body.body  # first body is an `IndentedBlock` wrapper             new_body = []             fo...

[View in documentation](modular_model_converter.py_docs.md)

### `LlamaConfig`

Occurrences: 1

Context: ...esponding to the class.     If the class name is `LlamaConfig` it will return `configuration`.     The list of ...

[View in documentation](modular_model_converter.py_docs.md)

### `LlamaDecoderLayer`

Occurrences: 1

Context: ...python         class NewModelNameTextDecoderLayer(LlamaDecoderLayer):             pass         ```         with the `...

[View in documentation](modular_model_converter.py_docs.md)

### `LlamaModel`

Occurrences: 4

Context: ...c_imported_objects: dict[str, str] = {}  # e.g. {"LlamaModel": "transformers.models.llama.modeling_llama"}    ...

[View in documentation](modular_model_converter.py_docs.md)

### `MatchIfTrue`

Occurrences: 1

Context: ... anything between """ """                 value=m.MatchIfTrue(lambda value: re.search(r"\"\"\"[\s\S]*\"\"\"", v...

[View in documentation](modular_model_converter.py_docs.md)

### `MatcherDecoratableTransformer`

Occurrences: 1

Context: ...", cased_name)])   class ReplaceNameTransformer(m.MatcherDecoratableTransformer):     """A transformer that replaces `old_name` w...

[View in documentation](modular_model_converter.py_docs.md)

### `MaybeSentinel`

Occurrences: 1

Context: ... names_to_keep.append(name.with_changes(comma=cst.MaybeSentinel.DEFAULT))             added_names.add(name_value)...

[View in documentation](modular_model_converter.py_docs.md)

### `MetadataWrapper`

Occurrences: 4

Context: ... import matchers as m from libcst.metadata import MetadataWrapper, ParentNodeProvider, PositionProvider, ScopeProvi...

[View in documentation](modular_model_converter.py_docs.md)

### `ModelFileMapper`

Occurrences: 5

Context: ..., int]:         raise NotImplementedError   class ModelFileMapper(ModuleMapper):     """A mapper designed to parse ...

[View in documentation](modular_model_converter.py_docs.md)

### `ModularFileMapper`

Occurrences: 4

Context: ...y=[new_node])     return all_all_per_file   class ModularFileMapper(ModuleMapper):     """This is a Mapper to visit a...

[View in documentation](modular_model_converter.py_docs.md)

### `ModuleMapper`

Occurrences: 5

Context: ..._for_class_node(     node: cst.ClassDef, mapper: "ModuleMapper", objects_imported_from_modeling: set[str] | None...

[View in documentation](modular_model_converter.py_docs.md)

### `ModuleNotFoundError`

Occurrences: 2

Context: ...ame(import_module)                         except ModuleNotFoundError as e:                             raise ModuleNot...

[View in documentation](modular_model_converter.py_docs.md)

### `MyLayer`

Occurrences: 2

Context: ...foobar():         bar()         foo2()      class MyLayer(SomeOtherModelLayer):         def forward(...):  ...

[View in documentation](modular_model_converter.py_docs.md)

### `MyModel`

Occurrences: 2

Context: ... `my_model`, return the cased name in the format `MyModel`."""     alt_lowercase_name = lowercase_name.repl...

[View in documentation](modular_model_converter.py_docs.md)

### `MyNewModel`

Occurrences: 5

Context: ...ences.     It should take into account name like `MyNewModel`, or `my_new_model`. Without using the AUTO_MAPPI...

[View in documentation](modular_model_converter.py_docs.md)

### `NewModelNameTextDecoderLayer`

Occurrences: 1

Context: ...e something like:         ```python         class NewModelNameTextDecoderLayer(LlamaDecoderLayer):             pass         ``` ...

[View in documentation](modular_model_converter.py_docs.md)

### `NewNameConfig`

Occurrences: 3

Context: ...tConfig(PreTrainedConfig):         ...      class NewNameConfig(PreTrainedConfig):         ...      class NewName...

[View in documentation](modular_model_converter.py_docs.md)

### `NewNameModel`

Occurrences: 1

Context: ...eConfig(PreTrainedConfig):         ...      class NewNameModel(LlamaModel):         config = NewNameConfig()    ...

[View in documentation](modular_model_converter.py_docs.md)

### `NewNameTextConfig`

Occurrences: 4

Context: ...llama.modeling_llama import LlamaModel      class NewNameTextConfig(PreTrainedConfig):         ...      class NewName...

[View in documentation](modular_model_converter.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...pendencies: set) -> dict[str, int]:         raise NotImplementedError   class ModelFileMapper(ModuleMapper):     """A m...

[View in documentation](modular_model_converter.py_docs.md)

### `PaliGemmaForConditionalGeneration`

Occurrences: 1

Context: ...e use e.g. `ColPaliForRetrieval` inheriting from `PaliGemmaForConditionalGeneration`)     new_class_name = modular_class_node.name   ...

[View in documentation](modular_model_converter.py_docs.md)

### `ParentNodeProvider`

Occurrences: 6

Context: ...as m from libcst.metadata import MetadataWrapper, ParentNodeProvider, PositionProvider, ScopeProvider from modular_int...

[View in documentation](modular_model_converter.py_docs.md)

### `PositionProvider`

Occurrences: 4

Context: ...adata import MetadataWrapper, ParentNodeProvider, PositionProvider, ScopeProvider from modular_integrations import (...

[View in documentation](modular_model_converter.py_docs.md)

### `PreTrainedConfig`

Occurrences: 2

Context: ...ma import LlamaModel      class NewNameTextConfig(PreTrainedConfig):         ...      class NewNameConfig(PreTrained...

[View in documentation](modular_model_converter.py_docs.md)

### `PreTrainedModel`

Occurrences: 3

Context: ... (                     full_parent_class_name == "PreTrainedModel"                     and any("PreTrainedModel" in...

[View in documentation](modular_model_converter.py_docs.md)

### `PreTrainedVisionModel`

Occurrences: 1

Context: ... `PreTrainedModel` but we wanted to rename it to `PreTrainedVisionModel`     additional_bases = [base for base in all_bas...

[View in documentation](modular_model_converter.py_docs.md)

### `ProcessorKwargs`

Occurrences: 1

Context: ...   "FeatureExtractor": "feature_extraction",     "ProcessorKwargs": "processing",     "VideosKwargs": "processing",...

[View in documentation](modular_model_converter.py_docs.md)

### `RelativeImportTransformer`

Occurrences: 2

Context: ...XTERNAL_FILES,     AbsoluteImportTransformer,     RelativeImportTransformer,     convert_relative_import_to_absolute, )  from...

[View in documentation](modular_model_converter.py_docs.md)

### `RemoveFromParent`

Occurrences: 1

Context: ...rom", updated_node.value):             return cst.RemoveFromParent()         update = preserve_case_replace(updated_...

[View in documentation](modular_model_converter.py_docs.md)

### `ReplaceNameTransformer`

Occurrences: 3

Context: ...re.findall(r"[A-Z][^A-Z]*", cased_name)])   class ReplaceNameTransformer(m.MatcherDecoratableTransformer):     """A transf...

[View in documentation](modular_model_converter.py_docs.md)

### `ReplaceParentClassCallTransformer`

Occurrences: 2

Context: ...w_node.value + "." + name     return None   class ReplaceParentClassCallTransformer(cst.CSTTransformer):     """     This Transformer...

[View in documentation](modular_model_converter.py_docs.md)

### `ReplaceSuperCallTransformer`

Occurrences: 2

Context: ...rgs=new_args)         return updated_node   class ReplaceSuperCallTransformer(cst.CSTTransformer):     """     This Transformer...

[View in documentation](modular_model_converter.py_docs.md)

### `ScopeProvider`

Occurrences: 2

Context: ...ataWrapper, ParentNodeProvider, PositionProvider, ScopeProvider from modular_integrations import (     EXCLUDED_E...

[View in documentation](modular_model_converter.py_docs.md)

### `SimpleStatement`

Occurrences: 1

Context: ... None anyway independently of where the         # SimpleStatement is located         self.current_assignment = None...

[View in documentation](modular_model_converter.py_docs.md)

### `SimpleStatementLine`

Occurrences: 22

Context: ...         return updated_node   DOCSTRING_NODE = m.SimpleStatementLine(     body=[         m.Expr(             value=m.S...

[View in documentation](modular_model_converter.py_docs.md)

### `SimpleString`

Occurrences: 4

Context: ...d_node.with_changes(value=update)      @m.leave(m.SimpleString() | m.Comment())     def replace_name(self, origi...

[View in documentation](modular_model_converter.py_docs.md)

### `SomeOtherModelLayer`

Occurrences: 1

Context: ...:         bar()         foo2()      class MyLayer(SomeOtherModelLayer):         def forward(...):             foobar() ...

[View in documentation](modular_model_converter.py_docs.md)

### `TextKwargs`

Occurrences: 1

Context: ...ocessing",     "ImagesKwargs": "processing",     "TextKwargs": "processing", }   def find_file_type(class_name...

[View in documentation](modular_model_converter.py_docs.md)

### `ValueError`

Occurrences: 10

Context: ...pec is None or spec.origin is None:         raise ValueError(f"Cannot open file associated with {module_name} ...

[View in documentation](modular_model_converter.py_docs.md)

### `VideoProcessor`

Occurrences: 2

Context: ...ert the model name before the "_fast" suffix     "VideoProcessor": "video_processing",     "VideoProcessorInitKwar...

[View in documentation](modular_model_converter.py_docs.md)

### `VideoProcessorInitKwargs`

Occurrences: 1

Context: ...ix     "VideoProcessor": "video_processing",     "VideoProcessorInitKwargs": "video_processing",     "FastImageProcessorKwar...

[View in documentation](modular_model_converter.py_docs.md)

### `VideosKwargs`

Occurrences: 1

Context: ...ction",     "ProcessorKwargs": "processing",     "VideosKwargs": "processing",     "ImagesKwargs": "processing",...

[View in documentation](modular_model_converter.py_docs.md)

### `__init__`

Occurrences: 15

Context: ...and     MyNewModel      -> Llama     """      def __init__(self, old_name: str, new_name: str, original_new_...

[View in documentation](modular_model_converter.py_docs.md)

### `_compute_recursive_object_dependencies`

Occurrences: 4

Context: ...ecursive_dependency_mapping` (can be computed by `_compute_recursive_object_dependencies()`).     It defines common visiting patterns (i.e...

[View in documentation](modular_model_converter.py_docs.md)

### `_fix_init_location`

Occurrences: 2

Context: ...           break         return new_body      def _fix_init_location(self, new_body, original_body):         """      ...

[View in documentation](modular_model_converter.py_docs.md)

### `_fix_post_init_location`

Occurrences: 2

Context: ..._less_code)          deduplicated_new_body = self._fix_post_init_location(deduplicated_new_body)          return deduplicat...

[View in documentation](modular_model_converter.py_docs.md)

### `_merge_assignments`

Occurrences: 2

Context: ...self.global_nodes.update(self.functions)      def _merge_assignments(self, assignments: dict[str, cst.CSTNode], object...

[View in documentation](modular_model_converter.py_docs.md)

### `_merge_classes`

Occurrences: 2

Context: ...lf.global_nodes.update(self.assignments)      def _merge_classes(self, classes: dict[str, cst.CSTNode]):         "...

[View in documentation](modular_model_converter.py_docs.md)

### `_merge_functions`

Occurrences: 2

Context: ... idx += 1          return relative_order      def _merge_functions(self, functions: dict[str, cst.CSTNode], object_m...

[View in documentation](modular_model_converter.py_docs.md)

### `_replace_name`

Occurrences: 3

Context: ...el_name         self.only_doc = only_doc      def _replace_name(self, original_node, updated_node):         if re...

[View in documentation](modular_model_converter.py_docs.md)

### `_restrict_dependencies_to_known_entities`

Occurrences: 3

Context: ...adata.PositionProvider, node).start.line      def _restrict_dependencies_to_known_entities(self):         """Since we added every Name as pa...

[View in documentation](modular_model_converter.py_docs.md)

### `according`

Occurrences: 5

Context: ...ncies, reverse=True)             # Sort both list according to the order in their respective file            ...

[View in documentation](modular_model_converter.py_docs.md)

### `actual_body`

Occurrences: 3

Context: ...if func_name in self.modular_methods:             actual_body = updated_node.body.body  # first body is an `Ind...

[View in documentation](modular_model_converter.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...nal and optional, just for convenience     parser.add_argument(         "files",         nargs="*",         help...

[View in documentation](modular_model_converter.py_docs.md)

### `added_names`

Occurrences: 8

Context: ...     node: cst.CSTNode, unused_imports: set[str], added_names: set, imports_to_keep: list[cst.CSTNode] ):     "...

[View in documentation](modular_model_converter.py_docs.md)

### `added_objects_file_mapping`

Occurrences: 7

Context: ...  self.start_lines_file_mapping = {}         self.added_objects_file_mapping = {}         for object_name, file in self.model_...

[View in documentation](modular_model_converter.py_docs.md)

### `additional_base_name`

Occurrences: 3

Context: ..._name = original_base.value.value             for additional_base_name in additional_bases:                 suffix = com...

[View in documentation](modular_model_converter.py_docs.md)

### `additional_bases`

Occurrences: 2

Context: ...anted to rename it to `PreTrainedVisionModel`     additional_bases = [base for base in all_bases if base != original...

[View in documentation](modular_model_converter.py_docs.md)

### `all_all_per_file`

Occurrences: 3

Context: ... modular between each corresponding files."""     all_all_per_file = {}     assign_node = node.body[0]     if isinst...

[View in documentation](modular_model_converter.py_docs.md)

### `all_all_to_add`

Occurrences: 6

Context: ...     # Extract the elements from the list         all_all_to_add = defaultdict(list)         for element in assign...

[View in documentation](modular_model_converter.py_docs.md)

### `all_assign_target`

Occurrences: 4

Context: ...lf.modular_methods = modular_methods         self.all_assign_target = {}         self.deleted_targets = {}  # child n...

[View in documentation](modular_model_converter.py_docs.md)

### `all_bases`

Occurrences: 3

Context: ...responding to the modular definition.     """     all_bases = [get_full_attribute_name(k.value) for k in modu...

[View in documentation](modular_model_converter.py_docs.md)

### `all_dependencies`

Occurrences: 9

Context: ...ependency_queue = deque(initial_dependencies)     all_dependencies = set()     all_dependencies_with_parent = []    ...

[View in documentation](modular_model_converter.py_docs.md)

### `all_dependencies_to_add`

Occurrences: 8

Context: ...ll recursive dependencies of the new node         all_dependencies_to_add = find_all_dependencies(             dependency_m...

[View in documentation](modular_model_converter.py_docs.md)

### `all_dependencies_with_parent`

Occurrences: 3

Context: ...al_dependencies)     all_dependencies = set()     all_dependencies_with_parent = []     checked_dependencies = set(initial_check...

[View in documentation](modular_model_converter.py_docs.md)

### `all_imports`

Occurrences: 8

Context: ...)   def get_needed_imports(body: dict[str, dict], all_imports: list[cst.CSTNode]) -> list[cst.CSTNode]:     """...

[View in documentation](modular_model_converter.py_docs.md)

### `all_imports_code`

Occurrences: 3

Context: ...  all_imports = modular_mapper.imports.copy()     all_imports_code = {modular_mapper.python_module.code_for_node(nod...

[View in documentation](modular_model_converter.py_docs.md)

### `alt_lowercase_name`

Occurrences: 3

Context: ...rn the cased name in the format `MyModel`."""     alt_lowercase_name = lowercase_name.replace("_", "-")     if lowerca...

[View in documentation](modular_model_converter.py_docs.md)

### `another`

Occurrences: 7

Context: ... """     Replace a class node which inherits from another modeling class. This function works in the follow...

[View in documentation](modular_model_converter.py_docs.md)

### `append_new_import_node`

Occurrences: 3

Context: ...O_SKIP_IN_MODULAR = ("auto.modeling_auto",)   def append_new_import_node(     node: cst.CSTNode, unused_imports: set[str],...

[View in documentation](modular_model_converter.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 1

Context: ...ay be modified.     For example, if you redefine `apply_rotary_pos_emb()` in the modular, the new node should be used in...

[View in documentation](modular_model_converter.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...sions and # limitations under the License. import argparse import glob import importlib import multiprocessi...

[View in documentation](modular_model_converter.py_docs.md)

### `assign_node`

Occurrences: 4

Context: ...esponding files."""     all_all_per_file = {}     assign_node = node.body[0]     if isinstance(assign_node.valu...

[View in documentation](modular_model_converter.py_docs.md)

### `assigned_variable`

Occurrences: 4

Context: ...mple_top_level_assign_structure):                 assigned_variable = node.body[0].targets[0].target.value           ...

[View in documentation](modular_model_converter.py_docs.md)

### `attribute_node`

Occurrences: 2

Context: ...nc(...)` with `super().func(...)`                 attribute_node = updated_node.func.with_changes(value=cst.Call(f...

[View in documentation](modular_model_converter.py_docs.md)

### `attributes`

Occurrences: 4

Context: ...owing way:     - start from the methods and class attributes of the original modeling code node, and replace t...

[View in documentation](modular_model_converter.py_docs.md)

### `augment_dependencies`

Occurrences: 3

Context: ...     temp_module.visit(visitor)     return mapper.augment_dependencies(visitor.dependencies)   # All the potential file ...

[View in documentation](modular_model_converter.py_docs.md)

### `augmented_dependencies_for_class_node`

Occurrences: 3

Context: ...it(visitor)     return visitor.dependencies   def augmented_dependencies_for_class_node(     node: cst.ClassDef, mapper: "ModuleMapper", ...

[View in documentation](modular_model_converter.py_docs.md)

### `autogenerated_files`

Occurrences: 4

Context: ...e)     modular_loc = count_loc(modular_file)      autogenerated_files = []     for file in os.listdir(model_directory):...

[View in documentation](modular_model_converter.py_docs.md)

### `base_statement_node`

Occurrences: 3

Context: ...pper             new_body = []             for i, base_statement_node in enumerate(actual_body):                 if sel...

[View in documentation](modular_model_converter.py_docs.md)

### `body`

Occurrences: 108

Context: ...ode   DOCSTRING_NODE = m.SimpleStatementLine(     body=[         m.Expr(             value=m.SimpleStrin...

[View in documentation](modular_model_converter.py_docs.md)

### `cased_default_name`

Occurrences: 14

Context: ...model_name_mapping = defaultdict(Counter)         cased_default_name = get_cased_name(self.model_name)         # Itera...

[View in documentation](modular_model_converter.py_docs.md)

### `cased_model_name`

Occurrences: 5

Context: ...ported_objects[modeling_bases[0]]                 cased_model_name = cased_default_name  # the default name prefix  ...

[View in documentation](modular_model_converter.py_docs.md)

### `cased_name`

Occurrences: 4

Context: ...wercase_name.split("_"))   def get_lowercase_name(cased_name: str) -> str:     """From a model name in Camelca...

[View in documentation](modular_model_converter.py_docs.md)

### `cased_new_name`

Occurrences: 4

Context: ...ame         self.new_name = new_name         self.cased_new_name = get_cased_name(self.new_name)         self.case...

[View in documentation](modular_model_converter.py_docs.md)

### `cased_old_name`

Occurrences: 3

Context: ...name = get_cased_name(self.new_name)         self.cased_old_name = get_cased_name(self.old_name)         self.patt...

[View in documentation](modular_model_converter.py_docs.md)

### `check_dependencies_and_create_import_node`

Occurrences: 3

Context: ...del_name          return final_name_mapping   def check_dependencies_and_create_import_node(     file_type: str, new_dependencies: set[str], ...

[View in documentation](modular_model_converter.py_docs.md)

### `checked_dependencies`

Occurrences: 3

Context: ...= set()     all_dependencies_with_parent = []     checked_dependencies = set(initial_checked_dependencies)     parents =...

[View in documentation](modular_model_converter.py_docs.md)

### `class`

Occurrences: 83

Context: ... s in re.findall(r"[A-Z][^A-Z]*", cased_name)])   class ReplaceNameTransformer(m.MatcherDecoratableTransf...

[View in documentation](modular_model_converter.py_docs.md)

### `class_dep`

Occurrences: 4

Context: ...class the dependencies relate to)             for class_dep in class_dependencies:                 if class_d...

[View in documentation](modular_model_converter.py_docs.md)

### `class_dependencies`

Occurrences: 4

Context: ...ss         for class_name in classes:             class_dependencies = tuple(self.class_dependency_mapping[class_name]...

[View in documentation](modular_model_converter.py_docs.md)

### `class_dependency_mapping`

Occurrences: 5

Context: ... + potential merged dependencies."""         self.class_dependency_mapping = {}         for class_name, class_node in self.c...

[View in documentation](modular_model_converter.py_docs.md)

### `class_file_type`

Occurrences: 3

Context: ...    for class_name in class_dependencies:         class_file_type = find_file_type(class_name, new_name)         # ...

[View in documentation](modular_model_converter.py_docs.md)

### `class_idx`

Occurrences: 2

Context: ...Add the class node itself to the nodes to add     class_idx = max(relative_dependency_order.values()) + 1 if ...

[View in documentation](modular_model_converter.py_docs.md)

### `class_name`

Occurrences: 30

Context: ..._names`.     """      def __init__(         self, class_name: str, global_names: set[str], objects_imported_fr...

[View in documentation](modular_model_converter.py_docs.md)

### `class_node`

Occurrences: 4

Context: ...s_dependency_mapping = {}         for class_name, class_node in self.classes.items():             dependencies...

[View in documentation](modular_model_converter.py_docs.md)

### `code_for_node`

Occurrences: 22

Context: ...)])):                 target = self.python_module.code_for_node(node.body[0].targets[0].target)                 s...

[View in documentation](modular_model_converter.py_docs.md)

### `collections`

Occurrences: 1

Context: ...bprocess from abc import ABC, abstractmethod from collections import Counter, defaultdict, deque from functools...

[View in documentation](modular_model_converter.py_docs.md)

### `comment_less_code`

Occurrences: 25

Context: ...TRING_NODE):                 continue             comment_less_code = re.sub(r"#.*", "", self.python_module.code_for_...

[View in documentation](modular_model_converter.py_docs.md)

### `common_partial_suffix`

Occurrences: 4

Context: ..._class_dependencies()         return mapper   def common_partial_suffix(str1: str, str2: str) -> str:     """Return the b...

[View in documentation](modular_model_converter.py_docs.md)

### `common_suffix`

Occurrences: 10

Context: ...onsider it a common suffix and return `""`"""     common_suffix = ""     for i in range(1, min(len(str1), len(str...

[View in documentation](modular_model_converter.py_docs.md)

### `compiled_regex`

Occurrences: 2

Context: ... "|".join(re.escape(key) for key in patterns)     compiled_regex = re.compile(f"(?<![a-z0-9])({regex_pattern})(.|$...

[View in documentation](modular_model_converter.py_docs.md)

### `compute_class_dependencies`

Occurrences: 3

Context: ...nments.     Class dependencies are computed with `compute_class_dependencies()`, while function and assignment dependencies ar...

[View in documentation](modular_model_converter.py_docs.md)

### `compute_relative_order`

Occurrences: 5

Context: ...encies(dependencies)      @abstractmethod     def compute_relative_order(self, missing_dependencies: set) -> dict[str, int...

[View in documentation](modular_model_converter.py_docs.md)

### `configuration_auto`

Occurrences: 1

Context: ...mers import logging from transformers.models.auto.configuration_auto import CONFIG_MAPPING_NAMES   logger = logging.ge...

[View in documentation](modular_model_converter.py_docs.md)

### `configuration_newname`

Occurrences: 1

Context: ...rted in the `modeling_newname.py` as well as     `configuration_newname.py`, because `modeling_llama.py` tells us to not ...

[View in documentation](modular_model_converter.py_docs.md)

### `configuration_xxx`

Occurrences: 2

Context: ...(e.g. in `modeling_xxx.py, we have         `from .configuration_xxx import Config`, then `Config` should be recorded ...

[View in documentation](modular_model_converter.py_docs.md)

### `configuration_xxxx`

Occurrences: 1

Context: ...orted_)} from the modeling file. Import from the `configuration_xxxx.py` file instead"                         )      ...

[View in documentation](modular_model_converter.py_docs.md)

### `convert_modular_file`

Occurrences: 2

Context: ...t=code.encode())     return stdout.decode()   def convert_modular_file(modular_file: str, source_library: str | None = "...

[View in documentation](modular_model_converter.py_docs.md)

### `convert_relative_import_to_absolute`

Occurrences: 3

Context: ...rtTransformer,     RelativeImportTransformer,     convert_relative_import_to_absolute, )  from transformers import logging from transfo...

[View in documentation](modular_model_converter.py_docs.md)

### `converted_files`

Occurrences: 6

Context: ...n {}   def save_modeling_files(modular_file: str, converted_files: dict[str, str]):     """Save all the `converted_...

[View in documentation](modular_model_converter.py_docs.md)

### `corrected_dependencies`

Occurrences: 3

Context: ...ches(mapper.global_nodes[dep], m.ClassDef())}     corrected_dependencies = new_dependencies.copy()     new_imports = {}   ...

[View in documentation](modular_model_converter.py_docs.md)

### `count_loc`

Occurrences: 3

Context: ...        f.write(converted_files[file_type])   def count_loc(file_path: str) -> int:     with open(file_path, ...

[View in documentation](modular_model_converter.py_docs.md)

### `cpu_count`

Occurrences: 1

Context: ...> 0 else args.files_to_parse     num_workers = mp.cpu_count() if args.num_workers == -1 else args.num_workers...

[View in documentation](modular_model_converter.py_docs.md)

### `create_dependency_mapping`

Occurrences: 1

Context: ...nctools import partial  import libcst as cst from create_dependency_mapping import find_priority_list from libcst import Clas...

[View in documentation](modular_model_converter.py_docs.md)

### `create_modules`

Occurrences: 3

Context: ...heir mutual dependencies.     Calling the method `create_modules()` after visit will create all modules based on t...

[View in documentation](modular_model_converter.py_docs.md)

### `cst_transformers`

Occurrences: 3

Context: ...        wrapper = MetadataWrapper(module)         cst_transformers = ModularFileMapper(module, model_name, source_li...

[View in documentation](modular_model_converter.py_docs.md)

### `current_assignment`

Occurrences: 8

Context: ...ck of the current module-scope class         self.current_assignment = None                             # this keeps t...

[View in documentation](modular_model_converter.py_docs.md)

### `current_class`

Occurrences: 4

Context: ...of the current module-scope function         self.current_class = None                                  # this ke...

[View in documentation](modular_model_converter.py_docs.md)

### `current_file_indices`

Occurrences: 4

Context: ...s necessary."""     files = defaultdict(dict)     current_file_indices = defaultdict(lambda: 0)      # For each class de...

[View in documentation](modular_model_converter.py_docs.md)

### `current_function`

Occurrences: 6

Context: ...of global assignments names to Nodes         self.current_function = None                               # this keeps...

[View in documentation](modular_model_converter.py_docs.md)

### `decorators`

Occurrences: 16

Context: ...s     - all potential method/class docstrings and decorators use the ones found in modular if any, else in ori...

[View in documentation](modular_model_converter.py_docs.md)

### `deduplicated_new_body`

Occurrences: 7

Context: ...are the additional statements         """         deduplicated_new_body = []         existing_nodes = set()         for n...

[View in documentation](modular_model_converter.py_docs.md)

### `default_name`

Occurrences: 2

Context: ...  def preserve_case_replace(text, patterns: dict, default_name: str):     # Create a regex pattern to match all ...

[View in documentation](modular_model_converter.py_docs.md)

### `defined`

Occurrences: 14

Context: ...ense, i.e. a class is used somewhere before being defined like in `rt_detr`...)             if class_name i...

[View in documentation](modular_model_converter.py_docs.md)

### `deleted_targets`

Occurrences: 3

Context: ...         self.all_assign_target = {}         self.deleted_targets = {}  # child node can delete some arguments     ...

[View in documentation](modular_model_converter.py_docs.md)

### `dependencies`

Occurrences: 90

Context: ...l = False, ) -> list | set:     """Return all the dependencies of the given `start_entity` or `initial_dependenc...

[View in documentation](modular_model_converter.py_docs.md)

### `dependencies.`

Occurrences: 2

Context: ...mported_from_modeling         ):             self.dependencies.add(node.value)   def dependencies_for_class_node(...

[View in documentation](modular_model_converter.py_docs.md)

### `dependencies_for_class_node`

Occurrences: 2

Context: ...          self.dependencies.add(node.value)   def dependencies_for_class_node(node: cst.ClassDef, global_names: set[str]) -> se...

[View in documentation](modular_model_converter.py_docs.md)

### `dependency`

Occurrences: 29

Context: ... `True`, will return a list consisting of tuples (dependency, parent) instead of a simple set of dependencies....

[View in documentation](modular_model_converter.py_docs.md)

### `dependency_level_files`

Occurrences: 3

Context: ...port any model-specific class"         )      for dependency_level_files in ordered_files:         # Process files with di...

[View in documentation](modular_model_converter.py_docs.md)

### `dependency_mapping`

Occurrences: 13

Context: ...urn updated_node   def find_all_dependencies(     dependency_mapping: dict[str, set],     start_entity: str | None = N...

[View in documentation](modular_model_converter.py_docs.md)

### `dependency_queue`

Occurrences: 4

Context: ...        initial_checked_dependencies = set()      dependency_queue = deque(initial_dependencies)     all_dependencie...

[View in documentation](modular_model_converter.py_docs.md)

### `docstring`

Occurrences: 7

Context: ....all_assign_target[target]             # Skip the docstring (will be added later on, at the beginning)       ...

[View in documentation](modular_model_converter.py_docs.md)

### `docstrings`

Occurrences: 4

Context: ...# Remove it and add it again at the top after the docstrings                 node = new_body.pop(i)           ...

[View in documentation](modular_model_converter.py_docs.md)

### `elsewhere`

Occurrences: 1

Context: ...dular definition, it may be wrongly imported from elsewhere as a dependency if it matches         # another c...

[View in documentation](modular_model_converter.py_docs.md)

### `entities`

Occurrences: 4

Context: ...ng (`Dict[str, set]`):             A mapping from entities (usually function/assignment names), to immediate...

[View in documentation](modular_model_converter.py_docs.md)

### `evaluated_alias`

Occurrences: 3

Context: ... original name                 if imported_object.evaluated_alias is not None:                     self.objects_imp...

[View in documentation](modular_model_converter.py_docs.md)

### `evaluated_name`

Occurrences: 2

Context: ...bjects_imported_from_modeling.add(imported_object.evaluated_name)      def visit_SimpleStatementLine(self, node): ...

[View in documentation](modular_model_converter.py_docs.md)

### `evaluated_value`

Occurrences: 1

Context: ...              file = find_file_type(element.value.evaluated_value, model_name)                 all_all_to_add[file]...

[View in documentation](modular_model_converter.py_docs.md)

### `excluded_external_files`

Occurrences: 5

Context: ...}          self.all_all_to_add = {}          self.excluded_external_files = {} if package_name == "transformers" else EXCLU...

[View in documentation](modular_model_converter.py_docs.md)

### `excluded_file`

Occurrences: 3

Context: ...self.excluded_external_files:                 for excluded_file in self.excluded_external_files:                 ...

[View in documentation](modular_model_converter.py_docs.md)

### `existing_body`

Occurrences: 3

Context: ...Transformer(new_bases)      def update_body(self, existing_body, new_statements):         """         Helper meth...

[View in documentation](modular_model_converter.py_docs.md)

### `existing_nodes`

Occurrences: 4

Context: ...   """         deduplicated_new_body = []         existing_nodes = set()         for node in new_statements:      ...

[View in documentation](modular_model_converter.py_docs.md)

### `existing_protected_statements`

Occurrences: 3

Context: ...stency between models     added_names = set()     existing_protected_statements = set()  # str repr of the import nodes - does no...

[View in documentation](modular_model_converter.py_docs.md)

### `external_file`

Occurrences: 4

Context: ...y lib that we need to skip                 if any(external_file["name"] in import_statement for external_file in ...

[View in documentation](modular_model_converter.py_docs.md)

### `feature_extraction`

Occurrences: 2

Context: ... "image_processing",     "video_processing",     "feature_extraction", )   class ModuleMapper(CSTVisitor, ABC):     ""...

[View in documentation](modular_model_converter.py_docs.md)

### `file_model_name`

Occurrences: 2

Context: ... self.model_specific_modules.items():             file_model_name = file.split(".")[-2]             new_name = name...

[View in documentation](modular_model_converter.py_docs.md)

### `file_name_prefix`

Occurrences: 2

Context: ..."""     for file_type in converted_files:         file_name_prefix = file_type.split(".*")[0]         file_name_suff...

[View in documentation](modular_model_converter.py_docs.md)

### `file_name_suffix`

Occurrences: 2

Context: ...le_name_prefix = file_type.split(".*")[0]         file_name_suffix = file_type.split(".*")[-1] if ".*" in file_type ...

[View in documentation](modular_model_converter.py_docs.md)

### `file_path`

Occurrences: 11

Context: ...dules(     modular_mapper: ModularFileMapper,     file_path: str | None = None,     package_name: str | None ...

[View in documentation](modular_model_converter.py_docs.md)

### `file_to_update`

Occurrences: 3

Context: ...e_type(class_name, modular_mapper.model_name)     file_to_update = files[file_type]     model_name = modular_mappe...

[View in documentation](modular_model_converter.py_docs.md)

### `file_type`

Occurrences: 28

Context: ...ased_name(model_name), ""))     if match:         file_type = TYPE_TO_FILE_TYPE[match.group(1)]     else:    ...

[View in documentation](modular_model_converter.py_docs.md)

### `files_to_parse`

Occurrences: 11

Context: ..._argument(         "--files-to-parse",         "--files_to_parse",         "--files",         "-f",         defaul...

[View in documentation](modular_model_converter.py_docs.md)

### `final_name`

Occurrences: 10

Context: ...se it, otherwise last encountered                 final_name = cased_default_name if cased_default_name in mos...

[View in documentation](modular_model_converter.py_docs.md)

### `final_name_mapping`

Occurrences: 5

Context: ...multiple prefixes for some modeling files         final_name_mapping = {}         for file, prefixes_counter in prefix...

[View in documentation](modular_model_converter.py_docs.md)

### `find_all_dependencies`

Occurrences: 4

Context: ...body=new_body))         return updated_node   def find_all_dependencies(     dependency_mapping: dict[str, set],     star...

[View in documentation](modular_model_converter.py_docs.md)

### `find_file_type`

Occurrences: 4

Context: ...cessing",     "TextKwargs": "processing", }   def find_file_type(class_name: str, model_name: str) -> str:     """...

[View in documentation](modular_model_converter.py_docs.md)

### `find_priority_list`

Occurrences: 2

Context: ...bcst as cst from create_dependency_mapping import find_priority_list from libcst import ClassDef, CSTVisitor from libc...

[View in documentation](modular_model_converter.py_docs.md)

### `find_spec`

Occurrences: 1

Context: ...de from the module name     spec = importlib.util.find_spec(module_name)     if spec is None or spec.origin i...

[View in documentation](modular_model_converter.py_docs.md)

### `foo1`

Occurrences: 4

Context: ...ure in the `modular_xxx.py` file:     ```     def foo1():         pass      def foo2():         pass    ...

[View in documentation](modular_model_converter.py_docs.md)

### `foo2`

Occurrences: 4

Context: ...le:     ```     def foo1():         pass      def foo2():         pass      def bar():         foo1()   ...

[View in documentation](modular_model_converter.py_docs.md)

### `foobar`

Occurrences: 7

Context: ...     pass      def bar():         foo1()      def foobar():         bar()         foo2()      class MyLaye...

[View in documentation](modular_model_converter.py_docs.md)

### `formatted_code`

Occurrences: 2

Context: ..._ruff(header + module.code, True)                 formatted_code = run_ruff(ruffed_code, False)                 ou...

[View in documentation](modular_model_converter.py_docs.md)

### `forward`

Occurrences: 1

Context: ...  class MyLayer(SomeOtherModelLayer):         def forward(...):             foobar()     ```     and the `d...

[View in documentation](modular_model_converter.py_docs.md)

### `from`

Occurrences: 80

Context: ...ssing as mp import os import re import subprocess from abc import ABC, abstractmethod from collections i...

[View in documentation](modular_model_converter.py_docs.md)

### `full_module`

Occurrences: 2

Context: ...ame="transformers"                     )          full_module = needed_imports + new_body         new_module = ...

[View in documentation](modular_model_converter.py_docs.md)

### `full_parent_class_name`

Occurrences: 5

Context: ...s_call_to_parent_class(updated_node):             full_parent_class_name = get_full_attribute_name(updated_node.func.value...

[View in documentation](modular_model_converter.py_docs.md)

### `full_path`

Occurrences: 5

Context: ...     if os.sep not in model_name:                 full_path = os.path.join("src", "transformers", "models", m...

[View in documentation](modular_model_converter.py_docs.md)

### `func_name`

Occurrences: 8

Context: ...o a parent class function, such as `module.Parent.func_name(...)`"""         return m.matches(node, m.Call(fu...

[View in documentation](modular_model_converter.py_docs.md)

### `function`

Occurrences: 23

Context: ...er `node` corresponds to a call to a parent class function, such as `module.Parent.func_name(...)`"""       ...

[View in documentation](modular_model_converter.py_docs.md)

### `functools`

Occurrences: 1

Context: ...llections import Counter, defaultdict, deque from functools import partial  import libcst as cst from create_...

[View in documentation](modular_model_converter.py_docs.md)

### `get_cased_name`

Occurrences: 6

Context: ...   return compiled_regex.sub(replace, text)   def get_cased_name(lowercase_name: str) -> str:     """From a model ...

[View in documentation](modular_model_converter.py_docs.md)

### `get_class_node_and_dependencies`

Occurrences: 2

Context: ... return corrected_dependencies, new_imports   def get_class_node_and_dependencies(     modular_mapper: ModularFileMapper, class_nam...

[View in documentation](modular_model_converter.py_docs.md)

### `get_full_attribute_name`

Occurrences: 4

Context: ...s not None)             )         )     ] )   def get_full_attribute_name(node: cst.Attribute | cst.Name) -> str | None:   ...

[View in documentation](modular_model_converter.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...to import CONFIG_MAPPING_NAMES   logger = logging.get_logger(__name__)   AUTO_GENERATED_MESSAGE = """#        ...

[View in documentation](modular_model_converter.py_docs.md)

### `get_lowercase_name`

Occurrences: 4

Context: ...title() for x in lowercase_name.split("_"))   def get_lowercase_name(cased_name: str) -> str:     """From a model name...

[View in documentation](modular_model_converter.py_docs.md)

### `get_metadata`

Occurrences: 5

Context: ... mappings.         """         parent_node = self.get_metadata(cst.metadata.ParentNodeProvider, node)         si...

[View in documentation](modular_model_converter.py_docs.md)

### `get_module_source_from_name`

Occurrences: 3

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 """   def get_module_source_from_name(module_name: str) -> str:     # Extract the sourc...

[View in documentation](modular_model_converter.py_docs.md)

### `get_needed_imports`

Occurrences: 2

Context: ...])         imports_to_keep.append(new_node)   def get_needed_imports(body: dict[str, dict], all_imports: list[cst.CSTN...

[View in documentation](modular_model_converter.py_docs.md)

### `glob`

Occurrences: 5

Context: ...tations under the License. import argparse import glob import importlib import multiprocessing as mp imp...

[View in documentation](modular_model_converter.py_docs.md)

### `global_names`

Occurrences: 8

Context: ...dependencies that are shared with the set of     `global_names`.     """      def __init__(         self, class_...

[View in documentation](modular_model_converter.py_docs.md)

### `global_nodes`

Occurrences: 23

Context: ...ClassDependencyMapper(node.name.value, set(mapper.global_nodes.keys()), objects_imported_from_modeling)     temp...

[View in documentation](modular_model_converter.py_docs.md)

### `global_objects`

Occurrences: 2

Context: ...rging operations have been finalized!!"""         global_objects = set(self.global_nodes.keys())         for objec...

[View in documentation](modular_model_converter.py_docs.md)

### `has_prefix_collision`

Occurrences: 2

Context: ...te warning depending on the situation             has_prefix_collision = f"\nclass {old_model_name_prefix}" in get_modul...

[View in documentation](modular_model_converter.py_docs.md)

### `image_processing`

Occurrences: 6

Context: ...tion",     "tokenization",     "processing",     "image_processing.*_fast",     "image_processing",     "video_proce...

[View in documentation](modular_model_converter.py_docs.md)

### `import_module`

Occurrences: 19

Context: ... `from ... import initialization as init`         import_module = self.python_module.code_for_node(node.module) i...

[View in documentation](modular_model_converter.py_docs.md)

### `import_node`

Occurrences: 5

Context: ...difies `added_names` in-place accordingly."""     import_node = node.body[0]     names_to_keep = []     for nam...

[View in documentation](modular_model_converter.py_docs.md)

### `import_ref_count`

Occurrences: 4

Context: ...rovider).values())     unused_imports = set()     import_ref_count = defaultdict(lambda: 0)     for scope in scopes:...

[View in documentation](modular_model_converter.py_docs.md)

### `import_statement`

Occurrences: 12

Context: ...odule) if node.module is not None else ""         import_statement = "." * len(node.relative) + import_module       ...

[View in documentation](modular_model_converter.py_docs.md)

### `import_to_skip`

Occurrences: 4

Context: ...len(node.relative) + import_module         if any(import_to_skip in import_statement for import_to_skip in IMPORTS...

[View in documentation](modular_model_converter.py_docs.md)

### `imported_object`

Occurrences: 6

Context: ...patterns}).*", import_statement):             for imported_object in node.names:                 # If an alias is p...

[View in documentation](modular_model_converter.py_docs.md)

### `imported_objects`

Occurrences: 3

Context: ...encies graph if they will be imported already     imported_objects = modular_mapper.imported_objects_per_file[file_t...

[View in documentation](modular_model_converter.py_docs.md)

### `imported_objects_per_file`

Occurrences: 4

Context: ...we save them per file type, not file         self.imported_objects_per_file = defaultdict(set)         for file, mapper in se...

[View in documentation](modular_model_converter.py_docs.md)

### `importlib`

Occurrences: 2

Context: ...r the License. import argparse import glob import importlib import multiprocessing as mp import os import re ...

[View in documentation](modular_model_converter.py_docs.md)

### `imports_to_keep`

Occurrences: 8

Context: ...Node, unused_imports: set[str], added_names: set, imports_to_keep: list[cst.CSTNode] ):     """Insert the new `node...

[View in documentation](modular_model_converter.py_docs.md)

### `indexed_variable`

Occurrences: 6

Context: ...ple_top_level_variable_indexing):                 indexed_variable = node.body[0].targets[0].target.value.value     ...

[View in documentation](modular_model_converter.py_docs.md)

### `infer_new_model_name`

Occurrences: 2

Context: ...  self.renamers = {}         name_prefixes = self.infer_new_model_name()         for file, module in self.model_specific...

[View in documentation](modular_model_converter.py_docs.md)

### `initial_checked_dependencies`

Occurrences: 7

Context: ...     initial_dependencies: set | None = None,     initial_checked_dependencies: set | None = None,     return_parent: bool = Fal...

[View in documentation](modular_model_converter.py_docs.md)

### `initial_dependencies`

Occurrences: 10

Context: ...r, set],     start_entity: str | None = None,     initial_dependencies: set | None = None,     initial_checked_dependenc...

[View in documentation](modular_model_converter.py_docs.md)

### `initialization`

Occurrences: 3

Context: ...for fully relative imports, e.g. `from ... import initialization as init`         import_module = self.python_modu...

[View in documentation](modular_model_converter.py_docs.md)

### `insert_idx`

Occurrences: 5

Context: ...` is a dict with the following structure `{str: {"insert_idx": int, "node": cst.CSTNode}}`.     Note: we need ...

[View in documentation](modular_model_converter.py_docs.md)

### `instead`

Occurrences: 9

Context: ...   python's standards and use `super().func(...)` instead of `Parent.func(self, ...)`.     """      def __i...

[View in documentation](modular_model_converter.py_docs.md)

### `inverse_mapping`

Occurrences: 3

Context: ...e lowercase name in the format `my_model`."""     inverse_mapping = {value: key for key, value in CONFIG_MAPPING_NA...

[View in documentation](modular_model_converter.py_docs.md)

### `is_call_to_parent_class`

Occurrences: 2

Context: ...tr]):         self.new_bases = new_bases      def is_call_to_parent_class(self, node: cst.SimpleStatementLine):         """...

[View in documentation](modular_model_converter.py_docs.md)

### `is_call_to_super`

Occurrences: 2

Context: ...           break         return new_body      def is_call_to_super(self, node: cst.BaseStatement, func_name: str):  ...

[View in documentation](modular_model_converter.py_docs.md)

### `itself`

Occurrences: 2

Context: ...             idx += 1             # Add the class itself (it can sometimes already be present if the order...

[View in documentation](modular_model_converter.py_docs.md)

### `kwarg_name`

Occurrences: 3

Context: ...g with all the original modeling ones             kwarg_name = getattr(modular_node.params, "star_kwarg", None...

[View in documentation](modular_model_converter.py_docs.md)

### `layout_xlm`

Occurrences: 1

Context: ...g defined. Should be in the format of `llama` or `layout_xlm` or `phi3`          self.model_specific_imported_...

[View in documentation](modular_model_converter.py_docs.md)

### `leave_Call`

Occurrences: 1

Context: ...ribute(value=m.Name() | m.Attribute())))      def leave_Call(self, original_node: cst.Call, updated_node: cst....

[View in documentation](modular_model_converter.py_docs.md)

### `leave_ClassDef`

Occurrences: 1

Context: ...    self.current_class = node.name.value      def leave_ClassDef(self, node):         self.current_class = None   ...

[View in documentation](modular_model_converter.py_docs.md)

### `leave_FunctionDef`

Occurrences: 2

Context: ..._call_node) | m.Expr(super_call_node)]))      def leave_FunctionDef(self, original_node: cst.FunctionDef, updated_nod...

[View in documentation](modular_model_converter.py_docs.md)

### `leave_ImportFrom`

Occurrences: 1

Context: ...pdated_node)         return updated_node      def leave_ImportFrom(self, original_node, updated_node):         """  ...

[View in documentation](modular_model_converter.py_docs.md)

### `leave_Module`

Occurrences: 3

Context: ...self.current_assignment].add(node.value)      def leave_Module(self, node):         """When leaving the module, ...

[View in documentation](modular_model_converter.py_docs.md)

### `leave_Name`

Occurrences: 1

Context: ...eplace_name(original_node, updated_node)      def leave_Name(self, original_node, updated_node):         if no...

[View in documentation](modular_model_converter.py_docs.md)

### `leave_SimpleStatementLine`

Occurrences: 1

Context: ...               self.imports.append(node)      def leave_SimpleStatementLine(self, node):         # No need to check for the p...

[View in documentation](modular_model_converter.py_docs.md)

### `leave_xxx`

Occurrences: 1

Context: ...s common visiting patterns (i.e. common visit_xxx/leave_xxx functions) between the modular file and the     m...

[View in documentation](modular_model_converter.py_docs.md)

### `left_hand_side`

Occurrences: 3

Context: ...mple_top_level_assign_structure):                 left_hand_side = node.body[0].targets[0].target.value           ...

[View in documentation](modular_model_converter.py_docs.md)

### `level_files`

Occurrences: 2

Context: ...find_priority_list(files_to_parse)     if sum(len(level_files) for level_files in ordered_files) != len(files_t...

[View in documentation](modular_model_converter.py_docs.md)

### `libcst`

Occurrences: 4

Context: ...dict, deque from functools import partial  import libcst as cst from create_dependency_mapping import find...

[View in documentation](modular_model_converter.py_docs.md)

### `libcst.metadata`

Occurrences: 1

Context: ... CSTVisitor from libcst import matchers as m from libcst.metadata import MetadataWrapper, ParentNodeProvider, Posit...

[View in documentation](modular_model_converter.py_docs.md)

### `logging`

Occurrences: 2

Context: ...e_import_to_absolute, )  from transformers import logging from transformers.models.auto.configuration_auto ...

[View in documentation](modular_model_converter.py_docs.md)

### `lowercase_name`

Occurrences: 5

Context: ...led_regex.sub(replace, text)   def get_cased_name(lowercase_name: str) -> str:     """From a model name in lowerca...

[View in documentation](modular_model_converter.py_docs.md)

### `mamba_ssm`

Occurrences: 1

Context: ...Also, no replaces on absolute imports (e.g. `from mamba_ssm import ...`)         """         if len(original_...

[View in documentation](modular_model_converter.py_docs.md)

### `mapper`

Occurrences: 32

Context: ...endencies_for_class_node(     node: cst.ClassDef, mapper: "ModuleMapper", objects_imported_from_modeling: ...

[View in documentation](modular_model_converter.py_docs.md)

### `match_pattern`

Occurrences: 2

Context: ...ch, we match by default to `modeling`     """     match_pattern = "|".join(TYPE_TO_FILE_TYPE.keys())     # We rem...

[View in documentation](modular_model_converter.py_docs.md)

### `match_patterns`

Occurrences: 5

Context: ...ern joining every possible file type         self.match_patterns = "|".join(ALL_FILE_TYPES)         # fmt: on     ...

[View in documentation](modular_model_converter.py_docs.md)

### `matched_pattern`

Occurrences: 5

Context: ...ASE | re.DOTALL)      def replace(match):         matched_pattern = match.group(1)         next_char = match.group(...

[View in documentation](modular_model_converter.py_docs.md)

### `matchers`

Occurrences: 1

Context: ...st import ClassDef, CSTVisitor from libcst import matchers as m from libcst.metadata import MetadataWrapper,...

[View in documentation](modular_model_converter.py_docs.md)

### `merge_model_specific_imports`

Occurrences: 2

Context: ...finitions found in the visited files         self.merge_model_specific_imports(self.visited_modules)          # 3. compute the n...

[View in documentation](modular_model_converter.py_docs.md)

### `merge_modular_dependencies`

Occurrences: 2

Context: ...ed_from_modeling             }         )      def merge_modular_dependencies(self, classes, functions, assignments, object_map...

[View in documentation](modular_model_converter.py_docs.md)

### `merged_dependencies`

Occurrences: 10

Context: ...           original_dependencies = []             merged_dependencies = []             # We need to differentiate betwe...

[View in documentation](modular_model_converter.py_docs.md)

### `method`

Occurrences: 11

Context: ...body, new_statements):         """         Helper method to update the body by removing duplicates before ...

[View in documentation](modular_model_converter.py_docs.md)

### `methods`

Occurrences: 10

Context: ...unravel all calls to `super().func(...)` in class methods by the explicit parent's     code. It will also i...

[View in documentation](modular_model_converter.py_docs.md)

### `missing_dependencies`

Occurrences: 8

Context: ...stractmethod     def compute_relative_order(self, missing_dependencies: set) -> dict[str, int]:         raise NotImpleme...

[View in documentation](modular_model_converter.py_docs.md)

### `model_directory`

Occurrences: 3

Context: ...odeling_files(modular_file, converted_files)      model_directory = os.path.dirname(modular_file)     modular_loc =...

[View in documentation](modular_model_converter.py_docs.md)

### `model_name`

Occurrences: 22

Context: ...cessing", }   def find_file_type(class_name: str, model_name: str) -> str:     """Based on a class name, find ...

[View in documentation](modular_model_converter.py_docs.md)

### `model_specific_bases`

Occurrences: 3

Context: ...eption was already raised if this has len > 1     model_specific_bases = [         k.value.value for k in node.bases if ...

[View in documentation](modular_model_converter.py_docs.md)

### `model_specific_imported_objects`

Occurrences: 8

Context: ...f `llama` or `layout_xlm` or `phi3`          self.model_specific_imported_objects: dict[str, str] = {}  # e.g. {"LlamaModel": "tran...

[View in documentation](modular_model_converter.py_docs.md)

### `model_specific_modules`

Occurrences: 6

Context: ...ormers.models.llama.modeling_llama"}         self.model_specific_modules: dict[str, cst.Module] = {}  # e.g. {"transformer...

[View in documentation](modular_model_converter.py_docs.md)

### `modeling`

Occurrences: 35

Context: ...tial file types to create ALL_FILE_TYPES = (     "modeling",     "configuration",     "tokenization",     "p...

[View in documentation](modular_model_converter.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...odeling files IMPORTS_TO_SKIP_IN_MODULAR = ("auto.modeling_auto",)   def append_new_import_node(     node: cst.CS...

[View in documentation](modular_model_converter.py_docs.md)

### `modeling_bases`

Occurrences: 6

Context: ..., class_node in self.classes.items():             modeling_bases = [                 k.value.value for k in class_...

[View in documentation](modular_model_converter.py_docs.md)

### `modeling_docstring`

Occurrences: 2

Context: ...       # Compute new method docstring             modeling_docstring = [node_ for node_ in node.body.body if m.matches...

[View in documentation](modular_model_converter.py_docs.md)

### `modeling_llama`

Occurrences: 6

Context: ..."A mapper designed to parse modeling files (like `modeling_llama.py`). When encountering such a file     in the `m...

[View in documentation](modular_model_converter.py_docs.md)

### `modeling_newname`

Occurrences: 1

Context: ...on, `NewNameTextConfig` would be imported in the `modeling_newname.py` as well as     `configuration_newname.py`, be...

[View in documentation](modular_model_converter.py_docs.md)

### `modeling_xxx`

Occurrences: 1

Context: ...s imported from neighbor modeling files (e.g. in `modeling_xxx.py, we have         `from .configuration_xxx impo...

[View in documentation](modular_model_converter.py_docs.md)

### `modular_add_function`

Occurrences: 1

Context: ...              # and `examples/modular-tranformers/modular_add_function.py` for examples                 recursive_depend...

[View in documentation](modular_model_converter.py_docs.md)

### `modular_class_attributes`

Occurrences: 4

Context: ...attributes[node.body[0].target.value] = node      modular_class_attributes = {}     for node in modular_class_node.body.body...

[View in documentation](modular_model_converter.py_docs.md)

### `modular_class_node`

Occurrences: 12

Context: ... replace_class_node(     mapper: ModelFileMapper, modular_class_node: cst.ClassDef, renamed_super_class: str, original...

[View in documentation](modular_model_converter.py_docs.md)

### `modular_docstring`

Occurrences: 5

Context: ...body if m.matches(node, DOCSTRING_NODE)     ]     modular_docstring = [node for node in modular_class_node.body.body ...

[View in documentation](modular_model_converter.py_docs.md)

### `modular_file`

Occurrences: 17

Context: ...return stdout.decode()   def convert_modular_file(modular_file: str, source_library: str | None = "transformers"...

[View in documentation](modular_model_converter.py_docs.md)

### `modular_file_start_lines`

Occurrences: 4

Context: ... = sorted(merged_dependencies, key=lambda x: self.modular_file_start_lines[x])              # Add all original node first, t...

[View in documentation](modular_model_converter.py_docs.md)

### `modular_integrations`

Occurrences: 1

Context: ...odeProvider, PositionProvider, ScopeProvider from modular_integrations import (     EXCLUDED_EXTERNAL_FILES,     Absolut...

[View in documentation](modular_model_converter.py_docs.md)

### `modular_llama`

Occurrences: 1

Context: ...""This is a Mapper to visit a modular file (like `modular_llama.py`). It visits the whole file, recording depende...

[View in documentation](modular_model_converter.py_docs.md)

### `modular_loc`

Occurrences: 3

Context: ...del_directory = os.path.dirname(modular_file)     modular_loc = count_loc(modular_file)      autogenerated_file...

[View in documentation](modular_model_converter.py_docs.md)

### `modular_mapper`

Occurrences: 24

Context: ...mports   def get_class_node_and_dependencies(     modular_mapper: ModularFileMapper, class_name: str, node: cst.CS...

[View in documentation](modular_model_converter.py_docs.md)

### `modular_methods`

Occurrences: 15

Context: ...ling_methods: dict[str, cst.FunctionDef],         modular_methods: dict[str, cst.FunctionDef],         new_bases: l...

[View in documentation](modular_model_converter.py_docs.md)

### `modular_node`

Occurrences: 12

Context: ... corresponding method node in modular             modular_node = modular_methods[name]              # If we matc...

[View in documentation](modular_model_converter.py_docs.md)

### `modular_params`

Occurrences: 2

Context: ...e: k for k in node.params.params}                 modular_params = {k.name.value: k for k in new_params.params[1:]...

[View in documentation](modular_model_converter.py_docs.md)

### `modular_switch_function`

Occurrences: 1

Context: ...nherited class. See `examples/modular-tranformers/modular_switch_function.py`                 # and `examples/modular-tranf...

[View in documentation](modular_model_converter.py_docs.md)

### `modular_xxx`

Occurrences: 6

Context: ...xample:     Given the following structure in the `modular_xxx.py` file:     ```     def foo1():         pass   ...

[View in documentation](modular_model_converter.py_docs.md)

### `modular_xxxx`

Occurrences: 2

Context: ...les",         nargs="*",         help="A list of `modular_xxxx` files that should be converted to single model f...

[View in documentation](modular_model_converter.py_docs.md)

### `module`

Occurrences: 46

Context: ...r) -> str:     # Extract the source code from the module name     spec = importlib.util.find_spec(module_n...

[View in documentation](modular_model_converter.py_docs.md)

### `module_mapper`

Occurrences: 4

Context: ...s                 }                 for filename, module_mapper in self.visited_modules.items():                 ...

[View in documentation](modular_model_converter.py_docs.md)

### `module_name`

Occurrences: 3

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 """   def get_module_source_from_name(module_name: str) -> str:     # Extract the source code from ...

[View in documentation](modular_model_converter.py_docs.md)

### `most_common`

Occurrences: 2

Context: ... > 1:                 _, total = prefixes_counter.most_common(1)[0]                 most_used_entities = [name ...

[View in documentation](modular_model_converter.py_docs.md)

### `most_used_entities`

Occurrences: 3

Context: ...refixes_counter.most_common(1)[0]                 most_used_entities = [name for name, count in prefixes_counter.most_...

[View in documentation](modular_model_converter.py_docs.md)

### `multiple`

Occurrences: 6

Context: ...orted, because some import may be duplicated from multiple sources     # or be both protected and unprotecte...

[View in documentation](modular_model_converter.py_docs.md)

### `multiprocessing`

Occurrences: 1

Context: ...port argparse import glob import importlib import multiprocessing as mp import os import re import subprocess from ...

[View in documentation](modular_model_converter.py_docs.md)

### `my_model`

Occurrences: 2

Context: ... """From a model name in lowercase in the format `my_model`, return the cased name in the format `MyModel`."...

[View in documentation](modular_model_converter.py_docs.md)

### `my_new_model`

Occurrences: 3

Context: ...uld take into account name like `MyNewModel`, or `my_new_model`. Without using the AUTO_MAPPING.     Supported r...

[View in documentation](modular_model_converter.py_docs.md)

### `name`

Occurrences: 96

Context: ...tr:     # Extract the source code from the module name     spec = importlib.util.find_spec(module_name) ...

[View in documentation](modular_model_converter.py_docs.md)

### `name_prefixes`

Occurrences: 2

Context: ...d_modules = {}         self.renamers = {}         name_prefixes = self.infer_new_model_name()         for file, m...

[View in documentation](modular_model_converter.py_docs.md)

### `name_value`

Occurrences: 4

Context: ...p = []     for name in import_node.names:         name_value = name.evaluated_alias or name.evaluated_name    ...

[View in documentation](modular_model_converter.py_docs.md)

### `names`

Occurrences: 15

Context: ...apping from entities (usually function/assignment names), to immediate dependencies. That is, for functio...

[View in documentation](modular_model_converter.py_docs.md)

### `names_to_keep`

Occurrences: 4

Context: ...ccordingly."""     import_node = node.body[0]     names_to_keep = []     for name in import_node.names:         n...

[View in documentation](modular_model_converter.py_docs.md)

### `needed_imports`

Occurrences: 3

Context: ...ems(), key=lambda x: x[1]["insert_idx"])]         needed_imports = get_needed_imports(body, all_imports)          ...

[View in documentation](modular_model_converter.py_docs.md)

### `neighbor`

Occurrences: 1

Context: ...     """This keeps track of objects imported from neighbor modeling files (e.g. in `modeling_xxx.py, we have...

[View in documentation](modular_model_converter.py_docs.md)

### `new_alls`

Occurrences: 2

Context: ...ll_to_add[file] += [class_name]         for file, new_alls in all_all_to_add.items():             new_node =...

[View in documentation](modular_model_converter.py_docs.md)

### `new_args`

Occurrences: 2

Context: ...argument is 'self', and remove it                 new_args = (                     updated_node.args[1:]    ...

[View in documentation](modular_model_converter.py_docs.md)

### `new_base`

Occurrences: 3

Context: ...nal_base in original_modeling_node.bases:         new_base = original_base         # we only potentially swi...

[View in documentation](modular_model_converter.py_docs.md)

### `new_bases`

Occurrences: 10

Context: ...per().func(...)`.     """      def __init__(self, new_bases: list[str]):         self.new_bases = new_bases  ...

[View in documentation](modular_model_converter.py_docs.md)

### `new_body`

Occurrences: 28

Context: ...d_new_body      def _fix_post_init_location(self, new_body: list[cst.CSTNode]):         """Fix the location ...

[View in documentation](modular_model_converter.py_docs.md)

### `new_class_attributes`

Occurrences: 2

Context: ...ally override some with values in the modular     new_class_attributes = list({**original_modeling_class_attributes, **m...

[View in documentation](modular_model_converter.py_docs.md)

### `new_class_bases`

Occurrences: 4

Context: ...in all_bases if base != original_super_class]     new_class_bases = []     for original_base in original_modeling_n...

[View in documentation](modular_model_converter.py_docs.md)

### `new_class_body`

Occurrences: 4

Context: ...ode)      # Recreate the whole new class body     new_class_body = new_class_docstring + new_class_attributes + ne...

[View in documentation](modular_model_converter.py_docs.md)

### `new_class_decorators`

Occurrences: 2

Context: ...s decorators redefined in modular file if any     new_class_decorators = (         modular_class_node.decorators if len(...

[View in documentation](modular_model_converter.py_docs.md)

### `new_class_docstring`

Occurrences: 2

Context: ...if any, else original modeling code docstring     new_class_docstring = modular_docstring if len(modular_docstring) > 0...

[View in documentation](modular_model_converter.py_docs.md)

### `new_class_methods`

Occurrences: 4

Context: ...     modular_methods[node.name.value] = node      new_class_methods = []     # Iterate over the methods of the origin...

[View in documentation](modular_model_converter.py_docs.md)

### `new_class_name`

Occurrences: 5

Context: ...ing from `PaliGemmaForConditionalGeneration`)     new_class_name = modular_class_node.name      # If the new class...

[View in documentation](modular_model_converter.py_docs.md)

### `new_decorators`

Occurrences: 2

Context: ...ular if any, else original decorators             new_decorators = modular_node.decorators if len(modular_node.dec...

[View in documentation](modular_model_converter.py_docs.md)

### `new_dependencies`

Occurrences: 7

Context: ...resent in the `dependencies`.         """         new_dependencies = dependencies.copy()         # Go through the se...

[View in documentation](modular_model_converter.py_docs.md)

### `new_file_name`

Occurrences: 2

Context: ...it(".*")[-1] if ".*" in file_type else ""         new_file_name = modular_file.replace("modular_", f"{file_name_p...

[View in documentation](modular_model_converter.py_docs.md)

### `new_import`

Occurrences: 3

Context: ...ibrary (e.g. optimum-habana)             for key, new_import in new_imports.items():                 new_impor...

[View in documentation](modular_model_converter.py_docs.md)

### `new_imports`

Occurrences: 14

Context: ...rected_dependencies = new_dependencies.copy()     new_imports = {}     for class_name in class_dependencies:   ...

[View in documentation](modular_model_converter.py_docs.md)

### `new_imports_code`

Occurrences: 2

Context: ...strip() not in all_imports_code         ]         new_imports_code = {mapper.python_module.code_for_node(node).strip...

[View in documentation](modular_model_converter.py_docs.md)

### `new_module`

Occurrences: 2

Context: ...  full_module = needed_imports + new_body         new_module = cst.Module(body=full_module, header=modular_map...

[View in documentation](modular_model_converter.py_docs.md)

### `new_name`

Occurrences: 21

Context: ...is not part of a model name and result should be `new_name`.upper()         if len(patterns) == 2 and matche...

[View in documentation](modular_model_converter.py_docs.md)

### `new_name_node`

Occurrences: 2

Context: ... > 0 and suffix[0].isupper():                     new_name_node = original_base.value.with_changes(value=addition...

[View in documentation](modular_model_converter.py_docs.md)

### `new_node`

Occurrences: 14

Context: ...eturn None         name = node.attr.value         new_node = node.value         while m.matches(new_node, m....

[View in documentation](modular_model_converter.py_docs.md)

### `new_node_dependencies`

Occurrences: 5

Context: ...ll immediate dependencies of the new node         new_node_dependencies = augmented_dependencies_for_class_node(updated_n...

[View in documentation](modular_model_converter.py_docs.md)

### `new_param_list`

Occurrences: 2

Context: ...k for k in new_params.params[1:]}                 new_param_list = list({**original_modeling_params, **modular_par...

[View in documentation](modular_model_converter.py_docs.md)

### `new_params`

Occurrences: 5

Context: ...e arguments as defined in the modular             new_params = modular_node.params              # If using the...

[View in documentation](modular_model_converter.py_docs.md)

### `new_pattern`

Occurrences: 3

Context: ...oup(1)         next_char = match.group(2)         new_pattern = patterns.get(matched_pattern, default_name)    ...

[View in documentation](modular_model_converter.py_docs.md)

### `new_replacement_class`

Occurrences: 2

Context: ... temp_module = cst.Module(body=[result_node])     new_replacement_class = temp_module.visit(         ReplaceSuperCallTran...

[View in documentation](modular_model_converter.py_docs.md)

### `new_return_annotation`

Occurrences: 2

Context: ... any, else original return annotation             new_return_annotation = modular_node.returns if modular_node.returns el...

[View in documentation](modular_model_converter.py_docs.md)

### `new_source`

Occurrences: 2

Context: ...ex = rf"({patterns})_{self.new_name}"             new_source = re.sub(                 regex, lambda m: f"{m.g...

[View in documentation](modular_model_converter.py_docs.md)

### `new_statements`

Occurrences: 11

Context: ..._bases)      def update_body(self, existing_body, new_statements):         """         Helper method to update the...

[View in documentation](modular_model_converter.py_docs.md)

### `next_char`

Occurrences: 3

Context: ...         matched_pattern = match.group(1)         next_char = match.group(2)         new_pattern = patterns.g...

[View in documentation](modular_model_converter.py_docs.md)

### `node`

Occurrences: 258

Context: ...)         )     ] )   def get_full_attribute_name(node: cst.Attribute | cst.Name) -> str | None:     """...

[View in documentation](modular_model_converter.py_docs.md)

### `node_name`

Occurrences: 6

Context: ...ster the node with a "fake" name)                 node_name = self.python_module.code_for_node(node)         ...

[View in documentation](modular_model_converter.py_docs.md)

### `node_recursive_dependencies_mapping`

Occurrences: 2

Context: ...y_mapping.get(object_name, set())                 node_recursive_dependencies_mapping = {                     dep: visited_module.globa...

[View in documentation](modular_model_converter.py_docs.md)

### `nodes`

Occurrences: 28

Context: ...    successive value of an Attribute are not Name nodes, return `None`."""     if m.matches(node, m.Name(...

[View in documentation](modular_model_converter.py_docs.md)

### `nodes_to_add`

Occurrences: 8

Context: ...e_relative_order(all_dependencies_to_add)         nodes_to_add = {             dep: (relative_dependency_order[d...

[View in documentation](modular_model_converter.py_docs.md)

### `num_workers`

Occurrences: 5

Context: ... file",     )     parser.add_argument(         "--num_workers",         "-w",         default=-1,         type=...

[View in documentation](modular_model_converter.py_docs.md)

### `object_dependency_mapping`

Occurrences: 19

Context: ...global scope function names to Nodes         self.object_dependency_mapping = defaultdict(set)          # immediate function/...

[View in documentation](modular_model_converter.py_docs.md)

### `object_mapping`

Occurrences: 10

Context: ...unctions(self, functions: dict[str, cst.CSTNode], object_mapping: dict[str, set]):         """Update the global no...

[View in documentation](modular_model_converter.py_docs.md)

### `object_name`

Occurrences: 24

Context: ...jects = set(self.global_nodes.keys())         for object_name, dependencies in self.object_dependency_mapping.i...

[View in documentation](modular_model_converter.py_docs.md)

### `object_recursive_dependency_mapping`

Occurrences: 8

Context: ...d assignment dependencies are stored in     `self.object_recursive_dependency_mapping` (can be computed by `_compute_recursive_object_d...

[View in documentation](modular_model_converter.py_docs.md)

### `objects_imported_from_modeling`

Occurrences: 12

Context: ...   self, class_name: str, global_names: set[str], objects_imported_from_modeling: set[str] | None = None     ):         super().__...

[View in documentation](modular_model_converter.py_docs.md)

### `old_cased_model_name`

Occurrences: 2

Context: ... used without collisions in the names             old_cased_model_name = get_cased_name(file.split(".")[-2])            ...

[View in documentation](modular_model_converter.py_docs.md)

### `old_model_name_prefix`

Occurrences: 2

Context: ...= get_cased_name(file.split(".")[-2])             old_model_name_prefix = final_name.replace(cased_default_name, old_case...

[View in documentation](modular_model_converter.py_docs.md)

### `old_name`

Occurrences: 10

Context: ...Transformer):     """A transformer that replaces `old_name` with `new_name` in comments, string and any refe...

[View in documentation](modular_model_converter.py_docs.md)

### `only_doc`

Occurrences: 5

Context: ...new_name: str, original_new_model_name: str = "", only_doc: bool = False):         super().__init__()       ...

[View in documentation](modular_model_converter.py_docs.md)

### `ordered_files`

Occurrences: 3

Context: ... necessarily converted after its dependencies     ordered_files, _ = find_priority_list(files_to_parse)     if su...

[View in documentation](modular_model_converter.py_docs.md)

### `original_base`

Occurrences: 6

Context: ...nal_super_class]     new_class_bases = []     for original_base in original_modeling_node.bases:         new_base...

[View in documentation](modular_model_converter.py_docs.md)

### `original_base_name`

Occurrences: 2

Context: ...tches(original_base.value, m.Name()):             original_base_name = original_base.value.value             for addit...

[View in documentation](modular_model_converter.py_docs.md)

### `original_body`

Occurrences: 2

Context: ..._body      def _fix_init_location(self, new_body, original_body):         """         Fix the location of the `su...

[View in documentation](modular_model_converter.py_docs.md)

### `original_dependencies`

Occurrences: 17

Context: ...class_name] & remaining_dependencies)             original_dependencies = []             merged_dependencies = []        ...

[View in documentation](modular_model_converter.py_docs.md)

### `original_modeling_class_attributes`

Occurrences: 4

Context: ...docstring      # Compute new class attributes     original_modeling_class_attributes = {}     for node in original_modeling_node.body....

[View in documentation](modular_model_converter.py_docs.md)

### `original_modeling_docstring`

Occurrences: 2

Context: ...tors     )      # Compute new class docstring     original_modeling_docstring = [         node for node in original_modeling_no...

[View in documentation](modular_model_converter.py_docs.md)

### `original_modeling_method_body`

Occurrences: 3

Context: ...e_statement_node, func_name):                     original_modeling_method_body = self.original_modeling_methods[func_name].body....

[View in documentation](modular_model_converter.py_docs.md)

### `original_modeling_methods`

Occurrences: 14

Context: ... self,         python_module: cst.Module,         original_modeling_methods: dict[str, cst.FunctionDef],         modular_meth...

[View in documentation](modular_model_converter.py_docs.md)

### `original_modeling_node`

Occurrences: 10

Context: ... bases for {modular_class_node.name.value}")      original_modeling_node = mapper.classes[renamed_super_class]     # Alway...

[View in documentation](modular_model_converter.py_docs.md)

### `original_modeling_params`

Occurrences: 2

Context: ...ame.name.value == "super_kwargs":                 original_modeling_params = {k.name.value: k for k in node.params.params}  ...

[View in documentation](modular_model_converter.py_docs.md)

### `original_new_model_name`

Occurrences: 5

Context: ... def __init__(self, old_name: str, new_name: str, original_new_model_name: str = "", only_doc: bool = False):         super...

[View in documentation](modular_model_converter.py_docs.md)

### `original_node`

Occurrences: 10

Context: ....only_doc = only_doc      def _replace_name(self, original_node, updated_node):         if re.findall(r"# Copied ...

[View in documentation](modular_model_converter.py_docs.md)

### `original_super_class`

Occurrences: 3

Context: ...ass_node: cst.ClassDef, renamed_super_class: str, original_super_class: str ) -> cst.ClassDef:     """     Replace a cla...

[View in documentation](modular_model_converter.py_docs.md)

### `other`

Occurrences: 8

Context: ...                 # `new_name.upper()` is just the other entry for `matched_pattern.lower()`, uppercased  ...

[View in documentation](modular_model_converter.py_docs.md)

### `other_files_dependencies`

Occurrences: 3

Context: ...x = 0          original_dependencies = []         other_files_dependencies = defaultdict(list)         for dep in sorted(mis...

[View in documentation](modular_model_converter.py_docs.md)

### `other_type_xxx`

Occurrences: 1

Context: ...elong to `type_xxx.py`, but is used somewhere in `other_type_xxx.py`     (e.g. as a type hint), but none of the vi...

[View in documentation](modular_model_converter.py_docs.md)

### `package_name`

Occurrences: 10

Context: ...      def __init__(self, python_module, new_name, package_name):         super().__init__(python_module)        ...

[View in documentation](modular_model_converter.py_docs.md)

### `parent_class_call_transformer`

Occurrences: 2

Context: ...e(base.value) for base in new_bases]         self.parent_class_call_transformer = ReplaceParentClassCallTransformer(new_bases)   ...

[View in documentation](modular_model_converter.py_docs.md)

### `parent_node`

Occurrences: 8

Context: ...updating dependency mappings.         """         parent_node = self.get_metadata(cst.metadata.ParentNodeProvid...

[View in documentation](modular_model_converter.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...efault: 'transformers')",     )     args = parser.parse_args()     # Both arg represent the same data, but as ...

[View in documentation](modular_model_converter.py_docs.md)

### `parse_module`

Occurrences: 2

Context: ...      ) from e                         tree = cst.parse_module(source_code)                         self.model_s...

[View in documentation](modular_model_converter.py_docs.md)

### `parse_statement`

Occurrences: 1

Context: ..._name}"             new_imports[class_name] = cst.parse_statement(import_statement)      return corrected_dependenc...

[View in documentation](modular_model_converter.py_docs.md)

### `partial`

Occurrences: 2

Context: ...Counter, defaultdict, deque from functools import partial  import libcst as cst from create_dependency_mapp...

[View in documentation](modular_model_converter.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...st.CSTNode]):         """Fix the location of the `post_init()` in the new body, if we added statements after ...

[View in documentation](modular_model_converter.py_docs.md)

### `prefix_model_name_mapping`

Occurrences: 3

Context: ...d collisions in dependencies.         """         prefix_model_name_mapping = defaultdict(Counter)         cased_default_name...

[View in documentation](modular_model_converter.py_docs.md)

### `prefixes_counter`

Occurrences: 9

Context: ...        final_name_mapping = {}         for file, prefixes_counter in prefix_model_name_mapping.items():            ...

[View in documentation](modular_model_converter.py_docs.md)

### `preserve_case_replace`

Occurrences: 3

Context: ...e_code = file.read()     return source_code   def preserve_case_replace(text, patterns: dict, default_name: str):     # C...

[View in documentation](modular_model_converter.py_docs.md)

### `protected_import_nodes`

Occurrences: 2

Context: ...nused_imports, added_names, imports_to_keep)      protected_import_nodes = [node for node in imports_to_keep if m.matches(...

[View in documentation](modular_model_converter.py_docs.md)

### `python_module`

Occurrences: 32

Context: ...     """      def __init__(         self,         python_module: cst.Module,         original_modeling_methods: d...

[View in documentation](modular_model_converter.py_docs.md)

### `recursive_dependencies`

Occurrences: 8

Context: ...ed to create         the recursive mapping, i.e. `recursive_dependencies = {"test": {"bar", "foo"}, "bar": {"foo}}`.      ...

[View in documentation](modular_model_converter.py_docs.md)

### `ref_count`

Occurrences: 2

Context: ...e, (cst.Import, cst.ImportFrom)):                 ref_count = len(assignment.references)                 name...

[View in documentation](modular_model_converter.py_docs.md)

### `regex_pattern`

Occurrences: 2

Context: ...reate a regex pattern to match all variations     regex_pattern = "|".join(re.escape(key) for key in patterns)   ...

[View in documentation](modular_model_converter.py_docs.md)

### `relative_dependency_order`

Occurrences: 6

Context: ...es=set(file_to_update.keys()),         )          relative_dependency_order = mapper.compute_relative_order(all_dependencies_...

[View in documentation](modular_model_converter.py_docs.md)

### `relative_order`

Occurrences: 8

Context: ...created based on the modular.         """         relative_order = {}         idx = 0         classes = sorted(   ...

[View in documentation](modular_model_converter.py_docs.md)

### `relative_path`

Occurrences: 12

Context: ...      This file was automatically generated from {relative_path}. #               Do NOT edit this file manually ...

[View in documentation](modular_model_converter.py_docs.md)

### `remaining_dependencies`

Occurrences: 8

Context: ...he relative order of the dependencies.")          remaining_dependencies = missing_dependencies.copy()          # Start by...

[View in documentation](modular_model_converter.py_docs.md)

### `renamed_module`

Occurrences: 2

Context: ...odel_name, new_name, self.model_name)             renamed_module = module.visit(renamer)             self.visited_...

[View in documentation](modular_model_converter.py_docs.md)

### `renamed_super_class`

Occurrences: 9

Context: ...odelFileMapper, modular_class_node: cst.ClassDef, renamed_super_class: str, original_super_class: str ) -> cst.ClassDef...

[View in documentation](modular_model_converter.py_docs.md)

### `replace`

Occurrences: 24

Context: ...tern})(.|$)", re.IGNORECASE | re.DOTALL)      def replace(match):         matched_pattern = match.group(1) ...

[View in documentation](modular_model_converter.py_docs.md)

### `replace_class_node`

Occurrences: 2

Context: ...common_suffix = ""     return common_suffix   def replace_class_node(     mapper: ModelFileMapper, modular_class_node:...

[View in documentation](modular_model_converter.py_docs.md)

### `replace_name`

Occurrences: 1

Context: ... @m.leave(m.SimpleString() | m.Comment())     def replace_name(self, original_node, updated_node):         retur...

[View in documentation](modular_model_converter.py_docs.md)

### `result_node`

Occurrences: 2

Context: ...efined modular methods with the unrolled code     result_node = original_modeling_node.with_changes(body=cst.In...

[View in documentation](modular_model_converter.py_docs.md)

### `return_parent`

Occurrences: 5

Context: ...tial_checked_dependencies: set | None = None,     return_parent: bool = False, ) -> list | set:     """Return all...

[View in documentation](modular_model_converter.py_docs.md)

### `rt_detr`

Occurrences: 1

Context: ...s is used somewhere before being defined like in `rt_detr`...)             if class_name in remaining_depen...

[View in documentation](modular_model_converter.py_docs.md)

### `ruffed_code`

Occurrences: 2

Context: ...(relative_path)                 )                 ruffed_code = run_ruff(header + module.code, True)           ...

[View in documentation](modular_model_converter.py_docs.md)

### `run_converter`

Occurrences: 2

Context: ...ent_less_code.split("\n") if line.strip()])   def run_converter(modular_file: str, source_library: str | None = "...

[View in documentation](modular_model_converter.py_docs.md)

### `run_ruff`

Occurrences: 3

Context: ... files[file] = new_module      return files   def run_ruff(code, check=False):     if check:         command...

[View in documentation](modular_model_converter.py_docs.md)

### `save_modeling_files`

Occurrences: 2

Context: ...{modular_file}, exiting")         return {}   def save_modeling_files(modular_file: str, converted_files: dict[str, str...

[View in documentation](modular_model_converter.py_docs.md)

### `short_name`

Occurrences: 2

Context: ...ply the change to the #                          {short_name} file directly. One of our CI enforces this. #   ...

[View in documentation](modular_model_converter.py_docs.md)

### `should`

Occurrences: 24

Context: ...         the file from the modular. If any change should be done, please apply the change to the #        ...

[View in documentation](modular_model_converter.py_docs.md)

### `should_check_statements`

Occurrences: 1

Context: ... func_name = updated_node.name.value         self.should_check_statements = False         if func_name in self.modular_meth...

[View in documentation](modular_model_converter.py_docs.md)

### `should_keep`

Occurrences: 2

Context: ...ignment, node in assignments.items():             should_keep = any(re.search(pattern, assignment) for pattern ...

[View in documentation](modular_model_converter.py_docs.md)

### `should_keep_if_not_none`

Occurrences: 2

Context: ...attern in ASSIGNMENTS_REGEX_TO_KEEP)              should_keep_if_not_none = any(                 re.search(pattern, assignm...

[View in documentation](modular_model_converter.py_docs.md)

### `simple_top_level_assign_structure`

Occurrences: 4

Context: ...ta(cst.metadata.ParentNodeProvider, node)         simple_top_level_assign_structure = m.SimpleStatementLine(             body=[m.Assi...

[View in documentation](modular_model_converter.py_docs.md)

### `simple_top_level_variable_indexing`

Occurrences: 4

Context: ...ssignTarget(target=m.Name())])]         )         simple_top_level_variable_indexing = m.SimpleStatementLine(             body=[m.Assi...

[View in documentation](modular_model_converter.py_docs.md)

### `sorted_dependencies`

Occurrences: 2

Context: ... in other_files_dependencies.items():             sorted_dependencies = sorted(dependencies, key=lambda x: self.start_l...

[View in documentation](modular_model_converter.py_docs.md)

### `source_code`

Occurrences: 4

Context: ...c.origin, "r", encoding="utf-8") as file:         source_code = file.read()     return source_code   def preser...

[View in documentation](modular_model_converter.py_docs.md)

### `source_library`

Occurrences: 13

Context: ...e()   def convert_modular_file(modular_file: str, source_library: str | None = "transformers") -> dict[str, str]: ...

[View in documentation](modular_model_converter.py_docs.md)

### `split_all_assignment`

Occurrences: 2

Context: ...usual_import_nodes + protected_import_nodes   def split_all_assignment(node: cst.CSTNode, model_name: str) -> dict[str, ...

[View in documentation](modular_model_converter.py_docs.md)

### `star_kwarg`

Occurrences: 3

Context: ...       kwarg_name = getattr(modular_node.params, "star_kwarg", None)             if kwarg_name and kwarg_name....

[View in documentation](modular_model_converter.py_docs.md)

### `start_entity`

Occurrences: 10

Context: ...cies(     dependency_mapping: dict[str, set],     start_entity: str | None = None,     initial_dependencies: set...

[View in documentation](modular_model_converter.py_docs.md)

### `start_index`

Occurrences: 10

Context: ...uper() at the very beginning.         """         start_index = 0         for i, node in enumerate(original_bod...

[View in documentation](modular_model_converter.py_docs.md)

### `start_lines`

Occurrences: 13

Context: ...g based on the position of the nodes         self.start_lines = {}         for id, node in self.global_nodes.it...

[View in documentation](modular_model_converter.py_docs.md)

### `start_lines_file_mapping`

Occurrences: 3

Context: ...      based on the visited files."""         self.start_lines_file_mapping = {}         self.added_objects_file_mapping = {}...

[View in documentation](modular_model_converter.py_docs.md)

### `statement`

Occurrences: 4

Context: ...o         `super()` (it needs to be the very last statement called)"""         # Fix the post_init() that has...

[View in documentation](modular_model_converter.py_docs.md)

### `statements`

Occurrences: 7

Context: ...the body by removing duplicates before adding new statements.         `existing_body` is the body of the origi...

[View in documentation](modular_model_converter.py_docs.md)

### `stmt_node`

Occurrences: 2

Context: ...s             new_statements = []             for stmt_node in node.body.body:                 append_new_imp...

[View in documentation](modular_model_converter.py_docs.md)

### `subprocess`

Occurrences: 5

Context: ... multiprocessing as mp import os import re import subprocess from abc import ABC, abstractmethod from collecti...

[View in documentation](modular_model_converter.py_docs.md)

### `super_call_node`

Occurrences: 3

Context: ... to a call to `super().func_name(...)`"""         super_call_node = m.Call(func=m.Attribute(value=m.Call(func=m.Nam...

[View in documentation](modular_model_converter.py_docs.md)

### `super_class`

Occurrences: 5

Context: ..._mapper.model_specific_imported_objects     ]     super_class = model_specific_bases[0] if len(model_specific_b...

[View in documentation](modular_model_converter.py_docs.md)

### `super_file_name`

Occurrences: 3

Context: ...lass node     if super_class is not None:         super_file_name = modular_mapper.model_specific_imported_objects[...

[View in documentation](modular_model_converter.py_docs.md)

### `super_kwargs`

Occurrences: 2

Context: ...odular_node.params              # If using the `**super_kwargs` syntax in modular, merge any existing modular ar...

[View in documentation](modular_model_converter.py_docs.md)

### `temp_module`

Occurrences: 9

Context: ... a class node based on the `global_names`."""     temp_module = cst.Module(body=[node])     visitor = ClassDepe...

[View in documentation](modular_model_converter.py_docs.md)

### `text_config`

Occurrences: 1

Context: ...aModel):         config = NewNameConfig()         text_config = NewNameTextConfig()         ...     ```     the...

[View in documentation](modular_model_converter.py_docs.md)

### `total_generated_loc`

Occurrences: 4

Context: ...d(file_path)      if autogenerated_files:         total_generated_loc = sum(count_loc(f) for f in autogenerated_files) ...

[View in documentation](modular_model_converter.py_docs.md)

### `towards`

Occurrences: 1

Context: ...ncy graph (because we never encountered an import towards this new class in any file).     For example imag...

[View in documentation](modular_model_converter.py_docs.md)

### `transformers`

Occurrences: 32

Context: ...     convert_relative_import_to_absolute, )  from transformers import logging from transformers.models.auto.conf...

[View in documentation](modular_model_converter.py_docs.md)

### `transformers.models.auto.configuration_auto`

Occurrences: 1

Context: ...bsolute, )  from transformers import logging from transformers.models.auto.configuration_auto import CONFIG_MAPPING_NAMES   logger = logging.ge...

[View in documentation](modular_model_converter.py_docs.md)

### `type_xxx`

Occurrences: 2

Context: ... in the `modular_xxx.py` file does not belong to `type_xxx.py`, but is used somewhere in `other_type_xxx.py`...

[View in documentation](modular_model_converter.py_docs.md)

### `unused_imports`

Occurrences: 7

Context: ...ef append_new_import_node(     node: cst.CSTNode, unused_imports: set[str], added_names: set, imports_to_keep: lis...

[View in documentation](modular_model_converter.py_docs.md)

### `update_body`

Occurrences: 3

Context: ...aceParentClassCallTransformer(new_bases)      def update_body(self, existing_body, new_statements):         """...

[View in documentation](modular_model_converter.py_docs.md)

### `updated_node`

Occurrences: 37

Context: ...y_doc      def _replace_name(self, original_node, updated_node):         if re.findall(r"# Copied from", updated...

[View in documentation](modular_model_converter.py_docs.md)

### `usual_import_nodes`

Occurrences: 2

Context: ...n imports_to_keep if m.matches(node, m.If())]     usual_import_nodes = [node for node in imports_to_keep if not m.matc...

[View in documentation](modular_model_converter.py_docs.md)

### `video_processing`

Occurrences: 3

Context: ..._processing.*_fast",     "image_processing",     "video_processing",     "feature_extraction", )   class ModuleMappe...

[View in documentation](modular_model_converter.py_docs.md)

### `visit_ClassDef`

Occurrences: 1

Context: ...               self.imports.append(node)      def visit_ClassDef(self, node: ClassDef) -> None:         """Record ...

[View in documentation](modular_model_converter.py_docs.md)

### `visit_FunctionDef`

Occurrences: 1

Context: ...d         self.current_assignment = None      def visit_FunctionDef(self, node):         parent_node = self.get_metad...

[View in documentation](modular_model_converter.py_docs.md)

### `visit_If`

Occurrences: 1

Context: ...            self.current_function = None      def visit_If(self, node):         # If we are inside a functio...

[View in documentation](modular_model_converter.py_docs.md)

### `visit_ImportFrom`

Occurrences: 2

Context: ...".join(ALL_FILE_TYPES)         # fmt: on      def visit_ImportFrom(self, node):         """This keeps track of objec...

[View in documentation](modular_model_converter.py_docs.md)

### `visit_Name`

Occurrences: 2

Context: ...objects_imported_from_modeling         )      def visit_Name(self, node):         if (             node.value ...

[View in documentation](modular_model_converter.py_docs.md)

### `visit_SimpleStatementLine`

Occurrences: 2

Context: ...ling.add(imported_object.evaluated_name)      def visit_SimpleStatementLine(self, node):         """         Global Assigns l...

[View in documentation](modular_model_converter.py_docs.md)

### `visit_and_merge_dependencies`

Occurrences: 3

Context: ...hould only be instantiated from the class method `visit_and_merge_dependencies`, which takes     care of correctly merging depen...

[View in documentation](modular_model_converter.py_docs.md)

### `visit_xxx`

Occurrences: 1

Context: ... It defines common visiting patterns (i.e. common visit_xxx/leave_xxx functions) between the modular file and...

[View in documentation](modular_model_converter.py_docs.md)

### `visited_module`

Occurrences: 13

Context: ...el_specific_imported_objects.items():             visited_module = visited_modules[file]             self.start_li...

[View in documentation](modular_model_converter.py_docs.md)

### `visited_modules`

Occurrences: 9

Context: ...e, visit it, and update dependencies         self.visited_modules = {}         self.renamers = {}         name_pref...

[View in documentation](modular_model_converter.py_docs.md)

### `which`

Occurrences: 22

Context: ...s, `self.cased_old_name` == `old_name.upper()` in which case this overwrite previous entry             se...

[View in documentation](modular_model_converter.py_docs.md)

### `with_changes`

Occurrences: 22

Context: ... self.cased_new_name)         return updated_node.with_changes(value=update)      @m.leave(m.SimpleString() | m....

[View in documentation](modular_model_converter.py_docs.md)

