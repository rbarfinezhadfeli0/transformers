# Keywords: modeling_imagegpt.py

**File**: `src/transformers/models/imagegpt/modeling_imagegpt.py`
**Keywords extracted**: 196

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, E...

[View in documentation](modeling_imagegpt.py_docs.md)

### `AutoImageProcessor`

Occurrences: 9

Context: ...ds`.              Indices can be obtained using [`AutoImageProcessor`]. See [`ImageGPTImageProcessor.__call__`] for de...

[View in documentation](modeling_imagegpt.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 3

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutputWithPastAndCrossAttentions,     CausalLMOutputWithCrossAttentions,     Seque...

[View in documentation](modeling_imagegpt.py_docs.md)

### `Cache`

Occurrences: 6

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...genera...

[View in documentation](modeling_imagegpt.py_docs.md)

### `Conv1D`

Occurrences: 7

Context: ...port PreTrainedModel from ...pytorch_utils import Conv1D from ...utils import (     auto_docstring,     lo...

[View in documentation](modeling_imagegpt.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import CrossEntropyLoss  from ... import initialization as init from ...a...

[View in documentation](modeling_imagegpt.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import Ge...

[View in documentation](modeling_imagegpt.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 2

Context: ...N from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_imagegpt.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...he, EncoderDecoderCache from ...generation import GenerationMixin from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_imagegpt.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...rt GenerationMixin from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_imagegpt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...tf-8 # Copyright 2021 The OpenAI Team Authors and HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modeling_imagegpt.py_docs.md)

### `Image`

Occurrences: 4

Context: ...cessor, ImageGPTModel         >>> from PIL import Image         >>> import requests          >>> url = "h...

[View in documentation](modeling_imagegpt.py_docs.md)

### `ImageGPTAttention`

Occurrences: 5

Context: ...ensor * self.weight         return tensor   class ImageGPTAttention(nn.Module):     def __init__(self, config, is_cro...

[View in documentation](modeling_imagegpt.py_docs.md)

### `ImageGPTBlock`

Occurrences: 3

Context: ...dden_states)         return hidden_states   class ImageGPTBlock(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_imagegpt.py_docs.md)

### `ImageGPTConfig`

Occurrences: 5

Context: ...orch_float, ) from .configuration_imagegpt import ImageGPTConfig   logger = logging.get_logger(__name__)   class I...

[View in documentation](modeling_imagegpt.py_docs.md)

### `ImageGPTForCausalImageModeling`

Occurrences: 4

Context: ...ied to the input     embeddings).     """ ) class ImageGPTForCausalImageModeling(ImageGPTPreTrainedModel, GenerationMixin):     _t...

[View in documentation](modeling_imagegpt.py_docs.md)

### `ImageGPTForImageClassification`

Occurrences: 5

Context: ... classification head on top (linear layer).     [`ImageGPTForImageClassification`] average-pools the hidden states in order to do ...

[View in documentation](modeling_imagegpt.py_docs.md)

### `ImageGPTLayerNorm`

Occurrences: 5

Context: ...g   logger = logging.get_logger(__name__)   class ImageGPTLayerNorm(nn.Module):     def __init__(self, hidden_size: t...

[View in documentation](modeling_imagegpt.py_docs.md)

### `ImageGPTMLP`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class ImageGPTMLP(nn.Module):     def __init__(self, intermediate_s...

[View in documentation](modeling_imagegpt.py_docs.md)

### `ImageGPTModel`

Occurrences: 6

Context: ...2 * self.config.n_layer))   @auto_docstring class ImageGPTModel(ImageGPTPreTrainedModel):     def __init__(self, ...

[View in documentation](modeling_imagegpt.py_docs.md)

### `ImageGPTPreTrainedModel`

Occurrences: 5

Context: ...hidden_states,) + outputs   @auto_docstring class ImageGPTPreTrainedModel(PreTrainedModel):     config: ImageGPTConfig     ...

[View in documentation](modeling_imagegpt.py_docs.md)

### `LongTensor`

Occurrences: 5

Context: ...tentions]:         r"""         input_ids (`torch.LongTensor` of shape `(batch_size, input_ids_length)`):     ...

[View in documentation](modeling_imagegpt.py_docs.md)

### `Megatron`

Occurrences: 3

Context: ...more efficient w/ alpha param for scaling -- from Megatron-LM)         bsz, num_heads, q_seq_len, dk = query...

[View in documentation](modeling_imagegpt.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...nn.Dropout(config.embd_pdrop)         self.h = nn.ModuleList([ImageGPTBlock(config, layer_idx=i) for i in rang...

[View in documentation](modeling_imagegpt.py_docs.md)

### `PreTrainedModel`

Occurrences: 3

Context: ...erOutputWithPast, ) from ...modeling_utils import PreTrainedModel from ...pytorch_utils import Conv1D from ...utils...

[View in documentation](modeling_imagegpt.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch OpenAI ImageGPT model."""  import math from typin...

[View in documentation](modeling_imagegpt.py_docs.md)

### `RuntimeError`

Occurrences: 5

Context: ...  # Need to be a tensor, otherwise we get error: `RuntimeError: expected scalar type float but found double`.   ...

[View in documentation](modeling_imagegpt.py_docs.md)

### `SequenceClassifierOutputWithPast`

Occurrences: 3

Context: ...tions,     CausalLMOutputWithCrossAttentions,     SequenceClassifierOutputWithPast, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modeling_imagegpt.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...lf.num_heads != self.embed_dim:             raise ValueError(                 f"`embed_dim` must be divisible ...

[View in documentation](modeling_imagegpt.py_docs.md)

### `__init__`

Occurrences: 14

Context: ...__)   class ImageGPTLayerNorm(nn.Module):     def __init__(self, hidden_size: tuple[int], eps: float = 1e-5)...

[View in documentation](modeling_imagegpt.py_docs.md)

### `_attn`

Occurrences: 2

Context: ...dropout = nn.Dropout(config.resid_pdrop)      def _attn(self, query, key, value, attention_mask=None):   ...

[View in documentation](modeling_imagegpt.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...= ["ImageGPTBlock"]      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights....

[View in documentation](modeling_imagegpt.py_docs.md)

### `_merge_heads`

Occurrences: 2

Context: ...(batch, head, seq_length, head_features)      def _merge_heads(self, tensor, num_heads, attn_head_size):        ...

[View in documentation](modeling_imagegpt.py_docs.md)

### `_split_heads`

Occurrences: 1

Context: ...        return attn_output, attn_weights      def _split_heads(self, tensor, num_heads, attn_head_size):        ...

[View in documentation](modeling_imagegpt.py_docs.md)

### `_upcast_and_reordered_attn`

Occurrences: 2

Context: ...        return attn_output, attn_weights      def _upcast_and_reordered_attn(self, query, key, value, attention_mask=None):   ...

[View in documentation](modeling_imagegpt.py_docs.md)

### `activation_function`

Occurrences: 1

Context: ...termediate_size)         self.act = ACT2FN[config.activation_function]         self.dropout = nn.Dropout(config.resid_p...

[View in documentation](modeling_imagegpt.py_docs.md)

### `add_cross_attention`

Occurrences: 5

Context: ...eps=config.layer_norm_epsilon)          if config.add_cross_attention:             self.crossattention = ImageGPTAttent...

[View in documentation](modeling_imagegpt.py_docs.md)

### `all_cross_attentions`

Occurrences: 5

Context: ...tions = () if output_attentions else None         all_cross_attentions = () if output_attentions and self.config.add_cro...

[View in documentation](modeling_imagegpt.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...self.config.add_cross_attention else None         all_hidden_states = () if output_hidden_states else None         fo...

[View in documentation](modeling_imagegpt.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ... input_shape + (hidden_states.size(-1),)          all_self_attentions = () if output_attentions else None         all_c...

[View in documentation](modeling_imagegpt.py_docs.md)

### `attention_mask`

Occurrences: 33

Context: ...id_pdrop)      def _attn(self, query, key, value, attention_mask=None):         attn_weights = torch.matmul(query,...

[View in documentation](modeling_imagegpt.py_docs.md)

### `attn_dropout`

Occurrences: 3

Context: ...v1D(self.embed_dim, self.embed_dim)          self.attn_dropout = nn.Dropout(config.attn_pdrop)         self.resi...

[View in documentation](modeling_imagegpt.py_docs.md)

### `attn_head_size`

Occurrences: 6

Context: ...ts      def _split_heads(self, tensor, num_heads, attn_head_size):         """         Splits hidden_size dim into...

[View in documentation](modeling_imagegpt.py_docs.md)

### `attn_output`

Occurrences: 17

Context: ...eights = self.attn_dropout(attn_weights)          attn_output = torch.matmul(attn_weights, value)          retu...

[View in documentation](modeling_imagegpt.py_docs.md)

### `attn_outputs`

Occurrences: 3

Context: ... hidden_states = self.ln_1(hidden_states)         attn_outputs = self.attn(             hidden_states,          ...

[View in documentation](modeling_imagegpt.py_docs.md)

### `attn_pdrop`

Occurrences: 1

Context: ...m)          self.attn_dropout = nn.Dropout(config.attn_pdrop)         self.resid_dropout = nn.Dropout(config.r...

[View in documentation](modeling_imagegpt.py_docs.md)

### `attn_weights`

Occurrences: 46

Context: ... query, key, value, attention_mask=None):         attn_weights = torch.matmul(query, key.transpose(-1, -2))     ...

[View in documentation](modeling_imagegpt.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ...ch_utils import Conv1D from ...utils import (     auto_docstring,     logging,     torch_float, ) from .configurat...

[View in documentation](modeling_imagegpt.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...(PreTrainedModel):     config: ImageGPTConfig     base_model_prefix = "transformer"     main_input_name = "input_ids"...

[View in documentation](modeling_imagegpt.py_docs.md)

### `batch_size`

Occurrences: 18

Context: ...         input_ids (`torch.LongTensor` of shape `(batch_size, input_ids_length)`):             `input_ids_leng...

[View in documentation](modeling_imagegpt.py_docs.md)

### `c_attn`

Occurrences: 4

Context: ...     if self.is_cross_attention:             self.c_attn = Conv1D(2 * self.embed_dim, self.embed_dim)     ...

[View in documentation](modeling_imagegpt.py_docs.md)

### `c_fc`

Occurrences: 2

Context: ...      embed_dim = config.hidden_size         self.c_fc = Conv1D(intermediate_size, embed_dim)         se...

[View in documentation](modeling_imagegpt.py_docs.md)

### `c_proj`

Occurrences: 5

Context: ...(3 * self.embed_dim, self.embed_dim)         self.c_proj = Conv1D(self.embed_dim, self.embed_dim)         ...

[View in documentation](modeling_imagegpt.py_docs.md)

### `cache`

Occurrences: 2

Context: ...can subsequently re-use all key/value_states from cache                     curr_past_key_values = layer_...

[View in documentation](modeling_imagegpt.py_docs.md)

### `cache_position`

Occurrences: 19

Context: ...utput_attentions: Optional[bool] = False,         cache_position: Optional[torch.Tensor] = None,     ) -> tuple:  ...

[View in documentation](modeling_imagegpt.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_imagegpt.py_docs.md)

### `causal_mask`

Occurrences: 4

Context: ...length = query.size(-2), key.size(-2)             causal_mask = self.bias[:, :, key_length - query_length : key...

[View in documentation](modeling_imagegpt.py_docs.md)

### `configuration_imagegpt`

Occurrences: 1

Context: ..._docstring,     logging,     torch_float, ) from .configuration_imagegpt import ImageGPTConfig   logger = logging.get_logg...

[View in documentation](modeling_imagegpt.py_docs.md)

### `cross_attention_cache`

Occurrences: 1

Context: ...                curr_past_key_values = layer_past.cross_attention_cache                 else:                     curr_pa...

[View in documentation](modeling_imagegpt.py_docs.md)

### `cross_attentions`

Occurrences: 4

Context: ...None and is_updated:                 # reuse k,v, cross_attentions, and compute only q                 query = self....

[View in documentation](modeling_imagegpt.py_docs.md)

### `cross_attn_outputs`

Occurrences: 3

Context: ...s = self.ln_cross_attn(hidden_states)             cross_attn_outputs = self.crossattention(                 hidden_sta...

[View in documentation](modeling_imagegpt.py_docs.md)

### `curr_past_key_values`

Occurrences: 6

Context: ...l key/value_states from cache                     curr_past_key_values = layer_past.cross_attention_cache               ...

[View in documentation](modeling_imagegpt.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...       curr_past_key_values = layer_past          current_states = encoder_hidden_states if is_cross_attention els...

[View in documentation](modeling_imagegpt.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...ross_attentions,         )   @auto_docstring(     custom_intro="""     The ImageGPT Model transformer with a lan...

[View in documentation](modeling_imagegpt.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...th=model.config.n_positions + 1, temperature=1.0, do_sample=True, top_k=40         ... )          >>> cluster...

[View in documentation](modeling_imagegpt.py_docs.md)

### `embd_pdrop`

Occurrences: 1

Context: ...embed_dim)          self.drop = nn.Dropout(config.embd_pdrop)         self.h = nn.ModuleList([ImageGPTBlock(co...

[View in documentation](modeling_imagegpt.py_docs.md)

### `embed_dim`

Occurrences: 22

Context: ...rch.tensor(-1e4), persistent=False)          self.embed_dim = config.hidden_size         self.num_heads = con...

[View in documentation](modeling_imagegpt.py_docs.md)

### `encoder_attention_mask`

Occurrences: 15

Context: ...en_states: Optional[torch.Tensor] = None,         encoder_attention_mask: Optional[torch.Tensor] = None,         use_cache...

[View in documentation](modeling_imagegpt.py_docs.md)

### `encoder_batch_size`

Occurrences: 2

Context: ...nd encoder_hidden_states is not None:             encoder_batch_size, encoder_sequence_length, _ = encoder_hidden_stat...

[View in documentation](modeling_imagegpt.py_docs.md)

### `encoder_hidden_shape`

Occurrences: 2

Context: ...gth, _ = encoder_hidden_states.size()             encoder_hidden_shape = (encoder_batch_size, encoder_sequence_length)  ...

[View in documentation](modeling_imagegpt.py_docs.md)

### `encoder_hidden_states`

Occurrences: 15

Context: ...tion_mask: Optional[torch.Tensor] = None,         encoder_hidden_states: Optional[torch.Tensor] = None,         encoder_a...

[View in documentation](modeling_imagegpt.py_docs.md)

### `encoder_sequence_length`

Occurrences: 2

Context: ...ates is not None:             encoder_batch_size, encoder_sequence_length, _ = encoder_hidden_states.size()             enc...

[View in documentation](modeling_imagegpt.py_docs.md)

### `feed_forward_hidden_states`

Occurrences: 2

Context: ... hidden_states = self.ln_2(hidden_states)         feed_forward_hidden_states = self.mlp(hidden_states)         # residual conn...

[View in documentation](modeling_imagegpt.py_docs.md)

### `forward`

Occurrences: 7

Context: ... nn.Parameter(torch.Tensor(hidden_size))      def forward(self, tensor: torch.Tensor) -> torch.Tensor:     ...

[View in documentation](modeling_imagegpt.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...         >>> image_processor = AutoImageProcessor.from_pretrained("openai/imagegpt-small")         >>> model = Imag...

[View in documentation](modeling_imagegpt.py_docs.md)

### `from_seq_length`

Occurrences: 1

Context: ... # So we can broadcast to [batch_size, num_heads, from_seq_length, to_seq_length]             # this attention mask...

[View in documentation](modeling_imagegpt.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.wte      def set_input...

[View in documentation](modeling_imagegpt.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...imagegpt import ImageGPTConfig   logger = logging.get_logger(__name__)   class ImageGPTLayerNorm(nn.Module):  ...

[View in documentation](modeling_imagegpt.py_docs.md)

### `get_seq_length`

Occurrences: 4

Context: ...lues` is `None` else             `past_key_values.get_seq_length()` (`sequence_length` of input past key value sta...

[View in documentation](modeling_imagegpt.py_docs.md)

### `gpt_model`

Occurrences: 1

Context: ...b.com/NVIDIA/Megatron-LM/blob/main/megatron/model/gpt_model.py         if isinstance(module, PreTrainedModel)...

[View in documentation](modeling_imagegpt.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...dim, eps=config.layer_norm_epsilon)          self.gradient_checkpointing = False         # Initialize weights and apply fi...

[View in documentation](modeling_imagegpt.py_docs.md)

### `head_dim`

Occurrences: 8

Context: ...m_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.num_heads         self.s...

[View in documentation](modeling_imagegpt.py_docs.md)

### `head_features`

Occurrences: 1

Context: ....permute(0, 2, 1, 3)  # (batch, head, seq_length, head_features)      def _merge_heads(self, tensor, num_heads, a...

[View in documentation](modeling_imagegpt.py_docs.md)

### `hidden_size`

Occurrences: 14

Context: ...geGPTLayerNorm(nn.Module):     def __init__(self, hidden_size: tuple[int], eps: float = 1e-5):         super()....

[View in documentation](modeling_imagegpt.py_docs.md)

### `hidden_states`

Occurrences: 57

Context: ...ew_shape)      def forward(         self,         hidden_states: torch.Tensor,         layer_past: Optional[Cache...

[View in documentation](modeling_imagegpt.py_docs.md)

### `image_processor`

Occurrences: 8

Context: ...(requests.get(url, stream=True).raw)          >>> image_processor = AutoImageProcessor.from_pretrained("openai/imag...

[View in documentation](modeling_imagegpt.py_docs.md)

### `initialization`

Occurrences: 3

Context: ...torch.nn import CrossEntropyLoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_imagegpt.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...        init.normal_(p, mean=0.0, std=self.config.initializer_range / math.sqrt(2 * self.config.n_layer))   @auto_doc...

[View in documentation](modeling_imagegpt.py_docs.md)

### `inner_dim`

Occurrences: 2

Context: ...         hidden_size = config.hidden_size         inner_dim = config.n_inner if config.n_inner is not None el...

[View in documentation](modeling_imagegpt.py_docs.md)

### `input_ids`

Occurrences: 29

Context: ...del_prefix = "transformer"     main_input_name = "input_ids"     input_modalities = "image"     supports_grad...

[View in documentation](modeling_imagegpt.py_docs.md)

### `input_ids_length`

Occurrences: 7

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, input_ids_length)`):             `input_ids_length` = `sequence_le...

[View in documentation](modeling_imagegpt.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...ransformer"     main_input_name = "input_ids"     input_modalities = "image"     supports_gradient_checkpointing = T...

[View in documentation](modeling_imagegpt.py_docs.md)

### `input_shape`

Occurrences: 6

Context: ...ntion_mask(input_ids, attention_mask)             input_shape = input_ids.size()             input_ids = input_...

[View in documentation](modeling_imagegpt.py_docs.md)

### `inputs_embeds`

Occurrences: 18

Context: ...ition_ids: Optional[torch.Tensor] = None,         inputs_embeds: Optional[torch.Tensor] = None,         encoder_h...

[View in documentation](modeling_imagegpt.py_docs.md)

### `intermediate_size`

Occurrences: 3

Context: ...ss ImageGPTMLP(nn.Module):     def __init__(self, intermediate_size, config):         super().__init__()         embe...

[View in documentation](modeling_imagegpt.py_docs.md)

### `invert_attention_mask`

Occurrences: 1

Context: ...device)             encoder_attention_mask = self.invert_attention_mask(encoder_attention_mask)         else:            ...

[View in documentation](modeling_imagegpt.py_docs.md)

### `is_available`

Occurrences: 1

Context: ...   >>> device = torch.device("cuda" if torch.cuda.is_available() else "cpu")         >>> model.to(device)  # doc...

[View in documentation](modeling_imagegpt.py_docs.md)

### `is_cross_attention`

Occurrences: 14

Context: ...ention(nn.Module):     def __init__(self, config, is_cross_attention: Optional[bool] = False, layer_idx: Optional[int]...

[View in documentation](modeling_imagegpt.py_docs.md)

### `is_updated`

Occurrences: 4

Context: ...layer_past, EncoderDecoderCache):                 is_updated = layer_past.is_updated.get(self.layer_idx)      ...

[View in documentation](modeling_imagegpt.py_docs.md)

### `k_seq_len`

Occurrences: 4

Context: ...heads, q_seq_len, dk = query.size()         _, _, k_seq_len, _ = key.size()          # Preallocate attn_weigh...

[View in documentation](modeling_imagegpt.py_docs.md)

### `key_length`

Occurrences: 8

Context: ... implements causal mask             query_length, key_length = query.size(-2), key.size(-2)             causal...

[View in documentation](modeling_imagegpt.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...*inputs)         >>> last_hidden_states = outputs.last_hidden_state         ```"""          output_attentions = outpu...

[View in documentation](modeling_imagegpt.py_docs.md)

### `last_hidden_states`

Occurrences: 1

Context: ...        >>> outputs = model(**inputs)         >>> last_hidden_states = outputs.last_hidden_state         ```"""       ...

[View in documentation](modeling_imagegpt.py_docs.md)

### `layer_idx`

Occurrences: 16

Context: ...nfig, is_cross_attention: Optional[bool] = False, layer_idx: Optional[int] = None):         super().__init__(...

[View in documentation](modeling_imagegpt.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 4

Context: ....ln_1 = ImageGPTLayerNorm(hidden_size, eps=config.layer_norm_epsilon)         self.attn = ImageGPTAttention(config, la...

[View in documentation](modeling_imagegpt.py_docs.md)

### `layer_past`

Occurrences: 15

Context: ...elf,         hidden_states: torch.Tensor,         layer_past: Optional[Cache] = None,         attention_mask: ...

[View in documentation](modeling_imagegpt.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "transformer.wte.weight"}      def __ini...

[View in documentation](modeling_imagegpt.py_docs.md)

### `lm_logits`

Occurrences: 4

Context: ...  hidden_states = transformer_outputs[0]          lm_logits = self.lm_head(hidden_states)          loss = Non...

[View in documentation](modeling_imagegpt.py_docs.md)

### `ln_cross_attn`

Occurrences: 2

Context: ...ntion=True, layer_idx=layer_idx)             self.ln_cross_attn = ImageGPTLayerNorm(hidden_size, eps=config.layer...

[View in documentation](modeling_imagegpt.py_docs.md)

### `ln_f`

Occurrences: 2

Context: ...in range(config.num_hidden_layers)])         self.ln_f = ImageGPTLayerNorm(self.embed_dim, eps=config.la...

[View in documentation](modeling_imagegpt.py_docs.md)

### `loss_fct`

Occurrences: 2

Context: ...us()             # Flatten the tokens             loss_fct = CrossEntropyLoss()             loss = loss_fct(...

[View in documentation](modeling_imagegpt.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(labels, logits, self.config)          if not retu...

[View in documentation](modeling_imagegpt.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...TConfig     base_model_prefix = "transformer"     main_input_name = "input_ids"     input_modalities = "image"     ...

[View in documentation](modeling_imagegpt.py_docs.md)

### `mask_value`

Occurrences: 8

Context: ...ery_length : key_length, :key_length]             mask_value = torch.finfo(attn_weights.dtype).min            ...

[View in documentation](modeling_imagegpt.py_docs.md)

### `masked_bias`

Occurrences: 1

Context: ...nt=False,         )         self.register_buffer("masked_bias", torch.tensor(-1e4), persistent=False)          ...

[View in documentation](modeling_imagegpt.py_docs.md)

### `math`

Occurrences: 2

Context: ...nse. """PyTorch OpenAI ImageGPT model."""  import math from typing import Any, Optional, Union  import t...

[View in documentation](modeling_imagegpt.py_docs.md)

### `matplotlib.pyplot`

Occurrences: 1

Context: ...eling         >>> import torch         >>> import matplotlib.pyplot as plt         >>> import numpy as np          >>...

[View in documentation](modeling_imagegpt.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...odel.generate(         ...     input_ids=context, max_length=model.config.n_positions + 1, temperature=1.0, do...

[View in documentation](modeling_imagegpt.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...uper().__init__()          max_positions = config.max_position_embeddings         self.register_buffer(             "bias",...

[View in documentation](modeling_imagegpt.py_docs.md)

### `max_positions`

Occurrences: 5

Context: ...int] = None):         super().__init__()          max_positions = config.max_position_embeddings         self.reg...

[View in documentation](modeling_imagegpt.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_imagegpt.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutputWithPastAndCrossAtten...

[View in documentation](modeling_imagegpt.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...,     SequenceClassifierOutputWithPast, ) from ...modeling_utils import PreTrainedModel from ...pytorch_utils impo...

[View in documentation](modeling_imagegpt.py_docs.md)

### `n_embd`

Occurrences: 2

Context: ...l(config)         self.lm_head = nn.Linear(config.n_embd, config.vocab_size - 1, bias=False)          # In...

[View in documentation](modeling_imagegpt.py_docs.md)

### `n_inner`

Occurrences: 2

Context: ...e = config.hidden_size         inner_dim = config.n_inner if config.n_inner is not None else 4 * hidden_siz...

[View in documentation](modeling_imagegpt.py_docs.md)

### `n_layer`

Occurrences: 1

Context: ...fig.initializer_range / math.sqrt(2 * self.config.n_layer))   @auto_docstring class ImageGPTModel(ImageGPTP...

[View in documentation](modeling_imagegpt.py_docs.md)

### `n_positions`

Occurrences: 1

Context: .....     input_ids=context, max_length=model.config.n_positions + 1, temperature=1.0, do_sample=True, top_k=40   ...

[View in documentation](modeling_imagegpt.py_docs.md)

### `named_parameters`

Occurrences: 1

Context: ...eTrainedModel):             for name, p in module.named_parameters():                 if "c_proj" in name and "weigh...

[View in documentation](modeling_imagegpt.py_docs.md)

### `new_embeddings`

Occurrences: 2

Context: ...turn self.wte      def set_input_embeddings(self, new_embeddings):         self.wte = new_embeddings      @auto_do...

[View in documentation](modeling_imagegpt.py_docs.md)

### `new_shape`

Occurrences: 4

Context: ... attn_head_size and num_heads         """         new_shape = tensor.size()[:-1] + (num_heads, attn_head_size...

[View in documentation](modeling_imagegpt.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ..._no_split_modules = ["ImageGPTBlock"]      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_imagegpt.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...onfig.hidden_size         self.num_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.nu...

[View in documentation](modeling_imagegpt.py_docs.md)

### `num_attn_heads`

Occurrences: 1

Context: ...        """         Merges attn_head_size dim and num_attn_heads dim into hidden_size         """         tensor =...

[View in documentation](modeling_imagegpt.py_docs.md)

### `num_heads`

Occurrences: 22

Context: ... self.embed_dim = config.hidden_size         self.num_heads = config.num_attention_heads         self.head_di...

[View in documentation](modeling_imagegpt.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...TBlock(config, layer_idx=i) for i in range(config.num_hidden_layers)])         self.ln_f = ImageGPTLayerNorm(self.emb...

[View in documentation](modeling_imagegpt.py_docs.md)

### `num_labels`

Occurrences: 7

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels         self.transformer = Im...

[View in documentation](modeling_imagegpt.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...mport matplotlib.pyplot as plt         >>> import numpy as np          >>> image_processor = AutoImagePro...

[View in documentation](modeling_imagegpt.py_docs.md)

### `output_attentions`

Occurrences: 22

Context: ...       use_cache: Optional[bool] = False,         output_attentions: Optional[bool] = False,         cache_position: ...

[View in documentation](modeling_imagegpt.py_docs.md)

### `output_hidden_states`

Occurrences: 14

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_imagegpt.py_docs.md)

### `output_shape`

Occurrences: 2

Context: ... hidden_states = self.drop(hidden_states)         output_shape = input_shape + (hidden_states.size(-1),)        ...

[View in documentation](modeling_imagegpt.py_docs.md)

### `past_key_values`

Occurrences: 28

Context: ...input_ids: Optional[torch.Tensor] = None,         past_key_values: Optional[Cache] = None,         attention_mask: ...

[View in documentation](modeling_imagegpt.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_imagegpt.py_docs.md)

### `pooled_hidden_states`

Occurrences: 2

Context: ...idden states along the sequence dimension         pooled_hidden_states = hidden_states.mean(dim=1)         # project fro...

[View in documentation](modeling_imagegpt.py_docs.md)

### `position_embeds`

Occurrences: 2

Context: ...      inputs_embeds = self.wte(input_ids)         position_embeds = self.wpe(position_ids)         hidden_states = ...

[View in documentation](modeling_imagegpt.py_docs.md)

### `position_ids`

Occurrences: 10

Context: ..._type_ids: Optional[torch.Tensor] = None,         position_ids: Optional[torch.Tensor] = None,         inputs_em...

[View in documentation](modeling_imagegpt.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_imagegpt.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...pytorch_utils import Conv1D from ...utils import (     auto_doc...

[View in documentation](modeling_imagegpt.py_docs.md)

### `q_attn`

Occurrences: 5

Context: ... self.embed_dim, self.embed_dim)             self.q_attn = Conv1D(self.embed_dim, self.embed_dim)         ...

[View in documentation](modeling_imagegpt.py_docs.md)

### `q_seq_len`

Occurrences: 4

Context: ...ling -- from Megatron-LM)         bsz, num_heads, q_seq_len, dk = query.size()         _, _, k_seq_len, _ = k...

[View in documentation](modeling_imagegpt.py_docs.md)

### `query_length`

Occurrences: 4

Context: ...ttention layer implements causal mask             query_length, key_length = query.size(-2), key.size(-2)       ...

[View in documentation](modeling_imagegpt.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...ons = config.max_position_embeddings         self.register_buffer(             "bias",             torch.tril(torch...

[View in documentation](modeling_imagegpt.py_docs.md)

### `reorder_and_upcast_attn`

Occurrences: 3

Context: ...x         self.layer_idx = layer_idx         self.reorder_and_upcast_attn = config.reorder_and_upcast_attn          if self...

[View in documentation](modeling_imagegpt.py_docs.md)

### `requests`

Occurrences: 4

Context: ...     >>> from PIL import Image         >>> import requests          >>> url = "http://images.cocodataset.org...

[View in documentation](modeling_imagegpt.py_docs.md)

### `resid_dropout`

Occurrences: 2

Context: ...pout = nn.Dropout(config.attn_pdrop)         self.resid_dropout = nn.Dropout(config.resid_pdrop)      def _attn(s...

[View in documentation](modeling_imagegpt.py_docs.md)

### `resid_pdrop`

Occurrences: 2

Context: ...p)         self.resid_dropout = nn.Dropout(config.resid_pdrop)      def _attn(self, query, key, value, attentio...

[View in documentation](modeling_imagegpt.py_docs.md)

### `return_dict`

Occurrences: 19

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_imagegpt.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...       >>> inputs = image_processor(images=image, return_tensors="pt")         >>> outputs = model(**inputs)      ...

[View in documentation](modeling_imagegpt.py_docs.md)

### `samples_img`

Occurrences: 2

Context: ... output[:, 1:].detach().cpu().numpy()         >>> samples_img = [         ...     np.reshape(np.rint(127.5 * (c...

[View in documentation](modeling_imagegpt.py_docs.md)

### `scale_attn_by_inverse_layer_idx`

Occurrences: 4

Context: ...n scaling, reordering, and upcasting         self.scale_attn_by_inverse_layer_idx = config.scale_attn_by_inverse_layer_idx         ...

[View in documentation](modeling_imagegpt.py_docs.md)

### `scale_attn_weights`

Occurrences: 4

Context: ..." {self.num_heads})."             )          self.scale_attn_weights = config.scale_attn_weights         self.is_cross...

[View in documentation](modeling_imagegpt.py_docs.md)

### `scale_factor`

Occurrences: 4

Context: ...y.device)          # Compute Scale Factor         scale_factor = 1.0         if self.scale_attn_weights:        ...

[View in documentation](modeling_imagegpt.py_docs.md)

### `self_attention_cache`

Occurrences: 1

Context: ...                curr_past_key_values = layer_past.self_attention_cache             else:                 curr_past_key_v...

[View in documentation](modeling_imagegpt.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ... = encoder_hidden_states is not None         bsz, seq_len, _ = hidden_states.shape          if layer_past i...

[View in documentation](modeling_imagegpt.py_docs.md)

### `seq_length`

Occurrences: 3

Context: ...eturn tensor.permute(0, 2, 1, 3)  # (batch, head, seq_length, head_features)      def _merge_heads(self, tenso...

[View in documentation](modeling_imagegpt.py_docs.md)

### `sequence_length`

Occurrences: 6

Context: ..._ids_length)`):             `input_ids_length` = `sequence_length` if `past_key_values` is `None` else             ...

[View in documentation](modeling_imagegpt.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...mbeddings(self):         return self.wte      def set_input_embeddings(self, new_embeddings):         self.wte = new_emb...

[View in documentation](modeling_imagegpt.py_docs.md)

### `shift_labels`

Occurrences: 2

Context: ...= lm_logits[..., :-1, :].contiguous()             shift_labels = labels[..., 1:].contiguous()             # Flat...

[View in documentation](modeling_imagegpt.py_docs.md)

### `shift_logits`

Occurrences: 3

Context: ... # Shift so that tokens < n predict n             shift_logits = lm_logits[..., :-1, :].contiguous()            ...

[View in documentation](modeling_imagegpt.py_docs.md)

### `split_size`

Occurrences: 3

Context: ...m = self.embed_dim // self.num_heads         self.split_size = self.embed_dim         if self.head_dim * self....

[View in documentation](modeling_imagegpt.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ... = "input_ids"     input_modalities = "image"     supports_gradient_checkpointing = True     _no_split_modules = ["ImageGPTBlock"] ...

[View in documentation](modeling_imagegpt.py_docs.md)

### `to_seq_length`

Occurrences: 2

Context: ... mask.             # Sizes are [batch_size, 1, 1, to_seq_length]             # So we can broadcast to [batch_size...

[View in documentation](modeling_imagegpt.py_docs.md)

### `token_type_embeds`

Occurrences: 2

Context: ...       if token_type_ids is not None:             token_type_embeds = self.wte(token_type_ids)             hidden_sta...

[View in documentation](modeling_imagegpt.py_docs.md)

### `token_type_ids`

Occurrences: 12

Context: ...tion_mask: Optional[torch.Tensor] = None,         token_type_ids: Optional[torch.Tensor] = None,         position_...

[View in documentation](modeling_imagegpt.py_docs.md)

### `top_k`

Occurrences: 1

Context: ...n_positions + 1, temperature=1.0, do_sample=True, top_k=40         ... )          >>> clusters = image_pr...

[View in documentation](modeling_imagegpt.py_docs.md)

### `torch`

Occurrences: 78

Context: ...h from typing import Any, Optional, Union  import torch from torch import nn from torch.nn import CrossEn...

[View in documentation](modeling_imagegpt.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torch.nn import CrossEntropyLoss  from ... import initiali...

[View in documentation](modeling_imagegpt.py_docs.md)

### `torch_float`

Occurrences: 2

Context: ...ils import (     auto_docstring,     logging,     torch_float, ) from .configuration_imagegpt import ImageGPTCo...

[View in documentation](modeling_imagegpt.py_docs.md)

### `transformer_outputs`

Occurrences: 13

Context: ...ot None else self.config.use_return_dict          transformer_outputs = self.transformer(             input_ids,       ...

[View in documentation](modeling_imagegpt.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...    Examples:          ```python         >>> from transformers import AutoImageProcessor, ImageGPTModel         ...

[View in documentation](modeling_imagegpt.py_docs.md)

### `typing`

Occurrences: 1

Context: ...Torch OpenAI ImageGPT model."""  import math from typing import Any, Optional, Union  import torch from to...

[View in documentation](modeling_imagegpt.py_docs.md)

### `use_cache`

Occurrences: 22

Context: ...tion_mask: Optional[torch.Tensor] = None,         use_cache: Optional[bool] = False,         output_attention...

[View in documentation](modeling_imagegpt.py_docs.md)

### `use_return_dict`

Occurrences: 3

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if input_ids is not None and inputs_embe...

[View in documentation](modeling_imagegpt.py_docs.md)

### `value_states`

Occurrences: 2

Context: ... generated id, we can subsequently re-use all key/value_states from cache                     curr_past_key_valu...

[View in documentation](modeling_imagegpt.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...dden_size          self.wte = nn.Embedding(config.vocab_size, self.embed_dim)         self.wpe = nn.Embedding(...

[View in documentation](modeling_imagegpt.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...     elif input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             input_shap...

[View in documentation](modeling_imagegpt.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...             if use_cache:                 logger.warning_once(                     "`use_cache=True` is incompa...

[View in documentation](modeling_imagegpt.py_docs.md)

### `with`

Occurrences: 11

Context: ... # you may not use this file except in compliance with the License. # You may obtain a copy of the Licen...

[View in documentation](modeling_imagegpt.py_docs.md)

