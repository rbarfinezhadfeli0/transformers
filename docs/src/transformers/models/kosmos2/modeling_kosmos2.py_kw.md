# Keywords: modeling_kosmos2.py

**File**: `src/transformers/models/kosmos2/modeling_kosmos2.py`
**Keywords extracted**: 317

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, E...

[View in documentation](modeling_kosmos2.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 3

Context: ...hCrossAttentions, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `AutoProcessor`

Occurrences: 4

Context: ...ort requests         >>> from transformers import AutoProcessor, Kosmos2Model          >>> model = Kosmos2Model.f...

[View in documentation](modeling_kosmos2.py_docs.md)

### `BartAttention`

Occurrences: 1

Context: ...Similar to transformers.models.bart.modeling_bart.BartAttention.__init__ except an additional `inner_attn_ln`.   ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `BaseModelOutput`

Occurrences: 3

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPastAndCrossAttentions,  ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 5

Context: ...odeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPastAndCrossAttentions,     BaseModelOutputWithPooling,     CausalLMOutp...

[View in documentation](modeling_kosmos2.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 8

Context: ...   BaseModelOutputWithPastAndCrossAttentions,     BaseModelOutputWithPooling,     CausalLMOutputWithCrossAttentions, ) from .....

[View in documentation](modeling_kosmos2.py_docs.md)

### `Cache`

Occurrences: 15

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...genera...

[View in documentation](modeling_kosmos2.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...odel."""  import math from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_kosmos2.py_docs.md)

### `DynamicCache`

Occurrences: 4

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import Ge...

[View in documentation](modeling_kosmos2.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 4

Context: ...N from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_kosmos2.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 4

Context: ...xin from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_kosmos2.py_docs.md)

### `FloatTensor`

Occurrences: 35

Context: ... up sequential decoding.     image_embeds (`torch.FloatTensor` of shape `(batch_size, latent_query_num, hidden_...

[View in documentation](modeling_kosmos2.py_docs.md)

### `GenerationMixin`

Occurrences: 4

Context: ...he, EncoderDecoderCache from ...generation import GenerationMixin from ...modeling_flash_attention_utils import Fla...

[View in documentation](modeling_kosmos2.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 3

Context: ...ashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_kosmos2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...utf-8 # Copyright 2023 Microsoft Research and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_kosmos2.py_docs.md)

### `Image`

Occurrences: 4

Context: ...s:          ```python         >>> from PIL import Image         >>> import requests         >>> from tran...

[View in documentation](modeling_kosmos2.py_docs.md)

### `KOSMOS`

Occurrences: 4

Context: ...s and # limitations under the License. """PyTorch KOSMOS-2 model."""  import math from collections.abc imp...

[View in documentation](modeling_kosmos2.py_docs.md)

### `Kosmos2Config`

Occurrences: 7

Context: ...ing, torch_int from .configuration_kosmos2 import Kosmos2Config, Kosmos2TextConfig, Kosmos2VisionConfig   logger ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `Kosmos2ForConditionalGeneration`

Occurrences: 7

Context: ...     custom_intro="""     Model output class for `Kosmos2ForConditionalGeneration`.     """ ) class Kosmos2ForConditionalGeneration...

[View in documentation](modeling_kosmos2.py_docs.md)

### `Kosmos2ForConditionalGenerationModelOutput`

Occurrences: 3

Context: ...Kosmos2ForConditionalGeneration`.     """ ) class Kosmos2ForConditionalGenerationModelOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_kosmos2.py_docs.md)

### `Kosmos2ImageToTextProjection`

Occurrences: 12

Context: ...      Sequence of hidden-states at the output of `Kosmos2ImageToTextProjection`.     projection_attentions (`tuple(torch.FloatTe...

[View in documentation](modeling_kosmos2.py_docs.md)

### `Kosmos2Model`

Occurrences: 6

Context: ...initializer_factor         elif isinstance(self, (Kosmos2Model, Kosmos2ForConditionalGeneration)):             f...

[View in documentation](modeling_kosmos2.py_docs.md)

### `Kosmos2ModelOutput`

Occurrences: 3

Context: ...ooling of the last hidden states.     """ ) class Kosmos2ModelOutput(ModelOutput):     r"""     past_key_values (`Cach...

[View in documentation](modeling_kosmos2.py_docs.md)

### `Kosmos2PreTrainedModel`

Occurrences: 7

Context: ...oss_attentions,         )   @auto_docstring class Kosmos2PreTrainedModel(PreTrainedModel):     config: Kosmos2Config     i...

[View in documentation](modeling_kosmos2.py_docs.md)

### `Kosmos2TextBlock`

Occurrences: 4

Context: ...f.training)          return hidden_states   class Kosmos2TextBlock(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_kosmos2.py_docs.md)

### `Kosmos2TextFFN`

Occurrences: 3

Context: ...         return attn_output, attn_weights   class Kosmos2TextFFN(nn.Module):     def __init__(self, config: Kosmos...

[View in documentation](modeling_kosmos2.py_docs.md)

### `Kosmos2TextForCausalLM`

Occurrences: 4

Context: ...r          if isinstance(self, (Kosmos2TextModel, Kosmos2TextForCausalLM)):             std = self.config.init_std        ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `Kosmos2TextModel`

Occurrences: 3

Context: ....initializer_factor          if isinstance(self, (Kosmos2TextModel, Kosmos2TextForCausalLM)):             std = self...

[View in documentation](modeling_kosmos2.py_docs.md)

### `Kosmos2TextSinusoidalPositionalEmbedding`

Occurrences: 2

Context: ...edding` but allowing to pass `position_ids` class Kosmos2TextSinusoidalPositionalEmbedding(nn.Module):     """This module produces sinusoida...

[View in documentation](modeling_kosmos2.py_docs.md)

### `Kosmos2TextTransformer`

Occurrences: 4

Context: ...ross_attn_weights)         return outputs   class Kosmos2TextTransformer(nn.Module):     """     Transformer decoder consi...

[View in documentation](modeling_kosmos2.py_docs.md)

### `Kosmos2VisionAttention`

Occurrences: 3

Context: ...us()     return attn_output, attn_weights   class Kosmos2VisionAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_kosmos2.py_docs.md)

### `Kosmos2VisionEmbeddings`

Occurrences: 3

Context: ...lip.CLIPVisionEmbeddings with CLIP->Kosmos2 class Kosmos2VisionEmbeddings(nn.Module):     def __init__(self, config: Kosmos...

[View in documentation](modeling_kosmos2.py_docs.md)

### `Kosmos2VisionEncoder`

Occurrences: 2

Context: ....AltCLIPEncoder with AltCLIP->Kosmos2Vision class Kosmos2VisionEncoder(nn.Module):     """     Transformer encoder consi...

[View in documentation](modeling_kosmos2.py_docs.md)

### `Kosmos2VisionEncoderLayer`

Occurrences: 4

Context: ...LIPEncoderLayer with AltCLIP->Kosmos2Vision class Kosmos2VisionEncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_kosmos2.py_docs.md)

### `Kosmos2VisionMLP`

Occurrences: 3

Context: ...eling_clip.CLIPMLP with CLIP->Kosmos2Vision class Kosmos2VisionMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `Kosmos2VisionModel`

Occurrences: 6

Context: ...ooling`, *optional*):         The output of the [`Kosmos2VisionModel`].     """      last_hidden_state: Optional[torch...

[View in documentation](modeling_kosmos2.py_docs.md)

### `Kosmos2VisionTransformer`

Occurrences: 2

Context: ...former` but without docstring for `forward` class Kosmos2VisionTransformer(nn.Module):     # Copied from transformers.models...

[View in documentation](modeling_kosmos2.py_docs.md)

### `KosmosTextAttention`

Occurrences: 5

Context: ... incremental_indices.long() + padding_idx   class KosmosTextAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_kosmos2.py_docs.md)

### `LayerDrop`

Occurrences: 1

Context: ...ayer in enumerate(self.layers):             # add LayerDrop (see https://huggingface.co/papers/1909.11556 for...

[View in documentation](modeling_kosmos2.py_docs.md)

### `LayerNorm`

Occurrences: 11

Context: ...onAttention(config)         self.layer_norm1 = nn.LayerNorm(self.embed_dim, eps=config.layer_norm_eps)       ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `LongTensor`

Occurrences: 4

Context: ...ch.Tensor] = None,         labels: Optional[torch.LongTensor] = None,         use_cache: Optional[bool] = None...

[View in documentation](modeling_kosmos2.py_docs.md)

### `ModelOutput`

Occurrences: 4

Context: ...ocessing_utils import Unpack from ...utils import ModelOutput, TransformersKwargs, auto_docstring, can_return_t...

[View in documentation](modeling_kosmos2.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...    self.config = config         self.layers = nn.ModuleList([Kosmos2VisionEncoderLayer(config) for _ in range...

[View in documentation](modeling_kosmos2.py_docs.md)

### `PositionEmbedding`

Occurrences: 1

Context: ...ition ids, so we need to create them correctly in PositionEmbedding layer         model_inputs.pop("position_ids", No...

[View in documentation](modeling_kosmos2.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_kosmos2.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch KOSMOS-2 model."""  import math from collections....

[View in documentation](modeling_kosmos2.py_docs.md)

### `RobertaEmbeddings`

Occurrences: 1

Context: ...from transformers.models.roberta.modeling_roberta.RobertaEmbeddings.create_position_ids_from_input_ids     def create...

[View in documentation](modeling_kosmos2.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...ing head (scores for each vocabulary token before SoftMax).     past_key_values (`Cache`, *optional*, retur...

[View in documentation](modeling_kosmos2.py_docs.md)

### `TransformersKwargs`

Occurrences: 3

Context: ...s import Unpack from ...utils import ModelOutput, TransformersKwargs, auto_docstring, can_return_tuple, logging, torch...

[View in documentation](modeling_kosmos2.py_docs.md)

### `Unpack`

Occurrences: 6

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import ModelOutput, TransformersKwa...

[View in documentation](modeling_kosmos2.py_docs.md)

### `ValueError`

Occurrences: 10

Context: ...e or width != self.image_size):             raise ValueError(                 f"Input image size ({height}*{wi...

[View in documentation](modeling_kosmos2.py_docs.md)

### `__init__`

Occurrences: 38

Context: ...class Kosmos2VisionEmbeddings(nn.Module):     def __init__(self, config: Kosmos2VisionConfig):         super...

[View in documentation](modeling_kosmos2.py_docs.md)

### `_expand_mask`

Occurrences: 3

Context: ...fig   logger = logging.get_logger(__name__)   def _expand_mask(mask: torch.Tensor, dtype: torch.dtype, tgt_len: ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...upports_sdpa = True      @torch.no_grad()     def _init_weights(self, module: nn.Module):         """Initialize t...

[View in documentation](modeling_kosmos2.py_docs.md)

### `_make_causal_mask`

Occurrences: 2

Context: ...ask.to(torch.bool), torch.finfo(dtype).min)   def _make_causal_mask(     input_ids_shape: torch.Size, dtype: torch.dt...

[View in documentation](modeling_kosmos2.py_docs.md)

### `_prepare_decoder_attention_mask`

Occurrences: 2

Context: ...     self.gradient_checkpointing = False      def _prepare_decoder_attention_mask(self, attention_mask, input_shape, inputs_embeds,...

[View in documentation](modeling_kosmos2.py_docs.md)

### `activation_dropout`

Occurrences: 3

Context: ...= ACT2FN[config.activation_function]         self.activation_dropout = config.activation_dropout          self.fc1 = n...

[View in documentation](modeling_kosmos2.py_docs.md)

### `activation_fn`

Occurrences: 4

Context: ...nit__()         self.config = config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn...

[View in documentation](modeling_kosmos2.py_docs.md)

### `activation_function`

Occurrences: 1

Context: ...ropout         self.activation_fn = ACT2FN[config.activation_function]         self.activation_dropout = config.activat...

[View in documentation](modeling_kosmos2.py_docs.md)

### `add_cross_attention`

Occurrences: 2

Context: ...im, eps=config.layer_norm_eps)          if config.add_cross_attention:             self.encoder_attn = KosmosTextAttent...

[View in documentation](modeling_kosmos2.py_docs.md)

### `add_eos_token`

Occurrences: 1

Context: ...sor(text=text, images=image, return_tensors="pt", add_eos_token=True)          >>> last_hidden_state = model(    ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `add_inner_attn_layernorm`

Occurrences: 5

Context: ...      is_decoder: Optional[bool] = False,         add_inner_attn_layernorm: Optional[bool] = False,         bias: Optional[b...

[View in documentation](modeling_kosmos2.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...w_width),             mode="bicubic",             align_corners=False,         )          patch_pos_embed = patch...

[View in documentation](modeling_kosmos2.py_docs.md)

### `all_attentions`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None          hidd...

[View in documentation](modeling_kosmos2.py_docs.md)

### `all_cross_attentions`

Occurrences: 3

Context: ...attns = () if output_attentions else None         all_cross_attentions = () if (output_attentions and encoder_hidden_sta...

[View in documentation](modeling_kosmos2.py_docs.md)

### `all_hidden_states`

Occurrences: 4

Context: ...=self.training)          # decoder layers         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_kosmos2.py_docs.md)

### `all_self_attns`

Occurrences: 3

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None         all_c...

[View in documentation](modeling_kosmos2.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...self.head_dim**-0.5         self.dropout = config.attention_dropout         self.is_causal = False          self.k_pr...

[View in documentation](modeling_kosmos2.py_docs.md)

### `attention_heads`

Occurrences: 3

Context: ..._dim=self.embed_dim,             num_heads=config.attention_heads,             dropout=config.attention_dropout,   ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `attention_interface`

Occurrences: 6

Context: ...usal = causal_attention_mask is not None          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_kosmos2.py_docs.md)

### `attention_mask`

Occurrences: 54

Context: ...t_len: Optional[int] = None):     """     Expands attention_mask from `[bsz, seq_len]` to `[bsz, 1, tgt_seq_len, s...

[View in documentation](modeling_kosmos2.py_docs.md)

### `attn_output`

Occurrences: 18

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_kosmos2.py_docs.md)

### `attn_weights`

Occurrences: 18

Context: ...t,     dropout: float = 0.0,     **kwargs, ):     attn_weights = torch.matmul(query, key.transpose(-1, -2)) * sc...

[View in documentation](modeling_kosmos2.py_docs.md)

### `auto_docstring`

Occurrences: 12

Context: ... ...utils import ModelOutput, TransformersKwargs, auto_docstring, can_return_tuple, logging, torch_int from .confi...

[View in documentation](modeling_kosmos2.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...     ... )         >>> generated_text = processor.batch_decode(generated_ids, skip_special_tokens=True)[0]      ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `batch_size`

Occurrences: 33

Context: ...     image_embeds (`torch.FloatTensor` of shape `(batch_size, latent_query_num, hidden_size)`, *optional*):   ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `cache`

Occurrences: 4

Context: ...s.Cache`] instance. For more details, see our [kv cache guide](https://huggingface.co/docs/transformers/e...

[View in documentation](modeling_kosmos2.py_docs.md)

### `cache_position`

Occurrences: 23

Context: ...         output_attentions: bool = False,         cache_position: Optional[torch.Tensor] = None,         **kwargs,...

[View in documentation](modeling_kosmos2.py_docs.md)

### `cache_utils`

Occurrences: 3

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_kosmos2.py_docs.md)

### `can_return_tuple`

Occurrences: 6

Context: ... ModelOutput, TransformersKwargs, auto_docstring, can_return_tuple, logging, torch_int from .configuration_kosmos2 i...

[View in documentation](modeling_kosmos2.py_docs.md)

### `causal_attention_mask`

Occurrences: 14

Context: ...tion_mask: Optional[torch.Tensor] = None,         causal_attention_mask: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_kosmos2.py_docs.md)

### `class_embedding`

Occurrences: 3

Context: ...self.patch_size = config.patch_size          self.class_embedding = nn.Parameter(torch.randn(self.embed_dim))      ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `class_embeds`

Occurrences: 2

Context: ... patch_embeds.flatten(2).transpose(1, 2)          class_embeds = self.class_embedding.expand(batch_size, 1, -1) ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `class_pos_embed`

Occurrences: 2

Context: ...lf.position_embedding(self.position_ids)          class_pos_embed = position_embedding[:, :1]         patch_pos_emb...

[View in documentation](modeling_kosmos2.py_docs.md)

### `cleanup_and_extract`

Occurrences: 1

Context: ...processor.post_process_generation(generated_text, cleanup_and_extract=False)         >>> processed_text         '<groun...

[View in documentation](modeling_kosmos2.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: .... """PyTorch KOSMOS-2 model."""  import math from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_kosmos2.py_docs.md)

### `combined_attention_mask`

Occurrences: 6

Context: ...en] -> [bsz, 1, tgt_seq_len, src_seq_len]         combined_attention_mask = None         if input_shape[-1] > 1:           ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `create_position_ids_from_input_ids`

Occurrences: 3

Context: ...emain padded.                 position_ids = self.create_position_ids_from_input_ids(                     input_ids, self.padding_idx,...

[View in documentation](modeling_kosmos2.py_docs.md)

### `create_position_ids_from_inputs_embeds`

Occurrences: 3

Context: ..._ids is None:                 position_ids = self.create_position_ids_from_inputs_embeds(                     inputs_embeds, past_key_valu...

[View in documentation](modeling_kosmos2.py_docs.md)

### `cross_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.cross_attention_cache                 else:                     curr_pa...

[View in documentation](modeling_kosmos2.py_docs.md)

### `cross_attentions`

Occurrences: 4

Context: ...not None and is_updated:             # reuse k,v, cross_attentions             key_states = curr_past_key_values.lay...

[View in documentation](modeling_kosmos2.py_docs.md)

### `cross_attn_weights`

Occurrences: 3

Context: ...n_states          # Cross-Attention Block         cross_attn_weights = None         if encoder_hidden_states is not No...

[View in documentation](modeling_kosmos2.py_docs.md)

### `curr_past_key_values`

Occurrences: 6

Context: ...l key/value_states from cache                     curr_past_key_values = past_key_values.cross_attention_cache          ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...  curr_past_key_values = past_key_values          current_states = encoder_hidden_states if is_cross_attention els...

[View in documentation](modeling_kosmos2.py_docs.md)

### `custom_intro`

Occurrences: 5

Context: ..._values_length)   @dataclass @auto_docstring(     custom_intro="""     Base class for text model's outputs that ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Any, Optional, Union  import t...

[View in documentation](modeling_kosmos2.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from dataclasses import dataclass from typing import Any, Optional...

[View in documentation](modeling_kosmos2.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...n_states is not None) else None          for idx, decoder_layer in enumerate(self.layers):             # add Laye...

[View in documentation](modeling_kosmos2.py_docs.md)

### `dropout_probability`

Occurrences: 2

Context: ...s,)             if self.training:                 dropout_probability = torch.rand([])                 if dropout_proba...

[View in documentation](modeling_kosmos2.py_docs.md)

### `eager_attention_forward`

Occurrences: 4

Context: ...d from transformers.models.siglip.modeling_siglip.eager_attention_forward -> Kosmos2 doesn't cast attn weights to fp32 def ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `emb_weights`

Occurrences: 4

Context: ... int, padding_idx: Optional[int] = None):         emb_weights = self.get_embedding(num_embeddings, embedding_di...

[View in documentation](modeling_kosmos2.py_docs.md)

### `embed_dim`

Occurrences: 66

Context: ...nit__()         self.config = config         self.embed_dim = config.hidden_size         self.image_size = co...

[View in documentation](modeling_kosmos2.py_docs.md)

### `embed_positions`

Occurrences: 2

Context: ...m, padding_idx=config.pad_token_id)          self.embed_positions = Kosmos2TextSinusoidalPositionalEmbedding(      ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `embed_scale`

Occurrences: 3

Context: ...  self.layerdrop = config.layerdrop          self.embed_scale = math.sqrt(config.embed_dim) if config.scale_emb...

[View in documentation](modeling_kosmos2.py_docs.md)

### `embed_tokens`

Occurrences: 14

Context: ...) if config.scale_embedding else 1.0         self.embed_tokens = nn.Embedding(config.vocab_size, config.embed_di...

[View in documentation](modeling_kosmos2.py_docs.md)

### `embedding_dim`

Occurrences: 11

Context: ...init__     def __init__(self, num_positions: int, embedding_dim: int, padding_idx: Optional[int] = None):        ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ...y large negative values.                 `(config.encoder_attention_heads,)`.             output_attentions (`bool`, *optio...

[View in documentation](modeling_kosmos2.py_docs.md)

### `encoder_attention_mask`

Occurrences: 14

Context: ...en_states: Optional[torch.Tensor] = None,         encoder_attention_mask: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_kosmos2.py_docs.md)

### `encoder_attn`

Occurrences: 3

Context: ...  if config.add_cross_attention:             self.encoder_attn = KosmosTextAttention(                 config,   ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `encoder_attn_layer_norm`

Occurrences: 2

Context: ...yer_idx=layer_idx,             )             self.encoder_attn_layer_norm = nn.LayerNorm(self.embed_dim, eps=config.layer_n...

[View in documentation](modeling_kosmos2.py_docs.md)

### `encoder_hidden_states`

Occurrences: 21

Context: ...elf,         hidden_states: torch.Tensor,         encoder_hidden_states: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_kosmos2.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ...   hidden_states = inputs_embeds         for idx, encoder_layer in enumerate(self.layers):             if output_...

[View in documentation](modeling_kosmos2.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ...tates = self.pre_layrnorm(hidden_states)          encoder_outputs = self.encoder(             inputs_embeds=hidden_...

[View in documentation](modeling_kosmos2.py_docs.md)

### `encoder_states`

Occurrences: 6

Context: ...ot None else self.config.use_return_dict          encoder_states = () if output_hidden_states else None         al...

[View in documentation](modeling_kosmos2.py_docs.md)

### `expanded_attn_mask`

Occurrences: 3

Context: ...-> [bsz, 1, tgt_seq_len, src_seq_len]             expanded_attn_mask = _expand_mask(attention_mask, inputs_embeds.dtyp...

[View in documentation](modeling_kosmos2.py_docs.md)

### `expanded_mask`

Occurrences: 2

Context: ... tgt_len if tgt_len is not None else src_len      expanded_mask = mask[:, None, None, :].expand(bsz, 1, tgt_len, ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `fairseq`

Occurrences: 1

Context: ...ymbols         are ignored. This is modified from fairseq's `utils.make_positions`.          Args:         ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `fc_std`

Occurrences: 2

Context: ....num_hidden_layers) ** -0.5) * factor             fc_std = (2 * module.config.hidden_size) ** -0.5 * facto...

[View in documentation](modeling_kosmos2.py_docs.md)

### `ffn_dim`

Occurrences: 3

Context: ...    self.fc1 = nn.Linear(config.embed_dim, config.ffn_dim)         self.fc2 = nn.Linear(config.ffn_dim, con...

[View in documentation](modeling_kosmos2.py_docs.md)

### `ffn_layernorm`

Occurrences: 2

Context: ...r(config.ffn_dim, config.embed_dim)          self.ffn_layernorm = nn.LayerNorm(config.ffn_dim, eps=config.layer_n...

[View in documentation](modeling_kosmos2.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...   self.ffn = Kosmos2TextFFN(config)         self.final_layer_norm = nn.LayerNorm(self.embed_dim, eps=config.layer_n...

[View in documentation](modeling_kosmos2.py_docs.md)

### `forward`

Occurrences: 20

Context: ...lass_pos_embed, patch_pos_embed), dim=1)      def forward(self, pixel_values: torch.FloatTensor, interpolat...

[View in documentation](modeling_kosmos2.py_docs.md)

### `forward_embedding`

Occurrences: 2

Context: ...          return combined_attention_mask      def forward_embedding(         self,         input_ids,         inputs_...

[View in documentation](modeling_kosmos2.py_docs.md)

### `from`

Occurrences: 43

Context: ...cense. """PyTorch KOSMOS-2 model."""  import math from collections.abc import Callable from dataclasses ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...r, Kosmos2Model          >>> model = Kosmos2Model.from_pretrained("microsoft/kosmos-2-patch14-224")         >>> pro...

[View in documentation](modeling_kosmos2.py_docs.md)

### `generate`

Occurrences: 4

Context: ...irectly. We cannot infer which are padded so just generate sequential position ids.          Args:          ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ..., images=image, return_tensors="pt")          >>> generated_ids = model.generate(         ...     pixel_values=in...

[View in documentation](modeling_kosmos2.py_docs.md)

### `generated_text`

Occurrences: 3

Context: ...     max_new_tokens=64,         ... )         >>> generated_text = processor.batch_decode(generated_ids, skip_spec...

[View in documentation](modeling_kosmos2.py_docs.md)

### `get_default_dtype`

Occurrences: 1

Context: ...[padding_idx, :] = 0          return emb.to(torch.get_default_dtype())      @torch.no_grad()     def forward(        ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `get_embedding`

Occurrences: 3

Context: ...Optional[int] = None):         emb_weights = self.get_embedding(num_embeddings, embedding_dim, padding_idx)      ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `get_image_features`

Occurrences: 2

Context: ...lf.text_model.model.embed_tokens = value      def get_image_features(         self,         pixel_values: torch.FloatT...

[View in documentation](modeling_kosmos2.py_docs.md)

### `get_input_embeddings`

Occurrences: 6

Context: ...formers.models.clip.modeling_clip.CLIPVisionModel.get_input_embeddings with CLIP_VISION->KOSMOS2_VISION,CLIP->Kosmos2,se...

[View in documentation](modeling_kosmos2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...extConfig, Kosmos2VisionConfig   logger = logging.get_logger(__name__)   def _expand_mask(mask: torch.Tensor, ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `get_output_embeddings`

Occurrences: 3

Context: ...:         return self.model.embed_tokens      def get_output_embeddings(self) -> nn.Module:         return self.lm_head  ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...         past_key_values_length = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `gradient_checkpointing`

Occurrences: 3

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      @can_return_tuple     def forward(  ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `h_dim`

Occurrences: 1

Context: ...res)          # shape = [batch, latent_query_num, h_dim]         latent_query = self.latent_query.unsquee...

[View in documentation](modeling_kosmos2.py_docs.md)

### `half_dim`

Occurrences: 3

Context: ... "Attention Is All You Need".         """         half_dim = embedding_dim // 2         emb = math.log(10000...

[View in documentation](modeling_kosmos2.py_docs.md)

### `head_dim`

Occurrences: 12

Context: ...m_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.num_heads         if sel...

[View in documentation](modeling_kosmos2.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn.Linear(config.hidden_size,...

[View in documentation](modeling_kosmos2.py_docs.md)

### `hidden_size`

Occurrences: 16

Context: ...tTensor` of shape `(batch_size, latent_query_num, hidden_size)`, *optional*):         Sequence of hidden-states...

[View in documentation](modeling_kosmos2.py_docs.md)

### `hidden_states`

Occurrences: 122

Context: ...e     past_key_values: Optional[Cache] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None     at...

[View in documentation](modeling_kosmos2.py_docs.md)

### `image_embeds`

Occurrences: 63

Context: ...      input) to speed up sequential decoding.     image_embeds (`torch.FloatTensor` of shape `(batch_size, laten...

[View in documentation](modeling_kosmos2.py_docs.md)

### `image_embeds_position_mask`

Occurrences: 35

Context: ...ge_embeds: Optional[torch.Tensor] = None,         image_embeds_position_mask: Optional[torch.Tensor] = None,         encoder_h...

[View in documentation](modeling_kosmos2.py_docs.md)

### `image_size`

Occurrences: 9

Context: ... self.embed_dim = config.hidden_size         self.image_size = config.image_size         self.patch_size = con...

[View in documentation](modeling_kosmos2.py_docs.md)

### `image_to_text_projection`

Occurrences: 5

Context: ...os2VisionModel(config.vision_config)         self.image_to_text_projection = Kosmos2ImageToTextProjection(config)          #...

[View in documentation](modeling_kosmos2.py_docs.md)

### `img_input_mask`

Occurrences: 3

Context: ...ge_embeds: Optional[torch.Tensor] = None,         img_input_mask: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_kosmos2.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...    self.patch_embedding = nn.Conv2d(             in_channels=config.num_channels,             out_channels=sel...

[View in documentation](modeling_kosmos2.py_docs.md)

### `in_features`

Occurrences: 1

Context: ...nsformer(config)         self.lm_head = nn.Linear(in_features=config.embed_dim, out_features=config.vocab_size,...

[View in documentation](modeling_kosmos2.py_docs.md)

### `in_proj_std`

Occurrences: 6

Context: ...ance(module, Kosmos2VisionAttention):             in_proj_std = (module.embed_dim**-0.5) * ((2 * module.config....

[View in documentation](modeling_kosmos2.py_docs.md)

### `incremental_indices`

Occurrences: 2

Context: ...   mask = input_ids.ne(padding_idx).int()         incremental_indices = (torch.cumsum(mask, dim=1).type_as(mask) + past...

[View in documentation](modeling_kosmos2.py_docs.md)

### `index_select`

Occurrences: 1

Context: ...m, self.padding_idx)          return self.weights.index_select(0, position_ids.view(-1)).view(bsz, seq_len, self...

[View in documentation](modeling_kosmos2.py_docs.md)

### `init_std`

Occurrences: 2

Context: ...2TextForCausalLM)):             std = self.config.init_std         elif isinstance(self, (Kosmos2Model, Kosm...

[View in documentation](modeling_kosmos2.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_kosmos2.py_docs.md)

### `initializer_factor`

Occurrences: 2

Context: ...os2VisionModel):             factor = self.config.initializer_factor         elif isinstance(self, (Kosmos2Model, Kosm...

[View in documentation](modeling_kosmos2.py_docs.md)

### `initializer_range`

Occurrences: 2

Context: ...(module.patch_embedding.weight, std=module.config.initializer_range * factor)             init.normal_(module.positio...

[View in documentation](modeling_kosmos2.py_docs.md)

### `inner_attn_ln`

Occurrences: 5

Context: ...bart.BartAttention.__init__ except an additional `inner_attn_ln`.     def __init__(         self,         config,...

[View in documentation](modeling_kosmos2.py_docs.md)

### `input_ids`

Occurrences: 49

Context: ...:                 Optionally, instead of passing `input_ids` you can choose to directly pass an embedded repr...

[View in documentation](modeling_kosmos2.py_docs.md)

### `input_ids_shape`

Occurrences: 2

Context: ...ch.finfo(dtype).min)   def _make_causal_mask(     input_ids_shape: torch.Size, dtype: torch.dtype, device: torch.de...

[View in documentation](modeling_kosmos2.py_docs.md)

### `input_modalities`

Occurrences: 3

Context: ...l(PreTrainedModel):     config: Kosmos2Config     input_modalities = ["image", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_kosmos2.py_docs.md)

### `input_shape`

Occurrences: 12

Context: ...        Returns: torch.Tensor         """         input_shape = inputs_embeds.size()[:-1]         sequence_leng...

[View in documentation](modeling_kosmos2.py_docs.md)

### `inputs_embeds`

Occurrences: 57

Context: ...turn_tuple     def forward(         self,         inputs_embeds,         attention_mask: Optional[torch.Tensor] =...

[View in documentation](modeling_kosmos2.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...  self.fc1 = nn.Linear(config.hidden_size, config.intermediate_size)         self.fc2 = nn.Linear(config.intermediate...

[View in documentation](modeling_kosmos2.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 18

Context: ...ions).expand((1, -1)), persistent=False)      def interpolate_pos_encoding(self, embeddings: torch.Tensor, height: int, widt...

[View in documentation](modeling_kosmos2.py_docs.md)

### `inverted_mask`

Occurrences: 3

Context: ...].expand(bsz, 1, tgt_len, src_len).to(dtype)      inverted_mask = 1.0 - expanded_mask      return inverted_mask.m...

[View in documentation](modeling_kosmos2.py_docs.md)

### `is_causal`

Occurrences: 6

Context: ...f.dropout = config.attention_dropout         self.is_causal = False          self.k_proj = nn.Linear(self.emb...

[View in documentation](modeling_kosmos2.py_docs.md)

### `is_cross_attention`

Occurrences: 6

Context: ...attention layer         # for the decoder         is_cross_attention = encoder_hidden_states is not None         batch...

[View in documentation](modeling_kosmos2.py_docs.md)

### `is_decoder`

Occurrences: 6

Context: ...heads: int,         dropout: float = 0.0,         is_decoder: Optional[bool] = False,         add_inner_attn_l...

[View in documentation](modeling_kosmos2.py_docs.md)

### `is_encoder_decoder`

Occurrences: 3

Context: ...ttention blocks and optionally if         `config.is_encoder_decoder=True` in the cross-attention blocks) that can be ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `is_tracing`

Occurrences: 1

Context: ...for dynamic input shapes         if not torch.jit.is_tracing() and num_patches == num_positions and height == ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `is_updated`

Occurrences: 5

Context: ...um_heads, self.head_dim).transpose(1, 2)          is_updated = False         if past_key_values is not None:  ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `k_proj`

Occurrences: 6

Context: ...pout         self.is_causal = False          self.k_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...         out_channels=self.embed_dim,             kernel_size=self.patch_size,             stride=self.patch_si...

[View in documentation](modeling_kosmos2.py_docs.md)

### `key_states`

Occurrences: 7

Context: ...        # reuse k,v, cross_attentions             key_states = curr_past_key_values.layers[self.layer_idx].key...

[View in documentation](modeling_kosmos2.py_docs.md)

### `key_value_states`

Occurrences: 3

Context: ...ut shape: Batch x Time x Channel"""          # if key_value_states are provided this layer is used as a cross-attent...

[View in documentation](modeling_kosmos2.py_docs.md)

### `kv_cache`

Occurrences: 2

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidden-states (k...

[View in documentation](modeling_kosmos2.py_docs.md)

### `last_hidden_state`

Occurrences: 17

Context: ...utput of the [`Kosmos2VisionModel`].     """      last_hidden_state: Optional[torch.FloatTensor] = None     past_key_...

[View in documentation](modeling_kosmos2.py_docs.md)

### `latent_query`

Occurrences: 6

Context: ....weight, std=std)             init.normal_(module.latent_query)         elif isinstance(module, Kosmos2TextTrans...

[View in documentation](modeling_kosmos2.py_docs.md)

### `latent_query_num`

Occurrences: 8

Context: ...mbeds (`torch.FloatTensor` of shape `(batch_size, latent_query_num, hidden_size)`, *optional*):         Sequence of ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `layer_idx`

Occurrences: 14

Context: ...lse,         bias: Optional[bool] = True,         layer_idx: Optional[bool] = None,     ):         super().__...

[View in documentation](modeling_kosmos2.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ...x=i) for i in range(config.layers)])         self.layer_norm = nn.LayerNorm(config.embed_dim, config.layer_nor...

[View in documentation](modeling_kosmos2.py_docs.md)

### `layer_norm_eps`

Occurrences: 10

Context: ...r_norm1 = nn.LayerNorm(self.embed_dim, eps=config.layer_norm_eps)         self.mlp = Kosmos2VisionMLP(config)     ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `layer_outputs`

Occurrences: 7

Context: ...s = encoder_states + (hidden_states,)             layer_outputs = encoder_layer(                 hidden_states,  ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `lm_head`

Occurrences: 6

Context: ...TextForCausalLM):             init.normal_(module.lm_head.weight, std=std)         elif isinstance(module, ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `lm_outputs`

Occurrences: 6

Context: ...f.image_to_text_projection(image_embeds)          lm_outputs: CausalLMOutputWithCrossAttentions = self.text_mo...

[View in documentation](modeling_kosmos2.py_docs.md)

### `logits_to_keep`

Occurrences: 7

Context: ..._position: Optional[torch.Tensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modeling_kosmos2.py_docs.md)

### `main_input_name`

Occurrences: 3

Context: ...rainedModel):     config: Kosmos2VisionConfig     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `make_positions`

Occurrences: 1

Context: ...e ignored. This is modified from fairseq's `utils.make_positions`.          Args:             x: torch.Tensor x:  ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `make_weights`

Occurrences: 4

Context: ...      self.padding_idx = padding_idx         self.make_weights(num_positions + self.offset, embedding_dim, paddi...

[View in documentation](modeling_kosmos2.py_docs.md)

### `mask_cond`

Occurrences: 3

Context: ..._len), torch.finfo(dtype).min, device=device)     mask_cond = torch.arange(mask.size(-1), device=device)     ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `mask_len`

Occurrences: 2

Context: ...eds is not None else input_ids.size()             mask_len = image_embeds_position_mask.size()[-1]          ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...k = 1.0 - expanded_mask      return inverted_mask.masked_fill(inverted_mask.to(torch.bool), torch.finfo(dtype)....

[View in documentation](modeling_kosmos2.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...rch.arange(mask.size(-1), device=device)     mask.masked_fill_(mask_cond < (mask_cond + 1).view(mask.size(-1), 1...

[View in documentation](modeling_kosmos2.py_docs.md)

### `math`

Occurrences: 3

Context: ...he License. """PyTorch KOSMOS-2 model."""  import math from collections.abc import Callable from datacla...

[View in documentation](modeling_kosmos2.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...,         ...     use_cache=True,         ...     max_new_tokens=64,         ... )         >>> generated_text = pr...

[View in documentation](modeling_kosmos2.py_docs.md)

### `max_pos`

Occurrences: 3

Context: ... )          # expand embeddings if needed         max_pos = self.padding_idx + 1 + seq_len + past_key_value...

[View in documentation](modeling_kosmos2.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...tionalEmbedding(             num_positions=config.max_position_embeddings,             embedding_dim=config.embed_dim,     ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `model_inputs`

Occurrences: 3

Context: ... ),                 dim=1,             )          model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `model_kwargs`

Occurrences: 2

Context: ...ache=None,         cache_position=None,         **model_kwargs,     ):         # Overwritten -- in specific circ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `modeling_altclip`

Occurrences: 3

Context: ...tates   # Copied from transformers.models.altclip.modeling_altclip.AltCLIPEncoderLayer with AltCLIP->Kosmos2Vision c...

[View in documentation](modeling_kosmos2.py_docs.md)

### `modeling_bart`

Occurrences: 1

Context: ...per"""      # Similar to transformers.models.bart.modeling_bart.BartAttention.__init__ except an additional `inne...

[View in documentation](modeling_kosmos2.py_docs.md)

### `modeling_clip`

Occurrences: 5

Context: ...       )   # Copied from transformers.models.clip.modeling_clip.CLIPVisionEmbeddings with CLIP->Kosmos2 class Kos...

[View in documentation](modeling_kosmos2.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modeling_kosmos2.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_kosmos2.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modeling_kosmos2.py_docs.md)

### `modeling_roberta`

Occurrences: 1

Context: ...hod     # Copied from transformers.models.roberta.modeling_roberta.RobertaEmbeddings.create_position_ids_from_input_...

[View in documentation](modeling_kosmos2.py_docs.md)

### `modeling_siglip`

Occurrences: 1

Context: ...dings   # Adapted from transformers.models.siglip.modeling_siglip.eager_attention_forward -> Kosmos2 doesn't cast a...

[View in documentation](modeling_kosmos2.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...     CausalLMOutputWithCrossAttentions, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_kosmos2.py_docs.md)

### `new_embeddings`

Occurrences: 2

Context: ...embeddings()      def set_output_embeddings(self, new_embeddings):         self.text_model.set_output_embeddings(n...

[View in documentation](modeling_kosmos2.py_docs.md)

### `new_height`

Occurrences: 2

Context: ... 1:]          dim = embeddings.shape[-1]          new_height = height // self.patch_size         new_width = w...

[View in documentation](modeling_kosmos2.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...   new_height = height // self.patch_size         new_width = width // self.patch_size          sqrt_num_posi...

[View in documentation](modeling_kosmos2.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...urn emb.to(torch.get_default_dtype())      @torch.no_grad()     def forward(         self,         input_id...

[View in documentation](modeling_kosmos2.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...onfig.hidden_size         self.num_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.nu...

[View in documentation](modeling_kosmos2.py_docs.md)

### `num_channels`

Occurrences: 2

Context: ...dding = nn.Conv2d(             in_channels=config.num_channels,             out_channels=self.embed_dim,        ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `num_embeddings`

Occurrences: 6

Context: ...Embedding.make_weights     def make_weights(self, num_embeddings: int, embedding_dim: int, padding_idx: Optional[i...

[View in documentation](modeling_kosmos2.py_docs.md)

### `num_heads`

Occurrences: 24

Context: ...nsor` (one for each layer) of shape `(batch_size, num_heads, sequence_length,         sequence_length)`.     ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ..."""     Transformer encoder consisting of `config.num_hidden_layers` self attention layers. Each layer is a     [`Kos...

[View in documentation](modeling_kosmos2.py_docs.md)

### `num_patches`

Occurrences: 4

Context: ...,             bias=False,         )          self.num_patches = (self.image_size // self.patch_size) ** 2      ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `num_positions`

Occurrences: 9

Context: ....image_size // self.patch_size) ** 2         self.num_positions = self.num_patches + 1         self.position_embe...

[View in documentation](modeling_kosmos2.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...     in_channels=config.num_channels,             out_channels=self.embed_dim,             kernel_size=self.patc...

[View in documentation](modeling_kosmos2.py_docs.md)

### `out_features`

Occurrences: 1

Context: ...lm_head = nn.Linear(in_features=config.embed_dim, out_features=config.vocab_size, bias=False)          # Initial...

[View in documentation](modeling_kosmos2.py_docs.md)

### `out_proj`

Occurrences: 6

Context: ...near(self.embed_dim, self.embed_dim)         self.out_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `out_proj_std`

Occurrences: 2

Context: ....num_hidden_layers) ** -0.5) * factor             out_proj_std = (module.embed_dim**-0.5) * factor             i...

[View in documentation](modeling_kosmos2.py_docs.md)

### `output_attentions`

Occurrences: 67

Context: ...tion_mask: Optional[torch.Tensor] = None,         output_attentions: Optional[bool] = False,     ) -> tuple[torch.Ten...

[View in documentation](modeling_kosmos2.py_docs.md)

### `output_hidden_states`

Occurrences: 49

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_kosmos2.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ....vocab_size, config.embed_dim, padding_idx=config.pad_token_id)          self.embed_positions = Kosmos2TextSinus...

[View in documentation](modeling_kosmos2.py_docs.md)

### `padding_idx`

Occurrences: 24

Context: ...t__(self, num_positions: int, embedding_dim: int, padding_idx: Optional[int] = None):         super().__init__(...

[View in documentation](modeling_kosmos2.py_docs.md)

### `past_key_values`

Occurrences: 53

Context: ...ass Kosmos2ModelOutput(ModelOutput):     r"""     past_key_values (`Cache`, *optional*, returned when `use_cache=Tr...

[View in documentation](modeling_kosmos2.py_docs.md)

### `past_key_values_length`

Occurrences: 24

Context: ...h.Size, dtype: torch.dtype, device: torch.device, past_key_values_length: int = 0 ):     """     Make causal mask used for...

[View in documentation](modeling_kosmos2.py_docs.md)

### `patch_embedding`

Occurrences: 5

Context: ...ameter(torch.randn(self.embed_dim))          self.patch_embedding = nn.Conv2d(             in_channels=config.num_c...

[View in documentation](modeling_kosmos2.py_docs.md)

### `patch_embeds`

Occurrences: 4

Context: ...dtype = self.patch_embedding.weight.dtype         patch_embeds = self.patch_embedding(pixel_values.to(dtype=targ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `patch_pos_embed`

Occurrences: 10

Context: ...ass_pos_embed = position_embedding[:, :1]         patch_pos_embed = position_embedding[:, 1:]          dim = embedd...

[View in documentation](modeling_kosmos2.py_docs.md)

### `patch_size`

Occurrences: 7

Context: ... self.image_size = config.image_size         self.patch_size = config.patch_size          self.class_embedding...

[View in documentation](modeling_kosmos2.py_docs.md)

### `pixel_values`

Occurrences: 37

Context: ..., patch_pos_embed), dim=1)      def forward(self, pixel_values: torch.FloatTensor, interpolate_pos_encoding=Fals...

[View in documentation](modeling_kosmos2.py_docs.md)

### `pooled_output`

Occurrences: 8

Context: ...   last_hidden_state = encoder_outputs[0]         pooled_output = last_hidden_state[:, 0, :]         pooled_outpu...

[View in documentation](modeling_kosmos2.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ... last_hidden_state=last_hidden_state,             pooler_output=pooled_output,             hidden_states=encoder_...

[View in documentation](modeling_kosmos2.py_docs.md)

### `position_embedding`

Occurrences: 9

Context: ...num_positions = self.num_patches + 1         self.position_embedding = nn.Embedding(self.num_positions, self.embed_dim...

[View in documentation](modeling_kosmos2.py_docs.md)

### `position_ids`

Occurrences: 31

Context: ...ns, self.embed_dim)         self.register_buffer("position_ids", torch.arange(self.num_positions).expand((1, -1)...

[View in documentation](modeling_kosmos2.py_docs.md)

### `post_init`

Occurrences: 5

Context: ...e weights and apply final processing         self.post_init()      # Copied from transformers.models.clip.mod...

[View in documentation](modeling_kosmos2.py_docs.md)

### `post_layernorm`

Occurrences: 8

Context: ...coder = Kosmos2VisionEncoder(config)         self.post_layernorm = nn.LayerNorm(embed_dim, eps=config.layer_norm_e...

[View in documentation](modeling_kosmos2.py_docs.md)

### `post_process_generation`

Occurrences: 2

Context: ...s=True)[0]         >>> processed_text = processor.post_process_generation(generated_text, cleanup_and_extract=False)       ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `pre_layrnorm`

Occurrences: 2

Context: ...gs = Kosmos2VisionEmbeddings(config)         self.pre_layrnorm = nn.LayerNorm(embed_dim, eps=config.layer_norm_e...

[View in documentation](modeling_kosmos2.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...ions=outputs.cross_attentions,         )      def prepare_inputs_for_generation(         self,         input_ids,         image_e...

[View in documentation](modeling_kosmos2.py_docs.md)

### `processed_text`

Occurrences: 2

Context: ...ted_ids, skip_special_tokens=True)[0]         >>> processed_text = processor.post_process_generation(generated_tex...

[View in documentation](modeling_kosmos2.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import ModelOutput, T...

[View in documentation](modeling_kosmos2.py_docs.md)

### `projection_attentions`

Occurrences: 16

Context: ...the output of `Kosmos2ImageToTextProjection`.     projection_attentions (`tuple(torch.FloatTensor)`, *optional*):        ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `q_proj`

Occurrences: 6

Context: ...near(self.embed_dim, self.embed_dim)         self.q_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...ze, seq_length = hidden_states.shape[:2]          query_states = self.q_proj(hidden_states)         query_states...

[View in documentation](modeling_kosmos2.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...(self.num_positions, self.embed_dim)         self.register_buffer("position_ids", torch.arange(self.num_positions)....

[View in documentation](modeling_kosmos2.py_docs.md)

### `requests`

Occurrences: 4

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import AutoProcesso...

[View in documentation](modeling_kosmos2.py_docs.md)

### `return_attentions`

Occurrences: 4

Context: ...         pixel_values: torch.FloatTensor,         return_attentions: Optional[bool] = False,         interpolate_pos_...

[View in documentation](modeling_kosmos2.py_docs.md)

### `return_dict`

Occurrences: 24

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,     ) -> Union[tuple, Bas...

[View in documentation](modeling_kosmos2.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...  >>> inputs = processor(text=text, images=image, return_tensors="pt", add_eos_token=True)          >>> last_hidde...

[View in documentation](modeling_kosmos2.py_docs.md)

### `scale_embedding`

Occurrences: 1

Context: ...bed_scale = math.sqrt(config.embed_dim) if config.scale_embedding else 1.0         self.embed_tokens = nn.Embedding...

[View in documentation](modeling_kosmos2.py_docs.md)

### `self_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.self_attention_cache             else:                 curr_past_key_v...

[View in documentation](modeling_kosmos2.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ... self.embed_dim = config.hidden_size         self.self_attn = Kosmos2VisionAttention(config)         self.lay...

[View in documentation](modeling_kosmos2.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 2

Context: ...       self.dropout = config.dropout         self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim, eps=config.layer_n...

[View in documentation](modeling_kosmos2.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...layer_norm(hidden_states)          hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_kosmos2.py_docs.md)

### `seq_len`

Occurrences: 11

Context: ...):     """     Expands attention_mask from `[bsz, seq_len]` to `[bsz, 1, tgt_seq_len, src_seq_len]`.     ""...

[View in documentation](modeling_kosmos2.py_docs.md)

### `seq_length`

Occurrences: 8

Context: ...e: Batch x Time x Channel"""          batch_size, seq_length, embed_dim = hidden_states.shape          queries...

[View in documentation](modeling_kosmos2.py_docs.md)

### `sequence_length`

Occurrences: 16

Context: ...for each layer) of shape `(batch_size, num_heads, sequence_length,         sequence_length)`.          Attentions w...

[View in documentation](modeling_kosmos2.py_docs.md)

### `set_input_embeddings`

Occurrences: 2

Context: ...eturn self.text_model.model.embed_tokens      def set_input_embeddings(self, value):         self.text_model.model.embed...

[View in documentation](modeling_kosmos2.py_docs.md)

### `set_output_embeddings`

Occurrences: 2

Context: ... self.text_model.get_output_embeddings()      def set_output_embeddings(self, new_embeddings):         self.text_model.se...

[View in documentation](modeling_kosmos2.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...ated_text = processor.batch_decode(generated_ids, skip_special_tokens=True)[0]         >>> processed_text = processor.p...

[View in documentation](modeling_kosmos2.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_kosmos2.py_docs.md)

### `sqrt_num_positions`

Occurrences: 3

Context: ...    new_width = width // self.patch_size          sqrt_num_positions = torch_int(num_positions**0.5)         patch_pos...

[View in documentation](modeling_kosmos2.py_docs.md)

### `src_len`

Occurrences: 4

Context: ..., 1, tgt_seq_len, src_seq_len]`.     """     bsz, src_len = mask.size()     tgt_len = tgt_len if tgt_len is...

[View in documentation](modeling_kosmos2.py_docs.md)

### `src_seq_len`

Occurrences: 4

Context: ...k from `[bsz, seq_len]` to `[bsz, 1, tgt_seq_len, src_seq_len]`.     """     bsz, src_len = mask.size()     tgt...

[View in documentation](modeling_kosmos2.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...nfig     input_modalities = ["image", "text"]     supports_gradient_checkpointing = True     _no_split_modules = ["Kosmos2VisionEnc...

[View in documentation](modeling_kosmos2.py_docs.md)

### `target_dtype`

Occurrences: 2

Context: ..._size}*{self.image_size})."             )         target_dtype = self.patch_embedding.weight.dtype         patch...

[View in documentation](modeling_kosmos2.py_docs.md)

### `text_config`

Occurrences: 9

Context: ...tionalGeneration)):             std = self.config.text_config.init_std          if isinstance(module, Kosmos2Vi...

[View in documentation](modeling_kosmos2.py_docs.md)

### `text_model`

Occurrences: 13

Context: ...):         super().__init__(config)          self.text_model = Kosmos2TextModel(config.text_config)         se...

[View in documentation](modeling_kosmos2.py_docs.md)

### `text_model_output`

Occurrences: 2

Context: ...  return tuple(             self[k] if k not in ["text_model_output", "vision_model_output"] else getattr(self, k).to...

[View in documentation](modeling_kosmos2.py_docs.md)

### `tgt_len`

Occurrences: 14

Context: ...pand_mask(mask: torch.Tensor, dtype: torch.dtype, tgt_len: Optional[int] = None):     """     Expands atten...

[View in documentation](modeling_kosmos2.py_docs.md)

### `tgt_seq_len`

Occurrences: 4

Context: ...attention_mask from `[bsz, seq_len]` to `[bsz, 1, tgt_seq_len, src_seq_len]`.     """     bsz, src_len = mask.s...

[View in documentation](modeling_kosmos2.py_docs.md)

### `to_tuple`

Occurrences: 4

Context: ...utput: BaseModelOutputWithPooling = None      def to_tuple(self) -> tuple[Any]:         return tuple(       ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `torch`

Occurrences: 181

Context: ...s from typing import Any, Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_kosmos2.py_docs.md)

### `torch_int`

Occurrences: 2

Context: ...wargs, auto_docstring, can_return_tuple, logging, torch_int from .configuration_kosmos2 import Kosmos2Config,...

[View in documentation](modeling_kosmos2.py_docs.md)

### `transformers`

Occurrences: 20

Context: ... our [kv cache guide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidd...

[View in documentation](modeling_kosmos2.py_docs.md)

### `transformers.models.altclip.modeling_altclip.AltCLIPEncoder`

Occurrences: 1

Context: ...weights,)          return outputs   # Copied from transformers.models.altclip.modeling_altclip.AltCLIPEncoder with AltCLIP->Kosmos2Vision class Kosmos2VisionEn...

[View in documentation](modeling_kosmos2.py_docs.md)

### `transformers.models.altclip.modeling_altclip.AltCLIPEncoderLayer`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.altclip.modeling_altclip.AltCLIPEncoderLayer with AltCLIP->Kosmos2Vision class Kosmos2VisionEn...

[View in documentation](modeling_kosmos2.py_docs.md)

### `transformers.models.altclip.modeling_altclip.AltCLIPVisionTransformer.__init__`

Occurrences: 1

Context: ...s2VisionTransformer(nn.Module):     # Copied from transformers.models.altclip.modeling_altclip.AltCLIPVisionTransformer.__init__ with AltCLIPVision->Kosmos2Vision,ALTCLIP_VISION-...

[View in documentation](modeling_kosmos2.py_docs.md)

### `transformers.models.clip.modeling_clip.CLIPMLP`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.clip.modeling_clip.CLIPMLP with CLIP->Kosmos2Vision class Kosmos2VisionMLP(n...

[View in documentation](modeling_kosmos2.py_docs.md)

### `transformers.models.clip.modeling_clip.CLIPVisionEmbeddings`

Occurrences: 1

Context: ...   for k in self.keys()         )   # Copied from transformers.models.clip.modeling_clip.CLIPVisionEmbeddings with CLIP->Kosmos2 class Kosmos2VisionEmbeddings(...

[View in documentation](modeling_kosmos2.py_docs.md)

### `transformers.models.clip.modeling_clip.CLIPVisionModel.__init__`

Occurrences: 1

Context: ...    input_modalities = "image"      # Copied from transformers.models.clip.modeling_clip.CLIPVisionModel.__init__ with CLIP_VISION->KOSMOS2_VISION,CLIP->Kosmos2,se...

[View in documentation](modeling_kosmos2.py_docs.md)

### `transformers.models.clip.modeling_clip.CLIPVisionModel.get_input_embeddings`

Occurrences: 1

Context: ...ssing         self.post_init()      # Copied from transformers.models.clip.modeling_clip.CLIPVisionModel.get_input_embeddings with CLIP_VISION->KOSMOS2_VISION,CLIP->Kosmos2,se...

[View in documentation](modeling_kosmos2.py_docs.md)

### `transformers.models.m2m_100.modeling_m2m_100.M2M100SinusoidalPositionalEmbedding.__init__`

Occurrences: 1

Context: ...l embeddings of any length."""      # Copied from transformers.models.m2m_100.modeling_m2m_100.M2M100SinusoidalPositionalEmbedding.__init__     def __init__(self, num_positions: int, embedd...

[View in documentation](modeling_kosmos2.py_docs.md)

### `transformers.models.m2m_100.modeling_m2m_100.M2M100SinusoidalPositionalEmbedding.create_position_ids_from_inputs_embeds`

Occurrences: 1

Context: ...1]).detach()      @staticmethod     # Copied from transformers.models.m2m_100.modeling_m2m_100.M2M100SinusoidalPositionalEmbedding.create_position_ids_from_inputs_embeds     def create_position_ids_from_inputs_embeds(in...

[View in documentation](modeling_kosmos2.py_docs.md)

### `transformers.models.m2m_100.modeling_m2m_100.M2M100SinusoidalPositionalEmbedding.get_embedding`

Occurrences: 1

Context: ...stent=False)      @staticmethod     # Copied from transformers.models.m2m_100.modeling_m2m_100.M2M100SinusoidalPositionalEmbedding.get_embedding     def get_embedding(num_embeddings: int, embedd...

[View in documentation](modeling_kosmos2.py_docs.md)

### `transformers.models.m2m_100.modeling_m2m_100.M2M100SinusoidalPositionalEmbedding.make_weights`

Occurrences: 1

Context: ...t, embedding_dim, padding_idx)      # Copied from transformers.models.m2m_100.modeling_m2m_100.M2M100SinusoidalPositionalEmbedding.make_weights     def make_weights(self, num_embeddings: int, e...

[View in documentation](modeling_kosmos2.py_docs.md)

### `transformers.models.roberta.modeling_roberta.RobertaEmbeddings.create_position_ids_from_input_ids`

Occurrences: 1

Context: ...alues_length      @staticmethod     # Copied from transformers.models.roberta.modeling_roberta.RobertaEmbeddings.create_position_ids_from_input_ids     def create_position_ids_from_input_ids(input_...

[View in documentation](modeling_kosmos2.py_docs.md)

### `transformers.models.siglip.modeling_siglip.eager_attention_forward`

Occurrences: 1

Context: ...n_ids)         return embeddings   # Adapted from transformers.models.siglip.modeling_siglip.eager_attention_forward -> Kosmos2 doesn't cast attn weights to fp32 def ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `type_as`

Occurrences: 1

Context: ... incremental_indices = (torch.cumsum(mask, dim=1).type_as(mask) + past_key_values_length) * mask         re...

[View in documentation](modeling_kosmos2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Any, Optional, Union  import torch from to...

[View in documentation](modeling_kosmos2.py_docs.md)

### `use_cache`

Occurrences: 36

Context: ...t_key_values (`Cache`, *optional*, returned when `use_cache=True` is passed or when `config.use_cache=True`):...

[View in documentation](modeling_kosmos2.py_docs.md)

### `use_return_dict`

Occurrences: 3

Context: ..._dict if return_dict is not None else self.config.use_return_dict          encoder_states = () if output_hidden_sta...

[View in documentation](modeling_kosmos2.py_docs.md)

### `v_proj`

Occurrences: 6

Context: ...near(self.embed_dim, self.embed_dim)         self.v_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `value_states`

Occurrences: 9

Context: ... generated id, we can subsequently re-use all key/value_states from cache                     curr_past_key_valu...

[View in documentation](modeling_kosmos2.py_docs.md)

### `vision_config`

Occurrences: 4

Context: ...nalGeneration)):             factor = self.config.vision_config.initializer_factor          if isinstance(self, (...

[View in documentation](modeling_kosmos2.py_docs.md)

### `vision_model`

Occurrences: 10

Context: ...th CLIP_VISION->KOSMOS2_VISION,CLIP->Kosmos2,self.vision_model->self.model     def __init__(self, config: Kosmos...

[View in documentation](modeling_kosmos2.py_docs.md)

### `vision_model_output`

Occurrences: 18

Context: ...weighted average in the self-attention heads.     vision_model_output (`BaseModelOutputWithPooling`, *optional*):      ...

[View in documentation](modeling_kosmos2.py_docs.md)

### `vision_transformer`

Occurrences: 2

Context: ...ino/blob/de9ee3df6cf39fac952ab558447af1fa1365362a/vision_transformer.py#L174-L194, and         - https://github.com/fa...

[View in documentation](modeling_kosmos2.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...r` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores of the language mod...

[View in documentation](modeling_kosmos2.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...             if use_cache:                 logger.warning_once(                     "`use_cache=True` is incompa...

[View in documentation](modeling_kosmos2.py_docs.md)

### `x_attn`

Occurrences: 2

Context: ...num, config.text_config.embed_dim))          self.x_attn = KosmosTextAttention(             config.text_co...

[View in documentation](modeling_kosmos2.py_docs.md)

