# Keywords: model_debugging_utils.py

**File**: `src/transformers/model_debugging_utils.py`
**Keywords extracted**: 77

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Inc. team. # All rights reserved. # # Licensed un...

[View in documentation](model_debugging_utils.py_docs.md)

### `Image`

Occurrences: 2

Context: ...  ```python     import torch      from PIL import Image     from transformers import LlavaProcessor, Llav...

[View in documentation](model_debugging_utils.py_docs.md)

### `LlavaForConditionalGeneration`

Occurrences: 2

Context: ...mage     from transformers import LlavaProcessor, LlavaForConditionalGeneration, model_addition_debugger_context      torch.rando...

[View in documentation](model_debugging_utils.py_docs.md)

### `LlavaProcessor`

Occurrences: 2

Context: ...rom PIL import Image     from transformers import LlavaProcessor, LlavaForConditionalGeneration, model_addition_de...

[View in documentation](model_debugging_utils.py_docs.md)

### `Optional`

Occurrences: 8

Context: ...stdout from io import StringIO from typing import Optional  from .utils import logging from .utils.import_ut...

[View in documentation](model_debugging_utils.py_docs.md)

### `PreTrainedModel`

Occurrences: 1

Context: ...pass into a call tree.      Args:         model (`PreTrainedModel`, `nn.Module`): Model to wrap.         debug_path...

[View in documentation](model_debugging_utils.py_docs.md)

### `SafeTensors`

Occurrences: 9

Context: ...ults to `None`): Directory to dump debug JSON and SafeTensors files.         use_repr (bool, *optional*, defaul...

[View in documentation](model_debugging_utils.py_docs.md)

### `StringIO`

Occurrences: 2

Context: ...rt contextmanager, redirect_stdout from io import StringIO from typing import Optional  from .utils import l...

[View in documentation](model_debugging_utils.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...ut = f"./{path_to_value}"     else:         raise ValueError(f"{use_repr=} and {path_to_value=} cannot both be...

[View in documentation](model_debugging_utils.py_docs.md)

### `_attach_debugger_logic`

Occurrences: 2

Context: ...:         json.dump(tree_copy, f, indent=2)   def _attach_debugger_logic(     model,     debug_path: str = ".",     do_pru...

[View in documentation](model_debugging_utils.py_docs.md)

### `_dtensor_repr`

Occurrences: 1

Context: ...SS_REGEX.sub("object at 0xXXXXXXXX", x_str)   def _dtensor_repr(x):     """Return a stable string representation ...

[View in documentation](model_debugging_utils.py_docs.md)

### `_is_rank_zero`

Occurrences: 6

Context: ...lse   logger = logging.get_logger(__name__)   def _is_rank_zero():     """Return True if rank=0 or we aren't runn...

[View in documentation](model_debugging_utils.py_docs.md)

### `_repr_to_list`

Occurrences: 2

Context: ..._mode=True)      if use_repr:         value_out = _repr_to_list(value)     elif path_to_value:         if not pat...

[View in documentation](model_debugging_utils.py_docs.md)

### `_sanitize_repr_for_diff`

Occurrences: 7

Context: ...X = re.compile(r"object at 0x[0-9A-Fa-f]+")   def _sanitize_repr_for_diff(x_str: str) -> str:     """     Replace memory ad...

[View in documentation](model_debugging_utils.py_docs.md)

### `_serialize_io`

Occurrences: 7

Context: ...))),             }         )     return out   def _serialize_io(value, debug_path: Optional[str] = None, use_repr...

[View in documentation](model_debugging_utils.py_docs.md)

### `_serialize_tensor_like_io`

Occurrences: 3

Context: ...l_tensor)}"     return "DTensor(non-rank0)"   def _serialize_tensor_like_io(     value, debug_path: Optional[str] = None, use...

[View in documentation](model_debugging_utils.py_docs.md)

### `class_name`

Occurrences: 7

Context: ...to that file in the `value` property.     """     class_name = model.__class__.__name__      # Prepare data st...

[View in documentation](model_debugging_utils.py_docs.md)

### `clean`

Occurrences: 5

Context: ...optimize?     def strip_values(node):         def clean(val):             if isinstance(val, dict):      ...

[View in documentation](model_debugging_utils.py_docs.md)

### `contextlib`

Occurrences: 1

Context: ...rt functools import json import os import re from contextlib import contextmanager, redirect_stdout from io im...

[View in documentation](model_debugging_utils.py_docs.md)

### `contextmanager`

Occurrences: 2

Context: ...t json import os import re from contextlib import contextmanager, redirect_stdout from io import StringIO from typ...

[View in documentation](model_debugging_utils.py_docs.md)

### `debug_path`

Occurrences: 39

Context: ...nk0)"   def _serialize_tensor_like_io(     value, debug_path: Optional[str] = None, use_repr: bool = True, pat...

[View in documentation](model_debugging_utils.py_docs.md)

### `dict_inputs`

Occurrences: 6

Context: ...:             if _is_rank_zero():                 dict_inputs = {"args": inps, "kwargs": kws}                 d...

[View in documentation](model_debugging_utils.py_docs.md)

### `do_prune_layers`

Occurrences: 6

Context: ..._logic(     model,     debug_path: str = ".",     do_prune_layers: bool = True,     use_repr: bool = True, ):     "...

[View in documentation](model_debugging_utils.py_docs.md)

### `exist_ok`

Occurrences: 2

Context: ...         try:             os.makedirs(debug_path, exist_ok=True)             base = os.path.join(debug_path,...

[View in documentation](model_debugging_utils.py_docs.md)

### `forward_method`

Occurrences: 2

Context: ...d model     finally:         for module_instance, forward_method in orig_forwards.items():             module_inst...

[View in documentation](model_debugging_utils.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...f/llava-1.5-7b-hf"     processor = LlavaProcessor.from_pretrained(model_id)     model = LlavaForConditionalGenerati...

[View in documentation](model_debugging_utils.py_docs.md)

### `full_path`

Occurrences: 6

Context: ...r.info(f"Writing model trace at {base}.json")     full_path = base + "_FULL_TENSORS.json"     summary_path = ...

[View in documentation](model_debugging_utils.py_docs.md)

### `functools`

Occurrences: 3

Context: ...ions and # limitations under the License.  import functools import json import os import re from contextlib i...

[View in documentation](model_debugging_utils.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._distributed_available = False   logger = logging.get_logger(__name__)   def _is_rank_zero():     """Return Tr...

[View in documentation](model_debugging_utils.py_docs.md)

### `get_rank`

Occurrences: 1

Context: ...         return True     return torch.distributed.get_rank() == 0   MEMORY_ADDRESS_REGEX = re.compile(r"obje...

[View in documentation](model_debugging_utils.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ... Optional  from .utils import logging from .utils.import_utils import is_torch_available, requires   if is_torch...

[View in documentation](model_debugging_utils.py_docs.md)

### `is_available`

Occurrences: 1

Context: ...odels to `transformers`.     if torch.distributed.is_available():         import torch.distributed.tensor       ...

[View in documentation](model_debugging_utils.py_docs.md)

### `is_initialized`

Occurrences: 1

Context: ...torch_distributed_available and torch.distributed.is_initialized()):         return True     return torch.distribu...

[View in documentation](model_debugging_utils.py_docs.md)

### `is_layer_block`

Occurrences: 2

Context: ...hould be generic enough, ends with a number   def is_layer_block(node):     """     Checks whether a node represen...

[View in documentation](model_debugging_utils.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ls import logging from .utils.import_utils import is_torch_available, requires   if is_torch_available():     import t...

[View in documentation](model_debugging_utils.py_docs.md)

### `json`

Occurrences: 13

Context: ...tions under the License.  import functools import json import os import re from contextlib import contex...

[View in documentation](model_debugging_utils.py_docs.md)

### `layer_blocks`

Occurrences: 3

Context: ...  if not node.get("children"):         return     layer_blocks = [(i, child) for i, child in enumerate(node["chi...

[View in documentation](model_debugging_utils.py_docs.md)

### `log_model_debug_trace`

Occurrences: 2

Context: ...]:         prune_intermediate_layers(child)   def log_model_debug_trace(debug_path: Optional[str], model):     if debug_p...

[View in documentation](model_debugging_utils.py_docs.md)

### `logging`

Occurrences: 2

Context: ...O from typing import Optional  from .utils import logging from .utils.import_utils import is_torch_availabl...

[View in documentation](model_debugging_utils.py_docs.md)

### `manual_seed`

Occurrences: 1

Context: ...model_addition_debugger_context      torch.random.manual_seed(673)      # load pretrained model and processor  ...

[View in documentation](model_debugging_utils.py_docs.md)

### `model_addition_debugger_context`

Occurrences: 3

Context: ...requires(backends=("torch",)) @contextmanager def model_addition_debugger_context(     model,     debug_path: Optional[str] = None,...

[View in documentation](model_debugging_utils.py_docs.md)

### `model_id`

Occurrences: 3

Context: ...3)      # load pretrained model and processor     model_id = "llava-hf/llava-1.5-7b-hf"     processor = Llav...

[View in documentation](model_debugging_utils.py_docs.md)

### `module_instance`

Occurrences: 2

Context: ...try:         yield model     finally:         for module_instance, forward_method in orig_forwards.items():        ...

[View in documentation](model_debugging_utils.py_docs.md)

### `module_path`

Occurrences: 5

Context: ...  """     match = LAYER_SUFFIX_RE.match(node.get("module_path", ""))     if not match or not node.get("children...

[View in documentation](model_debugging_utils.py_docs.md)

### `named_children`

Occurrences: 1

Context: ..._zero():                 if sum(1 for _ in module.named_children()) > 0:                     node["outputs"] = Non...

[View in documentation](model_debugging_utils.py_docs.md)

### `named_modules`

Occurrences: 2

Context: ...p all submodules     for name, submodule in model.named_modules():         if name == "":             continue   ...

[View in documentation](model_debugging_utils.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...el_call_stack.append(node)             with torch.no_grad():                 out = orig_forward(*inps, **kw...

[View in documentation](model_debugging_utils.py_docs.md)

### `orig_forward`

Occurrences: 3

Context: ...     def wrap_forward(module, full_path):         orig_forward = module.forward          @functools.wraps(orig_f...

[View in documentation](model_debugging_utils.py_docs.md)

### `orig_forwards`

Occurrences: 3

Context: ...ut = model.forward(**inputs)     ```      """     orig_forwards = {m: m.forward for _, m in model.named_modules()...

[View in documentation](model_debugging_utils.py_docs.md)

### `path_to_value`

Occurrences: 23

Context: ...ath: Optional[str] = None, use_repr: bool = True, path_to_value: Optional[str] = None ):     """     Converts Ten...

[View in documentation](model_debugging_utils.py_docs.md)

### `prune_intermediate_layers`

Occurrences: 3

Context: ...e_path", "") for child in node["children"])   def prune_intermediate_layers(node):     """     Recursively removes intermedia...

[View in documentation](model_debugging_utils.py_docs.md)

### `prune_outputs_if_children`

Occurrences: 3

Context: ...n _sanitize_repr_for_diff(raw).splitlines()   def prune_outputs_if_children(node):     # if there are children, remove this n...

[View in documentation](model_debugging_utils.py_docs.md)

### `random_image`

Occurrences: 2

Context: ...ed(model_id)      # create random image input     random_image = Image.fromarray(torch.randint(0, 256, (224, 224...

[View in documentation](model_debugging_utils.py_docs.md)

### `real_top_forward`

Occurrences: 3

Context: ..._name}.{name}")      # wrap top-level forward     real_top_forward = model.forward      @functools.wraps(real_top_fo...

[View in documentation](model_debugging_utils.py_docs.md)

### `redirect_stdout`

Occurrences: 2

Context: ... import re from contextlib import contextmanager, redirect_stdout from io import StringIO from typing import Option...

[View in documentation](model_debugging_utils.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...uts = processor(text=prompt, images=random_image, return_tensors="pt")      # call forward method (not .generate!)...

[View in documentation](model_debugging_utils.py_docs.md)

### `safetensors.torch`

Occurrences: 1

Context: ...f is_torch_available():     import torch     from safetensors.torch import save_file      _torch_distributed_availabl...

[View in documentation](model_debugging_utils.py_docs.md)

### `save_file`

Occurrences: 2

Context: ...   import torch     from safetensors.torch import save_file      _torch_distributed_available = False     # N...

[View in documentation](model_debugging_utils.py_docs.md)

### `sci_mode`

Occurrences: 2

Context: ... to json.dump.     """     torch.set_printoptions(sci_mode=True)      if use_repr:         value_out = _repr...

[View in documentation](model_debugging_utils.py_docs.md)

### `set_printoptions`

Occurrences: 2

Context: ...ing) that is safe to json.dump.     """     torch.set_printoptions(sci_mode=True)      if use_repr:         value_ou...

[View in documentation](model_debugging_utils.py_docs.md)

### `strip_values`

Occurrences: 3

Context: ...traversing the tree again #TODO optimize?     def strip_values(node):         def clean(val):             if isi...

[View in documentation](model_debugging_utils.py_docs.md)

### `summary_path`

Occurrences: 2

Context: ...)     full_path = base + "_FULL_TENSORS.json"     summary_path = base + "_SUMMARY.json"      prune_outputs_if_ch...

[View in documentation](model_debugging_utils.py_docs.md)

### `to_remove`

Occurrences: 2

Context: ...ck(child)]      if len(layer_blocks) > 2:         to_remove = [i for i, _ in layer_blocks[1:-1]]         node...

[View in documentation](model_debugging_utils.py_docs.md)

### `top_node`

Occurrences: 3

Context: ..., **kws):         if _is_rank_zero():             top_node = {                 "module_path": f"{class_name}...

[View in documentation](model_debugging_utils.py_docs.md)

### `top_wrapped_forward`

Occurrences: 2

Context: ...d      @functools.wraps(real_top_forward)     def top_wrapped_forward(*inps, **kws):         if _is_rank_zero():       ...

[View in documentation](model_debugging_utils.py_docs.md)

### `torch`

Occurrences: 23

Context: ...e, requires   if is_torch_available():     import torch     from safetensors.torch import save_file      ...

[View in documentation](model_debugging_utils.py_docs.md)

### `torch.distributed.tensor`

Occurrences: 1

Context: ... torch.distributed.is_available():         import torch.distributed.tensor          _torch_distributed_available = True else...

[View in documentation](model_debugging_utils.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...toolbox is intended for people who add models to `transformers`.     if torch.distributed.is_available():       ...

[View in documentation](model_debugging_utils.py_docs.md)

### `tree_copy`

Occurrences: 3

Context: ...ldren", []):             strip_values(child)      tree_copy = json.loads(json.dumps(model._call_tree))  # dee...

[View in documentation](model_debugging_utils.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ger, redirect_stdout from io import StringIO from typing import Optional  from .utils import logging from ...

[View in documentation](model_debugging_utils.py_docs.md)

### `use_repr`

Occurrences: 30

Context: ..._io(     value, debug_path: Optional[str] = None, use_repr: bool = True, path_to_value: Optional[str] = None...

[View in documentation](model_debugging_utils.py_docs.md)

### `value_out`

Occurrences: 3

Context: ...toptions(sci_mode=True)      if use_repr:         value_out = _repr_to_list(value)     elif path_to_value:   ...

[View in documentation](model_debugging_utils.py_docs.md)

### `wrap_forward`

Occurrences: 2

Context: ...isting debug_path={debug_path}.") from e      def wrap_forward(module, full_path):         orig_forward = module...

[View in documentation](model_debugging_utils.py_docs.md)

### `wrapped_forward`

Occurrences: 2

Context: ...       @functools.wraps(orig_forward)         def wrapped_forward(*inps, **kws):             if _is_rank_zero():   ...

[View in documentation](model_debugging_utils.py_docs.md)

### `x_str`

Occurrences: 2

Context: ...at 0x[0-9A-Fa-f]+")   def _sanitize_repr_for_diff(x_str: str) -> str:     """     Replace memory addresse...

[View in documentation](model_debugging_utils.py_docs.md)

