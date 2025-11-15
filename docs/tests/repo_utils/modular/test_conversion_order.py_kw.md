# Keywords: test_conversion_order.py

**File**: `tests/repo_utils/modular/test_conversion_order.py`
**Keywords extracted**: 33

---

## Keyword Index

### `ConversionOrderTest`

Occurrences: 1

Context: ...")     return model1_index > model2_index   class ConversionOrderTest(unittest.TestCase):     def test_conversion_order...

[View in documentation](test_conversion_order.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...model2_index   class ConversionOrderTest(unittest.TestCase):     def test_conversion_order(self):         # ...

[View in documentation](test_conversion_order.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...ex is None or model2_index is None:         raise ValueError(f"Model {model1} or {model2} not found in {priori...

[View in documentation](test_conversion_order.py_docs.md)

### `appear_after`

Occurrences: 10

Context: ...ROOT, "seed_oss", "modular_seed_oss.py"), ]   def appear_after(model1: str, model2: str, priority_list: list[lis...

[View in documentation](test_conversion_order.py_docs.md)

### `create_dependency_mapping`

Occurrences: 2

Context: ...h.append(os.path.join(ROOT_DIR, "utils"))  import create_dependency_mapping  # noqa: E402   # This is equivalent to `all` in ...

[View in documentation](test_conversion_order.py_docs.md)

### `deformable_detr`

Occurrences: 1

Context: ...dular_colpali.py"),     os.path.join(MODEL_ROOT, "deformable_detr", "modular_deformable_detr.py"),     os.path.join...

[View in documentation](test_conversion_order.py_docs.md)

### `find_priority_list`

Occurrences: 1

Context: ...     priority_list, _ = create_dependency_mapping.find_priority_list(FILES_TO_PARSE)         # Extract just the model ...

[View in documentation](test_conversion_order.py_docs.md)

### `llava_next_video`

Occurrences: 1

Context: ...modular_qwen3.py"),     os.path.join(MODEL_ROOT, "llava_next_video", "modular_llava_next_video.py"),     os.path.joi...

[View in documentation](test_conversion_order.py_docs.md)

### `model_priority_list`

Occurrences: 10

Context: ...ract just the model names (list of lists)         model_priority_list = [[file.split("/")[-2] for file in level] for le...

[View in documentation](test_conversion_order.py_docs.md)

### `modular_aria`

Occurrences: 1

Context: ..._detr.py"),     os.path.join(MODEL_ROOT, "aria", "modular_aria.py"),     os.path.join(MODEL_ROOT, "ijepa", "modu...

[View in documentation](test_conversion_order.py_docs.md)

### `modular_bamba`

Occurrences: 1

Context: ...jepa.py"),     os.path.join(MODEL_ROOT, "bamba", "modular_bamba.py"),     os.path.join(MODEL_ROOT, "dinov2_with_r...

[View in documentation](test_conversion_order.py_docs.md)

### `modular_cohere`

Occurrences: 1

Context: ...hi3.py"),     os.path.join(MODEL_ROOT, "cohere", "modular_cohere.py"),     os.path.join(MODEL_ROOT, "glm4", "modul...

[View in documentation](test_conversion_order.py_docs.md)

### `modular_colpali`

Occurrences: 1

Context: ...rt.py"),     os.path.join(MODEL_ROOT, "colpali", "modular_colpali.py"),     os.path.join(MODEL_ROOT, "deformable_de...

[View in documentation](test_conversion_order.py_docs.md)

### `modular_deformable_detr`

Occurrences: 1

Context: ...     os.path.join(MODEL_ROOT, "deformable_detr", "modular_deformable_detr.py"),     os.path.join(MODEL_ROOT, "aria", "modul...

[View in documentation](test_conversion_order.py_docs.md)

### `modular_diffllama`

Occurrences: 1

Context: ....py"),     os.path.join(MODEL_ROOT, "diffllama", "modular_diffllama.py"),     os.path.join(MODEL_ROOT, "granite", "mo...

[View in documentation](test_conversion_order.py_docs.md)

### `modular_gemma`

Occurrences: 1

Context: ...der2.py"),     os.path.join(MODEL_ROOT, "gemma", "modular_gemma.py"),     os.path.join(MODEL_ROOT, "olmo2", "modu...

[View in documentation](test_conversion_order.py_docs.md)

### `modular_glm`

Occurrences: 1

Context: ...pvideo.py"),     os.path.join(MODEL_ROOT, "glm", "modular_glm.py"),     os.path.join(MODEL_ROOT, "phi", "modula...

[View in documentation](test_conversion_order.py_docs.md)

### `modular_granite`

Occurrences: 1

Context: ...ma.py"),     os.path.join(MODEL_ROOT, "granite", "modular_granite.py"),     os.path.join(MODEL_ROOT, "gemma2", "mod...

[View in documentation](test_conversion_order.py_docs.md)

### `modular_ijepa`

Occurrences: 1

Context: ...aria.py"),     os.path.join(MODEL_ROOT, "ijepa", "modular_ijepa.py"),     os.path.join(MODEL_ROOT, "bamba", "modu...

[View in documentation](test_conversion_order.py_docs.md)

### `modular_instructblipvideo`

Occurrences: 1

Context: ...   os.path.join(MODEL_ROOT, "instructblipvideo", "modular_instructblipvideo.py"),     os.path.join(MODEL_ROOT, "glm", "modula...

[View in documentation](test_conversion_order.py_docs.md)

### `modular_llava_next_video`

Occurrences: 1

Context: ...    os.path.join(MODEL_ROOT, "llava_next_video", "modular_llava_next_video.py"),     os.path.join(MODEL_ROOT, "cohere2", "mo...

[View in documentation](test_conversion_order.py_docs.md)

### `modular_mistral`

Occurrences: 1

Context: ...hi.py"),     os.path.join(MODEL_ROOT, "mistral", "modular_mistral.py"),     os.path.join(MODEL_ROOT, "phi3", "modul...

[View in documentation](test_conversion_order.py_docs.md)

### `modular_mixtral`

Occurrences: 1

Context: ...a2.py"),     os.path.join(MODEL_ROOT, "mixtral", "modular_mixtral.py"),     os.path.join(MODEL_ROOT, "olmo", "modul...

[View in documentation](test_conversion_order.py_docs.md)

### `modular_modernbert`

Occurrences: 1

Context: ...py"),     os.path.join(MODEL_ROOT, "modernbert", "modular_modernbert.py"),     os.path.join(MODEL_ROOT, "colpali", "mo...

[View in documentation](test_conversion_order.py_docs.md)

### `modular_olmo`

Occurrences: 1

Context: ...xtral.py"),     os.path.join(MODEL_ROOT, "olmo", "modular_olmo.py"),     os.path.join(MODEL_ROOT, "rt_detr", "mo...

[View in documentation](test_conversion_order.py_docs.md)

### `modular_phi`

Occurrences: 1

Context: ...ar_glm.py"),     os.path.join(MODEL_ROOT, "phi", "modular_phi.py"),     os.path.join(MODEL_ROOT, "mistral", "mo...

[View in documentation](test_conversion_order.py_docs.md)

### `modular_rt_detr`

Occurrences: 1

Context: ...mo.py"),     os.path.join(MODEL_ROOT, "rt_detr", "modular_rt_detr.py"),     os.path.join(MODEL_ROOT, "qwen2", "modu...

[View in documentation](test_conversion_order.py_docs.md)

### `modular_seed_oss`

Occurrences: 1

Context: ...4.py"),     os.path.join(MODEL_ROOT, "seed_oss", "modular_seed_oss.py"), ]   def appear_after(model1: str, model2: s...

[View in documentation](test_conversion_order.py_docs.md)

### `priority_list`

Occurrences: 6

Context: ...), ]   def appear_after(model1: str, model2: str, priority_list: list[list[str]]) -> bool:     """Return True if ...

[View in documentation](test_conversion_order.py_docs.md)

### `rt_detr`

Occurrences: 1

Context: ..."modular_olmo.py"),     os.path.join(MODEL_ROOT, "rt_detr", "modular_rt_detr.py"),     os.path.join(MODEL_R...

[View in documentation](test_conversion_order.py_docs.md)

### `seed_oss`

Occurrences: 1

Context: ..."modular_glm4.py"),     os.path.join(MODEL_ROOT, "seed_oss", "modular_seed_oss.py"), ]   def appear_after(mo...

[View in documentation](test_conversion_order.py_docs.md)

### `test_conversion_order`

Occurrences: 1

Context: ...s ConversionOrderTest(unittest.TestCase):     def test_conversion_order(self):         # Find the order         priority_...

[View in documentation](test_conversion_order.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...import os import sys import unittest   ROOT_DIR = os.path.dirname(os.path.dirname(os.p...

[View in documentation](test_conversion_order.py_docs.md)

