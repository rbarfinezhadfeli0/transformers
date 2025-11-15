# Keywords: test_kernels.py

**File**: `tests/kernels/test_kernels.py`
**Keywords extracted**: 105

---

## Keyword Index

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 5

Context: ...FUNCTIONS from transformers.modeling_utils import ALL_ATTENTION_FUNCTIONS from transformers.testing_utils import (     Test...

[View in documentation](test_kernels.py_docs.md)

### `ALL_MASK_ATTENTION_FUNCTIONS`

Occurrences: 3

Context: ..._kernel, ) from transformers.masking_utils import ALL_MASK_ATTENTION_FUNCTIONS from transformers.modeling_utils import ALL_ATTEN...

[View in documentation](test_kernels.py_docs.md)

### `AutoModelForCausalLM`

Occurrences: 7

Context: ...ttest.mock import patch  from transformers import AutoModelForCausalLM, AutoTokenizer, KernelConfig from transformers.in...

[View in documentation](test_kernels.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...h  from transformers import AutoModelForCausalLM, AutoTokenizer, KernelConfig from transformers.integrations.hub_...

[View in documentation](test_kernels.py_docs.md)

### `Device`

Occurrences: 2

Context: ...rt kernels as kernels_pkg     from kernels import Device, Mode, kernelize   @require_kernels @slow class T...

[View in documentation](test_kernels.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_kernels.py_docs.md)

### `KernelConfig`

Occurrences: 4

Context: ...rmers import AutoModelForCausalLM, AutoTokenizer, KernelConfig from transformers.integrations.hub_kernels import...

[View in documentation](test_kernels.py_docs.md)

### `ModuleType`

Occurrences: 3

Context: ...PING.items()) if v is None or isinstance(v, types.ModuleType)             ]             for k in keys_to_remov...

[View in documentation](test_kernels.py_docs.md)

### `SimpleNamespace`

Occurrences: 3

Context: ...success_and_cache(self):         sentinel = types.SimpleNamespace(name="sentinel")          original_get_kernel = g...

[View in documentation](test_kernels.py_docs.md)

### `TestAttentionKernelRegistration`

Occurrences: 1

Context: ..._MAPPING.pop(name, None)   @require_kernels class TestAttentionKernelRegistration(TestCasePlus):     def test_load_and_register_fla...

[View in documentation](test_kernels.py_docs.md)

### `TestCasePlus`

Occurrences: 5

Context: ...IONS from transformers.testing_utils import (     TestCasePlus,     cleanup,     require_kernels,     require_to...

[View in documentation](test_kernels.py_docs.md)

### `TestHubKernels`

Occurrences: 1

Context: ...e, Mode, kernelize   @require_kernels @slow class TestHubKernels(TestCasePlus):     @classmethod     def setUpClas...

[View in documentation](test_kernels.py_docs.md)

### `TestKernelUtilities`

Occurrences: 1

Context: ...nel_config             )   @require_kernels class TestKernelUtilities(TestCasePlus):     def test_is_kernel_regex(self)...

[View in documentation](test_kernels.py_docs.md)

### `TestUseKernelsLifecycle`

Occurrences: 1

Context: ...on:                 pass   @require_kernels class TestUseKernelsLifecycle(TestCasePlus):     @classmethod     def setUpClas...

[View in documentation](test_kernels.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...rm:LlamaRMSNorm"})         with self.assertRaises(ValueError):             _ = AutoModelForCausalLM.from_pretr...

[View in documentation](test_kernels.py_docs.md)

### `assert_kernelized_forward_is_different`

Occurrences: 3

Context: ...e(self.model_not_kernelized.use_kernels)      def assert_kernelized_forward_is_different(self, kernelized_model, not_kernelized_model):   ...

[View in documentation](test_kernels.py_docs.md)

### `assert_kernelized_forward_is_the_same`

Occurrences: 3

Context: ...d and not kernelized models.",         )      def assert_kernelized_forward_is_the_same(self, model_1, model_2):         """         Iter...

[View in documentation](test_kernels.py_docs.md)

### `attn_impl`

Occurrences: 10

Context: ...tion", return_value=None),         ):             attn_impl = "org/model"             load_and_register_attn_...

[View in documentation](test_kernels.py_docs.md)

### `call_count`

Occurrences: 7

Context: ...ypes.ModuleType("sentinel_kernel_module")         call_count = {"n": 0}          try:             # Inject dic...

[View in documentation](test_kernels.py_docs.md)

### `copy`

Occurrences: 5

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_kernels.py_docs.md)

### `device_map`

Occurrences: 6

Context: ...ined(             cls.model_id, use_kernels=True, device_map=torch_device         )         cls.model_not_kern...

[View in documentation](test_kernels.py_docs.md)

### `do_sample`

Occurrences: 2

Context: ...ized.generate(tokenized_input, max_new_tokens=10, do_sample=False)         output = self.tokenizer.decode(out...

[View in documentation](test_kernels.py_docs.md)

### `fake_get_kernel`

Occurrences: 4

Context: ..._pkg, "get_kernel")         try:              def fake_get_kernel(repo_id, revision=None, version=None):           ...

[View in documentation](test_kernels.py_docs.md)

### `flash_attn_varlen_func`

Occurrences: 1

Context: ...self):         kernel_obj = types.SimpleNamespace(flash_attn_varlen_func=lambda *a, **k: None)          with (            ...

[View in documentation](test_kernels.py_docs.md)

### `found_difference`

Occurrences: 3

Context: ...ast one forward is different.         """         found_difference = False         for (name1, module1), (name2, mod...

[View in documentation](test_kernels.py_docs.md)

### `from_pretrained`

Occurrences: 7

Context: ...B-Instruct"         cls.tokenizer = AutoTokenizer.from_pretrained(cls.model_id)         cls.model_kernelized = Auto...

[View in documentation](test_kernels.py_docs.md)

### `gc_collect`

Occurrences: 2

Context: ...ache and trigger GC         cleanup(torch_device, gc_collect=True)      @require_torch_accelerator     def tes...

[View in documentation](test_kernels.py_docs.md)

### `get_kernel`

Occurrences: 9

Context: ...      original_get_kernel = getattr(kernels_pkg, "get_kernel")         try:              def fake_get_kernel(r...

[View in documentation](test_kernels.py_docs.md)

### `hub_kernels`

Occurrences: 4

Context: ...izer, KernelConfig from transformers.integrations.hub_kernels import (     _HUB_KERNEL_MAPPING,     _KERNEL_MOD...

[View in documentation](test_kernels.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...slow,     torch_device, ) from transformers.utils.import_utils import is_kernels_available   if is_kernels_avail...

[View in documentation](test_kernels.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...= self.tokenizer(self.input, return_tensors="pt").input_ids.to(self.model_kernelized.device)         output_ ...

[View in documentation](test_kernels.py_docs.md)

### `is_kernel`

Occurrences: 3

Context: ...B_KERNEL_MAPPING,     _KERNEL_MODULE_MAPPING,     is_kernel,     lazy_load_kernel,     load_and_register_attn...

[View in documentation](test_kernels.py_docs.md)

### `is_kernels_available`

Occurrences: 2

Context: ...ce, ) from transformers.utils.import_utils import is_kernels_available   if is_kernels_available():     import kernels a...

[View in documentation](test_kernels.py_docs.md)

### `kernel_config`

Occurrences: 9

Context: ...odel      def test_kernels_mapping(self):         kernel_config = KernelConfig(kernel_mapping={"RMSNorm": "kernel...

[View in documentation](test_kernels.py_docs.md)

### `kernel_mapping`

Occurrences: 3

Context: ...pping(self):         kernel_config = KernelConfig(kernel_mapping={"RMSNorm": "kernels-community/layer_norm:LlamaRM...

[View in documentation](test_kernels.py_docs.md)

### `kernel_obj`

Occurrences: 4

Context: ...nd_register_flash_attn_like_kernel(self):         kernel_obj = types.SimpleNamespace(flash_attn_varlen_func=la...

[View in documentation](test_kernels.py_docs.md)

### `kernelized_model`

Occurrences: 2

Context: ... def assert_kernelized_forward_is_different(self, kernelized_model, not_kernelized_model):         """         Itera...

[View in documentation](test_kernels.py_docs.md)

### `kernels`

Occurrences: 11

Context: ...UDA_VISIBLE_DEVICES=0 RUN_SLOW=1 pytest -sv tests/kernels/test_kernels.py   import copy import types from u...

[View in documentation](test_kernels.py_docs.md)

### `kernels_pkg`

Occurrences: 9

Context: ... if is_kernels_available():     import kernels as kernels_pkg     from kernels import Device, Mode, kernelize  ...

[View in documentation](test_kernels.py_docs.md)

### `keys_to_remove`

Occurrences: 2

Context: ...tries populated by tests         try:             keys_to_remove = [                 k for k, v in list(_KERNEL_MO...

[View in documentation](test_kernels.py_docs.md)

### `last_modes`

Occurrences: 4

Context: ..._calls_kernelize_with_correct_mode(self):         last_modes = []          def spy_kernelize(model, device=Non...

[View in documentation](test_kernels.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ...fig(kernel_mapping={"RMSNorm": "kernels-community/layer_norm:LlamaRMSNorm"})         model = AutoModelForCausa...

[View in documentation](test_kernels.py_docs.md)

### `lazy_import_flash_attention`

Occurrences: 1

Context: ...     patch("transformers.integrations.hub_kernels.lazy_import_flash_attention", return_value=None),         ):             attn...

[View in documentation](test_kernels.py_docs.md)

### `lazy_load_kernel`

Occurrences: 7

Context: ...G,     _KERNEL_MODULE_MAPPING,     is_kernel,     lazy_load_kernel,     load_and_register_attn_kernel, ) from transf...

[View in documentation](test_kernels.py_docs.md)

### `load_and_register_attn_kernel`

Occurrences: 3

Context: ...MAPPING,     is_kernel,     lazy_load_kernel,     load_and_register_attn_kernel, ) from transformers.masking_utils import ALL_MAS...

[View in documentation](test_kernels.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...oad_and_register_attn_kernel, ) from transformers.masking_utils import ALL_MASK_ATTENTION_FUNCTIONS from transfor...

[View in documentation](test_kernels.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ...= self.model_kernelized.generate(tokenized_input, max_new_tokens=10, do_sample=False)         output = self.tokeni...

[View in documentation](test_kernels.py_docs.md)

### `model_id`

Occurrences: 6

Context: ...@classmethod     def setUpClass(cls):         cls.model_id = "unsloth/Llama-3.2-1B-Instruct"         cls.tok...

[View in documentation](test_kernels.py_docs.md)

### `model_kernelized`

Occurrences: 8

Context: ...kenizer.from_pretrained(cls.model_id)         cls.model_kernelized = AutoModelForCausalLM.from_pretrained(          ...

[View in documentation](test_kernels.py_docs.md)

### `model_not_kernelized`

Occurrences: 7

Context: ...ue, device_map=torch_device         )         cls.model_not_kernelized = AutoModelForCausalLM.from_pretrained(          ...

[View in documentation](test_kernels.py_docs.md)

### `modeling_utils`

Occurrences: 2

Context: ...rt ALL_MASK_ATTENTION_FUNCTIONS from transformers.modeling_utils import ALL_ATTENTION_FUNCTIONS from transformers....

[View in documentation](test_kernels.py_docs.md)

### `my_attention`

Occurrences: 2

Context: ...register_named_function_kernel(self):         def my_attention(*args, **kwargs):             return None        ...

[View in documentation](test_kernels.py_docs.md)

### `my_func`

Occurrences: 4

Context: ...         "org/model@main",             "org/model:my_func",             "org/model@v1.2.3:my_func",        ...

[View in documentation](test_kernels.py_docs.md)

### `named_modules`

Occurrences: 4

Context: ...e2, module2) in zip(             kernelized_model.named_modules(), not_kernelized_model.named_modules()         )...

[View in documentation](test_kernels.py_docs.md)

### `no_difference`

Occurrences: 3

Context: ...east one forward is the same.         """         no_difference = True         for (name1, module1), (name2, modu...

[View in documentation](test_kernels.py_docs.md)

### `not_kernelized_model`

Occurrences: 2

Context: ...ized_forward_is_different(self, kernelized_model, not_kernelized_model):         """         Iterate over modules and ch...

[View in documentation](test_kernels.py_docs.md)

### `original_entry`

Occurrences: 3

Context: ...rnel = getattr(kernels_pkg, "get_kernel")         original_entry = HUB.get(name, None)          # Use a real Modul...

[View in documentation](test_kernels.py_docs.md)

### `original_get_kernel`

Occurrences: 4

Context: ...= types.SimpleNamespace(name="sentinel")          original_get_kernel = getattr(kernels_pkg, "get_kernel")         try:...

[View in documentation](test_kernels.py_docs.md)

### `patch`

Occurrences: 6

Context: ...mport copy import types from unittest.mock import patch  from transformers import AutoModelForCausalLM, A...

[View in documentation](test_kernels.py_docs.md)

### `repo_id`

Occurrences: 6

Context: ...l")         try:              def fake_get_kernel(repo_id, revision=None, version=None):                 se...

[View in documentation](test_kernels.py_docs.md)

### `require_kernels`

Occurrences: 5

Context: ...utils import (     TestCasePlus,     cleanup,     require_kernels,     require_torch_accelerator,     slow,     tor...

[View in documentation](test_kernels.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...stCasePlus,     cleanup,     require_kernels,     require_torch_accelerator,     slow,     torch_device, ) from transformers....

[View in documentation](test_kernels.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...     tokenized_input = self.tokenizer(self.input, return_tensors="pt").input_ids.to(self.model_kernelized.device) ...

[View in documentation](test_kernels.py_docs.md)

### `return_value`

Occurrences: 3

Context: ...ransformers.integrations.hub_kernels.get_kernel", return_value=kernel_obj),             patch("transformers.inte...

[View in documentation](test_kernels.py_docs.md)

### `sentinel_kernel_module`

Occurrences: 1

Context: ...ond call         sentinel_mod = types.ModuleType("sentinel_kernel_module")         call_count = {"n": 0}          try:    ...

[View in documentation](test_kernels.py_docs.md)

### `sentinel_mod`

Occurrences: 4

Context: ...caching short-circuits on the second call         sentinel_mod = types.ModuleType("sentinel_kernel_module")     ...

[View in documentation](test_kernels.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ...ubKernels(TestCasePlus):     @classmethod     def setUpClass(cls):         cls.model_id = "unsloth/Llama-3.2-1...

[View in documentation](test_kernels.py_docs.md)

### `setattr`

Occurrences: 4

Context: ...d"})                 return sentinel              setattr(kernels_pkg, "get_kernel", fake_get_kernel)      ...

[View in documentation](test_kernels.py_docs.md)

### `side_effect`

Occurrences: 2

Context: ...      with patch.object(kernels_pkg, "kernelize", side_effect=spy_kernelize):             self.model.use_kernel...

[View in documentation](test_kernels.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...       output = self.tokenizer.decode(output_[0], skip_special_tokens=True)          self.EXPECTED_OUTPUT = set()      ...

[View in documentation](test_kernels.py_docs.md)

### `spy_kernelize`

Occurrences: 4

Context: ...self):         call_count = {"n": 0}          def spy_kernelize(*args, **kwargs):             call_count["n"] += ...

[View in documentation](test_kernels.py_docs.md)

### `tearDown`

Occurrences: 2

Context: ...      except Exception:             pass      def tearDown(self):         # Free accelerator memory/cache an...

[View in documentation](test_kernels.py_docs.md)

### `tearDownClass`

Occurrences: 2

Context: ...    cls.input = "Hello"      @classmethod     def tearDownClass(cls):         for attr in [             "model_ke...

[View in documentation](test_kernels.py_docs.md)

### `test_faulty_kernel_mapping_layer_name`

Occurrences: 1

Context: ...t in EXPECTED_OUTPUT)          del model      def test_faulty_kernel_mapping_layer_name(self):         kernel_config = KernelConfig(kerne...

[View in documentation](test_kernels.py_docs.md)

### `test_faulty_kernel_mapping_type`

Occurrences: 1

Context: ...ernel_config=kernel_config             )      def test_faulty_kernel_mapping_type(self):         kernel_config = KernelConfig(kerne...

[View in documentation](test_kernels.py_docs.md)

### `test_forward`

Occurrences: 1

Context: ...ect=True)      @require_torch_accelerator     def test_forward(self):         tokenized_input = self.tokenizer(s...

[View in documentation](test_kernels.py_docs.md)

### `test_getter_use_kernels`

Occurrences: 1

Context: ...sertTrue(output in self.EXPECTED_OUTPUT)      def test_getter_use_kernels(self):         self.assertTrue(self.model_kerneli...

[View in documentation](test_kernels.py_docs.md)

### `test_is_kernel_regex`

Occurrences: 1

Context: ... class TestKernelUtilities(TestCasePlus):     def test_is_kernel_regex(self):         valid = [             "org/model",...

[View in documentation](test_kernels.py_docs.md)

### `test_kernelize`

Occurrences: 1

Context: ... same between the two models",         )      def test_kernelize(self):         model = copy.deepcopy(self.model_n...

[View in documentation](test_kernels.py_docs.md)

### `test_kernels`

Occurrences: 1

Context: ...BLE_DEVICES=0 RUN_SLOW=1 pytest -sv tests/kernels/test_kernels.py   import copy import types from unittest.mock ...

[View in documentation](test_kernels.py_docs.md)

### `test_kernels_mapping`

Occurrences: 1

Context: ...lse(model.use_kernels)         del model      def test_kernels_mapping(self):         kernel_config = KernelConfig(kerne...

[View in documentation](test_kernels.py_docs.md)

### `test_lazy_load_kernel_success_and_cache`

Occurrences: 1

Context: ...          self.assertFalse(is_kernel(s))      def test_lazy_load_kernel_success_and_cache(self):         sentinel = types.SimpleNamespace(n...

[View in documentation](test_kernels.py_docs.md)

### `test_lazy_load_kernel_unknown`

Occurrences: 1

Context: ...ODULE_MAPPING.pop("causal-conv1d", None)      def test_lazy_load_kernel_unknown(self):         name = "unknown-kernel-name"      ...

[View in documentation](test_kernels.py_docs.md)

### `test_lazy_load_kernel_version`

Occurrences: 1

Context: ...  _KERNEL_MODULE_MAPPING.pop(name, None)      def test_lazy_load_kernel_version(self):         HUB = _HUB_KERNEL_MAPPING         ...

[View in documentation](test_kernels.py_docs.md)

### `test_load_and_register_flash_attn_like_kernel`

Occurrences: 1

Context: ...ttentionKernelRegistration(TestCasePlus):     def test_load_and_register_flash_attn_like_kernel(self):         kernel_obj = types.SimpleNamespace...

[View in documentation](test_kernels.py_docs.md)

### `test_load_and_register_named_function_kernel`

Occurrences: 1

Context: ...  except Exception:                 pass      def test_load_and_register_named_function_kernel(self):         def my_attention(*args, **kwargs):...

[View in documentation](test_kernels.py_docs.md)

### `test_setter_use_kernels`

Occurrences: 1

Context: ...self.model_kernelized)         del model      def test_setter_use_kernels(self):         model = copy.deepcopy(self.model_n...

[View in documentation](test_kernels.py_docs.md)

### `test_setting_use_kernels_twice_does_not_rekernelize`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def test_setting_use_kernels_twice_does_not_rekernelize(self):         call_count = {"n": 0}          def...

[View in documentation](test_kernels.py_docs.md)

### `test_train_eval_calls_kernelize_with_correct_mode`

Occurrences: 1

Context: ...    self.assertEqual(call_count["n"], 1)      def test_train_eval_calls_kernelize_with_correct_mode(self):         last_modes = []          def spy_k...

[View in documentation](test_kernels.py_docs.md)

### `test_unkernelize`

Occurrences: 1

Context: ...self.model_kernelized)         del model      def test_unkernelize(self):         model = copy.deepcopy(self.model_k...

[View in documentation](test_kernels.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ... import ALL_ATTENTION_FUNCTIONS from transformers.testing_utils import (     TestCasePlus,     cleanup,     requi...

[View in documentation](test_kernels.py_docs.md)

### `tokenized_input`

Occurrences: 4

Context: ...h_accelerator     def test_forward(self):         tokenized_input = self.tokenizer(self.input, return_tensors="pt")...

[View in documentation](test_kernels.py_docs.md)

### `torch_device`

Occurrences: 9

Context: ...els,     require_torch_accelerator,     slow,     torch_device, ) from transformers.utils.import_utils import is...

[View in documentation](test_kernels.py_docs.md)

### `transformers`

Occurrences: 10

Context: ...mport types from unittest.mock import patch  from transformers import AutoModelForCausalLM, AutoTokenizer, Kerne...

[View in documentation](test_kernels.py_docs.md)

### `transformers.integrations.hub_kernels`

Occurrences: 4

Context: ...odelForCausalLM, AutoTokenizer, KernelConfig from transformers.integrations.hub_kernels import (     _HUB_KERNEL_MAPPING,     _KERNEL_MOD...

[View in documentation](test_kernels.py_docs.md)

### `transformers.masking_utils`

Occurrences: 1

Context: ...kernel,     load_and_register_attn_kernel, ) from transformers.masking_utils import ALL_MASK_ATTENTION_FUNCTIONS from transfor...

[View in documentation](test_kernels.py_docs.md)

### `transformers.modeling_utils`

Occurrences: 2

Context: ...ng_utils import ALL_MASK_ATTENTION_FUNCTIONS from transformers.modeling_utils import ALL_ATTENTION_FUNCTIONS from transformers....

[View in documentation](test_kernels.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...odeling_utils import ALL_ATTENTION_FUNCTIONS from transformers.testing_utils import (     TestCasePlus,     cleanup,     requi...

[View in documentation](test_kernels.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ...h_accelerator,     slow,     torch_device, ) from transformers.utils.import_utils import is_kernels_available   if is_kernels_avail...

[View in documentation](test_kernels.py_docs.md)

### `types`

Occurrences: 6

Context: ...ests/kernels/test_kernels.py   import copy import types from unittest.mock import patch  from transformer...

[View in documentation](test_kernels.py_docs.md)

### `unittest.mock`

Occurrences: 1

Context: ...s/test_kernels.py   import copy import types from unittest.mock import patch  from transformers import AutoModelF...

[View in documentation](test_kernels.py_docs.md)

### `use_kernels`

Occurrences: 16

Context: ...usalLM.from_pretrained(             cls.model_id, use_kernels=True, device_map=torch_device         )         c...

[View in documentation](test_kernels.py_docs.md)

### `user_agent`

Occurrences: 1

Context: ..._get_kernel(repo_id, revision=None, version=None, user_agent=None):                 call_count["n"] += 1      ...

[View in documentation](test_kernels.py_docs.md)

### `valid_keys`

Occurrences: 2

Context: ... self.assertIn(attn_impl, ALL_ATTENTION_FUNCTIONS.valid_keys())             # Cleanup registration to avoid le...

[View in documentation](test_kernels.py_docs.md)

### `version_spec`

Occurrences: 3

Context: ...EL_MAPPING         name = "causal-conv1d"         version_spec = ">=0.0.4,<0.1.0"         original_get_kernel = ...

[View in documentation](test_kernels.py_docs.md)

