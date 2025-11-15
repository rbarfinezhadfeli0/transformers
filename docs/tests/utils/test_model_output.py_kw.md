# Keywords: test_model_output.py

**File**: `tests/utils/test_model_output.py`
**Keywords extracted**: 60

---

## Keyword Index

### `AlbertForMaskedLM`

Occurrences: 2

Context: ...ataclass  import pytest  from transformers import AlbertForMaskedLM from transformers.testing_utils import require_to...

[View in documentation](test_model_output.py_docs.md)

### `AttributeError`

Occurrences: 1

Context: ....assertIsNone(x.c)         with self.assertRaises(AttributeError):             _ = x.d      def test_index_with_in...

[View in documentation](test_model_output.py_docs.md)

### `DistributedDataParallel`

Occurrences: 1

Context: ... (and not leaves)         # this is important for DistributedDataParallel gradient synchronization with static_graph=True  ...

[View in documentation](test_model_output.py_docs.md)

### `KeyError`

Occurrences: 2

Context: ...tEqual(x["b"], 10)         with self.assertRaises(KeyError):             _ = x["c"]          x = ModelOutput...

[View in documentation](test_model_output.py_docs.md)

### `LeafSpec`

Occurrences: 2

Context: ...ree.TreeSpec(ModelOutputTest, ["a", "c"], [pytree.LeafSpec(), pytree.LeafSpec()])          actual_flat_outs,...

[View in documentation](test_model_output.py_docs.md)

### `ModelOutput`

Occurrences: 9

Context: ...port require_torch from transformers.utils import ModelOutput, is_torch_available   if is_torch_available():   ...

[View in documentation](test_model_output.py_docs.md)

### `ModelOutputSubclassTester`

Occurrences: 1

Context: ... | None = None     c: float | None = None   class ModelOutputSubclassTester(unittest.TestCase):     def test_direct_model_out...

[View in documentation](test_model_output.py_docs.md)

### `ModelOutputTest`

Occurrences: 18

Context: ..._available():     import torch   @dataclass class ModelOutputTest(ModelOutput):     a: float     b: float | None = ...

[View in documentation](test_model_output.py_docs.md)

### `ModelOutputTestNoDataclass`

Occurrences: 2

Context: ...).logits, loaded_ep(**input_dict).logits)   class ModelOutputTestNoDataclass(ModelOutput):     """Invalid test subclass of Mod...

[View in documentation](test_model_output.py_docs.md)

### `ModelOutputTester`

Occurrences: 1

Context: ... | None = None     c: float | None = None   class ModelOutputTester(unittest.TestCase):     def test_get_attributes(s...

[View in documentation](test_model_output.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ... | None = None   class ModelOutputTester(unittest.TestCase):     def test_get_attributes(self):         x = ...

[View in documentation](test_model_output.py_docs.md)

### `TreeSpec`

Occurrences: 1

Context: ... = [1.0, 2.0]         expected_tree_spec = pytree.TreeSpec(ModelOutputTest, ["a", "c"], [pytree.LeafSpec(), ...

[View in documentation](test_model_output.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ... unit tests above.         with self.assertRaises(TypeError):             ModelOutputTestNoDataclass(a=1.1, b...

[View in documentation](test_model_output.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...ertEqual(x.b, 10)          with self.assertRaises(ValueError):             _ = ModelOutputTest([("a", 30), (10...

[View in documentation](test_model_output.py_docs.md)

### `actual_flat_outs`

Occurrences: 3

Context: ... [pytree.LeafSpec(), pytree.LeafSpec()])          actual_flat_outs, actual_tree_spec = pytree.tree_flatten(x)       ...

[View in documentation](test_model_output.py_docs.md)

### `actual_tree_spec`

Occurrences: 4

Context: ...), pytree.LeafSpec()])          actual_flat_outs, actual_tree_spec = pytree.tree_flatten(x)         self.assertEqual...

[View in documentation](test_model_output.py_docs.md)

### `children_spec`

Occurrences: 3

Context: ...delOutputTest", "context": "[\\"a\\", \\"c\\"]", "children_spec": [{"type": null, "context": null, "children_spec...

[View in documentation](test_model_output.py_docs.md)

### `class`

Occurrences: 4

Context: ..._torch_available():     import torch   @dataclass class ModelOutputTest(ModelOutput):     a: float     b:...

[View in documentation](test_model_output.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...lbertForMaskedLM         model_config = model_cls.config_class()         model = model_cls(model_config)        ...

[View in documentation](test_model_output.py_docs.md)

### `dataclass`

Occurrences: 4

Context: ...import io import unittest from dataclasses import dataclass  import pytest  from transformers import AlbertFo...

[View in documentation](test_model_output.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...nder the License.  import io import unittest from dataclasses import dataclass  import pytest  from transformer...

[View in documentation](test_model_output.py_docs.md)

### `decorator`

Occurrences: 1

Context: ...lid test subclass of ModelOutput where @dataclass decorator is not used"""      a: float     b: float | None ...

[View in documentation](test_model_output.py_docs.md)

### `expected_flat_outs`

Occurrences: 2

Context: ...    self.assertFalse(pytree._is_leaf(x))          expected_flat_outs = [1.0, 2.0]         expected_tree_spec = pytree....

[View in documentation](test_model_output.py_docs.md)

### `expected_tree_spec`

Occurrences: 2

Context: ...          expected_flat_outs = [1.0, 2.0]         expected_tree_spec = pytree.TreeSpec(ModelOutputTest, ["a", "c"], [p...

[View in documentation](test_model_output.py_docs.md)

### `import`

Occurrences: 9

Context: ...permissions and # limitations under the License.  import io import unittest from dataclasses import datacl...

[View in documentation](test_model_output.py_docs.md)

### `input_dict`

Occurrences: 5

Context: ...         model = model_cls(model_config)          input_dict = {"input_ids": torch.randint(0, 30000, (1, 512),...

[View in documentation](test_model_output.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...= model_cls(model_config)          input_dict = {"input_ids": torch.randint(0, 30000, (1, 512), dtype=torch.i...

[View in documentation](test_model_output.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...torch from transformers.utils import ModelOutput, is_torch_available   if is_torch_available():     import torch   @da...

[View in documentation](test_model_output.py_docs.md)

### `loaded_ep`

Occurrences: 2

Context: ...t.save(ep, buffer)         buffer.seek(0)         loaded_ep = torch.export.load(buffer)          input_dict =...

[View in documentation](test_model_output.py_docs.md)

### `model_cls`

Occurrences: 3

Context: ...     def test_export_serialization(self):         model_cls = AlbertForMaskedLM         model_config = model_...

[View in documentation](test_model_output.py_docs.md)

### `model_config`

Occurrences: 2

Context: ...f):         model_cls = AlbertForMaskedLM         model_config = model_cls.config_class()         model = model_...

[View in documentation](test_model_output.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...nittest from dataclasses import dataclass  import pytest  from transformers import AlbertForMaskedLM from ...

[View in documentation](test_model_output.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...orMaskedLM from transformers.testing_utils import require_torch from transformers.utils import ModelOutput, is_to...

[View in documentation](test_model_output.py_docs.md)

### `requires_grad`

Occurrences: 2

Context: ...ch.randint(0, 30000, (1, 512), dtype=torch.int64, requires_grad=False)}          ep = torch.export.export(model, ...

[View in documentation](test_model_output.py_docs.md)

### `static_graph`

Occurrences: 1

Context: ...ributedDataParallel gradient synchronization with static_graph=True         import torch.utils._pytree as pytree...

[View in documentation](test_model_output.py_docs.md)

### `test_dict_like_properties`

Occurrences: 1

Context: ...Raises(KeyError):             _ = x["b"]      def test_dict_like_properties(self):         x = ModelOutputTest(a=30)         ...

[View in documentation](test_model_output.py_docs.md)

### `test_direct_model_output`

Occurrences: 1

Context: ...lOutputSubclassTester(unittest.TestCase):     def test_direct_model_output(self):         # Check that direct usage of Model...

[View in documentation](test_model_output.py_docs.md)

### `test_export_serialization`

Occurrences: 1

Context: ..._torch     @pytest.mark.torch_export_test     def test_export_serialization(self):         model_cls = AlbertForMaskedLM     ...

[View in documentation](test_model_output.py_docs.md)

### `test_get_attributes`

Occurrences: 1

Context: ...ass ModelOutputTester(unittest.TestCase):     def test_get_attributes(self):         x = ModelOutputTest(a=30)         ...

[View in documentation](test_model_output.py_docs.md)

### `test_index_with_ints_and_slices`

Occurrences: 1

Context: ...ses(AttributeError):             _ = x.d      def test_index_with_ints_and_slices(self):         x = ModelOutputTest(a=30, b=10)   ...

[View in documentation](test_model_output.py_docs.md)

### `test_index_with_strings`

Occurrences: 1

Context: ...        self.assertEqual(x[:], (30, 10))      def test_index_with_strings(self):         x = ModelOutputTest(a=30, b=10)   ...

[View in documentation](test_model_output.py_docs.md)

### `test_instantiate_from_dict`

Occurrences: 1

Context: ...10)         self.assertEqual(x["a"], 10)      def test_instantiate_from_dict(self):         x = ModelOutputTest({"a": 30, "b":...

[View in documentation](test_model_output.py_docs.md)

### `test_instantiate_from_iterator`

Occurrences: 1

Context: ...a, 30)         self.assertEqual(x.b, 10)      def test_instantiate_from_iterator(self):         x = ModelOutputTest([("a", 30), ("...

[View in documentation](test_model_output.py_docs.md)

### `test_model_output`

Occurrences: 1

Context: ...ree_spec),             '[1, {"type": "tests.utils.test_model_output.ModelOutputTest", "context": "[\\"a\\", \\"c\\"]"...

[View in documentation](test_model_output.py_docs.md)

### `test_set_attributes`

Occurrences: 1

Context: ...):             _ = x.setdefault("d", 32)      def test_set_attributes(self):         x = ModelOutputTest(a=30)         ...

[View in documentation](test_model_output.py_docs.md)

### `test_set_keys`

Occurrences: 1

Context: ...10)         self.assertEqual(x["a"], 10)      def test_set_keys(self):         x = ModelOutputTest(a=30)         ...

[View in documentation](test_model_output.py_docs.md)

### `test_subclass_no_dataclass`

Occurrences: 1

Context: ...t errors         ModelOutput({"a": 1.1})      def test_subclass_no_dataclass(self):         # Check that a subclass of ModelOu...

[View in documentation](test_model_output.py_docs.md)

### `test_torch_pytree`

Occurrences: 1

Context: ...tEqual(x.a, (30, 30))      @require_torch     def test_torch_pytree(self):         # ensure torch.utils._pytree treat...

[View in documentation](test_model_output.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ormers import AlbertForMaskedLM from transformers.testing_utils import require_torch from transformers.utils impo...

[View in documentation](test_model_output.py_docs.md)

### `torch`

Occurrences: 11

Context: ...h_available   if is_torch_available():     import torch   @dataclass class ModelOutputTest(ModelOutput): ...

[View in documentation](test_model_output.py_docs.md)

### `torch.utils._pytree`

Occurrences: 2

Context: ...    def test_torch_pytree(self):         # ensure torch.utils._pytree treats ModelOutput subclasses as nodes (and not l...

[View in documentation](test_model_output.py_docs.md)

### `torch_export_test`

Occurrences: 1

Context: ...on="CPU OOM")     @require_torch     @pytest.mark.torch_export_test     def test_export_serialization(self):         ...

[View in documentation](test_model_output.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...dataclasses import dataclass  import pytest  from transformers import AlbertForMaskedLM from transformers.testin...

[View in documentation](test_model_output.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...  from transformers import AlbertForMaskedLM from transformers.testing_utils import require_torch from transformers.utils impo...

[View in documentation](test_model_output.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...nsformers.testing_utils import require_torch from transformers.utils import ModelOutput, is_torch_available   if is_to...

[View in documentation](test_model_output.py_docs.md)

### `tree_flatten`

Occurrences: 1

Context: ...      actual_flat_outs, actual_tree_spec = pytree.tree_flatten(x)         self.assertEqual(expected_flat_outs, a...

[View in documentation](test_model_output.py_docs.md)

### `tree_unflatten`

Occurrences: 1

Context: ...actual_tree_spec)          unflattened_x = pytree.tree_unflatten(actual_flat_outs, actual_tree_spec)         self....

[View in documentation](test_model_output.py_docs.md)

### `treespec_dumps`

Occurrences: 1

Context: ..._x)          self.assertEqual(             pytree.treespec_dumps(actual_tree_spec),             '[1, {"type": "tes...

[View in documentation](test_model_output.py_docs.md)

### `unflattened_x`

Occurrences: 2

Context: ...al(expected_tree_spec, actual_tree_spec)          unflattened_x = pytree.tree_unflatten(actual_flat_outs, actual_...

[View in documentation](test_model_output.py_docs.md)

### `unittest`

Occurrences: 4

Context: ... limitations under the License.  import io import unittest from dataclasses import dataclass  import pytest ...

[View in documentation](test_model_output.py_docs.md)

