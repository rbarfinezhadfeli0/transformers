# Keywords: modeling_xlstm.py

**File**: `src/transformers/models/xlstm/modeling_xlstm.py`
**Keywords extracted**: 231

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 1

Context: ...   ```python         >>> from transformers import AutoTokenizer, xLSTMForCausalLM, xLSTMCache          >>> model ...

[View in documentation](modeling_xlstm.py_docs.md)

### `Callable`

Occurrences: 5

Context: ...      pass  else:     from collections.abc import Callable     from functools import partial     from typing...

[View in documentation](modeling_xlstm.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 2

Context: ...al as F from torch import nn from torch.nn import CrossEntropyLoss  from ... import initialization as init from ...g...

[View in documentation](modeling_xlstm.py_docs.md)

### `FloatTensor`

Occurrences: 8

Context: ...`.     """      last_hidden_state: Optional[torch.FloatTensor]     cache_params: Optional[xLSTMCache] = None   ...

[View in documentation](modeling_xlstm.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ... initialization as init from ...generation import GenerationMixin from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_xlstm.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 3

Context: ...rt GenerationMixin from ...modeling_layers import GradientCheckpointingLayer from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_xlstm.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ...(nn.Module):         """Multi-head version of the LayerNorm layer.          It normalizes the last dimension ...

[View in documentation](modeling_xlstm.py_docs.md)

### `Literal`

Occurrences: 2

Context: ...m functools import partial     from typing import Literal      from .configuration_xlstm import round_up_to...

[View in documentation](modeling_xlstm.py_docs.md)

### `LongTensor`

Occurrences: 4

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.Lo...

[View in documentation](modeling_xlstm.py_docs.md)

### `ModelOutput`

Occurrences: 3

Context: ...utils import PreTrainedModel from ...utils import ModelOutput, auto_docstring, can_return_tuple, is_xlstm_avail...

[View in documentation](modeling_xlstm.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...e, config.embedding_dim)         self.blocks = nn.ModuleList([xLSTMBlock(config) for _ in range(config.num_blo...

[View in documentation](modeling_xlstm.py_docs.md)

### `Optional`

Occurrences: 56

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch import torch.nn.functional a...

[View in documentation](modeling_xlstm.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...ey value states.      Arguments:         config (`PreTrainedConfig):             The configuration file defining the...

[View in documentation](modeling_xlstm.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...tCheckpointingLayer from ...modeling_utils import PreTrainedModel from ...utils import ModelOutput, auto_docstring,...

[View in documentation](modeling_xlstm.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...rmissions and # limitations under the License. """PyTorch xLSTM Model."""  from dataclasses import dataclas...

[View in documentation](modeling_xlstm.py_docs.md)

### `RMSNorm`

Occurrences: 2

Context: ...ilable():     from xlstm.xlstm_large.model import RMSNorm as xLSTMRMSNorm     from xlstm.xlstm_large.model ...

[View in documentation](modeling_xlstm.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...ing head (scores for each vocabulary token before SoftMax).     cache_params (`xLSTMCache`, *optional*, car...

[View in documentation](modeling_xlstm.py_docs.md)

### `ValueError`

Occurrences: 19

Context: ...uence_length % chunk_size != 0:             raise ValueError(f"Sequence length {sequence_length} is not divisi...

[View in documentation](modeling_xlstm.py_docs.md)

### `__init__`

Occurrences: 17

Context: ...          config_class = xLSTMConfig          def __init__(self, config: xLSTMConfig):             super()._...

[View in documentation](modeling_xlstm.py_docs.md)

### `_apply_weight_bias`

Occurrences: 4

Context: ...se:                 self.bias = None          def _apply_weight_bias(self, x: torch.Tensor) -> torch.Tensor:          ...

[View in documentation](modeling_xlstm.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...e         return ""      @torch.no_grad()     def _init_weights(self, module):         if isinstance(module, nn.E...

[View in documentation](modeling_xlstm.py_docs.md)

### `_layer_normalize`

Occurrences: 3

Context: ...= x + self.bias             return x          def _layer_normalize(self, x: torch.Tensor) -> torch.Tensor:          ...

[View in documentation](modeling_xlstm.py_docs.md)

### `_module_name_map`

Occurrences: 7

Context: ...kpointing = True     _is_stateful = True      def _module_name_map(self, module):         for name, mod in self.name...

[View in documentation](modeling_xlstm.py_docs.md)

### `_rms_normalize`

Occurrences: 2

Context: ...= x + self.bias             return x          def _rms_normalize(self, x: torch.Tensor) -> torch.Tensor:          ...

[View in documentation](modeling_xlstm.py_docs.md)

### `act_fn`

Occurrences: 3

Context: ....config.use_bias,             )              self.act_fn = nn.SiLU()          def forward(self, x: torch.T...

[View in documentation](modeling_xlstm.py_docs.md)

### `all_hidden_states`

Occurrences: 6

Context: ...en_states = final_state         else:             all_hidden_states = () if output_hidden_states else None           ...

[View in documentation](modeling_xlstm.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...eration(         self,         input_ids,         attention_mask=None,  # not used but needed, otherwise generate ...

[View in documentation](modeling_xlstm.py_docs.md)

### `auto_docstring`

Occurrences: 7

Context: ...PreTrainedModel from ...utils import ModelOutput, auto_docstring, can_return_tuple, is_xlstm_available from .confi...

[View in documentation](modeling_xlstm.py_docs.md)

### `autocast_kernel_dtype`

Occurrences: 11

Context: ... bool = False,         eps: float = 1e-6,         autocast_kernel_dtype: torch.dtype = torch.bfloat16,         chunk_size...

[View in documentation](modeling_xlstm.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...odel.     """      config_class = xLSTMConfig     base_model_prefix = "backbone"     _no_split_modules = ["xLSTMBlock...

[View in documentation](modeling_xlstm.py_docs.md)

### `batch_size`

Occurrences: 81

Context: ...orch.Tensor, torch.Tensor, torch.Tensor]:         batch_size, nh, _, dhqk, dhhv = *matK.shape, matV.shape[-1] ...

[View in documentation](modeling_xlstm.py_docs.md)

### `c_initial`

Occurrences: 24

Context: ...orch.Tensor,         fgate: torch.Tensor,         c_initial: Optional[torch.Tensor] = None,         n_initial...

[View in documentation](modeling_xlstm.py_docs.md)

### `c_state`

Occurrences: 8

Context: ...key.shape         dhhv = value.shape[-1]          c_state = (             c_initial             if c_initia...

[View in documentation](modeling_xlstm.py_docs.md)

### `cache_params`

Occurrences: 39

Context: ... class and pass it to model's forward         >>> cache_params = xLSTMCache(config=model.config, max_batch_size=...

[View in documentation](modeling_xlstm.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ...from ...utils import ModelOutput, auto_docstring, can_return_tuple, is_xlstm_available from .configuration_xlstm imp...

[View in documentation](modeling_xlstm.py_docs.md)

### `cap_value`

Occurrences: 8

Context: ...m = False      def soft_cap(values: torch.Tensor, cap_value: Optional[Union[float, torch.Tensor]] = None) -> ...

[View in documentation](modeling_xlstm.py_docs.md)

### `chunk_size`

Occurrences: 52

Context: ...        qk_scale: Optional[float] = None,         chunk_size: int = 64,         num_chunks: int = 1,     ) -> ...

[View in documentation](modeling_xlstm.py_docs.md)

### `chunkwise_kernel_fn`

Occurrences: 3

Context: ...            self.config = config             self.chunkwise_kernel_fn = mlstm_chunkwise_native_autograd             sel...

[View in documentation](modeling_xlstm.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...gLayer, mLSTMBlock):         pass  else:     from collections.abc import Callable     from functools import partial...

[View in documentation](modeling_xlstm.py_docs.md)

### `config_class`

Occurrences: 2

Context: ... for training and inference.         """          config_class = xLSTMConfig          def __init__(self, config:...

[View in documentation](modeling_xlstm.py_docs.md)

### `configuration_xlstm`

Occurrences: 2

Context: ...tring, can_return_tuple, is_xlstm_available from .configuration_xlstm import xLSTMConfig   if is_xlstm_available():    ...

[View in documentation](modeling_xlstm.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ..."PyTorch xLSTM Model."""  from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_xlstm.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...der the License. """PyTorch xLSTM Model."""  from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_xlstm.py_docs.md)

### `dominating`

Occurrences: 1

Context: ...utput language heads to prevent large logits from dominating the softmax. See for example Gemma2:         http...

[View in documentation](modeling_xlstm.py_docs.md)

### `dtype_qkv`

Occurrences: 4

Context: ...the mLSTM operation in recurrent form."""         dtype_qkv = query.dtype         matC_old = cstate.to(dtype=...

[View in documentation](modeling_xlstm.py_docs.md)

### `dtype_state`

Occurrences: 20

Context: ... torch.Tensor,         eps: float = 1e-6,         dtype_state: torch.dtype = torch.float32,         **kwargs,  ...

[View in documentation](modeling_xlstm.py_docs.md)

### `embbeding_dim`

Occurrences: 1

Context: ...):         super().__init__(config)         # use embbeding_dim and num_blocks once here to make use of them     ...

[View in documentation](modeling_xlstm.py_docs.md)

### `embedding_dim`

Occurrences: 1

Context: ...beddings = nn.Embedding(config.vocab_size, config.embedding_dim)         self.blocks = nn.ModuleList([xLSTMBlock(...

[View in documentation](modeling_xlstm.py_docs.md)

### `enable_logging`

Occurrences: 2

Context: ...h.bfloat16,         chunk_size: int = 64,         enable_logging: bool = False,     ) -> Union[torch.Tensor, tuple...

[View in documentation](modeling_xlstm.py_docs.md)

### `expected_h_shape`

Occurrences: 3

Context: ...   m_initial=m_initial,             )             expected_h_shape = (                 batch_size,                 s...

[View in documentation](modeling_xlstm.py_docs.md)

### `external_xlstm`

Occurrences: 2

Context: ... import mLSTMBlock, mLSTMStateType, soft_cap      external_xlstm = True      class xLSTMBlock(GradientCheckpointin...

[View in documentation](modeling_xlstm.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...f"Unknown mode: {self.config.mode}")          def extra_repr(self) -> str:             return f"{self.config}"...

[View in documentation](modeling_xlstm.py_docs.md)

### `f_pad`

Occurrences: 4

Context: ...e.new_zeros(batch_size, nh, S_padded)             f_pad = fgate.new_zeros(batch_size, nh, S_padded)      ...

[View in documentation](modeling_xlstm.py_docs.md)

### `f_preact`

Occurrences: 5

Context: ..._value=self.config.gate_soft_cap)                 f_preact = soft_cap(self.fgate_preact(x), cap_value=self.c...

[View in documentation](modeling_xlstm.py_docs.md)

### `ffn_proj_factor`

Occurrences: 1

Context: ...e_of(                 config.hidden_size * config.ffn_proj_factor,                 config.ffn_round_up_to_multiple_...

[View in documentation](modeling_xlstm.py_docs.md)

### `ffn_round_up_to_multiple_of`

Occurrences: 1

Context: ... * config.ffn_proj_factor,                 config.ffn_round_up_to_multiple_of,             )              if self.config.weight...

[View in documentation](modeling_xlstm.py_docs.md)

### `fgate_preact`

Occurrences: 2

Context: ...bias=True,                 )                 self.fgate_preact = nn.Linear(                     in_features=self...

[View in documentation](modeling_xlstm.py_docs.md)

### `final_state`

Occurrences: 3

Context: ...atch_size=hidden_states.shape[0])                 final_state = torch.zeros_like(hidden_states)                ...

[View in documentation](modeling_xlstm.py_docs.md)

### `forward`

Occurrences: 11

Context: ...    self._train_fn = train_kernel_fn          def forward(             self,             query: torch.Tenso...

[View in documentation](modeling_xlstm.py_docs.md)

### `from`

Occurrences: 24

Context: ...ns under the License. """PyTorch xLSTM Model."""  from dataclasses import dataclass from typing import O...

[View in documentation](modeling_xlstm.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ... xLSTMCache          >>> model = xLSTMForCausalLM.from_pretrained("NX-AI/xLSTM-7b")         >>> tokenizer = xLSTMTo...

[View in documentation](modeling_xlstm.py_docs.md)

### `functools`

Occurrences: 1

Context: ...    from collections.abc import Callable     from functools import partial     from typing import Literal    ...

[View in documentation](modeling_xlstm.py_docs.md)

### `gate_soft_cap`

Occurrences: 3

Context: ...t_cap(self.igate_preact(x), cap_value=self.config.gate_soft_cap)                 f_preact = soft_cap(self.fgate_p...

[View in documentation](modeling_xlstm.py_docs.md)

### `get_input_embeddings`

Occurrences: 3

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings      def se...

[View in documentation](modeling_xlstm.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_output_embeddings(self):         return self.lm_head      def set_o...

[View in documentation](modeling_xlstm.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...ig.hidden_size, eps=config.norm_eps)         self.gradient_checkpointing = False         # Initialize weights and apply fi...

[View in documentation](modeling_xlstm.py_docs.md)

### `h_denom`

Occurrences: 2

Context: ...     max_val = torch.exp(-scaM_state_new)         h_denom = (torch.maximum(qn_dotproduct.abs(), max_val) + ...

[View in documentation](modeling_xlstm.py_docs.md)

### `h_norm`

Occurrences: 4

Context: ...")              h = h.transpose(1, 2)             h_norm = self.multihead_norm(h)             h_norm = h_n...

[View in documentation](modeling_xlstm.py_docs.md)

### `h_num`

Occurrences: 4

Context: ...ew = scaF_act * vecN_old + scaI_act * key         h_num = vecQ_scaled[:, :, None, :] @ matC_state_new.to(...

[View in documentation](modeling_xlstm.py_docs.md)

### `h_out`

Occurrences: 12

Context: ... seq_len_start_idx + iter_seq_len                 h_out, (c_state, n_state, m_state) = mlstm_chunkwise_ke...

[View in documentation](modeling_xlstm.py_docs.md)

### `h_outs`

Occurrences: 4

Context: ...process the sequence length in chunks             h_outs = []             seq_len_start_idx = 0           ...

[View in documentation](modeling_xlstm.py_docs.md)

### `head_dim`

Occurrences: 8

Context: ...      num_heads: The number of heads.             head_dim: The head dimension.             eps: A small val...

[View in documentation](modeling_xlstm.py_docs.md)

### `hidden_size`

Occurrences: 23

Context: ...nd_up_to_next_multiple_of(                 config.hidden_size * config.ffn_proj_factor,                 config....

[View in documentation](modeling_xlstm.py_docs.md)

### `hidden_states`

Occurrences: 23

Context: ...    cache_params: Optional[xLSTMCache] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None   @aut...

[View in documentation](modeling_xlstm.py_docs.md)

### `hidden_states_chunk`

Occurrences: 4

Context: ...set < hidden_states.shape[1]:                     hidden_states_chunk = hidden_states[                         :, offse...

[View in documentation](modeling_xlstm.py_docs.md)

### `https`

Occurrences: 4

Context: ...ting the softmax. See for example Gemma2:         https://huggingface.co/papers/2408.00118          Args:...

[View in documentation](modeling_xlstm.py_docs.md)

### `i_pad`

Occurrences: 4

Context: ...h_size, nh, S_padded, value.shape[3])             i_pad = igate.new_zeros(batch_size, nh, S_padded)      ...

[View in documentation](modeling_xlstm.py_docs.md)

### `i_preact`

Occurrences: 5

Context: ...  o_preact = self.ogate_preact(x)                 i_preact = soft_cap(self.igate_preact(x), cap_value=self.c...

[View in documentation](modeling_xlstm.py_docs.md)

### `if_preact`

Occurrences: 2

Context: ...       dim=-1,                 )                  if_preact = soft_cap(self.ifgate_preact(x), cap_value=self....

[View in documentation](modeling_xlstm.py_docs.md)

### `ifgate_preact`

Occurrences: 2

Context: ....use_bias,                 )                 self.ifgate_preact = nn.Linear(                     in_features=self...

[View in documentation](modeling_xlstm.py_docs.md)

### `igate_preact`

Occurrences: 2

Context: ....use_bias,                 )                 self.igate_preact = nn.Linear(                     in_features=self...

[View in documentation](modeling_xlstm.py_docs.md)

### `in_dtype`

Occurrences: 4

Context: ...the last dimension, i.e. HD dimension             in_dtype = x.dtype             if self.force_float32_reduc...

[View in documentation](modeling_xlstm.py_docs.md)

### `in_features`

Occurrences: 13

Context: ...elf.proj_up_gate = nn.Linear(                     in_features=config.hidden_size,                     out_featu...

[View in documentation](modeling_xlstm.py_docs.md)

### `inference_state_dtype`

Occurrences: 2

Context: ...                dtype_state=getattr(torch, config.inference_state_dtype),                 ),                 mlstm_step_k...

[View in documentation](modeling_xlstm.py_docs.md)

### `init_`

Occurrences: 4

Context: ..."""     std = (2 / (5 * dim)) ** (1 / 2)      def init_(tensor):         return init.normal_(tensor, mean...

[View in documentation](modeling_xlstm.py_docs.md)

### `init_functions`

Occurrences: 2

Context: ....com/EleutherAI/gpt-neox/blob/main/megatron/model/init_functions.py     Fills the input Tensor with values accordi...

[View in documentation](modeling_xlstm.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...torch.nn import CrossEntropyLoss  from ... import initialization as init from ...generation import GenerationMixin...

[View in documentation](modeling_xlstm.py_docs.md)

### `input_ids`

Occurrences: 15

Context: ...p. Can be used in a forward method with the next `input_ids` to         avoid providing the old `input_ids`. ...

[View in documentation](modeling_xlstm.py_docs.md)

### `inputs_embeds`

Occurrences: 20

Context: ...t_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.LongTensor] = None,         cache...

[View in documentation](modeling_xlstm.py_docs.md)

### `is_xlstm_available`

Occurrences: 2

Context: ...rt ModelOutput, auto_docstring, can_return_tuple, is_xlstm_available from .configuration_xlstm import xLSTMConfig   if...

[View in documentation](modeling_xlstm.py_docs.md)

### `iter_seq_len`

Occurrences: 3

Context: ...ze             if num_chunks > 0:                 iter_seq_len = chunk_size * num_chunks                 seq_len...

[View in documentation](modeling_xlstm.py_docs.md)

### `k_pad`

Occurrences: 4

Context: ...h_size, nh, S_padded, query.shape[3])             k_pad = key.new_zeros(batch_size, nh, S_padded, key.sha...

[View in documentation](modeling_xlstm.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...avoid providing the old `input_ids`.     """      last_hidden_state: Optional[torch.FloatTensor]     cache_params: Op...

[View in documentation](modeling_xlstm.py_docs.md)

### `last_states`

Occurrences: 2

Context: ...hunks=nc,             eps=eps,         )          last_states = (matC_k_states[:, :, -dhqk:, :], vecN_k_states[...

[View in documentation](modeling_xlstm.py_docs.md)

### `layer_idx`

Occurrences: 8

Context: ...1])                     ]                     for layer_idx, xlstm_block in enumerate(self.blocks):          ...

[View in documentation](modeling_xlstm.py_docs.md)

### `lm_head`

Occurrences: 5

Context: ...  self.backbone = xLSTMModel(config)         self.lm_head = nn.Linear(config.hidden_size, config.vocab_size...

[View in documentation](modeling_xlstm.py_docs.md)

### `local_rnn_state`

Occurrences: 4

Context: ...n_state[layer_idx])):                             local_rnn_state = rnn_state[state_idx]                           ...

[View in documentation](modeling_xlstm.py_docs.md)

### `loss_fct`

Occurrences: 2

Context: ...us()             # Flatten the tokens             loss_fct = CrossEntropyLoss()             loss = loss_fct(...

[View in documentation](modeling_xlstm.py_docs.md)

### `mLSTMBlock`

Occurrences: 2

Context: ...TMRMSNorm     from xlstm.xlstm_large.model import mLSTMBlock, mLSTMStateType, soft_cap      external_xlstm = T...

[View in documentation](modeling_xlstm.py_docs.md)

### `m_initial`

Occurrences: 25

Context: ...n_initial: Optional[torch.Tensor] = None,         m_initial: Optional[torch.Tensor] = None,         return_la...

[View in documentation](modeling_xlstm.py_docs.md)

### `m_state`

Occurrences: 8

Context: ...ey.device, dtype=torch.float32)         )         m_state = (             m_initial             if m_initia...

[View in documentation](modeling_xlstm.py_docs.md)

### `max_batch_size`

Occurrences: 7

Context: ... required to initialize the static cache.         max_batch_size (`int`):             The batch size with which th...

[View in documentation](modeling_xlstm.py_docs.md)

### `max_inference_chunksize`

Occurrences: 8

Context: ...    not self.training             and self.config.max_inference_chunksize < hidden_states.shape[1]             and not outp...

[View in documentation](modeling_xlstm.py_docs.md)

### `max_state`

Occurrences: 2

Context: ...ig_mask_chunk + vecI[:, :, :, None, :]          # max_state intra         vecMintra_k = torch.max(matLogD_chu...

[View in documentation](modeling_xlstm.py_docs.md)

### `max_val`

Occurrences: 2

Context: ... qn_dotproduct = qn_dotproduct.squeeze(2)         max_val = torch.exp(-scaM_state_new)         h_denom = (t...

[View in documentation](modeling_xlstm.py_docs.md)

### `mlstm_backend`

Occurrences: 2

Context: ...self.ogate_act_fn = nn.Sigmoid()             self.mlstm_backend = xLSTMBackend(config=self.config)              s...

[View in documentation](modeling_xlstm.py_docs.md)

### `mlstm_chunkwise_fw`

Occurrences: 1

Context: ...     return matH_out, vecN_out, vecM_out      def mlstm_chunkwise_fw(         query: torch.Tensor,         key: torch....

[View in documentation](modeling_xlstm.py_docs.md)

### `mlstm_chunkwise_kernel`

Occurrences: 8

Context: ...n matH      def wrap_chunkwise_pad_zeros(         mlstm_chunkwise_kernel: Callable,         query: torch.Tensor,         k...

[View in documentation](modeling_xlstm.py_docs.md)

### `mlstm_chunkwise_native_autograd`

Occurrences: 2

Context: ...ple += (None,)          return ret_tuple      def mlstm_chunkwise_native_autograd(         query: torch.Tensor,         key: torch....

[View in documentation](modeling_xlstm.py_docs.md)

### `mlstm_chunkwise_parallel_fw_H`

Occurrences: 3

Context: ...tC_states, vecN_states, scaMinter_states      def mlstm_chunkwise_parallel_fw_H(         matQ: torch.Tensor,         matK: torch....

[View in documentation](modeling_xlstm.py_docs.md)

### `mlstm_chunkwise_recurrent_fw_C`

Occurrences: 3

Context: ...p_value * torch.tanh(values / cap_value)      def mlstm_chunkwise_recurrent_fw_C(         matK: torch.Tensor,         matV: torch....

[View in documentation](modeling_xlstm.py_docs.md)

### `mlstm_layer`

Occurrences: 2

Context: ...ion_force_float32,             )             self.mlstm_layer = xLSTMLayer(config)             self.norm_ffn = ...

[View in documentation](modeling_xlstm.py_docs.md)

### `mlstm_recurrent_sequence_native`

Occurrences: 2

Context: ...ate_new, vecN_state_new, scaM_state_new)      def mlstm_recurrent_sequence_native(         query: torch.Tensor,         key: torch....

[View in documentation](modeling_xlstm.py_docs.md)

### `mlstm_recurrent_step_native`

Occurrences: 3

Context: ...       else:             return matH_out      def mlstm_recurrent_step_native(         query: torch.Tensor,         key: torch....

[View in documentation](modeling_xlstm.py_docs.md)

### `mlstm_sequence_kernel`

Occurrences: 5

Context: ...        mlstm_chunkwise_kernel: Callable,         mlstm_sequence_kernel: Callable,         mlstm_step_kernel: Callable,  ...

[View in documentation](modeling_xlstm.py_docs.md)

### `mlstm_step_kernel`

Occurrences: 4

Context: ...         mlstm_sequence_kernel: Callable,         mlstm_step_kernel: Callable,         query: torch.Tensor,         k...

[View in documentation](modeling_xlstm.py_docs.md)

### `model_inputs`

Occurrences: 6

Context: ...is not None and cache_params is None:             model_inputs = {"inputs_embeds": inputs_embeds}         else: ...

[View in documentation](modeling_xlstm.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_xlstm.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_utils import PreTrainedModel from ...utils import Model...

[View in documentation](modeling_xlstm.py_docs.md)

### `multihead_norm`

Occurrences: 2

Context: ...LSTMBackend(config=self.config)              self.multihead_norm = xLSTMMultiHeadLayerNorm(                 num_he...

[View in documentation](modeling_xlstm.py_docs.md)

### `n_initial`

Occurrences: 25

Context: ...c_initial: Optional[torch.Tensor] = None,         n_initial: Optional[torch.Tensor] = None,         m_initial...

[View in documentation](modeling_xlstm.py_docs.md)

### `n_layers`

Occurrences: 4

Context: ...std=std)      return init_   def wang_init_method(n_layers, dim):     """     Adapted from https://github.co...

[View in documentation](modeling_xlstm.py_docs.md)

### `n_state`

Occurrences: 8

Context: ...ey.device, dtype=torch.float32)         )         n_state = (             n_initial             if n_initia...

[View in documentation](modeling_xlstm.py_docs.md)

### `named_modules`

Occurrences: 1

Context: ..._map(self, module):         for name, mod in self.named_modules():             if mod is module:                 ...

[View in documentation](modeling_xlstm.py_docs.md)

### `new_embedding`

Occurrences: 2

Context: ...lf.embeddings      def set_input_embeddings(self, new_embedding):         self.embeddings = new_embedding      @c...

[View in documentation](modeling_xlstm.py_docs.md)

### `new_embeddings`

Occurrences: 4

Context: ...self.lm_head      def set_output_embeddings(self, new_embeddings):         self.lm_head = new_embeddings      def ...

[View in documentation](modeling_xlstm.py_docs.md)

### `new_zeros`

Occurrences: 5

Context: ...hunk_size) * chunk_size             q_pad = query.new_zeros(batch_size, nh, S_padded, query.shape[3])        ...

[View in documentation](modeling_xlstm.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...        return name         return ""      @torch.no_grad()     def _init_weights(self, module):         if...

[View in documentation](modeling_xlstm.py_docs.md)

### `norm_eps`

Occurrences: 4

Context: ...config.num_heads,                 eps=self.config.norm_eps,                 use_weight=True,                ...

[View in documentation](modeling_xlstm.py_docs.md)

### `norm_ffn`

Occurrences: 2

Context: ...mlstm_layer = xLSTMLayer(config)             self.norm_ffn = xLSTMRMSNorm(                 num_features=conf...

[View in documentation](modeling_xlstm.py_docs.md)

### `norm_mlstm`

Occurrences: 2

Context: ...            self.config = config             self.norm_mlstm = xLSTMRMSNorm(                 num_features=conf...

[View in documentation](modeling_xlstm.py_docs.md)

### `num_blocks`

Occurrences: 2

Context: ....__init__(config)         # use embbeding_dim and num_blocks once here to make use of them         self.embedd...

[View in documentation](modeling_xlstm.py_docs.md)

### `num_chunks`

Occurrences: 12

Context: ...at] = None,         chunk_size: int = 64,         num_chunks: int = 1,     ) -> tuple[torch.Tensor, torch.Tens...

[View in documentation](modeling_xlstm.py_docs.md)

### `num_features`

Occurrences: 11

Context: ...of the last dimension.          Args:             num_features: The number of features in the input tensor.     ...

[View in documentation](modeling_xlstm.py_docs.md)

### `num_heads`

Occurrences: 28

Context: ...) of the input tensor.          Args:             num_heads: The number of heads.             head_dim: The h...

[View in documentation](modeling_xlstm.py_docs.md)

### `num_hidden_layers`

Occurrences: 3

Context: ...(dim=module.weight.shape[1], n_layers=self.config.num_hidden_layers)(module.weight)             elif "out_proj" in se...

[View in documentation](modeling_xlstm.py_docs.md)

### `o_preact`

Occurrences: 3

Context: ...                value = self.v(x)                 o_preact = self.ogate_preact(x)                 i_preact =...

[View in documentation](modeling_xlstm.py_docs.md)

### `ogate_act_fn`

Occurrences: 2

Context: ...   bias=True,                 )              self.ogate_act_fn = nn.Sigmoid()             self.mlstm_backend = x...

[View in documentation](modeling_xlstm.py_docs.md)

### `ogate_preact`

Occurrences: 2

Context: ...use_bias,                 )                  self.ogate_preact = nn.Linear(                     in_features=self...

[View in documentation](modeling_xlstm.py_docs.md)

### `ones_like`

Occurrences: 2

Context: ...            init.copy_(module.bias, -10.0 * torch.ones_like(module.bias))                 elif "fgate" in sel...

[View in documentation](modeling_xlstm.py_docs.md)

### `out_features`

Occurrences: 13

Context: ..._features=config.hidden_size,                     out_features=self.up_proj_dim,                     bias=self.c...

[View in documentation](modeling_xlstm.py_docs.md)

### `out_norm`

Occurrences: 2

Context: ... for _ in range(config.num_blocks)])         self.out_norm = xLSTMRMSNorm(config.hidden_size, eps=config.nor...

[View in documentation](modeling_xlstm.py_docs.md)

### `out_proj`

Occurrences: 3

Context: ...ion_force_float32,             )             self.out_proj = nn.Linear(                 in_features=self.v_d...

[View in documentation](modeling_xlstm.py_docs.md)

### `output_hidden_states`

Occurrences: 12

Context: ...        use_cache: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         **kwargs,     ) -...

[View in documentation](modeling_xlstm.py_docs.md)

### `output_logit_soft_cap`

Occurrences: 2

Context: ...s.shape[1])],                         self.config.output_logit_soft_cap,                     )                     offset...

[View in documentation](modeling_xlstm.py_docs.md)

### `partial`

Occurrences: 6

Context: ...ons.abc import Callable     from functools import partial     from typing import Literal      from .configu...

[View in documentation](modeling_xlstm.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_xlstm.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 1

Context: ...one.set_input_embeddings(new_embeddings)      def prepare_inputs_for_generation(         self,         input_ids,         attenti...

[View in documentation](modeling_xlstm.py_docs.md)

### `proj_down`

Occurrences: 3

Context: ...fig.use_bias,                 )              self.proj_down = nn.Linear(                 in_features=self.up_...

[View in documentation](modeling_xlstm.py_docs.md)

### `proj_up`

Occurrences: 2

Context: ....use_bias,                 )                 self.proj_up = nn.Linear(                     in_features=conf...

[View in documentation](modeling_xlstm.py_docs.md)

### `proj_up_gate`

Occurrences: 2

Context: ...fig.weight_mode == "single":                 self.proj_up_gate = nn.Linear(                     in_features=conf...

[View in documentation](modeling_xlstm.py_docs.md)

### `proj_up_gate_z`

Occurrences: 2

Context: ...nfig.weight_mode == "fused":                 self.proj_up_gate_z = nn.Linear(                     in_features=conf...

[View in documentation](modeling_xlstm.py_docs.md)

### `q_pad`

Occurrences: 4

Context: ...size - 1) // chunk_size) * chunk_size             q_pad = query.new_zeros(batch_size, nh, S_padded, query...

[View in documentation](modeling_xlstm.py_docs.md)

### `qk_dim`

Occurrences: 7

Context: ...dden_size * config.v_dim_factor)             self.qk_dim = int(config.hidden_size * config.qk_dim_factor) ...

[View in documentation](modeling_xlstm.py_docs.md)

### `qk_dim_factor`

Occurrences: 1

Context: ...    self.qk_dim = int(config.hidden_size * config.qk_dim_factor)              if self.config.weight_mode == "sing...

[View in documentation](modeling_xlstm.py_docs.md)

### `qk_head_dim`

Occurrences: 2

Context: ...        [max_batch_size, config.num_heads, config.qk_head_dim, config.v_head_dim],                     dtype=dt...

[View in documentation](modeling_xlstm.py_docs.md)

### `qk_scale`

Occurrences: 19

Context: ...r_initial: Optional[torch.Tensor] = None,         qk_scale: Optional[float] = None,         chunk_size: int ...

[View in documentation](modeling_xlstm.py_docs.md)

### `qkv_opreact`

Occurrences: 4

Context: ...nfig.weight_mode == "fused":                 self.qkv_opreact = nn.Linear(                     in_features=self...

[View in documentation](modeling_xlstm.py_docs.md)

### `qn_dotproduct`

Occurrences: 4

Context: ...= h_num.squeeze(2).to(dtype=dtype_state)          qn_dotproduct = vecQ_scaled[:, :, None, :] @ vecN_state_new[:, ...

[View in documentation](modeling_xlstm.py_docs.md)

### `remaining_seq_len`

Occurrences: 4

Context: ... []             seq_len_start_idx = 0             remaining_seq_len = sequence_length - seq_len_start_idx            ...

[View in documentation](modeling_xlstm.py_docs.md)

### `reset`

Occurrences: 1

Context: ...ange(config.num_hidden_layers)         }      def reset(self):         self.rnn_state = {             lay...

[View in documentation](modeling_xlstm.py_docs.md)

### `ret_tuple`

Occurrences: 6

Context: ...hunks=nc,             eps=eps,         )          ret_tuple = (matH_out, vecN_out, vecM_out)         if retur...

[View in documentation](modeling_xlstm.py_docs.md)

### `return_all_states`

Occurrences: 2

Context: ...        return_last_states: bool = False,         return_all_states: bool = False,         chunk_size: int = 64,     ...

[View in documentation](modeling_xlstm.py_docs.md)

### `return_last_states`

Occurrences: 25

Context: ...        qk_scale: Optional[float] = None,         return_last_states: bool = False,         return_all_states: bool = ...

[View in documentation](modeling_xlstm.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...     >>> inputs = tokenizer(text="I am an xLSTM", return_tensors="pt")          >>> # Prepare a cache class and pa...

[View in documentation](modeling_xlstm.py_docs.md)

### `rnn_state`

Occurrences: 16

Context: ...= dtype         self.config = config         self.rnn_state = {             layer: (                 torch.ze...

[View in documentation](modeling_xlstm.py_docs.md)

### `rnn_state_initial`

Occurrences: 2

Context: ...l_rnn_state)                         cache_params.rnn_state_initial = False                     final_state[         ...

[View in documentation](modeling_xlstm.py_docs.md)

### `round_up_to_next_multiple_of`

Occurrences: 2

Context: ...ort Literal      from .configuration_xlstm import round_up_to_next_multiple_of      mLSTMLayerStateType = tuple[torch.Tensor, to...

[View in documentation](modeling_xlstm.py_docs.md)

### `scratch`

Occurrences: 1

Context: ...    # This should as well support generation from scratch with the [BOS] token inserted first.             ...

[View in documentation](modeling_xlstm.py_docs.md)

### `seq_len_idx`

Occurrences: 6

Context: ...seq_len = chunk_size * num_chunks                 seq_len_idx = seq_len_start_idx + iter_seq_len               ...

[View in documentation](modeling_xlstm.py_docs.md)

### `seq_len_start_idx`

Occurrences: 15

Context: ...gth in chunks             h_outs = []             seq_len_start_idx = 0             remaining_seq_len = sequence_leng...

[View in documentation](modeling_xlstm.py_docs.md)

### `seqlen_offset`

Occurrences: 3

Context: ...e the same as the layer.      Attributes:         seqlen_offset: int         dtype: torch.dtype      Example:    ...

[View in documentation](modeling_xlstm.py_docs.md)

### `sequence_kernel_fn`

Occurrences: 2

Context: ... mlstm_chunkwise_native_autograd             self.sequence_kernel_fn = mlstm_recurrent_sequence_native             sel...

[View in documentation](modeling_xlstm.py_docs.md)

### `sequence_length`

Occurrences: 51

Context: ...r, torch.Tensor]],     ]:         batch_size, nh, sequence_length, dhqk = query.shape         if sequence_length % ...

[View in documentation](modeling_xlstm.py_docs.md)

### `set_input_embeddings`

Occurrences: 3

Context: ...gs(self):         return self.embeddings      def set_input_embeddings(self, new_embedding):         self.embeddings = n...

[View in documentation](modeling_xlstm.py_docs.md)

### `set_output_embeddings`

Occurrences: 1

Context: ...dings(self):         return self.lm_head      def set_output_embeddings(self, new_embeddings):         self.lm_head = new...

[View in documentation](modeling_xlstm.py_docs.md)

### `shift_labels`

Occurrences: 2

Context: ...ts = logits[..., :-1, :].contiguous()             shift_labels = labels[..., 1:].contiguous()             # Flat...

[View in documentation](modeling_xlstm.py_docs.md)

### `shift_logits`

Occurrences: 3

Context: ...o that tokens < nstate predict nstate             shift_logits = logits[..., :-1, :].contiguous()             sh...

[View in documentation](modeling_xlstm.py_docs.md)

### `small_init_method`

Occurrences: 3

Context: ... x = x + x_ffn              return x, state   def small_init_method(dim):     """     Adapted from: https://github.co...

[View in documentation](modeling_xlstm.py_docs.md)

### `soft_cap`

Occurrences: 7

Context: ...tm_large.model import mLSTMBlock, mLSTMStateType, soft_cap      external_xlstm = True      class xLSTMBlock(...

[View in documentation](modeling_xlstm.py_docs.md)

### `state_idx`

Occurrences: 6

Context: ...                    )                         for state_idx in range(len(cache_params.rnn_state[layer_idx])):...

[View in documentation](modeling_xlstm.py_docs.md)

### `step_kernel_fn`

Occurrences: 2

Context: ... mlstm_recurrent_sequence_native             self.step_kernel_fn = mlstm_recurrent_step_native              self._...

[View in documentation](modeling_xlstm.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...kbone"     _no_split_modules = ["xLSTMBlock"]     supports_gradient_checkpointing = True     _is_stateful = True      def _module_n...

[View in documentation](modeling_xlstm.py_docs.md)

### `tensor_split`

Occurrences: 3

Context: ...proj_up_gate_z(x)                 gate, z = torch.tensor_split(x, (self.up_proj_dim,), dim=-1)                 x...

[View in documentation](modeling_xlstm.py_docs.md)

### `torch`

Occurrences: 242

Context: ...aclass from typing import Optional, Union  import torch import torch.nn.functional as F from torch import...

[View in documentation](modeling_xlstm.py_docs.md)

### `torch.nn`

Occurrences: 4

Context: ...yping import Optional, Union  import torch import torch.nn.functional as F from torch import nn from torch.n...

[View in documentation](modeling_xlstm.py_docs.md)

### `torch.nn.functional`

Occurrences: 2

Context: ...yping import Optional, Union  import torch import torch.nn.functional as F from torch import nn from torch.nn import Cr...

[View in documentation](modeling_xlstm.py_docs.md)

### `train_kernel_fn`

Occurrences: 4

Context: ...turn_last_states=True,             )              train_kernel_fn = partial(                 self.chunkwise_kernel_...

[View in documentation](modeling_xlstm.py_docs.md)

### `train_with_padding`

Occurrences: 2

Context: ...t_states                  if self.config.mode == "train_with_padding":                     if return_last_states:     ...

[View in documentation](modeling_xlstm.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...     Example:          ```python         >>> from transformers import AutoTokenizer, xLSTMForCausalLM, xLSTMCach...

[View in documentation](modeling_xlstm.py_docs.md)

### `typing`

Occurrences: 2

Context: ...Model."""  from dataclasses import dataclass from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_xlstm.py_docs.md)

### `up_proj_dim`

Occurrences: 6

Context: ...           self.config = config              self.up_proj_dim = round_up_to_next_multiple_of(                 c...

[View in documentation](modeling_xlstm.py_docs.md)

### `use_bias`

Occurrences: 22

Context: ...t: Whether to use a learnable weight.             use_bias: Whether to use a learnable bias.             for...

[View in documentation](modeling_xlstm.py_docs.md)

### `use_cache`

Occurrences: 18

Context: ...puts = model(**inputs, cache_params=cache_params, use_cache=True)         >>> outputs.cache_params         xL...

[View in documentation](modeling_xlstm.py_docs.md)

### `use_weight`

Occurrences: 9

Context: ...mall value to avoid division by zero.             use_weight: Whether to use a learnable weight.             u...

[View in documentation](modeling_xlstm.py_docs.md)

### `v_dim`

Occurrences: 8

Context: ...           self.config = config              self.v_dim = int(config.hidden_size * config.v_dim_factor)  ...

[View in documentation](modeling_xlstm.py_docs.md)

### `v_dim_factor`

Occurrences: 1

Context: ...     self.v_dim = int(config.hidden_size * config.v_dim_factor)             self.qk_dim = int(config.hidden_size...

[View in documentation](modeling_xlstm.py_docs.md)

### `v_head_dim`

Occurrences: 1

Context: ...ize, config.num_heads, config.qk_head_dim, config.v_head_dim],                     dtype=dtype,               ...

[View in documentation](modeling_xlstm.py_docs.md)

### `v_pad`

Occurrences: 4

Context: ...tch_size, nh, S_padded, key.shape[3])             v_pad = value.new_zeros(batch_size, nh, S_padded, value...

[View in documentation](modeling_xlstm.py_docs.md)

### `vocab_size`

Occurrences: 3

Context: ...hem         self.embeddings = nn.Embedding(config.vocab_size, config.embedding_dim)         self.blocks = nn.M...

[View in documentation](modeling_xlstm.py_docs.md)

### `wang_init_method`

Occurrences: 3

Context: ...ensor, mean=0.0, std=std)      return init_   def wang_init_method(n_layers, dim):     """     Adapted from https://...

[View in documentation](modeling_xlstm.py_docs.md)

### `weight_mode`

Occurrences: 10

Context: ...ple_of,             )              if self.config.weight_mode == "single":                 self.proj_up_gate = ...

[View in documentation](modeling_xlstm.py_docs.md)

### `with_padding`

Occurrences: 1

Context: ...=config.chunk_size,             )             if "with_padding" in config.mode:                 train_kernel_fn ...

[View in documentation](modeling_xlstm.py_docs.md)

### `wrap_chunkwise_arbitrary_sequence_length`

Occurrences: 2

Context: ..., :, :S_unpadded, :]         return matH      def wrap_chunkwise_arbitrary_sequence_length(         mlstm_chunkwise_kernel: Callable,       ...

[View in documentation](modeling_xlstm.py_docs.md)

### `wrap_chunkwise_pad_zeros`

Occurrences: 2

Context: ...e)         else:             return matH      def wrap_chunkwise_pad_zeros(         mlstm_chunkwise_kernel: Callable,       ...

[View in documentation](modeling_xlstm.py_docs.md)

### `xLSTMBackend`

Occurrences: 2

Context: ...        else:             return h_out      class xLSTMBackend(nn.Module):         """xLSTM Backend Module for P...

[View in documentation](modeling_xlstm.py_docs.md)

### `xLSTMBlock`

Occurrences: 4

Context: ...e, soft_cap      external_xlstm = True      class xLSTMBlock(GradientCheckpointingLayer, mLSTMBlock):         ...

[View in documentation](modeling_xlstm.py_docs.md)

### `xLSTMCache`

Occurrences: 17

Context: ...                 init.zeros_(module.bias)   class xLSTMCache:     """     Cache for xLSTM model which does not...

[View in documentation](modeling_xlstm.py_docs.md)

### `xLSTMCausalLMOutput`

Occurrences: 3

Context: ...tes,         )   @dataclass @auto_docstring class xLSTMCausalLMOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_xlstm.py_docs.md)

### `xLSTMConfig`

Occurrences: 8

Context: ..._xlstm_available from .configuration_xlstm import xLSTMConfig   if is_xlstm_available():     from xlstm.xlstm_l...

[View in documentation](modeling_xlstm.py_docs.md)

### `xLSTMFeedForward`

Occurrences: 2

Context: ...ly_weight_bias(x)             return x      class xLSTMFeedForward(nn.Module):         def __init__(self, config: xL...

[View in documentation](modeling_xlstm.py_docs.md)

### `xLSTMForCausalLM`

Occurrences: 4

Context: ...      >>> from transformers import AutoTokenizer, xLSTMForCausalLM, xLSTMCache          >>> model = xLSTMForCausalLM...

[View in documentation](modeling_xlstm.py_docs.md)

### `xLSTMLayer`

Occurrences: 2

Context: ...self.proj_down(x)             return y      class xLSTMLayer(nn.Module):         def __init__(self, config: xL...

[View in documentation](modeling_xlstm.py_docs.md)

### `xLSTMModel`

Occurrences: 3

Context: ...orch.FloatTensor]] = None   @auto_docstring class xLSTMModel(xLSTMPreTrainedModel):     def __init__(self, con...

[View in documentation](modeling_xlstm.py_docs.md)

### `xLSTMMultiHeadLayerNorm`

Occurrences: 2

Context: ...ly_weight_bias(x)             return x      class xLSTMMultiHeadLayerNorm(nn.Module):         """Multi-head version of the ...

[View in documentation](modeling_xlstm.py_docs.md)

### `xLSTMOutput`

Occurrences: 3

Context: ...tate         }   @dataclass @auto_docstring class xLSTMOutput(ModelOutput):     r"""     cache_params (`xLSTMCa...

[View in documentation](modeling_xlstm.py_docs.md)

### `xLSTMPreTrainedModel`

Occurrences: 4

Context: ...sor, mean=0.0, std=std)      return init_   class xLSTMPreTrainedModel(PreTrainedModel):     """     An abstract class f...

[View in documentation](modeling_xlstm.py_docs.md)

### `xLSTMRMSNorm`

Occurrences: 6

Context: ...   from xlstm.xlstm_large.model import RMSNorm as xLSTMRMSNorm     from xlstm.xlstm_large.model import mLSTMBloc...

[View in documentation](modeling_xlstm.py_docs.md)

### `x_centered`

Occurrences: 2

Context: ...ctions:                 x = x.float()             x_centered = x - x.mean(dim=-1, keepdim=True)             y ...

[View in documentation](modeling_xlstm.py_docs.md)

### `x_ffn`

Occurrences: 4

Context: ..., state)             x = x + x_mlstm              x_ffn = self.norm_ffn(x)             x_ffn = self.ffn(x...

[View in documentation](modeling_xlstm.py_docs.md)

### `x_mlstm`

Occurrences: 4

Context: ... tuple[torch.Tensor, mLSTMStateType]:             x_mlstm = self.norm_mlstm(x)             x_mlstm, state =...

[View in documentation](modeling_xlstm.py_docs.md)

### `xlstm.xlstm_large.model`

Occurrences: 2

Context: ...t xLSTMConfig   if is_xlstm_available():     from xlstm.xlstm_large.model import RMSNorm as xLSTMRMSNorm     from xlstm.xls...

[View in documentation](modeling_xlstm.py_docs.md)

### `xlstm_block`

Occurrences: 4

Context: ...             ]                     for layer_idx, xlstm_block in enumerate(self.blocks):                       ...

[View in documentation](modeling_xlstm.py_docs.md)

### `xlstm_large`

Occurrences: 2

Context: ...MConfig   if is_xlstm_available():     from xlstm.xlstm_large.model import RMSNorm as xLSTMRMSNorm     from xls...

[View in documentation](modeling_xlstm.py_docs.md)

### `xlstm_outputs`

Occurrences: 4

Context: ... that carries the RNN states.         """         xlstm_outputs = self.backbone(             input_ids,          ...

[View in documentation](modeling_xlstm.py_docs.md)

### `zeros_like`

Occurrences: 4

Context: ...te = {             layer: (                 torch.zeros_like(self.rnn_state[layer][0]),                 torch....

[View in documentation](modeling_xlstm.py_docs.md)

