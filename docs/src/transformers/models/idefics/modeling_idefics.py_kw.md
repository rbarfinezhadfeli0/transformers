# Keywords: modeling_idefics.py

**File**: `src/transformers/models/idefics/modeling_idefics.py`
**Keywords extracted**: 281

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modeling_idefics.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ... import ModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedConfig, PreTrainedModel from ...proces...

[View in documentation](modeling_idefics.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoProcessor, IdeficsForVisionText2Text          >>> model = I...

[View in documentation](modeling_idefics.py_docs.md)

### `Cache`

Occurrences: 12

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modeling_idefics.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...ch Idefics model."""  from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_idefics.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_idefics.py_docs.md)

### `FloatTensor`

Occurrences: 33

Context: ...elOutput):     r"""     last_hidden_state (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_s...

[View in documentation](modeling_idefics.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...masking_utils import create_causal_mask f...

[View in documentation](modeling_idefics.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 3

Context: ...create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import ModelOutput from ...

[View in documentation](modeling_idefics.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... coding=utf-8 # Copyright 2022 EleutherAI and the HuggingFace Inc. team. All rights reserved. # # This code is ...

[View in documentation](modeling_idefics.py_docs.md)

### `IdeficsAttention`

Occurrences: 4

Context: ...ts   # this was adapted from LlamaAttention class IdeficsAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_idefics.py_docs.md)

### `IdeficsBaseModelOutputWithPast`

Occurrences: 4

Context: ...to speed up sequential decoding).     """ ) class IdeficsBaseModelOutputWithPast(ModelOutput):     r"""     last_hidden_state (`to...

[View in documentation](modeling_idefics.py_docs.md)

### `IdeficsCausalLMOutputWithPast`

Occurrences: 3

Context: ...odel (or autoregressive) outputs.     """ ) class IdeficsCausalLMOutputWithPast(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_idefics.py_docs.md)

### `IdeficsConfig`

Occurrences: 6

Context: ...k_model_inputs from .configuration_idefics import IdeficsConfig from .perceiver import IdeficsPerceiverResampler ...

[View in documentation](modeling_idefics.py_docs.md)

### `IdeficsDecoderLayer`

Occurrences: 5

Context: ...  # this was adapted from LlamaDecoderLayer class IdeficsDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_idefics.py_docs.md)

### `IdeficsDecoupledEmbedding`

Occurrences: 3

Context: ...le.requires_grad_(False)     return model   class IdeficsDecoupledEmbedding(nn.Embedding):     # Derived from https://pytorch...

[View in documentation](modeling_idefics.py_docs.md)

### `IdeficsDecoupledLinear`

Occurrences: 3

Context: ...partially_freeze={self.partially_freeze}"   class IdeficsDecoupledLinear(nn.Linear):     # Derived from https://pytorch.or...

[View in documentation](modeling_idefics.py_docs.md)

### `IdeficsEmbedding`

Occurrences: 2

Context: ... this was adapted from LlamaRotaryEmbedding class IdeficsEmbedding(torch.nn.Module):     def __init__(self, dim, max...

[View in documentation](modeling_idefics.py_docs.md)

### `IdeficsForVisionText2Text`

Occurrences: 4

Context: ...ast_key_values=past_key_values,         )   class IdeficsForVisionText2Text(IdeficsPreTrainedModel, GenerationMixin):     _ti...

[View in documentation](modeling_idefics.py_docs.md)

### `IdeficsGatedCrossAttentionLayer`

Occurrences: 4

Context: ...dden_states          return hidden_states   class IdeficsGatedCrossAttentionLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_idefics.py_docs.md)

### `IdeficsMLP`

Occurrences: 3

Context: ... k_embed   # this was adapted from LlamaMLP class IdeficsMLP(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_idefics.py_docs.md)

### `IdeficsModel`

Occurrences: 3

Context: ...t.normal_(module.latents)   @auto_docstring class IdeficsModel(IdeficsPreTrainedModel):     """     Transformer ...

[View in documentation](modeling_idefics.py_docs.md)

### `IdeficsPerceiverResampler`

Occurrences: 3

Context: ...efics import IdeficsConfig from .perceiver import IdeficsPerceiverResampler from .vision import IdeficsVisionEmbeddings, Idef...

[View in documentation](modeling_idefics.py_docs.md)

### `IdeficsPreTrainedModel`

Occurrences: 4

Context: ...     return hidden_states   @auto_docstring class IdeficsPreTrainedModel(PreTrainedModel):     config: IdeficsConfig     b...

[View in documentation](modeling_idefics.py_docs.md)

### `IdeficsRMSNorm`

Occurrences: 9

Context: ...ze}"   # this was adapted from LlamaRMSNorm class IdeficsRMSNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_idefics.py_docs.md)

### `IdeficsVisionEmbeddings`

Occurrences: 2

Context: ...ort IdeficsPerceiverResampler from .vision import IdeficsVisionEmbeddings, IdeficsVisionTransformer   logger = logging.get_...

[View in documentation](modeling_idefics.py_docs.md)

### `IdeficsVisionTransformer`

Occurrences: 2

Context: ...pler from .vision import IdeficsVisionEmbeddings, IdeficsVisionTransformer   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](modeling_idefics.py_docs.md)

### `LayerNorm`

Occurrences: 2

Context: ..., module_exceptions=[]):     mapping = {         "LayerNorm": nn.LayerNorm,         "Linear": nn.Linear,     ...

[View in documentation](modeling_idefics.py_docs.md)

### `LlamaAttention`

Occurrences: 1

Context: ...tn_output, attn_weights   # this was adapted from LlamaAttention class IdeficsAttention(nn.Module):     """Multi-h...

[View in documentation](modeling_idefics.py_docs.md)

### `LlamaDecoderLayer`

Occurrences: 1

Context: ...tn_output, attn_weights   # this was adapted from LlamaDecoderLayer class IdeficsDecoderLayer(GradientCheckpointingLa...

[View in documentation](modeling_idefics.py_docs.md)

### `LlamaMLP`

Occurrences: 1

Context: ...return q_embed, k_embed   # this was adapted from LlamaMLP class IdeficsMLP(nn.Module):     def __init__(   ...

[View in documentation](modeling_idefics.py_docs.md)

### `LlamaRMSNorm`

Occurrences: 1

Context: ...self.partially_freeze}"   # this was adapted from LlamaRMSNorm class IdeficsRMSNorm(nn.Module):     def __init__...

[View in documentation](modeling_idefics.py_docs.md)

### `LlamaRotaryEmbedding`

Occurrences: 1

Context: ...self.variance_epsilon}"   # this was adapted from LlamaRotaryEmbedding class IdeficsEmbedding(torch.nn.Module):     def ...

[View in documentation](modeling_idefics.py_docs.md)

### `LongTensor`

Occurrences: 14

Context: ...sor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache]...

[View in documentation](modeling_idefics.py_docs.md)

### `ModelOutput`

Occurrences: 4

Context: ...heckpointingLayer from ...modeling_outputs import ModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_idefics.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ..._latents,             )          self.layers = nn.ModuleList(             [IdeficsDecoderLayer(config, layer_i...

[View in documentation](modeling_idefics.py_docs.md)

### `NotImplementedError`

Occurrences: 2

Context: ...g.alpha_type})")          else:             raise NotImplementedError(f"Alpha initialization scheme {config.alpha_initi...

[View in documentation](modeling_idefics.py_docs.md)

### `OutputRecorder`

Occurrences: 2

Context: ...eturn_tuple, logging from ...utils.generic import OutputRecorder, check_model_inputs from .configuration_idefics i...

[View in documentation](modeling_idefics.py_docs.md)

### `PreTrainedConfig`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedConfig, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_idefics.py_docs.md)

### `PreTrainedModel`

Occurrences: 4

Context: ...import ALL_ATTENTION_FUNCTIONS, PreTrainedConfig, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_idefics.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Idefics model."""  from collections.abc import Ca...

[View in documentation](modeling_idefics.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...ing head (scores for each vocabulary token before SoftMax).     past_key_values (`Cache`, *optional*, retur...

[View in documentation](modeling_idefics.py_docs.md)

### `TransformersKwargs`

Occurrences: 6

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ....

[View in documentation](modeling_idefics.py_docs.md)

### `Unpack`

Occurrences: 6

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_idefics.py_docs.md)

### `ValueError`

Occurrences: 12

Context: ...d padding_idx > num_embeddings:             raise ValueError(f"padding_idx must be within num_embeddings. Got ...

[View in documentation](modeling_idefics.py_docs.md)

### `__init__`

Occurrences: 20

Context: ...ular behavior of `nn.Embedding`.     """      def __init__(         self,         num_embeddings,         nu...

[View in documentation](modeling_idefics.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ..."self_attn"),     }      @torch.no_grad()     def _init_weights(self, module):         # important: this ported v...

[View in documentation](modeling_idefics.py_docs.md)

### `_set_cos_sin_cache`

Occurrences: 3

Context: ...here to make `torch.jit.trace` work.         self._set_cos_sin_cache(             seq_len=max_position_embeddings, dev...

[View in documentation](modeling_idefics.py_docs.md)

### `_shape`

Occurrences: 1

Context: ...(self.head_dim, eps=config.rms_norm_eps)      def _shape(self, tensor: torch.Tensor, seq_len: int, bsz: in...

[View in documentation](modeling_idefics.py_docs.md)

### `_update_model_kwargs_for_generation`

Occurrences: 2

Context: ...eq_length:]          return model_inputs      def _update_model_kwargs_for_generation(         self,         outputs: ModelOutput,     ...

[View in documentation](modeling_idefics.py_docs.md)

### `act_cross_attn`

Occurrences: 2

Context: ...       self.config = config.dropout          self.act_cross_attn = nn.Tanh()         self.act_dense = nn.Tanh()   ...

[View in documentation](modeling_idefics.py_docs.md)

### `act_dense`

Occurrences: 2

Context: ...     self.act_cross_attn = nn.Tanh()         self.act_dense = nn.Tanh()          if config.alpha_initializer ...

[View in documentation](modeling_idefics.py_docs.md)

### `act_fn`

Occurrences: 2

Context: ...size, intermediate_size, bias=False)         self.act_fn = ACT2FN[hidden_act]      def forward(self, x):  ...

[View in documentation](modeling_idefics.py_docs.md)

### `additional_embedding`

Occurrences: 4

Context: ...f.num_additional_embeddings > 0:             self.additional_embedding = nn.Embedding(                 num_embeddings=se...

[View in documentation](modeling_idefics.py_docs.md)

### `additional_embeddings`

Occurrences: 2

Context: ...cab = input_ids[additional_vocab_indices]         additional_embeddings = self.additional_embedding(input_ids_additional_...

[View in documentation](modeling_idefics.py_docs.md)

### `additional_fc`

Occurrences: 3

Context: ... if out_additional_features > 0:             self.additional_fc = nn.Linear(                 in_features=in_featu...

[View in documentation](modeling_idefics.py_docs.md)

### `additional_features`

Occurrences: 2

Context: ... if self.out_additional_features > 0:             additional_features = self.additional_fc(input)             output = ...

[View in documentation](modeling_idefics.py_docs.md)

### `additional_vocab_indices`

Occurrences: 4

Context: ... on         input_ids = input_ids.clone()         additional_vocab_indices = torch.where(input_ids >= self.num_embeddings)  ...

[View in documentation](modeling_idefics.py_docs.md)

### `additional_vocab_size`

Occurrences: 2

Context: ...ize,             num_additional_embeddings=config.additional_vocab_size,             embedding_dim=config.hidden_size,   ...

[View in documentation](modeling_idefics.py_docs.md)

### `additional_weight`

Occurrences: 1

Context: ... If `True`, the regular `weight` will be frozen. `additional_weight` is never frozen.             padding_idx (`int`,...

[View in documentation](modeling_idefics.py_docs.md)

### `alpha_cross_attn`

Occurrences: 11

Context: ...nfig.alpha_type == "vector":                 self.alpha_cross_attn = nn.Parameter(torch.zeros(1, 1, self.hidden_size...

[View in documentation](modeling_idefics.py_docs.md)

### `alpha_dense`

Occurrences: 11

Context: ...ros(1, 1, self.hidden_size))                 self.alpha_dense = nn.Parameter(torch.zeros(1, 1, self.hidden_size...

[View in documentation](modeling_idefics.py_docs.md)

### `alpha_initializer`

Occurrences: 7

Context: ...    self.act_dense = nn.Tanh()          if config.alpha_initializer == "zeros":             if config.alpha_type == "...

[View in documentation](modeling_idefics.py_docs.md)

### `alpha_type`

Occurrences: 12

Context: ...pha_initializer == "zeros":             if config.alpha_type == "vector":                 self.alpha_cross_att...

[View in documentation](modeling_idefics.py_docs.md)

### `alphas_initializer_range`

Occurrences: 6

Context: ...                torch.normal(mean=0.0, std=config.alphas_initializer_range, size=(1, 1, self.hidden_size))                 )...

[View in documentation](modeling_idefics.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ... :]     return torch.cat((-x2, x1), dim=-1)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids, unsqueeze_dim=1):  ...

[View in documentation](modeling_idefics.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...y_states = self.k_layer_norm(key_states)          attention_interface: Callable = eager_attention_forward          if s...

[View in documentation](modeling_idefics.py_docs.md)

### `attention_mask`

Occurrences: 29

Context: ... expand_size=1,     is_encoder_decoder=False,     attention_mask=None,     encoder_outputs=None,     **model_kwarg...

[View in documentation](modeling_idefics.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_idefics.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...t,     dropout: float = 0.0,     **kwargs, ):     attn_weights = torch.matmul(query, key.transpose(-1, -2)) * sc...

[View in documentation](modeling_idefics.py_docs.md)

### `auto_docstring`

Occurrences: 9

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ...utils.generic ...

[View in documentation](modeling_idefics.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...l(PreTrainedModel):     config: IdeficsConfig     base_model_prefix = "model"     input_modalities = ["image", "text"...

[View in documentation](modeling_idefics.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...**inputs, max_new_tokens=6)         >>> processor.batch_decode(generate_ids, skip_special_tokens=True)         `...

[View in documentation](modeling_idefics.py_docs.md)

### `batch_size`

Occurrences: 20

Context: ...last_hidden_state (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):         Sequenc...

[View in documentation](modeling_idefics.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"cache_position": cache_position}             ...

[View in documentation](modeling_idefics.py_docs.md)

### `cache_position`

Occurrences: 22

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_idefics.py_docs.md)

### `cache_utils`

Occurrences: 3

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modeling_idefics.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ...utils.generic import OutputRecor...

[View in documentation](modeling_idefics.py_docs.md)

### `causal_mask`

Occurrences: 3

Context: ...evice=inputs_embeds.device             )          causal_mask = create_causal_mask(             config=self.con...

[View in documentation](modeling_idefics.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...ging from ...utils.generic import OutputRecorder, check_model_inputs from .configuration_idefics import IdeficsConfig ...

[View in documentation](modeling_idefics.py_docs.md)

### `class_embedding`

Occurrences: 1

Context: ...isionEmbeddings):             init.normal_(module.class_embedding)         elif isinstance(module, IdeficsGatedCros...

[View in documentation](modeling_idefics.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...r the License. """PyTorch Idefics model."""  from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_idefics.py_docs.md)

### `configuration_idefics`

Occurrences: 1

Context: ...c import OutputRecorder, check_model_inputs from .configuration_idefics import IdeficsConfig from .perceiver import Idefi...

[View in documentation](modeling_idefics.py_docs.md)

### `cos_cached`

Occurrences: 2

Context: ...qs, freqs), dim=-1)         self.register_buffer("cos_cached", emb.cos().to(dtype), persistent=False)         ...

[View in documentation](modeling_idefics.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...port GenerationMixin from ...masking_utils import create_causal_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_idefics.py_docs.md)

### `cross_attention`

Occurrences: 1

Context: ...aining=self.training)         # Fill in zeros for cross_attention hidden_states of tokens attending to no images   ...

[View in documentation](modeling_idefics.py_docs.md)

### `cross_attention_gate`

Occurrences: 10

Context: ...tion_mask: Optional[torch.Tensor] = None,         cross_attention_gate: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_idefics.py_docs.md)

### `cross_attn`

Occurrences: 2

Context: ...elf.hidden_size = config.hidden_size         self.cross_attn = IdeficsAttention(             hidden_size=self....

[View in documentation](modeling_idefics.py_docs.md)

### `cross_attn_block`

Occurrences: 2

Context: ...% self.cross_layer_interval == 0:                 cross_attn_block = self.gated_cross_attn_layers[idx // self.cross_...

[View in documentation](modeling_idefics.py_docs.md)

### `cross_layer_interval`

Occurrences: 5

Context: ...onfig.num_hidden_layers)]         )          self.cross_layer_interval = config.cross_layer_interval         num_cross_l...

[View in documentation](modeling_idefics.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Base class for Idefics model's outputs th...

[View in documentation](modeling_idefics.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Any, Optional, Union  import t...

[View in documentation](modeling_idefics.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...el."""  from collections.abc import Callable from dataclasses import dataclass from typing import Any, Optional...

[View in documentation](modeling_idefics.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...  hidden_states = inputs_embeds          for idx, decoder_layer in enumerate(self.layers):             # TODO(ls)...

[View in documentation](modeling_idefics.py_docs.md)

### `down_proj`

Occurrences: 2

Context: ...size, intermediate_size, bias=False)         self.down_proj = nn.Linear(intermediate_size, hidden_size, bias=...

[View in documentation](modeling_idefics.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...d from transformers.models.siglip.modeling_siglip.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_idefics.py_docs.md)

### `embed_dim`

Occurrences: 4

Context: ...hidden_size if not hasattr(config.vision_config, "embed_dim") else config.vision_config.embed_dim            ...

[View in documentation](modeling_idefics.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...self.vocab_size = config.vocab_size          self.embed_tokens = IdeficsDecoupledEmbedding(             num_embe...

[View in documentation](modeling_idefics.py_docs.md)

### `embedding_dim`

Occurrences: 9

Context: ...dings,         num_additional_embeddings,         embedding_dim,         partially_freeze: Optional[bool] = False...

[View in documentation](modeling_idefics.py_docs.md)

### `encoder_outputs`

Occurrences: 1

Context: ...coder_decoder=False,     attention_mask=None,     encoder_outputs=None,     **model_kwargs, ):     expanded_return_...

[View in documentation](modeling_idefics.py_docs.md)

### `expand_inputs_for_generation`

Occurrences: 1

Context: ...: Optional[tuple[torch.FloatTensor]] = None   def expand_inputs_for_generation(     input_ids,     expand_size=1,     is_encoder...

[View in documentation](modeling_idefics.py_docs.md)

### `expand_size`

Occurrences: 2

Context: ... expand_inputs_for_generation(     input_ids,     expand_size=1,     is_encoder_decoder=False,     attention_ma...

[View in documentation](modeling_idefics.py_docs.md)

### `expanded_return_idx`

Occurrences: 8

Context: ... encoder_outputs=None,     **model_kwargs, ):     expanded_return_idx = (         torch.arange(input_ids.shape[0]).view...

[View in documentation](modeling_idefics.py_docs.md)

### `extra_repr`

Occurrences: 4

Context: ...l_embeddings          return full_vector      def extra_repr(self) -> str:         return f"num_embeddings={se...

[View in documentation](modeling_idefics.py_docs.md)

### `forward`

Occurrences: 11

Context: ...              dtype=dtype,             )      def forward(self, input_ids):         """         we have 2 e...

[View in documentation](modeling_idefics.py_docs.md)

### `freeze_lm_head`

Occurrences: 1

Context: ...  bias=False,             partially_freeze=config.freeze_lm_head,         )          # Initialize weights and appl...

[View in documentation](modeling_idefics.py_docs.md)

### `freeze_model`

Occurrences: 4

Context: ...      )      return input_ids, model_kwargs   def freeze_model(model, module_exceptions=[]):     mapping = {    ...

[View in documentation](modeling_idefics.py_docs.md)

### `freeze_relevant_params`

Occurrences: 2

Context: ...processing         self.post_init()          self.freeze_relevant_params(config)      def freeze_relevant_params(self, con...

[View in documentation](modeling_idefics.py_docs.md)

### `freeze_text_layers`

Occurrences: 4

Context: ....hidden_size,             partially_freeze=config.freeze_text_layers,             padding_idx=self.padding_idx,       ...

[View in documentation](modeling_idefics.py_docs.md)

### `freeze_text_module_exceptions`

Occurrences: 1

Context: ...ayers:             self.freeze_text_layers(config.freeze_text_module_exceptions)          if config.freeze_vision_layers:        ...

[View in documentation](modeling_idefics.py_docs.md)

### `freeze_vision_layers`

Occurrences: 2

Context: ...freeze_text_module_exceptions)          if config.freeze_vision_layers:             freeze_model(self.vision_model, modu...

[View in documentation](modeling_idefics.py_docs.md)

### `freeze_vision_module_exceptions`

Occurrences: 1

Context: ...model(self.vision_model, module_exceptions=config.freeze_vision_module_exceptions)      def freeze_text_layers(self, module_excepti...

[View in documentation](modeling_idefics.py_docs.md)

### `from`

Occurrences: 34

Context: ...ementations in this library. It has been modified from its # original forms to accommodate minor archite...

[View in documentation](modeling_idefics.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...xt          >>> model = IdeficsForVisionText2Text.from_pretrained("HuggingFaceM4/idefics-9b")         >>> processor...

[View in documentation](modeling_idefics.py_docs.md)

### `full_vector`

Occurrences: 3

Context: ...  input_ids[additional_vocab_indices] = 0         full_vector = F.embedding(input_ids, self.weight)          # ...

[View in documentation](modeling_idefics.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...r,     ):         super().__init__()         self.gate_proj = nn.Linear(hidden_size, intermediate_size, bias=...

[View in documentation](modeling_idefics.py_docs.md)

### `gated_cross_attn_layers`

Occurrences: 2

Context: ..._layers // self.cross_layer_interval         self.gated_cross_attn_layers = nn.ModuleList(             [IdeficsGatedCrossAt...

[View in documentation](modeling_idefics.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...ocessor(prompts, return_tensors="pt")         >>> generate_ids = model.generate(**inputs, max_new_tokens=6)     ...

[View in documentation](modeling_idefics.py_docs.md)

### `get_default_dtype`

Occurrences: 1

Context: ...eddings, device=self.inv_freq.device, dtype=torch.get_default_dtype()         )      def _set_cos_sin_cache(self, seq...

[View in documentation](modeling_idefics.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...tput_embeddings()         input_embeddings = self.get_input_embeddings()          if getattr(self.config, "tie_word_embe...

[View in documentation](modeling_idefics.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ings, IdeficsVisionTransformer   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_idefics.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...ing.         """         output_embeddings = self.get_output_embeddings()         input_embeddings = self.get_input_embed...

[View in documentation](modeling_idefics.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...         past_key_values_length = past_key_values.get_seq_length() if past_key_values is not None else 0         s...

[View in documentation](modeling_idefics.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...n range(num_cross_layers)]         )         self.gradient_checkpointing = False          self.norm = IdeficsRMSNorm(confi...

[View in documentation](modeling_idefics.py_docs.md)

### `head_dim`

Occurrences: 22

Context: ...osition_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k have the shape [ba...

[View in documentation](modeling_idefics.py_docs.md)

### `head_size`

Occurrences: 1

Context: ...:         # x: [bs, num_attention_heads, seq_len, head_size]         if seq_len > self.max_seq_len_cached:   ...

[View in documentation](modeling_idefics.py_docs.md)

### `hidden_act`

Occurrences: 6

Context: ...ize: int,         intermediate_size: int,         hidden_act: str,     ):         super().__init__()         s...

[View in documentation](modeling_idefics.py_docs.md)

### `hidden_size`

Occurrences: 50

Context: ...atTensor` of shape `(batch_size, sequence_length, hidden_size)`):         Sequence of hidden-states at the outp...

[View in documentation](modeling_idefics.py_docs.md)

### `hidden_states`

Occurrences: 74

Context: ...e     past_key_values: Optional[Cache] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None     at...

[View in documentation](modeling_idefics.py_docs.md)

### `https`

Occurrences: 6

Context: ...tance. For more details, see our [kv cache guide](https://huggingface.co/docs/transformers/en/kv_cache). ...

[View in documentation](modeling_idefics.py_docs.md)

### `image_attention_mask`

Occurrences: 45

Context: ...rgs.get("perceiver_embeddings")     model_kwargs["image_attention_mask"] = model_kwargs.get("image_attention_mask")     ...

[View in documentation](modeling_idefics.py_docs.md)

### `image_batch_size`

Occurrences: 2

Context: ...  if image_hidden_states is not None:             image_batch_size, image_sequence_length, _ = image_hidden_states.s...

[View in documentation](modeling_idefics.py_docs.md)

### `image_encoder_embeddings`

Occurrences: 17

Context: ...odel_kwargs.get("pixel_values")     model_kwargs["image_encoder_embeddings"] = model_kwargs.get("image_encoder_embeddings") ...

[View in documentation](modeling_idefics.py_docs.md)

### `image_hidden_shape`

Occurrences: 2

Context: ...ength, _ = image_hidden_states.size()             image_hidden_shape = (image_batch_size, image_sequence_length)      ...

[View in documentation](modeling_idefics.py_docs.md)

### `image_hidden_size`

Occurrences: 7

Context: ...           batch_size, num_images, image_seq_len, image_hidden_size = image_encoder_embeddings.size()             ima...

[View in documentation](modeling_idefics.py_docs.md)

### `image_hidden_states`

Occurrences: 38

Context: ...      input) to speed up sequential decoding.     image_hidden_states (`tuple(torch.FloatTensor)`, *optional*):        ...

[View in documentation](modeling_idefics.py_docs.md)

### `image_seq_len`

Occurrences: 9

Context: ... is not None:             batch_size, num_images, image_seq_len, image_hidden_size = image_encoder_embeddings.siz...

[View in documentation](modeling_idefics.py_docs.md)

### `image_sequence_length`

Occurrences: 2

Context: ...states is not None:             image_batch_size, image_sequence_length, _ = image_hidden_states.size()             image...

[View in documentation](modeling_idefics.py_docs.md)

### `image_size`

Occurrences: 2

Context: ...ing_idx=self.padding_idx,         )          self.image_size = config.vision_config.image_size         self.vi...

[View in documentation](modeling_idefics.py_docs.md)

### `images_kwargs`

Occurrences: 6

Context: ...ocessing based on `config.use_resampler`          images_kwargs = {}         if image_hidden_states is not None: ...

[View in documentation](modeling_idefics.py_docs.md)

### `in_features`

Occurrences: 10

Context: ...   then it will create `out_additional_features * in_features` additional parameters that are always trained. I...

[View in documentation](modeling_idefics.py_docs.md)

### `index_select`

Occurrences: 7

Context: ...input_ids.device)     )     input_ids = input_ids.index_select(0, expanded_return_idx)     model_kwargs["pixel_v...

[View in documentation](modeling_idefics.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...tional as F from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_idefics.py_docs.md)

### `input_embeddings`

Occurrences: 9

Context: ...embeddings = self.get_output_embeddings()         input_embeddings = self.get_input_embeddings()          if getattr...

[View in documentation](modeling_idefics.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...mask(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modeling_idefics.py_docs.md)

### `input_ids`

Occurrences: 29

Context: ...]] = None   def expand_inputs_for_generation(     input_ids,     expand_size=1,     is_encoder_decoder=False,...

[View in documentation](modeling_idefics.py_docs.md)

### `input_ids_additional_vocab`

Occurrences: 2

Context: ...h.where(input_ids >= self.num_embeddings)         input_ids_additional_vocab = input_ids[additional_vocab_indices]         add...

[View in documentation](modeling_idefics.py_docs.md)

### `input_layernorm`

Occurrences: 4

Context: ...den_act=config.hidden_act,         )         self.input_layernorm = IdeficsRMSNorm(config.hidden_size, eps=config.r...

[View in documentation](modeling_idefics.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...IdeficsConfig     base_model_prefix = "model"     input_modalities = ["image", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_idefics.py_docs.md)

### `inputs_embeds`

Occurrences: 19

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         pixe...

[View in documentation](modeling_idefics.py_docs.md)

### `intermediate_size`

Occurrences: 8

Context: ...(         self,         hidden_size: int,         intermediate_size: int,         hidden_act: str,     ):         sup...

[View in documentation](modeling_idefics.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 8

Context: ...        use_cache: Optional[bool] = None,         interpolate_pos_encoding: Optional[bool] = False,         cache_position: ...

[View in documentation](modeling_idefics.py_docs.md)

### `inv_freq`

Occurrences: 6

Context: ...ition_embeddings         self.base = base         inv_freq = 1.0 / (             self.base             ** (t...

[View in documentation](modeling_idefics.py_docs.md)

### `invert_attention_mask`

Occurrences: 1

Context: ...e=device)             image_attention_mask = self.invert_attention_mask(image_attention_mask)         else:             i...

[View in documentation](modeling_idefics.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...heads         self.dropout = dropout         self.is_causal = True         self.scaling = self.head_dim**-0.5...

[View in documentation](modeling_idefics.py_docs.md)

### `is_cross_attention`

Occurrences: 9

Context: ...heads: int,         dropout: float = 0.0,         is_cross_attention: bool = False,         config: Optional[PreTraine...

[View in documentation](modeling_idefics.py_docs.md)

### `is_encoder_decoder`

Occurrences: 4

Context: ...ttention blocks and optionally if         `config.is_encoder_decoder=True` in the cross-attention blocks) that can be ...

[View in documentation](modeling_idefics.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return q...

[View in documentation](modeling_idefics.py_docs.md)

### `k_layer_norm`

Occurrences: 2

Context: ...ad_dim, eps=config.rms_norm_eps)             self.k_layer_norm = IdeficsRMSNorm(self.head_dim, eps=config.rms_no...

[View in documentation](modeling_idefics.py_docs.md)

### `k_proj`

Occurrences: 4

Context: ...       bias=False,             )             self.k_proj = nn.Linear(kv_input_dim, num_heads * self.head_d...

[View in documentation](modeling_idefics.py_docs.md)

### `key_states`

Occurrences: 10

Context: ...2)         if not is_cross_attention:             key_states = self.k_proj(hidden_states).view(bsz, q_len, sel...

[View in documentation](modeling_idefics.py_docs.md)

### `key_value_states`

Occurrences: 7

Context: ...elf,         hidden_states: torch.Tensor,         key_value_states: Optional[torch.Tensor] = None,         attention...

[View in documentation](modeling_idefics.py_docs.md)

### `kv_cache`

Occurrences: 2

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidden-states (k...

[View in documentation](modeling_idefics.py_docs.md)

### `kv_input_dim`

Occurrences: 3

Context: ...          if self.is_cross_attention:             kv_input_dim = (                 self.hidden_size if not hasat...

[View in documentation](modeling_idefics.py_docs.md)

### `kv_len`

Occurrences: 4

Context: ...dim).transpose(1, 2)         else:             _, kv_len, _ = key_value_states.size()  # Note that, in thi...

[View in documentation](modeling_idefics.py_docs.md)

### `kv_seq_len`

Occurrences: 4

Context: ...s.size()  # Note that, in this case, `kv_len` == `kv_seq_len`             key_states = self.k_proj(key_value_s...

[View in documentation](modeling_idefics.py_docs.md)

### `last_hidden_state`

Occurrences: 5

Context: ...aseModelOutputWithPast(ModelOutput):     r"""     last_hidden_state (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_idefics.py_docs.md)

### `last_mask`

Occurrences: 3

Context: ... model_kwargs["image_attention_mask"]             last_mask = image_attention_mask[:, -1, :].unsqueeze(1)    ...

[View in documentation](modeling_idefics.py_docs.md)

### `layer_idx`

Occurrences: 15

Context: ...ne,         qk_layer_norms: bool = False,         layer_idx: Optional[int] = None,     ):         super().__i...

[View in documentation](modeling_idefics.py_docs.md)

### `layer_name`

Occurrences: 1

Context: ...tions": OutputRecorder(IdeficsAttention, index=1, layer_name="self_attn"),     }      @torch.no_grad()     def...

[View in documentation](modeling_idefics.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}      def __...

[View in documentation](modeling_idefics.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_idefics.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modeling_idefics.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...o no images         hidden_states = hidden_states.masked_fill((cross_attention_gate == 0)[:, :, None], 0.0)    ...

[View in documentation](modeling_idefics.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...sk.long().cumsum(-1) - 1             position_ids.masked_fill_(attention_mask == 0, 1)             position_ids ...

[View in documentation](modeling_idefics.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...masking_utils import create_causal_mask from ...modeling_layers...

[View in documentation](modeling_idefics.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...      >>> generate_ids = model.generate(**inputs, max_new_tokens=6)         >>> processor.batch_decode(generate_id...

[View in documentation](modeling_idefics.py_docs.md)

### `max_norm`

Occurrences: 1

Context: ...rd `nn.Embedding` such as `padding_idx`,         `max_norm` or `norm_type`. We are not supporting these.    ...

[View in documentation](modeling_idefics.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...ing(torch.nn.Module):     def __init__(self, dim, max_position_embeddings=2048, base=10000, device=None):         super()._...

[View in documentation](modeling_idefics.py_docs.md)

### `max_seq_len_cached`

Occurrences: 3

Context: ...cache(self, seq_len, device, dtype):         self.max_seq_len_cached = seq_len         t = torch.arange(self.max_seq_l...

[View in documentation](modeling_idefics.py_docs.md)

### `missing_keys`

Occurrences: 1

Context: ...      self.post_init()      def tie_weights(self, missing_keys=None):         """         Overwrite `transformer...

[View in documentation](modeling_idefics.py_docs.md)

### `model_inputs`

Occurrences: 4

Context: ...s.pop("interpolate_pos_encoding", False)          model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modeling_idefics.py_docs.md)

### `model_kwargs`

Occurrences: 36

Context: ...ention_mask=None,     encoder_outputs=None,     **model_kwargs, ):     expanded_return_idx = (         torch.ara...

[View in documentation](modeling_idefics.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_idefics.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import ModelOutput from ...modeling_utils import ...

[View in documentation](modeling_idefics.py_docs.md)

### `modeling_siglip`

Occurrences: 1

Context: ...oj(x))   # Copied from transformers.models.siglip.modeling_siglip.eager_attention_forward def eager_attention_forwa...

[View in documentation](modeling_idefics.py_docs.md)

### `modeling_utils`

Occurrences: 2

Context: ...om ...modeling_outputs import ModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedConfig,...

[View in documentation](modeling_idefics.py_docs.md)

### `module_exceptions`

Occurrences: 10

Context: ...input_ids, model_kwargs   def freeze_model(model, module_exceptions=[]):     mapping = {         "LayerNorm": nn.Laye...

[View in documentation](modeling_idefics.py_docs.md)

### `module_exceptions_mapped`

Occurrences: 2

Context: ...ear,         "Embedding": nn.Embedding,     }     module_exceptions_mapped = [mapping[m] for m in module_exceptions]     for...

[View in documentation](modeling_idefics.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...dex=1, layer_name="self_attn"),     }      @torch.no_grad()     def _init_weights(self, module):         # ...

[View in documentation](modeling_idefics.py_docs.md)

### `norm_type`

Occurrences: 1

Context: ...ng` such as `padding_idx`,         `max_norm` or `norm_type`. We are not supporting these.         """       ...

[View in documentation](modeling_idefics.py_docs.md)

### `num_additional_embeddings`

Occurrences: 17

Context: ...or frozen (i.e. `partially_freeze=True`), and if `num_additional_embeddings` > 0,     then it will create `num_additional_emb...

[View in documentation](modeling_idefics.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ...forward(self, x, seq_len=None):         # x: [bs, num_attention_heads, seq_len, head_size]         if seq_len > self.ma...

[View in documentation](modeling_idefics.py_docs.md)

### `num_cross_layers`

Occurrences: 2

Context: ...er_interval = config.cross_layer_interval         num_cross_layers = config.num_hidden_layers // self.cross_layer_in...

[View in documentation](modeling_idefics.py_docs.md)

### `num_embeddings`

Occurrences: 20

Context: ...     """      def __init__(         self,         num_embeddings,         num_additional_embeddings,         embed...

[View in documentation](modeling_idefics.py_docs.md)

### `num_heads`

Occurrences: 23

Context: ...(         self,         hidden_size: int,         num_heads: int,         dropout: float = 0.0,         is_cr...

[View in documentation](modeling_idefics.py_docs.md)

### `num_hidden_layers`

Occurrences: 3

Context: ..."""     Transformer decoder consisting of `config.num_hidden_layers` layers. Each layer is a [`IdeficsDecoderLayer`] ...

[View in documentation](modeling_idefics.py_docs.md)

### `num_images`

Occurrences: 11

Context: ...the output of the image embeddings, `(batch_size, num_images,         sequence_length, hidden_size)`.         ...

[View in documentation](modeling_idefics.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...           bias=False,             )         self.o_proj = nn.Linear(             num_heads * self.head_di...

[View in documentation](modeling_idefics.py_docs.md)

### `out_additional_features`

Occurrences: 16

Context: ...or frozen (i.e. `partially_freeze=True`), and if `out_additional_features` > 0,     then it will create `out_additional_fea...

[View in documentation](modeling_idefics.py_docs.md)

### `out_features`

Occurrences: 10

Context: ...(         self,         in_features: int,         out_features: int,         out_additional_features: int = 0,  ...

[View in documentation](modeling_idefics.py_docs.md)

### `output_embeddings`

Occurrences: 8

Context: ...nd IdeficsDecoupledEmbedding.         """         output_embeddings = self.get_output_embeddings()         input_embe...

[View in documentation](modeling_idefics.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...config = config         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modeling_idefics.py_docs.md)

### `padding_idx`

Occurrences: 14

Context: ...         device=None,         dtype=None,         padding_idx=None,         **kwargs,     ) -> None:         ""...

[View in documentation](modeling_idefics.py_docs.md)

### `paper`

Occurrences: 2

Context: ...->ij", t, self.inv_freq)         # Different from paper, but it uses a different permutation in order to ...

[View in documentation](modeling_idefics.py_docs.md)

### `partially_freeze`

Occurrences: 20

Context: ... regular `weight` can be trained or frozen (i.e. `partially_freeze=True`), and if `num_additional_embeddings` > 0,  ...

[View in documentation](modeling_idefics.py_docs.md)

### `past_key_values`

Occurrences: 36

Context: ...tput of the last layer of the model.          If `past_key_values` is used only the last hidden-state of the sequen...

[View in documentation](modeling_idefics.py_docs.md)

### `past_key_values_length`

Occurrences: 4

Context: ...size, seq_length, _ = inputs_embeds.shape         past_key_values_length = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_idefics.py_docs.md)

### `perceiver_config`

Occurrences: 6

Context: ...pler         if config.use_resampler:             perceiver_config = config.perceiver_config             self.percei...

[View in documentation](modeling_idefics.py_docs.md)

### `perceiver_embeddings`

Occurrences: 22

Context: ...get("image_encoder_embeddings")     model_kwargs["perceiver_embeddings"] = model_kwargs.get("perceiver_embeddings")     ...

[View in documentation](modeling_idefics.py_docs.md)

### `perceiver_resampler`

Occurrences: 2

Context: ...config = config.perceiver_config             self.perceiver_resampler = IdeficsPerceiverResampler(                 conf...

[View in documentation](modeling_idefics.py_docs.md)

### `pixel_values`

Occurrences: 23

Context: ..._select(0, expanded_return_idx)     model_kwargs["pixel_values"] = model_kwargs.get("pixel_values")     model_kw...

[View in documentation](modeling_idefics.py_docs.md)

### `position_ids`

Occurrences: 34

Context: ...im=-1)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids, unsqueeze_dim=1):     """Applies Rotary Position...

[View in documentation](modeling_idefics.py_docs.md)

### `post_attention_layernorm`

Occurrences: 4

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = IdeficsRMSNorm(config.hidden_size, eps=config.r...

[View in documentation](modeling_idefics.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()          self.freeze_relevant_params(config)   ...

[View in documentation](modeling_idefics.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...s=outputs.image_hidden_states,         )      def prepare_inputs_for_generation(         self,         input_ids,         attenti...

[View in documentation](modeling_idefics.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...CTIONS, PreTrainedConfig, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_idefics.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ... = sin[position_ids].unsqueeze(unsqueeze_dim)     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_idefics.py_docs.md)

### `q_layer_norm`

Occurrences: 2

Context: ...         if self.qk_layer_norms:             self.q_layer_norm = IdeficsRMSNorm(self.head_dim, eps=config.rms_no...

[View in documentation](modeling_idefics.py_docs.md)

### `q_len`

Occurrences: 6

Context: ...ion or key_value_states is not None          bsz, q_len, _ = hidden_states.size()          query_states =...

[View in documentation](modeling_idefics.py_docs.md)

### `q_proj`

Occurrences: 3

Context: ...n_config.embed_dim             )             self.q_proj = nn.Linear(                 self.hidden_size,   ...

[View in documentation](modeling_idefics.py_docs.md)

### `qk_layer_norms`

Occurrences: 7

Context: ...onfig: Optional[PreTrainedConfig] = None,         qk_layer_norms: bool = False,         layer_idx: Optional[int] =...

[View in documentation](modeling_idefics.py_docs.md)

### `query_states`

Occurrences: 6

Context: ...    bsz, q_len, _ = hidden_states.size()          query_states = self.q_proj(hidden_states).view(bsz, q_len, sel...

[View in documentation](modeling_idefics.py_docs.md)

### `register_buffer`

Occurrences: 3

Context: ...e=torch.float) / self.dim)         )         self.register_buffer("inv_freq", inv_freq, persistent=False)          ...

[View in documentation](modeling_idefics.py_docs.md)

### `requires_grad_`

Occurrences: 5

Context: ... in module_exceptions_mapped):             module.requires_grad_(True)  # Explicitly setting it to true to avoid a...

[View in documentation](modeling_idefics.py_docs.md)

### `resampler_depth`

Occurrences: 1

Context: ...onfig.embed_dim,                 perceiver_config.resampler_depth,                 perceiver_config.resampler_n_hea...

[View in documentation](modeling_idefics.py_docs.md)

### `resampler_head_dim`

Occurrences: 1

Context: ...sampler_n_heads,                 perceiver_config.resampler_head_dim,                 perceiver_config.resampler_n_lat...

[View in documentation](modeling_idefics.py_docs.md)

### `resampler_n_heads`

Occurrences: 1

Context: ...resampler_depth,                 perceiver_config.resampler_n_heads,                 perceiver_config.resampler_head_...

[View in documentation](modeling_idefics.py_docs.md)

### `resampler_n_latents`

Occurrences: 1

Context: ...ampler_head_dim,                 perceiver_config.resampler_n_latents,             )          self.layers = nn.ModuleLi...

[View in documentation](modeling_idefics.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...os_encoding=interpolate_pos_encoding,             return_dict=True,             cache_position=cache_position, ...

[View in documentation](modeling_idefics.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...    ... ]         >>> inputs = processor(prompts, return_tensors="pt")         >>> generate_ids = model.generate(*...

[View in documentation](modeling_idefics.py_docs.md)

### `rms_norm_eps`

Occurrences: 7

Context: ...r_norm = IdeficsRMSNorm(self.head_dim, eps=config.rms_norm_eps)             self.k_layer_norm = IdeficsRMSNorm(s...

[View in documentation](modeling_idefics.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...e,             bias=False,         )         self.rotary_emb = IdeficsEmbedding(self.head_dim)          self.q...

[View in documentation](modeling_idefics.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...ched[:seq_len].to(dtype=x.dtype),         )   def rotate_half(x):     """Rotates half the hidden dims of the in...

[View in documentation](modeling_idefics.py_docs.md)

### `scaled_dot_product_attention`

Occurrences: 1

Context: ...attention          if not hasattr(nn.functional, "scaled_dot_product_attention"):             raise ValueError("this model requi...

[View in documentation](modeling_idefics.py_docs.md)

### `scratch`

Occurrences: 2

Context: ... version of Idefics isn't meant for training from scratch - only         # inference and fine-tuning - so t...

[View in documentation](modeling_idefics.py_docs.md)

### `self_attn`

Occurrences: 3

Context: ...elf.hidden_size = config.hidden_size         self.self_attn = IdeficsAttention(             hidden_size=self....

[View in documentation](modeling_idefics.py_docs.md)

### `seq_len`

Occurrences: 19

Context: ...ork.         self._set_cos_sin_cache(             seq_len=max_position_embeddings, device=self.inv_freq.dev...

[View in documentation](modeling_idefics.py_docs.md)

### `seq_length`

Occurrences: 6

Context: ...micCache(config=self.config)          batch_size, seq_length, _ = inputs_embeds.shape         past_key_values_...

[View in documentation](modeling_idefics.py_docs.md)

### `seq_length_with_past`

Occurrences: 2

Context: ...h() if past_key_values is not None else 0         seq_length_with_past = seq_length + past_key_values_length          if...

[View in documentation](modeling_idefics.py_docs.md)

### `sequence_length`

Occurrences: 5

Context: ...state (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):         Sequence of hidden-state...

[View in documentation](modeling_idefics.py_docs.md)

### `sin_cached`

Occurrences: 2

Context: ..., persistent=False)         self.register_buffer("sin_cached", emb.sin().to(dtype), persistent=False)      def...

[View in documentation](modeling_idefics.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> processor.batch_decode(generate_ids, skip_special_tokens=True)         ```"""         outputs: IdeficsBase...

[View in documentation](modeling_idefics.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_idefics.py_docs.md)

### `src_len`

Occurrences: 1

Context: ...ion mask of size             `(batch, 1, tgt_len, src_len)` where padding elements are indicated by very la...

[View in documentation](modeling_idefics.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...del"     input_modalities = ["image", "text"]     supports_gradient_checkpointing = True     _no_split_modules = ["IdeficsDecoderLa...

[View in documentation](modeling_idefics.py_docs.md)

### `text_seq_len`

Occurrences: 2

Context: ...ention_mask compatible with hidden states         text_seq_len = image_attention_mask.size(1)         image_atte...

[View in documentation](modeling_idefics.py_docs.md)

### `tgt_len`

Occurrences: 1

Context: ...ge attention mask of size             `(batch, 1, tgt_len, src_len)` where padding elements are indicated b...

[View in documentation](modeling_idefics.py_docs.md)

### `tie_weights`

Occurrences: 2

Context: ...inal processing         self.post_init()      def tie_weights(self, missing_keys=None):         """         Ove...

[View in documentation](modeling_idefics.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...ut_embeddings()          if getattr(self.config, "tie_word_embeddings", True):             output_embeddings.weight = i...

[View in documentation](modeling_idefics.py_docs.md)

### `token_type_ids`

Occurrences: 5

Context: ...model_kwargs.get("image_attention_mask")      if "token_type_ids" in model_kwargs:         token_type_ids = model_...

[View in documentation](modeling_idefics.py_docs.md)

### `torch`

Occurrences: 124

Context: ...s from typing import Any, Optional, Union  import torch import torch.nn.functional as F from torch import...

[View in documentation](modeling_idefics.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ... import Any, Optional, Union  import torch import torch.nn.functional as F from torch import nn  from ... import initia...

[View in documentation](modeling_idefics.py_docs.md)

### `transformers`

Occurrences: 5

Context: ... our [kv cache guide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidd...

[View in documentation](modeling_idefics.py_docs.md)

### `transformers.models.siglip.modeling_siglip.eager_attention_forward`

Occurrences: 1

Context: ....gate_proj(x)) * self.up_proj(x))   # Copied from transformers.models.siglip.modeling_siglip.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_idefics.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...seq_len_cached, device=device, dtype=torch.int64).type_as(self.inv_freq)          freqs = torch.einsum("i,j...

[View in documentation](modeling_idefics.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Any, Optional, Union  import torch import ...

[View in documentation](modeling_idefics.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...pply_rotary_pos_emb(q, k, cos, sin, position_ids, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_idefics.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ...diate_size, hidden_size, bias=False)         self.up_proj = nn.Linear(hidden_size, intermediate_size, bias=...

[View in documentation](modeling_idefics.py_docs.md)

### `use_cache`

Occurrences: 13

Context: ...t_key_values (`Cache`, *optional*, returned when `use_cache=True` is passed or when `config.use_cache=True`):...

[View in documentation](modeling_idefics.py_docs.md)

### `use_resampler`

Occurrences: 5

Context: ...          # Perceiver Resampler         if config.use_resampler:             perceiver_config = config.perceiver_...

[View in documentation](modeling_idefics.py_docs.md)

### `v_proj`

Occurrences: 4

Context: ...ads * self.head_dim, bias=False)             self.v_proj = nn.Linear(                 kv_input_dim,       ...

[View in documentation](modeling_idefics.py_docs.md)

### `value_states`

Occurrences: 6

Context: ...heads, self.head_dim).transpose(1, 2)             value_states = self.v_proj(hidden_states).view(bsz, q_len, sel...

[View in documentation](modeling_idefics.py_docs.md)

### `variance_epsilon`

Occurrences: 3

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modeling_idefics.py_docs.md)

### `vision_config`

Occurrences: 8

Context: ...           self.hidden_size if not hasattr(config.vision_config, "embed_dim") else config.vision_config.embed_dim...

[View in documentation](modeling_idefics.py_docs.md)

### `vision_model`

Occurrences: 5

Context: ...tation = config._attn_implementation         self.vision_model = IdeficsVisionTransformer(config.vision_config) ...

[View in documentation](modeling_idefics.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...r` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores of the language mod...

[View in documentation](modeling_idefics.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...         if layer_idx is None:             logger.warning_once(                 f"Instantiating {self.__class__....

[View in documentation](modeling_idefics.py_docs.md)

