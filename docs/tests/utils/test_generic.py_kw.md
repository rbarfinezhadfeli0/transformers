# Keywords: test_generic.py

**File**: `tests/utils/test_generic.py`
**Keywords extracted**: 79

---

## Keyword Index

### `BaseModelOutput`

Occurrences: 7

Context: ...dConfig from transformers.modeling_outputs import BaseModelOutput, CausalLMOutputWithPast from transformers.testing...

[View in documentation](test_generic.py_docs.md)

### `CanReturnTupleDecoratorTester`

Occurrences: 1

Context: ...arg": 2, "extra_arg2": 3})   @require_torch class CanReturnTupleDecoratorTester(unittest.TestCase):     def _get_model(self, conf...

[View in documentation](test_generic.py_docs.md)

### `GenericTester`

Occurrences: 1

Context: ...if is_torch_available():     import torch   class GenericTester(unittest.TestCase):     def test_flatten_dict(sel...

[View in documentation](test_generic.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2019-present, the HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](test_generic.py_docs.md)

### `PreTrainedConfig`

Occurrences: 6

Context: ...est  from transformers.configuration_utils import PreTrainedConfig from transformers.modeling_outputs import BaseMod...

[View in documentation](test_generic.py_docs.md)

### `SimpleTestModel`

Occurrences: 2

Context: ...testing can_return_tuple decorator.         class SimpleTestModel(torch.nn.Module):             def __init__(self, ...

[View in documentation](test_generic.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...:     import torch   class GenericTester(unittest.TestCase):     def test_flatten_dict(self):         input_...

[View in documentation](test_generic.py_docs.md)

### `UserWarning`

Occurrences: 3

Context: ...          return a          with self.assertWarns(UserWarning):             func1(1, extra_arg=2)          @fil...

[View in documentation](test_generic.py_docs.md)

### `ValidationDecoratorTester`

Occurrences: 1

Context: ...self.assertTrue(len(out.to_tuple()) == 1)   class ValidationDecoratorTester(unittest.TestCase):     def test_cases_no_warning...

[View in documentation](test_generic.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...   if raise_in_forward:                     raise ValueError("Test error")                 return BaseModelOut...

[View in documentation](test_generic.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...SimpleTestModel(torch.nn.Module):             def __init__(self, config):                 super().__init__()...

[View in documentation](test_generic.py_docs.md)

### `_get_model`

Occurrences: 9

Context: ...nTupleDecoratorTester(unittest.TestCase):     def _get_model(self, config, store_config=True, raise_in_forward...

[View in documentation](test_generic.py_docs.md)

### `can_return_tuple`

Occurrences: 6

Context: ...equire_torch from transformers.utils import (     can_return_tuple,     expand_dims,     filter_out_non_signature_kw...

[View in documentation](test_generic.py_docs.md)

### `catch_warnings`

Occurrences: 1

Context: ...est_cases_no_warning(self):         with warnings.catch_warnings(record=True) as raised_warnings:             warn...

[View in documentation](test_generic.py_docs.md)

### `compiled_model`

Occurrences: 4

Context: ...t         model = self._get_model(config)         compiled_model = torch.compile(model)         output = compiled_...

[View in documentation](test_generic.py_docs.md)

### `config_return_dict`

Occurrences: 5

Context: ... )          # test all explicit cases         for config_return_dict in [True, False, None]:             for return_di...

[View in documentation](test_generic.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...port numpy as np import pytest  from transformers.configuration_utils import PreTrainedConfig from transformers.modelin...

[View in documentation](test_generic.py_docs.md)

### `expand_dims`

Occurrences: 5

Context: ...sformers.utils import (     can_return_tuple,     expand_dims,     filter_out_non_signature_kwargs,     flatten...

[View in documentation](test_generic.py_docs.md)

### `expected_dict`

Occurrences: 2

Context: ... "num_beams": 6},             }         }         expected_dict = {             "task_specific_params.summarizati...

[View in documentation](test_generic.py_docs.md)

### `expected_type`

Occurrences: 4

Context: ...or(10), return_dict=return_dict)                  expected_type = (                     tuple                    ...

[View in documentation](test_generic.py_docs.md)

### `extra_arg`

Occurrences: 13

Context: ...         @filter_out_non_signature_kwargs(extra=["extra_arg"])             def func2(a, **kwargs):           ...

[View in documentation](test_generic.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 7

Context: ...port (     can_return_tuple,     expand_dims,     filter_out_non_signature_kwargs,     flatten_dict,     is_torch_available,     re...

[View in documentation](test_generic.py_docs.md)

### `flatten_dict`

Occurrences: 2

Context: ...nd_dims,     filter_out_non_signature_kwargs,     flatten_dict,     is_torch_available,     reshape,     squeeze...

[View in documentation](test_generic.py_docs.md)

### `forward`

Occurrences: 3

Context: ...ig              @can_return_tuple             def forward(self, x):                 if raise_in_forward:   ...

[View in documentation](test_generic.py_docs.md)

### `func1`

Occurrences: 4

Context: ...filter_out_non_signature_kwargs()             def func1(a):                 return a              result ...

[View in documentation](test_generic.py_docs.md)

### `func2`

Occurrences: 5

Context: ...ature_kwargs(extra=["extra_arg"])             def func2(a, **kwargs):                 return a, kwargs   ...

[View in documentation](test_generic.py_docs.md)

### `func3`

Occurrences: 6

Context: ...xtra=["extra_arg", "extra_arg2"])             def func3(a, **kwargs):                 return a, kwargs   ...

[View in documentation](test_generic.py_docs.md)

### `hidden_states`

Occurrences: 1

Context: ...         last_hidden_state=x,                     hidden_states=None,                     attentions=None,       ...

[View in documentation](test_generic.py_docs.md)

### `input_dict`

Occurrences: 2

Context: ...stCase):     def test_flatten_dict(self):         input_dict = {             "task_specific_params": {        ...

[View in documentation](test_generic.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...r_out_non_signature_kwargs,     flatten_dict,     is_torch_available,     reshape,     squeeze,     to_py_obj,     tra...

[View in documentation](test_generic.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...      return BaseModelOutput(                     last_hidden_state=x,                     hidden_states=None,       ...

[View in documentation](test_generic.py_docs.md)

### `length_penalty`

Occurrences: 6

Context: ...fic_params": {                 "summarization": {"length_penalty": 1.0, "max_length": 128, "min_length": 12, "num_...

[View in documentation](test_generic.py_docs.md)

### `max_length`

Occurrences: 6

Context: ...        "summarization": {"length_penalty": 1.0, "max_length": 128, "min_length": 12, "num_beams": 4},        ...

[View in documentation](test_generic.py_docs.md)

### `min_length`

Occurrences: 6

Context: ...ion": {"length_penalty": 1.0, "max_length": 128, "min_length": 12, "num_beams": 4},                 "summariza...

[View in documentation](test_generic.py_docs.md)

### `model_with_raise`

Occurrences: 3

Context: ... )          # model with raise in forward         model_with_raise = self._get_model(config, raise_in_forward=True) ...

[View in documentation](test_generic.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...n_utils import PreTrainedConfig from transformers.modeling_outputs import BaseModelOutput, CausalLMOutputWithPast fr...

[View in documentation](test_generic.py_docs.md)

### `named_modules`

Occurrences: 3

Context: ...(output, tuple)         for name, module in model.named_modules():             self.assertFalse(                 ...

[View in documentation](test_generic.py_docs.md)

### `no_config_model`

Occurrences: 3

Context: ...        )          # model without config         no_config_model = self._get_model(config, store_config=False)    ...

[View in documentation](test_generic.py_docs.md)

### `num_beams`

Occurrences: 6

Context: ...alty": 1.0, "max_length": 128, "min_length": 12, "num_beams": 4},                 "summarization_cnn": {"leng...

[View in documentation](test_generic.py_docs.md)

### `numpy`

Occurrences: 8

Context: ...License.  import unittest import warnings  import numpy as np import pytest  from transformers.configurat...

[View in documentation](test_generic.py_docs.md)

### `pytest`

Occurrences: 3

Context: ...ittest import warnings  import numpy as np import pytest  from transformers.configuration_utils import Pre...

[View in documentation](test_generic.py_docs.md)

### `raise_in_forward`

Occurrences: 3

Context: ...  def _get_model(self, config, store_config=True, raise_in_forward=False):         # Simple model class for testing ...

[View in documentation](test_generic.py_docs.md)

### `raised_warnings`

Occurrences: 3

Context: ...     with warnings.catch_warnings(record=True) as raised_warnings:             warnings.simplefilter("always")     ...

[View in documentation](test_generic.py_docs.md)

### `require_torch`

Occurrences: 7

Context: ...utWithPast from transformers.testing_utils import require_torch from transformers.utils import (     can_return_t...

[View in documentation](test_generic.py_docs.md)

### `return_dict`

Occurrences: 12

Context: ...lOutput, "output should be a BaseModelOutput when return_dict is not set"         )          # test all explici...

[View in documentation](test_generic.py_docs.md)

### `store_config`

Occurrences: 3

Context: ...ttest.TestCase):     def _get_model(self, config, store_config=True, raise_in_forward=False):         # Simple m...

[View in documentation](test_generic.py_docs.md)

### `summarization_cnn`

Occurrences: 5

Context: ...in_length": 12, "num_beams": 4},                 "summarization_cnn": {"length_penalty": 2.0, "max_length": 142, "min...

[View in documentation](test_generic.py_docs.md)

### `summarization_xsum`

Occurrences: 5

Context: ...in_length": 56, "num_beams": 4},                 "summarization_xsum": {"length_penalty": 1.0, "max_length": 62, "min_...

[View in documentation](test_generic.py_docs.md)

### `task_specific_params`

Occurrences: 13

Context: ...n_dict(self):         input_dict = {             "task_specific_params": {                 "summarization": {"length_pen...

[View in documentation](test_generic.py_docs.md)

### `test_attribute_cleanup`

Occurrences: 1

Context: ....export(model, args=(torch.tensor(10),))      def test_attribute_cleanup(self):         """Test that the `_is_top_level_mo...

[View in documentation](test_generic.py_docs.md)

### `test_cases_no_warning`

Occurrences: 1

Context: ...dationDecoratorTester(unittest.TestCase):     def test_cases_no_warning(self):         with warnings.catch_warnings(recor...

[View in documentation](test_generic.py_docs.md)

### `test_cases_with_warnings`

Occurrences: 1

Context: ...{[w.message for w in raised_warnings]}")      def test_cases_with_warnings(self):         @filter_out_non_signature_kwargs()...

[View in documentation](test_generic.py_docs.md)

### `test_decorator_compiled`

Occurrences: 1

Context: ...age)      @pytest.mark.torch_compile_test     def test_decorator_compiled(self):         """Test that the can_return_tuple ...

[View in documentation](test_generic.py_docs.md)

### `test_decorator_eager`

Occurrences: 1

Context: ...          return SimpleTestModel(config)      def test_decorator_eager(self):         """Test that the can_return_tuple ...

[View in documentation](test_generic.py_docs.md)

### `test_decorator_torch_export`

Occurrences: 1

Context: ...uple)      @pytest.mark.torch_export_test     def test_decorator_torch_export(self):         """Test that the can_return_tuple ...

[View in documentation](test_generic.py_docs.md)

### `test_expand_dims_numpy`

Occurrences: 1

Context: ...x, axis=2), squeeze(t, axis=2).numpy()))      def test_expand_dims_numpy(self):         x = np.random.randn(3, 4)         ...

[View in documentation](test_generic.py_docs.md)

### `test_expand_dims_torch`

Occurrences: 1

Context: ...and_dims(x, axis=1)))      @require_torch     def test_expand_dims_torch(self):         x = np.random.randn(3, 4)         ...

[View in documentation](test_generic.py_docs.md)

### `test_flatten_dict`

Occurrences: 1

Context: ...  class GenericTester(unittest.TestCase):     def test_flatten_dict(self):         input_dict = {             "task_s...

[View in documentation](test_generic.py_docs.md)

### `test_model_output_subclass`

Occurrences: 1

Context: ...ertTrue(to_py_obj([t1, t2]) == [x1, x2])      def test_model_output_subclass(self):         # testing with “dict-like init” ca...

[View in documentation](test_generic.py_docs.md)

### `test_reshape_torch`

Occurrences: 1

Context: ...=(1, 2, 0)).numpy()))      @require_torch     def test_reshape_torch(self):         x = np.random.randn(3, 4)         ...

[View in documentation](test_generic.py_docs.md)

### `test_squeeze_torch`

Occurrences: 1

Context: ...t, (12, 5)).numpy()))      @require_torch     def test_squeeze_torch(self):         x = np.random.randn(1, 3, 4)      ...

[View in documentation](test_generic.py_docs.md)

### `test_to_py_obj_native`

Occurrences: 1

Context: ...xis=1), expand_dims(t, axis=1).numpy()))      def test_to_py_obj_native(self):         self.assertTrue(to_py_obj(1) == 1)...

[View in documentation](test_generic.py_docs.md)

### `test_to_py_obj_numpy`

Occurrences: 1

Context: ...(2, 3)]) == [[[1.0, 1.1], 1.2], [2, 3]])      def test_to_py_obj_numpy(self):         x1 = [[1, 2, 3], [4, 5, 6]]       ...

[View in documentation](test_generic.py_docs.md)

### `test_to_py_obj_torch`

Occurrences: 1

Context: ...t1, t2]) == [x1, x2])      @require_torch     def test_to_py_obj_torch(self):         x1 = [[1, 2, 3], [4, 5, 6]]       ...

[View in documentation](test_generic.py_docs.md)

### `test_transpose_numpy`

Occurrences: 1

Context: ...flatten_dict(input_dict), expected_dict)      def test_transpose_numpy(self):         x = np.random.randn(3, 4)         ...

[View in documentation](test_generic.py_docs.md)

### `test_transpose_torch`

Occurrences: 1

Context: ...ranspose((1, 2, 0))))      @require_torch     def test_transpose_torch(self):         x = np.random.randn(3, 4)         ...

[View in documentation](test_generic.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...lOutput, CausalLMOutputWithPast from transformers.testing_utils import require_torch from transformers.utils impo...

[View in documentation](test_generic.py_docs.md)

### `to_py_obj`

Occurrences: 10

Context: ...is_torch_available,     reshape,     squeeze,     to_py_obj,     transpose, )   if is_torch_available():     ...

[View in documentation](test_generic.py_docs.md)

### `to_tuple`

Occurrences: 2

Context: ...out.loss is None)         self.assertTrue(len(out.to_tuple()) == 1)          # testing with dataclass init c...

[View in documentation](test_generic.py_docs.md)

### `torch`

Occurrences: 23

Context: ...ranspose, )   if is_torch_available():     import torch   class GenericTester(unittest.TestCase):     def...

[View in documentation](test_generic.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ...output, expected_type, message)      @pytest.mark.torch_compile_test     def test_decorator_compiled(self):         ""...

[View in documentation](test_generic.py_docs.md)

### `torch_export_test`

Occurrences: 1

Context: ...assertIsInstance(output, tuple)      @pytest.mark.torch_export_test     def test_decorator_torch_export(self):       ...

[View in documentation](test_generic.py_docs.md)

### `transformers.configuration_utils`

Occurrences: 1

Context: ... warnings  import numpy as np import pytest  from transformers.configuration_utils import PreTrainedConfig from transformers.modelin...

[View in documentation](test_generic.py_docs.md)

### `transformers.modeling_outputs`

Occurrences: 1

Context: ....configuration_utils import PreTrainedConfig from transformers.modeling_outputs import BaseModelOutput, CausalLMOutputWithPast fr...

[View in documentation](test_generic.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...port BaseModelOutput, CausalLMOutputWithPast from transformers.testing_utils import require_torch from transformers.utils impo...

[View in documentation](test_generic.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...nsformers.testing_utils import require_torch from transformers.utils import (     can_return_tuple,     expand_dims,  ...

[View in documentation](test_generic.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...ions and # limitations under the License.  import unittest import warnings  import numpy as np import pytest...

[View in documentation](test_generic.py_docs.md)

### `use_return_dict`

Occurrences: 1

Context: ... should be a {expected_type.__name__} when config.use_return_dict={config_return_dict} and return_dict={return_dict...

[View in documentation](test_generic.py_docs.md)

### `warnings`

Occurrences: 4

Context: ...ations under the License.  import unittest import warnings  import numpy as np import pytest  from transform...

[View in documentation](test_generic.py_docs.md)

