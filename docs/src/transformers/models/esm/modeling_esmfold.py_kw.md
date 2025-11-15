# Keywords: modeling_esmfold.py

**File**: `src/transformers/models/esm/modeling_esmfold.py`
**Keywords extracted**: 401

---

## Keyword Index

### `AlphaFold`

Occurrences: 2

Context: ...:     """     Standard multi-head attention using AlphaFold's default layer initialization. Allows multiple b...

[View in documentation](modeling_esmfold.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, EsmForProteinFolding          >>> model = EsmFor...

[View in documentation](modeling_esmfold.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...mport math import sys from collections.abc import Callable, Sequence from dataclasses import dataclass from ...

[View in documentation](modeling_esmfold.py_docs.md)

### `ContextManagers`

Occurrences: 2

Context: ...uts import ModelOutput from ...utils import (     ContextManagers,     auto_docstring,     logging, ) from .modelin...

[View in documentation](modeling_esmfold.py_docs.md)

### `DeepSpeed`

Occurrences: 1

Context: ...speed              # This is not available in all DeepSpeed versions.             return deepspeed.utils.is_i...

[View in documentation](modeling_esmfold.py_docs.md)

### `EsmCategoricalMixture`

Occurrences: 2

Context: ...    return sequence_state, pairwise_state   class EsmCategoricalMixture:     def __init__(self, param, bins=50, start=0, ...

[View in documentation](modeling_esmfold.py_docs.md)

### `EsmFoldAngleResnet`

Occurrences: 2

Context: ...linear_2(a)          return a + s_initial   class EsmFoldAngleResnet(nn.Module):     """     Implements Algorithm 20, ...

[View in documentation](modeling_esmfold.py_docs.md)

### `EsmFoldAngleResnetBlock`

Occurrences: 2

Context: ...elf.embedding(diff)         return output   class EsmFoldAngleResnetBlock(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_esmfold.py_docs.md)

### `EsmFoldAttention`

Occurrences: 2

Context: ...ctional.softmax(t, dim=dim)      return s   class EsmFoldAttention(nn.Module):     """     Standard multi-head atten...

[View in documentation](modeling_esmfold.py_docs.md)

### `EsmFoldBackboneUpdate`

Occurrences: 2

Context: ...e=z[0].dtype)         )          return s   class EsmFoldBackboneUpdate(nn.Module):     """     Implements part of Algori...

[View in documentation](modeling_esmfold.py_docs.md)

### `EsmFoldDropout`

Occurrences: 3

Context: ...          return y, a.permute(0, 3, 1, 2)   class EsmFoldDropout(nn.Module):     """     Implementation of dropout...

[View in documentation](modeling_esmfold.py_docs.md)

### `EsmFoldInvariantPointAttention`

Occurrences: 3

Context: ...s_(module.weight)         elif isinstance(module, EsmFoldInvariantPointAttention):             softplus_inverse_1 = 0.541324854612...

[View in documentation](modeling_esmfold.py_docs.md)

### `EsmFoldLayerNorm`

Occurrences: 1

Context: ... raise ValueError("Invalid init string.")   class EsmFoldLayerNorm(nn.Module):     def __init__(self, c_in, eps=1e-5...

[View in documentation](modeling_esmfold.py_docs.md)

### `EsmFoldLinear`

Occurrences: 30

Context: ..._dict[k] = fn(all_v)      return new_dict   class EsmFoldLinear(nn.Linear):     """     A Linear layer with built...

[View in documentation](modeling_esmfold.py_docs.md)

### `EsmFoldPairToSequence`

Occurrences: 2

Context: ...     x = self.o_proj(x)          return x   class EsmFoldPairToSequence(nn.Module):     def __init__(self, pairwise_state...

[View in documentation](modeling_esmfold.py_docs.md)

### `EsmFoldPreTrainedModel`

Occurrences: 2

Context: ...g(z))         x = x * g          return x   class EsmFoldPreTrainedModel(EsmPreTrainedModel):     """     An abstract clas...

[View in documentation](modeling_esmfold.py_docs.md)

### `EsmFoldRelativePosition`

Occurrences: 2

Context: ...atch_dim * seq_dim, seq_dim)     return m   class EsmFoldRelativePosition(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_esmfold.py_docs.md)

### `EsmFoldResidueMLP`

Occurrences: 3

Context: ...lf.linear(z)         return pairwise_bias   class EsmFoldResidueMLP(nn.Module):     def __init__(self, embed_dim, inn...

[View in documentation](modeling_esmfold.py_docs.md)

### `EsmFoldSelfAttention`

Occurrences: 2

Context: ...            super()._init_weights(module)   class EsmFoldSelfAttention(nn.Module):     def __init__(self, embed_dim, num...

[View in documentation](modeling_esmfold.py_docs.md)

### `EsmFoldSequenceToPair`

Occurrences: 2

Context: ...eturn x * self.dropout(x.new_ones(shape))   class EsmFoldSequenceToPair(nn.Module):     def __init__(self, sequence_state...

[View in documentation](modeling_esmfold.py_docs.md)

### `EsmFoldStructureModule`

Occurrences: 3

Context: ... s = self.layer_norm(s)          return s   class EsmFoldStructureModule(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_esmfold.py_docs.md)

### `EsmFoldStructureModuleTransition`

Occurrences: 2

Context: ...      s = s + s_initial          return s   class EsmFoldStructureModuleTransition(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_esmfold.py_docs.md)

### `EsmFoldStructureModuleTransitionLayer`

Occurrences: 2

Context: ...e = self.linear(s)          return update   class EsmFoldStructureModuleTransitionLayer(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_esmfold.py_docs.md)

### `EsmFoldTriangleAttention`

Occurrences: 3

Context: ...ap_up(output, q_x)          return output   class EsmFoldTriangleAttention(nn.Module):     def __init__(self, c_in, c_hidden...

[View in documentation](modeling_esmfold.py_docs.md)

### `EsmFoldTriangleMultiplicativeUpdate`

Occurrences: 3

Context: ...x = x.transpose(-2, -3)          return x   class EsmFoldTriangleMultiplicativeUpdate(nn.Module):     """     Implements Algorithms 11 ...

[View in documentation](modeling_esmfold.py_docs.md)

### `EsmFoldTriangularSelfAttentionBlock`

Occurrences: 4

Context: ...ftplus_inverse_1)         elif isinstance(module, EsmFoldTriangularSelfAttentionBlock):             init.zeros_(module.tri_mul_in.linea...

[View in documentation](modeling_esmfold.py_docs.md)

### `EsmFoldingTrunk`

Occurrences: 3

Context: ...            self.lit_positions,         )   class EsmFoldingTrunk(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_esmfold.py_docs.md)

### `EsmForProteinFolding`

Occurrences: 4

Context: ...n about the input     protein(s).     """ ) class EsmForProteinFolding(EsmPreTrainedModel):     _no_split_modules = ["Es...

[View in documentation](modeling_esmfold.py_docs.md)

### `EsmForProteinFoldingOutput`

Occurrences: 4

Context: ...string(     custom_intro="""     Output type of [`EsmForProteinFoldingOutput`].     """ ) class EsmForProteinFoldingOutput(Mod...

[View in documentation](modeling_esmfold.py_docs.md)

### `EsmModel`

Occurrences: 2

Context: ...cstring,     logging, ) from .modeling_esm import EsmModel, EsmPreTrainedModel from .openfold_utils import (...

[View in documentation](modeling_esmfold.py_docs.md)

### `EsmPreTrainedModel`

Occurrences: 3

Context: ...   logging, ) from .modeling_esm import EsmModel, EsmPreTrainedModel from .openfold_utils import (     OFProtein,     ...

[View in documentation](modeling_esmfold.py_docs.md)

### `FloatTensor`

Occurrences: 46

Context: ...gOutput(ModelOutput):     r"""     frames (`torch.FloatTensor`):         Output frames.     sidechain_frames (`...

[View in documentation](modeling_esmfold.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2022 Meta and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_esmfold.py_docs.md)

### `LayerNorm`

Occurrences: 16

Context: ... torch import torch.nn as nn from torch.nn import LayerNorm  from ... import initialization as init from ...i...

[View in documentation](modeling_esmfold.py_docs.md)

### `LeCun`

Occurrences: 1

Context: ... to use. Choose from:                  "default": LeCun fan-in truncated normal initialization "relu": He...

[View in documentation](modeling_esmfold.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ...put:         r"""         masking_pattern (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optio...

[View in documentation](modeling_esmfold.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...epspeed_available from ...modeling_outputs import ModelOutput from ...utils import (     ContextManagers,     a...

[View in documentation](modeling_esmfold.py_docs.md)

### `ModuleList`

Occurrences: 3

Context: ...dim, config.resnet_dim)          self.layers = nn.ModuleList()         for _ in range(config.num_resnet_blocks...

[View in documentation](modeling_esmfold.py_docs.md)

### `Optional`

Occurrences: 42

Context: ... from functools import partial from typing import Optional, Union  import numpy as np import torch import to...

[View in documentation](modeling_esmfold.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...f none of the "use_<...>" flags are True, a stock PyTorch implementation is used instead             use_lm...

[View in documentation](modeling_esmfold.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ...n({x.dim() for x in samples}) != 1:         raise RuntimeError(f"Samples has varying dimensions: {[x.dim() for x...

[View in documentation](modeling_esmfold.py_docs.md)

### `StructureModule`

Occurrences: 1

Context: ...C_hidden] single embedding as of the start of the StructureModule         Returns:             [*, no_angles, 2] pr...

[View in documentation](modeling_esmfold.py_docs.md)

### `ValueError`

Occurrences: 15

Context: ..., "gating", "normal", "final"]:             raise ValueError("Invalid init string.")   class EsmFoldLayerNorm(...

[View in documentation](modeling_esmfold.py_docs.md)

### `__init__`

Occurrences: 43

Context: ...ditional ones found in the code.     """      def __init__(         self,         in_dim: int,         out_d...

[View in documentation](modeling_esmfold.py_docs.md)

### `_af2_to_esm_from_vocab_list`

Occurrences: 2

Context: ...s         self.register_buffer("af2_to_esm", self._af2_to_esm_from_vocab_list(config.vocab_list))         self.esm_s_combine = ...

[View in documentation](modeling_esmfold.py_docs.md)

### `_chunk`

Occurrences: 2

Context: ...en, self.no_heads)      @torch.jit.ignore     def _chunk(         self,         x: torch.Tensor,         b...

[View in documentation](modeling_esmfold.py_docs.md)

### `_combine_projections`

Occurrences: 3

Context: ...en)          self.sigmoid = nn.Sigmoid()      def _combine_projections(         self, a: torch.Tensor, b: torch.Tensor, ...

[View in documentation](modeling_esmfold.py_docs.md)

### `_inference_forward`

Occurrences: 2

Context: ... return permute_final_dims(p, (1, 2, 0))      def _inference_forward(         self,         z: torch.Tensor,         m...

[View in documentation](modeling_esmfold.py_docs.md)

### `_init_residue_constants`

Occurrences: 3

Context: ...ts["single"] = s          return outputs      def _init_residue_constants(self, float_dtype, device):         if not hasatt...

[View in documentation](modeling_esmfold.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...al with special init     @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_esmfold.py_docs.md)

### `_prep_qkv`

Occurrences: 2

Context: ...g")          self.sigmoid = nn.Sigmoid()      def _prep_qkv(self, q_x: torch.Tensor, kv_x: torch.Tensor) -> t...

[View in documentation](modeling_esmfold.py_docs.md)

### `_wrap_up`

Occurrences: 2

Context: ...t(self.c_hidden)          return q, k, v      def _wrap_up(self, o: torch.Tensor, q_x: torch.Tensor) -> torc...

[View in documentation](modeling_esmfold.py_docs.md)

### `a_chunk`

Occurrences: 2

Context: ....shape[-3], _inplace_chunk_size):                 a_chunk = a[..., i : i + _inplace_chunk_size, :, :]      ...

[View in documentation](modeling_esmfold.py_docs.md)

### `add_pooling_layer`

Occurrences: 1

Context: ...am_bins = 64          self.esm = EsmModel(config, add_pooling_layer=False)          self.esm.requires_grad_(False)   ...

[View in documentation](modeling_esmfold.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ... = tokenizer(["MLKNVQVQLV"], return_tensors="pt", add_special_tokens=False)  # A tiny random peptide         >>> outpu...

[View in documentation](modeling_esmfold.py_docs.md)

### `af2_idx_to_esm_idx`

Occurrences: 2

Context: ..._ids)          # === ESM ===         esmaa = self.af2_idx_to_esm_idx(aa, attention_mask)          if masking_pattern i...

[View in documentation](modeling_esmfold.py_docs.md)

### `after_half`

Occurrences: 3

Context: ...zip(i_range, i_range[1:] + [half_n])]             after_half = list(range(half_n, n, inplace_chunk_size))     ...

[View in documentation](modeling_esmfold.py_docs.md)

### `after_half_offsets`

Occurrences: 2

Context: ...range(half_n, n, inplace_chunk_size))             after_half_offsets = [inplace_chunk_size for _ in after_half]       ...

[View in documentation](modeling_esmfold.py_docs.md)

### `aligned_confidence_probs`

Occurrences: 2

Context: ...gh-level confidence in the overall structure.     aligned_confidence_probs (`torch.FloatTensor`):         Per-residue confid...

[View in documentation](modeling_esmfold.py_docs.md)

### `all_frames_to_global`

Occurrences: 3

Context: ...es = self.angle_resnet(s, s_initial)              all_frames_to_global = self.torsion_angles_to_frames(backb_to_global, ...

[View in documentation](modeling_esmfold.py_docs.md)

### `all_v`

Occurrences: 3

Context: ..._dict = {}     for k, v in first.items():         all_v = [d[k] for d in dicts]         if isinstance(v, ...

[View in documentation](modeling_esmfold.py_docs.md)

### `angle_resnet`

Occurrences: 2

Context: ...date = EsmFoldBackboneUpdate(config)         self.angle_resnet = EsmFoldAngleResnet(config)      def forward(   ...

[View in documentation](modeling_esmfold.py_docs.md)

### `atom_mask`

Occurrences: 5

Context: ...lt_frames         # self.group_idx         # self.atom_mask         # self.lit_positions          self.layer_...

[View in documentation](modeling_esmfold.py_docs.md)

### `atom_positions`

Occurrences: 1

Context: ...otein(                 aatype=aa,                 atom_positions=pred_pos,                 atom_mask=mask,        ...

[View in documentation](modeling_esmfold.py_docs.md)

### `attention_mask`

Occurrences: 8

Context: ...   self,         input_ids: torch.Tensor,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modeling_esmfold.py_docs.md)

### `attn_options`

Occurrences: 2

Context: ...n. For masking, use flash_mask instead")          attn_options = [use_memory_efficient_kernel, use_lma, use_flas...

[View in documentation](modeling_esmfold.py_docs.md)

### `auto_docstring`

Occurrences: 4

Context: ...t from ...utils import (     ContextManagers,     auto_docstring,     logging, ) from .modeling_esm import EsmMode...

[View in documentation](modeling_esmfold.py_docs.md)

### `autocast_dtype`

Occurrences: 2

Context: ...16_enabled(device_type):     # Autocast world     autocast_dtype = (         torch.get_autocast_dtype(device_type)...

[View in documentation](modeling_esmfold.py_docs.md)

### `b_chunk`

Occurrences: 4

Context: ... : i + _inplace_chunk_size, :, :]                 b_chunk = b[..., i : i + _inplace_chunk_size, :, :]      ...

[View in documentation](modeling_esmfold.py_docs.md)

### `b_chunk_dim`

Occurrences: 6

Context: ...row_dim = -3             col_dim = -2             b_chunk_dim = row_dim if self._outgoing else col_dim         ...

[View in documentation](modeling_esmfold.py_docs.md)

### `b_factors`

Occurrences: 1

Context: ...             residue_index=resid,                 b_factors=output["plddt"][i],             )             pdb...

[View in documentation](modeling_esmfold.py_docs.md)

### `backb_to_global`

Occurrences: 4

Context: ...tation-matrix ones             # here             backb_to_global = Rigid(                 Rotation(rot_mats=rigids...

[View in documentation](modeling_esmfold.py_docs.md)

### `batch_dim`

Occurrences: 14

Context: ...ension.     """      def __init__(self, r: float, batch_dim: Union[int, list[int]]):         super().__init__...

[View in documentation](modeling_esmfold.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ...   masking_pattern (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Loca...

[View in documentation](modeling_esmfold.py_docs.md)

### `bb_update`

Occurrences: 2

Context: ...oldStructureModuleTransition(config)         self.bb_update = EsmFoldBackboneUpdate(config)         self.angl...

[View in documentation](modeling_esmfold.py_docs.md)

### `bert_mask`

Occurrences: 2

Context: ...             masked_aa, esmaa, mlm_targets = self.bert_mask(aa, esmaa, attention_mask, masking_pattern)      ...

[View in documentation](modeling_esmfold.py_docs.md)

### `bypass_lm`

Occurrences: 1

Context: ...ce length.          if self.config.esmfold_config.bypass_lm:             esm_s = torch.zeros(B, L, self.esm_s...

[View in documentation](modeling_esmfold.py_docs.md)

### `c_hidden`

Occurrences: 31

Context: ... int,         c_k: int,         c_v: int,         c_hidden: int,         no_heads: int,         gating: bool...

[View in documentation](modeling_esmfold.py_docs.md)

### `c_in`

Occurrences: 16

Context: ...mFoldLayerNorm(nn.Module):     def __init__(self, c_in, eps=1e-5):         super().__init__()          s...

[View in documentation](modeling_esmfold.py_docs.md)

### `categorical_lddt`

Occurrences: 2

Context: ...-1) @ self.v_bins.unsqueeze(1)).squeeze(-1)   def categorical_lddt(logits, bins=50):     # Logits are ..., 37, bins....

[View in documentation](modeling_esmfold.py_docs.md)

### `chunk_layer`

Occurrences: 2

Context: ...   Rigid,     Rotation,     atom14_to_atom37,     chunk_layer,     compute_predicted_aligned_error,     compute...

[View in documentation](modeling_esmfold.py_docs.md)

### `chunk_size`

Occurrences: 19

Context: ...nsor,         biases: list[torch.Tensor],         chunk_size: int,         use_memory_efficient_kernel: bool =...

[View in documentation](modeling_esmfold.py_docs.md)

### `col_dim`

Occurrences: 14

Context: ...// 2 + n % 2             row_dim = -3             col_dim = -2             b_chunk_dim = row_dim if self._o...

[View in documentation](modeling_esmfold.py_docs.md)

### `col_drop`

Occurrences: 3

Context: ...smFoldDropout(config.dropout * 2, 2)         self.col_drop = EsmFoldDropout(config.dropout * 2, 1)      def ...

[View in documentation](modeling_esmfold.py_docs.md)

### `collate_dense_tensors`

Occurrences: 3

Context: ... except Exception:             return False   def collate_dense_tensors(samples: list[torch.Tensor], pad_v: float = 0) ->...

[View in documentation](modeling_esmfold.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ns under the License. import math import sys from collections.abc import Callable, Sequence from dataclasses import...

[View in documentation](modeling_esmfold.py_docs.md)

### `combined_range_with_offsets`

Occurrences: 2

Context: ...place_chunk_size for _ in after_half]             combined_range_with_offsets = zip(i_range + after_half, initial_offsets + aft...

[View in documentation](modeling_esmfold.py_docs.md)

### `compose_q_update_vec`

Occurrences: 1

Context: ...             # [*, N]             rigids = rigids.compose_q_update_vec(self.bb_update(s))              # To hew as close...

[View in documentation](modeling_esmfold.py_docs.md)

### `compute_language_model_representations`

Occurrences: 2

Context: ... # is returned as None here.         esm_s = self.compute_language_model_representations(esmaa)          # Convert esm_s and esm_z, if pre...

[View in documentation](modeling_esmfold.py_docs.md)

### `compute_predicted_aligned_error`

Occurrences: 2

Context: ...ation,     atom14_to_atom37,     chunk_layer,     compute_predicted_aligned_error,     compute_tm,     frames_and_literature_positi...

[View in documentation](modeling_esmfold.py_docs.md)

### `compute_projection`

Occurrences: 4

Context: ...s(p, (2, 0, 1))             return p          def compute_projection(pair, mask, a=True, chunked=True):             ne...

[View in documentation](modeling_esmfold.py_docs.md)

### `compute_projection_helper`

Occurrences: 3

Context: ...)          mask = mask.unsqueeze(-1)          def compute_projection_helper(pair, mask, a=True):             if a:           ...

[View in documentation](modeling_esmfold.py_docs.md)

### `compute_tm`

Occurrences: 2

Context: ...k_layer,     compute_predicted_aligned_error,     compute_tm,     frames_and_literature_positions_to_atom14_po...

[View in documentation](modeling_esmfold.py_docs.md)

### `concat_out_dim`

Occurrences: 2

Context: ...meter(torch.zeros(config.num_heads_ipa))          concat_out_dim = config.num_heads_ipa * (c_z + config.ipa_dim + ...

[View in documentation](modeling_esmfold.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Output type of [`EsmForProteinFoldingOutp...

[View in documentation](modeling_esmfold.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...import Callable, Sequence from dataclasses import dataclass from functools import partial from typing import ...

[View in documentation](modeling_esmfold.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...om collections.abc import Callable, Sequence from dataclasses import dataclass from functools import partial fr...

[View in documentation](modeling_esmfold.py_docs.md)

### `deepspeed`

Occurrences: 3

Context: ...mport initialization as init from ...integrations.deepspeed import is_deepspeed_available from ...modeling_ou...

[View in documentation](modeling_esmfold.py_docs.md)

### `default_frames`

Occurrences: 5

Context: ...ers to be lazily initialized later         # self.default_frames         # self.group_idx         # self.atom_mask...

[View in documentation](modeling_esmfold.py_docs.md)

### `device_type`

Occurrences: 12

Context: ...l[torch.FloatTensor] = None   def is_fp16_enabled(device_type):     # Autocast world     autocast_dtype = (    ...

[View in documentation](modeling_esmfold.py_docs.md)

### `dict_multimap`

Occurrences: 3

Context: ...irst_inds + [zero_index + i for i in inds])   def dict_multimap(fn, dicts):     first = dicts[0]     new_dict = {...

[View in documentation](modeling_esmfold.py_docs.md)

### `disto_logits`

Occurrences: 5

Context: ...  structure["mlm_targets"] = mlm_targets          disto_logits = self.distogram_head(structure["s_z"])         d...

[View in documentation](modeling_esmfold.py_docs.md)

### `distogram`

Occurrences: 3

Context: ...`torch.FloatTensor`):         Input logits to the distogram used to compute residue distances.     lm_logits ...

[View in documentation](modeling_esmfold.py_docs.md)

### `distogram_bins`

Occurrences: 5

Context: ...nfig)          self.config = config          self.distogram_bins = 64          self.esm = EsmModel(config, add_poo...

[View in documentation](modeling_esmfold.py_docs.md)

### `distogram_head`

Occurrences: 2

Context: ...unk = EsmFoldingTrunk(trunk_config)          self.distogram_head = nn.Linear(c_z, self.distogram_bins)         sel...

[View in documentation](modeling_esmfold.py_docs.md)

### `distogram_logits`

Occurrences: 3

Context: ...ensor`):         Pairwise residue embeddings.     distogram_logits (`torch.FloatTensor`):         Input logits to th...

[View in documentation](modeling_esmfold.py_docs.md)

### `dropout_rate`

Occurrences: 2

Context: ...pend(l)          self.dropout = nn.Dropout(config.dropout_rate)         self.layer_norm = LayerNorm(config.seque...

[View in documentation](modeling_esmfold.py_docs.md)

### `embed_aa`

Occurrences: 2

Context: ...ex("<pad>")         if self.config.esmfold_config.embed_aa:             self.embedding = nn.Embedding(self.n...

[View in documentation](modeling_esmfold.py_docs.md)

### `embed_dim`

Occurrences: 15

Context: ...dSelfAttention(nn.Module):     def __init__(self, embed_dim, num_heads, head_width, gated=False):         sup...

[View in documentation](modeling_esmfold.py_docs.md)

### `empty_slicer`

Occurrences: 7

Context: ...m if self._outgoing else col_dim              def empty_slicer(t):                 return [slice(None) for _ in ...

[View in documentation](modeling_esmfold.py_docs.md)

### `esm_ablate_sequence`

Occurrences: 1

Context: ...sm_s.to(self.esm_s_combine.dtype)          if cfg.esm_ablate_sequence:             esm_s = esm_s * 0          esm_s = e...

[View in documentation](modeling_esmfold.py_docs.md)

### `esm_attns`

Occurrences: 1

Context: ....esm_feats = self.config.hidden_size         self.esm_attns = self.config.num_hidden_layers * self.config.num...

[View in documentation](modeling_esmfold.py_docs.md)

### `esm_dict_cls_idx`

Occurrences: 2

Context: ...f.mask_idx = self.n_tokens_embed - 1         self.esm_dict_cls_idx = self.config.vocab_list.index("<cls>")         s...

[View in documentation](modeling_esmfold.py_docs.md)

### `esm_dict_eos_idx`

Occurrences: 2

Context: ...lf.config.vocab_list.index("<mask>")         self.esm_dict_eos_idx = self.config.vocab_list.index("<eos>")         s...

[View in documentation](modeling_esmfold.py_docs.md)

### `esm_dict_mask_idx`

Occurrences: 2

Context: ...elf.config.vocab_list.index("<cls>")         self.esm_dict_mask_idx = self.config.vocab_list.index("<mask>")         ...

[View in documentation](modeling_esmfold.py_docs.md)

### `esm_dict_padding_idx`

Occurrences: 2

Context: ...elf.config.vocab_list.index("<eos>")         self.esm_dict_padding_idx = self.config.vocab_list.index("<pad>")         i...

[View in documentation](modeling_esmfold.py_docs.md)

### `esm_feats`

Occurrences: 4

Context: ...16_esm:             self.esm.half()          self.esm_feats = self.config.hidden_size         self.esm_attns ...

[View in documentation](modeling_esmfold.py_docs.md)

### `esm_hidden_states`

Occurrences: 2

Context: ...ic models,         # esm_z is always None         esm_hidden_states = self.esm(esmaa, attention_mask=esmaa != 1, outp...

[View in documentation](modeling_esmfold.py_docs.md)

### `esm_layers`

Occurrences: 2

Context: ...rs * self.config.num_attention_heads         self.esm_layers = self.config.num_hidden_layers         self.regi...

[View in documentation](modeling_esmfold.py_docs.md)

### `esm_reorder`

Occurrences: 2

Context: ...om residue_constants by 1 (0 is padding).         esm_reorder = [vocab_list.index("<pad>")] + [vocab_list.index...

[View in documentation](modeling_esmfold.py_docs.md)

### `esm_s`

Occurrences: 19

Context: ...uration we are using. The sequence representation esm_s is always         # present. The pair embedding e...

[View in documentation](modeling_esmfold.py_docs.md)

### `esm_s_combine`

Occurrences: 4

Context: ..._from_vocab_list(config.vocab_list))         self.esm_s_combine = nn.Parameter(torch.zeros(self.esm_layers + 1)) ...

[View in documentation](modeling_esmfold.py_docs.md)

### `esm_s_mlp`

Occurrences: 2

Context: ..._z = trunk_config.pairwise_state_dim         self.esm_s_mlp = nn.Sequential(             LayerNorm(self.esm_f...

[View in documentation](modeling_esmfold.py_docs.md)

### `esm_z`

Occurrences: 5

Context: ...s is always         # present. The pair embedding esm_z may be present depending on the         # configu...

[View in documentation](modeling_esmfold.py_docs.md)

### `esmfold_config`

Occurrences: 11

Context: ....esm.requires_grad_(False)         if self.config.esmfold_config.fp16_esm:             self.esm.half()          se...

[View in documentation](modeling_esmfold.py_docs.md)

### `evoformer_output_dict`

Occurrences: 9

Context: ...t(config)      def forward(         self,         evoformer_output_dict,         aatype,         mask=None,         _offl...

[View in documentation](modeling_esmfold.py_docs.md)

### `expand_as`

Occurrences: 1

Context: ...    position_ids = torch.arange(L, device=device).expand_as(input_ids)          # === ESM ===         esmaa =...

[View in documentation](modeling_esmfold.py_docs.md)

### `fan_in`

Occurrences: 1

Context: ...            Normal initialization with std=1/sqrt(fan_in) "final": Weights=0, Bias=0                  Over...

[View in documentation](modeling_esmfold.py_docs.md)

### `final_atom_mask`

Occurrences: 2

Context: ...o_atom37(output["positions"][-1], output)         final_atom_mask = output["atom37_atom_exists"]         for i in r...

[View in documentation](modeling_esmfold.py_docs.md)

### `final_atom_positions`

Occurrences: 2

Context: ...k, v in output.items()}         pdbs = []         final_atom_positions = atom14_to_atom37(output["positions"][-1], outpu...

[View in documentation](modeling_esmfold.py_docs.md)

### `first_half_slicer`

Occurrences: 3

Context: ...ve the 3rd quadrant of z into the                 first_half_slicer = empty_slicer(z_cache)                 first_hal...

[View in documentation](modeling_esmfold.py_docs.md)

### `first_inds`

Occurrences: 2

Context: ...: list[int]):     zero_index = -1 * len(inds)     first_inds = list(range(len(tensor.shape[:zero_index])))    ...

[View in documentation](modeling_esmfold.py_docs.md)

### `flash_mask`

Occurrences: 2

Context: ... = 4096,         use_flash: bool = False,         flash_mask: Optional[torch.Tensor] = None,     ) -> torch.Te...

[View in documentation](modeling_esmfold.py_docs.md)

### `flatten_final_dims`

Occurrences: 5

Context: ...k) for k in t.shape)] = t     return result   def flatten_final_dims(t: torch.Tensor, no_dims: int):     return t.resh...

[View in documentation](modeling_esmfold.py_docs.md)

### `flip_z_cache_`

Occurrences: 2

Context: ...end)                 return t[s]              def flip_z_cache_(z_cache, z):                 # "Reorient" the z_c...

[View in documentation](modeling_esmfold.py_docs.md)

### `float_dtype`

Occurrences: 4

Context: ...rn outputs      def _init_residue_constants(self, float_dtype, device):         if not hasattr(self, "default_f...

[View in documentation](modeling_esmfold.py_docs.md)

### `folded_positions`

Occurrences: 1

Context: ...        >>> outputs = model(**inputs)         >>> folded_positions = outputs.positions         ```          """     ...

[View in documentation](modeling_esmfold.py_docs.md)

### `forward`

Occurrences: 24

Context: ...f.bias = nn.Parameter(torch.zeros(c_in))      def forward(self, x):         d = x.dtype         if d is tor...

[View in documentation](modeling_esmfold.py_docs.md)

### `frames_and_literature_positions_to_atom14_pos`

Occurrences: 4

Context: ...pute_predicted_aligned_error,     compute_tm,     frames_and_literature_positions_to_atom14_pos,     make_atom14_masks,     residue_constants,   ...

[View in documentation](modeling_esmfold.py_docs.md)

### `from`

Occurrences: 32

Context: ...tations under the License. import math import sys from collections.abc import Callable, Sequence from da...

[View in documentation](modeling_esmfold.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...ense_tensors(             [                 torch.from_numpy(                     residue_constants.sequence_t...

[View in documentation](modeling_esmfold.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...Folding          >>> model = EsmForProteinFolding.from_pretrained("facebook/esmfold_v1")         >>> tokenizer = Au...

[View in documentation](modeling_esmfold.py_docs.md)

### `functools`

Occurrences: 1

Context: ..., Sequence from dataclasses import dataclass from functools import partial from typing import Optional, Union...

[View in documentation](modeling_esmfold.py_docs.md)

### `g_chunk`

Occurrences: 3

Context: ...tensor(z, i, i + offset, col_dim)                 g_chunk = self.linear_g(self.layer_norm_in(z_chunk_g))   ...

[View in documentation](modeling_esmfold.py_docs.md)

### `g_proj`

Occurrences: 4

Context: ....gated = gated         if gated:             self.g_proj = nn.Linear(embed_dim, embed_dim)             ini...

[View in documentation](modeling_esmfold.py_docs.md)

### `get_autocast_dtype`

Occurrences: 2

Context: ...tocast world     autocast_dtype = (         torch.get_autocast_dtype(device_type)         if hasattr(torch, "get_autoc...

[View in documentation](modeling_esmfold.py_docs.md)

### `get_autocast_gpu_dtype`

Occurrences: 1

Context: ...r(torch, "get_autocast_dtype")         else torch.get_autocast_gpu_dtype()     )     fp16_enabled = autocast_dtype == torc...

[View in documentation](modeling_esmfold.py_docs.md)

### `get_axial_mask`

Occurrences: 1

Context: ...ategoricalMixture(logits, bins=bins).mean()   def get_axial_mask(mask):     """     Helper to convert B x L mask o...

[View in documentation](modeling_esmfold.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...   torsion_angles_to_frames, )   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_esmfold.py_docs.md)

### `get_rot_mats`

Occurrences: 1

Context: ...              Rotation(rot_mats=rigids.get_rots().get_rot_mats(), quats=None),                 rigids.get_trans(...

[View in documentation](modeling_esmfold.py_docs.md)

### `get_rots`

Occurrences: 3

Context: ...= Rigid(                 Rotation(rot_mats=rigids.get_rots().get_rot_mats(), quats=None),                 ri...

[View in documentation](modeling_esmfold.py_docs.md)

### `get_trans`

Occurrences: 1

Context: ...t_rot_mats(), quats=None),                 rigids.get_trans(),             )              backb_to_global = b...

[View in documentation](modeling_esmfold.py_docs.md)

### `group_idx`

Occurrences: 4

Context: ...ater         # self.default_frames         # self.group_idx         # self.atom_mask         # self.lit_posit...

[View in documentation](modeling_esmfold.py_docs.md)

### `half_n`

Occurrences: 14

Context: ...not None:             n = a.shape[-1]             half_n = n // 2 + n % 2             row_dim = -3        ...

[View in documentation](modeling_esmfold.py_docs.md)

### `head_weights`

Occurrences: 7

Context: ...541324854612918             init.constant_(module.head_weights, softplus_inverse_1)         elif isinstance(modu...

[View in documentation](modeling_esmfold.py_docs.md)

### `head_width`

Occurrences: 5

Context: ...le):     def __init__(self, embed_dim, num_heads, head_width, gated=False):         super().__init__()        ...

[View in documentation](modeling_esmfold.py_docs.md)

### `hidden_dim`

Occurrences: 3

Context: ...im         c_z = config.pairwise_dim         self.hidden_dim = config.ipa_dim         self.num_heads = config....

[View in documentation](modeling_esmfold.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ....esm.half()          self.esm_feats = self.config.hidden_size         self.esm_attns = self.config.num_hidden_l...

[View in documentation](modeling_esmfold.py_docs.md)

### `hidden_states`

Occurrences: 1

Context: ...tion_mask=esmaa != 1, output_hidden_states=True)["hidden_states"]         esm_s = torch.stack(esm_hidden_states, ...

[View in documentation](modeling_esmfold.py_docs.md)

### `i_range`

Occurrences: 4

Context: ...n the middle to address that problem.             i_range = list(range(0, half_n, inplace_chunk_size))     ...

[View in documentation](modeling_esmfold.py_docs.md)

### `in_dim`

Occurrences: 3

Context: ...     """      def __init__(         self,         in_dim: int,         out_dim: int,         bias: bool = ...

[View in documentation](modeling_esmfold.py_docs.md)

### `infer`

Occurrences: 3

Context: ..., new_esmaa, target      @torch.no_grad()     def infer(         self,         seqs: Union[str, list[str]...

[View in documentation](modeling_esmfold.py_docs.md)

### `infer_pdb`

Occurrences: 1

Context: ...append(to_pdb(pred))         return pdbs      def infer_pdb(self, seqs, *args, **kwargs) -> str:         """R...

[View in documentation](modeling_esmfold.py_docs.md)

### `infer_pdbs`

Occurrences: 1

Context: ...    return self.output_to_pdb(output)[0]      def infer_pdbs(self, seqs: list[str], *args, **kwargs) -> list[s...

[View in documentation](modeling_esmfold.py_docs.md)

### `init_fn`

Occurrences: 7

Context: ...ol = True,         init: str = "default",         init_fn: Optional[Callable[[torch.Tensor, torch.Tensor], ...

[View in documentation](modeling_esmfold.py_docs.md)

### `initial_offsets`

Occurrences: 2

Context: ...range(0, half_n, inplace_chunk_size))             initial_offsets = [i_2 - i_1 for i_1, i_2 in zip(i_range, i_range...

[View in documentation](modeling_esmfold.py_docs.md)

### `initialization`

Occurrences: 9

Context: ...n from torch.nn import LayerNorm  from ... import initialization as init from ...integrations.deepspeed import is_...

[View in documentation](modeling_esmfold.py_docs.md)

### `inner_dim`

Occurrences: 7

Context: ...dule):     def __init__(self, sequence_state_dim, inner_dim, pairwise_state_dim):         super().__init__() ...

[View in documentation](modeling_esmfold.py_docs.md)

### `inplace_chunk_size`

Occurrences: 14

Context: ...     mask: Optional[torch.Tensor] = None,         inplace_chunk_size: Optional[int] = None,         with_add: bool = T...

[View in documentation](modeling_esmfold.py_docs.md)

### `inplace_safe`

Occurrences: 7

Context: ...l = False,         use_lma: bool = False,         inplace_safe: bool = False,     ) -> torch.Tensor:         "tr...

[View in documentation](modeling_esmfold.py_docs.md)

### `input_ids`

Occurrences: 4

Context: ..._docstring     def forward(         self,         input_ids: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modeling_esmfold.py_docs.md)

### `invert_apply`

Occurrences: 1

Context: ..., (2, 0, 3, 1))         o_pt = r[..., None, None].invert_apply(o_pt)          # [*, N_res, H * P_v]         o_pt...

[View in documentation](modeling_esmfold.py_docs.md)

### `ipa_dim`

Occurrences: 3

Context: ...fig.pairwise_dim         self.hidden_dim = config.ipa_dim         self.num_heads = config.num_heads_ipa    ...

[View in documentation](modeling_esmfold.py_docs.md)

### `ipa_dropout`

Occurrences: 2

Context: ...FoldInvariantPointAttention(config)          self.ipa_dropout = nn.Dropout(config.dropout_rate)         self.la...

[View in documentation](modeling_esmfold.py_docs.md)

### `is_autocast_enabled`

Occurrences: 1

Context: ...float16     fp16_enabled = fp16_enabled and torch.is_autocast_enabled()      return fp16_enabled   def is_deepspeed_ini...

[View in documentation](modeling_esmfold.py_docs.md)

### `is_deepspeed_available`

Occurrences: 2

Context: ...ion as init from ...integrations.deepspeed import is_deepspeed_available from ...modeling_outputs import ModelOutput from ...

[View in documentation](modeling_esmfold.py_docs.md)

### `is_deepspeed_initialized`

Occurrences: 3

Context: ...autocast_enabled()      return fp16_enabled   def is_deepspeed_initialized():     if is_deepspeed_available():         retur...

[View in documentation](modeling_esmfold.py_docs.md)

### `is_fp16_enabled`

Occurrences: 3

Context: ...d_error: Optional[torch.FloatTensor] = None   def is_fp16_enabled(device_type):     # Autocast world     autocast_d...

[View in documentation](modeling_esmfold.py_docs.md)

### `is_initialized`

Occurrences: 1

Context: ...peed versions.             return deepspeed.utils.is_initialized()         except Exception:             return Fa...

[View in documentation](modeling_esmfold.py_docs.md)

### `k_pts`

Occurrences: 2

Context: ... 3))          # [*, N_res, H, P_q/P_v, 3]         k_pts, v_pts = torch.split(kv_pts, [self.num_qk_points,...

[View in documentation](modeling_esmfold.py_docs.md)

### `kaiming_normal_`

Occurrences: 1

Context: ...module.init == "normal":                     init.kaiming_normal_(module.weight, nonlinearity="linear")            ...

[View in documentation](modeling_esmfold.py_docs.md)

### `kv_pts`

Occurrences: 12

Context: ...        # [*, N_res, H * (P_q + P_v) * 3]         kv_pts = self.linear_kv_points(s)          # [*, N_res, ...

[View in documentation](modeling_esmfold.py_docs.md)

### `kv_x`

Occurrences: 8

Context: ...oid()      def _prep_qkv(self, q_x: torch.Tensor, kv_x: torch.Tensor) -> tuple[torch.Tensor, torch.Tenso...

[View in documentation](modeling_esmfold.py_docs.md)

### `layer_norm`

Occurrences: 6

Context: ...abled=False):                 out = nn.functional.layer_norm(x, self.c_in, self.weight.to(dtype=d), self.bias....

[View in documentation](modeling_esmfold.py_docs.md)

### `layer_norm_in`

Occurrences: 4

Context: ...r(c_hidden, c_hidden, init="final")          self.layer_norm_in = LayerNorm(c_hidden)         self.layer_norm_out...

[View in documentation](modeling_esmfold.py_docs.md)

### `layer_norm_ipa`

Occurrences: 2

Context: ...ut = nn.Dropout(config.dropout_rate)         self.layer_norm_ipa = LayerNorm(config.sequence_dim)          self.tr...

[View in documentation](modeling_esmfold.py_docs.md)

### `layer_norm_out`

Occurrences: 4

Context: ....layer_norm_in = LayerNorm(c_hidden)         self.layer_norm_out = LayerNorm(c_hidden)          self.sigmoid = nn....

[View in documentation](modeling_esmfold.py_docs.md)

### `layer_norm_s`

Occurrences: 2

Context: ...m_mask         # self.lit_positions          self.layer_norm_s = LayerNorm(config.sequence_dim)         self.lay...

[View in documentation](modeling_esmfold.py_docs.md)

### `layer_norm_z`

Occurrences: 2

Context: ...m_s = LayerNorm(config.sequence_dim)         self.layer_norm_z = LayerNorm(config.pairwise_dim)          self.li...

[View in documentation](modeling_esmfold.py_docs.md)

### `lddt_bins`

Occurrences: 4

Context: ... nn.Linear(c_s, self.n_tokens_embed)         self.lddt_bins = 50         structure_module_config = trunk_conf...

[View in documentation](modeling_esmfold.py_docs.md)

### `lddt_head`

Occurrences: 8

Context: ...ence of integers from 0 to `sequence_length`.     lddt_head (`torch.FloatTensor`):         Raw outputs from t...

[View in documentation](modeling_esmfold.py_docs.md)

### `lddt_head_hid_dim`

Occurrences: 4

Context: ...e_config.sequence_dim, self.config.esmfold_config.lddt_head_hid_dim),             nn.Linear(self.config.esmfold_confi...

[View in documentation](modeling_esmfold.py_docs.md)

### `linear_a_g`

Occurrences: 4

Context: ... = EsmFoldLinear(c_hidden, c_hidden)         self.linear_a_g = EsmFoldLinear(c_hidden, c_hidden, init="gating"...

[View in documentation](modeling_esmfold.py_docs.md)

### `linear_a_p`

Occurrences: 3

Context: ...         self._outgoing = _outgoing          self.linear_a_p = EsmFoldLinear(c_hidden, c_hidden)         self....

[View in documentation](modeling_esmfold.py_docs.md)

### `linear_b`

Occurrences: 2

Context: ...v_points = EsmFoldLinear(c_s, hpkv)          self.linear_b = EsmFoldLinear(c_z, config.num_heads_ipa)       ...

[View in documentation](modeling_esmfold.py_docs.md)

### `linear_b_g`

Occurrences: 4

Context: ... = EsmFoldLinear(c_hidden, c_hidden)         self.linear_b_g = EsmFoldLinear(c_hidden, c_hidden, init="gating"...

[View in documentation](modeling_esmfold.py_docs.md)

### `linear_b_p`

Occurrences: 3

Context: ...r(c_hidden, c_hidden, init="gating")         self.linear_b_p = EsmFoldLinear(c_hidden, c_hidden)         self....

[View in documentation](modeling_esmfold.py_docs.md)

### `linear_g`

Occurrences: 13

Context: ...f.no_heads, self.c_q, init="final")          self.linear_g = None         if self.gating:             self.l...

[View in documentation](modeling_esmfold.py_docs.md)

### `linear_in`

Occurrences: 4

Context: ...it__()         self.config = config          self.linear_in = EsmFoldLinear(config.sequence_dim, config.resne...

[View in documentation](modeling_esmfold.py_docs.md)

### `linear_initial`

Occurrences: 2

Context: ...fig.sequence_dim, config.resnet_dim)         self.linear_initial = EsmFoldLinear(config.sequence_dim, config.resne...

[View in documentation](modeling_esmfold.py_docs.md)

### `linear_k`

Occurrences: 2

Context: ...no_heads, bias=False, init="glorot")         self.linear_k = EsmFoldLinear(self.c_k, self.c_hidden * self.no...

[View in documentation](modeling_esmfold.py_docs.md)

### `linear_kv`

Occurrences: 2

Context: ...lf.linear_q = EsmFoldLinear(c_s, hc)         self.linear_kv = EsmFoldLinear(c_s, 2 * hc)          hpq = confi...

[View in documentation](modeling_esmfold.py_docs.md)

### `linear_kv_points`

Occurrences: 2

Context: ...qk_points + config.num_v_points) * 3         self.linear_kv_points = EsmFoldLinear(c_s, hpkv)          self.linear_b...

[View in documentation](modeling_esmfold.py_docs.md)

### `linear_o`

Occurrences: 6

Context: ...no_heads, bias=False, init="glorot")         self.linear_o = EsmFoldLinear(self.c_hidden * self.no_heads, se...

[View in documentation](modeling_esmfold.py_docs.md)

### `linear_out`

Occurrences: 4

Context: ...          self.layers.append(layer)          self.linear_out = EsmFoldLinear(config.resnet_dim, config.num_ang...

[View in documentation](modeling_esmfold.py_docs.md)

### `linear_p`

Occurrences: 3

Context: ...       linear_g = self.linear_a_g                 linear_p = self.linear_a_p             else:              ...

[View in documentation](modeling_esmfold.py_docs.md)

### `linear_q`

Occurrences: 4

Context: ... but the overall channel dimension.          self.linear_q = EsmFoldLinear(self.c_q, self.c_hidden * self.no...

[View in documentation](modeling_esmfold.py_docs.md)

### `linear_q_points`

Occurrences: 2

Context: ...heads_ipa * config.num_qk_points * 3         self.linear_q_points = EsmFoldLinear(c_s, hpq)          hpkv = config....

[View in documentation](modeling_esmfold.py_docs.md)

### `linear_v`

Occurrences: 2

Context: ...no_heads, bias=False, init="glorot")         self.linear_v = EsmFoldLinear(self.c_v, self.c_hidden * self.no...

[View in documentation](modeling_esmfold.py_docs.md)

### `linear_z`

Occurrences: 8

Context: ...r(c_hidden, c_hidden, init="gating")         self.linear_z = EsmFoldLinear(c_hidden, c_hidden, init="final")...

[View in documentation](modeling_esmfold.py_docs.md)

### `lit_positions`

Occurrences: 4

Context: ...group_idx         # self.atom_mask         # self.lit_positions          self.layer_norm_s = LayerNorm(config.seq...

[View in documentation](modeling_esmfold.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ... nn.Linear(c_z, self.distogram_bins)         self.lm_head = nn.Linear(c_s, self.n_tokens_embed)         sel...

[View in documentation](modeling_esmfold.py_docs.md)

### `lm_logits`

Occurrences: 5

Context: ... distogram used to compute residue distances.     lm_logits (`torch.FloatTensor`):         Logits output by t...

[View in documentation](modeling_esmfold.py_docs.md)

### `lma_kv_chunk_size`

Occurrences: 4

Context: ...se,         lma_q_chunk_size: int = 1024,         lma_kv_chunk_size: int = 4096,         use_flash: bool = False,    ...

[View in documentation](modeling_esmfold.py_docs.md)

### `lma_q_chunk_size`

Occurrences: 4

Context: ...l = False,         use_lma: bool = False,         lma_q_chunk_size: int = 1024,         lma_kv_chunk_size: int = 409...

[View in documentation](modeling_esmfold.py_docs.md)

### `log_prob`

Occurrences: 1

Context: ...self.v_bins = (bins[:-1] + bins[1:]) / 2      def log_prob(self, true):         # Shapes are:         #     ...

[View in documentation](modeling_esmfold.py_docs.md)

### `log_softmax`

Occurrences: 1

Context: ...ndim]).abs().argmin(-1)         nll = self.logits.log_softmax(-1)         return torch.take_along_dim(nll, true...

[View in documentation](modeling_esmfold.py_docs.md)

### `map_unknown_to_x`

Occurrences: 1

Context: ...nts.restype_order_with_x,                         map_unknown_to_x=True,                     )                 )    ...

[View in documentation](modeling_esmfold.py_docs.md)

### `mask_bias`

Occurrences: 2

Context: ....layer_norm(x)          # [*, I, 1, 1, J]         mask_bias = (self.inf * (mask - 1))[..., :, None, None, :] ...

[View in documentation](modeling_esmfold.py_docs.md)

### `mask_chunk`

Occurrences: 2

Context: ...or(z, i, i + offset, b_chunk_dim)                 mask_chunk = slice_tensor(mask, i, i + offset, b_chunk_dim) ...

[View in documentation](modeling_esmfold.py_docs.md)

### `mask_idx`

Occurrences: 2

Context: ...lf.unk_idx = self.n_tokens_embed - 2         self.mask_idx = self.n_tokens_embed - 1         self.esm_dict_c...

[View in documentation](modeling_esmfold.py_docs.md)

### `masked_aa`

Occurrences: 3

Context: ...      if masking_pattern is not None:             masked_aa, esmaa, mlm_targets = self.bert_mask(aa, esmaa, a...

[View in documentation](modeling_esmfold.py_docs.md)

### `masked_fill`

Occurrences: 2

Context: ...     mask = mask[:, None, None]             a = a.masked_fill(mask == False, -np.inf)  # noqa: E712          a ...

[View in documentation](modeling_esmfold.py_docs.md)

### `masking_pattern`

Occurrences: 4

Context: ...ition_ids: Optional[torch.Tensor] = None,         masking_pattern: Optional[torch.Tensor] = None,         num_recyc...

[View in documentation](modeling_esmfold.py_docs.md)

### `math`

Occurrences: 7

Context: ...sions and # limitations under the License. import math import sys from collections.abc import Callable, ...

[View in documentation](modeling_esmfold.py_docs.md)

### `max_bin`

Occurrences: 4

Context: ... @staticmethod     def distogram(coords, min_bin, max_bin, num_bins):         # Coords are [... L x 3 x 3],...

[View in documentation](modeling_esmfold.py_docs.md)

### `max_i`

Occurrences: 2

Context: ...tack + pads them into a single tensor of:     (N, max_i=1,N { d_i1 }, ..., max_i=1,N {diK})     """     i...

[View in documentation](modeling_esmfold.py_docs.md)

### `max_predicted_aligned_error`

Occurrences: 2

Context: ... the model's prediction and the ground truth.     max_predicted_aligned_error (`torch.FloatTensor`):         Per-sample maximum...

[View in documentation](modeling_esmfold.py_docs.md)

### `max_recycles`

Occurrences: 2

Context: ...es is None:             no_recycles = self.config.max_recycles         else:             if no_recycles < 0:    ...

[View in documentation](modeling_esmfold.py_docs.md)

### `max_shape`

Occurrences: 2

Context: ... x in samples})  # assumes all on same device     max_shape = [max(lst) for lst in zip(*[x.shape for x in sam...

[View in documentation](modeling_esmfold.py_docs.md)

### `mean`

Occurrences: 3

Context: ...index.unsqueeze(-1), dim=-1).squeeze(-1)      def mean(self):         return (self.logits.softmax(-1) @ ...

[View in documentation](modeling_esmfold.py_docs.md)

### `mha_inputs`

Occurrences: 2

Context: ...rch.Tensor:         "triangle! triangle!"         mha_inputs = {             "q_x": x,             "kv_x": x, ...

[View in documentation](modeling_esmfold.py_docs.md)

### `min_bin`

Occurrences: 2

Context: ...ture      @staticmethod     def distogram(coords, min_bin, max_bin, num_bins):         # Coords are [... L ...

[View in documentation](modeling_esmfold.py_docs.md)

### `mlm_targets`

Occurrences: 5

Context: ...attern is not None:             masked_aa, esmaa, mlm_targets = self.bert_mask(aa, esmaa, attention_mask, maski...

[View in documentation](modeling_esmfold.py_docs.md)

### `mlp_pair`

Occurrences: 4

Context: ..._seq.mlp[-2].bias)             init.zeros_(module.mlp_pair.mlp[-2].weight)             init.zeros_(module.ml...

[View in documentation](modeling_esmfold.py_docs.md)

### `mlp_seq`

Occurrences: 4

Context: ...ntion.o_proj.bias)             init.zeros_(module.mlp_seq.mlp[-2].weight)             init.zeros_(module.ml...

[View in documentation](modeling_esmfold.py_docs.md)

### `modeling_esm`

Occurrences: 1

Context: ...anagers,     auto_docstring,     logging, ) from .modeling_esm import EsmModel, EsmPreTrainedModel from .openfol...

[View in documentation](modeling_esmfold.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...s.deepspeed import is_deepspeed_available from ...modeling_outputs import ModelOutput from ...utils import (     Con...

[View in documentation](modeling_esmfold.py_docs.md)

### `n_tokens_embed`

Occurrences: 5

Context: ... is unknown residues, N + 1 is mask.         self.n_tokens_embed = residue_constants.restype_num + 3         self....

[View in documentation](modeling_esmfold.py_docs.md)

### `need_transpose`

Occurrences: 3

Context: ...on(pair, mask, a=True, chunked=True):             need_transpose = self._outgoing ^ a             if not chunked: ...

[View in documentation](modeling_esmfold.py_docs.md)

### `new_aa`

Occurrences: 3

Context: ...ert_mask(self, aa, esmaa, mask, pattern):         new_aa = aa.clone()         target = aa.clone()         ...

[View in documentation](modeling_esmfold.py_docs.md)

### `new_dict`

Occurrences: 4

Context: ...ict_multimap(fn, dicts):     first = dicts[0]     new_dict = {}     for k, v in first.items():         all_v...

[View in documentation](modeling_esmfold.py_docs.md)

### `new_esmaa`

Occurrences: 3

Context: ... = aa.clone()         target = aa.clone()         new_esmaa = esmaa.clone()         new_aa[pattern == 1] = se...

[View in documentation](modeling_esmfold.py_docs.md)

### `new_full`

Occurrences: 2

Context: ...ls_idx, self.esm_dict_eos_idx         bos = esmaa.new_full((B, 1), bosi)         eos = esmaa.new_full((B, 1)...

[View in documentation](modeling_esmfold.py_docs.md)

### `new_ones`

Occurrences: 6

Context: ...one:             # [*, I, J]             mask = x.new_ones(                 x.shape[:-1],             )     ...

[View in documentation](modeling_esmfold.py_docs.md)

### `new_zeros`

Occurrences: 3

Context: ...(c,) + pair.shape[-3:-1]                 p = pair.new_zeros(out_shape)                 for i in range(0, pair...

[View in documentation](modeling_esmfold.py_docs.md)

### `no_angles`

Occurrences: 3

Context: ... StructureModule         Returns:             [*, no_angles, 2] predicted angles         """         # NOTE: ...

[View in documentation](modeling_esmfold.py_docs.md)

### `no_batch_dims`

Occurrences: 1

Context: ...s,             chunk_size=chunk_size,             no_batch_dims=len(x.shape[:-2]),             _out=x if inplace_...

[View in documentation](modeling_esmfold.py_docs.md)

### `no_bins`

Occurrences: 2

Context: ...cture["ptm"] = compute_tm(ptm_logits, max_bin=31, no_bins=self.distogram_bins)         structure.update(com...

[View in documentation](modeling_esmfold.py_docs.md)

### `no_dims`

Occurrences: 2

Context: ... result   def flatten_final_dims(t: torch.Tensor, no_dims: int):     return t.reshape(t.shape[:-no_dims] + ...

[View in documentation](modeling_esmfold.py_docs.md)

### `no_grad`

Occurrences: 5

Context: ...as=bias)          if bias:             with torch.no_grad():                 self.bias.fill_(0)         sel...

[View in documentation](modeling_esmfold.py_docs.md)

### `no_heads`

Occurrences: 19

Context: ...         c_v: int,         c_hidden: int,         no_heads: int,         gating: bool = True,     ):        ...

[View in documentation](modeling_esmfold.py_docs.md)

### `no_recycles`

Occurrences: 8

Context: ...lf, seq_feats, pair_feats, true_aa, residx, mask, no_recycles):         """         Inputs:           seq_feats...

[View in documentation](modeling_esmfold.py_docs.md)

### `norm_denom`

Occurrences: 2

Context: ...1] + (-1, 2))          unnormalized_s = s         norm_denom = torch.sqrt(             torch.clamp(           ...

[View in documentation](modeling_esmfold.py_docs.md)

### `num_angles`

Occurrences: 1

Context: ...ear_out = EsmFoldLinear(config.resnet_dim, config.num_angles * 2)          self.relu = nn.ReLU()      def forw...

[View in documentation](modeling_esmfold.py_docs.md)

### `num_atoms_per_residue`

Occurrences: 1

Context: ...  Output:           predicted_structure: B x L x (num_atoms_per_residue * 3) tensor wrapped in a Coordinates object      ...

[View in documentation](modeling_esmfold.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...tns = self.config.num_hidden_layers * self.config.num_attention_heads         self.esm_layers = self.config.num_hidden_...

[View in documentation](modeling_esmfold.py_docs.md)

### `num_bins`

Occurrences: 2

Context: ...ethod     def distogram(coords, min_bin, max_bin, num_bins):         # Coords are [... L x 3 x 3], where it'...

[View in documentation](modeling_esmfold.py_docs.md)

### `num_blocks`

Occurrences: 2

Context: ...  outputs = []         for i in range(self.config.num_blocks):             # [*, N, C_s]             s = s + s...

[View in documentation](modeling_esmfold.py_docs.md)

### `num_heads`

Occurrences: 15

Context: ...ion(nn.Module):     def __init__(self, embed_dim, num_heads, head_width, gated=False):         super().__init...

[View in documentation](modeling_esmfold.py_docs.md)

### `num_heads_ipa`

Occurrences: 7

Context: ... = config.ipa_dim         self.num_heads = config.num_heads_ipa         self.num_qk_points = config.num_qk_points...

[View in documentation](modeling_esmfold.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ....hidden_size         self.esm_attns = self.config.num_hidden_layers * self.config.num_attention_heads         self.es...

[View in documentation](modeling_esmfold.py_docs.md)

### `num_qk_points`

Occurrences: 7

Context: ...elf.num_heads = config.num_heads_ipa         self.num_qk_points = config.num_qk_points         self.num_v_points ...

[View in documentation](modeling_esmfold.py_docs.md)

### `num_recycles`

Occurrences: 5

Context: ...g_pattern: Optional[torch.Tensor] = None,         num_recycles: Optional[int] = None,         output_hidden_stat...

[View in documentation](modeling_esmfold.py_docs.md)

### `num_resnet_blocks`

Occurrences: 1

Context: ...s = nn.ModuleList()         for _ in range(config.num_resnet_blocks):             layer = EsmFoldAngleResnetBlock(con...

[View in documentation](modeling_esmfold.py_docs.md)

### `num_transition_layers`

Occurrences: 1

Context: ...s = nn.ModuleList()         for _ in range(config.num_transition_layers):             l = EsmFoldStructureModuleTransitio...

[View in documentation](modeling_esmfold.py_docs.md)

### `num_v_points`

Occurrences: 5

Context: ...num_qk_points = config.num_qk_points         self.num_v_points = config.num_v_points          # These linear lay...

[View in documentation](modeling_esmfold.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...artial from typing import Optional, Union  import numpy as np import torch import torch.nn as nn from tor...

[View in documentation](modeling_esmfold.py_docs.md)

### `o_pair`

Occurrences: 4

Context: ..._pt.device)          # [*, N_res, H, C_z]         o_pair = torch.matmul(a.transpose(-2, -3), z[0].to(dtype...

[View in documentation](modeling_esmfold.py_docs.md)

### `o_proj`

Occurrences: 10

Context: ...              init.zeros_(module.sequence_to_pair.o_proj.weight)             init.zeros_(module.sequence_t...

[View in documentation](modeling_esmfold.py_docs.md)

### `o_pt`

Occurrences: 11

Context: ...ms(o, 2)          # [*, H, 3, N_res, P_v]         o_pt = torch.sum(             (a[..., None, :, :, None...

[View in documentation](modeling_esmfold.py_docs.md)

### `o_pt_norm`

Occurrences: 2

Context: ...pply(o_pt)          # [*, N_res, H * P_v]         o_pt_norm = flatten_final_dims(torch.sqrt(torch.sum(o_pt**2...

[View in documentation](modeling_esmfold.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ..._mask is None:             attention_mask = torch.ones_like(aa, device=device)         if position_ids is Non...

[View in documentation](modeling_esmfold.py_docs.md)

### `openfold_utils`

Occurrences: 1

Context: ...ing_esm import EsmModel, EsmPreTrainedModel from .openfold_utils import (     OFProtein,     Rigid,     Rotation, ...

[View in documentation](modeling_esmfold.py_docs.md)

### `out_dim`

Occurrences: 3

Context: ...nit__(         self,         in_dim: int,         out_dim: int,         bias: bool = True,         init: st...

[View in documentation](modeling_esmfold.py_docs.md)

### `out_shape`

Occurrences: 2

Context: ...      c = linear_g.bias.shape[-1]                 out_shape = pair.shape[:-3] + (c,) + pair.shape[-3:-1]     ...

[View in documentation](modeling_esmfold.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ...      num_recycles: Optional[int] = None,         output_hidden_states: Optional[bool] = False,     ) -> EsmForProteinFo...

[View in documentation](modeling_esmfold.py_docs.md)

### `output_to_pdb`

Occurrences: 3

Context: ...osition_ids,         )      @staticmethod     def output_to_pdb(output: dict) -> list[str]:         """Returns th...

[View in documentation](modeling_esmfold.py_docs.md)

### `pad_idx`

Occurrences: 1

Context: ... = residue_constants.restype_num + 3         self.pad_idx = 0         self.unk_idx = self.n_tokens_embed - ...

[View in documentation](modeling_esmfold.py_docs.md)

### `pad_v`

Occurrences: 2

Context: ...ollate_dense_tensors(samples: list[torch.Tensor], pad_v: float = 0) -> torch.Tensor:     """     Takes a ...

[View in documentation](modeling_esmfold.py_docs.md)

### `padding_idx`

Occurrences: 1

Context: ...mbedding = nn.Embedding(self.n_tokens_embed, c_s, padding_idx=0)          self.trunk = EsmFoldingTrunk(trunk_co...

[View in documentation](modeling_esmfold.py_docs.md)

### `pair_chunk`

Occurrences: 7

Context: ...ape[-3], inplace_chunk_size):                     pair_chunk = pair[..., i : i + inplace_chunk_size, :, :]    ...

[View in documentation](modeling_esmfold.py_docs.md)

### `pair_feats`

Occurrences: 3

Context: ...ze = chunk_size      def forward(self, seq_feats, pair_feats, true_aa, residx, mask, no_recycles):         """...

[View in documentation](modeling_esmfold.py_docs.md)

### `pair_to_sequence`

Occurrences: 3

Context: ..._pair.o_proj.bias)             init.zeros_(module.pair_to_sequence.linear.weight)             init.zeros_(module.seq...

[View in documentation](modeling_esmfold.py_docs.md)

### `pairwise_bias`

Occurrences: 3

Context: ...L x pairwise_state_dim          Output:           pairwise_bias: B x L x L x num_heads         """         assert...

[View in documentation](modeling_esmfold.py_docs.md)

### `pairwise_dim`

Occurrences: 3

Context: ...   c_s = config.sequence_dim         c_z = config.pairwise_dim         self.hidden_dim = config.ipa_dim         ...

[View in documentation](modeling_esmfold.py_docs.md)

### `pairwise_head_width`

Occurrences: 3

Context: ...pairwise_num_heads = pairwise_state_dim // config.pairwise_head_width          self.layernorm_1 = nn.LayerNorm(sequence...

[View in documentation](modeling_esmfold.py_docs.md)

### `pairwise_num_heads`

Occurrences: 3

Context: ...e_state_dim // config.sequence_head_width         pairwise_num_heads = pairwise_state_dim // config.pairwise_head_widt...

[View in documentation](modeling_esmfold.py_docs.md)

### `pairwise_positional_embedding`

Occurrences: 2

Context: ...    c_z = config.pairwise_state_dim          self.pairwise_positional_embedding = EsmFoldRelativePosition(config)          self.b...

[View in documentation](modeling_esmfold.py_docs.md)

### `pairwise_state`

Occurrences: 40

Context: ...L x sequence_state_dim          Output:           pairwise_state: B x L x L x pairwise_state_dim          Intermed...

[View in documentation](modeling_esmfold.py_docs.md)

### `pairwise_state_dim`

Occurrences: 31

Context: ...     super().__init__()         c_hidden = config.pairwise_state_dim         self._outgoing = _outgoing          self....

[View in documentation](modeling_esmfold.py_docs.md)

### `partial`

Occurrences: 2

Context: ...ataclasses import dataclass from functools import partial from typing import Optional, Union  import numpy ...

[View in documentation](modeling_esmfold.py_docs.md)

### `permute_final_dims`

Occurrences: 18

Context: ...eturn t.reshape(t.shape[:-no_dims] + (-1,))   def permute_final_dims(tensor: torch.Tensor, inds: list[int]):     zero_...

[View in documentation](modeling_esmfold.py_docs.md)

### `position_bins`

Occurrences: 1

Context: ...    super().__init__()         self.bins = config.position_bins          # Note an additional offset is used so t...

[View in documentation](modeling_esmfold.py_docs.md)

### `position_ids`

Occurrences: 14

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.Tensor] = None,         masking_p...

[View in documentation](modeling_esmfold.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...im, 37 * self.lddt_bins),         )          self.post_init()      @staticmethod     def _af2_to_esm_from_voc...

[View in documentation](modeling_esmfold.py_docs.md)

### `pred_pos`

Occurrences: 2

Context: ...             aa = output["aatype"][i]             pred_pos = final_atom_positions[i]             mask = fina...

[View in documentation](modeling_esmfold.py_docs.md)

### `pred_xyz`

Occurrences: 2

Context: ...mes(backb_to_global, angles, aatype)              pred_xyz = self.frames_and_literature_positions_to_atom14_...

[View in documentation](modeling_esmfold.py_docs.md)

### `predicted_aligned_error`

Occurrences: 2

Context: ... confidence scores for the aligned structure.     predicted_aligned_error (`torch.FloatTensor`):         Predicted error be...

[View in documentation](modeling_esmfold.py_docs.md)

### `predicted_structure`

Occurrences: 1

Context: ...icating valid residues          Output:           predicted_structure: B x L x (num_atoms_per_residue * 3) tensor wrapp...

[View in documentation](modeling_esmfold.py_docs.md)

### `pt_att`

Occurrences: 13

Context: ...)          # [*, N_res, N_res, H, P_q, 3]         pt_att = q_pts.unsqueeze(-4) - k_pts.unsqueeze(-5)      ...

[View in documentation](modeling_esmfold.py_docs.md)

### `ptm_head`

Occurrences: 2

Context: ... nn.Linear(c_z, self.distogram_bins)         self.ptm_head = nn.Linear(c_z, self.distogram_bins)         sel...

[View in documentation](modeling_esmfold.py_docs.md)

### `ptm_logits`

Occurrences: 7

Context: ...or where the protein structure is disordered.     ptm_logits (`torch.FloatTensor`):         Raw logits used fo...

[View in documentation](modeling_esmfold.py_docs.md)

### `q_pts`

Occurrences: 12

Context: ...im=-1)          # [*, N_res, H * P_q * 3]         q_pts = self.linear_q_points(s)          # This is kind...

[View in documentation](modeling_esmfold.py_docs.md)

### `recycle_bins`

Occurrences: 6

Context: ...for _ in range(config.num_blocks)])          self.recycle_bins = 15         self.recycle_s_norm = nn.LayerNorm(c...

[View in documentation](modeling_esmfold.py_docs.md)

### `recycle_disto`

Occurrences: 3

Context: ...f.recycle_z_norm = nn.LayerNorm(c_z)         self.recycle_disto = nn.Embedding(self.recycle_bins, c_z)         se...

[View in documentation](modeling_esmfold.py_docs.md)

### `recycle_idx`

Occurrences: 2

Context: ...], device=device, dtype=torch.int64)          for recycle_idx in range(no_recycles):             with ContextMa...

[View in documentation](modeling_esmfold.py_docs.md)

### `recycle_s`

Occurrences: 5

Context: ...          s_s = s_s_0         s_z = s_z_0         recycle_s = torch.zeros_like(s_s)         recycle_z = torch...

[View in documentation](modeling_esmfold.py_docs.md)

### `recycle_s_norm`

Occurrences: 2

Context: ...s)])          self.recycle_bins = 15         self.recycle_s_norm = nn.LayerNorm(c_s)         self.recycle_z_norm =...

[View in documentation](modeling_esmfold.py_docs.md)

### `recycle_z`

Occurrences: 6

Context: ...        recycle_s = torch.zeros_like(s_s)         recycle_z = torch.zeros_like(s_z)         recycle_bins = to...

[View in documentation](modeling_esmfold.py_docs.md)

### `recycle_z_norm`

Occurrences: 2

Context: ...f.recycle_s_norm = nn.LayerNorm(c_s)         self.recycle_z_norm = nn.LayerNorm(c_z)         self.recycle_disto = ...

[View in documentation](modeling_esmfold.py_docs.md)

### `register_buffer`

Occurrences: 5

Context: ...hasattr(self, "default_frames"):             self.register_buffer(                 "default_frames",               ...

[View in documentation](modeling_esmfold.py_docs.md)

### `requires_grad`

Occurrences: 4

Context: ...               device=device,                     requires_grad=False,                 ),                 persist...

[View in documentation](modeling_esmfold.py_docs.md)

### `requires_grad_`

Occurrences: 1

Context: ...onfig, add_pooling_layer=False)          self.esm.requires_grad_(False)         if self.config.esmfold_config.fp16...

[View in documentation](modeling_esmfold.py_docs.md)

### `rescale_factor`

Occurrences: 2

Context: ...       init.ones_(self.g_proj.bias)          self.rescale_factor = self.head_width**-0.5          init.zeros_(self...

[View in documentation](modeling_esmfold.py_docs.md)

### `residue_constants`

Occurrences: 10

Context: ...sitions_to_atom14_pos,     make_atom14_masks,     residue_constants,     to_pdb,     torsion_angles_to_frames, )   lo...

[View in documentation](modeling_esmfold.py_docs.md)

### `residue_index`

Occurrences: 16

Context: ...ach atom exists in the atom37 representation.     residue_index (`torch.FloatTensor`):         The index of each ...

[View in documentation](modeling_esmfold.py_docs.md)

### `resnet_dim`

Occurrences: 7

Context: ..._()          self.linear_1 = EsmFoldLinear(config.resnet_dim, config.resnet_dim, init="relu")         self.lin...

[View in documentation](modeling_esmfold.py_docs.md)

### `restype_num`

Occurrences: 1

Context: ....         self.n_tokens_embed = residue_constants.restype_num + 3         self.pad_idx = 0         self.unk_idx...

[View in documentation](modeling_esmfold.py_docs.md)

### `restype_order_with_x`

Occurrences: 1

Context: ...                        mapping=residue_constants.restype_order_with_x,                         map_unknown_to_x=True,  ...

[View in documentation](modeling_esmfold.py_docs.md)

### `restype_rigid_group_default_frame`

Occurrences: 1

Context: ...rch.tensor(                     residue_constants.restype_rigid_group_default_frame,                     dtype=float_dtype,          ...

[View in documentation](modeling_esmfold.py_docs.md)

### `restypes_with_x`

Occurrences: 1

Context: ...+ [vocab_list.index(v) for v in residue_constants.restypes_with_x]         return torch.tensor(esm_reorder)      @a...

[View in documentation](modeling_esmfold.py_docs.md)

### `result_i`

Occurrences: 2

Context: ...(pad_v)     for i in range(len(samples)):         result_i = result[i]         t = samples[i]         result...

[View in documentation](modeling_esmfold.py_docs.md)

### `return_pairs`

Occurrences: 1

Context: ...eosi          # _, esm_z, esm_s = self.esm(esmaa, return_pairs=self.config.esmfold_config.use_esm_attn_map)     ...

[View in documentation](modeling_esmfold.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...")         >>> inputs = tokenizer(["MLKNVQVQLV"], return_tensors="pt", add_special_tokens=False)  # A tiny random ...

[View in documentation](modeling_esmfold.py_docs.md)

### `rot_mats`

Occurrences: 1

Context: ...backb_to_global = Rigid(                 Rotation(rot_mats=rigids.get_rots().get_rot_mats(), quats=None),   ...

[View in documentation](modeling_esmfold.py_docs.md)

### `row_dim`

Occurrences: 8

Context: ...]             half_n = n // 2 + n % 2             row_dim = -3             col_dim = -2             b_chunk...

[View in documentation](modeling_esmfold.py_docs.md)

### `row_drop`

Occurrences: 3

Context: ...lf.drop = nn.Dropout(config.dropout)         self.row_drop = EsmFoldDropout(config.dropout * 2, 2)         s...

[View in documentation](modeling_esmfold.py_docs.md)

### `s_initial`

Occurrences: 13

Context: ...d(self, a: torch.Tensor) -> torch.Tensor:         s_initial = a          a = self.relu(a)         a = self.li...

[View in documentation](modeling_esmfold.py_docs.md)

### `scale_translation`

Occurrences: 2

Context: ... )              backb_to_global = backb_to_global.scale_translation(self.config.trans_scale_factor)              # [*...

[View in documentation](modeling_esmfold.py_docs.md)

### `scaled_rigids`

Occurrences: 2

Context: ...14_pos(all_frames_to_global, aatype)              scaled_rigids = rigids.scale_translation(self.config.trans_scal...

[View in documentation](modeling_esmfold.py_docs.md)

### `seq_attention`

Occurrences: 4

Context: ...nce.linear.weight)             init.zeros_(module.seq_attention.o_proj.weight)             init.zeros_(module.seq...

[View in documentation](modeling_esmfold.py_docs.md)

### `seq_dim`

Occurrences: 9

Context: ...got {len(mask.shape)} dims.")          batch_dim, seq_dim, sequence_state_dim = sequence_state.shape       ...

[View in documentation](modeling_esmfold.py_docs.md)

### `seq_feats`

Occurrences: 4

Context: ...lf.chunk_size = chunk_size      def forward(self, seq_feats, pair_feats, true_aa, residx, mask, no_recycles):...

[View in documentation](modeling_esmfold.py_docs.md)

### `sequence_dim`

Occurrences: 18

Context: ...ig          self.linear_in = EsmFoldLinear(config.sequence_dim, config.resnet_dim)         self.linear_initial =...

[View in documentation](modeling_esmfold.py_docs.md)

### `sequence_head_width`

Occurrences: 2

Context: ...sequence_num_heads = sequence_state_dim // config.sequence_head_width         pairwise_num_heads = pairwise_state_dim /...

[View in documentation](modeling_esmfold.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ...just be         a sequence of integers from 0 to `sequence_length`.     lddt_head (`torch.FloatTensor`):         Ra...

[View in documentation](modeling_esmfold.py_docs.md)

### `sequence_num_heads`

Occurrences: 3

Context: ...ise_state_dim = config.pairwise_state_dim         sequence_num_heads = sequence_state_dim // config.sequence_head_widt...

[View in documentation](modeling_esmfold.py_docs.md)

### `sequence_state`

Occurrences: 21

Context: ...t.zeros_(self.o_proj.bias)      def forward(self, sequence_state):         """         Inputs:           sequence_...

[View in documentation](modeling_esmfold.py_docs.md)

### `sequence_state_dim`

Occurrences: 22

Context: ...SequenceToPair(nn.Module):     def __init__(self, sequence_state_dim, inner_dim, pairwise_state_dim):         super()....

[View in documentation](modeling_esmfold.py_docs.md)

### `sequence_to_onehot`

Occurrences: 1

Context: ...from_numpy(                     residue_constants.sequence_to_onehot(                         sequence=seq,           ...

[View in documentation](modeling_esmfold.py_docs.md)

### `sequence_to_pair`

Occurrences: 4

Context: ...ha.linear_o.bias)              init.zeros_(module.sequence_to_pair.o_proj.weight)             init.zeros_(module.seq...

[View in documentation](modeling_esmfold.py_docs.md)

### `set_chunk_size`

Occurrences: 1

Context: ...     self.chunk_size = config.chunk_size      def set_chunk_size(self, chunk_size):         # This parameter means...

[View in documentation](modeling_esmfold.py_docs.md)

### `sidechain_frames`

Occurrences: 4

Context: ...(`torch.FloatTensor`):         Output frames.     sidechain_frames (`torch.FloatTensor`):         Output sidechain f...

[View in documentation](modeling_esmfold.py_docs.md)

### `slice_tensor`

Occurrences: 10

Context: ...n [slice(None) for _ in t.shape]              def slice_tensor(t, start, end, dim):                 # Slices sta...

[View in documentation](modeling_esmfold.py_docs.md)

### `softmax_no_cast`

Occurrences: 2

Context: ....eps)          return out   @torch.jit.ignore def softmax_no_cast(t: torch.Tensor, dim: int = -1) -> torch.Tensor: ...

[View in documentation](modeling_esmfold.py_docs.md)

### `square_mask`

Occurrences: 4

Context: ...=-1) * (-0.5)         # [*, N_res, N_res]         square_mask = mask.unsqueeze(-1) * mask.unsqueeze(-2)        ...

[View in documentation](modeling_esmfold.py_docs.md)

### `stop_rot_gradient`

Occurrences: 1

Context: ...utputs.append(preds)              rigids = rigids.stop_rot_gradient()          del z, z_reference_list          if _o...

[View in documentation](modeling_esmfold.py_docs.md)

### `structure_module`

Occurrences: 6

Context: ...le_disto.weight[0].detach().zero_()          self.structure_module = EsmFoldStructureModule(config.structure_module)...

[View in documentation](modeling_esmfold.py_docs.md)

### `structure_module_config`

Occurrences: 3

Context: ...tokens_embed)         self.lddt_bins = 50         structure_module_config = trunk_config.structure_module         self.lddt...

[View in documentation](modeling_esmfold.py_docs.md)

### `take_along_dim`

Occurrences: 1

Context: ... self.logits.log_softmax(-1)         return torch.take_along_dim(nll, true_index.unsqueeze(-1), dim=-1).squeeze(-1...

[View in documentation](modeling_esmfold.py_docs.md)

### `their`

Occurrences: 1

Context: ...points          # These linear layers differ from their specifications in the         # supplement. There...

[View in documentation](modeling_esmfold.py_docs.md)

### `this`

Occurrences: 15

Context: ...e, Version 2.0 (the "License"); # you may not use this file except in compliance with the License. # You...

[View in documentation](modeling_esmfold.py_docs.md)

### `to_pdb`

Occurrences: 2

Context: ...    make_atom14_masks,     residue_constants,     to_pdb,     torsion_angles_to_frames, )   logger = loggi...

[View in documentation](modeling_esmfold.py_docs.md)

### `torch`

Occurrences: 190

Context: ...import Optional, Union  import numpy as np import torch import torch.nn as nn from torch.nn import LayerN...

[View in documentation](modeling_esmfold.py_docs.md)

### `torch.nn`

Occurrences: 6

Context: ...al, Union  import numpy as np import torch import torch.nn as nn from torch.nn import LayerNorm  from ... im...

[View in documentation](modeling_esmfold.py_docs.md)

### `torsion_angles_to_frames`

Occurrences: 4

Context: ...m14_masks,     residue_constants,     to_pdb,     torsion_angles_to_frames, )   logger = logging.get_logger(__name__)   @dat...

[View in documentation](modeling_esmfold.py_docs.md)

### `trans_scale_factor`

Occurrences: 2

Context: ...l = backb_to_global.scale_translation(self.config.trans_scale_factor)              # [*, N, 7, 2]             unnormal...

[View in documentation](modeling_esmfold.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...     Example:          ```python         >>> from transformers import AutoTokenizer, EsmForProteinFolding       ...

[View in documentation](modeling_esmfold.py_docs.md)

### `tri_att_end`

Occurrences: 4

Context: ...mha.linear_o.bias)             init.zeros_(module.tri_att_end.mha.linear_o.weight)             init.zeros_(modu...

[View in documentation](modeling_esmfold.py_docs.md)

### `tri_att_start`

Occurrences: 4

Context: ...out.linear_z.bias)             init.zeros_(module.tri_att_start.mha.linear_o.weight)             init.zeros_(modu...

[View in documentation](modeling_esmfold.py_docs.md)

### `tri_mask`

Occurrences: 5

Context: ...  # Axial attention with triangular bias.         tri_mask = mask.unsqueeze(2) * mask.unsqueeze(1) if mask i...

[View in documentation](modeling_esmfold.py_docs.md)

### `tri_mul_in`

Occurrences: 4

Context: ...lfAttentionBlock):             init.zeros_(module.tri_mul_in.linear_z.weight)             init.zeros_(module.t...

[View in documentation](modeling_esmfold.py_docs.md)

### `tri_mul_out`

Occurrences: 4

Context: ..._in.linear_z.bias)             init.zeros_(module.tri_mul_out.linear_z.weight)             init.zeros_(module.t...

[View in documentation](modeling_esmfold.py_docs.md)

### `triangle_bias`

Occurrences: 4

Context: ...:, None, None, :]          # [*, H, I, J]         triangle_bias = permute_final_dims(self.linear(x), (2, 0, 1))  ...

[View in documentation](modeling_esmfold.py_docs.md)

### `true_aa`

Occurrences: 2

Context: ...ize      def forward(self, seq_feats, pair_feats, true_aa, residx, mask, no_recycles):         """         ...

[View in documentation](modeling_esmfold.py_docs.md)

### `true_index`

Occurrences: 2

Context: ... ... x bins         #     true      : ...         true_index = (true.unsqueeze(-1) - self.v_bins[[None] * true...

[View in documentation](modeling_esmfold.py_docs.md)

### `trunk_config`

Occurrences: 5

Context: ...ameter(torch.zeros(self.esm_layers + 1))          trunk_config = self.config.esmfold_config.trunk         c_s = ...

[View in documentation](modeling_esmfold.py_docs.md)

### `trunk_iter`

Occurrences: 2

Context: ...dard forward pass through the model.          def trunk_iter(s, z, residx, mask):             z = z + self.pai...

[View in documentation](modeling_esmfold.py_docs.md)

### `typing`

Occurrences: 1

Context: ...port dataclass from functools import partial from typing import Optional, Union  import numpy as np import...

[View in documentation](modeling_esmfold.py_docs.md)

### `unk_idx`

Occurrences: 1

Context: ...ype_num + 3         self.pad_idx = 0         self.unk_idx = self.n_tokens_embed - 2         self.mask_idx =...

[View in documentation](modeling_esmfold.py_docs.md)

### `unnormalized_angles`

Occurrences: 6

Context: ...oatTensor`):         Output sidechain frames.     unnormalized_angles (`torch.FloatTensor`):         Predicted unnormal...

[View in documentation](modeling_esmfold.py_docs.md)

### `unnormalized_s`

Occurrences: 2

Context: ...      s = s.view(s.shape[:-1] + (-1, 2))          unnormalized_s = s         norm_denom = torch.sqrt(             ...

[View in documentation](modeling_esmfold.py_docs.md)

### `use_esm_attn_map`

Occurrences: 2

Context: ...sm(esmaa, return_pairs=self.config.esmfold_config.use_esm_attn_map)         # Because we do not support use_esm_attn...

[View in documentation](modeling_esmfold.py_docs.md)

### `use_flash`

Occurrences: 4

Context: ...4,         lma_kv_chunk_size: int = 4096,         use_flash: bool = False,         flash_mask: Optional[torch...

[View in documentation](modeling_esmfold.py_docs.md)

### `use_lma`

Occurrences: 13

Context: ...se_memory_efficient_kernel: bool = False,         use_lma: bool = False,         lma_q_chunk_size: int = 10...

[View in documentation](modeling_esmfold.py_docs.md)

### `use_memory_efficient_kernel`

Occurrences: 11

Context: ...ses: Optional[list[torch.Tensor]] = None,         use_memory_efficient_kernel: bool = False,         use_lma: bool = False,    ...

[View in documentation](modeling_esmfold.py_docs.md)

### `v_bins`

Occurrences: 3

Context: ...its.device, dtype=self.logits.dtype)         self.v_bins = (bins[:-1] + bins[1:]) / 2      def log_prob(se...

[View in documentation](modeling_esmfold.py_docs.md)

### `v_pts`

Occurrences: 2

Context: ...       # [*, N_res, H, P_q/P_v, 3]         k_pts, v_pts = torch.split(kv_pts, [self.num_qk_points, self.n...

[View in documentation](modeling_esmfold.py_docs.md)

### `vocab_list`

Occurrences: 8

Context: ..._to_esm", self._af2_to_esm_from_vocab_list(config.vocab_list))         self.esm_s_combine = nn.Parameter(torch...

[View in documentation](modeling_esmfold.py_docs.md)

### `whatever`

Occurrences: 1

Context: ...  # We get sequence and pair representations from whatever version of ESM /         # configuration we are u...

[View in documentation](modeling_esmfold.py_docs.md)

### `with_add`

Occurrences: 6

Context: ...inplace_chunk_size: Optional[int] = None,         with_add: bool = True,     ):         """         Args:   ...

[View in documentation](modeling_esmfold.py_docs.md)

### `x_chunk`

Occurrences: 10

Context: ...e)                 del z_chunk_b                  x_chunk = torch.matmul(a, b_chunk)                 x_chun...

[View in documentation](modeling_esmfold.py_docs.md)

### `xavier_uniform_`

Occurrences: 1

Context: ...module.init == "glorot":                     init.xavier_uniform_(module.weight, gain=1)                 elif modul...

[View in documentation](modeling_esmfold.py_docs.md)

### `z_cache`

Occurrences: 21

Context: ...       return t[s]              def flip_z_cache_(z_cache, z):                 # "Reorient" the z_cache (se...

[View in documentation](modeling_esmfold.py_docs.md)

### `z_cache_offset`

Occurrences: 3

Context: ...                    else:                         z_cache_offset = i - half_n                         z_chunk_b = ...

[View in documentation](modeling_esmfold.py_docs.md)

### `z_cache_rotated`

Occurrences: 4

Context: ...     z_cache.copy_(z[z_cache_slicer])             z_cache_rotated = False              # We need to reorient the z-...

[View in documentation](modeling_esmfold.py_docs.md)

### `z_cache_shape`

Occurrences: 3

Context: ...ze the z cache to the left half of z.             z_cache_shape = list(z.shape)             z_cache_shape[col_dim...

[View in documentation](modeling_esmfold.py_docs.md)

### `z_cache_slicer`

Occurrences: 3

Context: ... z_cache = z.new_zeros(z_cache_shape)             z_cache_slicer = empty_slicer(z_cache)             z_cache_slice...

[View in documentation](modeling_esmfold.py_docs.md)

### `z_chunk_b`

Occurrences: 9

Context: ...          z_cache_rotated = True                  z_chunk_b = slice_tensor(z, i, i + offset, b_chunk_dim)    ...

[View in documentation](modeling_esmfold.py_docs.md)

### `z_chunk_g`

Occurrences: 3

Context: ...can extract the g chunk normally.                 z_chunk_g = slice_tensor(z, i, i + offset, col_dim)        ...

[View in documentation](modeling_esmfold.py_docs.md)

### `z_chunk_slicer`

Occurrences: 3

Context: ...  if not z_cache_rotated:                         z_chunk_slicer = empty_slicer(z_chunk_b)                        ...

[View in documentation](modeling_esmfold.py_docs.md)

### `z_reference_list`

Occurrences: 4

Context: ...er_norm_z(evoformer_output_dict["pair"])          z_reference_list = None         if _offload_inference:            ...

[View in documentation](modeling_esmfold.py_docs.md)

### `z_slicer`

Occurrences: 4

Context: ...Write the columns into z in-place                 z_slicer = empty_slicer(z)                 z_slicer[col_di...

[View in documentation](modeling_esmfold.py_docs.md)

### `zero_index`

Occurrences: 3

Context: ..._dims(tensor: torch.Tensor, inds: list[int]):     zero_index = -1 * len(inds)     first_inds = list(range(len(...

[View in documentation](modeling_esmfold.py_docs.md)

### `zeros_like`

Occurrences: 2

Context: ...s_0         s_z = s_z_0         recycle_s = torch.zeros_like(s_s)         recycle_z = torch.zeros_like(s_z)   ...

[View in documentation](modeling_esmfold.py_docs.md)

