# Keywords: modeling_transfo_xl_utilities.py

**File**: `src/transformers/models/deprecated/transfo_xl/modeling_transfo_xl_utilities.py`
**Keywords extracted**: 57

---

## Keyword Index

### `AdaptiveLogSoftmaxWithLoss`

Occurrences: 1

Context: ..._classes\\) is             a parameter passed to `AdaptiveLogSoftmaxWithLoss` constructor. Shape:              - Input: \\((N,...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `FloatTensor`

Occurrences: 2

Context: ...         self.out_projs.append(nn.Parameter(torch.FloatTensor(d_proj, d_embed)))                 else:         ...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...in and Carnegie Mellon University Authors and the HuggingFace Inc. team. # Copyright (c) 2018, NVIDIA CORPORATI...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...s(self.n_clusters))          self.out_layers = nn.ModuleList()         self.out_projs = nn.ParameterList()    ...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `ParameterList`

Occurrences: 1

Context: ...ers = nn.ModuleList()         self.out_projs = nn.ParameterList()          if div_val == 1:             for i in ...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `ProjectedAdaptiveLogSoftmax`

Occurrences: 1

Context: ...R = int(torch.version.cuda.split('.')[1])   class ProjectedAdaptiveLogSoftmax(nn.Module):     def __init__(self, n_token, d_emb...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ... limitations under the License. """ Utilities for PyTorch Transformer XL model. Directly adapted from https...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ....size(0) != labels.size(0):                 raise RuntimeError("Input and labels should have the same size in th...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...s ProjectedAdaptiveLogSoftmax(nn.Module):     def __init__(self, n_token, d_embed, d_proj, cutoffs, div_val=...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `_compute_logit`

Occurrences: 7

Context: ...))          self.keep_order = keep_order      def _compute_logit(self, hidden, weight, bias, proj):         if pro...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `bias_i`

Occurrences: 14

Context: ...layers[0].weight[l_idx:r_idx]                     bias_i = self.out_layers[0].bias[l_idx:r_idx]           ...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `cluster_bias`

Occurrences: 3

Context: ...(self.n_clusters, self.d_embed))             self.cluster_bias = nn.Parameter(torch.zeros(self.n_clusters))     ...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `cluster_prob_idx`

Occurrences: 3

Context: ..._softmax(tail_logit_i, dim=1)                     cluster_prob_idx = self.cutoffs[0] + i - 1  # No probability for t...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `cluster_weight`

Occurrences: 3

Context: ...         if self.n_clusters > 0:             self.cluster_weight = nn.Parameter(torch.zeros(self.n_clusters, self....

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `cutoff_ends`

Occurrences: 7

Context: ...  self.cutoffs = cutoffs + [n_token]         self.cutoff_ends = [0] + self.cutoffs         self.div_val = div_v...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `cutoff_values`

Occurrences: 8

Context: ...idden.device)              offset = 0             cutoff_values = [0] + self.cutoffs             for i in range(l...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `d_emb_i`

Occurrences: 3

Context: ..._ends[i], self.cutoff_ends[i + 1]                 d_emb_i = d_embed // (div_val**i)                  self.o...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `d_embed`

Occurrences: 8

Context: ...ftmax(nn.Module):     def __init__(self, n_token, d_embed, d_proj, cutoffs, div_val=1, keep_order=False):  ...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `d_proj`

Occurrences: 7

Context: ...Module):     def __init__(self, n_token, d_embed, d_proj, cutoffs, div_val=1, keep_order=False):         s...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `div_val`

Occurrences: 7

Context: ...__init__(self, n_token, d_embed, d_proj, cutoffs, div_val=1, keep_order=False):         super().__init__() ...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `forward`

Occurrences: 1

Context: ...git = logit + bias          return logit      def forward(self, hidden, labels=None, keep_order=False):    ...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `head_bias`

Occurrences: 4

Context: ...  biases.append(bias_i)              head_weight, head_bias, head_proj = weights[0], biases[0], self.out_proj...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `head_logit`

Occurrences: 6

Context: ...hts[0], biases[0], self.out_projs[0]              head_logit = self._compute_logit(hidden, head_weight, head_b...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `head_logprob`

Occurrences: 7

Context: ...n, head_weight, head_bias, head_proj)             head_logprob = nn.functional.log_softmax(head_logit, dim=1)   ...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `head_logprob_i`

Occurrences: 3

Context: ..._select(0, indices_i) - l_idx                     head_logprob_i = head_logprob.index_select(0, indices_i)        ...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `head_proj`

Occurrences: 4

Context: ...pend(bias_i)              head_weight, head_bias, head_proj = weights[0], biases[0], self.out_projs[0]       ...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `head_size`

Occurrences: 1

Context: ...f.n_clusters = len(self.cutoffs) - 1         self.head_size = self.shortlist_size + self.n_clusters          ...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `head_weight`

Occurrences: 4

Context: ...               biases.append(bias_i)              head_weight, head_bias, head_proj = weights[0], biases[0], se...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `hidden_i`

Occurrences: 3

Context: ...ob.index_select(0, indices_i)                     hidden_i = hidden.index_select(0, indices_i)              ...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `https`

Occurrences: 3

Context: ...Torch Transformer XL model. Directly adapted from https://github.com/kimiyoung/transformer-xl. """  impor...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `index_copy_`

Occurrences: 1

Context: ...order) or keep_order:                         out.index_copy_(0, indices_i, -logprob_i)                     els...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `index_select`

Occurrences: 3

Context: ...  continue                      target_i = labels.index_select(0, indices_i) - l_idx                     head_lo...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `indices_i`

Occurrences: 6

Context: ... >= l_idx) & (labels < r_idx)                     indices_i = mask_i.nonzero().squeeze()                     ...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `keep_order`

Occurrences: 7

Context: ...lf, n_token, d_embed, d_proj, cutoffs, div_val=1, keep_order=False):         super().__init__()          self....

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `l_idx`

Occurrences: 12

Context: ...or i in range(len(self.cutoffs)):                 l_idx, r_idx = self.cutoff_ends[i], self.cutoff_ends[i ...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `log_prob`

Occurrences: 1

Context: ...+= logprob_i.size(0)          return out      def log_prob(self, hidden):         r"""         Computes log ...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `log_softmax`

Occurrences: 7

Context: ... out[mask] = (                     -nn.functional.log_softmax(logit, dim=-1)[mask].gather(1, labels[mask].unsqu...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `logprob_i`

Occurrences: 10

Context: ...   if labels is not None:                         logprob_i = head_logprob_i.gather(1, target_i[:, None]).squ...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `mask_i`

Occurrences: 2

Context: ...       if labels is not None:                     mask_i = (labels >= l_idx) & (labels < r_idx)           ...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `n_clusters`

Occurrences: 7

Context: ...elf.shortlist_size = self.cutoffs[0]         self.n_clusters = len(self.cutoffs) - 1         self.head_size = ...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `n_token`

Occurrences: 7

Context: ...tiveLogSoftmax(nn.Module):     def __init__(self, n_token, d_embed, d_proj, cutoffs, div_val=1, keep_order=...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `n_tokens`

Occurrences: 1

Context: ...             if labels is None: out :: [len*bsz x n_tokens] log probabilities of tokens over the vocabulary ...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `new_empty`

Occurrences: 2

Context: ...  if labels is None:                 out = hidden.new_empty((head_logit.size(0), self.n_token))             e...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `out_layers`

Occurrences: 15

Context: ...meter(torch.zeros(self.n_clusters))          self.out_layers = nn.ModuleList()         self.out_projs = nn.Par...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `out_projs`

Occurrences: 10

Context: ...   self.out_layers = nn.ModuleList()         self.out_projs = nn.ParameterList()          if div_val == 1:   ...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `proj_hid`

Occurrences: 2

Context: ... CUDA_MAJOR <= 9 and CUDA_MINOR <= 1:             proj_hid = nn.functional.linear(hidden, proj.t().contiguou...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `proj_i`

Occurrences: 4

Context: ...      else:                     weight_i, bias_i, proj_i = weights[i], biases[i], self.out_projs[i]       ...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `r_idx`

Occurrences: 11

Context: ... range(len(self.cutoffs)):                 l_idx, r_idx = self.cutoff_ends[i], self.cutoff_ends[i + 1]   ...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `shortlist_size`

Occurrences: 2

Context: ...offs         self.div_val = div_val          self.shortlist_size = self.cutoffs[0]         self.n_clusters = len(s...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `start_idx`

Occurrences: 2

Context: ...in range(len(cutoff_values) - 1):                 start_idx, stop_idx = cutoff_values[i], cutoff_values[i + 1...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `stop_idx`

Occurrences: 2

Context: ...n(cutoff_values) - 1):                 start_idx, stop_idx = cutoff_values[i], cutoff_values[i + 1]         ...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `tail_logit_i`

Occurrences: 4

Context: ...biases[i], self.out_projs[i]                      tail_logit_i = self._compute_logit(hidden_i, weight_i, bias_i,...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `tail_logprob_i`

Occurrences: 5

Context: ..._i, weight_i, bias_i, proj_i)                     tail_logprob_i = nn.functional.log_softmax(tail_logit_i, dim=1) ...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `target_i`

Occurrences: 3

Context: ...                    continue                      target_i = labels.index_select(0, indices_i) - l_idx      ...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `torch`

Occurrences: 17

Context: .../github.com/kimiyoung/transformer-xl. """  import torch from torch import nn   # CUDA_MAJOR = int(torch.v...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `weight_i`

Occurrences: 14

Context: ...s[i], self.cutoff_ends[i + 1]                     weight_i = self.out_layers[0].weight[l_idx:r_idx]         ...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

### `zeros_like`

Occurrences: 2

Context: ...mask = labels != -100                 out = torch.zeros_like(labels, dtype=hidden.dtype, device=hidden.device)...

[View in documentation](modeling_transfo_xl_utilities.py_docs.md)

