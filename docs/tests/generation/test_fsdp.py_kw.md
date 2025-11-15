# Keywords: test_fsdp.py

**File**: `tests/generation/test_fsdp.py`
**Keywords extracted**: 87

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...: bool         fsdp2: bool      parser = argparse.ArgumentParser()     group = parser.add_mutually_exclusive_group...

[View in documentation](test_fsdp.py_docs.md)

### `AutoModelForCausalLM`

Occurrences: 3

Context: ...er_auto_wrap_policy      from transformers import AutoModelForCausalLM, AutoTokenizer     from transformers.models.gpt2....

[View in documentation](test_fsdp.py_docs.md)

### `AutoModelForTokenClassification`

Occurrences: 2

Context: ... fully_shard             from transformers import AutoModelForTokenClassification              torch.distributed.init_process_group...

[View in documentation](test_fsdp.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...   from transformers import AutoModelForCausalLM, AutoTokenizer     from transformers.models.gpt2.modeling_gpt2 i...

[View in documentation](test_fsdp.py_docs.md)

### `CLIArgs`

Occurrences: 2

Context: ..../tests/generation/test_fsdp.py --fsdp      class CLIArgs(argparse.Namespace):         fsdp: bool         f...

[View in documentation](test_fsdp.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...parse import textwrap from collections.abc import Callable from typing import Any  from transformers import ...

[View in documentation](test_fsdp.py_docs.md)

### `FullyShardedDataParallel`

Occurrences: 3

Context: ...evice_mesh     from torch.distributed.fsdp import FullyShardedDataParallel     from torch.distributed.fsdp.wrap import trans...

[View in documentation](test_fsdp.py_docs.md)

### `GPT2Block`

Occurrences: 3

Context: ...rom transformers.models.gpt2.modeling_gpt2 import GPT2Block      data = 4 * [         "Hello world!",        ...

[View in documentation](test_fsdp.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_fsdp.py_docs.md)

### `TestCasePlus`

Occurrences: 3

Context: ...able from transformers.testing_utils import (     TestCasePlus,     backend_device_count,     backend_torch_acce...

[View in documentation](test_fsdp.py_docs.md)

### `TestFSDPGeneration`

Occurrences: 1

Context: ...k"],             max_length=30,         )   class TestFSDPGeneration(TestCasePlus):     @require_torch_multi_accelerat...

[View in documentation](test_fsdp.py_docs.md)

### `TestFSDPGenericTaskModel`

Occurrences: 1

Context: ...ould have caused an error in the sub-call   class TestFSDPGenericTaskModel(TestCasePlus):     nproc_per_node = 2      def te...

[View in documentation](test_fsdp.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...         fsdp2_generate()     else:         raise ValueError("Missing test selection") ...

[View in documentation](test_fsdp.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...= parser.add_mutually_exclusive_group()     group.add_argument("--fsdp", action="store_true")     group.add_argu...

[View in documentation](test_fsdp.py_docs.md)

### `add_mutually_exclusive_group`

Occurrences: 1

Context: ...er = argparse.ArgumentParser()     group = parser.add_mutually_exclusive_group()     group.add_argument("--fsdp", action="store_...

[View in documentation](test_fsdp.py_docs.md)

### `argparse`

Occurrences: 3

Context: ...ions and # limitations under the License.  import argparse import textwrap from collections.abc import Calla...

[View in documentation](test_fsdp.py_docs.md)

### `attention_mask`

Occurrences: 4

Context: ...    input_ids=batch["input_ids"],                 attention_mask=batch["attention_mask"],                 max_leng...

[View in documentation](test_fsdp.py_docs.md)

### `auto_wrap_policy`

Occurrences: 1

Context: ...ardedDataParallel(             model,             auto_wrap_policy=functools.partial(transformer_auto_wrap_policy, t...

[View in documentation](test_fsdp.py_docs.md)

### `backend_device_count`

Occurrences: 4

Context: ...mers.testing_utils import (     TestCasePlus,     backend_device_count,     backend_torch_accelerator_module,     execut...

[View in documentation](test_fsdp.py_docs.md)

### `backend_torch_accelerator_module`

Occurrences: 3

Context: ...(     TestCasePlus,     backend_device_count,     backend_torch_accelerator_module,     execute_subprocess_async,     get_torch_dist...

[View in documentation](test_fsdp.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...he License.  import argparse import textwrap from collections.abc import Callable from typing import Any  from tran...

[View in documentation](test_fsdp.py_docs.md)

### `destroy_process_group`

Occurrences: 2

Context: ...       finally:                 torch.distributed.destroy_process_group()          return wrapped      @manage_process_gr...

[View in documentation](test_fsdp.py_docs.md)

### `device_count`

Occurrences: 6

Context: ...ed(*args: Any, **kwargs: Any) -> Any:             device_count = backend_device_count(torch_device)             ...

[View in documentation](test_fsdp.py_docs.md)

### `device_mesh`

Occurrences: 1

Context: ...er_fsdp_forward_method     from torch.distributed.device_mesh import init_device_mesh     from torch.distribute...

[View in documentation](test_fsdp.py_docs.md)

### `distributed_args`

Occurrences: 4

Context: ...ount = backend_device_count(torch_device)         distributed_args = f"""--nproc_per_node={device_count}            ...

[View in documentation](test_fsdp.py_docs.md)

### `execute_subprocess_async`

Occurrences: 3

Context: ..._count,     backend_torch_accelerator_module,     execute_subprocess_async,     get_torch_dist_unique_port,     require_torc...

[View in documentation](test_fsdp.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...et_rank()))          model = AutoModelForCausalLM.from_pretrained("hf-internal-testing/tiny-random-gpt2").to(device...

[View in documentation](test_fsdp.py_docs.md)

### `fsdp2_generate`

Occurrences: 2

Context: ...             )      @manage_process_group     def fsdp2_generate():         torch_accelerator_module = backend_tor...

[View in documentation](test_fsdp.py_docs.md)

### `fsdp_generate`

Occurrences: 2

Context: ...return wrapped      @manage_process_group     def fsdp_generate():         torch_accelerator_module = backend_tor...

[View in documentation](test_fsdp.py_docs.md)

### `fsdp_model`

Occurrences: 3

Context: ...al-testing/tiny-random-gpt2").to(device)          fsdp_model = FullyShardedDataParallel(             model,   ...

[View in documentation](test_fsdp.py_docs.md)

### `fully_shard`

Occurrences: 5

Context: ...   from torch.distributed._composable.fsdp import fully_shard, register_fsdp_forward_method     from torch.dist...

[View in documentation](test_fsdp.py_docs.md)

### `functools`

Occurrences: 2

Context: ...x_available   if is_torch_available():     import functools      import torch      if is_torch_xpu_available(...

[View in documentation](test_fsdp.py_docs.md)

### `get_env`

Occurrences: 3

Context: ...gs         execute_subprocess_async(cmd, env=self.get_env())         # successful return here == success - ...

[View in documentation](test_fsdp.py_docs.md)

### `get_rank`

Occurrences: 3

Context: ...(device := torch.device(rank := torch.distributed.get_rank()))          model = AutoModelForCausalLM.from_pr...

[View in documentation](test_fsdp.py_docs.md)

### `get_torch_dist_unique_port`

Occurrences: 3

Context: ...lerator_module,     execute_subprocess_async,     get_torch_dist_unique_port,     require_torch_multi_accelerator,     torch_d...

[View in documentation](test_fsdp.py_docs.md)

### `get_world_size`

Occurrences: 1

Context: ... init_device_mesh(device.type, (torch.distributed.get_world_size(),))         for submodule in model.modules():   ...

[View in documentation](test_fsdp.py_docs.md)

### `init_device_mesh`

Occurrences: 2

Context: ...hod     from torch.distributed.device_mesh import init_device_mesh     from torch.distributed.fsdp import FullyShard...

[View in documentation](test_fsdp.py_docs.md)

### `init_method`

Occurrences: 1

Context: ...="nccl" if torch.cuda.is_available() else "gloo", init_method="env://"             )             rank = torch.d...

[View in documentation](test_fsdp.py_docs.md)

### `init_process_group`

Occurrences: 2

Context: ...count(torch_device)             torch.distributed.init_process_group(world_size=device_count)             try:        ...

[View in documentation](test_fsdp.py_docs.md)

### `input_ids`

Occurrences: 4

Context: ...  _ = fsdp_model.module.generate(                 input_ids=batch["input_ids"],                 attention_mas...

[View in documentation](test_fsdp.py_docs.md)

### `intel_extension_for_pytorch`

Occurrences: 1

Context: ...       if is_ipex_available():             import intel_extension_for_pytorch  # noqa: F401         if is_ccl_available():     ...

[View in documentation](test_fsdp.py_docs.md)

### `is_available`

Occurrences: 2

Context: ...oup(                 backend="nccl" if torch.cuda.is_available() else "gloo", init_method="env://"             )...

[View in documentation](test_fsdp.py_docs.md)

### `is_ccl_available`

Occurrences: 2

Context: ...e,     torchrun, ) from transformers.utils import is_ccl_available, is_ipex_available   if is_torch_available():    ...

[View in documentation](test_fsdp.py_docs.md)

### `is_ipex_available`

Occurrences: 2

Context: ... from transformers.utils import is_ccl_available, is_ipex_available   if is_torch_available():     import functools  ...

[View in documentation](test_fsdp.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ... from typing import Any  from transformers import is_torch_available, is_torch_xpu_available from transformers.testing...

[View in documentation](test_fsdp.py_docs.md)

### `is_torch_xpu_available`

Occurrences: 2

Context: ...Any  from transformers import is_torch_available, is_torch_xpu_available from transformers.testing_utils import (     Test...

[View in documentation](test_fsdp.py_docs.md)

### `limit_all_gathers`

Occurrences: 1

Context: ..., transformer_layer_cls={GPT2Block}),             limit_all_gathers=True,             use_orig_params=True,         )...

[View in documentation](test_fsdp.py_docs.md)

### `manage_process_group`

Occurrences: 3

Context: ...own fox jumps over the lazy dog.",     ]      def manage_process_group(func: Callable[..., Any]) -> Callable[..., Any]: ...

[View in documentation](test_fsdp.py_docs.md)

### `master_port`

Occurrences: 2

Context: ...f"""--nproc_per_node={device_count}             --master_port={get_torch_dist_unique_port()}             {self....

[View in documentation](test_fsdp.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...ion_mask=batch["attention_mask"],                 max_length=30,             )      @manage_process_group     ...

[View in documentation](test_fsdp.py_docs.md)

### `nproc_per_node`

Occurrences: 5

Context: ...nt(torch_device)         distributed_args = f"""--nproc_per_node={device_count}             --master_port={get_tor...

[View in documentation](test_fsdp.py_docs.md)

### `oneccl_bindings_for_pytorch`

Occurrences: 1

Context: ...        if is_ccl_available():             import oneccl_bindings_for_pytorch  # noqa: F401     import torch.distributed     fr...

[View in documentation](test_fsdp.py_docs.md)

### `output_dir`

Occurrences: 2

Context: ...hon -m torch.distributed.run --nproc_per_node 2 --output_dir output_dir ./tests/generation/test_fsdp.py --fsdp...

[View in documentation](test_fsdp.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ..."--fsdp2", action="store_true")     args = parser.parse_args(namespace=CLIArgs())      if args.fsdp:         f...

[View in documentation](test_fsdp.py_docs.md)

### `register_fsdp_forward_method`

Occurrences: 2

Context: ....distributed._composable.fsdp import fully_shard, register_fsdp_forward_method     from torch.distributed.device_mesh import ini...

[View in documentation](test_fsdp.py_docs.md)

### `require_torch_multi_accelerator`

Occurrences: 3

Context: ...rocess_async,     get_torch_dist_unique_port,     require_torch_multi_accelerator,     torch_device,     torchrun, ) from transform...

[View in documentation](test_fsdp.py_docs.md)

### `return_attention_mask`

Occurrences: 2

Context: ...atch = tokenizer(data[rank], return_tensors="pt", return_attention_mask=True).to(device)          with FullyShardedDataPa...

[View in documentation](test_fsdp.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...ndom-gpt2")         batch = tokenizer(data[rank], return_tensors="pt", return_attention_mask=True).to(device)     ...

[View in documentation](test_fsdp.py_docs.md)

### `script_to_run`

Occurrences: 2

Context: ..._generic_task_model_can_be_sharded(self):         script_to_run = textwrap.dedent(             """             im...

[View in documentation](test_fsdp.py_docs.md)

### `set_device`

Occurrences: 3

Context: ...le(torch_device)         torch_accelerator_module.set_device(device := torch.device(rank := torch.distributed....

[View in documentation](test_fsdp.py_docs.md)

### `store_true`

Occurrences: 2

Context: ..._group()     group.add_argument("--fsdp", action="store_true")     group.add_argument("--fsdp2", action="store...

[View in documentation](test_fsdp.py_docs.md)

### `summon_full_params`

Occurrences: 1

Context: ...to(device)          with FullyShardedDataParallel.summon_full_params(fsdp_model):             _ = fsdp_model.module.ge...

[View in documentation](test_fsdp.py_docs.md)

### `test_file_dir`

Occurrences: 2

Context: ...={get_torch_dist_unique_port()}             {self.test_file_dir}/test_fsdp.py         """.split()         args = ...

[View in documentation](test_fsdp.py_docs.md)

### `test_fsdp`

Occurrences: 3

Context: ...t_unique_port()}             {self.test_file_dir}/test_fsdp.py         """.split()         args = ["--fsdp"] ...

[View in documentation](test_fsdp.py_docs.md)

### `test_fsdp2_generate`

Occurrences: 1

Context: ...all      @require_torch_multi_accelerator     def test_fsdp2_generate(self):         device_count = backend_device_coun...

[View in documentation](test_fsdp.py_docs.md)

### `test_fsdp_generate`

Occurrences: 1

Context: ...us):     @require_torch_multi_accelerator     def test_fsdp_generate(self):         device_count = backend_device_coun...

[View in documentation](test_fsdp.py_docs.md)

### `test_generic_task_model_can_be_sharded`

Occurrences: 1

Context: ...el(TestCasePlus):     nproc_per_node = 2      def test_generic_task_model_can_be_sharded(self):         script_to_run = textwrap.dedent(  ...

[View in documentation](test_fsdp.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ailable, is_torch_xpu_available from transformers.testing_utils import (     TestCasePlus,     backend_device_cou...

[View in documentation](test_fsdp.py_docs.md)

### `textwrap`

Occurrences: 2

Context: ...ations under the License.  import argparse import textwrap from collections.abc import Callable from typing ...

[View in documentation](test_fsdp.py_docs.md)

### `torch`

Occurrences: 23

Context: ...rch_available():     import functools      import torch      if is_torch_xpu_available():         if is_i...

[View in documentation](test_fsdp.py_docs.md)

### `torch.distributed`

Occurrences: 16

Context: ...ccl_bindings_for_pytorch  # noqa: F401     import torch.distributed     from torch.distributed._composable.fsdp impor...

[View in documentation](test_fsdp.py_docs.md)

### `torch.distributed._composable.fsdp`

Occurrences: 1

Context: ... noqa: F401     import torch.distributed     from torch.distributed._composable.fsdp import fully_shard, register_fsdp_forward_method ...

[View in documentation](test_fsdp.py_docs.md)

### `torch.distributed.device_mesh`

Occurrences: 1

Context: ...ully_shard, register_fsdp_forward_method     from torch.distributed.device_mesh import init_device_mesh     from torch.distribute...

[View in documentation](test_fsdp.py_docs.md)

### `torch.distributed.fsdp`

Occurrences: 3

Context: ...uted.device_mesh import init_device_mesh     from torch.distributed.fsdp import FullyShardedDataParallel     from torch.di...

[View in documentation](test_fsdp.py_docs.md)

### `torch.distributed.fsdp.wrap`

Occurrences: 1

Context: ...ted.fsdp import FullyShardedDataParallel     from torch.distributed.fsdp.wrap import transformer_auto_wrap_policy      from tra...

[View in documentation](test_fsdp.py_docs.md)

### `torch_accelerator_module`

Occurrences: 4

Context: ...ge_process_group     def fsdp_generate():         torch_accelerator_module = backend_torch_accelerator_module(torch_device) ...

[View in documentation](test_fsdp.py_docs.md)

### `torch_device`

Occurrences: 6

Context: ...ue_port,     require_torch_multi_accelerator,     torch_device,     torchrun, ) from transformers.utils import i...

[View in documentation](test_fsdp.py_docs.md)

### `transformer_auto_wrap_policy`

Occurrences: 2

Context: ...allel     from torch.distributed.fsdp.wrap import transformer_auto_wrap_policy      from transformers import AutoModelForCausalL...

[View in documentation](test_fsdp.py_docs.md)

### `transformer_layer_cls`

Occurrences: 1

Context: ...y=functools.partial(transformer_auto_wrap_policy, transformer_layer_cls={GPT2Block}),             limit_all_gathers=True,...

[View in documentation](test_fsdp.py_docs.md)

### `transformers`

Occurrences: 6

Context: ....abc import Callable from typing import Any  from transformers import is_torch_available, is_torch_xpu_available...

[View in documentation](test_fsdp.py_docs.md)

### `transformers.models.gpt2.modeling_gpt2`

Occurrences: 1

Context: ...port AutoModelForCausalLM, AutoTokenizer     from transformers.models.gpt2.modeling_gpt2 import GPT2Block      data = 4 * [         "Hello...

[View in documentation](test_fsdp.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...t is_torch_available, is_torch_xpu_available from transformers.testing_utils import (     TestCasePlus,     backend_device_cou...

[View in documentation](test_fsdp.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...celerator,     torch_device,     torchrun, ) from transformers.utils import is_ccl_available, is_ipex_available   if i...

[View in documentation](test_fsdp.py_docs.md)

### `typing`

Occurrences: 1

Context: ...extwrap from collections.abc import Callable from typing import Any  from transformers import is_torch_ava...

[View in documentation](test_fsdp.py_docs.md)

### `use_orig_params`

Occurrences: 1

Context: ...,             limit_all_gathers=True,             use_orig_params=True,         )          tokenizer = AutoTokenize...

[View in documentation](test_fsdp.py_docs.md)

### `world_size`

Occurrences: 1

Context: ...             torch.distributed.init_process_group(world_size=device_count)             try:                 re...

[View in documentation](test_fsdp.py_docs.md)

### `wrapped`

Occurrences: 3

Context: ...truction of the distributed process group for the wrapped function."""          def wrapped(*args: Any, **k...

[View in documentation](test_fsdp.py_docs.md)

