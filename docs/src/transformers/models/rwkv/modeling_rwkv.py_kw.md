# Keywords: modeling_rwkv.py

**File**: `src/transformers/models/rwkv/modeling_rwkv.py`
**Keywords extracted**: 160

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 2

Context: ...ds`.              Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_rwkv.py_docs.md)

### `FloatTensor`

Occurrences: 19

Context: ...lOutput):     r"""     state (list of five `torch.FloatTensor` of shape `(batch_size, hidden_size, num_hidden_l...

[View in documentation](modeling_rwkv.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ... initialization as init from ...generation import GenerationMixin from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_rwkv.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...rt GenerationMixin from ...modeling_layers import GradientCheckpointingLayer from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_rwkv.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 Bo Peng and HuggingFace Inc. team. # Copyright (c) 2018, NVIDIA CORPORATI...

[View in documentation](modeling_rwkv.py_docs.md)

### `ImportError`

Occurrences: 2

Context: ...     if not is_kernels_available():         raise ImportError("kernels is not installed, please install it with...

[View in documentation](modeling_rwkv.py_docs.md)

### `LayerNorm`

Occurrences: 5

Context: ...   if layer_id == 0:             self.pre_ln = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_epsilon...

[View in documentation](modeling_rwkv.py_docs.md)

### `LongTensor`

Occurrences: 8

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.L...

[View in documentation](modeling_rwkv.py_docs.md)

### `ModelOutput`

Occurrences: 3

Context: ...import PreTrainedModel from ...utils import (     ModelOutput,     auto_docstring,     is_bitsandbytes_availabl...

[View in documentation](modeling_rwkv.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...ize, config.hidden_size)         self.blocks = nn.ModuleList([RwkvBlock(config, layer_id=idx) for idx in range...

[View in documentation](modeling_rwkv.py_docs.md)

### `Optional`

Occurrences: 27

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_rwkv.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...tCheckpointingLayer from ...modeling_utils import PreTrainedModel from ...utils import (     ModelOutput,     auto_...

[View in documentation](modeling_rwkv.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 4

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_rwkv.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch RWKV model."""  import math from dataclasses impo...

[View in documentation](modeling_rwkv.py_docs.md)

### `RwkvBlock`

Occurrences: 3

Context: ...         return receptance * value, state   class RwkvBlock(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_rwkv.py_docs.md)

### `RwkvCausalLMOutput`

Occurrences: 3

Context: ...odel (or autoregressive) outputs.     """ ) class RwkvCausalLMOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_rwkv.py_docs.md)

### `RwkvConfig`

Occurrences: 2

Context: ...e,     logging, ) from .configuration_rwkv import RwkvConfig   logger = logging.get_logger(__name__)   rwkv_cu...

[View in documentation](modeling_rwkv.py_docs.md)

### `RwkvFeedForward`

Occurrences: 3

Context: ...urn self.output(receptance * rwkv), state   class RwkvFeedForward(nn.Module):     def __init__(self, config, layer_...

[View in documentation](modeling_rwkv.py_docs.md)

### `RwkvForCausalLM`

Occurrences: 2

Context: ...ied to the input     embeddings).     """ ) class RwkvForCausalLM(RwkvPreTrainedModel, GenerationMixin):     _tied_...

[View in documentation](modeling_rwkv.py_docs.md)

### `RwkvLinearAttention`

Occurrences: 2

Context: ...da_kernel.max_seq_length = context_length   class RwkvLinearAttention(torch.autograd.Function):     @staticmethod     d...

[View in documentation](modeling_rwkv.py_docs.md)

### `RwkvModel`

Occurrences: 3

Context: ...FloatTensor, ...]] = None   @auto_docstring class RwkvModel(RwkvPreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_rwkv.py_docs.md)

### `RwkvOutput`

Occurrences: 3

Context: ...Class for the RWKV model outputs.     """ ) class RwkvOutput(ModelOutput):     r"""     state (list of five `t...

[View in documentation](modeling_rwkv.py_docs.md)

### `RwkvPreTrainedModel`

Occurrences: 4

Context: ...)          return outputs   @auto_docstring class RwkvPreTrainedModel(PreTrainedModel):     config: RwkvConfig     base...

[View in documentation](modeling_rwkv.py_docs.md)

### `RwkvSelfAttention`

Occurrences: 3

Context: ...e_first, key, value, state, return_state)   class RwkvSelfAttention(nn.Module):     def __init__(self, config, layer_...

[View in documentation](modeling_rwkv.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...ing head (scores for each vocabulary token before SoftMax).     state (list of five `torch.FloatTensor` of ...

[View in documentation](modeling_rwkv.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...wkv_cuda_kernel.max_seq_length:             raise ValueError(                 f"Cannot process a batch with {s...

[View in documentation](modeling_rwkv.py_docs.md)

### `__init__`

Occurrences: 10

Context: ...te)   class RwkvSelfAttention(nn.Module):     def __init__(self, config, layer_id=0):         super().__init...

[View in documentation](modeling_rwkv.py_docs.md)

### `_bnb_4bit_dequantize_and_rescale`

Occurrences: 3

Context: ... "quant_state"):                             self._bnb_4bit_dequantize_and_rescale(block.attention.output, block_id)                ...

[View in documentation](modeling_rwkv.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ..._is_stateful = True      @torch.no_grad()     def _init_weights(self, module: nn.Module):         """Initialize t...

[View in documentation](modeling_rwkv.py_docs.md)

### `_rescale_layers`

Occurrences: 2

Context: ...ing == self.layers_are_rescaled:             self._rescale_layers()          if input_ids is not None and inputs_em...

[View in documentation](modeling_rwkv.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...tions = () if output_attentions else None         all_hidden_states = () if output_hidden_states else None         fo...

[View in documentation](modeling_rwkv.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...e          hidden_states = inputs_embeds          all_self_attentions = () if output_attentions else None         all_h...

[View in documentation](modeling_rwkv.py_docs.md)

### `attention_hidden_size`

Occurrences: 16

Context: ...         hidden_size = config.hidden_size         attention_hidden_size = (             config.attention_hidden_size if c...

[View in documentation](modeling_rwkv.py_docs.md)

### `attention_mask`

Occurrences: 4

Context: ...t_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.LongTensor] = None,         input...

[View in documentation](modeling_rwkv.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ...Model from ...utils import (     ModelOutput,     auto_docstring,     is_bitsandbytes_available,     is_kernels_av...

[View in documentation](modeling_rwkv.py_docs.md)

### `backward`

Occurrences: 2

Context: ...    @staticmethod     # g stands for grad     def backward(ctx, g_output, g_state=None):         input_dtype...

[View in documentation](modeling_rwkv.py_docs.md)

### `backward_func`

Occurrences: 2

Context: ...:             g_output = g_output.float()         backward_func = rwkv_cuda_kernel.backward_bf16 if input_dtype =...

[View in documentation](modeling_rwkv.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...odel(PreTrainedModel):     config: RwkvConfig     base_model_prefix = "rwkv"     _no_split_modules = ["RwkvBlock"]   ...

[View in documentation](modeling_rwkv.py_docs.md)

### `batch_size`

Occurrences: 12

Context: ..., value, state=None, return_state=False):         batch_size, seq_len, hidden_size = key.size()         if seq...

[View in documentation](modeling_rwkv.py_docs.md)

### `bitsandbytes`

Occurrences: 2

Context: ...():             raise ImportError("Please install bitsandbytes to use this method.")         import bitsandbytes...

[View in documentation](modeling_rwkv.py_docs.md)

### `block_id`

Occurrences: 11

Context: ...        with torch.no_grad():                 for block_id, block in enumerate(self.blocks):                ...

[View in documentation](modeling_rwkv.py_docs.md)

### `configuration_rwkv`

Occurrences: 1

Context: ...    is_torch_cuda_available,     logging, ) from .configuration_rwkv import RwkvConfig   logger = logging.get_logger(_...

[View in documentation](modeling_rwkv.py_docs.md)

### `context_length`

Occurrences: 4

Context: ...wkv_cuda_kernel = None   def load_wkv_cuda_kernel(context_length):     global rwkv_cuda_kernel     if not is_kerne...

[View in documentation](modeling_rwkv.py_docs.md)

### `contiguous_format`

Occurrences: 6

Context: ...utput = torch.empty_like(key, memory_format=torch.contiguous_format)         if return_state or state is not None:   ...

[View in documentation](modeling_rwkv.py_docs.md)

### `current_index`

Occurrences: 4

Context: ...     time_decay = -torch.exp(time_decay)      for current_index in range(seq_length):         current_key = key[:...

[View in documentation](modeling_rwkv.py_docs.md)

### `current_key`

Occurrences: 5

Context: ...  for current_index in range(seq_length):         current_key = key[:, current_index].float()         current_v...

[View in documentation](modeling_rwkv.py_docs.md)

### `current_value`

Occurrences: 3

Context: ...rrent_key = key[:, current_index].float()         current_value = value[:, current_index]          # wkv computat...

[View in documentation](modeling_rwkv.py_docs.md)

### `custom_intro`

Occurrences: 3

Context: ...s_(module.bias)   @dataclass @auto_docstring(     custom_intro="""     Class for the RWKV model outputs.     """...

[View in documentation](modeling_rwkv.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...KV model."""  import math from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_rwkv.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...ense. """PyTorch RWKV model."""  import math from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_rwkv.py_docs.md)

### `decay_speed`

Occurrences: 4

Context: ..._weight = time_weight[None, None, :]              decay_speed = [                 -5 + 8 * (h / (attention_hidd...

[View in documentation](modeling_rwkv.py_docs.md)

### `den_state`

Occurrences: 7

Context: ...eros_like(key[:, 0], dtype=torch.float32)         den_state = torch.zeros_like(key[:, 0], dtype=torch.float32...

[View in documentation](modeling_rwkv.py_docs.md)

### `dequant_weights`

Occurrences: 4

Context: ...od.")         import bitsandbytes as bnb          dequant_weights = bnb.functional.dequantize_4bit(target_layer.wei...

[View in documentation](modeling_rwkv.py_docs.md)

### `empty_like`

Occurrences: 5

Context: ...nel will fill this tensor.         output = torch.empty_like(key, memory_format=torch.contiguous_format)      ...

[View in documentation](modeling_rwkv.py_docs.md)

### `extract_key_value`

Occurrences: 2

Context: ... maybe jit, otherwise move inside forward     def extract_key_value(self, hidden, state=None):         # Mix hidden w...

[View in documentation](modeling_rwkv.py_docs.md)

### `feed_forward`

Occurrences: 8

Context: ... RwkvSelfAttention(config, layer_id)         self.feed_forward = RwkvFeedForward(config, layer_id)      def forw...

[View in documentation](modeling_rwkv.py_docs.md)

### `forward`

Occurrences: 10

Context: ...rch.autograd.Function):     @staticmethod     def forward(ctx, time_decay, time_first, key, value, state=No...

[View in documentation](modeling_rwkv.py_docs.md)

### `forward_func`

Occurrences: 5

Context: ...  if key.dtype == torch.bfloat16:                 forward_func = rwkv_cuda_kernel.forward_with_state_bf16       ...

[View in documentation](modeling_rwkv.py_docs.md)

### `forward_with_state`

Occurrences: 1

Context: ...:                 forward_func = rwkv_cuda_kernel.forward_with_state             forward_func(time_decay, time_first, ...

[View in documentation](modeling_rwkv.py_docs.md)

### `from`

Occurrences: 10

Context: ...e License. """PyTorch RWKV model."""  import math from dataclasses import dataclass from typing import O...

[View in documentation](modeling_rwkv.py_docs.md)

### `g_key`

Occurrences: 3

Context: ...t, memory_format=torch.contiguous_format)         g_key = torch.empty_like(key, memory_format=torch.conti...

[View in documentation](modeling_rwkv.py_docs.md)

### `g_output`

Occurrences: 4

Context: ...hod     # g stands for grad     def backward(ctx, g_output, g_state=None):         input_dtype = ctx.input_d...

[View in documentation](modeling_rwkv.py_docs.md)

### `g_state`

Occurrences: 1

Context: ...g stands for grad     def backward(ctx, g_output, g_state=None):         input_dtype = ctx.input_dtype     ...

[View in documentation](modeling_rwkv.py_docs.md)

### `g_time_decay`

Occurrences: 3

Context: ... The CUDA kernel will fill those tensors.         g_time_decay = torch.empty_like(             time_decay,      ...

[View in documentation](modeling_rwkv.py_docs.md)

### `g_time_first`

Occurrences: 3

Context: ...ch.bfloat16 else torch.float32,         )         g_time_first = torch.empty_like(time_first, memory_format=torc...

[View in documentation](modeling_rwkv.py_docs.md)

### `g_value`

Occurrences: 3

Context: ...y, memory_format=torch.contiguous_format)         g_value = torch.empty_like(value, memory_format=torch.con...

[View in documentation](modeling_rwkv.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings      def se...

[View in documentation](modeling_rwkv.py_docs.md)

### `get_kernel`

Occurrences: 2

Context: ... `pip install kernels`")      from kernels import get_kernel      rwkv_cuda_kernel = get_kernel("kernels-commu...

[View in documentation](modeling_rwkv.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...uration_rwkv import RwkvConfig   logger = logging.get_logger(__name__)   rwkv_cuda_kernel = None   def load_wk...

[View in documentation](modeling_rwkv.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_output_embeddings(self):         return self.head      def set_outp...

[View in documentation](modeling_rwkv.py_docs.md)

### `get_seq_length`

Occurrences: 2

Context: ...lues` is `None` else             `past_key_values.get_seq_length()` (`sequence_length` of input past key value sta...

[View in documentation](modeling_rwkv.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...   self.layers_are_rescaled = False          self.gradient_checkpointing = False          # Initialize weights and apply f...

[View in documentation](modeling_rwkv.py_docs.md)

### `hidden_size`

Occurrences: 45

Context: ...return_state=False):         batch_size, seq_len, hidden_size = key.size()         if seq_len > rwkv_cuda_kerne...

[View in documentation](modeling_rwkv.py_docs.md)

### `hidden_states`

Occurrences: 18

Context: ...ate: Optional[list[torch.FloatTensor]] = None     hidden_states: Optional[tuple[torch.FloatTensor, ...]] = None  ...

[View in documentation](modeling_rwkv.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...generation import GenerationMixin...

[View in documentation](modeling_rwkv.py_docs.md)

### `input_dtype`

Occurrences: 11

Context: ...in(hidden_size, 32)}."             )          ctx.input_dtype = key.dtype          if (             time_decay....

[View in documentation](modeling_rwkv.py_docs.md)

### `input_ids`

Occurrences: 28

Context: ...p. Can be used in a forward method with the next `input_ids` to         avoid providing the old `input_ids`. ...

[View in documentation](modeling_rwkv.py_docs.md)

### `input_ids_length`

Occurrences: 4

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, input_ids_length)`):             `input_ids_length` = `sequence_le...

[View in documentation](modeling_rwkv.py_docs.md)

### `inputs_embeds`

Occurrences: 19

Context: ..._mask: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         stat...

[View in documentation](modeling_rwkv.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...`past_key_values`)          # only last token for inputs_ids if the state is passed along.         if state is...

[View in documentation](modeling_rwkv.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ...         hidden_size = config.hidden_size         intermediate_size = (             config.intermediate_size if confi...

[View in documentation](modeling_rwkv.py_docs.md)

### `is_bitsandbytes_available`

Occurrences: 2

Context: ...import (     ModelOutput,     auto_docstring,     is_bitsandbytes_available,     is_kernels_available,     is_ninja_available...

[View in documentation](modeling_rwkv.py_docs.md)

### `is_kernels_available`

Occurrences: 2

Context: ...uto_docstring,     is_bitsandbytes_available,     is_kernels_available,     is_ninja_available,     is_torch_cuda_availa...

[View in documentation](modeling_rwkv.py_docs.md)

### `is_ninja_available`

Occurrences: 2

Context: ...andbytes_available,     is_kernels_available,     is_ninja_available,     is_torch_cuda_available,     logging, ) from...

[View in documentation](modeling_rwkv.py_docs.md)

### `is_torch_cuda_available`

Occurrences: 2

Context: ...is_kernels_available,     is_ninja_available,     is_torch_cuda_available,     logging, ) from .configuration_rwkv import R...

[View in documentation](modeling_rwkv.py_docs.md)

### `kernel_loaded`

Occurrences: 2

Context: ...).__init__()         self.config = config         kernel_loaded = rwkv_cuda_kernel is not None and rwkv_cuda_kern...

[View in documentation](modeling_rwkv.py_docs.md)

### `kernels`

Occurrences: 4

Context: ...s_kernels_available():         raise ImportError("kernels is not installed, please install it with `pip ins...

[View in documentation](modeling_rwkv.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...avoid providing the old `input_ids`.     """      last_hidden_state: Optional[torch.FloatTensor] = None     state: Op...

[View in documentation](modeling_rwkv.py_docs.md)

### `layer_id`

Occurrences: 31

Context: ...ention(nn.Module):     def __init__(self, config, layer_id=0):         super().__init__()         self.confi...

[View in documentation](modeling_rwkv.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 3

Context: ..._ln = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_epsilon)          self.ln1 = nn.LayerNorm(config.hidden_s...

[View in documentation](modeling_rwkv.py_docs.md)

### `layer_state`

Occurrences: 7

Context: ...lf.extract_key_value(hidden, state=state)         layer_state = tuple(s[:, :, self.layer_id] for s in state[2:]...

[View in documentation](modeling_rwkv.py_docs.md)

### `layers_are_rescaled`

Occurrences: 5

Context: ... = nn.LayerNorm(config.hidden_size)          self.layers_are_rescaled = False          self.gradient_checkpointing = Fa...

[View in documentation](modeling_rwkv.py_docs.md)

### `ln_out`

Occurrences: 2

Context: ...in range(config.num_hidden_layers)])         self.ln_out = nn.LayerNorm(config.hidden_size)          self....

[View in documentation](modeling_rwkv.py_docs.md)

### `load_wkv_cuda_kernel`

Occurrences: 2

Context: ..._logger(__name__)   rwkv_cuda_kernel = None   def load_wkv_cuda_kernel(context_length):     global rwkv_cuda_kernel     ...

[View in documentation](modeling_rwkv.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...      return_dict: Optional[bool] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modeling_rwkv.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modeling_rwkv.py_docs.md)

### `math`

Occurrences: 4

Context: ...er the License. """PyTorch RWKV model."""  import math from dataclasses import dataclass from typing imp...

[View in documentation](modeling_rwkv.py_docs.md)

### `max_for_output`

Occurrences: 3

Context: ...dex]          # wkv computation at time t         max_for_output = torch.maximum(max_state, current_key + time_fir...

[View in documentation](modeling_rwkv.py_docs.md)

### `max_for_state`

Occurrences: 4

Context: ...        # Update state for next iteration         max_for_state = torch.maximum(max_state + time_decay, current_k...

[View in documentation](modeling_rwkv.py_docs.md)

### `max_seq_length`

Occurrences: 4

Context: ...el("kernels-community/rwkv")     rwkv_cuda_kernel.max_seq_length = context_length   class RwkvLinearAttention(torc...

[View in documentation](modeling_rwkv.py_docs.md)

### `max_state`

Occurrences: 10

Context: ...eros_like(key[:, 0], dtype=torch.float32)         max_state = torch.zeros_like(key[:, 0], dtype=torch.float32...

[View in documentation](modeling_rwkv.py_docs.md)

### `memory_format`

Occurrences: 6

Context: ...is tensor.         output = torch.empty_like(key, memory_format=torch.contiguous_format)         if return_state ...

[View in documentation](modeling_rwkv.py_docs.md)

### `model_inputs`

Occurrences: 7

Context: ...embeds is not None and state is None:             model_inputs = {"inputs_embeds": inputs_embeds}         else: ...

[View in documentation](modeling_rwkv.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_rwkv.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_utils import PreTrainedModel from ...utils import (    ...

[View in documentation](modeling_rwkv.py_docs.md)

### `new_embeddings`

Occurrences: 4

Context: ...lf.embeddings      def set_input_embeddings(self, new_embeddings):         self.embeddings = new_embeddings      @...

[View in documentation](modeling_rwkv.py_docs.md)

### `no_cuda`

Occurrences: 2

Context: ... key, value, state=None, return_state=False):     no_cuda = any(t.device.type != "cuda" for t in [time_deca...

[View in documentation](modeling_rwkv.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ... CUDA kernel if not executed     # within a torch.no_grad.     _, seq_length, _ = key.size()     output = t...

[View in documentation](modeling_rwkv.py_docs.md)

### `num_hidden_layers`

Occurrences: 13

Context: ...           layer_id = module.layer_id             num_hidden_layers = module.config.num_hidden_layers             hid...

[View in documentation](modeling_rwkv.py_docs.md)

### `num_state`

Occurrences: 7

Context: ...ch.zeros_like(key)      if state is None:         num_state = torch.zeros_like(key[:, 0], dtype=torch.float32...

[View in documentation](modeling_rwkv.py_docs.md)

### `one_token`

Occurrences: 2

Context: ... loop in the CPU version     # in this case).     one_token = key.size(1) == 1     if rwkv_cuda_kernel is Non...

[View in documentation](modeling_rwkv.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...)             init.copy_(module.time_first, torch.ones_like(module.time_first * math.log(0.3) + zigzag))     ...

[View in documentation](modeling_rwkv.py_docs.md)

### `output_attentions`

Occurrences: 14

Context: ...orward(self, hidden, state=None, use_cache=False, output_attentions=False):         if self.layer_id == 0:           ...

[View in documentation](modeling_rwkv.py_docs.md)

### `output_hidden_states`

Occurrences: 11

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_rwkv.py_docs.md)

### `past_key_values`

Occurrences: 7

Context: ...       `input_ids_length` = `sequence_length` if `past_key_values` is `None` else             `past_key_values.get_...

[View in documentation](modeling_rwkv.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_rwkv.py_docs.md)

### `pre_ln`

Occurrences: 2

Context: ...er_id          if layer_id == 0:             self.pre_ln = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_rwkv.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 1

Context: ...ngs):         self.head = new_embeddings      def prepare_inputs_for_generation(self, input_ids, state=None, inputs_embeds=None, ...

[View in documentation](modeling_rwkv.py_docs.md)

### `quant_state`

Occurrences: 2

Context: ...     elif hasattr(block.attention.output.weight, "quant_state"):                             self._bnb_4bit_deq...

[View in documentation](modeling_rwkv.py_docs.md)

### `quant_weight`

Occurrences: 2

Context: ...yway and to avoid         # bugs with bnb         quant_weight = bnb.nn.Params4bit(dequant_weights.to("cpu"), re...

[View in documentation](modeling_rwkv.py_docs.md)

### `real_denominator_state`

Occurrences: 1

Context: ...state = num_state * torch.exp(max_state)     #    real_denominator_state = den_state * torch.exp(max_state)      time_deca...

[View in documentation](modeling_rwkv.py_docs.md)

### `real_numerator_state`

Occurrences: 1

Context: ...te = state     # For numerical stability     #    real_numerator_state = num_state * torch.exp(max_state)     #    real_...

[View in documentation](modeling_rwkv.py_docs.md)

### `requires_grad`

Occurrences: 2

Context: ... this will create an overhead :/         # We set requires_grad=False as we cannot compute gradients on top of 4b...

[View in documentation](modeling_rwkv.py_docs.md)

### `rescale_every`

Occurrences: 10

Context: ...yers_are_rescaled                 and self.config.rescale_every > 0                 and (idx + 1) % self.config.r...

[View in documentation](modeling_rwkv.py_docs.md)

### `return_dict`

Occurrences: 12

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,     ) -> Union[tuple, Rwk...

[View in documentation](modeling_rwkv.py_docs.md)

### `return_state`

Occurrences: 9

Context: ..., time_decay, time_first, key, value, state=None, return_state=False):         batch_size, seq_len, hidden_size ...

[View in documentation](modeling_rwkv.py_docs.md)

### `rwkv_cuda_kernel`

Occurrences: 15

Context: ...vConfig   logger = logging.get_logger(__name__)   rwkv_cuda_kernel = None   def load_wkv_cuda_kernel(context_length)...

[View in documentation](modeling_rwkv.py_docs.md)

### `rwkv_linear_attention`

Occurrences: 2

Context: ...state, max_state]      return output, state   def rwkv_linear_attention(time_decay, time_first, key, value, state=None, r...

[View in documentation](modeling_rwkv.py_docs.md)

### `rwkv_linear_attention_cpu`

Occurrences: 2

Context: ...          None,             None,         )   def rwkv_linear_attention_cpu(time_decay, time_first, key, value, state=None, r...

[View in documentation](modeling_rwkv.py_docs.md)

### `rwkv_outputs`

Occurrences: 6

Context: ...ot None else self.config.use_return_dict          rwkv_outputs = self.rwkv(             input_ids,             i...

[View in documentation](modeling_rwkv.py_docs.md)

### `save_for_backward`

Occurrences: 1

Context: ...cay, time_first, key, value, output)          ctx.save_for_backward(time_decay, time_first, key, value, output)      ...

[View in documentation](modeling_rwkv.py_docs.md)

### `saved_tensors`

Occurrences: 1

Context: ... time_decay, time_first, key, value, output = ctx.saved_tensors         # The CUDA kernel will fill those tensors...

[View in documentation](modeling_rwkv.py_docs.md)

### `seq_len`

Occurrences: 3

Context: ...te=None, return_state=False):         batch_size, seq_len, hidden_size = key.size()         if seq_len > rw...

[View in documentation](modeling_rwkv.py_docs.md)

### `seq_length`

Occurrences: 2

Context: ...not executed     # within a torch.no_grad.     _, seq_length, _ = key.size()     output = torch.zeros_like(key...

[View in documentation](modeling_rwkv.py_docs.md)

### `sequence_length`

Occurrences: 6

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores ...

[View in documentation](modeling_rwkv.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...gs(self):         return self.embeddings      def set_input_embeddings(self, new_embeddings):         self.embeddings = ...

[View in documentation](modeling_rwkv.py_docs.md)

### `set_output_embeddings`

Occurrences: 1

Context: ...beddings(self):         return self.head      def set_output_embeddings(self, new_embeddings):         self.head = new_em...

[View in documentation](modeling_rwkv.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_rwkv.py_docs.md)

### `state_input_ids`

Occurrences: 2

Context: ...        `input_ids` provided as if the model add `state_input_ids + input_ids` as context).         use_cache (`boo...

[View in documentation](modeling_rwkv.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...n_fp32_modules = ["time_decay", "time_first"]     supports_gradient_checkpointing = True     _is_stateful = True      @torch.no_gra...

[View in documentation](modeling_rwkv.py_docs.md)

### `target_layer`

Occurrences: 4

Context: ...g      def _bnb_4bit_dequantize_and_rescale(self, target_layer, block_id):         r"""         Perform the dequ...

[View in documentation](modeling_rwkv.py_docs.md)

### `time_decay`

Occurrences: 25

Context: ...Function):     @staticmethod     def forward(ctx, time_decay, time_first, key, value, state=None, return_state...

[View in documentation](modeling_rwkv.py_docs.md)

### `time_first`

Occurrences: 26

Context: ...   @staticmethod     def forward(ctx, time_decay, time_first, key, value, state=None, return_state=False):    ...

[View in documentation](modeling_rwkv.py_docs.md)

### `time_mix_key`

Occurrences: 12

Context: ...torch.empty(attention_hidden_size))          self.time_mix_key = nn.Parameter(torch.empty(1, 1, hidden_size))   ...

[View in documentation](modeling_rwkv.py_docs.md)

### `time_mix_receptance`

Occurrences: 8

Context: ...eter(torch.empty(1, 1, hidden_size))         self.time_mix_receptance = nn.Parameter(torch.empty(1, 1, hidden_size))   ...

[View in documentation](modeling_rwkv.py_docs.md)

### `time_mix_value`

Occurrences: 4

Context: ...eter(torch.empty(1, 1, hidden_size))         self.time_mix_value = nn.Parameter(torch.empty(1, 1, hidden_size))   ...

[View in documentation](modeling_rwkv.py_docs.md)

### `time_shift`

Occurrences: 4

Context: ...ter(torch.empty(1, 1, hidden_size))          self.time_shift = nn.ZeroPad2d((0, 0, 1, -1))         self.key = ...

[View in documentation](modeling_rwkv.py_docs.md)

### `time_weight`

Occurrences: 11

Context: ...r_id / num_hidden_layers)  # 1 to ~0              time_weight = torch.tensor(                 [i / hidden_size ...

[View in documentation](modeling_rwkv.py_docs.md)

### `torch`

Occurrences: 97

Context: ...aclass from typing import Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_rwkv.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport math from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_rwkv.py_docs.md)

### `use_cache`

Occurrences: 26

Context: ... state      def forward(self, hidden, state=None, use_cache=False):         receptance, key, value, state = s...

[View in documentation](modeling_rwkv.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if attention_mask is not None:          ...

[View in documentation](modeling_rwkv.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ... shape[1])             if shape[0] == self.config.vocab_size and shape[1] == self.config.hidden_size:  # final...

[View in documentation](modeling_rwkv.py_docs.md)

### `warning_once`

Occurrences: 2

Context: ...if attention_mask is not None:             logger.warning_once("`attention_mask` was passed, but it is unused in...

[View in documentation](modeling_rwkv.py_docs.md)

### `zeros_like`

Occurrences: 4

Context: ... _, seq_length, _ = key.size()     output = torch.zeros_like(key)      if state is None:         num_state = t...

[View in documentation](modeling_rwkv.py_docs.md)

