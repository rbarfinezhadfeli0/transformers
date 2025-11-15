# Keywords: rigid_utils.py

**File**: `src/transformers/models/esm/openfold_utils/rigid_utils.py`
**Keywords extracted**: 106

---

## Keyword Index

### `AlQuraishi`

Occurrences: 1

Context: ...# Copyright 2021 AlQuraishi Laboratory # Copyright 2021 DeepMind Technologies...

[View in documentation](rigid_utils.py_docs.md)

### `Callable`

Occurrences: 5

Context: ..._ import annotations  from collections.abc import Callable, Sequence from functools import cache from typing...

[View in documentation](rigid_utils.py_docs.md)

### `DeepMind`

Occurrences: 1

Context: ...right 2021 AlQuraishi Laboratory # Copyright 2021 DeepMind Technologies Limited # # Licensed under the Apach...

[View in documentation](rigid_utils.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...""         Indexes the affine transformation with PyTorch-style indices. The index is applied to the shared...

[View in documentation](rigid_utils.py_docs.md)

### `Rigid`

Occurrences: 46

Context: ... of the rotation cannot be changed in-place. Like Rigid, the class is designed to mimic the     behavior ...

[View in documentation](rigid_utils.py_docs.md)

### `Rotation`

Occurrences: 81

Context: ...**2, dim=-1, keepdim=True)     return inv   class Rotation:     """     A 3D rotation. Depending on how the ...

[View in documentation](rigid_utils.py_docs.md)

### `TypeError`

Occurrences: 2

Context: ...instance(right, torch.Tensor)):             raise TypeError("The other multiplicand must be a Tensor")       ...

[View in documentation](rigid_utils.py_docs.md)

### `ValueError`

Occurrences: 25

Context: ...r:     if rot.shape[-2:] != (3, 3):         raise ValueError("Input rotation is incorrectly shaped")      [[xx...

[View in documentation](rigid_utils.py_docs.md)

### `__future__`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from __future__ import annotations  from collections.abc import C...

[View in documentation](rigid_utils.py_docs.md)

### `__getitem__`

Occurrences: 2

Context: ...id format: f{fmt}")      # Magic methods      def __getitem__(self, index: Any) -> Rotation:         """       ...

[View in documentation](rigid_utils.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...tions, in one format or another.     """      def __init__(         self,         rot_mats: torch.Tensor | N...

[View in documentation](rigid_utils.py_docs.md)

### `__mul__`

Occurrences: 4

Context: ...se ValueError("Both rotations are None")      def __mul__(self, right: torch.Tensor) -> Rotation:         "...

[View in documentation](rigid_utils.py_docs.md)

### `__rmul__`

Occurrences: 2

Context: ...se ValueError("Both rotations are None")      def __rmul__(self, left: torch.Tensor) -> Rotation:         ""...

[View in documentation](rigid_utils.py_docs.md)

### `_get_quat`

Occurrences: 4

Context: ... quat[..., None, :]      # [4, 4, 3, 3]     mat = _get_quat("_QTR_MAT", dtype=quat.dtype, device=quat.device)...

[View in documentation](rigid_utils.py_docs.md)

### `_to_mat`

Occurrences: 10

Context: ...: ind for ind, key in enumerate(_qtr_keys)}   def _to_mat(pairs: list[tuple[str, int]]) -> np.ndarray:     ...

[View in documentation](rigid_utils.py_docs.md)

### `annotations`

Occurrences: 1

Context: ...ations under the License.  from __future__ import annotations  from collections.abc import Callable, Sequence f...

[View in documentation](rigid_utils.py_docs.md)

### `apply`

Occurrences: 7

Context: ..._quats, normalize_quats=normalize_quats)      def apply(self, pts: torch.Tensor) -> torch.Tensor:        ...

[View in documentation](rigid_utils.py_docs.md)

### `apply_rot_fn`

Occurrences: 2

Context: ... - 1)          return Rigid(rots, trans)      def apply_rot_fn(self, fn: Callable[[Rotation], Rotation]) -> Rigi...

[View in documentation](rigid_utils.py_docs.md)

### `apply_trans_fn`

Occurrences: 2

Context: ...eturn Rigid(fn(self._rots), self._trans)      def apply_trans_fn(self, fn: Callable[[torch.Tensor], torch.Tensor])...

[View in documentation](rigid_utils.py_docs.md)

### `batch_dims`

Occurrences: 12

Context: ...dim=-1,     )   @cache def identity_rot_mats(     batch_dims: tuple[int, ...],     dtype: torch.dtype | None =...

[View in documentation](rigid_utils.py_docs.md)

### `c_rots`

Occurrences: 3

Context: ...n_c2         c2_rots[..., 2, 2] = cos_c2          c_rots = rot_matmul(c2_rots, c1_rots)         n_xyz = ro...

[View in documentation](rigid_utils.py_docs.md)

### `c_xyz`

Occurrences: 5

Context: ...       n_xyz: torch.Tensor, ca_xyz: torch.Tensor, c_xyz: torch.Tensor, eps: float = 1e-20     ) -> Rigid:...

[View in documentation](rigid_utils.py_docs.md)

### `ca_xyz`

Occurrences: 3

Context: ...form_from_reference(         n_xyz: torch.Tensor, ca_xyz: torch.Tensor, c_xyz: torch.Tensor, eps: float = ...

[View in documentation](rigid_utils.py_docs.md)

### `cache`

Occurrences: 5

Context: ...c import Callable, Sequence from functools import cache from typing import Any  import numpy as np import...

[View in documentation](rigid_utils.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...icense.  from __future__ import annotations  from collections.abc import Callable, Sequence from functools import c...

[View in documentation](rigid_utils.py_docs.md)

### `compose`

Occurrences: 1

Context: ... return Rigid(new_rots, new_translation)      def compose(self, r: Rigid) -> Rigid:         """         Com...

[View in documentation](rigid_utils.py_docs.md)

### `compose_q`

Occurrences: 1

Context: ...ation(rot_mats=new_rot_mats, quats=None)      def compose_q(self, r: Rotation, normalize_quats: bool = True) ...

[View in documentation](rigid_utils.py_docs.md)

### `compose_q_update_vec`

Occurrences: 3

Context: ...ons are None")      # Rotation functions      def compose_q_update_vec(self, q_update_vec: torch.Tensor, normalize_quats...

[View in documentation](rigid_utils.py_docs.md)

### `compose_r`

Occurrences: 2

Context: ...rmalize_quats=normalize_quats,         )      def compose_r(self, r: Rotation) -> Rotation:         """      ...

[View in documentation](rigid_utils.py_docs.md)

### `cos_n`

Occurrences: 3

Context: ...**2 + n_z**2)         sin_n = -n_z / norm         cos_n = n_y / norm          n_rots = sin_c2.new_zeros((...

[View in documentation](rigid_utils.py_docs.md)

### `cuda`

Occurrences: 7

Context: ...se ValueError("Both rotations are None")      def cuda(self) -> Rotation:         """         Analogous ...

[View in documentation](rigid_utils.py_docs.md)

### `detach`

Occurrences: 4

Context: ...se ValueError("Both rotations are None")      def detach(self) -> Rotation:         """         Returns a ...

[View in documentation](rigid_utils.py_docs.md)

### `device`

Occurrences: 64

Context: ..., ...],     dtype: torch.dtype | None = None,     device: torch.device | None = None,     requires_grad: b...

[View in documentation](rigid_utils.py_docs.md)

### `dtype`

Occurrences: 60

Context: ...ty_rot_mats(     batch_dims: tuple[int, ...],     dtype: torch.dtype | None = None,     device: torch.dev...

[View in documentation](rigid_utils.py_docs.md)

### `from_3_points`

Occurrences: 1

Context: ...urn Rigid(rots, trans)      @staticmethod     def from_3_points(         p_neg_x_axis: torch.Tensor, origin: torc...

[View in documentation](rigid_utils.py_docs.md)

### `from_tensor_4x4`

Occurrences: 1

Context: ...         return tensor      @staticmethod     def from_tensor_4x4(t: torch.Tensor) -> Rigid:         """         Co...

[View in documentation](rigid_utils.py_docs.md)

### `from_tensor_7`

Occurrences: 1

Context: ...         return tensor      @staticmethod     def from_tensor_7(t: torch.Tensor, normalize_quats: bool = False) -...

[View in documentation](rigid_utils.py_docs.md)

### `functools`

Occurrences: 1

Context: ...om collections.abc import Callable, Sequence from functools import cache from typing import Any  import numpy...

[View in documentation](rigid_utils.py_docs.md)

### `get_cur_rot`

Occurrences: 1

Context: ...se ValueError("Both rotations are None")      def get_cur_rot(self) -> torch.Tensor:         """         Return...

[View in documentation](rigid_utils.py_docs.md)

### `get_quats`

Occurrences: 5

Context: ...se ValueError("Both rotations are None")      def get_quats(self) -> torch.Tensor:         """         Return...

[View in documentation](rigid_utils.py_docs.md)

### `get_rot_mats`

Occurrences: 7

Context: ...se ValueError("Both rotations are None")      def get_rot_mats(self) -> torch.Tensor:         """         Return...

[View in documentation](rigid_utils.py_docs.md)

### `get_rots`

Occurrences: 2

Context: ...4:6] assert(indexed.shape == (2,)) assert(indexed.get_rots().shape == (2,))             assert(indexed.get_t...

[View in documentation](rigid_utils.py_docs.md)

### `get_trans`

Occurrences: 2

Context: ..._rots().shape == (2,))             assert(indexed.get_trans().shape == (2, 3))          Args:             ind...

[View in documentation](rigid_utils.py_docs.md)

### `identity`

Occurrences: 8

Context: ...   self._quats = quats      @staticmethod     def identity(         shape,         dtype: torch.dtype | None...

[View in documentation](rigid_utils.py_docs.md)

### `identity_quats`

Occurrences: 2

Context: ...grad=requires_grad)     return trans   @cache def identity_quats(     batch_dims: tuple[int, ...],     dtype: torc...

[View in documentation](rigid_utils.py_docs.md)

### `identity_rot_mats`

Occurrences: 2

Context: ... z,         ],         dim=-1,     )   @cache def identity_rot_mats(     batch_dims: tuple[int, ...],     dtype: torc...

[View in documentation](rigid_utils.py_docs.md)

### `identity_trans`

Occurrences: 3

Context: ...= rots.contiguous()      return rots   @cache def identity_trans(     batch_dims: tuple[int, ...],     dtype: torc...

[View in documentation](rigid_utils.py_docs.md)

### `inv_rot_mats`

Occurrences: 2

Context: ...""         rot_mats = self.get_rot_mats()         inv_rot_mats = invert_rot_mat(rot_mats)         return rot_vec...

[View in documentation](rigid_utils.py_docs.md)

### `invert`

Occurrences: 3

Context: ...   return rot_vec_mul(inv_rot_mats, pts)      def invert(self) -> Rotation:         """         Returns th...

[View in documentation](rigid_utils.py_docs.md)

### `invert_apply`

Occurrences: 3

Context: ...       return rot_vec_mul(rot_mats, pts)      def invert_apply(self, pts: torch.Tensor) -> torch.Tensor:        ...

[View in documentation](rigid_utils.py_docs.md)

### `invert_quat`

Occurrences: 2

Context: ...ensor:     return rot_mat.transpose(-1, -2)   def invert_quat(quat: torch.Tensor) -> torch.Tensor:     quat_pri...

[View in documentation](rigid_utils.py_docs.md)

### `invert_rot_mat`

Occurrences: 3

Context: ...e] * vec[..., None, :, None], dim=(-3, -2))   def invert_rot_mat(rot_mat: torch.Tensor) -> torch.Tensor:     retur...

[View in documentation](rigid_utils.py_docs.md)

### `make_transform_from_reference`

Occurrences: 1

Context: ...(lambda r: r.detach())      @staticmethod     def make_transform_from_reference(         n_xyz: torch.Tensor, ca_xyz: torch.Tenso...

[View in documentation](rigid_utils.py_docs.md)

### `map_tensor_fn`

Occurrences: 3

Context: ... Rotation(rot_mats=rot_mats, quats=None)      def map_tensor_fn(self, fn: Callable[[torch.Tensor], torch.Tensor])...

[View in documentation](rigid_utils.py_docs.md)

### `n_rots`

Occurrences: 7

Context: ...= -n_z / norm         cos_n = n_y / norm          n_rots = sin_c2.new_zeros((*sin_c2.shape, 3, 3))        ...

[View in documentation](rigid_utils.py_docs.md)

### `n_xyz`

Occurrences: 7

Context: ...od     def make_transform_from_reference(         n_xyz: torch.Tensor, ca_xyz: torch.Tensor, c_xyz: torch...

[View in documentation](rigid_utils.py_docs.md)

### `new_quats`

Occurrences: 4

Context: ...     """         quats = self.get_quats()         new_quats = quats + quat_multiply_by_vec(quats, q_update_ve...

[View in documentation](rigid_utils.py_docs.md)

### `new_rot`

Occurrences: 2

Context: ...on of the two transformations         """         new_rot = self._rots.compose_r(r._rots)         new_trans...

[View in documentation](rigid_utils.py_docs.md)

### `new_rot_mats`

Occurrences: 2

Context: ..._rot_mats()         r2 = r.get_rot_mats()         new_rot_mats = rot_matmul(r1, r2)         return Rotation(rot_...

[View in documentation](rigid_utils.py_docs.md)

### `new_rots`

Occurrences: 6

Context: ...he other multiplicand must be a Tensor")          new_rots = self._rots * right         new_trans = self._tr...

[View in documentation](rigid_utils.py_docs.md)

### `new_trans`

Occurrences: 6

Context: ...")          new_rots = self._rots * right         new_trans = self._trans * right[..., None]          return ...

[View in documentation](rigid_utils.py_docs.md)

### `new_translation`

Occurrences: 2

Context: ...   trans_update = self._rots.apply(t_vec)         new_translation = self._trans + trans_update          return Rigi...

[View in documentation](rigid_utils.py_docs.md)

### `new_zeros`

Occurrences: 5

Context: ...n tensor         """         tensor = self._trans.new_zeros((*self.shape, 4, 4))         tensor[..., :3, :3] ...

[View in documentation](rigid_utils.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...ice, requires_grad=requires_grad)      with torch.no_grad():         quat[..., 0] = 1      return quat   _q...

[View in documentation](rigid_utils.py_docs.md)

### `normalize_quats`

Occurrences: 23

Context: ...       quats: torch.Tensor | None = None,         normalize_quats: bool = True,     ):         """         Args:   ...

[View in documentation](rigid_utils.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...tools import cache from typing import Any  import numpy as np import torch   def rot_matmul(a: torch.Tens...

[View in documentation](rigid_utils.py_docs.md)

### `ones_like`

Occurrences: 2

Context: ...= torch.sqrt(sum(c * c for c in e0) + eps * torch.ones_like(e0[0]))         e0 = [c / denom for c in e0]     ...

[View in documentation](rigid_utils.py_docs.md)

### `origin_unbound`

Occurrences: 4

Context: ...ound = torch.unbind(p_neg_x_axis, dim=-1)         origin_unbound = torch.unbind(origin, dim=-1)         p_xy_plane...

[View in documentation](rigid_utils.py_docs.md)

### `p_neg_x_axis`

Occurrences: 3

Context: ...     @staticmethod     def from_3_points(         p_neg_x_axis: torch.Tensor, origin: torch.Tensor, p_xy_plane: ...

[View in documentation](rigid_utils.py_docs.md)

### `p_neg_x_axis_unbound`

Occurrences: 2

Context: ...formation object of shape [*]         """         p_neg_x_axis_unbound = torch.unbind(p_neg_x_axis, dim=-1)         orig...

[View in documentation](rigid_utils.py_docs.md)

### `p_xy_plane`

Occurrences: 3

Context: ...p_neg_x_axis: torch.Tensor, origin: torch.Tensor, p_xy_plane: torch.Tensor, eps: float = 1e-8     ) -> Rigid: ...

[View in documentation](rigid_utils.py_docs.md)

### `p_xy_plane_unbound`

Occurrences: 2

Context: ...in_unbound = torch.unbind(origin, dim=-1)         p_xy_plane_unbound = torch.unbind(p_xy_plane, dim=-1)          e0 = ...

[View in documentation](rigid_utils.py_docs.md)

### `q_update_vec`

Occurrences: 6

Context: ...ion functions      def compose_q_update_vec(self, q_update_vec: torch.Tensor, normalize_quats: bool = True) -> R...

[View in documentation](rigid_utils.py_docs.md)

### `q_vec`

Occurrences: 3

Context: ...d by a 3D translation.          Args:             q_vec: The quaternion update vector.         Returns:  ...

[View in documentation](rigid_utils.py_docs.md)

### `quat_key`

Occurrences: 2

Context: ...: _QUAT_MULTIPLY_BY_VEC, }   @cache def _get_quat(quat_key: str, dtype: torch.dtype, device: torch.device) -...

[View in documentation](rigid_utils.py_docs.md)

### `quat_multiply`

Occurrences: 2

Context: ...UATS[quat_key], dtype=dtype, device=device)   def quat_multiply(quat1: torch.Tensor, quat2: torch.Tensor) -> torc...

[View in documentation](rigid_utils.py_docs.md)

### `quat_multiply_by_vec`

Occurrences: 2

Context: ... * quat2[..., None, :, None], dim=(-3, -2))   def quat_multiply_by_vec(quat: torch.Tensor, vec: torch.Tensor) -> torch.T...

[View in documentation](rigid_utils.py_docs.md)

### `quat_prime`

Occurrences: 3

Context: ...ert_quat(quat: torch.Tensor) -> torch.Tensor:     quat_prime = quat.clone()     quat_prime[..., 1:] *= -1     ...

[View in documentation](rigid_utils.py_docs.md)

### `quat_to_rot`

Occurrences: 2

Context: ...a", 1), ("bb", -1), ("cc", -1), ("dd", 1)])   def quat_to_rot(quat: torch.Tensor) -> torch.Tensor:     """     ...

[View in documentation](rigid_utils.py_docs.md)

### `reference`

Occurrences: 2

Context: ... """         Returns a transformation object from reference coordinates.          Note that this method does ...

[View in documentation](rigid_utils.py_docs.md)

### `representing`

Occurrences: 1

Context: ...ons are None")   class Rigid:     """     A class representing a rigid transformation. Little more than a wrappe...

[View in documentation](rigid_utils.py_docs.md)

### `requires_grad`

Occurrences: 29

Context: ...None,     device: torch.device | None = None,     requires_grad: bool = True, ) -> torch.Tensor:     rots = torch...

[View in documentation](rigid_utils.py_docs.md)

### `reshaped_mat`

Occurrences: 4

Context: ...PLY", dtype=quat1.dtype, device=quat1.device)     reshaped_mat = mat.view((1,) * len(quat1.shape[:-1]) + mat.sha...

[View in documentation](rigid_utils.py_docs.md)

### `rot_inv`

Occurrences: 3

Context: ...  The inverse transformation.         """         rot_inv = self._rots.invert()         trn_inv = rot_inv.a...

[View in documentation](rigid_utils.py_docs.md)

### `rot_mat`

Occurrences: 4

Context: ...one, :, None], dim=(-3, -2))   def invert_rot_mat(rot_mat: torch.Tensor) -> torch.Tensor:     return rot_ma...

[View in documentation](rigid_utils.py_docs.md)

### `rot_matmul`

Occurrences: 4

Context: ...import Any  import numpy as np import torch   def rot_matmul(a: torch.Tensor, b: torch.Tensor) -> torch.Tensor...

[View in documentation](rigid_utils.py_docs.md)

### `rot_mats`

Occurrences: 58

Context: ...     """      def __init__(         self,         rot_mats: torch.Tensor | None = None,         quats: torch...

[View in documentation](rigid_utils.py_docs.md)

### `rot_obj`

Occurrences: 4

Context: ...= rots.reshape(rots.shape[:-1] + (3, 3))          rot_obj = Rotation(rot_mats=rots, quats=None)          re...

[View in documentation](rigid_utils.py_docs.md)

### `rot_to_quat`

Occurrences: 2

Context: ...3]     return torch.sum(quat, dim=(-3, -4))   def rot_to_quat(rot: torch.Tensor) -> torch.Tensor:     if rot.sh...

[View in documentation](rigid_utils.py_docs.md)

### `rot_vec_mul`

Occurrences: 4

Context: ...ow_mul(2),         ],         dim=-2,     )   def rot_vec_mul(r: torch.Tensor, t: torch.Tensor) -> torch.Tensor...

[View in documentation](rigid_utils.py_docs.md)

### `row_mul`

Occurrences: 4

Context: ... Returns:         The product ab     """      def row_mul(i: int) -> torch.Tensor:         return torch.sta...

[View in documentation](rigid_utils.py_docs.md)

### `scale_translation`

Occurrences: 1

Context: ...eturn Rigid(self._rots, fn(self._trans))      def scale_translation(self, trans_scale_factor: float) -> Rigid:       ...

[View in documentation](rigid_utils.py_docs.md)

### `sets`

Occurrences: 1

Context: ...nts algorithm 21. Constructs transformations from sets of 3 points using the Gram-Schmidt algorithm.    ...

[View in documentation](rigid_utils.py_docs.md)

### `shape`

Occurrences: 57

Context: ... 3]     shaped_qtr_mat = mat.view((1,) * len(quat.shape[:-2]) + mat.shape)     quat = quat[..., None, Non...

[View in documentation](rigid_utils.py_docs.md)

### `shaped_qtr_mat`

Occurrences: 2

Context: ...e, device=quat.device)      # [*, 4, 4, 3, 3]     shaped_qtr_mat = mat.view((1,) * len(quat.shape[:-2]) + mat.shap...

[View in documentation](rigid_utils.py_docs.md)

### `sin_n`

Occurrences: 3

Context: ... norm = torch.sqrt(eps + n_y**2 + n_z**2)         sin_n = -n_z / norm         cos_n = n_y / norm         ...

[View in documentation](rigid_utils.py_docs.md)

### `stop_rot_gradient`

Occurrences: 1

Context: ...ans_fn(lambda t: t * trans_scale_factor)      def stop_rot_gradient(self) -> Rigid:         """         Detaches the ...

[View in documentation](rigid_utils.py_docs.md)

### `t_vec`

Occurrences: 2

Context: ...mposed transformation.         """         q_vec, t_vec = q_update_vec[..., :3], q_update_vec[..., 3:]   ...

[View in documentation](rigid_utils.py_docs.md)

### `to_tensor_4x4`

Occurrences: 1

Context: ...       return Rigid(new_rots, new_trans)      def to_tensor_4x4(self) -> torch.Tensor:         """         Conver...

[View in documentation](rigid_utils.py_docs.md)

### `to_tensor_7`

Occurrences: 1

Context: ...3, 3]          return Rigid(rots, trans)      def to_tensor_7(self) -> torch.Tensor:         """         Conver...

[View in documentation](rigid_utils.py_docs.md)

### `torch`

Occurrences: 145

Context: ...from typing import Any  import numpy as np import torch   def rot_matmul(a: torch.Tensor, b: torch.Tensor...

[View in documentation](rigid_utils.py_docs.md)

### `trans_scale_factor`

Occurrences: 3

Context: ...fn(self._trans))      def scale_translation(self, trans_scale_factor: float) -> Rigid:         """         Scales the ...

[View in documentation](rigid_utils.py_docs.md)

### `trans_update`

Occurrences: 2

Context: ...= self._rots.compose_q_update_vec(q_vec)          trans_update = self._rots.apply(t_vec)         new_translation...

[View in documentation](rigid_utils.py_docs.md)

### `trn_inv`

Occurrences: 2

Context: ..."""         rot_inv = self._rots.invert()         trn_inv = rot_inv.apply(self._trans)          return Rigi...

[View in documentation](rigid_utils.py_docs.md)

### `typing`

Occurrences: 1

Context: ...llable, Sequence from functools import cache from typing import Any  import numpy as np import torch   def...

[View in documentation](rigid_utils.py_docs.md)

### `unsqueeze`

Occurrences: 8

Context: ...tations are None")      # "Tensor" stuff      def unsqueeze(self, dim: int) -> Rotation:         """         ...

[View in documentation](rigid_utils.py_docs.md)

