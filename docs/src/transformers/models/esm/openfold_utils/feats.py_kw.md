# Keywords: feats.py

**File**: `src/transformers/models/esm/openfold_utils/feats.py`
**Keywords extracted**: 90

---

## Keyword Index

### `AlQuraishi`

Occurrences: 1

Context: ...# Copyright 2021 AlQuraishi Laboratory # Copyright 2021 DeepMind Technologies...

[View in documentation](feats.py_docs.md)

### `DeepMind`

Occurrences: 1

Context: ...right 2021 AlQuraishi Laboratory # Copyright 2021 DeepMind Technologies Limited # # Licensed under the Apach...

[View in documentation](feats.py_docs.md)

### `LongTensor`

Occurrences: 3

Context: ...te_mask_2d[..., None]]      aatype_one_hot: torch.LongTensor = nn.functional.one_hot(         batch["template_...

[View in documentation](feats.py_docs.md)

### `Rigid`

Occurrences: 7

Context: ... residue_constants as rc from .rigid_utils import Rigid, Rotation from .tensor_utils import batched_gathe...

[View in documentation](feats.py_docs.md)

### `aatype_one_hot`

Occurrences: 5

Context: ...oncat = [dgram, template_mask_2d[..., None]]      aatype_one_hot: torch.LongTensor = nn.functional.one_hot(       ...

[View in documentation](feats.py_docs.md)

### `all_atom_masks`

Occurrences: 6

Context: ...: torch.Tensor, all_atom_positions: torch.Tensor, all_atom_masks: None) -> torch.Tensor: ...   @overload def pseud...

[View in documentation](feats.py_docs.md)

### `all_atom_positions`

Occurrences: 5

Context: ...overload def pseudo_beta_fn(aatype: torch.Tensor, all_atom_positions: torch.Tensor, all_atom_masks: None) -> torch.Ten...

[View in documentation](feats.py_docs.md)

### `all_frames`

Occurrences: 6

Context: ...pha[..., 0]     all_rots[..., 2, 1:] = alpha      all_frames = default_r.compose(Rigid(Rotation(rot_mats=all_r...

[View in documentation](feats.py_docs.md)

### `all_frames_to_bb`

Occurrences: 2

Context: ...hi3_frame_to_bb.compose(chi4_frame_to_frame)      all_frames_to_bb = Rigid.cat(         [             all_frames[......

[View in documentation](feats.py_docs.md)

### `all_frames_to_global`

Occurrences: 2

Context: ...queeze(-1),         ],         dim=-1,     )      all_frames_to_global = r[..., None].compose(all_frames_to_bb)      ret...

[View in documentation](feats.py_docs.md)

### `all_rots`

Occurrences: 6

Context: ...plement, which uses     # different indices.      all_rots = alpha.new_zeros(default_r.get_rots().get_rot_ma...

[View in documentation](feats.py_docs.md)

### `alt_torsion_angles_sin_cos`

Occurrences: 3

Context: ...late_feats["template_torsion_angles_sin_cos"]     alt_torsion_angles_sin_cos = template_feats["template_alt_torsion_angles_sin...

[View in documentation](feats.py_docs.md)

### `atom14_to_atom37`

Occurrences: 1

Context: ...a_mask     else:         return pseudo_beta   def atom14_to_atom37(atom14: torch.Tensor, batch: dict[str, torch.Tens...

[View in documentation](feats.py_docs.md)

### `atom_mask`

Occurrences: 4

Context: ...s: torch.Tensor,     group_idx: torch.Tensor,     atom_mask: torch.Tensor,     lit_positions: torch.Tensor, )...

[View in documentation](feats.py_docs.md)

### `atom_order`

Occurrences: 3

Context: ...= aatype == rc.restype_order["G"]     ca_idx = rc.atom_order["CA"]     cb_idx = rc.atom_order["CB"]     pseudo...

[View in documentation](feats.py_docs.md)

### `batched_gather`

Occurrences: 2

Context: ... import Rigid, Rotation from .tensor_utils import batched_gather   @overload def pseudo_beta_fn(aatype: torch.Tens...

[View in documentation](feats.py_docs.md)

### `bb_rot`

Occurrences: 3

Context: ...  default_r = r.from_tensor_4x4(default_4x4)      bb_rot = alpha.new_zeros((*((1,) * len(alpha.shape[:-1])...

[View in documentation](feats.py_docs.md)

### `build_extra_msa_feat`

Occurrences: 1

Context: ...template_mask_2d[..., None]      return act   def build_extra_msa_feat(batch: dict[str, torch.Tensor]) -> torch.Tensor: ...

[View in documentation](feats.py_docs.md)

### `build_template_angle_feat`

Occurrences: 1

Context: ...exists"][..., None]      return atom37_data   def build_template_angle_feat(template_feats: dict[str, torch.Tensor]) -> torch...

[View in documentation](feats.py_docs.md)

### `build_template_pair_feat`

Occurrences: 1

Context: ...m=-1,     )      return template_angle_feat   def build_template_pair_feat(     batch: dict[str, torch.Tensor],     min_bin:...

[View in documentation](feats.py_docs.md)

### `c_xyz`

Occurrences: 1

Context: ...emplate_all_atom_positions"][..., ca, :],         c_xyz=batch["template_all_atom_positions"][..., c, :], ...

[View in documentation](feats.py_docs.md)

### `ca_idx`

Occurrences: 3

Context: ...     is_gly = aatype == rc.restype_order["G"]     ca_idx = rc.atom_order["CA"]     cb_idx = rc.atom_order[...

[View in documentation](feats.py_docs.md)

### `ca_xyz`

Occurrences: 1

Context: ...template_all_atom_positions"][..., n, :],         ca_xyz=batch["template_all_atom_positions"][..., ca, :],...

[View in documentation](feats.py_docs.md)

### `cb_idx`

Occurrences: 3

Context: ...e_order["G"]     ca_idx = rc.atom_order["CA"]     cb_idx = rc.atom_order["CB"]     pseudo_beta = torch.whe...

[View in documentation](feats.py_docs.md)

### `default_frames`

Occurrences: 2

Context: ..._pos(     r: Rigid,     aatype: torch.Tensor,     default_frames: torch.Tensor,     group_idx: torch.Tensor,     a...

[View in documentation](feats.py_docs.md)

### `default_r`

Occurrences: 3

Context: ...   #   One [*, N, 8, 3]    translation matrix     default_r = r.from_tensor_4x4(default_4x4)      bb_rot = al...

[View in documentation](feats.py_docs.md)

### `extra_deletion_value`

Occurrences: 1

Context: ...xtra_has_deletion"].unsqueeze(-1),         batch["extra_deletion_value"].unsqueeze(-1),     ]     return torch.cat(msa_f...

[View in documentation](feats.py_docs.md)

### `extra_has_deletion`

Occurrences: 1

Context: ...    msa_feat = [         msa_1hot,         batch["extra_has_deletion"].unsqueeze(-1),         batch["extra_deletion_va...

[View in documentation](feats.py_docs.md)

### `extra_msa`

Occurrences: 1

Context: ...: torch.LongTensor = nn.functional.one_hot(batch["extra_msa"], 23)     msa_feat = [         msa_1hot,        ...

[View in documentation](feats.py_docs.md)

### `frames_and_literature_positions_to_atom14_pos`

Occurrences: 1

Context: ...mes_to_bb)      return all_frames_to_global   def frames_and_literature_positions_to_atom14_pos(     r: Rigid,     aatype: torch.Tensor,     defa...

[View in documentation](feats.py_docs.md)

### `get_rot_mats`

Occurrences: 1

Context: ...  all_rots = alpha.new_zeros(default_r.get_rots().get_rot_mats().shape)     all_rots[..., 0, 0] = 1     all_rots...

[View in documentation](feats.py_docs.md)

### `get_rots`

Occurrences: 1

Context: ...ndices.      all_rots = alpha.new_zeros(default_r.get_rots().get_rot_mats().shape)     all_rots[..., 0, 0] =...

[View in documentation](feats.py_docs.md)

### `get_trans`

Occurrences: 1

Context: ...c, :],         eps=eps,     )     points = rigids.get_trans()[..., None, :, :]     rigid_vec = rigids[..., No...

[View in documentation](feats.py_docs.md)

### `group_idx`

Occurrences: 2

Context: ...rch.Tensor,     default_frames: torch.Tensor,     group_idx: torch.Tensor,     atom_mask: torch.Tensor,     l...

[View in documentation](feats.py_docs.md)

### `group_mask`

Occurrences: 2

Context: ...h.Tensor, ) -> torch.Tensor:     # [*, N, 14]     group_mask = group_idx[aatype, ...]      # [*, N, 14, 8]    ...

[View in documentation](feats.py_docs.md)

### `group_mask_one_hot`

Occurrences: 2

Context: ...= group_idx[aatype, ...]      # [*, N, 14, 8]     group_mask_one_hot: torch.LongTensor = nn.functional.one_hot(       ...

[View in documentation](feats.py_docs.md)

### `inv_distance_scalar`

Occurrences: 4

Context: ...vec = rigids[..., None].invert_apply(points)      inv_distance_scalar = torch.rsqrt(eps + torch.sum(rigid_vec**2, dim=-...

[View in documentation](feats.py_docs.md)

### `invert_apply`

Occurrences: 1

Context: ....., None, :, :]     rigid_vec = rigids[..., None].invert_apply(points)      inv_distance_scalar = torch.rsqrt(ep...

[View in documentation](feats.py_docs.md)

### `is_gly`

Occurrences: 4

Context: ...(aatype, all_atom_positions, all_atom_masks):     is_gly = aatype == rc.restype_order["G"]     ca_idx = rc...

[View in documentation](feats.py_docs.md)

### `lit_positions`

Occurrences: 4

Context: ...x: torch.Tensor,     atom_mask: torch.Tensor,     lit_positions: torch.Tensor, ) -> torch.Tensor:     # [*, N, 14...

[View in documentation](feats.py_docs.md)

### `make_transform_from_reference`

Occurrences: 1

Context: ...[a] for a in ["N", "CA", "C"]]     rigids = Rigid.make_transform_from_reference(         n_xyz=batch["template_all_atom_positions...

[View in documentation](feats.py_docs.md)

### `map_tensor_fn`

Occurrences: 1

Context: ... N, 14]     t_atoms_to_global = t_atoms_to_global.map_tensor_fn(lambda x: torch.sum(x, dim=-1))      # [*, N, 14,...

[View in documentation](feats.py_docs.md)

### `max_bin`

Occurrences: 2

Context: ...rch.Tensor],     min_bin: torch.types.Number,     max_bin: torch.types.Number,     no_bins: int,     use_un...

[View in documentation](feats.py_docs.md)

### `min_bin`

Occurrences: 2

Context: ...air_feat(     batch: dict[str, torch.Tensor],     min_bin: torch.types.Number,     max_bin: torch.types.Num...

[View in documentation](feats.py_docs.md)

### `msa_feat`

Occurrences: 2

Context: ...nn.functional.one_hot(batch["extra_msa"], 23)     msa_feat = [         msa_1hot,         batch["extra_has_de...

[View in documentation](feats.py_docs.md)

### `n_res`

Occurrences: 3

Context: ..._aatype"],         rc.restype_num + 2,     )      n_res = batch["template_aatype"].shape[-1]     to_conca...

[View in documentation](feats.py_docs.md)

### `n_xyz`

Occurrences: 1

Context: ...ds = Rigid.make_transform_from_reference(         n_xyz=batch["template_all_atom_positions"][..., n, :], ...

[View in documentation](feats.py_docs.md)

### `new_tensor`

Occurrences: 1

Context: ...ice) ** 2     upper = torch.cat([lower[1:], lower.new_tensor([inf])], dim=-1)     dgram = ((dgram > lower) * (...

[View in documentation](feats.py_docs.md)

### `new_zeros`

Occurrences: 2

Context: ....from_tensor_4x4(default_4x4)      bb_rot = alpha.new_zeros((*((1,) * len(alpha.shape[:-1])), 2))     bb_rot[...

[View in documentation](feats.py_docs.md)

### `no_batch_dims`

Occurrences: 1

Context: ...esidx_atom37_to_atom14"],         dim=-2,         no_batch_dims=len(atom14.shape[:-2]),     )      atom37_data = ...

[View in documentation](feats.py_docs.md)

### `no_bins`

Occurrences: 2

Context: ...ypes.Number,     max_bin: torch.types.Number,     no_bins: int,     use_unit_vector: bool = False,     eps:...

[View in documentation](feats.py_docs.md)

### `num_classes`

Occurrences: 1

Context: ...n.functional.one_hot(         group_mask,         num_classes=default_frames.shape[-3],     )      # [*, N, 14,...

[View in documentation](feats.py_docs.md)

### `one_hot`

Occurrences: 4

Context: ... = torch.cat(         [             nn.functional.one_hot(template_aatype, 22),             torsion_angles_...

[View in documentation](feats.py_docs.md)

### `overload`

Occurrences: 3

Context: ...imitations under the License.  from typing import overload  import torch import torch.types from torch impor...

[View in documentation](feats.py_docs.md)

### `pred_positions`

Occurrences: 4

Context: ...   lit_positions = lit_positions[aatype, ...]     pred_positions = t_atoms_to_global.apply(lit_positions)     pred...

[View in documentation](feats.py_docs.md)

### `pseudo_beta`

Occurrences: 3

Context: ..._order["CA"]     cb_idx = rc.atom_order["CB"]     pseudo_beta = torch.where(         is_gly[..., None].expand(*...

[View in documentation](feats.py_docs.md)

### `pseudo_beta_fn`

Occurrences: 3

Context: ...ensor_utils import batched_gather   @overload def pseudo_beta_fn(aatype: torch.Tensor, all_atom_positions: torch.T...

[View in documentation](feats.py_docs.md)

### `pseudo_beta_mask`

Occurrences: 2

Context: ...    )      if all_atom_masks is not None:         pseudo_beta_mask = torch.where(             is_gly,             al...

[View in documentation](feats.py_docs.md)

### `residue_constants`

Occurrences: 1

Context: ...t torch.types from torch import nn  from . import residue_constants as rc from .rigid_utils import Rigid, Rotation fr...

[View in documentation](feats.py_docs.md)

### `restype_num`

Occurrences: 1

Context: ...hot(         batch["template_aatype"],         rc.restype_num + 2,     )      n_res = batch["template_aatype"]....

[View in documentation](feats.py_docs.md)

### `restype_order`

Occurrences: 1

Context: ...tions, all_atom_masks):     is_gly = aatype == rc.restype_order["G"]     ca_idx = rc.atom_order["CA"]     cb_idx ...

[View in documentation](feats.py_docs.md)

### `rigid_utils`

Occurrences: 1

Context: ...t nn  from . import residue_constants as rc from .rigid_utils import Rigid, Rotation from .tensor_utils import ...

[View in documentation](feats.py_docs.md)

### `rigid_vec`

Occurrences: 3

Context: ... points = rigids.get_trans()[..., None, :, :]     rigid_vec = rigids[..., None].invert_apply(points)      inv...

[View in documentation](feats.py_docs.md)

### `rot_mats`

Occurrences: 1

Context: ...    all_frames = default_r.compose(Rigid(Rotation(rot_mats=all_rots), None))      chi2_frame_to_frame = all_...

[View in documentation](feats.py_docs.md)

### `t_aa_masks`

Occurrences: 4

Context: ...rsqrt(eps + torch.sum(rigid_vec**2, dim=-1))      t_aa_masks = batch["template_all_atom_mask"]     template_ma...

[View in documentation](feats.py_docs.md)

### `t_atoms_to_global`

Occurrences: 4

Context: ..._frames.shape[-3],     )      # [*, N, 14, 8]     t_atoms_to_global = r[..., None, :] * group_mask_one_hot      # [*,...

[View in documentation](feats.py_docs.md)

### `template_aatype`

Occurrences: 5

Context: ...ts: dict[str, torch.Tensor]) -> torch.Tensor:     template_aatype = template_feats["template_aatype"]     torsion_a...

[View in documentation](feats.py_docs.md)

### `template_all_atom_mask`

Occurrences: 1

Context: ...m(rigid_vec**2, dim=-1))      t_aa_masks = batch["template_all_atom_mask"]     template_mask = t_aa_masks[..., n] * t_aa_m...

[View in documentation](feats.py_docs.md)

### `template_all_atom_positions`

Occurrences: 3

Context: ...ke_transform_from_reference(         n_xyz=batch["template_all_atom_positions"][..., n, :],         ca_xyz=batch["template_all_...

[View in documentation](feats.py_docs.md)

### `template_alt_torsion_angles_sin_cos`

Occurrences: 1

Context: ...     alt_torsion_angles_sin_cos = template_feats["template_alt_torsion_angles_sin_cos"]     torsion_angles_mask = template_feats["templ...

[View in documentation](feats.py_docs.md)

### `template_angle_feat`

Occurrences: 2

Context: ...emplate_feats["template_torsion_angles_mask"]     template_angle_feat = torch.cat(         [             nn.functional....

[View in documentation](feats.py_docs.md)

### `template_feats`

Occurrences: 5

Context: ...eturn atom37_data   def build_template_angle_feat(template_feats: dict[str, torch.Tensor]) -> torch.Tensor:     te...

[View in documentation](feats.py_docs.md)

### `template_mask`

Occurrences: 6

Context: ...-20,     inf: float = 1e8, ) -> torch.Tensor:     template_mask = batch["template_pseudo_beta_mask"]     template...

[View in documentation](feats.py_docs.md)

### `template_pseudo_beta`

Occurrences: 1

Context: ... to differ slightly from Alg. 5)     tpb = batch["template_pseudo_beta"]     dgram = torch.sum((tpb[..., None, :] - tpb[...

[View in documentation](feats.py_docs.md)

### `template_pseudo_beta_mask`

Occurrences: 1

Context: ...e8, ) -> torch.Tensor:     template_mask = batch["template_pseudo_beta_mask"]     template_mask_2d = template_mask[..., None]...

[View in documentation](feats.py_docs.md)

### `template_torsion_angles_mask`

Occurrences: 1

Context: ...n_cos"]     torsion_angles_mask = template_feats["template_torsion_angles_mask"]     template_angle_feat = torch.cat(         [ ...

[View in documentation](feats.py_docs.md)

### `template_torsion_angles_sin_cos`

Occurrences: 1

Context: ...pe"]     torsion_angles_sin_cos = template_feats["template_torsion_angles_sin_cos"]     alt_torsion_angles_sin_cos = template_feats...

[View in documentation](feats.py_docs.md)

### `tensor_utils`

Occurrences: 1

Context: ...rc from .rigid_utils import Rigid, Rotation from .tensor_utils import batched_gather   @overload def pseudo_beta...

[View in documentation](feats.py_docs.md)

### `to_concat`

Occurrences: 6

Context: ... lower) * (dgram < upper)).type(dgram.dtype)      to_concat = [dgram, template_mask_2d[..., None]]      aatyp...

[View in documentation](feats.py_docs.md)

### `torch`

Occurrences: 47

Context: ...the License.  from typing import overload  import torch import torch.types from torch import nn  from . i...

[View in documentation](feats.py_docs.md)

### `torch.types`

Occurrences: 3

Context: ... from typing import overload  import torch import torch.types from torch import nn  from . import residue_const...

[View in documentation](feats.py_docs.md)

### `torsion_angles_mask`

Occurrences: 2

Context: ..._feats["template_alt_torsion_angles_sin_cos"]     torsion_angles_mask = template_feats["template_torsion_angles_mask"] ...

[View in documentation](feats.py_docs.md)

### `torsion_angles_sin_cos`

Occurrences: 3

Context: ...te_aatype = template_feats["template_aatype"]     torsion_angles_sin_cos = template_feats["template_torsion_angles_sin_cos...

[View in documentation](feats.py_docs.md)

### `torsion_angles_to_frames`

Occurrences: 1

Context: ...   ]     return torch.cat(msa_feat, dim=-1)   def torsion_angles_to_frames(     r: Rigid,     alpha: torch.Tensor,     aatyp...

[View in documentation](feats.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from typing import overload  import torch import torch.types ...

[View in documentation](feats.py_docs.md)

### `unit_vector`

Occurrences: 4

Context: ...alar = inv_distance_scalar * template_mask_2d     unit_vector = rigid_vec * inv_distance_scalar[..., None]     ...

[View in documentation](feats.py_docs.md)

### `use_unit_vector`

Occurrences: 2

Context: ...ax_bin: torch.types.Number,     no_bins: int,     use_unit_vector: bool = False,     eps: float = 1e-20,     inf: f...

[View in documentation](feats.py_docs.md)

