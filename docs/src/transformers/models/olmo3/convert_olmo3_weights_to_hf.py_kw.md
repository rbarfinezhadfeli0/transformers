# Keywords: convert_olmo3_weights_to_hf.py

**File**: `src/transformers/models/olmo3/convert_olmo3_weights_to_hf.py`
**Keywords extracted**: 189

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...(output_path)   def main():     parser = argparse.ArgumentParser()     parser.add_argument(         "--input_dir",...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `AutoTokenizer`

Occurrences: 4

Context: ...h.futures import Future  from transformers import AutoTokenizer, Olmo3Config, Olmo3ForCausalLM  from ...utils imp...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `BaseException`

Occurrences: 1

Context: ...results.append(f.result())                 except BaseException:                     # NOTE: we might get an erro...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `FileNotFoundError`

Occurrences: 2

Context: ...a = pickle.load(metadata_file)             except FileNotFoundError as exc:                 msg = f"'{self.path}' is ...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `FileSystemReader`

Occurrences: 2

Context: ...r` based on :class:`~torch.distributed.checkpoint.FileSystemReader`     that can read data directly from cloud stora...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `Future`

Occurrences: 4

Context: ...emType,     ReadItem, ) from torch.futures import Future  from transformers import AutoTokenizer, Olmo3Con...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 EleutherAI and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `LoadItemType`

Occurrences: 2

Context: ...torch.distributed.checkpoint.planner import (     LoadItemType,     ReadItem, ) from torch.futures import Future...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `LoadPlan`

Occurrences: 5

Context: ...ate_uuid()      def read_data(self, plan: dist_cp.LoadPlan, planner: dist_cp.LoadPlanner) -> Future[None]:  ...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `LoadPlanner`

Occurrences: 1

Context: ...ta(self, plan: dist_cp.LoadPlan, planner: dist_cp.LoadPlanner) -> Future[None]:         with ThreadPoolExecutor...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `Metadata`

Occurrences: 4

Context: ...from torch.distributed.checkpoint.metadata import Metadata, MetadataIndex, StorageMeta from torch.distribute...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `MetadataIndex`

Occurrences: 2

Context: ....distributed.checkpoint.metadata import Metadata, MetadataIndex, StorageMeta from torch.distributed.checkpoint.pl...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `Olmo3ForCausalLM`

Occurrences: 4

Context: ...m transformers import AutoTokenizer, Olmo3Config, Olmo3ForCausalLM  from ...utils import strtobool   """ Sample usag...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `Path`

Occurrences: 15

Context: ... dataclasses import dataclass from pathlib import Path from typing import Any, cast  import torch import...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ifferent failure                     # later when PyTorch tries to reduce that error across ranks. So here ...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `ReadItem`

Occurrences: 3

Context: ...checkpoint.planner import (     LoadItemType,     ReadItem, ) from torch.futures import Future  from transfo...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `RemoteFileSystemReader`

Occurrences: 2

Context: ...ass class _StoragePrefix:     prefix: str   class RemoteFileSystemReader(dist_cp.StorageReader):     """     A :class:`~to...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ...pe that can be pickled.                     raise RuntimeError(f"Original error:\n{traceback.format_exc()}")    ...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `Sequence`

Occurrences: 3

Context: ...traceback import uuid from collections.abc import Sequence from concurrent.futures import ThreadPoolExecutor...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `StorageMeta`

Occurrences: 2

Context: ...eckpoint.metadata import Metadata, MetadataIndex, StorageMeta from torch.distributed.checkpoint.planner import ...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `StorageReader`

Occurrences: 2

Context: ...refix: str   class RemoteFileSystemReader(dist_cp.StorageReader):     """     A :class:`~torch.distributed.checkp...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `ThreadPoolExecutor`

Occurrences: 2

Context: ...bc import Sequence from concurrent.futures import ThreadPoolExecutor, as_completed from dataclasses import dataclass f...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...not None and thread_count <= 0:             raise ValueError("thread count must be at least 1")         self.p...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `_EmptyStateDictLoadPlanner`

Occurrences: 2

Context: ...rch.distributed.checkpoint.default_planner import _EmptyStateDictLoadPlanner         from torch.distributed.checkpoint.state_d...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `__future__`

Occurrences: 1

Context: ...issions and # limitations under the License. from __future__ import annotations  import argparse import gc imp...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ge as well as a local directory.     """      def __init__(         self,         path: Path | str,         ...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `_get_bytes`

Occurrences: 2

Context: ...  self._metadata: Metadata | None = None      def _get_bytes(self, relative_path: str, offset: int, length: in...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `_get_content_for_read`

Occurrences: 2

Context: ...t_bytes_range(full_path, offset, length)      def _get_content_for_read(self, read_item: ReadItem) -> tuple[ReadItem, byt...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `_load_state_dict`

Occurrences: 2

Context: ...h.distributed.checkpoint.state_dict_loader import _load_state_dict          state_dict: dict[str, Any] = {}         ...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `_load_unsharded_keys`

Occurrences: 2

Context: ...n True   def load_model(model_path: str):     def _load_unsharded_keys(         dir: Path | str,         keys: list[str]...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `_narrow_tensor_by_index`

Occurrences: 2

Context: ...tes_start)         return f.read(num_bytes)   def _narrow_tensor_by_index(tensor: torch.Tensor, offsets: Sequence[int], siz...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `_write_tokenizer`

Occurrences: 2

Context: ...izer_id or tokenizer_config["identifier"]         _write_tokenizer(model_path, tokenizer_id)      print("Loading the...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `add_argument`

Occurrences: 6

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--input_dir",         required=True,   ...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `annotations`

Occurrences: 1

Context: ...tations under the License. from __future__ import annotations  import argparse import gc import io import json ...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...cense. from __future__ import annotations  import argparse import gc import io import json import os import ...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `as_completed`

Occurrences: 2

Context: ...rom concurrent.futures import ThreadPoolExecutor, as_completed from dataclasses import dataclass from pathlib im...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `attention_config`

Occurrences: 4

Context: ...el"]     block_config = model_config["block"]     attention_config = block_config["attention"]     tokenizer_config ...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `attention_norm`

Occurrences: 1

Context: ...ight": loaded[                 f"blocks.{layer_i}.attention_norm.weight"             ],             f"model.layers...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `block_config`

Occurrences: 4

Context: ...t())     model_config = olmo3_config["model"]     block_config = model_config["block"]     attention_config = bl...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ...oken_id=tokenizer_config["pad_token_id"],         bos_token_id=None,         eos_token_id=tokenizer_config["eos_...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `bytes_start`

Occurrences: 2

Context: ....uuid4())   def get_bytes_range(path: Path | str, bytes_start: int, num_bytes: int) -> bytes:     with open(pat...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `checkpoint_id`

Occurrences: 6

Context: ... return (read_item, content)      def reset(self, checkpoint_id: Path | str | None = None) -> None:         self....

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `class`

Occurrences: 5

Context: ...et, size)     return narrowed_tensor   @dataclass class _StorageInfo:     """This is the per entry storag...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `cloud`

Occurrences: 1

Context: ...ystemReader`     that can read data directly from cloud storage as well as a local directory.     """    ...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...e import shutil import traceback import uuid from collections.abc import Sequence from concurrent.futures import Th...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `commit_tensor`

Occurrences: 1

Context: ...rget_tensor.copy_(tensor)                 planner.commit_tensor(read_item, target_tensor)          fut: Future = ...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `compute_intermediate_size`

Occurrences: 1

Context: ...l, so we need to load them all in RAM). """   def compute_intermediate_size(n, ffn_dim_multiplier=1, multiple_of=256):     re...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `concurrent.futures`

Occurrences: 1

Context: ...rt uuid from collections.abc import Sequence from concurrent.futures import ThreadPoolExecutor, as_completed from data...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `config_path`

Occurrences: 2

Context: ...  os.makedirs(tmp_model_path, exist_ok=True)      config_path = Path(input_base_path) / "config.json"     olmo3...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `d_model`

Occurrences: 1

Context: ...tention_config["n_heads"]     dim = model_config["d_model"]     dims_per_head = dim // n_heads     base = a...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...oolExecutor, as_completed from dataclasses import dataclass from pathlib import Path from typing import Any, ...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...ures import ThreadPoolExecutor, as_completed from dataclasses import dataclass from pathlib import Path from ty...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `default_planner`

Occurrences: 1

Context: ..., Any]:         from torch.distributed.checkpoint.default_planner import _EmptyStateDictLoadPlanner         from to...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `dims_per_head`

Occurrences: 3

Context: ...["n_heads"]     dim = model_config["d_model"]     dims_per_head = dim // n_heads     base = attention_config["rop...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `dist_cp`

Occurrences: 8

Context: ...port torch import torch.distributed.checkpoint as dist_cp from torch.distributed.checkpoint.metadata import...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ...eight"],             f"model.layers.{layer_i}.mlp.down_proj.weight": loaded[f"blocks.{layer_i}.feed_forward.w...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...th weight-tying     state_dict = {         "model.embed_tokens.weight": loaded["embeddings.weight"],         "mo...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `eos_token_id`

Occurrences: 2

Context: ...ad_token_id"],         bos_token_id=None,         eos_token_id=tokenizer_config["eos_token_id"],         tie_wor...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 2

Context: ... tmp_cleanup=True, ):     os.makedirs(model_path, exist_ok=True)     tmp_model_path = os.path.join(model_pat...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `feed_forward`

Occurrences: 4

Context: ....mlp.gate_proj.weight": loaded[f"blocks.{layer_i}.feed_forward.w1.weight"],             f"model.layers.{layer_i}...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `feed_forward_norm`

Occurrences: 1

Context: ...ight": loaded[                 f"blocks.{layer_i}.feed_forward_norm.weight"             ],         }          state_d...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `ffn_dim_multiplier`

Occurrences: 2

Context: ...l in RAM). """   def compute_intermediate_size(n, ffn_dim_multiplier=1, multiple_of=256):     return multiple_of * ((i...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `format_exc`

Occurrences: 1

Context: ... raise RuntimeError(f"Original error:\n{traceback.format_exc()}")          # Modified from `FileSystemReader.r...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `from`

Occurrences: 20

Context: ... permissions and # limitations under the License. from __future__ import annotations  import argparse im...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...CausalLM, AutoTokenizer  model = Olmo3ForCausalLM.from_pretrained("/output/path") tokenizer = AutoTokenizer.from_pr...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `full_path`

Occurrences: 2

Context: ... str, offset: int, length: int) -> bytes:         full_path = f"{self.path}/{relative_path}"         return g...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...eight"],             f"model.layers.{layer_i}.mlp.gate_proj.weight": loaded[f"blocks.{layer_i}.feed_forward.w...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `generate_uuid`

Occurrences: 3

Context: ...tr(path).rstrip("/").replace("file://", "")   def generate_uuid() -> str:     return str(uuid.uuid4())   def get_...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `get_bytes_range`

Occurrences: 2

Context: ...uuid() -> str:     return str(uuid.uuid4())   def get_bytes_range(path: Path | str, bytes_start: int, num_bytes: in...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `global_plan`

Occurrences: 2

Context: ...   return plan      def prepare_global_plan(self, global_plan: list[dist_cp.LoadPlan]) -> list[dist_cp.LoadPlan...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...   vocab_size=model_config["vocab_size"],         hidden_size=dim,         intermediate_size=block_config["feed...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `include_tokenizer`

Occurrences: 5

Context: ...e_model(     model_path,     input_base_path,     include_tokenizer=True,     tokenizer_id=None,     safe_serializati...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `index_dict`

Occurrences: 5

Context: ...cpu", weights_only=True)      param_count = 0     index_dict: dict[str, Any] = {"weight_map": {}}     for laye...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `input_base_path`

Occurrences: 6

Context: ...ht"]     )   def write_model(     model_path,     input_base_path,     include_tokenizer=True,     tokenizer_id=Non...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `input_dir`

Occurrences: 3

Context: ...dels/olmo3/convert_olmo3_weights_to_hf.py \     --input_dir /path/to/downloaded/olmo3/weights --model_size 7B...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...g["vocab_size"],         hidden_size=dim,         intermediate_size=block_config["feed_forward"]["hidden_size"],     ...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `inv_freq`

Occurrences: 3

Context: ...     base = attention_config["rope"]["theta"]     inv_freq = 1.0 / (base ** (torch.arange(0, dims_per_head, ...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `is_coordinator`

Occurrences: 2

Context: ...f set_up_storage_reader(self, metadata: Metadata, is_coordinator: bool) -> None:         del is_coordinator       ...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `json`

Occurrences: 7

Context: ...tions  import argparse import gc import io import json import os import pickle import shutil import trac...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `k_norm`

Occurrences: 2

Context: ...],             f"model.layers.{layer_i}.self_attn.k_norm.weight": loaded[f"blocks.{layer_i}.attention.k_no...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...],             f"model.layers.{layer_i}.self_attn.k_proj.weight": loaded[f"blocks.{layer_i}.attention.w_k....

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `layer_i`

Occurrences: 25

Context: ...dict: dict[str, Any] = {"weight_map": {}}     for layer_i in range(n_layers):         filename = f"pytorch_...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `layer_norm`

Occurrences: 1

Context: ...eddings=False,         rms_norm_eps=block_config["layer_norm"]["eps"],         rope_theta=base,     )     conf...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...gs.weight"],         "model.norm.weight": loaded["lm_head.norm.weight"],         "lm_head.weight": loaded["...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `load_bytes`

Occurrences: 1

Context: ... == LoadItemType.BYTE_IO:                 planner.load_bytes(read_item, bytes)             else:              ...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `load_id`

Occurrences: 4

Context: ...ct[MetadataIndex, _StorageInfo] = {}         self.load_id = generate_uuid()         self._metadata: Metadat...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `load_model`

Occurrences: 2

Context: ...      del checkpoint_id         return True   def load_model(model_path: str):     def _load_unsharded_keys(  ...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `local_shard`

Occurrences: 1

Context: ...          # recording here for the narrow op and 'local_shard' should be a             # leaf variable in the a...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `map_location`

Occurrences: 2

Context: ...    tensor = cast(torch.Tensor, torch.load(bytes, map_location="cpu", weights_only=False))                 tenso...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `max_position_embeddings`

Occurrences: 3

Context: ..., dims_per_head, 2).float() / dims_per_head))     max_position_embeddings = olmo3_config["train_module"]["max_sequence_leng...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `max_sequence_length`

Occurrences: 1

Context: ...sition_embeddings = olmo3_config["train_module"]["max_sequence_length"]      if attention_config.get("n_kv_heads", None...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `max_workers`

Occurrences: 1

Context: ... -> Future[None]:         with ThreadPoolExecutor(max_workers=self.thread_count) as executor:             read_...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `metadata_file`

Occurrences: 4

Context: ...ith (Path(self.path) / ".metadata").open("rb") as metadata_file:                     metadata = pickle.load(metad...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `model_and_optim`

Occurrences: 2

Context: ...         suggested_dir = os.path.join(self.path, "model_and_optim")                 if Path(os.path.join(suggested_...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `model_config`

Occurrences: 6

Context: ..._config = json.loads(config_path.read_text())     model_config = olmo3_config["model"]     block_config = model_...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `model_path`

Occurrences: 10

Context: ...heckpoint_id         return True   def load_model(model_path: str):     def _load_unsharded_keys(         dir:...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `model_size`

Occurrences: 1

Context: ...  --input_dir /path/to/downloaded/olmo3/weights --model_size 7B --output_dir /output/path ```  Thereafter, mod...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `multiple_of`

Occurrences: 4

Context: ...ompute_intermediate_size(n, ffn_dim_multiplier=1, multiple_of=256):     return multiple_of * ((int(ffn_dim_mult...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `n_heads`

Occurrences: 5

Context: ...er"]      n_layers = model_config["n_layers"]     n_heads = attention_config["n_heads"]     dim = model_con...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `n_kv_heads`

Occurrences: 2

Context: ...x_sequence_length"]      if attention_config.get("n_kv_heads", None) is not None:         num_key_value_heads ...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `n_layers`

Occurrences: 7

Context: ...onfig = olmo3_config["dataset"]["tokenizer"]      n_layers = model_config["n_layers"]     n_heads = attentio...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `narrowed_tensor`

Occurrences: 4

Context: ...cording to ``offsets`` and ``sizes``.     """     narrowed_tensor = tensor     for idx, (offset, size) in enumerate...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `no_dist`

Occurrences: 1

Context: ...EmptyStateDictLoadPlanner(keys=keys),             no_dist=True,         )         return state_dict      if...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `no_safe_serialization`

Occurrences: 1

Context: ...sion.",     )     parser.add_argument(         "--no_safe_serialization",         action="store_false",         dest="saf...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `no_tmp_cleanup`

Occurrences: 1

Context: ...nizer",     )     parser.add_argument(         "--no_tmp_cleanup",         action="store_false",         dest="tmp...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `no_tokenizer`

Occurrences: 1

Context: ...l.pt.",     )     parser.add_argument(         "--no_tokenizer",         action="store_false",         dest="inc...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `normalize_path`

Occurrences: 4

Context: ...path, "w") as f:         json.dump(text, f)   def normalize_path(path: Path | str) -> str:     return str(path).rs...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...ze"],         num_hidden_layers=n_layers,         num_attention_heads=n_heads,         num_key_value_heads=num_key_valu...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `num_bytes`

Occurrences: 2

Context: ...t_bytes_range(path: Path | str, bytes_start: int, num_bytes: int) -> bytes:     with open(path, "rb") as f:  ...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...ck_config["feed_forward"]["hidden_size"],         num_hidden_layers=n_layers,         num_attention_heads=n_heads,   ...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `num_key_value_heads`

Occurrences: 4

Context: ...nfig.get("n_kv_heads", None) is not None:         num_key_value_heads = model_config["n_kv_heads"]  # for GQA / MQA    ...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...],             f"model.layers.{layer_i}.self_attn.o_proj.weight": loaded[f"blocks.{layer_i}.attention.w_ou...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `output_dir`

Occurrences: 3

Context: ...ath/to/downloaded/olmo3/weights --model_size 7B --output_dir /output/path ```  Thereafter, models can be loade...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `output_path`

Occurrences: 3

Context: ...mtree(tmp_model_path)   def _write_tokenizer(     output_path: Path,     tokenizer_id: str, ) -> None:     prin...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ...ition_embeddings=max_position_embeddings,         pad_token_id=tokenizer_config["pad_token_id"],         bos_tok...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `param_count`

Occurrences: 4

Context: ...pt"), map_location="cpu", weights_only=True)      param_count = 0     index_dict: dict[str, Any] = {"weight_map...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...ve using `safetensors`.",     )     args = parser.parse_args()     write_model(         model_path=args.output...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ..._completed from dataclasses import dataclass from pathlib import Path from typing import Any, cast  import ...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `pickle`

Occurrences: 7

Context: ... import gc import io import json import os import pickle import shutil import traceback import uuid from c...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `post_attention_layernorm`

Occurrences: 1

Context: ...w3.weight"],             f"model.layers.{layer_i}.post_attention_layernorm.weight": loaded[                 f"blocks.{layer_...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `post_feedforward_layernorm`

Occurrences: 1

Context: ...          ],             f"model.layers.{layer_i}.post_feedforward_layernorm.weight": loaded[                 f"blocks.{layer_...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `pre_download`

Occurrences: 6

Context: ...         thread_count: int | None = None,         pre_download: bool = False,         work_dir: Path | str | Non...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `prepare_global_plan`

Occurrences: 1

Context: ...-> dist_cp.LoadPlan:         return plan      def prepare_global_plan(self, global_plan: list[dist_cp.LoadPlan]) -> lis...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `prepare_local_plan`

Occurrences: 1

Context: ...    assert self.storage_data is not None      def prepare_local_plan(self, plan: dist_cp.LoadPlan) -> dist_cp.LoadPlan...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `pytorch_model`

Occurrences: 3

Context: ... layer_i in range(n_layers):         filename = f"pytorch_model-{layer_i + 1}-of-{n_layers + 1}.bin"         # Un...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `q_norm`

Occurrences: 2

Context: ...],             f"model.layers.{layer_i}.self_attn.q_norm.weight": loaded[f"blocks.{layer_i}.attention.q_no...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ... {             f"model.layers.{layer_i}.self_attn.q_proj.weight": loaded[f"blocks.{layer_i}.attention.w_q....

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `read_data`

Occurrences: 2

Context: ...)         self.load_id = generate_uuid()      def read_data(self, plan: dist_cp.LoadPlan, planner: dist_cp.Lo...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `read_item`

Occurrences: 13

Context: ...set, length)      def _get_content_for_read(self, read_item: ReadItem) -> tuple[ReadItem, bytes]:         sin...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `read_item_content_futures`

Occurrences: 3

Context: ...rkers=self.thread_count) as executor:             read_item_content_futures = []             for read_item in plan.items:    ...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `read_item_content_results`

Occurrences: 3

Context: ...lf._get_content_for_read, read_item))             read_item_content_results = []             for f in as_completed(read_item_...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `read_json`

Occurrences: 1

Context: ... n / 3)) + multiple_of - 1) // multiple_of)   def read_json(path):     with open(path, "r") as f:         ret...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `read_metadata`

Occurrences: 1

Context: ... fut.set_result(None)         return fut      def read_metadata(self) -> Metadata:         if self._metadata is N...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `read_text`

Occurrences: 1

Context: ...g.json"     olmo3_config = json.loads(config_path.read_text())     model_config = olmo3_config["model"]     b...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `relative_path`

Occurrences: 4

Context: ...   """This is the per entry storage info."""      relative_path: str     offset: int     length: int   @dataclass...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `reset`

Occurrences: 1

Context: ...gth)         return (read_item, content)      def reset(self, checkpoint_id: Path | str | None = None) ->...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `resize_token_embeddings`

Occurrences: 1

Context: ...embeddings to match tokenizer config.")     model.resize_token_embeddings(tokenizer_config["vocab_size"])     # Avoid savin...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `resolve_tensor`

Occurrences: 1

Context: ....lengths)                 target_tensor = planner.resolve_tensor(read_item).detach()                  assert targe...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `rms_norm_eps`

Occurrences: 1

Context: ..._id"],         tie_word_embeddings=False,         rms_norm_eps=block_config["layer_norm"]["eps"],         rope_t...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...rm_eps=block_config["layer_norm"]["eps"],         rope_theta=base,     )     config.save_pretrained(tmp_model_...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `rotary_emb`

Occurrences: 1

Context: ...    state_dict[f"model.layers.{layer_i}.self_attn.rotary_emb.inv_freq"] = inv_freq          for k, v in state_...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `safe_serialization`

Occurrences: 6

Context: ...nclude_tokenizer=True,     tokenizer_id=None,     safe_serialization=True,     tmp_cleanup=True, ):     os.makedirs(mo...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ..."eps"],         rope_theta=base,     )     config.save_pretrained(tmp_model_path)      # Make space so we can load ...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `self_attn`

Occurrences: 7

Context: ...ate_dict = {             f"model.layers.{layer_i}.self_attn.q_proj.weight": loaded[f"blocks.{layer_i}.attenti...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `set_result`

Occurrences: 1

Context: ...nsor)          fut: Future = Future()         fut.set_result(None)         return fut      def read_metadata(s...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `set_up_storage_reader`

Occurrences: 1

Context: ... metadata          return self._metadata      def set_up_storage_reader(self, metadata: Metadata, is_coordinator: bool) -...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...ort io import json import os import pickle import shutil import traceback import uuid from collections.abc...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `state_dict`

Occurrences: 11

Context: ...tate_dict_loader import _load_state_dict          state_dict: dict[str, Any] = {}         _load_state_dict(   ...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `state_dict_loader`

Occurrences: 1

Context: ...Planner         from torch.distributed.checkpoint.state_dict_loader import _load_state_dict          state_dict: dict...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `state_dict_metadata`

Occurrences: 1

Context: ...ata_file)         keys = [key for key in metadata.state_dict_metadata.keys() if key.startswith("model.")]      # keys =...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `storage_data`

Occurrences: 6

Context: ...r) if work_dir is not None else None         self.storage_data: dict[MetadataIndex, _StorageInfo] = {}         s...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `storage_index`

Occurrences: 2

Context: ...tes]:         sinfo = self.storage_data[read_item.storage_index]         content = self._get_bytes(sinfo.relative...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `storage_meta`

Occurrences: 3

Context: ...(msg) from exc              if getattr(metadata, "storage_meta", None) is None:                 metadata.storage...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `storage_offsets`

Occurrences: 1

Context: ...ensor = _narrow_tensor_by_index(tensor, read_item.storage_offsets, read_item.lengths)                 target_tensor...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `storage_reader`

Occurrences: 1

Context: ...d_state_dict(             state_dict,             storage_reader=RemoteFileSystemReader(dir, pre_download=pre_down...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `store_false`

Occurrences: 3

Context: ...gument(         "--no_tokenizer",         action="store_false",         dest="include_tokenizer",         help=...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `strtobool`

Occurrences: 3

Context: ...mo3Config, Olmo3ForCausalLM  from ...utils import strtobool   """ Sample usage:  ``` python src/transformers/...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `suggested_dir`

Occurrences: 3

Context: ...a distributed checkpoint folder."                 suggested_dir = os.path.join(self.path, "model_and_optim")     ...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `target_tensor`

Occurrences: 5

Context: ...orage_offsets, read_item.lengths)                 target_tensor = planner.resolve_tensor(read_item).detach()     ...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `thread_count`

Occurrences: 6

Context: ...elf,         path: Path | str,         *,         thread_count: int | None = None,         pre_download: bool = ...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...oken_id=tokenizer_config["eos_token_id"],         tie_word_embeddings=False,         rms_norm_eps=block_config["layer_n...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `tmp_cleanup`

Occurrences: 5

Context: ...kenizer_id=None,     safe_serialization=True,     tmp_cleanup=True, ):     os.makedirs(model_path, exist_ok=Tru...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `tmp_model_path`

Occurrences: 9

Context: ...):     os.makedirs(model_path, exist_ok=True)     tmp_model_path = os.path.join(model_path, "tmp")     os.makedirs...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `tokenizer_config`

Occurrences: 5

Context: ... attention_config = block_config["attention"]     tokenizer_config = olmo3_config["dataset"]["tokenizer"]      n_lay...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `tokenizer_id`

Occurrences: 7

Context: ... input_base_path,     include_tokenizer=True,     tokenizer_id=None,     safe_serialization=True,     tmp_cleanu...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `torch`

Occurrences: 18

Context: ... import Path from typing import Any, cast  import torch import torch.distributed.checkpoint as dist_cp fr...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `torch.distributed.checkpoint`

Occurrences: 7

Context: ...from typing import Any, cast  import torch import torch.distributed.checkpoint as dist_cp from torch.distributed.checkpoint.meta...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `torch.distributed.checkpoint.default_planner`

Occurrences: 1

Context: ...one = None,     ) -> dict[str, Any]:         from torch.distributed.checkpoint.default_planner import _EmptyStateDictLoadPlanner         from to...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `torch.distributed.checkpoint.metadata`

Occurrences: 1

Context: ...port torch.distributed.checkpoint as dist_cp from torch.distributed.checkpoint.metadata import Metadata, MetadataIndex, StorageMeta from ...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `torch.distributed.checkpoint.planner`

Occurrences: 1

Context: ... import Metadata, MetadataIndex, StorageMeta from torch.distributed.checkpoint.planner import (     LoadItemType,     ReadItem, ) from t...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `torch.distributed.checkpoint.state_dict_loader`

Occurrences: 1

Context: ...er import _EmptyStateDictLoadPlanner         from torch.distributed.checkpoint.state_dict_loader import _load_state_dict          state_dict: dict...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `torch.futures`

Occurrences: 1

Context: ...r import (     LoadItemType,     ReadItem, ) from torch.futures import Future  from transformers import AutoToken...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `total_size`

Occurrences: 1

Context: ...   # Write configs     index_dict["metadata"] = {"total_size": param_count * 2}     write_json(index_dict, os....

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `traceback`

Occurrences: 2

Context: ...json import os import pickle import shutil import traceback import uuid from collections.abc import Sequence ...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `train_module`

Occurrences: 1

Context: ...ead))     max_position_embeddings = olmo3_config["train_module"]["max_sequence_length"]      if attention_config...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...eadItem, ) from torch.futures import Future  from transformers import AutoTokenizer, Olmo3Config, Olmo3ForCausal...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `typing`

Occurrences: 1

Context: ...es import dataclass from pathlib import Path from typing import Any, cast  import torch import torch.distr...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ...eight"],             f"model.layers.{layer_i}.mlp.up_proj.weight": loaded[f"blocks.{layer_i}.feed_forward.w...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `uuid`

Occurrences: 2

Context: ...port pickle import shutil import traceback import uuid from collections.abc import Sequence from concurr...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...],             f"model.layers.{layer_i}.self_attn.v_proj.weight": loaded[f"blocks.{layer_i}.attention.w_v....

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `validate_checkpoint_id`

Occurrences: 1

Context: ...       return self.path      @classmethod     def validate_checkpoint_id(cls, checkpoint_id: Path | str) -> bool:         ...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `vocab_size`

Occurrences: 3

Context: ....index.json"))      config = Olmo3Config(         vocab_size=model_config["vocab_size"],         hidden_size=d...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `w_out`

Occurrences: 2

Context: ...proj.weight": loaded[f"blocks.{layer_i}.attention.w_out.weight"],             f"model.layers.{layer_i}.se...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `weight_map`

Occurrences: 3

Context: ...aram_count = 0     index_dict: dict[str, Any] = {"weight_map": {}}     for layer_i in range(n_layers):        ...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `weights_only`

Occurrences: 3

Context: ...bytes)             else:                 # NOTE: 'weights_only=False' needed to load torchao's float8 linear lay...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `work_dir`

Occurrences: 7

Context: ...None,         pre_download: bool = False,         work_dir: Path | str | None = None,     ):         super()...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `write_json`

Occurrences: 2

Context: ...ath, "r") as f:         return json.load(f)   def write_json(text, path):     with open(path, "w") as f:      ...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

### `write_model`

Occurrences: 2

Context: ...model.blocks.0.attention.w_k.weight"]     )   def write_model(     model_path,     input_base_path,     include...

[View in documentation](convert_olmo3_weights_to_hf.py_docs.md)

