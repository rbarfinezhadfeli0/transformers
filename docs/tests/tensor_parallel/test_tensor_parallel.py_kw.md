# Keywords: test_tensor_parallel.py

**File**: `tests/tensor_parallel/test_tensor_parallel.py`
**Keywords extracted**: 121

---

## Keyword Index

### `AutoModelForCausalLM`

Occurrences: 13

Context: ...ensors import safe_open  from transformers import AutoModelForCausalLM, AutoTokenizer, is_torch_available from transform...

[View in documentation](test_tensor_parallel.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...n  from transformers import AutoModelForCausalLM, AutoTokenizer, is_torch_available from transformers.integration...

[View in documentation](test_tensor_parallel.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tensor_parallel.py_docs.md)

### `JackFram`

Occurrences: 9

Context: ...t and retrieved correctly."""         model_id = "JackFram/llama-68m"         model = AutoModelForCausalLM.f...

[View in documentation](test_tensor_parallel.py_docs.md)

### `MockDeviceMesh`

Occurrences: 2

Context: ...pty(4, 512, 2 * PACKED_BLOCK_SIZE)          class MockDeviceMesh:             def size(self):                 retu...

[View in documentation](test_tensor_parallel.py_docs.md)

### `PySlice`

Occurrences: 1

Context: ...ype = lambda: "F32"  # get_packed_weights expects PySlice object         empty_param = torch.empty(4, 512, ...

[View in documentation](test_tensor_parallel.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...ice_count(torch_device)}")          with tempfile.TemporaryDirectory() as tmp_dir:             # First run with TP (di...

[View in documentation](test_tensor_parallel.py_docs.md)

### `TestCasePlus`

Occurrences: 4

Context: ...ghts from transformers.testing_utils import (     TestCasePlus,     backend_device_count,     get_torch_dist_uni...

[View in documentation](test_tensor_parallel.py_docs.md)

### `TestTensorParallel2Proc`

Occurrences: 3

Context: ...-v tests/tensor_parallel/test_tensor_parallel.py::TestTensorParallel2Proc::test_model_dense_forward_train # Run tests with ...

[View in documentation](test_tensor_parallel.py_docs.md)

### `TestTensorParallel4Proc`

Occurrences: 1

Context: ...h 2 processes."""      nproc_per_node = 2   class TestTensorParallel4Proc(TestTensorParallelBase):     """Test tensor paral...

[View in documentation](test_tensor_parallel.py_docs.md)

### `TestTensorParallelBase`

Occurrences: 3

Context: ...gs)     model.save_pretrained(result_dir)   class TestTensorParallelBase(TestCasePlus):     """Base class for tensor paral...

[View in documentation](test_tensor_parallel.py_docs.md)

### `TestTensorParallelProperties`

Occurrences: 1

Context: ...npacked_weights, original_packed_weights)   class TestTensorParallelProperties(TestCasePlus):     def test_tp_plan_property_sett...

[View in documentation](test_tensor_parallel.py_docs.md)

### `TestTensorParallelUtils`

Occurrences: 1

Context: ...urn wrapper      return _init_distributed   class TestTensorParallelUtils(TestCasePlus):     def test_packed_unpacked_conve...

[View in documentation](test_tensor_parallel.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...lid parallel style         with self.assertRaises(ValueError) as context:             model.tp_plan = {"layers...

[View in documentation](test_tensor_parallel.py_docs.md)

### `_init_distributed`

Occurrences: 2

Context: ..._group()   def init_distributed(tp: int):     def _init_distributed(func):         def wrapper(*args, **kwargs):     ...

[View in documentation](test_tensor_parallel.py_docs.md)

### `_test_model_dense_backward_pass_impl`

Occurrences: 2

Context: ...().min().item()}"     )      dist.barrier()   def _test_model_dense_backward_pass_impl(rank):     """Implementation for comparing TP and...

[View in documentation](test_tensor_parallel.py_docs.md)

### `_test_model_dense_forward_compile_impl`

Occurrences: 3

Context: ....item()}"             )      dist.barrier()   def _test_model_dense_forward_compile_impl(rank, mode):     """Implementation for comparing ...

[View in documentation](test_tensor_parallel.py_docs.md)

### `_test_model_dense_forward_impl`

Occurrences: 3

Context: ... "colwise"})   # ====== TEST FUNCTIONS ====== def _test_model_dense_forward_impl(rank, mode):     """Implementation for comparing ...

[View in documentation](test_tensor_parallel.py_docs.md)

### `_test_model_dense_save_impl`

Occurrences: 3

Context: ...().min().item()}"     )      dist.barrier()   def _test_model_dense_save_impl(rank, tmp_dir):     """Implementation of test_mod...

[View in documentation](test_tensor_parallel.py_docs.md)

### `backend_device_count`

Occurrences: 13

Context: ...mers.testing_utils import (     TestCasePlus,     backend_device_count,     get_torch_dist_unique_port,     require_hugg...

[View in documentation](test_tensor_parallel.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...  model = model.to(device)     model.train()      batch_size, seq_length = 2, 10     torch.manual_seed(42)  # ...

[View in documentation](test_tensor_parallel.py_docs.md)

### `catch_warnings`

Occurrences: 2

Context: ... non-existent layer pattern         with warnings.catch_warnings(record=True) as w:             warnings.simplefil...

[View in documentation](test_tensor_parallel.py_docs.md)

### `colwise_rep`

Occurrences: 3

Context: ..._plan.update({"model.layers.*.self_attn.q_proj": "colwise_rep"})         expected_plan = {             "model.l...

[View in documentation](test_tensor_parallel.py_docs.md)

### `destroy_process_group`

Occurrences: 1

Context: ...args, **func_kwargs)      dist.barrier()     dist.destroy_process_group()   def init_distributed(tp: int):     def _init_...

[View in documentation](test_tensor_parallel.py_docs.md)

### `device_mesh`

Occurrences: 1

Context: ...hard = get_tensor_shard(grad, grad, param_tp.data.device_mesh, rank, placement.dim)                 else:      ...

[View in documentation](test_tensor_parallel.py_docs.md)

### `empty_param`

Occurrences: 3

Context: ...get_packed_weights expects PySlice object         empty_param = torch.empty(4, 512, 2 * PACKED_BLOCK_SIZE)     ...

[View in documentation](test_tensor_parallel.py_docs.md)

### `expected_plan`

Occurrences: 4

Context: ...l.layers.*.self_attn.k_proj": "colwise"})         expected_plan = {"model.layers.*.self_attn.q_proj": "colwise", ...

[View in documentation](test_tensor_parallel.py_docs.md)

### `from_pretrained`

Occurrences: 14

Context: ...m/llama-68m"         model = AutoModelForCausalLM.from_pretrained(model_id, dtype="auto")          # Test setting e...

[View in documentation](test_tensor_parallel.py_docs.md)

### `func_args`

Occurrences: 2

Context: ... as mp   def global_wrapper(rank, func, tp, port, func_args, func_kwargs):     def setup_dist_env(rank, world...

[View in documentation](test_tensor_parallel.py_docs.md)

### `func_kwargs`

Occurrences: 2

Context: ...f global_wrapper(rank, func, tp, port, func_args, func_kwargs):     def setup_dist_env(rank, world_size, port):...

[View in documentation](test_tensor_parallel.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...oj": "rowwise"},             {"model.layers.*.mlp.gate_proj": "colwise_rep"},         ]          for plan in ...

[View in documentation](test_tensor_parallel.py_docs.md)

### `get_dtype`

Occurrences: 1

Context: ...ACKED_BLOCK_SIZE)         original_packed_weights.get_dtype = lambda: "F32"  # get_packed_weights expects PyS...

[View in documentation](test_tensor_parallel.py_docs.md)

### `get_packed_weights`

Occurrences: 5

Context: ... transformers.integrations.tensor_parallel import get_packed_weights, get_tensor_shard, repack_weights from transforme...

[View in documentation](test_tensor_parallel.py_docs.md)

### `get_tensor`

Occurrences: 2

Context: ...                     non_tp_tensor = non_tp_model.get_tensor(non_tp_key)                     tp_tensor = tp_mo...

[View in documentation](test_tensor_parallel.py_docs.md)

### `get_tensor_shard`

Occurrences: 2

Context: ...ations.tensor_parallel import get_packed_weights, get_tensor_shard, repack_weights from transformers.testing_utils i...

[View in documentation](test_tensor_parallel.py_docs.md)

### `get_torch_dist_unique_port`

Occurrences: 2

Context: ...(     TestCasePlus,     backend_device_count,     get_torch_dist_unique_port,     require_huggingface_hub_greater_or_equal,   ...

[View in documentation](test_tensor_parallel.py_docs.md)

### `global_wrapper`

Occurrences: 2

Context: ...dist     import torch.multiprocessing as mp   def global_wrapper(rank, func, tp, port, func_args, func_kwargs):   ...

[View in documentation](test_tensor_parallel.py_docs.md)

### `grad_shard`

Occurrences: 6

Context: ...nd placement.dim is not None:                     grad_shard = get_tensor_shard(grad, grad, param_tp.data.devi...

[View in documentation](test_tensor_parallel.py_docs.md)

### `grad_tp`

Occurrences: 4

Context: ...t None:             grad = param.grad             grad_tp = param_tp.grad              if isinstance(param_...

[View in documentation](test_tensor_parallel.py_docs.md)

### `grad_tp_local`

Occurrences: 4

Context: ...e:                 grad_shard = grad              grad_tp_local = grad_tp.to_local() if isinstance(grad_tp, dist....

[View in documentation](test_tensor_parallel.py_docs.md)

### `init_distributed`

Occurrences: 7

Context: ....barrier()     dist.destroy_process_group()   def init_distributed(tp: int):     def _init_distributed(func):       ...

[View in documentation](test_tensor_parallel.py_docs.md)

### `init_process_group`

Occurrences: 2

Context: ...         torch.cuda.set_device(rank)         dist.init_process_group(backend="nccl", rank=rank, world_size=world_size)...

[View in documentation](test_tensor_parallel.py_docs.md)

### `input_ids`

Occurrences: 11

Context: ...in()      # Prepare inputs on the same device     input_ids = inputs.input_ids.to(device)      # Run forward ...

[View in documentation](test_tensor_parallel.py_docs.md)

### `invalid_style`

Occurrences: 2

Context: ...   model.tp_plan = {"layers.*.self_attn.q_proj": "invalid_style"}          self.assertIn("Unsupported tensor para...

[View in documentation](test_tensor_parallel.py_docs.md)

### `is_available`

Occurrences: 1

Context: ...st_env(rank, world_size, port)      if torch.cuda.is_available():         torch.cuda.set_device(rank)         di...

[View in documentation](test_tensor_parallel.py_docs.md)

### `is_initialized`

Occurrences: 1

Context: ...     model_id = "JackFram/llama-68m"      if dist.is_initialized():         kwargs = {"tp_plan": "auto"}         r...

[View in documentation](test_tensor_parallel.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...rmers import AutoModelForCausalLM, AutoTokenizer, is_torch_available from transformers.integrations.tensor_parallel im...

[View in documentation](test_tensor_parallel.py_docs.md)

### `k_proj`

Occurrences: 4

Context: ...  model.tp_plan.update({"model.layers.*.self_attn.k_proj": "colwise"})         expected_plan = {"model.lay...

[View in documentation](test_tensor_parallel.py_docs.md)

### `layer_warnings`

Occurrences: 3

Context: ...that are not about layer patterns                 layer_warnings = [                     warning                  ...

[View in documentation](test_tensor_parallel.py_docs.md)

### `logits_tp`

Occurrences: 8

Context: ...         outputs_tp = model_tp(input_ids)         logits_tp = outputs_tp.logits      # Compare outputs - they...

[View in documentation](test_tensor_parallel.py_docs.md)

### `loss_tp`

Occurrences: 5

Context: ...tputs_tp = model_tp(input_ids, labels=labels)     loss_tp = outputs_tp.loss     loss_tp.backward()      ass...

[View in documentation](test_tensor_parallel.py_docs.md)

### `manual_seed`

Occurrences: 4

Context: ...re same random seed for reproducibility     torch.manual_seed(0)      # Load tokenizer and prepare inputs - sam...

[View in documentation](test_tensor_parallel.py_docs.md)

### `mock_mesh`

Occurrences: 3

Context: ...self):                 return WORLD_SIZE          mock_mesh = (             MockDeviceMesh()         )  # get...

[View in documentation](test_tensor_parallel.py_docs.md)

### `model_id`

Occurrences: 23

Context: ...ty can be set and retrieved correctly."""         model_id = "JackFram/llama-68m"         model = AutoModelF...

[View in documentation](test_tensor_parallel.py_docs.md)

### `model_tp`

Occurrences: 17

Context: ...    # Load TP model first to determine device     model_tp = AutoModelForCausalLM.from_pretrained(model_id, ...

[View in documentation](test_tensor_parallel.py_docs.md)

### `name_tp`

Occurrences: 1

Context: ...ference gradient to match     for (name, param), (name_tp, param_tp) in zip(model.named_parameters(), model...

[View in documentation](test_tensor_parallel.py_docs.md)

### `named_parameters`

Occurrences: 2

Context: ...r (name, param), (name_tp, param_tp) in zip(model.named_parameters(), model_tp.named_parameters()):         if param...

[View in documentation](test_tensor_parallel.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ... # Run forward pass on both models     with torch.no_grad():         # Non-TP model output         outputs ...

[View in documentation](test_tensor_parallel.py_docs.md)

### `non_tp_key`

Occurrences: 4

Context: ...device="cpu", framework="pt")                 for non_tp_key in non_tp_model.keys():                     non_t...

[View in documentation](test_tensor_parallel.py_docs.md)

### `non_tp_model`

Occurrences: 3

Context: ..."):                     continue                  non_tp_model = safe_open(os.path.join(non_tp_model_path, filen...

[View in documentation](test_tensor_parallel.py_docs.md)

### `non_tp_model_path`

Occurrences: 3

Context: ...st_model_dense_save_impl(0, tmp_dir)              non_tp_model_path = os.path.join(tmp_dir, "nontp")             tp_m...

[View in documentation](test_tensor_parallel.py_docs.md)

### `non_tp_tensor`

Occurrences: 3

Context: ...p_key in non_tp_model.keys():                     non_tp_tensor = non_tp_model.get_tensor(non_tp_key)            ...

[View in documentation](test_tensor_parallel.py_docs.md)

### `nproc_per_node`

Occurrences: 34

Context: ...ss for tensor parallel tests. Subclasses must set nproc_per_node."""      nproc_per_node = None      @require_torc...

[View in documentation](test_tensor_parallel.py_docs.md)

### `original_packed_weights`

Occurrences: 5

Context: ... SHARDING_DIM = 2         NUM_BLOCKS = 2          original_packed_weights = torch.randn(4, 512, 2 * PACKED_BLOCK_SIZE)     ...

[View in documentation](test_tensor_parallel.py_docs.md)

### `outputs_tp`

Occurrences: 6

Context: ...outputs.logits          # TP model output         outputs_tp = model_tp(input_ids)         logits_tp = outputs...

[View in documentation](test_tensor_parallel.py_docs.md)

### `packed_weights`

Occurrences: 2

Context: ... # simulate all gather of sharded weights         packed_weights = torch.cat([packed_weights_0, packed_weights_1],...

[View in documentation](test_tensor_parallel.py_docs.md)

### `param_tp`

Occurrences: 6

Context: ...radient to match     for (name, param), (name_tp, param_tp) in zip(model.named_parameters(), model_tp.named_...

[View in documentation](test_tensor_parallel.py_docs.md)

### `q_proj`

Occurrences: 8

Context: ...n         valid_plan = {"model.layers.*.self_attn.q_proj": "colwise"}         model.tp_plan = valid_plan  ...

[View in documentation](test_tensor_parallel.py_docs.md)

### `repack_weights`

Occurrences: 2

Context: ...llel import get_packed_weights, get_tensor_shard, repack_weights from transformers.testing_utils import (     Test...

[View in documentation](test_tensor_parallel.py_docs.md)

### `require_huggingface_hub_greater_or_equal`

Occurrences: 2

Context: ...device_count,     get_torch_dist_unique_port,     require_huggingface_hub_greater_or_equal,     require_torch_multi_accelerator,     torch_d...

[View in documentation](test_tensor_parallel.py_docs.md)

### `require_torch_multi_accelerator`

Occurrences: 7

Context: ...    require_huggingface_hub_greater_or_equal,     require_torch_multi_accelerator,     torch_device, )   if is_torch_available():  ...

[View in documentation](test_tensor_parallel.py_docs.md)

### `result_dir`

Occurrences: 3

Context: ...d():         kwargs = {"tp_plan": "auto"}         result_dir = f"{tmp_dir}/tp"     else:         kwargs = {}  ...

[View in documentation](test_tensor_parallel.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...mpt = "Can I help"     inputs = tokenizer(prompt, return_tensors="pt")      # Load TP model first to determine dev...

[View in documentation](test_tensor_parallel.py_docs.md)

### `safe_open`

Occurrences: 3

Context: ...tempfile import warnings  from safetensors import safe_open  from transformers import AutoModelForCausalLM, A...

[View in documentation](test_tensor_parallel.py_docs.md)

### `safetensors`

Occurrences: 2

Context: ..." import os import tempfile import warnings  from safetensors import safe_open  from transformers import AutoMo...

[View in documentation](test_tensor_parallel.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...lLM.from_pretrained(model_id, **kwargs)     model.save_pretrained(result_dir)   class TestTensorParallelBase(TestCa...

[View in documentation](test_tensor_parallel.py_docs.md)

### `self_attn`

Occurrences: 12

Context: ... valid plan         valid_plan = {"model.layers.*.self_attn.q_proj": "colwise"}         model.tp_plan = valid...

[View in documentation](test_tensor_parallel.py_docs.md)

### `seq_length`

Occurrences: 3

Context: ...del.to(device)     model.train()      batch_size, seq_length = 2, 10     torch.manual_seed(42)  # Different se...

[View in documentation](test_tensor_parallel.py_docs.md)

### `set_device`

Occurrences: 1

Context: ... if torch.cuda.is_available():         torch.cuda.set_device(rank)         dist.init_process_group(backend="nc...

[View in documentation](test_tensor_parallel.py_docs.md)

### `setup_dist_env`

Occurrences: 2

Context: ... func, tp, port, func_args, func_kwargs):     def setup_dist_env(rank, world_size, port):         os.environ["WORL...

[View in documentation](test_tensor_parallel.py_docs.md)

### `size`

Occurrences: 2

Context: ...E)          class MockDeviceMesh:             def size(self):                 return WORLD_SIZE         ...

[View in documentation](test_tensor_parallel.py_docs.md)

### `spawn_args`

Occurrences: 2

Context: ...  port = get_torch_dist_unique_port()             spawn_args = (func, tp, port, args, kwargs)             mp.s...

[View in documentation](test_tensor_parallel.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...TensorParallel2Proc -k "forward" import os import tempfile import warnings  from safetensors import safe_ope...

[View in documentation](test_tensor_parallel.py_docs.md)

### `tensor_parallel`

Occurrences: 6

Context: ...nse.  # Run all tests: RUN_SLOW=1 pytest -v tests/tensor_parallel/test_tensor_parallel.py # Run specific config: RU...

[View in documentation](test_tensor_parallel.py_docs.md)

### `test_model_dense_backward_pass`

Occurrences: 1

Context: ...n")      @require_torch_multi_accelerator     def test_model_dense_backward_pass(self):         if self.nproc_per_node is None:   ...

[View in documentation](test_tensor_parallel.py_docs.md)

### `test_model_dense_forward_compile_eval`

Occurrences: 1

Context: ...)()      @require_torch_multi_accelerator     def test_model_dense_forward_compile_eval(self):         """Test that TP and non-TP models ...

[View in documentation](test_tensor_parallel.py_docs.md)

### `test_model_dense_forward_compile_train`

Occurrences: 1

Context: ...l")      @require_torch_multi_accelerator     def test_model_dense_forward_compile_train(self):         """Test that TP and non-TP models ...

[View in documentation](test_tensor_parallel.py_docs.md)

### `test_model_dense_forward_eval`

Occurrences: 1

Context: ...one      @require_torch_multi_accelerator     def test_model_dense_forward_eval(self):         """Test that TP and non-TP models ...

[View in documentation](test_tensor_parallel.py_docs.md)

### `test_model_dense_forward_train`

Occurrences: 2

Context: ...test_tensor_parallel.py::TestTensorParallel2Proc::test_model_dense_forward_train # Run tests with a specific prefix: RUN_SLOW=1 py...

[View in documentation](test_tensor_parallel.py_docs.md)

### `test_model_dense_save`

Occurrences: 1

Context: ....4")     @require_torch_multi_accelerator     def test_model_dense_save(self):         if self.nproc_per_node is None:   ...

[View in documentation](test_tensor_parallel.py_docs.md)

### `test_model_save`

Occurrences: 1

Context: ...ave_impl(rank, tmp_dir):     """Implementation of test_model_save for distributed execution."""     model_id = "Jac...

[View in documentation](test_tensor_parallel.py_docs.md)

### `test_packed_unpacked_conversion`

Occurrences: 1

Context: ...ss TestTensorParallelUtils(TestCasePlus):     def test_packed_unpacked_conversion(self):         WORLD_SIZE = 2         PACKED_BLOC...

[View in documentation](test_tensor_parallel.py_docs.md)

### `test_tensor_parallel`

Occurrences: 5

Context: ...tests: RUN_SLOW=1 pytest -v tests/tensor_parallel/test_tensor_parallel.py # Run specific config: RUN_SLOW=1 pytest -v te...

[View in documentation](test_tensor_parallel.py_docs.md)

### `test_tp_plan_none_handling`

Occurrences: 1

Context: ...ertEqual(model.tp_plan, valid_plans[-1])      def test_tp_plan_none_handling(self):         """Test that None values are handl...

[View in documentation](test_tensor_parallel.py_docs.md)

### `test_tp_plan_property_setter_getter`

Occurrences: 1

Context: ...stTensorParallelProperties(TestCasePlus):     def test_tp_plan_property_setter_getter(self):         """Test that tp_plan property can ...

[View in documentation](test_tensor_parallel.py_docs.md)

### `test_tp_plan_valid_layer_patterns`

Occurrences: 1

Context: ... match any parameters", warning_message)      def test_tp_plan_valid_layer_patterns(self):         """Test that valid layer patterns ...

[View in documentation](test_tensor_parallel.py_docs.md)

### `test_tp_plan_validation_invalid_style`

Occurrences: 1

Context: ...ssertEqual(model.tp_plan, expected_plan)      def test_tp_plan_validation_invalid_style(self):         """Test that invalid parallel styl...

[View in documentation](test_tensor_parallel.py_docs.md)

### `test_tp_plan_validation_nonexistent_layer_warning`

Occurrences: 1

Context: ...ted styles are", str(context.exception))      def test_tp_plan_validation_nonexistent_layer_warning(self):         """Test that warnings are issued f...

[View in documentation](test_tensor_parallel.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...et_tensor_shard, repack_weights from transformers.testing_utils import (     TestCasePlus,     backend_device_cou...

[View in documentation](test_tensor_parallel.py_docs.md)

### `tmp_dir`

Occurrences: 8

Context: ...barrier()   def _test_model_dense_save_impl(rank, tmp_dir):     """Implementation of test_model_save for di...

[View in documentation](test_tensor_parallel.py_docs.md)

### `to_local`

Occurrences: 1

Context: ...shard = grad              grad_tp_local = grad_tp.to_local() if isinstance(grad_tp, dist.tensor.DTensor) els...

[View in documentation](test_tensor_parallel.py_docs.md)

### `torch`

Occurrences: 29

Context: ...h_device, )   if is_torch_available():     import torch     import torch.distributed as dist     import t...

[View in documentation](test_tensor_parallel.py_docs.md)

### `torch.distributed`

Occurrences: 1

Context: ...is_torch_available():     import torch     import torch.distributed as dist     import torch.multiprocessing as mp   ...

[View in documentation](test_tensor_parallel.py_docs.md)

### `torch.multiprocessing`

Occurrences: 1

Context: ...h     import torch.distributed as dist     import torch.multiprocessing as mp   def global_wrapper(rank, func, tp, port, ...

[View in documentation](test_tensor_parallel.py_docs.md)

### `torch_device`

Occurrences: 13

Context: ...r_equal,     require_torch_multi_accelerator,     torch_device, )   if is_torch_available():     import torch   ...

[View in documentation](test_tensor_parallel.py_docs.md)

### `tp_model`

Occurrences: 2

Context: ...e), device="cpu", framework="pt")                 tp_model = safe_open(os.path.join(tp_model_path, filename)...

[View in documentation](test_tensor_parallel.py_docs.md)

### `tp_model_path`

Occurrences: 2

Context: ...path = os.path.join(tmp_dir, "nontp")             tp_model_path = os.path.join(tmp_dir, "tp")              for fi...

[View in documentation](test_tensor_parallel.py_docs.md)

### `tp_plan`

Occurrences: 21

Context: ...roperty_setter_getter(self):         """Test that tp_plan property can be set and retrieved correctly."""  ...

[View in documentation](test_tensor_parallel.py_docs.md)

### `tp_tensor`

Occurrences: 3

Context: ..._model.get_tensor(non_tp_key)                     tp_tensor = tp_model.get_tensor(non_tp_key)                ...

[View in documentation](test_tensor_parallel.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...warnings  from safetensors import safe_open  from transformers import AutoModelForCausalLM, AutoTokenizer, is_to...

[View in documentation](test_tensor_parallel.py_docs.md)

### `transformers.integrations.tensor_parallel`

Occurrences: 1

Context: ...rCausalLM, AutoTokenizer, is_torch_available from transformers.integrations.tensor_parallel import get_packed_weights, get_tensor_shard, repa...

[View in documentation](test_tensor_parallel.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ed_weights, get_tensor_shard, repack_weights from transformers.testing_utils import (     TestCasePlus,     backend_device_cou...

[View in documentation](test_tensor_parallel.py_docs.md)

### `unpacked_weights`

Occurrences: 2

Context: ...s_0, packed_weights_1], dim=SHARDING_DIM)         unpacked_weights = repack_weights(packed_weights, SHARDING_DIM, WO...

[View in documentation](test_tensor_parallel.py_docs.md)

### `use_fast`

Occurrences: 2

Context: ...kenizer = AutoTokenizer.from_pretrained(model_id, use_fast=False)     prompt = "Can I help"     inputs = tok...

[View in documentation](test_tensor_parallel.py_docs.md)

### `valid_plan`

Occurrences: 3

Context: ... {})          # Test setting a valid plan         valid_plan = {"model.layers.*.self_attn.q_proj": "colwise"} ...

[View in documentation](test_tensor_parallel.py_docs.md)

### `valid_plans`

Occurrences: 3

Context: ...rns that should match the model structure         valid_plans = [             {"model.layers.*.self_attn.q_proj...

[View in documentation](test_tensor_parallel.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...tic     input_ids = torch.randint(0, model.config.vocab_size, (batch_size, seq_length), device=device)     lab...

[View in documentation](test_tensor_parallel.py_docs.md)

### `warning_message`

Occurrences: 2

Context: ...          self.assertTrue(len(w) > 0)             warning_message = str(w[0].message)             self.assertIn("La...

[View in documentation](test_tensor_parallel.py_docs.md)

### `warnings`

Occurrences: 9

Context: ...roc -k "forward" import os import tempfile import warnings  from safetensors import safe_open  from transfor...

[View in documentation](test_tensor_parallel.py_docs.md)

### `world_size`

Occurrences: 10

Context: ..._args, func_kwargs):     def setup_dist_env(rank, world_size, port):         os.environ["WORLD_SIZE"] = str(wo...

[View in documentation](test_tensor_parallel.py_docs.md)

### `wrapper`

Occurrences: 2

Context: ...nt):     def _init_distributed(func):         def wrapper(*args, **kwargs):             world_size = tp    ...

[View in documentation](test_tensor_parallel.py_docs.md)

