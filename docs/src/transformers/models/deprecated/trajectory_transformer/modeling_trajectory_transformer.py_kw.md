# Keywords: modeling_trajectory_transformer.py

**File**: `src/transformers/models/deprecated/trajectory_transformer/modeling_trajectory_transformer.py`
**Keywords extracted**: 137

---

## Keyword Index

### `Block`

Occurrences: 2

Context: ...= (attn_weights,)          return outputs   class Block(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `Cache`

Occurrences: 3

Context: ...nitialization as init from ....cache_utils import Cache from ....modeling_layers import GradientCheckpoin...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `CarlCochet`

Occurrences: 2

Context: ...ging.get_logger(__name__)  _CHECKPOINT_FOR_DOC = "CarlCochet/trajectory-transformer-halfcheetah-medium-v2" _CO...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `CausalSelfAttention`

Occurrences: 2

Context: ...aise RuntimeError()         return output   class CausalSelfAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `EinLinear`

Occurrences: 3

Context: ...s_(module.weight)         elif isinstance(module, EinLinear):             for i in range(module.n_models):   ...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `FloatTensor`

Occurrences: 16

Context: ...st hidden states.      Args:         loss (`torch.FloatTensor` of shape `(1,)`, *optional*, returned when `labe...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...tils import Cache from ....modeling_layers import GradientCheckpointingLayer from ....modeling_utils import PreTrainedModel fr...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...The Trajectory Transformers paper authors and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `LayerNorm`

Occurrences: 4

Context: ..._(module.bias)         elif isinstance(module, nn.LayerNorm):             init.zeros_(module.bias)           ...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `LongTensor`

Occurrences: 5

Context: ...ING = r"""     Args:         trajectories (`torch.LongTensor` of shape `(batch_size, sequence_length)`):      ...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `ModelOutput`

Occurrences: 3

Context: ...mport PreTrainedModel from ....utils import (     ModelOutput,     add_start_docstrings,     add_start_docstrin...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...p)         # transformer         self.blocks = nn.ModuleList([Block(config) for _ in range(config.n_layer)])  ...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `Optional`

Occurrences: 22

Context: ...m dataclasses import dataclass from typing import Optional, Union  import numpy as np import torch from torc...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `PreTrainedModel`

Occurrences: 3

Context: ...CheckpointingLayer from ....modeling_utils import PreTrainedModel from ....utils import (     ModelOutput,     add_...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `PyTorch`

Occurrences: 4

Context: ...rmissions and # limitations under the License. """PyTorch TrajectoryTransformer model."""  import math from...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ...      if self.bias is not None:             raise RuntimeError()         return output   class CausalSelfAttenti...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...ing head (scores for each vocabulary token before SoftMax).         past_key_values (`tuple[tuple[torch.Ten...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `TrajectoryTransformer`

Occurrences: 2

Context: ...s and # limitations under the License. """PyTorch TrajectoryTransformer model."""  import math from dataclasses import da...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `TrajectoryTransformerConfig`

Occurrences: 4

Context: ...from .configuration_trajectory_transformer import TrajectoryTransformerConfig   logger = logging.get_logger(__name__)  _CHECKPO...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `TrajectoryTransformerModel`

Occurrences: 4

Context: ...  TRAJECTORY_TRANSFORMER_START_DOCSTRING, ) class TrajectoryTransformerModel(TrajectoryTransformerPreTrainedModel):     """the...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `TrajectoryTransformerOutput`

Occurrences: 4

Context: ... "TrajectoryTransformerConfig"   @dataclass class TrajectoryTransformerOutput(ModelOutput):     """     Base class for model's ...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `TrajectoryTransformerPreTrainedModel`

Occurrences: 3

Context: ...Optional[tuple[torch.FloatTensor]] = None   class TrajectoryTransformerPreTrainedModel(PreTrainedModel):     """     An abstract class t...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...ig.n_embd % config.n_head != 0:             raise ValueError(f"n_head ({config.n_head}) should be a divisor of...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `__init__`

Occurrences: 8

Context: ... tuple. """   class EinLinear(nn.Module):     def __init__(self, n_models, in_features, out_features, bias):...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...heckpointing = True      @torch.no_grad()     def _init_weights(self, module):         if isinstance(module, (nn....

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `action_dim`

Occurrences: 6

Context: ...     joined_dim = config.observation_dim + config.action_dim + 2         self.mask.squeeze()[:, joined_dim - 1...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `action_weight`

Occurrences: 4

Context: ... self.embedding_dim = config.n_embd          self.action_weight = config.action_weight         self.reward_weight...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `add_start_docstrings`

Occurrences: 2

Context: ...odel from ....utils import (     ModelOutput,     add_start_docstrings,     add_start_docstrings_to_model_forward,     l...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `add_start_docstrings_to_model_forward`

Occurrences: 2

Context: ... (     ModelOutput,     add_start_docstrings,     add_start_docstrings_to_model_forward,     logging,     replace_return_docstrings, ) fr...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...tions = () if output_attentions else None         all_hidden_states = () if output_hidden_states else None          f...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...     presents = () if use_cache else None         all_self_attentions = () if output_attentions else None         all_h...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ...Desired targets used to compute the loss.         attention_mask (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `attn_drop`

Occurrences: 2

Context: ...ig.n_embd)          # regularization         self.attn_drop = nn.Dropout(config.attn_pdrop)         self.resi...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `attn_output`

Occurrences: 2

Context: ...ut_attentions=output_attentions         )         attn_output = attn_outputs[0]         outputs = attn_outputs[...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `attn_outputs`

Occurrences: 3

Context: ... hidden_states = self.ln1(hidden_states)          attn_outputs = self.attn(             hidden_states, layer_pas...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `attn_pdrop`

Occurrences: 1

Context: ...zation         self.attn_drop = nn.Dropout(config.attn_pdrop)         self.resid_drop = nn.Dropout(config.resi...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...ads x sequence_length x sequence_length ]         attn_weights = (torch.matmul(query, key.transpose(-2, -1))) * ...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ... """      config: TrajectoryTransformerConfig     base_model_prefix = "trajectory_transformer"     main_input_name = ...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `batch_size`

Occurrences: 28

Context: ...s.         logits (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.vocab_size)`):          ...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `block_size`

Occurrences: 10

Context: ... "mask",             torch.tril(torch.ones(config.block_size, config.block_size)).view(                 1, 1, ...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ... from .... import initialization as init from ....cache_utils import Cache from ....modeling_layers import Grad...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `class`

Occurrences: 10

Context: ..._DOC = "TrajectoryTransformerConfig"   @dataclass class TrajectoryTransformerOutput(ModelOutput):     """...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...cstrings(output_type=TrajectoryTransformerOutput, config_class=_CONFIG_FOR_DOC)     def forward(         self,  ...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `configuration_trajectory_transformer`

Occurrences: 1

Context: ...  logging,     replace_return_docstrings, ) from .configuration_trajectory_transformer import TrajectoryTransformerConfig   logger = log...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `cross_entropy`

Occurrences: 1

Context: ...     if targets is not None:             loss = F.cross_entropy(logits.reshape(-1, logits.size(-1)), targets.view...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...er model."""  import math from dataclasses import dataclass from typing import Optional, Union  import numpy ...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...TrajectoryTransformer model."""  import math from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `embd_pdrop`

Occurrences: 1

Context: ...ig.n_embd))         self.drop = nn.Dropout(config.embd_pdrop)         # transformer         self.blocks = nn.M...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `embed_size_per_head`

Occurrences: 1

Context: ...tch_size, num_heads,             sequence_length, embed_size_per_head)`). Contains pre-computed hidden-states (key and ...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `embedding_dim`

Occurrences: 12

Context: ...alse,     ):         batch_size, sequence_length, embedding_dim = hidden_states.size()          # calculate query...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `fan_in`

Occurrences: 4

Context: ...  if module.bias is not None:                     fan_in, _ = torch.nn.init._calculate_fan_in_and_fan_out(...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `forward`

Occurrences: 7

Context: ...it.uniform_(self.bias[i], -bound, bound)      def forward(self, input):         """         Args:          ...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `from`

Occurrences: 11

Context: ...orch TrajectoryTransformer model."""  import math from dataclasses import dataclass from typing import O...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...  configuration. Check out the [`~PreTrainedModel.from_pretrained`] method to load the model weights. """  TRAJECTO...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `functional`

Occurrences: 1

Context: ...t torch from torch import nn from torch.nn import functional as F  from .... import initialization as init fro...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `get_block_size`

Occurrences: 1

Context: ...inting = False          self.post_init()      def get_block_size(self):         return self.block_size      def of...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...rt TrajectoryTransformerConfig   logger = logging.get_logger(__name__)  _CHECKPOINT_FOR_DOC = "CarlCochet/traj...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ....value_weight = config.value_weight          self.gradient_checkpointing = False          self.post_init()      def get_bl...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `head_dim`

Occurrences: 1

Context: ...     # [ batch_size x n_heads x sequence_length x head_dim ]         key = (             self.key(hidden_sta...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...             shape `(batch_size, sequence_length, hidden_size)`. Hidden-states of the model at the output of ea...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `hidden_state`

Occurrences: 2

Context: ..._size x sequence_length x embedding_dim ]         hidden_state = self.ln_f(hidden_states)          if output_hid...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `hidden_states`

Occurrences: 38

Context: ...` input) to speed up sequential decoding.         hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `hidden_states_pad`

Occurrences: 6

Context: ...padded_sequence_length' x embedding_dim ]         hidden_states_pad = torch.cat([hidden_states, padding], dim=1)     ...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `in_features`

Occurrences: 4

Context: ...near(nn.Module):     def __init__(self, n_models, in_features, out_features, bias):         super().__init__() ...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...torch.nn import functional as F  from .... import initialization as init from ....cache_utils import Cache from .....

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `initializer_range`

Occurrences: 2

Context: ....normal_(module.weight, mean=0.0, std=self.config.initializer_range)             if isinstance(module, nn.Linear) and...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `input_dim`

Occurrences: 1

Context: ...nput (`torch.FloatTensor` of shape `(B, n_models, input_dim)`):                 The input to the layer.      ...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...Can be used to speed up sequential decoding. The `input_ids` which have             their past given to this ...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `joined_dim`

Occurrences: 3

Context: ...          # mask previous value estimates         joined_dim = config.observation_dim + config.action_dim + 2 ...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `kaiming_initializer_range`

Occurrences: 1

Context: ...m_(module.weight[i], a=math.sqrt(5) / self.config.kaiming_initializer_range)                 if module.bias is not None:     ...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `kaiming_uniform_`

Occurrences: 2

Context: ...i in range(module.n_models):                 init.kaiming_uniform_(module.weight[i], a=math.sqrt(5) / self.config.ka...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `layer_past`

Occurrences: 8

Context: ...ates: Optional[tuple[torch.FloatTensor]],         layer_past: Optional[tuple[torch.Tensor]] = None,         us...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `ln_f`

Occurrences: 2

Context: ...ig.n_layer)])         # decoder head         self.ln_f = nn.LayerNorm(config.n_embd)         self.head =...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ... base_model_prefix = "trajectory_transformer"     main_input_name = "trajectories"     supports_gradient_checkpoint...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...ey.size(-1)))         attn_weights = attn_weights.masked_fill(             self.mask[:, :, :sequence_length, :s...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `math`

Occurrences: 6

Context: ...""PyTorch TrajectoryTransformer model."""  import math from dataclasses import dataclass from typing imp...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...s init from ....cache_utils import Cache from ....modeling_layers import GradientCheckpointingLayer from ....modeli...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...layers import GradientCheckpointingLayer from ....modeling_utils import PreTrainedModel from ....utils import (   ...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `n_embd`

Occurrences: 22

Context: ...g):         super().__init__()          if config.n_embd % config.n_head != 0:             raise ValueErro...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `n_head`

Occurrences: 11

Context: ...r().__init__()          if config.n_embd % config.n_head != 0:             raise ValueError(f"n_head ({con...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `n_heads`

Occurrences: 2

Context: ...ward to be the batch dim         # [ batch_size x n_heads x sequence_length x head_dim ]         key = (   ...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `n_layer`

Occurrences: 1

Context: ...n.ModuleList([Block(config) for _ in range(config.n_layer)])         # decoder head         self.ln_f = nn....

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `n_layers`

Occurrences: 2

Context: ...cache=True`):             Tuple of length `config.n_layers`, containing tuples of tensors of shape `(batch_s...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `n_models`

Occurrences: 9

Context: ...le, EinLinear):             for i in range(module.n_models):                 init.kaiming_uniform_(module.we...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `n_pad`

Occurrences: 5

Context: ...sequence_length, _ = hidden_states.shape          n_pad = (self.transition_dim - sequence_length % self.t...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `n_states`

Occurrences: 4

Context: ... _, sequence_length = trajectories.shape          n_states = int(np.ceil(sequence_length / self.transition_d...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...upports_gradient_checkpointing = True      @torch.no_grad()     def _init_weights(self, module):         if...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `num_heads`

Occurrences: 2

Context: ...ntaining tuples of tensors of shape `(batch_size, num_heads,             sequence_length, embed_size_per_head...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...aclass from typing import Optional, Union  import numpy as np import torch from torch import nn from torc...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `observation_dim`

Occurrences: 4

Context: ...vious value estimates         joined_dim = config.observation_dim + config.action_dim + 2         self.mask.squeeze...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `observations_dim`

Occurrences: 2

Context: ....to(device)         >>> model.eval()          >>> observations_dim, action_dim, batch_size = 17, 6, 256         >>> ...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `offset_tokens`

Occurrences: 2

Context: ...ze(self):         return self.block_size      def offset_tokens(self, trajectories):         _, sequence_length =...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `offset_trajectories`

Occurrences: 5

Context: ...repeat(n_states).to(trajectories.device)          offset_trajectories = trajectories + offsets[:sequence_length]       ...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `out_features`

Occurrences: 5

Context: ...e):     def __init__(self, n_models, in_features, out_features, bias):         super().__init__()         self.n...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `output_attentions`

Occurrences: 17

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_attentions=True` is passed or when `config.output_attentions...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `output_dim`

Occurrences: 1

Context: ....         """         # [ batch_size x n_models x output_dim ]         output = torch.einsum("eoi,bei->beo", s...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `output_hidden_states`

Occurrences: 12

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_hidden_states=True` is passed or when `config.output_hidden_sta...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `output_type`

Occurrences: 1

Context: ...nce_length")     )     @replace_return_docstrings(output_type=TrajectoryTransformerOutput, config_class=_CONFIG...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `pad_to_full_observation`

Occurrences: 2

Context: ...token         return offset_trajectories      def pad_to_full_observation(self, hidden_states):         batch_size, sequenc...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `padded_sequence_length`

Occurrences: 1

Context: ...e=hidden_states.device)          # [ batch_size x padded_sequence_length' x embedding_dim ]         hidden_states_pad = to...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `past_key`

Occurrences: 2

Context: ...)          if layer_past is not None:             past_key, past_value = layer_past             key = torch....

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `past_key_values`

Occurrences: 12

Context: ...or each vocabulary token before SoftMax).         past_key_values (`tuple[tuple[torch.Tensor]]`, *optional*, return...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `past_value`

Occurrences: 2

Context: ... if layer_past is not None:             past_key, past_value = layer_past             key = torch.cat((past_ke...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `pos_emb`

Occurrences: 2

Context: ....transition_dim + 1, config.n_embd)          self.pos_emb = nn.Parameter(torch.zeros(1, config.block_size, ...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `position_embeddings`

Occurrences: 2

Context: ...# each index maps to a (learnable) vector         position_embeddings = self.pos_emb[:, :sequence_length, :]  # each po...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...self.gradient_checkpointing = False          self.post_init()      def get_block_size(self):         return s...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ...ed to the left in the input sequence         self.register_buffer(             "mask",             torch.tril(torch...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `register_parameter`

Occurrences: 1

Context: ...ls, out_features))         else:             self.register_parameter("bias", None)      def reset_parameters(self):   ...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `replace_return_docstrings`

Occurrences: 2

Context: ...art_docstrings_to_model_forward,     logging,     replace_return_docstrings, ) from .configuration_trajectory_transformer imp...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `reset_parameters`

Occurrences: 1

Context: ...   self.register_parameter("bias", None)      def reset_parameters(self):         for i in range(self.n_models):    ...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `resid_drop`

Occurrences: 2

Context: ...drop = nn.Dropout(config.attn_pdrop)         self.resid_drop = nn.Dropout(config.resid_pdrop)          # outpu...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `resid_pdrop`

Occurrences: 2

Context: ...drop)         self.resid_drop = nn.Dropout(config.resid_pdrop)          # output projection         self.proj =...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `return_dict`

Occurrences: 4

Context: ...rned tensors for             more detail.         return_dict (`bool`, *optional*):             Whether or not ...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `reward_weight`

Occurrences: 4

Context: ...action_weight = config.action_weight         self.reward_weight = config.reward_weight         self.value_weight ...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `seq_length`

Occurrences: 3

Context: ..., action_dim, batch_size = 17, 6, 256         >>> seq_length = observations_dim + action_dim + 1          >>> ...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `sequence_length`

Occurrences: 33

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.vocab_size)`):             Prediction sco...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `stop_token`

Occurrences: 2

Context: ... self.vocab_size = config.vocab_size         self.stop_token = config.vocab_size * config.transition_dim      ...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...sformer"     main_input_name = "trajectories"     supports_gradient_checkpointing = True      @torch.no_grad()     def _init_weight...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `tok_emb`

Occurrences: 2

Context: ...t embedding stem (+1 for stop token)         self.tok_emb = nn.Embedding(config.vocab_size * config.transit...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `token_embeddings`

Occurrences: 2

Context: ...ing_dim ]         # forward the GPT model         token_embeddings = self.tok_emb(offset_trajectories)  # each index...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `torch`

Occurrences: 54

Context: ...import Optional, Union  import numpy as np import torch from torch import nn from torch.nn import functio...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `torch.nn`

Occurrences: 5

Context: ...umpy as np import torch from torch import nn from torch.nn import functional as F  from .... import initiali...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `trajectory_transformer`

Occurrences: 1

Context: ...jectoryTransformerConfig     base_model_prefix = "trajectory_transformer"     main_input_name = "trajectories"     support...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...    Examples:          ```python         >>> from transformers import TrajectoryTransformerModel         >>> imp...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `transition_dim`

Occurrences: 12

Context: ...tok_emb = nn.Embedding(config.vocab_size * config.transition_dim + 1, config.n_embd)          self.pos_emb = nn.Pa...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport math from dataclasses import dataclass from typing import Optional, Union  import numpy as np import...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `use_cache`

Occurrences: 19

Context: ...tuple[torch.Tensor]]`, *optional*, returned when `use_cache=True` is passed or when `config.use_cache=True`):...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `value_weight`

Occurrences: 4

Context: ...reward_weight = config.reward_weight         self.value_weight = config.value_weight          self.gradient_chec...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...r` of shape `(batch_size, sequence_length, config.vocab_size)`):             Prediction scores of the language...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...             if use_cache:                 logger.warning_once(                     "`use_cache=True` is incompa...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

### `with`

Occurrences: 6

Context: ... # you may not use this file except in compliance with the License. # You may obtain a copy of the Licen...

[View in documentation](modeling_trajectory_transformer.py_docs.md)

