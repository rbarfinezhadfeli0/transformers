# Keywords: modeling_kosmos2_5.py

**File**: `src/transformers/models/kosmos2_5/modeling_kosmos2_5.py`
**Keywords extracted**: 318

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 3

Context: ...hCrossAttentions, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `AttentionMaskConverter`

Occurrences: 3

Context: ...tionMixin from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `AutoImageProcessor`

Occurrences: 4

Context: ...ages. `flattened_patches` can be obtained using [`AutoImageProcessor`]. See             [`Kosmos2_5ImageProcessor.__ca...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `AutoProcessor`

Occurrences: 4

Context: ...ort requests         >>> from transformers import AutoProcessor, Kosmos2_5Model          >>> model = Kosmos2_5Mod...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ... it.              Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `BaseModelOutput`

Occurrences: 4

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPast,     BaseModelOutput...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 2

Context: ...odeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPast,     BaseModelOutputWithPastAndCrossAttentions,  ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 5

Context: ...BaseModelOutput,     BaseModelOutputWithPast,     BaseModelOutputWithPastAndCrossAttentions,     BaseModelOutputWithPooling,     CausalLMOutp...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 6

Context: ...   BaseModelOutputWithPastAndCrossAttentions,     BaseModelOutputWithPooling,     CausalLMOutputWithCrossAttentions, ) from .....

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `BlockMask`

Occurrences: 2

Context: ...    from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_attention import m...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `Cache`

Occurrences: 17

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...odel."""  import math from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `FloatTensor`

Occurrences: 47

Context: ... r"""     Args:         flattened_patches (`torch.FloatTensor` of shape `(batch_size, max_patches, 2 + patch_he...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...modeling_attn_mask_utils import Attention...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 3

Context: ...ntionMaskConverter from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...utf-8 # Copyright 2024 Microsoft Research and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `Image`

Occurrences: 4

Context: ...s:          ```python         >>> from PIL import Image         >>> import requests         >>> from tran...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `KOSMOS`

Occurrences: 4

Context: ...s and # limitations under the License. """PyTorch KOSMOS-2.5 model."""  import math from collections.abc i...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `Kosmos2_5ForConditionalGeneration`

Occurrences: 6

Context: ...ModelOutput):     """     Model output class for `Kosmos2_5ForConditionalGeneration`.      Args:         loss (`torch.FloatTensor` of...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `Kosmos2_5ImageToTextProjection`

Occurrences: 4

Context: ...lf_attns,         )         return output   class Kosmos2_5ImageToTextProjection(nn.Module):     """The layer that transforms the ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `Kosmos2_5LayerNorm`

Occurrences: 5

Context: ...2StructLayerNorm with Pix2Struct->Kosmos2_5 class Kosmos2_5LayerNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `Kosmos2_5Model`

Occurrences: 5

Context: ...lf.config.init_std         elif isinstance(self, (Kosmos2_5Model, Kosmos2_5ForConditionalGeneration)):            ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `Kosmos2_5PreTrainedModel`

Occurrences: 7

Context: ...       return hidden_states, attn_weights   class Kosmos2_5PreTrainedModel(PreTrainedModel):     """     An abstract class t...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `Kosmos2_5TextAttention`

Occurrences: 3

Context: ...f.training)          return hidden_states   class Kosmos2_5TextAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `Kosmos2_5TextBlock`

Occurrences: 4

Context: ...         return attn_output, attn_weights   class Kosmos2_5TextBlock(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `Kosmos2_5TextFFN`

Occurrences: 2

Context: ...mos2.Kosmos2TextFFN with Kosmos2->Kosmos2_5 class Kosmos2_5TextFFN(nn.Module):     def __init__(self, config: Kosmos...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `Kosmos2_5TextForCausalLM`

Occurrences: 3

Context: ...       elif isinstance(self, (Kosmos2_5TextModel, Kosmos2_5TextForCausalLM)):             std = self.config.init_std        ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `Kosmos2_5TextModel`

Occurrences: 3

Context: ...ange * init_factor         elif isinstance(self, (Kosmos2_5TextModel, Kosmos2_5TextForCausalLM)):             std = se...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `Kosmos2_5TextSinusoidalPositionalEmbedding`

Occurrences: 3

Context: ...PositionalEmbedding with Kosmos2->Kosmos2_5 class Kosmos2_5TextSinusoidalPositionalEmbedding(nn.Module):     """This module produces sinusoida...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `Kosmos2_5TextTransformer`

Occurrences: 3

Context: ...mos2TextTransformer with Kosmos2->Kosmos2_5 class Kosmos2_5TextTransformer(nn.Module):     """     Transformer decoder consi...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `Kosmos2_5VisionAttention`

Occurrences: 2

Context: ...s()      return attn_output, attn_weights   class Kosmos2_5VisionAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `Kosmos2_5VisionEmbeddings`

Occurrences: 2

Context: ...ith `inplace=False` # TODO: check with krip class Kosmos2_5VisionEmbeddings(nn.Module):     def __init__(self, config: Kosmos...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `Kosmos2_5VisionEncoder`

Occurrences: 2

Context: ...uctVisionEncoder with Pix2Struct->Kosmos2_5 class Kosmos2_5VisionEncoder(nn.Module):     def __init__(self, config: Kosmos...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `Kosmos2_5VisionLayer`

Occurrences: 3

Context: ...         return attn_output, attn_weights   class Kosmos2_5VisionLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `Kosmos2_5VisionMlp`

Occurrences: 2

Context: ...nfig.hidden_size,dropout_rate->dropout_rate class Kosmos2_5VisionMlp(nn.Module):     def __init__(self, config: Kosmos...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `Kosmos2_5VisionModel`

Occurrences: 4

Context: ...ialize the weights"""         if isinstance(self, Kosmos2_5VisionModel):             init_factor = self.config.initializ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `LayerNorm`

Occurrences: 5

Context: ...onfig.embed_dim)          self.ffn_layernorm = nn.LayerNorm(config.ffn_dim, eps=config.layer_norm_eps)      d...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `LongTensor`

Occurrences: 13

Context: ...STRING = r"""     Args:         input_ids (`torch.LongTensor` of shape `(batch_size, sequence_length)`):      ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `ModelOutput`

Occurrences: 3

Context: ...ng_utils import Unpack from ...utils import (     ModelOutput,     TransformersKwargs,     add_start_docstrings...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...     self.config = config         self.layer = nn.ModuleList([Kosmos2_5VisionLayer(config) for _ in range(conf...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `PreTrainedModel`

Occurrences: 4

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 4

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `PyTorch`

Occurrences: 4

Context: ...rmissions and # limitations under the License. """PyTorch KOSMOS-2.5 model."""  import math from collection...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `RobertaEmbeddings`

Occurrences: 1

Context: ...from transformers.models.roberta.modeling_roberta.RobertaEmbeddings.create_position_ids_from_input_ids     def create...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...ing head (scores for each vocabulary token before SoftMax).         hidden_states (`tuple(torch.FloatTensor...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `TransformersKwargs`

Occurrences: 12

Context: ...npack from ...utils import (     ModelOutput,     TransformersKwargs,     add_start_docstrings,     add_start_docstrin...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `Unpack`

Occurrences: 12

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import (     ModelOutput,     Trans...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...* num_heads) != self.embed_dim:             raise ValueError(                 f"embed_dim must be divisible by...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `__init__`

Occurrences: 36

Context: ...s2_5 class Kosmos2_5LayerNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         """        ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `_expand_mask`

Occurrences: 3

Context: ...from transformers.models.kosmos2.modeling_kosmos2._expand_mask def _expand_mask(mask: torch.Tensor, dtype: torch...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...tion_backend = True      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `_prepare_4d_causal_attention_mask_with_cache_position`

Occurrences: 2

Context: ...causal mask here (4D).         causal_mask = self._prepare_4d_causal_attention_mask_with_cache_position(             attention_mask,             sequence...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `_prepare_attention_mask`

Occurrences: 2

Context: ...     self.gradient_checkpointing = False      def _prepare_attention_mask(self, attention_mask, input_shape, inputs_embeds)...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `_update_causal_mask`

Occurrences: 2

Context: ...ieh): Remove this (to match Llama's code)     def _update_causal_mask(         self,         attention_mask: Union[torc...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `activation_dropout`

Occurrences: 3

Context: ...= ACT2FN[config.activation_function]         self.activation_dropout = config.activation_dropout          self.fc1 = n...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...       self.dropout = config.dropout         self.activation_fn = ACT2FN[config.activation_function]         self...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `activation_function`

Occurrences: 1

Context: ...ropout         self.activation_fn = ACT2FN[config.activation_function]         self.activation_dropout = config.activat...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `add_eos_token`

Occurrences: 1

Context: ...sor(text=text, images=image, return_tensors="pt", add_eos_token=True)          >>> last_hidden_state = model(    ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `add_start_docstrings`

Occurrences: 4

Context: ...rt (     ModelOutput,     TransformersKwargs,     add_start_docstrings,     add_start_docstrings_to_model_forward,     c...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `add_start_docstrings_to_model_forward`

Occurrences: 5

Context: ...TransformersKwargs,     add_start_docstrings,     add_start_docstrings_to_model_forward,     can_return_tuple,     is_torch_flex_attn_ava...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `all_hidden_states`

Occurrences: 10

Context: ...formersKwargs],     ) -> BaseModelOutput:         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `all_self_attentions`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          atte...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `all_self_attns`

Occurrences: 3

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None          for ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...num_attention_heads         self.dropout = config.attention_dropout         self.inner_dim = self.n_heads * self.head...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `attention_heads`

Occurrences: 2

Context: ..._dim=self.embed_dim,             num_heads=config.attention_heads,             dropout=config.attention_dropout,   ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `attention_interface`

Occurrences: 6

Context: ...ates).view(hidden_shape).transpose(1, 2)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `attention_mask`

Occurrences: 80

Context: ...t_len: Optional[int] = None):     """     Expands attention_mask from `[bsz, seq_len]` to `[bsz, 1, tgt_seq_len, s...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `attention_output`

Occurrences: 2

Context: ....pre_attention_layer_norm(hidden_states)          attention_output, self_attn_weights = self.attention(             ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `attn_implementation`

Occurrences: 2

Context: .... This warning can be removed using the argument `attn_implementation="eager"` when loading the model.'                ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `attn_mask`

Occurrences: 1

Context: ... rely on its `is_causal` argument instead of its `attn_mask` argument, in         # order to dispatch on Flas...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `attn_output`

Occurrences: 16

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `attn_weights`

Occurrences: 15

Context: ...):     # this weight maybe overflow with fp16     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...kens=1024)         >>> generated_text = processor.batch_decode(generated_ids, skip_special_tokens=True)[0]      ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `batch_size`

Occurrences: 49

Context: ...flattened_patches (`torch.FloatTensor` of shape `(batch_size, max_patches, 2 + patch_height * patch_width * im...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"cache_position": cache_position}             ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `cache_position`

Occurrences: 34

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `cache_utils`

Occurrences: 3

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ...s,     add_start_docstrings_to_model_forward,     can_return_tuple,     is_torch_flex_attn_available,     logging,  ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `causal_mask`

Occurrences: 23

Context: ...aling      if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key.shape[-2]]       ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `class`

Occurrences: 24

Context: ...config ([`Kosmos2_5Config`]): Model configuration class with all the parameters of the model.            ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `col_embeddings`

Occurrences: 2

Context: ...bedder(row_indices).to(embeddings.device)         col_embeddings = self.column_embedder(col_indices).to(embeddings...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `col_indices`

Occurrences: 2

Context: ...dices = flattened_patches[:, :, 0].long()         col_indices = flattened_patches[:, :, 1].long()          flat...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ..."""PyTorch KOSMOS-2.5 model."""  import math from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `column_embedder`

Occurrences: 2

Context: ...max_num_patches, config.hidden_size)         self.column_embedder = nn.Embedding(config.max_num_patches, config.hid...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `config_class`

Occurrences: 10

Context: ...g and loading pretrained     models.     """      config_class = Kosmos2_5Config     input_modalities = ["image"...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `create_position_ids_from_input_ids`

Occurrences: 4

Context: ...emain padded.                 position_ids = self.create_position_ids_from_input_ids(                     input_ids, self.padding_idx,...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `create_position_ids_from_inputs_embeds`

Occurrences: 3

Context: ..._ids is None:                 position_ids = self.create_position_ids_from_inputs_embeds(                     inputs_embeds, past_key_valu...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `current_hidden_shape`

Occurrences: 3

Context: ...t_input_shape = current_states.shape[:-1]         current_hidden_shape = (*current_input_shape, -1, self.head_dim)      ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `current_input_shape`

Occurrences: 2

Context: ...if is_cross_attention else hidden_states          current_input_shape = current_states.shape[:-1]         current_hidde...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `current_states`

Occurrences: 4

Context: ...ntion = encoder_hidden_states is not None         current_states = encoder_hidden_states if is_cross_attention els...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `d_model`

Occurrences: 1

Context: ...VisionMlp,T5Config->Pix2StructVisionConfig,config.d_model->config.hidden_size,dropout_rate->dropout_rate cl...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Any, Optional, Union  import t...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from dataclasses import dataclass from typing import Any, Optional...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `decoder_input_ids`

Occurrences: 4

Context: ...sed, the user can optionally input only the last `decoder_input_ids` (those that             don't have their past ke...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ... = () if output_attentions else None          for decoder_layer in self.layers:             if output_hidden_stat...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `dense_act_fn`

Occurrences: 1

Context: ...ig.dropout_rate)         self.act = ACT2FN[config.dense_act_fn]          # Ignore copy         self.config = con...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...2_5ForConditionalGeneration.from_pretrained(repo, device_map=device, dtype=dtype)         >>> processor = Auto...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `documentation`

Occurrences: 2

Context: ...ts from [`PreTrainedModel`]. Check the superclass documentation for the generic methods the     library implement...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `dropout_rate`

Occurrences: 4

Context: ...n_size)          self.dropout = nn.Dropout(config.dropout_rate, inplace=False)      def forward(self, flattened_...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...hidden_states)         return hidden_states   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `emb_weights`

Occurrences: 4

Context: ... int, padding_idx: Optional[int] = None):         emb_weights = self.get_embedding(num_embeddings, embedding_di...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `embed_dim`

Occurrences: 33

Context: ...tion_dropout          self.fc1 = nn.Linear(config.embed_dim, config.ffn_dim)         self.fc2 = nn.Linear(con...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `embed_positions`

Occurrences: 2

Context: ...m, padding_idx=config.pad_token_id)          self.embed_positions = Kosmos2_5TextSinusoidalPositionalEmbedding(    ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `embed_scale`

Occurrences: 3

Context: ...  self.layerdrop = config.layerdrop          self.embed_scale = math.sqrt(config.embed_dim) if config.scale_emb...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `embed_size_per_head`

Occurrences: 2

Context: ...ape `(batch_size, num_heads, sequence_length - 1, embed_size_per_head)`):             Contains precomputed key and valu...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `embed_tokens`

Occurrences: 11

Context: ...) if config.scale_embedding else 1.0         self.embed_tokens = nn.Embedding(config.vocab_size, config.embed_di...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `embedding_dim`

Occurrences: 11

Context: ...init__     def __init__(self, num_positions: int, embedding_dim: int, padding_idx: Optional[int] = None):        ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...ttened_patches.sum(dim=-1) != 0).float()          embedding_output = self.embeddings(flattened_patches)          enc...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `encoder_hidden_states`

Occurrences: 5

Context: ...hidden_states: torch.Tensor,  # text part         encoder_hidden_states: Optional[torch.Tensor] = None,  # image part    ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `encoder_outputs`

Occurrences: 4

Context: ...put = self.embeddings(flattened_patches)          encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `expanded_attn_mask`

Occurrences: 2

Context: ...-> [bsz, 1, tgt_seq_len, src_seq_len]             expanded_attn_mask = _expand_mask(attention_mask, inputs_embeds.dtyp...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `expanded_mask`

Occurrences: 2

Context: ... tgt_len if tgt_len is not None else src_len      expanded_mask = mask[:, None, None, :].expand(bsz, 1, tgt_len, ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `fairseq`

Occurrences: 1

Context: ...ymbols         are ignored. This is modified from fairseq's `utils.make_positions`.          Args:         ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `ffn_dim`

Occurrences: 3

Context: ...    self.fc1 = nn.Linear(config.embed_dim, config.ffn_dim)         self.fc2 = nn.Linear(config.ffn_dim, con...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `ffn_layernorm`

Occurrences: 2

Context: ...r(config.ffn_dim, config.embed_dim)          self.ffn_layernorm = nn.LayerNorm(config.ffn_dim, eps=config.layer_n...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...                (sequence_length, target_length), fill_value=min_dtype, dtype=dtype, device=cache_position.dev...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ... self.ffn = Kosmos2_5TextFFN(config)         self.final_layer_norm = nn.LayerNorm(self.embed_dim, eps=config.layer_n...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `flattened_patches`

Occurrences: 33

Context: ..._VISION_INPUTS_DOCSTRING = r"""     Args:         flattened_patches (`torch.FloatTensor` of shape `(batch_size, max_p...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `flex_attention`

Occurrences: 3

Context: ...lex_attn_available():     from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_a...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `forward`

Occurrences: 23

Context: ...ze))         self.variance_epsilon = eps      def forward(self, hidden_states):         # T5 uses a layer_n...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `from`

Occurrences: 46

Context: ...nse. """PyTorch KOSMOS-2.5 model."""  import math from collections.abc import Callable from dataclasses ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...  configuration. Check out the [`~PreTrainedModel.from_pretrained`] method to load the model weights. """  KOSMOS2_...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ...nputs["flattened_patches"].to(dtype)          >>> generated_ids = model.generate(**inputs,max_new_tokens=1024)   ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `generated_text`

Occurrences: 2

Context: ...enerate(**inputs,max_new_tokens=1024)         >>> generated_text = processor.batch_decode(generated_ids, skip_spec...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `get_default_dtype`

Occurrences: 1

Context: ...[padding_idx, :] = 0          return emb.to(torch.get_default_dtype())      @torch.no_grad()     def forward(        ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `get_embedding`

Occurrences: 3

Context: ...Optional[int] = None):         emb_weights = self.get_embedding(num_embeddings, embedding_dim, padding_idx)      ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `get_input_embeddings`

Occurrences: 6

Context: ...2struct.modeling_pix2struct.Pix2StructVisionModel.get_input_embeddings     def get_input_embeddings(self):         retur...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...rt make_flex_block_causal_mask   logger = logging.get_logger(__name__)  _CONFIG_FOR_DOC = Kosmos2_5Config   # ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `get_max_cache_shape`

Occurrences: 1

Context: ...ache:             target_length = past_key_values.get_max_cache_shape()         else:             target_length = (    ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `get_output_embeddings`

Occurrences: 3

Context: ...         self.model.embed_tokens = value      def get_output_embeddings(self) -> nn.Module:         return self.lm_head  ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `get_seq_length`

Occurrences: 3

Context: ... mask.         past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0         u...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `gradient_checkpointing`

Occurrences: 4

Context: ..._dim, self.hidden_size, bias=False)          self.gradient_checkpointing = False      def forward(         self,         h...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `h_dim`

Occurrences: 1

Context: ...res)          # shape = [batch, latent_query_num, h_dim]         latent_query = self.latent_query.unsquee...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `half_dim`

Occurrences: 3

Context: ... "Attention Is All You Need".         """         half_dim = embedding_dim // 2         emb = math.log(10000...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `head_dim`

Occurrences: 10

Context: ...elf.hidden_size = config.hidden_size         self.head_dim = config.head_dim         self.n_heads = config.n...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `hidden_gelu`

Occurrences: 2

Context: ...ig      def forward(self, hidden_states):         hidden_gelu = self.act(self.wi_0(hidden_states))         hidd...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `hidden_linear`

Occurrences: 2

Context: ...gelu = self.act(self.wi_0(hidden_states))         hidden_linear = self.wi_1(hidden_states)         hidden_states ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `hidden_shape`

Occurrences: 6

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `hidden_size`

Occurrences: 29

Context: ...tTensor` of shape `(batch_size, latent_query_num, hidden_size)`, *optional*):             Sequence of hidden-st...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `hidden_states`

Occurrences: 112

Context: ...t to return the hidden states of all layers. See `hidden_states` under returned tensors for             more deta...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `image_channels`

Occurrences: 2

Context: ...ze, max_patches, 2 + patch_height * patch_width * image_channels)`):             Flattened patches of the images. ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `image_embeds`

Occurrences: 41

Context: ...ntion masks?](../glossary#attention-mask)         image_embeds: (`torch.FloatTensor` of shape `(batch_size, late...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `image_embeds_position_mask`

Occurrences: 34

Context: ...output of `Kosmos2ImageToTextProjection`.         image_embeds_position_mask (`torch.Tensor` of shape `(batch_size, sequence_l...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `image_to_text_projection`

Occurrences: 4

Context: ...l._from_config(config.vision_config)         self.image_to_text_projection = Kosmos2_5ImageToTextProjection(config)         ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `in_features`

Occurrences: 1

Context: ...nsformer(config)         self.lm_head = nn.Linear(in_features=config.embed_dim, out_features=config.vocab_size,...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `incremental_indices`

Occurrences: 2

Context: ...   mask = input_ids.ne(padding_idx).int()         incremental_indices = (torch.cumsum(mask, dim=1).type_as(mask) + past...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `index_select`

Occurrences: 1

Context: ...m, self.padding_idx)          return self.weights.index_select(0, position_ids.view(-1)).view(bsz, seq_len, self...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `init_factor`

Occurrences: 2

Context: ...instance(self, Kosmos2_5VisionModel):             init_factor = self.config.initializer_factor             std ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `init_std`

Occurrences: 2

Context: ...5TextForCausalLM)):             std = self.config.init_std         elif isinstance(self, (Kosmos2_5Model, Ko...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `initializer_factor`

Occurrences: 1

Context: ...sionModel):             init_factor = self.config.initializer_factor             std = self.config.initializer_range *...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ....initializer_factor             std = self.config.initializer_range * init_factor         elif isinstance(self, (Kosm...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `inner_dim`

Occurrences: 5

Context: ...f.dropout = config.attention_dropout         self.inner_dim = self.n_heads * self.head_dim         self.is_ca...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `input_ids`

Occurrences: 50

Context: ..._5_TEXT_INPUTS_DOCSTRING = r"""     Args:         input_ids (`torch.LongTensor` of shape `(batch_size, sequen...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `input_modalities`

Occurrences: 4

Context: ....     """      config_class = Kosmos2_5Config     input_modalities = ["image", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `input_shape`

Occurrences: 13

Context: ...         Self-attention block         """         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `input_tensor`

Occurrences: 5

Context: ...n_mask: Union[torch.Tensor, "BlockMask"],         input_tensor: torch.Tensor,         cache_position: torch.Tens...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `inputs_embeds`

Occurrences: 42

Context: ...of shape `(batch_size, sequence_length)`.         inputs_embeds (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `intermediate_size`

Occurrences: 3

Context: ... self.wi_0 = nn.Linear(config.hidden_size, config.intermediate_size, bias=False)         self.wi_1 = nn.Linear(config...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `inverted_mask`

Occurrences: 3

Context: ...].expand(bsz, 1, tgt_len, src_len).to(dtype)      inverted_mask = 1.0 - expanded_mask      return inverted_mask.m...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `is_causal`

Occurrences: 8

Context: ...r_dim = self.n_heads * self.head_dim         self.is_causal = False         self.scaling = self.head_dim**-0....

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `is_compileable`

Occurrences: 1

Context: ...         using_compilable_cache = past_key_values.is_compileable if past_key_values is not None else False        ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `is_cross_attention`

Occurrences: 2

Context: ... encoder_hidden_states if cross attention         is_cross_attention = encoder_hidden_states is not None         curre...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `is_decoder`

Occurrences: 5

Context: ...heads: int,         dropout: float = 0.0,         is_decoder: bool = False,         bias: bool = True,        ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `is_encoder_decoder`

Occurrences: 2

Context: ...tion blocks and optionally if             `config.is_encoder_decoder=True` in the cross-attention blocks) that can be ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `is_torch_flex_attn_available`

Occurrences: 2

Context: ...rings_to_model_forward,     can_return_tuple,     is_torch_flex_attn_available,     logging,     replace_return_docstrings, ) fr...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `is_training`

Occurrences: 1

Context: ...y_values_length=past_seen_tokens,                 is_training=self.training,             ):                 ret...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...       self.is_decoder = is_decoder          self.k_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `key_states`

Occurrences: 6

Context: ...tates).view(hidden_shape).transpose(1, 2)         key_states = self.key(hidden_states).view(hidden_shape).tran...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `key_value_length`

Occurrences: 4

Context: ...l 4D mask of shape `(batch_size, 1, query_length, key_value_length)` from a 2D mask of shape         `(batch_size, k...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `key_value_states`

Occurrences: 2

Context: ...(0).expand(hidden_states.size(0), -1, -1)         key_value_states = torch.cat([hidden_states, latent_query], dim=1)...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `kv_cache`

Occurrences: 2

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).              Contains pre-computed hidden-state...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `last_hidden_state`

Occurrences: 14

Context: ...ing of the last hidden states.      Args:         last_hidden_state (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `latent_query`

Occurrences: 6

Context: ..._size, config.text_config.embed_dim)         self.latent_query = nn.Parameter(torch.randn(config.latent_query_nu...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `latent_query_num`

Occurrences: 6

Context: ...beds: (`torch.FloatTensor` of shape `(batch_size, latent_query_num, hidden_size)`, *optional*):             Sequence...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `layer_idx`

Occurrences: 11

Context: ...ias: bool = True,         is_causal=True,         layer_idx: Optional[int] = None,     ):         super().__i...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ..._states.shape[:2], hidden_states)          for i, layer_module in enumerate(self.layer):             if output_h...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `layer_norm`

Occurrences: 3

Context: ...forward(self, hidden_states):         # T5 uses a layer_norm which only scales and doesn't shift, which is als...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `layer_norm_eps`

Occurrences: 7

Context: ...Kosmos2_5LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.pre_attention_layer_norm = Kosmos2_...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `layer_output`

Occurrences: 4

Context: ...norm is also applied after self-attention         layer_output = self.pre_mlp_layer_norm(hidden_states)         ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `layer_outputs`

Occurrences: 6

Context: ...all_hidden_states + (hidden_states,)              layer_outputs = layer_module(hidden_states, attention_mask, out...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `lm_head`

Occurrences: 5

Context: ...ut_modalities = "text"     _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}      def __...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `lm_outputs`

Occurrences: 6

Context: ...f.image_to_text_projection(image_embeds)          lm_outputs: CausalLMOutputWithCrossAttentions = self.text_mo...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `logits_to_keep`

Occurrences: 7

Context: ...put_hidden_states: Optional[bool] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `make_flex_block_causal_mask`

Occurrences: 2

Context: ...k      from ...integrations.flex_attention import make_flex_block_causal_mask   logger = logging.get_logger(__name__)  _CONFIG_...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `make_positions`

Occurrences: 1

Context: ...e ignored. This is modified from fairseq's `utils.make_positions`.          Args:             x: torch.Tensor x:  ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `make_weights`

Occurrences: 4

Context: ...      self.padding_idx = padding_idx         self.make_weights(num_positions + self.offset, embedding_dim, paddi...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `mask_len`

Occurrences: 2

Context: ...atch_size, seq_len = input_ids.size()             mask_len = image_embeds_position_mask.size()[-1]          ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `mask_length`

Occurrences: 4

Context: ...ntiguous memory for in-place edit                 mask_length = attention_mask.shape[-1]                 paddin...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `masked_fill`

Occurrences: 2

Context: ...k = 1.0 - expanded_mask      return inverted_mask.masked_fill(inverted_mask.to(torch.bool), torch.finfo(dtype)....

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `math`

Occurrences: 3

Context: ... License. """PyTorch KOSMOS-2.5 model."""  import math from collections.abc import Callable from datacla...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...      >>> generated_ids = model.generate(**inputs,max_new_tokens=1024)         >>> generated_text = processor.batc...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `max_num_patches`

Occurrences: 2

Context: ...          self.row_embedder = nn.Embedding(config.max_num_patches, config.hidden_size)         self.column_embedder...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `max_patches`

Occurrences: 2

Context: ...tches (`torch.FloatTensor` of shape `(batch_size, max_patches, 2 + patch_height * patch_width * image_channels)...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `max_pos`

Occurrences: 3

Context: ... )          # expand embeddings if needed         max_pos = self.padding_idx + 1 + seq_len + past_key_value...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `max_position_embeddings`

Occurrences: 3

Context: ...gs. Selected in the range `[0,             config.max_position_embeddings - 1]`.              [What are position IDs?](../g...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `min_dtype`

Occurrences: 5

Context: ...hub.com/pytorch/pytorch/issues/110213             min_dtype = torch.finfo(dtype).min             causal_mask ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `model_inputs`

Occurrences: 7

Context: ... ),                 dim=1,             )          model_inputs = {             "input_ids": input_ids,          ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `model_kwargs`

Occurrences: 4

Context: ...sition=None,         position_ids=None,         **model_kwargs,     ):         input_shape = input_ids.shape    ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_la...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ..._mask_utils import AttentionMaskConverter from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `modeling_roberta`

Occurrences: 1

Context: ...hod     # Copied from transformers.models.roberta.modeling_roberta.RobertaEmbeddings.create_position_ids_from_input_...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...     CausalLMOutputWithCrossAttentions, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `n_heads`

Occurrences: 2

Context: ...     self.head_dim = config.head_dim         self.n_heads = config.num_attention_heads         self.dropout...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `n_layers`

Occurrences: 2

Context: ...       past_key_values (`Cache` of length `config.n_layers` with each tuple having 4 tensors of shape `(batc...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `new_embeddings`

Occurrences: 4

Context: ...self.lm_head      def set_output_embeddings(self, new_embeddings):         self.lm_head = new_embeddings      @add...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `new_ones`

Occurrences: 1

Context: ...k is None:             attention_mask = input_ids.new_ones(input_shape)          position_ids = None        ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...urn emb.to(torch.get_default_dtype())      @torch.no_grad()     def forward(         self,         input_id...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...m = config.head_dim         self.n_heads = config.num_attention_heads         self.dropout = config.attention_dropout  ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `num_embeddings`

Occurrences: 6

Context: ...Embedding.make_weights     def make_weights(self, num_embeddings: int, embedding_dim: int, padding_idx: Optional[i...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `num_heads`

Occurrences: 15

Context: ...ach tuple having 4 tensors of shape `(batch_size, num_heads, sequence_length - 1, embed_size_per_head)`):    ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...osmos2_5VisionLayer(config) for _ in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `num_positions`

Occurrences: 3

Context: ...sitionalEmbedding.__init__     def __init__(self, num_positions: int, embedding_dim: int, padding_idx: Optional[i...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `out_features`

Occurrences: 1

Context: ...lm_head = nn.Linear(in_features=config.embed_dim, out_features=config.vocab_size, bias=False)          # Initial...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.out_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `output_attentions`

Occurrences: 68

Context: ...2_5ImageProcessor.__call__`] for details.         output_attentions (`bool`, *optional*):             Whether or not ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `output_hidden_states`

Occurrences: 50

Context: ...rned             tensors for more detail.         output_hidden_states (`bool`, *optional*):             Whether or not ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `output_type`

Occurrences: 4

Context: ..._INPUTS_DOCSTRING)     @replace_return_docstrings(output_type=BaseModelOutputWithPastAndCrossAttentions, config...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ....vocab_size, config.embed_dim, padding_idx=config.pad_token_id)          self.embed_positions = Kosmos2_5TextSin...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `padding_idx`

Occurrences: 25

Context: ...t__(self, num_positions: int, embedding_dim: int, padding_idx: Optional[int] = None):         super().__init__(...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `padding_mask`

Occurrences: 4

Context: ...length = attention_mask.shape[-1]                 padding_mask = causal_mask[:, :, :, :mask_length] + attention_...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `past_key_values`

Occurrences: 64

Context: ...r image features (i.e. for text tokens).          past_key_values (`Cache` of length `config.n_layers` with each tu...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `past_key_values_length`

Occurrences: 11

Context: ...ts_embeds: Optional[torch.Tensor] = None,         past_key_values_length: int = 0,         position_ids: Optional[torch.Te...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `past_seen_tokens`

Occurrences: 6

Context: ...il         # to infer the attention mask.         past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `patch_embed_hidden_size`

Occurrences: 1

Context: ...         self.patch_projection = nn.Linear(config.patch_embed_hidden_size, config.hidden_size)          self.row_embedder =...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `patch_height`

Occurrences: 2

Context: ...atTensor` of shape `(batch_size, max_patches, 2 + patch_height * patch_width * image_channels)`):             Fl...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `patch_projection`

Occurrences: 3

Context: ...nit__()         self.config = config         self.patch_projection = nn.Linear(config.patch_embed_hidden_size, confi...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `patch_width`

Occurrences: 2

Context: ...ape `(batch_size, max_patches, 2 + patch_height * patch_width * image_channels)`):             Flattened patche...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...   >>> last_hidden_state = model(         ...     pixel_values=inputs["pixel_values"],         ...     input_ids...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `position_ids`

Occurrences: 33

Context: ...model's internal embedding lookup matrix.         position_ids (`torch.LongTensor` of shape `(batch_size, sequen...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `post_init`

Occurrences: 5

Context: ...e weights and apply final processing         self.post_init()      # Copied from transformers.models.pix2stru...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `pre_attention_layer_norm`

Occurrences: 2

Context: ...den_size, eps=config.layer_norm_eps)         self.pre_attention_layer_norm = Kosmos2_5LayerNorm(config.hidden_size, eps=conf...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `pre_mlp_layer_norm`

Occurrences: 2

Context: ...elf.mlp = Kosmos2_5VisionMlp(config)         self.pre_mlp_layer_norm = Kosmos2_5LayerNorm(config.hidden_size, eps=conf...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 3

Context: ...attentions=outputs.attentions,         )      def prepare_inputs_for_generation(         self,         input_ids,         image_e...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import (     ModelOut...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `projection_attentions`

Occurrences: 12

Context: ...output of `Kosmos2ImageToTextProjection`.         projection_attentions (`tuple(torch.FloatTensor)`, *optional*):        ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.q_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `query_length`

Occurrences: 2

Context: ...reates a causal 4D mask of shape `(batch_size, 1, query_length, key_value_length)` from a 2D mask of shape      ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `query_states`

Occurrences: 7

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.query(hidden_states).view(hidden_shape).tr...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ....dtype, device=self.weights.device)          self.register_buffer("weights", emb_weights, persistent=False)      @s...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `replace_return_docstrings`

Occurrences: 5

Context: ...   is_torch_flex_attn_available,     logging,     replace_return_docstrings, ) from .configuration_kosmos2_5 import (     Kos...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `requests`

Occurrences: 4

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import AutoProcesso...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...  >>> inputs = processor(text=text, images=image, return_tensors="pt", add_eos_token=True)          >>> last_hidde...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `row_embedder`

Occurrences: 2

Context: ...ed_hidden_size, config.hidden_size)          self.row_embedder = nn.Embedding(config.max_num_patches, config.hid...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `row_embeddings`

Occurrences: 2

Context: ... self.patch_projection(flattened_patches)         row_embeddings = self.row_embedder(row_indices).to(embeddings.de...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `row_indices`

Occurrences: 2

Context: ...batch_size`, `seq_len`, `hidden_size` + 2         row_indices = flattened_patches[:, :, 0].long()         col_i...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `scale_embedding`

Occurrences: 1

Context: ...bed_scale = math.sqrt(config.embed_dim) if config.scale_embedding else 1.0         self.embed_tokens = nn.Embedding...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `scaled_dot_product_attention`

Occurrences: 3

Context: ...g_once(                     "`torch.nn.functional.scaled_dot_product_attention` does not support `output_attentions=True`. Falli...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `segment_emb`

Occurrences: 4

Context: ...id,         )          # Ignore copy         self.segment_emb = nn.Embedding(2, config.embed_dim)         self....

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `segment_embeds`

Occurrences: 2

Context: ...age_embeds_position_mask.ne(0).long()             segment_embeds = self.segment_emb(image_embeds_position_mask).to...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...m         self.layer_idx = layer_idx         self.self_attn = Kosmos2_5TextAttention(             config,    ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 2

Context: ...       self.dropout = config.dropout         self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim, eps=config.layer_n...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `self_attn_weights`

Occurrences: 4

Context: ...er_norm(hidden_states)          attention_output, self_attn_weights = self.attention(             hidden_states,     ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `seq_len`

Occurrences: 10

Context: ...):     """     Expands attention_mask from `[bsz, seq_len]` to `[bsz, 1, tgt_seq_len, src_seq_len]`.     ""...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `sequence_length`

Occurrences: 38

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, sequence_length)`):             Indices of input sequence tokens ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `sequence_output`

Occurrences: 4

Context: ...n_states,             **kwargs,         )         sequence_output = encoder_outputs.last_hidden_state         seque...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `set_input_embeddings`

Occurrences: 4

Context: ...:         return self.model.embed_tokens      def set_input_embeddings(self, value):         self.model.embed_tokens = v...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `set_output_embeddings`

Occurrences: 3

Context: ...> nn.Module:         return self.lm_head      def set_output_embeddings(self, new_embeddings):         self.lm_head = new...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...ated_text = processor.batch_decode(generated_ids, skip_special_tokens=True)[0]         >>> generated_text         '<ocr...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `src_len`

Occurrences: 3

Context: ..., 1, tgt_seq_len, src_seq_len]`.     """     bsz, src_len = mask.size()     tgt_len = tgt_len if tgt_len is...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `src_seq_len`

Occurrences: 2

Context: ...k from `[bsz, seq_len]` to `[bsz, 1, tgt_seq_len, src_seq_len]`.     """     bsz, src_len = mask.size()     tgt...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...nfig     input_modalities = ["image", "text"]     supports_gradient_checkpointing = True     _no_split_modules = ["Kosmos2_5VisionL...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `target_length`

Occurrences: 8

Context: ...1]         if using_compilable_cache:             target_length = past_key_values.get_max_cache_shape()         e...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `text_config`

Occurrences: 9

Context: ...n.Linear(config.vision_config.hidden_size, config.text_config.embed_dim)         self.latent_query = nn.Paramet...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `text_model`

Occurrences: 11

Context: ...):         super().__init__(config)          self.text_model = Kosmos2_5TextModel._from_config(config.text_con...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `tgt_len`

Occurrences: 6

Context: ...pand_mask(mask: torch.Tensor, dtype: torch.dtype, tgt_len: Optional[int] = None):     """     Expands atten...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `tgt_seq_len`

Occurrences: 2

Context: ...attention_mask from `[bsz, seq_len]` to `[bsz, 1, tgt_seq_len, src_seq_len]`.     """     bsz, src_len = mask.s...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `to_tuple`

Occurrences: 4

Context: ...utput: BaseModelOutputWithPooling = None      def to_tuple(self) -> tuple[Any]:         return tuple((self[k...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `torch`

Occurrences: 197

Context: ...s from typing import Any, Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `torch.nn.attention.flex_attention`

Occurrences: 1

Context: ..., )   if is_torch_flex_attn_available():     from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_a...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `transformers`

Occurrences: 23

Context: ..._CONFIG_FOR_DOC = Kosmos2_5Config   # Copied from transformers.models.kosmos2.modeling_kosmos2._expand_mask def ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `transformers.models.kosmos2.modeling_kosmos2.Kosmos2TextBlock.forward`

Occurrences: 1

Context: ...m, eps=config.layer_norm_eps)      # Adapted from transformers.models.kosmos2.modeling_kosmos2.Kosmos2TextBlock.forward     def forward(         self,         hidden_sta...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `transformers.models.kosmos2.modeling_kosmos2.Kosmos2TextFFN`

Occurrences: 1

Context: ...ntal_indices.long() + padding_idx   # Copied from transformers.models.kosmos2.modeling_kosmos2.Kosmos2TextFFN with Kosmos2->Kosmos2_5 class Kosmos2_5TextFFN(nn...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `transformers.models.kosmos2.modeling_kosmos2.Kosmos2TextModel`

Occurrences: 1

Context: ...er_outputs.attentions,         )   # Adapted from transformers.models.kosmos2.modeling_kosmos2.Kosmos2TextModel with KOSMOS2->KOSMOS2_5 class Kosmos2_5TextModel(...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `transformers.models.kosmos2.modeling_kosmos2.Kosmos2TextSinusoidalPositionalEmbedding`

Occurrences: 1

Context: ...ns=all_self_attentions,         )   # Copied from transformers.models.kosmos2.modeling_kosmos2.Kosmos2TextSinusoidalPositionalEmbedding with Kosmos2->Kosmos2_5 class Kosmos2_5TextSinuso...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `transformers.models.kosmos2.modeling_kosmos2.Kosmos2TextTransformer`

Occurrences: 1

Context: ...eights,)          return outputs   # Adapted from transformers.models.kosmos2.modeling_kosmos2.Kosmos2TextTransformer with Kosmos2->Kosmos2_5 class Kosmos2_5TextTransf...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `transformers.models.kosmos2.modeling_kosmos2._expand_mask`

Occurrences: 1

Context: ..._CONFIG_FOR_DOC = Kosmos2_5Config   # Copied from transformers.models.kosmos2.modeling_kosmos2._expand_mask def _expand_mask(mask: torch.Tensor, dtype: torch...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `transformers.models.m2m_100.modeling_m2m_100.M2M100SinusoidalPositionalEmbedding.__init__`

Occurrences: 1

Context: ...l embeddings of any length."""      # Copied from transformers.models.m2m_100.modeling_m2m_100.M2M100SinusoidalPositionalEmbedding.__init__     def __init__(self, num_positions: int, embedd...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `transformers.models.m2m_100.modeling_m2m_100.M2M100SinusoidalPositionalEmbedding.create_position_ids_from_inputs_embeds`

Occurrences: 1

Context: ...1]).detach()      @staticmethod     # Copied from transformers.models.m2m_100.modeling_m2m_100.M2M100SinusoidalPositionalEmbedding.create_position_ids_from_inputs_embeds     def create_position_ids_from_inputs_embeds(in...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `transformers.models.m2m_100.modeling_m2m_100.M2M100SinusoidalPositionalEmbedding.get_embedding`

Occurrences: 1

Context: ...stent=False)      @staticmethod     # Copied from transformers.models.m2m_100.modeling_m2m_100.M2M100SinusoidalPositionalEmbedding.get_embedding     def get_embedding(num_embeddings: int, embedd...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `transformers.models.m2m_100.modeling_m2m_100.M2M100SinusoidalPositionalEmbedding.make_weights`

Occurrences: 1

Context: ...t, embedding_dim, padding_idx)      # Copied from transformers.models.m2m_100.modeling_m2m_100.M2M100SinusoidalPositionalEmbedding.make_weights     def make_weights(self, num_embeddings: int, e...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `transformers.models.pix2struct.modeling_pix2struct.Pix2StructLayerNorm`

Occurrences: 1

Context: ...to_tuple()) for k in self.keys())   # Copied from transformers.models.pix2struct.modeling_pix2struct.Pix2StructLayerNorm with Pix2Struct->Kosmos2_5 class Kosmos2_5LayerNo...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `transformers.models.pix2struct.modeling_pix2struct.Pix2StructVisionEncoder`

Occurrences: 1

Context: ...eights,)          return outputs   # Adapted from transformers.models.pix2struct.modeling_pix2struct.Pix2StructVisionEncoder with Pix2Struct->Kosmos2_5 class Kosmos2_5VisionE...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `transformers.models.pix2struct.modeling_pix2struct.Pix2StructVisionModel.__init__`

Occurrences: 1

Context: ...     input_modalities = "text"      # Copied from transformers.models.pix2struct.modeling_pix2struct.Pix2StructVisionModel.__init__ with Pix2Struct->Kosmos2_5     def __init__(self,...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `transformers.models.pix2struct.modeling_pix2struct.Pix2StructVisionModel.get_input_embeddings`

Occurrences: 1

Context: ...ssing         self.post_init()      # Copied from transformers.models.pix2struct.modeling_pix2struct.Pix2StructVisionModel.get_input_embeddings     def get_input_embeddings(self):         retur...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `transformers.models.roberta.modeling_roberta.RobertaEmbeddings.create_position_ids_from_input_ids`

Occurrences: 1

Context: ...alues_length      @staticmethod     # Copied from transformers.models.roberta.modeling_roberta.RobertaEmbeddings.create_position_ids_from_input_ids     def create_position_ids_from_input_ids(input_...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5DenseGatedActDense`

Occurrences: 1

Context: ...dings)          return embeddings   # Copied from transformers.models.t5.modeling_t5.T5DenseGatedActDense with T5DenseGatedActDense->Pix2StructVisionMlp,T5...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `type_as`

Occurrences: 1

Context: ... incremental_indices = (torch.cumsum(mask, dim=1).type_as(mask) + past_key_values_length) * mask         re...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Any, Optional, Union  import torch from to...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `use_cache`

Occurrences: 44

Context: ... position IDs?](../glossary#position-ids)         use_cache (`bool`, *optional*):             If set to `True...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `using_compilable_cache`

Occurrences: 3

Context: ...h() if past_key_values is not None else 0         using_compilable_cache = past_key_values.is_compileable if past_key_valu...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.v_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `value_states`

Occurrences: 6

Context: ...tates).view(hidden_shape).transpose(1, 2)         value_states = self.value(hidden_states).view(hidden_shape).tr...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `variance_epsilon`

Occurrences: 2

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `vision_config`

Occurrences: 3

Context: ....__init__()         self.dense = nn.Linear(config.vision_config.hidden_size, config.text_config.embed_dim)       ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `vision_model`

Occurrences: 4

Context: ...del._from_config(config.text_config)         self.vision_model = Kosmos2_5VisionModel._from_config(config.vision...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `vision_model_output`

Occurrences: 16

Context: ...hted average in the self-attention heads.         vision_model_output(`BaseModelOutputWithPooling`, *optional*):       ...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...r` of shape `(batch_size, sequence_length, config.vocab_size)`):             Prediction scores of the language...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `warning_once`

Occurrences: 3

Context: ...utput_attentions", False):                 logger.warning_once(                     "`torch.nn.functional.scaled...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `with`

Occurrences: 28

Context: ... # you may not use this file except in compliance with the License. # You may obtain a copy of the Licen...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `x_attn`

Occurrences: 2

Context: ...g.embed_dim))          # Ignore copy         self.x_attn = Kosmos2_5TextAttention(             config.text...

[View in documentation](modeling_kosmos2_5.py_docs.md)

### `zero_emb`

Occurrences: 2

Context: ... bsz, seq_len, dim = positions.size()             zero_emb = self.segment_emb(                 torch.zeros((...

[View in documentation](modeling_kosmos2_5.py_docs.md)

