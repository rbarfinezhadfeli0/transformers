# Keywords: algos_graphormer.pyx

**File**: `src/transformers/models/deprecated/graphormer/algos_graphormer.pyx`
**Keywords extracted**: 17

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright (c) Microsoft Corporation and HuggingFace # Licensed under the MIT License.  import cython ...

[View in documentation](algos_graphormer.pyx_docs.md)

### `adj_mat_copy`

Occurrences: 3

Context: ...ows == ncols     cdef unsigned int n = nrows      adj_mat_copy = adjacency_matrix.astype(np.int32, order='C', ca...

[View in documentation](algos_graphormer.pyx_docs.md)

### `adjacency_matrix`

Occurrences: 3

Context: ...EACHABLE_NODE_DISTANCE = 510   def floyd_warshall(adjacency_matrix):     """     Applies the Floyd-Warshall algorith...

[View in documentation](algos_graphormer.pyx_docs.md)

### `cost_ikkj`

Occurrences: 4

Context: ...ed int i, j, k     cdef numpy.int32_t M_ij, M_ik, cost_ikkj     cdef numpy.int32_t* M_ptr = &M[0,0]     cdef ...

[View in documentation](algos_graphormer.pyx_docs.md)

### `edge_fea_all`

Occurrences: 3

Context: ...ef numpy.ndarray[numpy.int32_t, ndim=4, mode='c'] edge_fea_all = -1 * np.ones([n, n, max_dist_copy, edge_feat.sh...

[View in documentation](algos_graphormer.pyx_docs.md)

### `edge_feat`

Occurrences: 3

Context: ...(path, k, j)   def gen_edge_input(max_dist, path, edge_feat):     """     Generates the full edge feature and...

[View in documentation](algos_graphormer.pyx_docs.md)

### `edge_feat_copy`

Occurrences: 3

Context: ...pe(int, order='C', casting='safe', copy=True)     edge_feat_copy = edge_feat.astype(int, order='C', casting='safe'...

[View in documentation](algos_graphormer.pyx_docs.md)

### `floyd_warshall`

Occurrences: 1

Context: ...arge graphs UNREACHABLE_NODE_DISTANCE = 510   def floyd_warshall(adjacency_matrix):     """     Applies the Floyd-...

[View in documentation](algos_graphormer.pyx_docs.md)

### `gen_edge_input`

Occurrences: 1

Context: ...th, i, k) + [k] + get_all_edges(path, k, j)   def gen_edge_input(max_dist, path, edge_feat):     """     Generates...

[View in documentation](algos_graphormer.pyx_docs.md)

### `get_all_edges`

Occurrences: 4

Context: ...REACHABLE_NODE_DISTANCE      return M, path   def get_all_edges(path, i, j):     """     Recursive function to co...

[View in documentation](algos_graphormer.pyx_docs.md)

### `max_dist`

Occurrences: 2

Context: ... + get_all_edges(path, k, j)   def gen_edge_input(max_dist, path, edge_feat):     """     Generates the full...

[View in documentation](algos_graphormer.pyx_docs.md)

### `max_dist_copy`

Occurrences: 2

Context: ...cdef unsigned int n = nrows     cdef unsigned int max_dist_copy = max_dist      path_copy = path.astype(int, orde...

[View in documentation](algos_graphormer.pyx_docs.md)

### `max_distance_between_nodes`

Occurrences: 1

Context: ...acency matrix.     Shape: num_nodes * num_nodes * max_distance_between_nodes * num_edge_features     Dim 1 is the input node, ...

[View in documentation](algos_graphormer.pyx_docs.md)

### `num_edge_features`

Occurrences: 1

Context: ..._nodes * num_nodes * max_distance_between_nodes * num_edge_features     Dim 1 is the input node, dim 2 the output nod...

[View in documentation](algos_graphormer.pyx_docs.md)

### `num_nodes`

Occurrences: 2

Context: ...ull edge feature and adjacency matrix.     Shape: num_nodes * num_nodes * max_distance_between_nodes * num_ed...

[View in documentation](algos_graphormer.pyx_docs.md)

### `num_path`

Occurrences: 3

Context: ...], dtype=np.int32)     cdef unsigned int i, j, k, num_path, cur      for i in range(n):         for j in ran...

[View in documentation](algos_graphormer.pyx_docs.md)

### `path_copy`

Occurrences: 4

Context: ...  cdef unsigned int max_dist_copy = max_dist      path_copy = path.astype(int, order='C', casting='safe', cop...

[View in documentation](algos_graphormer.pyx_docs.md)

