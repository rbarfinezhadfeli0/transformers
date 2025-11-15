# Keywords: time_series_utils.py

**File**: `src/transformers/time_series_utils.py`
**Keywords extracted**: 43

---

## Keyword Index

### `AffineTransform`

Occurrences: 2

Context: ...h import nn from torch.distributions import (     AffineTransform,     Distribution,     Independent,     NegativeB...

[View in documentation](time_series_utils.py_docs.md)

### `AffineTransformed`

Occurrences: 2

Context: ... StudentT,     TransformedDistribution, )   class AffineTransformed(TransformedDistribution):     def __init__(self, ...

[View in documentation](time_series_utils.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...s and utilities. """  from collections.abc import Callable from typing import Optional  import torch from to...

[View in documentation](time_series_utils.py_docs.md)

### `DistributionOutput`

Occurrences: 4

Context: ...):         return self.function(x, *args)   class DistributionOutput:     distribution_class: type     in_features: in...

[View in documentation](time_series_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. # Copyright 2018 Amazon.com, Inc. or i...

[View in documentation](time_series_utils.py_docs.md)

### `LambdaLayer`

Occurrences: 2

Context: ...return self.domain_map(*params_unbounded)   class LambdaLayer(nn.Module):     def __init__(self, function):    ...

[View in documentation](time_series_utils.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...  self.args_dim = args_dim         self.proj = nn.ModuleList([nn.Linear(in_features, dim) for dim in args_dim....

[View in documentation](time_series_utils.py_docs.md)

### `NegativeBinomial`

Occurrences: 2

Context: ...Transform,     Distribution,     Independent,     NegativeBinomial,     Normal,     StudentT,     TransformedDistrib...

[View in documentation](time_series_utils.py_docs.md)

### `NegativeBinomialOutput`

Occurrences: 1

Context: ...return loc.squeeze(-1), scale.squeeze(-1)   class NegativeBinomialOutput(DistributionOutput):     """     Negative Binomia...

[View in documentation](time_series_utils.py_docs.md)

### `NormalOutput`

Occurrences: 1

Context: ...e(-1), loc.squeeze(-1), scale.squeeze(-1)   class NormalOutput(DistributionOutput):     """     Normal distribut...

[View in documentation](time_series_utils.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ... the right event_shape.         """         raise NotImplementedError()      @staticmethod     def squareplus(x: torch....

[View in documentation](time_series_utils.py_docs.md)

### `Optional`

Occurrences: 5

Context: ...ollections.abc import Callable from typing import Optional  import torch from torch import nn from torch.dis...

[View in documentation](time_series_utils.py_docs.md)

### `ParameterProjection`

Occurrences: 2

Context: ...  """         return self.variance.sqrt()   class ParameterProjection(nn.Module):     def __init__(         self, in_fe...

[View in documentation](time_series_utils.py_docs.md)

### `StudentTOutput`

Occurrences: 1

Context: ... torch.sqrt(torch.square(x) + 4.0)) / 2.0   class StudentTOutput(DistributionOutput):     """     Student-T distri...

[View in documentation](time_series_utils.py_docs.md)

### `TransformedDistribution`

Occurrences: 2

Context: ...  NegativeBinomial,     Normal,     StudentT,     TransformedDistribution, )   class AffineTransformed(TransformedDistribut...

[View in documentation](time_series_utils.py_docs.md)

### `__init__`

Occurrences: 7

Context: ...fineTransformed(TransformedDistribution):     def __init__(self, base_distribution: Distribution, loc=None, ...

[View in documentation](time_series_utils.py_docs.md)

### `_base_distribution`

Occurrences: 4

Context: ...self.args_dim[k] for k in self.args_dim}      def _base_distribution(self, distr_args):         if self.dim == 1:     ...

[View in documentation](time_series_utils.py_docs.md)

### `args_dim`

Occurrences: 13

Context: ...    def __init__(         self, in_features: int, args_dim: dict[str, int], domain_map: Callable[..., tuple[...

[View in documentation](time_series_utils.py_docs.md)

### `base_dist`

Occurrences: 2

Context: ...the distribution.         """         return self.base_dist.mean * self.scale + self.loc      @property     d...

[View in documentation](time_series_utils.py_docs.md)

### `base_distribution`

Occurrences: 2

Context: ...(TransformedDistribution):     def __init__(self, base_distribution: Distribution, loc=None, scale=None, event_dim=0)...

[View in documentation](time_series_utils.py_docs.md)

### `clamp_min`

Occurrences: 2

Context: ...ch.Tensor):         scale = cls.squareplus(scale).clamp_min(torch.finfo(scale.dtype).eps)         df = 2.0 + ...

[View in documentation](time_series_utils.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ibutional output classes and utilities. """  from collections.abc import Callable from typing import Optional  impo...

[View in documentation](time_series_utils.py_docs.md)

### `distr_args`

Occurrences: 9

Context: ... self.args_dim}      def _base_distribution(self, distr_args):         if self.dim == 1:             return se...

[View in documentation](time_series_utils.py_docs.md)

### `distribution`

Occurrences: 12

Context: ...elf):         """         Returns the mean of the distribution.         """         return self.base_dist.mean *...

[View in documentation](time_series_utils.py_docs.md)

### `distribution_class`

Occurrences: 8

Context: ...unction(x, *args)   class DistributionOutput:     distribution_class: type     in_features: int     args_dim: dict[str...

[View in documentation](time_series_utils.py_docs.md)

### `domain_map`

Occurrences: 10

Context: ...self, in_features: int, args_dim: dict[str, int], domain_map: Callable[..., tuple[torch.Tensor]], **kwargs    ...

[View in documentation](time_series_utils.py_docs.md)

### `event_dim`

Occurrences: 6

Context: ...distribution: Distribution, loc=None, scale=None, event_dim=0):         self.scale = 1.0 if scale is None els...

[View in documentation](time_series_utils.py_docs.md)

### `event_shape`

Occurrences: 4

Context: ... event_dim=self.event_dim)      @property     def event_shape(self) -> tuple:         r"""         Shape of eac...

[View in documentation](time_series_utils.py_docs.md)

### `forward`

Occurrences: 2

Context: ...)])         self.domain_map = domain_map      def forward(self, x: torch.Tensor) -> tuple[torch.Tensor]:   ...

[View in documentation](time_series_utils.py_docs.md)

### `get_parameter_projection`

Occurrences: 1

Context: ...a series.         """         return 0.0      def get_parameter_projection(self, in_features: int) -> nn.Module:         r""...

[View in documentation](time_series_utils.py_docs.md)

### `in_features`

Occurrences: 6

Context: ...ction(nn.Module):     def __init__(         self, in_features: int, args_dim: dict[str, int], domain_map: Calla...

[View in documentation](time_series_utils.py_docs.md)

### `jon_barron`

Occurrences: 1

Context: ...operation. Reference:         https://twitter.com/jon_barron/status/1387167648669048833         """         re...

[View in documentation](time_series_utils.py_docs.md)

### `mean`

Occurrences: 3

Context: ...le, event_dim=event_dim)])      @property     def mean(self):         """         Returns the mean of th...

[View in documentation](time_series_utils.py_docs.md)

### `method`

Occurrences: 1

Context: ...ts=logits), 1)      # Overwrites the parent class method. We cannot scale using the affine     # transform...

[View in documentation](time_series_utils.py_docs.md)

### `params_unbounded`

Occurrences: 2

Context: ... x: torch.Tensor) -> tuple[torch.Tensor]:         params_unbounded = [proj(x) for proj in self.proj]          return...

[View in documentation](time_series_utils.py_docs.md)

### `squareplus`

Occurrences: 5

Context: ... NotImplementedError()      @staticmethod     def squareplus(x: torch.Tensor) -> torch.Tensor:         r"""   ...

[View in documentation](time_series_utils.py_docs.md)

### `stddev`

Occurrences: 1

Context: ...t.variance * self.scale**2      @property     def stddev(self):         """         Returns the standard d...

[View in documentation](time_series_utils.py_docs.md)

### `torch`

Occurrences: 24

Context: ...port Callable from typing import Optional  import torch from torch import nn from torch.distributions imp...

[View in documentation](time_series_utils.py_docs.md)

### `torch.distributions`

Occurrences: 1

Context: ... Optional  import torch from torch import nn from torch.distributions import (     AffineTransform,     Distribution,  ...

[View in documentation](time_series_utils.py_docs.md)

### `total_count`

Occurrences: 12

Context: ... class.     """      args_dim: dict[str, int] = {"total_count": 1, "logits": 1}     distribution_class: type = ...

[View in documentation](time_series_utils.py_docs.md)

### `typing`

Occurrences: 1

Context: ...s. """  from collections.abc import Callable from typing import Optional  import torch from torch import n...

[View in documentation](time_series_utils.py_docs.md)

### `value_in_support`

Occurrences: 1

Context: ...turn len(self.event_shape)      @property     def value_in_support(self) -> float:         r"""         A float that...

[View in documentation](time_series_utils.py_docs.md)

### `variance`

Occurrences: 4

Context: ...an * self.scale + self.loc      @property     def variance(self):         """         Returns the variance o...

[View in documentation](time_series_utils.py_docs.md)

