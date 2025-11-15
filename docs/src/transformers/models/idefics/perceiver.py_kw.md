# Keywords: perceiver.py

**File**: `src/transformers/models/idefics/perceiver.py`
**Keywords extracted**: 47

---

## Keyword Index

### `DeepMind`

Occurrences: 1

Context: ...ontribution we should explore.  References:     - DeepMind's Flamingo: https://www.deepmind.com/blog/tacklin...

[View in documentation](perceiver.py_docs.md)

### `FloatTensor`

Occurrences: 2

Context: ...forward(self, hidden_states: Optional[tuple[torch.FloatTensor]]) -> torch.FloatTensor:         hidden_states = ...

[View in documentation](perceiver.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...c) 2020  The Google AI Language Team Authors, The HuggingFace Inc. team and github/lonePatient # # Permission i...

[View in documentation](perceiver.py_docs.md)

### `IdeficsConfig`

Occurrences: 4

Context: ...orch.nn as nn  from .configuration_idefics import IdeficsConfig   class IdeficsPerceiverResampler(nn.Module):    ...

[View in documentation](perceiver.py_docs.md)

### `IdeficsMLP`

Occurrences: 2

Context: ...im, self.qk_layer_norms),                         IdeficsMLP(self.intermediate_dim, config),                  ...

[View in documentation](perceiver.py_docs.md)

### `IdeficsPerceiverAttention`

Occurrences: 2

Context: ...st(                     [                         IdeficsPerceiverAttention(self.embed_dim, self.n_heads, self.head_dim, self...

[View in documentation](perceiver.py_docs.md)

### `IdeficsPerceiverResampler`

Occurrences: 1

Context: ...onfiguration_idefics import IdeficsConfig   class IdeficsPerceiverResampler(nn.Module):     def __init__(         self, confi...

[View in documentation](perceiver.py_docs.md)

### `LayerNorm`

Occurrences: 6

Context: ...         ]         )         self.layer_norm = nn.LayerNorm(self.embed_dim)      def forward(self, context: t...

[View in documentation](perceiver.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...reate Transformer Blocks         self.blocks = nn.ModuleList(             [                 nn.ModuleList(    ...

[View in documentation](perceiver.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...idrains/flamingo-pytorch  """  from typing import Optional  import torch import torch.nn as nn  from .config...

[View in documentation](perceiver.py_docs.md)

### `Perceiver`

Occurrences: 12

Context: ...eneric interface to various configurations of the Perceiver Resampler, that simply takes in a series of (pote...

[View in documentation](perceiver.py_docs.md)

### `ResNet`

Occurrences: 2

Context: ...perates over a sequence of embeddings (say from a ResNet or ViT or         MAE) of a given dimension, perf...

[View in documentation](perceiver.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...ass IdeficsPerceiverResampler(nn.Module):     def __init__(         self, config: IdeficsConfig, embed_dim: ...

[View in documentation](perceiver.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...atents = self.latents_layer_norm(latents)         batch_size, seq_length, embed_dim = context.shape[:3]       ...

[View in documentation](perceiver.py_docs.md)

### `c_proj`

Occurrences: 2

Context: ...=False)         self.act = nn.ReLU()         self.c_proj = nn.Linear(intermediate_size, self.embed_dim, bi...

[View in documentation](perceiver.py_docs.md)

### `configuration_idefics`

Occurrences: 1

Context: ...tional  import torch import torch.nn as nn  from .configuration_idefics import IdeficsConfig   class IdeficsPerceiverResa...

[View in documentation](perceiver.py_docs.md)

### `context.`

Occurrences: 3

Context: ...t(self.latents, "seq embed -> bsz seq embed", bsz=context.shape[0])         latents = self.latents.repeat(co...

[View in documentation](perceiver.py_docs.md)

### `context_layer_norm`

Occurrences: 2

Context: ...ms         # Normalization & Scaling         self.context_layer_norm = nn.LayerNorm(self.embed_dim)         self.laten...

[View in documentation](perceiver.py_docs.md)

### `embed_dim`

Occurrences: 31

Context: ...ef __init__(         self, config: IdeficsConfig, embed_dim: int, depth: int, n_heads: int, head_dim: int, n_...

[View in documentation](perceiver.py_docs.md)

### `forward`

Occurrences: 3

Context: ...ayer_norm = nn.LayerNorm(self.embed_dim)      def forward(self, context: torch.Tensor) -> torch.Tensor:    ...

[View in documentation](perceiver.py_docs.md)

### `head_dim`

Occurrences: 16

Context: ...Config, embed_dim: int, depth: int, n_heads: int, head_dim: int, n_latents: int     ) -> None:         """  ...

[View in documentation](perceiver.py_docs.md)

### `hidden_states`

Occurrences: 10

Context: ...elf.embed_dim, bias=False)      def forward(self, hidden_states: Optional[tuple[torch.FloatTensor]]) -> torch.Flo...

[View in documentation](perceiver.py_docs.md)

### `https`

Occurrences: 3

Context: ...# This code was adapted from https://github.com/lucidrains/flamingo-pytorch licensed...

[View in documentation](perceiver.py_docs.md)

### `intermediate_dim`

Occurrences: 2

Context: ...elf.embed_dim), requires_grad=True)          self.intermediate_dim = (             self.embed_dim * 4             if...

[View in documentation](perceiver.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...ass IdeficsMLP(nn.Module):     def __init__(self, intermediate_size, config: IdeficsConfig):         """Simple MLP bl...

[View in documentation](perceiver.py_docs.md)

### `k_layer_norm`

Occurrences: 2

Context: ...rm = nn.LayerNorm(self.head_dim)             self.k_layer_norm = nn.LayerNorm(self.head_dim)          self.qk_sc...

[View in documentation](perceiver.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...n_heads * self.head_dim, bias=False)         self.k_proj = nn.Linear(self.embed_dim, self.n_heads * self.h...

[View in documentation](perceiver.py_docs.md)

### `latents_layer_norm`

Occurrences: 2

Context: ..._norm = nn.LayerNorm(self.embed_dim)         self.latents_layer_norm = nn.LayerNorm(self.embed_dim)         if self.qk...

[View in documentation](perceiver.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ...range(depth)             ]         )         self.layer_norm = nn.LayerNorm(self.embed_dim)      def forward(s...

[View in documentation](perceiver.py_docs.md)

### `n_heads`

Occurrences: 15

Context: ...onfig: IdeficsConfig, embed_dim: int, depth: int, n_heads: int, head_dim: int, n_latents: int     ) -> None...

[View in documentation](perceiver.py_docs.md)

### `n_latents`

Occurrences: 14

Context: ...im: int, depth: int, n_heads: int, head_dim: int, n_latents: int     ) -> None:         """         Instantia...

[View in documentation](perceiver.py_docs.md)

### `output_proj`

Occurrences: 2

Context: ..._heads * self.head_dim, bias=False)          self.output_proj = nn.Linear(self.n_heads * self.head_dim, embed_d...

[View in documentation](perceiver.py_docs.md)

### `perceiver_config`

Occurrences: 1

Context: ...m, n_latents         self.qk_layer_norms = config.perceiver_config.qk_layer_norms_perceiver          # Create Latent...

[View in documentation](perceiver.py_docs.md)

### `q_layer_norm`

Occurrences: 2

Context: ...         if self.qk_layer_norms:             self.q_layer_norm = nn.LayerNorm(self.head_dim)             self.k_...

[View in documentation](perceiver.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ail from Perceiver/Flamingo Papers).         self.q_proj = nn.Linear(self.embed_dim, self.n_heads * self.h...

[View in documentation](perceiver.py_docs.md)

### `qk_layer_norms`

Occurrences: 7

Context: ...ed_dim, n_heads, head_dim, n_latents         self.qk_layer_norms = config.perceiver_config.qk_layer_norms_perceive...

[View in documentation](perceiver.py_docs.md)

### `qk_layer_norms_perceiver`

Occurrences: 1

Context: ...    self.qk_layer_norms = config.perceiver_config.qk_layer_norms_perceiver          # Create Latents for Perceiver         s...

[View in documentation](perceiver.py_docs.md)

### `qk_scale`

Occurrences: 2

Context: ..._norm = nn.LayerNorm(self.head_dim)          self.qk_scale = self.head_dim**-0.5          # Q, K, V Projecti...

[View in documentation](perceiver.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ...eter(torch.randn(self.n_latents, self.embed_dim), requires_grad=True)          self.intermediate_dim = (         ...

[View in documentation](perceiver.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ...f.latents_layer_norm(latents)         batch_size, seq_length, embed_dim = context.shape[:3]          # Query, ...

[View in documentation](perceiver.py_docs.md)

### `stabilized_scores`

Occurrences: 2

Context: ..... j d -> ... i j", q * self.qk_scale, k)         stabilized_scores = scores - (scores.amax(dim=-1, keepdim=True).det...

[View in documentation](perceiver.py_docs.md)

### `torch`

Occurrences: 17

Context: ...pytorch  """  from typing import Optional  import torch import torch.nn as nn  from .configuration_idefic...

[View in documentation](perceiver.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ... from typing import Optional  import torch import torch.nn as nn  from .configuration_idefics import Idefics...

[View in documentation](perceiver.py_docs.md)

### `typing`

Occurrences: 1

Context: ...github.com/lucidrains/flamingo-pytorch  """  from typing import Optional  import torch import torch.nn as ...

[View in documentation](perceiver.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...n_heads * self.head_dim, bias=False)         self.v_proj = nn.Linear(self.embed_dim, self.n_heads * self.h...

[View in documentation](perceiver.py_docs.md)

### `vision_config`

Occurrences: 3

Context: ...f.embed_dim * 4             if not hasattr(config.vision_config, "embed_dim")             else config.vision_conf...

[View in documentation](perceiver.py_docs.md)

