# Keywords: collating_graphormer.py

**File**: `src/transformers/models/deprecated/graphormer/collating_graphormer.py`
**Keywords extracted**: 48

---

## Keyword Index

### `GraphormerDataCollator`

Occurrences: 1

Context: ...em["labels"] = item["y"]      return item   class GraphormerDataCollator:     def __init__(self, spatial_pos_max=20, on_th...

[View in documentation](collating_graphormer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright (c) Microsoft Corporation and HuggingFace # Licensed under the MIT License.  from collectio...

[View in documentation](collating_graphormer.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...  if not is_cython_available():             raise ImportError("Graphormer preprocessing needs Cython (pyximport...

[View in documentation](collating_graphormer.py_docs.md)

### `Mapping`

Occurrences: 2

Context: ...der the MIT License.  from collections.abc import Mapping from typing import Any  import numpy as np import...

[View in documentation](collating_graphormer.py_docs.md)

### `NaNs`

Occurrences: 1

Context: ...ti task classification, left to float to keep the NaNs             batch["labels"] = torch.from_numpy(np...

[View in documentation](collating_graphormer.py_docs.md)

### `__call__`

Occurrences: 1

Context: ...e_fly_processing = on_the_fly_processing      def __call__(self, features: list[dict]) -> dict[str, Any]:   ...

[View in documentation](collating_graphormer.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...turn item   class GraphormerDataCollator:     def __init__(self, spatial_pos_max=20, on_the_fly_processing=F...

[View in documentation](collating_graphormer.py_docs.md)

### `algos_graphormer`

Occurrences: 3

Context: ...clude_dirs": np.get_include()})     from . import algos_graphormer   def convert_to_single_emb(x, offset: int = 512)...

[View in documentation](collating_graphormer.py_docs.md)

### `attn_bias`

Occurrences: 11

Context: ...en_edge_input(max_dist, path, attn_edge_type)     attn_bias = np.zeros([num_nodes + 1, num_nodes + 1], dtype=...

[View in documentation](collating_graphormer.py_docs.md)

### `attn_edge_type`

Occurrences: 12

Context: ... == 1:         edge_attr = edge_attr[:, None]     attn_edge_type = np.zeros([num_nodes, num_nodes, edge_attr.shape...

[View in documentation](collating_graphormer.py_docs.md)

### `batch_size`

Occurrences: 7

Context: ... len(features[0]["input_edges"][0][0][0])         batch_size = len(features)          batch["attn_bias"] = tor...

[View in documentation](collating_graphormer.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ggingFace # Licensed under the MIT License.  from collections.abc import Mapping from typing import Any  import num...

[View in documentation](collating_graphormer.py_docs.md)

### `convert_to_single_emb`

Occurrences: 3

Context: ...lude()})     from . import algos_graphormer   def convert_to_single_emb(x, offset: int = 512):     feature_num = x.shape[...

[View in documentation](collating_graphormer.py_docs.md)

### `edge_attr`

Occurrences: 10

Context: ...cess_item, ["cython"])      if keep_features and "edge_attr" in item:  # edge_attr         edge_attr = np.asa...

[View in documentation](collating_graphormer.py_docs.md)

### `edge_feat_size`

Occurrences: 2

Context: ...size = len(features[0]["input_nodes"][0])         edge_feat_size = len(features[0]["attn_edge_type"][0][0])       ...

[View in documentation](collating_graphormer.py_docs.md)

### `edge_index`

Occurrences: 7

Context: ...     else:         edge_attr = np.ones((len(item["edge_index"][0]), 1), dtype=np.int64)  # same embedding for ...

[View in documentation](collating_graphormer.py_docs.md)

### `edge_input_size`

Occurrences: 2

Context: ...["input_edges"][0][0]) for i in features)         edge_input_size = len(features[0]["input_edges"][0][0][0])       ...

[View in documentation](collating_graphormer.py_docs.md)

### `feature_num`

Occurrences: 2

Context: ... convert_to_single_emb(x, offset: int = 512):     feature_num = x.shape[1] if len(x.shape) > 1 else 1     featu...

[View in documentation](collating_graphormer.py_docs.md)

### `feature_offset`

Occurrences: 2

Context: ...e_num = x.shape[1] if len(x.shape) > 1 else 1     feature_offset = 1 + np.arange(0, feature_num * offset, offset, ...

[View in documentation](collating_graphormer.py_docs.md)

### `floyd_warshall`

Occurrences: 1

Context: ...    shortest_path_result, path = algos_graphormer.floyd_warshall(adj)     max_dist = np.amax(shortest_path_result)...

[View in documentation](collating_graphormer.py_docs.md)

### `from_numpy`

Occurrences: 3

Context: ...egression                 batch["labels"] = torch.from_numpy(np.concatenate([i["labels"] for i in features])) ...

[View in documentation](collating_graphormer.py_docs.md)

### `gen_edge_input`

Occurrences: 1

Context: ..._path_result)      input_edges = algos_graphormer.gen_edge_input(max_dist, path, attn_edge_type)     attn_bias = n...

[View in documentation](collating_graphormer.py_docs.md)

### `get_include`

Occurrences: 1

Context: ... pyximport.install(setup_args={"include_dirs": np.get_include()})     from . import algos_graphormer   def conv...

[View in documentation](collating_graphormer.py_docs.md)

### `in_degree`

Occurrences: 8

Context: ...we shift all indices by one for padding     item["in_degree"] = np.sum(adj, axis=1).reshape(-1) + 1  # we shi...

[View in documentation](collating_graphormer.py_docs.md)

### `include_dirs`

Occurrences: 1

Context: ...ort pyximport      pyximport.install(setup_args={"include_dirs": np.get_include()})     from . import algos_grap...

[View in documentation](collating_graphormer.py_docs.md)

### `input_edges`

Occurrences: 12

Context: ...    max_dist = np.amax(shortest_path_result)      input_edges = algos_graphormer.gen_edge_input(max_dist, path,...

[View in documentation](collating_graphormer.py_docs.md)

### `input_nodes`

Occurrences: 11

Context: ...     if keep_features and "node_feat" in item:  # input_nodes         node_feature = np.asarray(item["node_feat...

[View in documentation](collating_graphormer.py_docs.md)

### `is_cython_available`

Occurrences: 3

Context: ...t numpy as np import torch  from ....utils import is_cython_available, requires_backends   if is_cython_available():   ...

[View in documentation](collating_graphormer.py_docs.md)

### `keep_features`

Occurrences: 3

Context: ...e_offset     return x   def preprocess_item(item, keep_features=True):     requires_backends(preprocess_item, ["c...

[View in documentation](collating_graphormer.py_docs.md)

### `max_dist`

Occurrences: 4

Context: ..., path = algos_graphormer.floyd_warshall(adj)     max_dist = np.amax(shortest_path_result)      input_edges ...

[View in documentation](collating_graphormer.py_docs.md)

### `max_node_num`

Occurrences: 11

Context: ...f) for f in features]         batch = {}          max_node_num = max(len(i["input_nodes"]) for i in features)   ...

[View in documentation](collating_graphormer.py_docs.md)

### `node_feat`

Occurrences: 2

Context: ...same embedding for all      if keep_features and "node_feat" in item:  # input_nodes         node_feature = n...

[View in documentation](collating_graphormer.py_docs.md)

### `node_feat_size`

Occurrences: 2

Context: ...(len(i["input_nodes"]) for i in features)         node_feat_size = len(features[0]["input_nodes"][0])         edge...

[View in documentation](collating_graphormer.py_docs.md)

### `node_feature`

Occurrences: 3

Context: ...s and "node_feat" in item:  # input_nodes         node_feature = np.asarray(item["node_feat"], dtype=np.int64)  ...

[View in documentation](collating_graphormer.py_docs.md)

### `num_nodes`

Occurrences: 11

Context: ...)     else:         node_feature = np.ones((item["num_nodes"], 1), dtype=np.int64)  # same embedding for all ...

[View in documentation](collating_graphormer.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...abc import Mapping from typing import Any  import numpy as np import torch  from ....utils import is_cyth...

[View in documentation](collating_graphormer.py_docs.md)

### `on_the_fly_processing`

Occurrences: 4

Context: ...lator:     def __init__(self, spatial_pos_max=20, on_the_fly_processing=False):         if not is_cython_available():    ...

[View in documentation](collating_graphormer.py_docs.md)

### `out_degree`

Occurrences: 2

Context: ...we shift all indices by one for padding     item["out_degree"] = item["in_degree"]  # for undirected graph    ...

[View in documentation](collating_graphormer.py_docs.md)

### `preprocess_item`

Occurrences: 3

Context: ...64)     x = x + feature_offset     return x   def preprocess_item(item, keep_features=True):     requires_backends(...

[View in documentation](collating_graphormer.py_docs.md)

### `pyximport`

Occurrences: 3

Context: ...s_backends   if is_cython_available():     import pyximport      pyximport.install(setup_args={"include_dirs"...

[View in documentation](collating_graphormer.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...torch  from ....utils import is_cython_available, requires_backends   if is_cython_available():     import pyximport ...

[View in documentation](collating_graphormer.py_docs.md)

### `setup_args`

Occurrences: 1

Context: ...le():     import pyximport      pyximport.install(setup_args={"include_dirs": np.get_include()})     from . im...

[View in documentation](collating_graphormer.py_docs.md)

### `shortest_path_result`

Occurrences: 3

Context: ...    adj[edge_index[0], edge_index[1]] = True      shortest_path_result, path = algos_graphormer.floyd_warshall(adj)     ...

[View in documentation](collating_graphormer.py_docs.md)

### `spatial_pos`

Occurrences: 9

Context: ...item["attn_edge_type"] = attn_edge_type     item["spatial_pos"] = shortest_path_result.astype(np.int64) + 1  # ...

[View in documentation](collating_graphormer.py_docs.md)

### `spatial_pos_max`

Occurrences: 5

Context: ...ss GraphormerDataCollator:     def __init__(self, spatial_pos_max=20, on_the_fly_processing=False):         if not ...

[View in documentation](collating_graphormer.py_docs.md)

### `torch`

Occurrences: 17

Context: ...from typing import Any  import numpy as np import torch  from ....utils import is_cython_available, requi...

[View in documentation](collating_graphormer.py_docs.md)

### `typing`

Occurrences: 1

Context: ...icense.  from collections.abc import Mapping from typing import Any  import numpy as np import torch  from...

[View in documentation](collating_graphormer.py_docs.md)

