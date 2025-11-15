# Keywords: loss.py

**File**: `src/transformers/models/esm/openfold_utils/loss.py`
**Keywords extracted**: 29

---

## Keyword Index

### `AlQuraishi`

Occurrences: 1

Context: ...# Copyright 2021 AlQuraishi Laboratory # Copyright 2021 DeepMind Technologies...

[View in documentation](loss.py_docs.md)

### `DeepMind`

Occurrences: 1

Context: ...right 2021 AlQuraishi Laboratory # Copyright 2021 DeepMind Technologies Limited # # Licensed under the Apach...

[View in documentation](loss.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...imitations under the License.  from typing import Optional  import torch   def _calculate_bin_centers(bounda...

[View in documentation](loss.py_docs.md)

### `PredictedAlignedErrorHead`

Occurrences: 1

Context: ...num_res, num_bins] the logits output from         PredictedAlignedErrorHead.       max_bin: Maximum bin value       no_bins: ...

[View in documentation](loss.py_docs.md)

### `_calculate_bin_centers`

Occurrences: 3

Context: ...  from typing import Optional  import torch   def _calculate_bin_centers(boundaries: torch.Tensor) -> torch.Tensor:     st...

[View in documentation](loss.py_docs.md)

### `_calculate_expected_aligned_error`

Occurrences: 2

Context: ...squeeze(-1)], dim=0)     return bin_centers   def _calculate_expected_aligned_error(     alignment_confidence_breaks: torch.Tensor,  ...

[View in documentation](loss.py_docs.md)

### `aligned_confidence_probs`

Occurrences: 5

Context: ...       no_bins: Number of bins     Returns:       aligned_confidence_probs: [*, num_res, num_res, num_bins] the predicted   ...

[View in documentation](loss.py_docs.md)

### `aligned_distance_error_probs`

Occurrences: 3

Context: ...   alignment_confidence_breaks: torch.Tensor,     aligned_distance_error_probs: torch.Tensor, ) -> tuple[torch.Tensor, torch.Ten...

[View in documentation](loss.py_docs.md)

### `alignment_confidence_breaks`

Occurrences: 3

Context: ...ters   def _calculate_expected_aligned_error(     alignment_confidence_breaks: torch.Tensor,     aligned_distance_error_probs: ...

[View in documentation](loss.py_docs.md)

### `bin_centers`

Occurrences: 10

Context: ...sor:     step = boundaries[1] - boundaries[0]     bin_centers = boundaries + step / 2     bin_centers = torch.c...

[View in documentation](loss.py_docs.md)

### `clipped_n`

Occurrences: 2

Context: ...sum(residue_weights)     n = logits.shape[-2]     clipped_n = max(n, 19)      d0 = 1.24 * (clipped_n - 15) **...

[View in documentation](loss.py_docs.md)

### `compute_predicted_aligned_error`

Occurrences: 1

Context: ...rs, dim=-1),         bin_centers[-1],     )   def compute_predicted_aligned_error(     logits: torch.Tensor,     max_bin: int = 31,...

[View in documentation](loss.py_docs.md)

### `compute_tm`

Occurrences: 1

Context: ..._error": max_predicted_aligned_error,     }   def compute_tm(     logits: torch.Tensor,     residue_weights: O...

[View in documentation](loss.py_docs.md)

### `logits.`

Occurrences: 5

Context: ....linspace(0, max_bin, steps=(no_bins - 1), device=logits.device)      aligned_confidence_probs = torch.nn.f...

[View in documentation](loss.py_docs.md)

### `max_bin`

Occurrences: 5

Context: ...cted_aligned_error(     logits: torch.Tensor,     max_bin: int = 31,     no_bins: int = 64,     **kwargs, )...

[View in documentation](loss.py_docs.md)

### `max_predicted_aligned_error`

Occurrences: 4

Context: ...ce         error for each pair of residues.       max_predicted_aligned_error: [*] the maximum predicted error possible.     ""...

[View in documentation](loss.py_docs.md)

### `new_ones`

Occurrences: 1

Context: ...weights is None:         residue_weights = logits.new_ones(logits.shape[-2])      boundaries = torch.linspac...

[View in documentation](loss.py_docs.md)

### `no_bins`

Occurrences: 5

Context: ... logits: torch.Tensor,     max_bin: int = 31,     no_bins: int = 64,     **kwargs, ) -> dict[str, torch.Ten...

[View in documentation](loss.py_docs.md)

### `normed_residue_mask`

Occurrences: 2

Context: ...term = torch.sum(probs * tm_per_bin, dim=-1)      normed_residue_mask = residue_weights / (eps + residue_weights.sum())...

[View in documentation](loss.py_docs.md)

### `num_bins`

Occurrences: 2

Context: ...s.      Args:       logits: [*, num_res, num_res, num_bins] the logits output from         PredictedAlignedE...

[View in documentation](loss.py_docs.md)

### `num_res`

Occurrences: 6

Context: ...metrics from logits.      Args:       logits: [*, num_res, num_res, num_bins] the logits output from       ...

[View in documentation](loss.py_docs.md)

### `per_alignment`

Occurrences: 3

Context: ...sidue_weights / (eps + residue_weights.sum())     per_alignment = torch.sum(predicted_tm_term * normed_residue_ma...

[View in documentation](loss.py_docs.md)

### `predicted_aligned_error`

Occurrences: 4

Context: ...babilities over bins for each residue pair.       predicted_aligned_error: [*, num_res, num_res] the expected aligned dista...

[View in documentation](loss.py_docs.md)

### `predicted_tm_term`

Occurrences: 2

Context: ..._bin = 1.0 / (1 + (bin_centers**2) / (d0**2))     predicted_tm_term = torch.sum(probs * tm_per_bin, dim=-1)      norm...

[View in documentation](loss.py_docs.md)

### `residue_weights`

Occurrences: 7

Context: ...}   def compute_tm(     logits: torch.Tensor,     residue_weights: Optional[torch.Tensor] = None,     max_bin: int ...

[View in documentation](loss.py_docs.md)

### `tm_per_bin`

Occurrences: 2

Context: ... torch.nn.functional.softmax(logits, dim=-1)      tm_per_bin = 1.0 / (1 + (bin_centers**2) / (d0**2))     pred...

[View in documentation](loss.py_docs.md)

### `torch`

Occurrences: 22

Context: ...the License.  from typing import Optional  import torch   def _calculate_bin_centers(boundaries: torch.Te...

[View in documentation](loss.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from typing import Optional  import torch   def _calculate_bi...

[View in documentation](loss.py_docs.md)

