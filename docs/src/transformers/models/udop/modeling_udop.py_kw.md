# Keywords: modeling_udop.py

**File**: `src/transformers/models/udop/modeling_udop.py`
**Keywords extracted**: 348

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, E...

[View in documentation](modeling_udop.py_docs.md)

### `AttentionMaskConverter`

Occurrences: 3

Context: ...tionMixin from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_udop.py_docs.md)

### `AutoModel`

Occurrences: 2

Context: ...      >>> from transformers import AutoProcessor, AutoModel         >>> from datasets import load_dataset    ...

[View in documentation](modeling_udop.py_docs.md)

### `AutoProcessor`

Occurrences: 6

Context: ...   ```python         >>> from transformers import AutoProcessor, AutoModel         >>> from datasets import load_...

[View in documentation](modeling_udop.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...lary. Indices can be obtained using             [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and [`PreTr...

[View in documentation](modeling_udop.py_docs.md)

### `BaseModelOutputWithAttentionMask`

Occurrences: 3

Context: ...    an additional attention mask.     """ ) class BaseModelOutputWithAttentionMask(ModelOutput):     r"""     last_hidden_state (`to...

[View in documentation](modeling_udop.py_docs.md)

### `BlockMask`

Occurrences: 2

Context: ...    from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_attention import m...

[View in documentation](modeling_udop.py_docs.md)

### `BoolTensor`

Occurrences: 2

Context: ...training).         decoder_attention_mask (`torch.BoolTensor` of shape `(batch_size, target_sequence_length)`,...

[View in documentation](modeling_udop.py_docs.md)

### `Cache`

Occurrences: 7

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...genera...

[View in documentation](modeling_udop.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 2

Context: ...from torch import Tensor, nn from torch.nn import CrossEntropyLoss  from transformers import UdopConfig from transfo...

[View in documentation](modeling_udop.py_docs.md)

### `DenseReluDense`

Occurrences: 3

Context: ...         if config.is_gated_act:             self.DenseReluDense = UdopDenseGatedActDense(config)         else:   ...

[View in documentation](modeling_udop.py_docs.md)

### `DynamicCache`

Occurrences: 5

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import Ge...

[View in documentation](modeling_udop.py_docs.md)

### `EncDecAttention`

Occurrences: 2

Context: ... = None):         super().__init__()         self.EncDecAttention = UdopAttention(config, has_relative_attention_bi...

[View in documentation](modeling_udop.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 5

Context: ...N from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_udop.py_docs.md)

### `FloatTensor`

Occurrences: 14

Context: ...elOutput):     r"""     last_hidden_state (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_s...

[View in documentation](modeling_udop.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...he, EncoderDecoderCache from ...generation import GenerationMixin from ...modeling_attn_mask_utils import Attention...

[View in documentation](modeling_udop.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ntionMaskConverter from ...modeling_layers import GradientCheckpointingLayer from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_udop.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...ing=utf-8 # Copyright 2024 Microsoft Research and HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modeling_udop.py_docs.md)

### `LongTensor`

Occurrences: 12

Context: ...l] = None,         cache_position: Optional[torch.LongTensor] = None,     ) -> tuple[Tensor, ...]:         r""...

[View in documentation](modeling_udop.py_docs.md)

### `Mesh`

Occurrences: 1

Context: ...x_distance=128):         """         Adapted from Mesh Tensorflow:         https://github.com/tensorflow...

[View in documentation](modeling_udop.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...import PreTrainedModel from ...utils import (     ModelOutput,     auto_docstring,     is_torch_flex_attn_avail...

[View in documentation](modeling_udop.py_docs.md)

### `ModuleList`

Occurrences: 3

Context: ...coder = config.is_decoder         self.layer = nn.ModuleList()         self.layer.append(             UdopLaye...

[View in documentation](modeling_udop.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...tCheckpointingLayer from ...modeling_utils import PreTrainedModel from ...utils import (     ModelOutput,     auto_...

[View in documentation](modeling_udop.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 6

Context: ...tained using             [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and [`PreTrainedTokenizer.__call__`] for...

[View in documentation](modeling_udop.py_docs.md)

### `ProphetNet`

Occurrences: 1

Context: ...etnet.ProphetNetPreTrainedModel._shift_right with ProphetNet->Udop     def _shift_right(self, input_ids):     ...

[View in documentation](modeling_udop.py_docs.md)

### `ProphetNetPreTrainedModel`

Occurrences: 1

Context: ...ransformers.models.prophetnet.modeling_prophetnet.ProphetNetPreTrainedModel._shift_right with ProphetNet->Udop     def _shift...

[View in documentation](modeling_udop.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch UDOP model."""  import collections import logging...

[View in documentation](modeling_udop.py_docs.md)

### `RelativePositionBias1D`

Occurrences: 2

Context: ...mute([0, 3, 1, 2])          return values   class RelativePositionBias1D(RelativePositionBiasBase):     def __init__(self,...

[View in documentation](modeling_udop.py_docs.md)

### `RelativePositionBiasAggregated`

Occurrences: 3

Context: ....get_relative_position(vertical_position)   class RelativePositionBiasAggregated(nn.Module):     def __init__(self, modules: Seque...

[View in documentation](modeling_udop.py_docs.md)

### `RelativePositionBiasBase`

Occurrences: 8

Context: ...ros_(module.bias)         elif isinstance(module, RelativePositionBiasBase):             factor = self.config.initializer_fa...

[View in documentation](modeling_udop.py_docs.md)

### `RelativePositionBiasHorizontal`

Occurrences: 2

Context: ...      )          return relative_position   class RelativePositionBiasHorizontal(RelativePositionBiasBase):     def __init__(self,...

[View in documentation](modeling_udop.py_docs.md)

### `RelativePositionBiasVertical`

Occurrences: 2

Context: ...et_relative_position(horizontal_position)   class RelativePositionBiasVertical(RelativePositionBiasBase):     def __init__(self,...

[View in documentation](modeling_udop.py_docs.md)

### `SelfAttention`

Occurrences: 5

Context: ... = None):         super().__init__()         self.SelfAttention = UdopAttention(             config, has_relative...

[View in documentation](modeling_udop.py_docs.md)

### `Sequence`

Occurrences: 6

Context: ...t ABC, abstractmethod from collections.abc import Sequence from copy import deepcopy from dataclasses import...

[View in documentation](modeling_udop.py_docs.md)

### `Tensor`

Occurrences: 57

Context: ..., Optional, Union  import torch from torch import Tensor, nn from torch.nn import CrossEntropyLoss  from t...

[View in documentation](modeling_udop.py_docs.md)

### `UdopAttention`

Occurrences: 5

Context: ..._(module.wo.bias)         elif isinstance(module, UdopAttention):             d_model = self.config.d_model      ...

[View in documentation](modeling_udop.py_docs.md)

### `UdopBlock`

Occurrences: 2

Context: ...models.t5.modeling_t5.T5Block with T5->Udop class UdopBlock(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_udop.py_docs.md)

### `UdopCellEmbeddings`

Occurrences: 2

Context: ...position bias), (cross-attention weights)   class UdopCellEmbeddings(nn.Module):     def __init__(self, max_2d_positio...

[View in documentation](modeling_udop.py_docs.md)

### `UdopConfig`

Occurrences: 9

Context: ...import CrossEntropyLoss  from transformers import UdopConfig from transformers.modeling_outputs import (     S...

[View in documentation](modeling_udop.py_docs.md)

### `UdopDenseActDense`

Occurrences: 3

Context: ...std=factor * 1.0)         elif isinstance(module, UdopDenseActDense):             init.normal_(module.wi.weight, mean...

[View in documentation](modeling_udop.py_docs.md)

### `UdopDenseGatedActDense`

Occurrences: 3

Context: ..._(module.wo.bias)         elif isinstance(module, UdopDenseGatedActDense):             init.normal_(module.wi_0.weight, me...

[View in documentation](modeling_udop.py_docs.md)

### `UdopEncoderModel`

Occurrences: 4

Context: ...uts.attentions,         )   @auto_docstring class UdopEncoderModel(UdopPreTrainedModel):     _tied_weights_keys = { ...

[View in documentation](modeling_udop.py_docs.md)

### `UdopForConditionalGeneration`

Occurrences: 5

Context: ...std=factor * 1.0)         elif isinstance(module, UdopForConditionalGeneration):             if hasattr(module, "lm_head") and n...

[View in documentation](modeling_udop.py_docs.md)

### `UdopLayerCrossAttention`

Occurrences: 2

Context: ...ling_t5.T5LayerCrossAttention with T5->Udop class UdopLayerCrossAttention(nn.Module):     def __init__(self, config, layer_...

[View in documentation](modeling_udop.py_docs.md)

### `UdopLayerFF`

Occurrences: 2

Context: ...dels.t5.modeling_t5.T5LayerFF with T5->Udop class UdopLayerFF(nn.Module):     def __init__(self, config: UdopCo...

[View in documentation](modeling_udop.py_docs.md)

### `UdopLayerNorm`

Occurrences: 6

Context: ...ghts initialization         if isinstance(module, UdopLayerNorm):             init.constant_(module.weight, facto...

[View in documentation](modeling_udop.py_docs.md)

### `UdopLayerSelfAttention`

Occurrences: 2

Context: ...eling_t5.T5LayerSelfAttention with T5->Udop class UdopLayerSelfAttention(nn.Module):     def __init__(self, config, has_re...

[View in documentation](modeling_udop.py_docs.md)

### `UdopModel`

Occurrences: 3

Context: ..._model) ** -0.5))         elif isinstance(module, UdopModel):             init.normal_(module.shared.weight, ...

[View in documentation](modeling_udop.py_docs.md)

### `UdopPatchEmbeddings`

Occurrences: 5

Context: ...eturn inputs_embeds, bbox, attention_mask   class UdopPatchEmbeddings(nn.Module):     """2D Image to Patch Embeddings""...

[View in documentation](modeling_udop.py_docs.md)

### `UdopPreTrainedModel`

Occurrences: 6

Context: ...        return embeddings   @auto_docstring class UdopPreTrainedModel(PreTrainedModel):     config: UdopConfig     base...

[View in documentation](modeling_udop.py_docs.md)

### `UdopStack`

Occurrences: 6

Context: ...s))  # type: ignore      return bias_list   class UdopStack(UdopPreTrainedModel):     """     This class is b...

[View in documentation](modeling_udop.py_docs.md)

### `ValueError`

Occurrences: 11

Context: ...or width != self.image_size[1]:             raise ValueError(                 f"Input image size ({height}*{wi...

[View in documentation](modeling_udop.py_docs.md)

### `__init__`

Occurrences: 38

Context: ...:     """2D Image to Patch Embeddings"""      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_udop.py_docs.md)

### `_get_relative_bias`

Occurrences: 2

Context: ...r position bias         self.relative_bias = self._get_relative_bias(config)         self.post_init()      @staticmeth...

[View in documentation](modeling_udop.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...32_modules = ["wo"]      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_udop.py_docs.md)

### `_prepare_4d_causal_attention_mask_with_cache_position`

Occurrences: 3

Context: ...causal mask here (4D).         causal_mask = self._prepare_4d_causal_attention_mask_with_cache_position(             attention_mask,             sequence...

[View in documentation](modeling_udop.py_docs.md)

### `_relative_position_bucket`

Occurrences: 3

Context: ..._checkpointing = False      @staticmethod     def _relative_position_bucket(relative_position, bidirectional=True, num_bucket...

[View in documentation](modeling_udop.py_docs.md)

### `_shift_right`

Occurrences: 3

Context: ...net.modeling_prophetnet.ProphetNetPreTrainedModel._shift_right with ProphetNet->Udop     def _shift_right(self, ...

[View in documentation](modeling_udop.py_docs.md)

### `_update_causal_mask`

Occurrences: 3

Context: ...config.is_decoder:             causal_mask = self._update_causal_mask(                 attention_mask,                 ...

[View in documentation](modeling_udop.py_docs.md)

### `add_cross_attention`

Occurrences: 1

Context: ...eturned when `output_attentions=True` and `config.add_cross_attention=True` is passed or when `config.output_attentions...

[View in documentation](modeling_udop.py_docs.md)

### `all_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None         all_c...

[View in documentation](modeling_udop.py_docs.md)

### `all_cross_attentions`

Occurrences: 5

Context: ...tions = () if output_attentions else None         all_cross_attentions = () if (output_attentions and self.is_decoder) e...

[View in documentation](modeling_udop.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...  encoder_extended_attention_mask = None          all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_udop.py_docs.md)

### `apply_ocr`

Occurrences: 6

Context: ...       >>> # so we initialize the processor with `apply_ocr=False`         >>> processor = AutoProcessor.from...

[View in documentation](modeling_udop.py_docs.md)

### `attention_mask`

Occurrences: 84

Context: ...ape `(batch_size, 1, hidden_size)` is output.     attention_mask (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_udop.py_docs.md)

### `attention_output`

Occurrences: 6

Context: ...n_states = self.layer_norm(hidden_states)         attention_output = self.SelfAttention(             normed_hidden_s...

[View in documentation](modeling_udop.py_docs.md)

### `attention_outputs`

Occurrences: 4

Context: ...hidden_states = self_attention_outputs[0]         attention_outputs = self_attention_outputs[1:]  # Keep self-attenti...

[View in documentation](modeling_udop.py_docs.md)

### `attn_mask`

Occurrences: 1

Context: ... rely on its `is_causal` argument instead of its `attn_mask` argument, in         # order to dispatch on Flas...

[View in documentation](modeling_udop.py_docs.md)

### `attn_output`

Occurrences: 8

Context: ... p=self.dropout, training=self.training)          attn_output = torch.matmul(attn_weights, value_states)       ...

[View in documentation](modeling_udop.py_docs.md)

### `attn_weights`

Occurrences: 5

Context: ...ch_size, n_heads, seq_length, key_length)         attn_weights = nn.functional.softmax(scores.float(), dim=-1).t...

[View in documentation](modeling_udop.py_docs.md)

### `auto_docstring`

Occurrences: 9

Context: ...Model from ...utils import (     ModelOutput,     auto_docstring,     is_torch_flex_attn_available,     is_torchdy...

[View in documentation](modeling_udop.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...odel(PreTrainedModel):     config: UdopConfig     base_model_prefix = "transformer"     input_modalities = ["image", ...

[View in documentation](modeling_udop.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ....generate(**encoding)         >>> print(processor.batch_decode(predicted_ids, skip_special_tokens=True)[0])     ...

[View in documentation](modeling_udop.py_docs.md)

### `batch_size`

Occurrences: 35

Context: ...last_hidden_state (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):         Sequenc...

[View in documentation](modeling_udop.py_docs.md)

### `bias_kwargs`

Occurrences: 6

Context: ...rgs_org in config.relative_bias_args:             bias_kwargs = deepcopy(bias_kwargs_org)             bias_type...

[View in documentation](modeling_udop.py_docs.md)

### `bias_kwargs_org`

Occurrences: 2

Context: ...asattr(config, "relative_bias_args"):         for bias_kwargs_org in config.relative_bias_args:             bias_kw...

[View in documentation](modeling_udop.py_docs.md)

### `bias_list`

Occurrences: 3

Context: ...: Sequence with created bias modules.     """     bias_list = []     if hasattr(config, "relative_bias_args")...

[View in documentation](modeling_udop.py_docs.md)

### `bias_type`

Occurrences: 2

Context: ...as_kwargs = deepcopy(bias_kwargs_org)             bias_type = bias_kwargs.pop("type")             model_num_h...

[View in documentation](modeling_udop.py_docs.md)

### `cache`

Occurrences: 11

Context: ...s.Cache`] instance. For more details, see our [kv cache guide](https://huggingface.co/docs/transformers/e...

[View in documentation](modeling_udop.py_docs.md)

### `cache_position`

Occurrences: 41

Context: ...bias(self, query_length, key_length, device=None, cache_position=None):         """Compute binned relative positio...

[View in documentation](modeling_udop.py_docs.md)

### `cache_utils`

Occurrences: 2

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_udop.py_docs.md)

### `causal_mask`

Occurrences: 29

Context: ...             if mask is not None:                 causal_mask = mask[:, :, :, : key_states.shape[-2]]          ...

[View in documentation](modeling_udop.py_docs.md)

### `clamp_value`

Occurrences: 9

Context: ...hidden_states.dtype == torch.float16:             clamp_value = torch.where(                 torch.isinf(hidden...

[View in documentation](modeling_udop.py_docs.md)

### `collections`

Occurrences: 4

Context: ...er the License. """PyTorch UDOP model."""  import collections import logging import math import random from abc...

[View in documentation](modeling_udop.py_docs.md)

### `collections.abc`

Occurrences: 3

Context: ...t random from abc import ABC, abstractmethod from collections.abc import Sequence from copy import deepcopy from da...

[View in documentation](modeling_udop.py_docs.md)

### `combine_image_text_embeddings`

Occurrences: 2

Context: ...q, ret], dim=0)     return seq[:target_len]   def combine_image_text_embeddings(     image_embeddings,     inputs_embeds,     bbo...

[View in documentation](modeling_udop.py_docs.md)

### `compute_bias`

Occurrences: 2

Context: ...f_large)         return relative_buckets      def compute_bias(self, query_length, key_length, device=None, cach...

[View in documentation](modeling_udop.py_docs.md)

### `context_position`

Occurrences: 5

Context: ...ce         if cache_position is None:             context_position = torch.arange(query_length, dtype=torch.long, de...

[View in documentation](modeling_udop.py_docs.md)

### `copy`

Occurrences: 4

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](modeling_udop.py_docs.md)

### `create_relative_bias`

Occurrences: 2

Context: ..."vertical": RelativePositionBiasVertical, }   def create_relative_bias(config: UdopConfig) -> Sequence[RelativePositionB...

[View in documentation](modeling_udop.py_docs.md)

### `cross_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.cross_attention_cache             else:                 curr_past_key_v...

[View in documentation](modeling_udop.py_docs.md)

### `cross_attention_outputs`

Occurrences: 3

Context: ...t None         if do_cross_attention:             cross_attention_outputs = self.layer[1](                 hidden_states,  ...

[View in documentation](modeling_udop.py_docs.md)

### `cross_attentions`

Occurrences: 8

Context: ... average in         the self-attention heads.     cross_attentions (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_udop.py_docs.md)

### `curr_past_key_values`

Occurrences: 6

Context: ...e all key/value_states from cache                 curr_past_key_values = past_key_values.cross_attention_cache          ...

[View in documentation](modeling_udop.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...  curr_past_key_values = past_key_values          current_states = key_value_states if is_cross_attention else hid...

[View in documentation](modeling_udop.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Class for the model's outputs that may al...

[View in documentation](modeling_udop.py_docs.md)

### `d_ff`

Occurrences: 7

Context: ...e.wo.weight, mean=0.0, std=factor * ((self.config.d_ff) ** -0.5))             if hasattr(module.wo, "bia...

[View in documentation](modeling_udop.py_docs.md)

### `d_kv`

Occurrences: 2

Context: ...odel             key_value_proj_dim = self.config.d_kv             n_heads = self.config.num_heads      ...

[View in documentation](modeling_udop.py_docs.md)

### `d_model`

Occurrences: 33

Context: ...ctor = self.config.initializer_factor             d_model = self.config.d_model             init.normal_(mo...

[View in documentation](modeling_udop.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...from copy import deepcopy from dataclasses import dataclass from typing import Any, Optional, Union  import t...

[View in documentation](modeling_udop.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...bc import Sequence from copy import deepcopy from dataclasses import dataclass from typing import Any, Optional...

[View in documentation](modeling_udop.py_docs.md)

### `datasets`

Occurrences: 3

Context: ... import AutoProcessor, AutoModel         >>> from datasets import load_dataset         >>> import torch     ...

[View in documentation](modeling_udop.py_docs.md)

### `decoder_attention_mask`

Occurrences: 6

Context: ...coder_input_ids: Optional[Tensor] = None,         decoder_attention_mask: Optional[Tensor] = None,         inputs_embeds: ...

[View in documentation](modeling_udop.py_docs.md)

### `decoder_attentions`

Occurrences: 2

Context: ...states=decoder_outputs.hidden_states,             decoder_attentions=decoder_outputs.attentions,             cross_att...

[View in documentation](modeling_udop.py_docs.md)

### `decoder_config`

Occurrences: 10

Context: ...self.encoder = UdopStack(encoder_config)          decoder_config = deepcopy(config)         decoder_config.is_deco...

[View in documentation](modeling_udop.py_docs.md)

### `decoder_hidden_states`

Occurrences: 2

Context: ...lues=decoder_outputs.past_key_values,             decoder_hidden_states=decoder_outputs.hidden_states,             decode...

[View in documentation](modeling_udop.py_docs.md)

### `decoder_input_ids`

Occurrences: 19

Context: ...al_bbox: Optional[dict[str, Any]] = None,         decoder_input_ids: Optional[Tensor] = None,         decoder_attenti...

[View in documentation](modeling_udop.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 4

Context: ... past_key_values: Optional[Cache] = None,         decoder_inputs_embeds: Optional[Tensor] = None,         use_cache=True,...

[View in documentation](modeling_udop.py_docs.md)

### `decoder_outputs`

Occurrences: 16

Context: ...else encoder_outputs[1]          # Decode         decoder_outputs = self.decoder(             input_ids=decoder_inp...

[View in documentation](modeling_udop.py_docs.md)

### `decoder_start_token_id`

Occurrences: 6

Context: ...op     def _shift_right(self, input_ids):         decoder_start_token_id = self.config.decoder_start_token_id         pad_...

[View in documentation](modeling_udop.py_docs.md)

### `deepcopy`

Occurrences: 7

Context: ... collections.abc import Sequence from copy import deepcopy from dataclasses import dataclass from typing imp...

[View in documentation](modeling_udop.py_docs.md)

### `dense_act_fn`

Occurrences: 2

Context: ...ig.dropout_rate)         self.act = ACT2FN[config.dense_act_fn]      def forward(self, hidden_states):         h...

[View in documentation](modeling_udop.py_docs.md)

### `do_cross_attention`

Occurrences: 2

Context: ...ates, min=-clamp_value, max=clamp_value)          do_cross_attention = self.is_decoder and encoder_hidden_states is no...

[View in documentation](modeling_udop.py_docs.md)

### `dropout_rate`

Occurrences: 7

Context: ...s=False)         self.dropout = nn.Dropout(config.dropout_rate)         self.act = ACT2FN[config.dense_act_fn]  ...

[View in documentation](modeling_udop.py_docs.md)

### `embed_patches`

Occurrences: 8

Context: ...g(config.vocab_size, config.d_model)         self.embed_patches = UdopPatchEmbeddings(config)         self.is_dec...

[View in documentation](modeling_udop.py_docs.md)

### `embed_tokens`

Occurrences: 10

Context: ...         # text and image embeddings         self.embed_tokens = nn.Embedding(config.vocab_size, config.d_model)...

[View in documentation](modeling_udop.py_docs.md)

### `encoder`

Occurrences: 33

Context: ...he image and text embeddings for the input to the encoder/decoder of UDOP.      First, the image embeddings...

[View in documentation](modeling_udop.py_docs.md)

### `encoder_attention_mask`

Occurrences: 12

Context: ...None,         encoder_hidden_states=None,         encoder_attention_mask=None,         encoder_decoder_position_bias=None,...

[View in documentation](modeling_udop.py_docs.md)

### `encoder_attentions`

Occurrences: 2

Context: ...states=encoder_outputs.hidden_states,             encoder_attentions=encoder_outputs.attentions,         )   @auto_doc...

[View in documentation](modeling_udop.py_docs.md)

### `encoder_config`

Occurrences: 15

Context: ...atch_embed = UdopPatchEmbeddings(config)          encoder_config = deepcopy(config)         encoder_config.is_deco...

[View in documentation](modeling_udop.py_docs.md)

### `encoder_decoder_position_bias`

Occurrences: 5

Context: ...one,         encoder_attention_mask=None,         encoder_decoder_position_bias=None,         past_key_values=None,         use_c...

[View in documentation](modeling_udop.py_docs.md)

### `encoder_extended_attention_mask`

Occurrences: 3

Context: ...d encoder_attention_mask is not None:             encoder_extended_attention_mask = self.invert_attention_mask(encoder_attention_ma...

[View in documentation](modeling_udop.py_docs.md)

### `encoder_hidden_states`

Occurrences: 10

Context: ...on_mask=None,         position_bias=None,         encoder_hidden_states=None,         encoder_attention_mask=None,       ...

[View in documentation](modeling_udop.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 2

Context: ...ons=decoder_outputs.cross_attentions,             encoder_last_hidden_state=encoder_outputs.last_hidden_state,             en...

[View in documentation](modeling_udop.py_docs.md)

### `encoder_outputs`

Occurrences: 25

Context: ...  inputs_embeds: Optional[Tensor] = None,         encoder_outputs: Optional[Tensor] = None,         past_key_values...

[View in documentation](modeling_udop.py_docs.md)

### `err_msg_prefix`

Occurrences: 6

Context: ...t None and inputs_embeds is not None:             err_msg_prefix = "decoder_" if self.is_decoder else ""          ...

[View in documentation](modeling_udop.py_docs.md)

### `extra_head`

Occurrences: 2

Context: ..._buckets = relative_attention_num_buckets         extra_head = 2 if prefix_bucket and not self.expand else 0  ...

[View in documentation](modeling_udop.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...                (sequence_length, target_length), fill_value=min_dtype, dtype=dtype, device=cache_position.dev...

[View in documentation](modeling_udop.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...in range(self.num_layers)]         )         self.final_layer_norm = UdopLayerNorm(config.d_model, eps=config.layer_...

[View in documentation](modeling_udop.py_docs.md)

### `flex_attention`

Occurrences: 3

Context: ...lex_attn_available():     from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_a...

[View in documentation](modeling_udop.py_docs.md)

### `forward`

Occurrences: 21

Context: ...nal*):         Attention mask used in the model's forward pass to avoid performing attention on padding tok...

[View in documentation](modeling_udop.py_docs.md)

### `forwarded_states`

Occurrences: 4

Context: ...e)      def forward(self, hidden_states):         forwarded_states = self.layer_norm(hidden_states)         forwarde...

[View in documentation](modeling_udop.py_docs.md)

### `from`

Occurrences: 42

Context: ...lections import logging import math import random from abc import ABC, abstractmethod from collections.a...

[View in documentation](modeling_udop.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ..._ocr=False`         >>> processor = AutoProcessor.from_pretrained("microsoft/udop-large", apply_ocr=False)         ...

[View in documentation](modeling_udop.py_docs.md)

### `full_like`

Occurrences: 2

Context: ...+= repeated_vision_embeds      patch_inds = torch.full_like(image_embeddings[:, :, 0], True).bool()     ind =...

[View in documentation](modeling_udop.py_docs.md)

### `get_bucket`

Occurrences: 2

Context: ...]] = None,     ) -> Tensor:         pass      def get_bucket(self, attention_mask: Optional[Tensor] = None, bb...

[View in documentation](modeling_udop.py_docs.md)

### `get_encoder`

Occurrences: 3

Context: ...der.set_input_embeddings(new_embeddings)      def get_encoder(self):         return self.encoder      @auto_doc...

[View in documentation](modeling_udop.py_docs.md)

### `get_extended_attention_mask`

Occurrences: 1

Context: ...            position_bias = torch.zeros_like(self.get_extended_attention_mask(attention_mask, input_shape))             # encod...

[View in documentation](modeling_udop.py_docs.md)

### `get_input_embeddings`

Occurrences: 3

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.shared      def set_in...

[View in documentation](modeling_udop.py_docs.md)

### `get_max_cache_shape`

Occurrences: 1

Context: ...ache:             target_length = past_key_values.get_max_cache_shape()         else:             target_length = (    ...

[View in documentation](modeling_udop.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...sitionBiasAggregated(relative_bias_list)      def get_output_embeddings(self):         return self.embed_tokens      def ...

[View in documentation](modeling_udop.py_docs.md)

### `get_relative_position`

Occurrences: 4

Context: ...ance,         )         return rp_bucket      def get_relative_position(self, positions):         context_position = posi...

[View in documentation](modeling_udop.py_docs.md)

### `get_relative_position_bucket`

Occurrences: 2

Context: ... to be lesser evil than copy paste whole function get_relative_position_bucket = UdopAttention._relative_position_bucket AUGMENT...

[View in documentation](modeling_udop.py_docs.md)

### `get_seq_length`

Occurrences: 2

Context: ...         past_key_values_length = past_key_values.get_seq_length() if past_key_values is not None else 0         i...

[View in documentation](modeling_udop.py_docs.md)

### `get_visual_bbox`

Occurrences: 2

Context: ...: Optional[tuple[torch.FloatTensor]] = None   def get_visual_bbox(image_size=224, patch_size=16):     image_feature...

[View in documentation](modeling_udop.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...ttention_num_buckets, self.n_heads)          self.gradient_checkpointing = False      @staticmethod     def _relative_posi...

[View in documentation](modeling_udop.py_docs.md)

### `has_relative_attention_bias`

Occurrences: 14

Context: ...y_value_proj_dim) ** -0.5))             if module.has_relative_attention_bias:                 init.normal_(module.relative_att...

[View in documentation](modeling_udop.py_docs.md)

### `hf_hub_download`

Occurrences: 1

Context: ...oderModel         >>> from huggingface_hub import hf_hub_download         >>> from datasets import load_dataset    ...

[View in documentation](modeling_udop.py_docs.md)

### `hidden_gelu`

Occurrences: 2

Context: ...n]      def forward(self, hidden_states):         hidden_gelu = self.act(self.wi_0(hidden_states))         hidd...

[View in documentation](modeling_udop.py_docs.md)

### `hidden_linear`

Occurrences: 2

Context: ...gelu = self.act(self.wi_0(hidden_states))         hidden_linear = self.wi_1(hidden_states)         hidden_states ...

[View in documentation](modeling_udop.py_docs.md)

### `hidden_size`

Occurrences: 12

Context: ...atTensor` of shape `(batch_size, sequence_length, hidden_size)`):         Sequence of hidden-states at the outp...

[View in documentation](modeling_udop.py_docs.md)

### `hidden_states`

Occurrences: 99

Context: ...lues` input) to speed up sequential decoding.     hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_udop.py_docs.md)

### `horizontal_position`

Occurrences: 2

Context: ...  # get x positions of left point of bbox         horizontal_position: Tensor = bbox[:, :, [0, 2]].mean(dim=-1)        ...

[View in documentation](modeling_udop.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ... AutoProcessor, UdopEncoderModel         >>> from huggingface_hub import hf_hub_download         >>> from datasets ...

[View in documentation](modeling_udop.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...not None:             loss_fct = CrossEntropyLoss(ignore_index=-100)             loss = loss_fct(lm_logits.view(...

[View in documentation](modeling_udop.py_docs.md)

### `image_embeddings`

Occurrences: 13

Context: ...get_len]   def combine_image_text_embeddings(     image_embeddings,     inputs_embeds,     bbox,     visual_bbox,   ...

[View in documentation](modeling_udop.py_docs.md)

### `image_feature_pool_shape`

Occurrences: 9

Context: ...t_visual_bbox(image_size=224, patch_size=16):     image_feature_pool_shape = [image_size // patch_size, image_size // patch_...

[View in documentation](modeling_udop.py_docs.md)

### `image_size`

Occurrences: 23

Context: ...[torch.FloatTensor]] = None   def get_visual_bbox(image_size=224, patch_size=16):     image_feature_pool_shape...

[View in documentation](modeling_udop.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...utput,     Seq2SeqModelOutput, )  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_udop.py_docs.md)

### `initializer_factor`

Occurrences: 2

Context: ...alize the weights"""         factor = self.config.initializer_factor  # Used for testing weights initialization       ...

[View in documentation](modeling_udop.py_docs.md)

### `inner_dim`

Occurrences: 6

Context: ...  self.dropout = config.dropout_rate         self.inner_dim = self.n_heads * self.key_value_proj_dim         ...

[View in documentation](modeling_udop.py_docs.md)

### `input_ids`

Occurrences: 35

Context: ... with ProphetNet->Udop     def _shift_right(self, input_ids):         decoder_start_token_id = self.config.de...

[View in documentation](modeling_udop.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...pConfig     base_model_prefix = "transformer"     input_modalities = ["image", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_udop.py_docs.md)

### `input_shape`

Occurrences: 7

Context: ... None and torch.numel(input_ids) > 0:             input_shape = input_ids.size()             input_ids = input_...

[View in documentation](modeling_udop.py_docs.md)

### `input_tensor`

Occurrences: 5

Context: ...n_mask: Union[torch.Tensor, "BlockMask"],         input_tensor: torch.Tensor,         cache_position: torch.Tens...

[View in documentation](modeling_udop.py_docs.md)

### `input_vision_patches`

Occurrences: 2

Context: ...zip(*ind)     patch_inds[rows, cols] = False      input_vision_patches = [image_embeddings[i][patch_inds[i]] for i in ra...

[View in documentation](modeling_udop.py_docs.md)

### `inputs_embeds`

Occurrences: 37

Context: ..._image_text_embeddings(     image_embeddings,     inputs_embeds,     bbox,     visual_bbox,     attention_mask=No...

[View in documentation](modeling_udop.py_docs.md)

### `inputs_vision_patches`

Occurrences: 2

Context: ...    max_len = max_len - inputs_embeds.size(1)     inputs_vision_patches = torch.stack(         [pad_sequence(item, max_le...

[View in documentation](modeling_udop.py_docs.md)

### `invert_attention_mask`

Occurrences: 1

Context: ...           encoder_extended_attention_mask = self.invert_attention_mask(encoder_attention_mask)         else:            ...

[View in documentation](modeling_udop.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...  # For SDPA, when possible, we will rely on its `is_causal` argument instead of its `attn_mask` argument, in...

[View in documentation](modeling_udop.py_docs.md)

### `is_compileable`

Occurrences: 1

Context: ...         using_compilable_cache = past_key_values.is_compileable if past_key_values is not None else False        ...

[View in documentation](modeling_udop.py_docs.md)

### `is_cross_attention`

Occurrences: 6

Context: ...s a cross-attention layer for the decoder         is_cross_attention = key_value_states is not None          query_sta...

[View in documentation](modeling_udop.py_docs.md)

### `is_decoder`

Occurrences: 28

Context: ...e,     ):         super().__init__()         self.is_decoder = config.is_decoder         self.has_relative_att...

[View in documentation](modeling_udop.py_docs.md)

### `is_encoder_decoder`

Occurrences: 3

Context: ...  self-attention blocks and optionally if `config.is_encoder_decoder=True` in the cross-attention blocks)         that...

[View in documentation](modeling_udop.py_docs.md)

### `is_gated_act`

Occurrences: 1

Context: ...ig):         super().__init__()         if config.is_gated_act:             self.DenseReluDense = UdopDenseGated...

[View in documentation](modeling_udop.py_docs.md)

### `is_prefix`

Occurrences: 2

Context: ...ption that prefix bboxes are negative             is_prefix = bbox[:, :, 1] < 0             num_prefix = is_p...

[View in documentation](modeling_udop.py_docs.md)

### `is_small`

Occurrences: 2

Context: ...ions         max_exact = num_buckets // 2         is_small = relative_position < max_exact          # The ot...

[View in documentation](modeling_udop.py_docs.md)

### `is_torch_flex_attn_available`

Occurrences: 2

Context: ...import (     ModelOutput,     auto_docstring,     is_torch_flex_attn_available,     is_torchdynamo_compiling, )   if is_torch_fl...

[View in documentation](modeling_udop.py_docs.md)

### `is_torchdynamo_compiling`

Occurrences: 2

Context: ..._docstring,     is_torch_flex_attn_available,     is_torchdynamo_compiling, )   if is_torch_flex_attn_available():     from ...

[View in documentation](modeling_udop.py_docs.md)

### `is_training`

Occurrences: 1

Context: ...y_values_length=past_seen_tokens,                 is_training=self.training,             ):                 ret...

[View in documentation](modeling_udop.py_docs.md)

### `is_updated`

Occurrences: 5

Context: ... used. Otherwise we'll get `DynamicCache`         is_updated = False         if isinstance(past_key_values, En...

[View in documentation](modeling_udop.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ... self.proj = nn.Conv2d(num_channels, hidden_size, kernel_size=patch_size, stride=patch_size)      def forward(s...

[View in documentation](modeling_udop.py_docs.md)

### `key_length`

Occurrences: 12

Context: ...buckets      def compute_bias(self, query_length, key_length, device=None, cache_position=None):         """Co...

[View in documentation](modeling_udop.py_docs.md)

### `key_states`

Occurrences: 10

Context: ...        # reuse k,v, cross_attentions             key_states = curr_past_key_values.layers[self.layer_idx].key...

[View in documentation](modeling_udop.py_docs.md)

### `key_value_length`

Occurrences: 4

Context: ...l 4D mask of shape `(batch_size, 1, query_length, key_value_length)` from a 2D mask of shape         `(batch_size, k...

[View in documentation](modeling_udop.py_docs.md)

### `key_value_proj_dim`

Occurrences: 8

Context: ...        d_model = self.config.d_model             key_value_proj_dim = self.config.d_kv             n_heads = self.con...

[View in documentation](modeling_udop.py_docs.md)

### `key_value_states`

Occurrences: 10

Context: ...        hidden_states,         mask=None,         key_value_states=None,         position_bias=None,         past_ke...

[View in documentation](modeling_udop.py_docs.md)

### `kv_cache`

Occurrences: 1

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidden-states (k...

[View in documentation](modeling_udop.py_docs.md)

### `last_hidden_state`

Occurrences: 9

Context: ...utputWithAttentionMask(ModelOutput):     r"""     last_hidden_state (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_udop.py_docs.md)

### `last_hidden_states`

Occurrences: 3

Context: ... decoder_input_ids=decoder_input_ids)         >>> last_hidden_states = outputs.last_hidden_state         >>> list(last...

[View in documentation](modeling_udop.py_docs.md)

### `layer_idx`

Occurrences: 23

Context: ...       has_relative_attention_bias=False,         layer_idx: Optional[int] = None,     ):         super().__i...

[View in documentation](modeling_udop.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...tes = self.dropout(hidden_states)          for i, layer_module in enumerate(self.block):             if output_h...

[View in documentation](modeling_udop.py_docs.md)

### `layer_norm`

Occurrences: 7

Context: ...rward(self, hidden_states):         # Udop uses a layer_norm which only scales and doesn't shift, which is als...

[View in documentation](modeling_udop.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 4

Context: ...r_norm = UdopLayerNorm(config.d_model, eps=config.layer_norm_epsilon)         self.dropout = nn.Dropout(config.dropout...

[View in documentation](modeling_udop.py_docs.md)

### `layer_output`

Occurrences: 2

Context: ... cache_position=cache_position,         )         layer_output = hidden_states + self.dropout(attention_output[0...

[View in documentation](modeling_udop.py_docs.md)

### `layer_outputs`

Occurrences: 7

Context: ...all_hidden_states + (hidden_states,)              layer_outputs = layer_module(                 hidden_states,   ...

[View in documentation](modeling_udop.py_docs.md)

### `left_position_embeddings`

Occurrences: 2

Context: ...f.max_2d_position_embeddings - 1)).long()         left_position_embeddings = self.x_position_embeddings(bbox[:, :, 0])      ...

[View in documentation](modeling_udop.py_docs.md)

### `lm_head`

Occurrences: 5

Context: ...ionalGeneration):             if hasattr(module, "lm_head") and not self.config.tie_word_embeddings:       ...

[View in documentation](modeling_udop.py_docs.md)

### `lm_logits`

Occurrences: 5

Context: ...nce_output * (self.config.d_model**-0.5)          lm_logits = self.lm_head(sequence_output)          loss = N...

[View in documentation](modeling_udop.py_docs.md)

### `load_dataset`

Occurrences: 6

Context: ...essor, AutoModel         >>> from datasets import load_dataset         >>> import torch          >>> # load mode...

[View in documentation](modeling_udop.py_docs.md)

### `logging`

Occurrences: 2

Context: ...PyTorch UDOP model."""  import collections import logging import math import random from abc import ABC, ab...

[View in documentation](modeling_udop.py_docs.md)

### `loss_fct`

Occurrences: 2

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss(ignore_index=-100)            ...

[View in documentation](modeling_udop.py_docs.md)

### `lower_position_embeddings`

Occurrences: 2

Context: ...self.x_position_embeddings(bbox[:, :, 2])         lower_position_embeddings = self.y_position_embeddings(bbox[:, :, 3])      ...

[View in documentation](modeling_udop.py_docs.md)

### `make_flex_block_causal_mask`

Occurrences: 2

Context: ...k      from ...integrations.flex_attention import make_flex_block_causal_mask   logger = logging.getLogger(__name__)   @datacla...

[View in documentation](modeling_udop.py_docs.md)

### `mask_length`

Occurrences: 4

Context: ...ntiguous memory for in-place edit                 mask_length = attention_mask.shape[-1]                 paddin...

[View in documentation](modeling_udop.py_docs.md)

### `mask_seq_length`

Occurrences: 2

Context: ...e calculated via length of past cache             mask_seq_length = past_key_values_length + seq_length            ...

[View in documentation](modeling_udop.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...mask_length] = causal_mask[:, :, :, :mask_length].masked_fill(                     padding_mask, min_dtype     ...

[View in documentation](modeling_udop.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...abels by `pad_token_id`         shifted_input_ids.masked_fill_(shifted_input_ids == -100, pad_token_id)         ...

[View in documentation](modeling_udop.py_docs.md)

### `math`

Occurrences: 2

Context: ...del."""  import collections import logging import math import random from abc import ABC, abstractmethod...

[View in documentation](modeling_udop.py_docs.md)

### `max_distance`

Occurrences: 22

Context: ...ive_position, bidirectional=True, num_buckets=32, max_distance=128):         """         Adapted from Mesh Tenso...

[View in documentation](modeling_udop.py_docs.md)

### `max_exact`

Occurrences: 6

Context: ...ets are for exact increments in positions         max_exact = num_buckets // 2         is_small = relative_po...

[View in documentation](modeling_udop.py_docs.md)

### `max_len`

Occurrences: 8

Context: ...     attention_mask=None,     num_patches=14,     max_len=0,     image_size=224,     patch_size=16, ):     ...

[View in documentation](modeling_udop.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...nfig.is_decoder         self._max_length = config.max_length         self.num_layers = config.num_layers      ...

[View in documentation](modeling_udop.py_docs.md)

### `memory_position`

Occurrences: 5

Context: ...tion. The relative position is defined as         memory_position - query_position, i.e. the distance in tokens fro...

[View in documentation](modeling_udop.py_docs.md)

### `mesh_tensorflow`

Occurrences: 1

Context: ...esh/blob/0cb87fe07da627bf0b7e60475d59f95ed6b5be3d/mesh_tensorflow/transformer/transformer_layers.py#L593          T...

[View in documentation](modeling_udop.py_docs.md)

### `min_dtype`

Occurrences: 5

Context: ...hub.com/pytorch/pytorch/issues/110213             min_dtype = torch.finfo(dtype).min             causal_mask ...

[View in documentation](modeling_udop.py_docs.md)

### `model_num_heads`

Occurrences: 3

Context: ...  bias_type = bias_kwargs.pop("type")             model_num_heads = config.num_heads if hasattr(config, "num_heads"...

[View in documentation](modeling_udop.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_la...

[View in documentation](modeling_udop.py_docs.md)

### `modeling_gptj`

Occurrences: 2

Context: ...    )      # Copied from transformers.models.gptj.modeling_gptj.GPTJModel._update_causal_mask     def _update_cau...

[View in documentation](modeling_udop.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ..._mask_utils import AttentionMaskConverter from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_udop.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ... transformers import UdopConfig from transformers.modeling_outputs import (     Seq2SeqLMOutput,     Seq2SeqModelOut...

[View in documentation](modeling_udop.py_docs.md)

### `modeling_prophetnet`

Occurrences: 1

Context: ...     # Copied from transformers.models.prophetnet.modeling_prophetnet.ProphetNetPreTrainedModel._shift_right with Proph...

[View in documentation](modeling_udop.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_utils import PreTrainedModel from ...utils import (    ...

[View in documentation](modeling_udop.py_docs.md)

### `n_heads`

Occurrences: 10

Context: ...key_value_proj_dim = self.config.d_kv             n_heads = self.config.num_heads             init.normal_(...

[View in documentation](modeling_udop.py_docs.md)

### `new_bias`

Occurrences: 4

Context: ...f self.expand and self.prefix_bucket:             new_bias = nn.Embedding(self.relative_attention_num_bucket...

[View in documentation](modeling_udop.py_docs.md)

### `new_embeddings`

Occurrences: 13

Context: ....embed_tokens      def set_input_embeddings(self, new_embeddings):         self.embed_tokens = new_embeddings     ...

[View in documentation](modeling_udop.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ...o the right         shifted_input_ids = input_ids.new_zeros(input_ids.shape)         shifted_input_ids[..., 1...

[View in documentation](modeling_udop.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...se     _keep_in_fp32_modules = ["wo"]      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_udop.py_docs.md)

### `normed_hidden_states`

Occurrences: 4

Context: ...alse,         cache_position=None,     ):         normed_hidden_states = self.layer_norm(hidden_states)         attentio...

[View in documentation](modeling_udop.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...heads if hasattr(config, "num_heads") else config.num_attention_heads             if "num_heads" in bias_kwargs:       ...

[View in documentation](modeling_udop.py_docs.md)

### `num_buckets`

Occurrences: 10

Context: ...ion_bucket(relative_position, bidirectional=True, num_buckets=32, max_distance=128):         """         Adapte...

[View in documentation](modeling_udop.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...ze = config.image_size, config.patch_size         num_channels, hidden_size = config.num_channels, config.hidden...

[View in documentation](modeling_udop.py_docs.md)

### `num_decoder_layers`

Occurrences: 2

Context: ...= True         decoder_config.num_layers = config.num_decoder_layers         self.decoder = UdopStack(decoder_config) ...

[View in documentation](modeling_udop.py_docs.md)

### `num_heads`

Occurrences: 18

Context: ...nsor` (one for each layer) of shape `(batch_size, num_heads, sequence_length,         sequence_length)`. Atte...

[View in documentation](modeling_udop.py_docs.md)

### `num_layers`

Occurrences: 5

Context: ...self._max_length = config.max_length         self.num_layers = config.num_layers          self.block = nn.Modu...

[View in documentation](modeling_udop.py_docs.md)

### `num_patches`

Occurrences: 7

Context: ...ox,     visual_bbox,     attention_mask=None,     num_patches=14,     max_len=0,     image_size=224,     patch_...

[View in documentation](modeling_udop.py_docs.md)

### `num_prefix`

Occurrences: 2

Context: ...        is_prefix = bbox[:, :, 1] < 0             num_prefix = is_prefix.sum(-1)             for idx, num_pref...

[View in documentation](modeling_udop.py_docs.md)

### `num_prefix_row`

Occurrences: 5

Context: ...m_prefix = is_prefix.sum(-1)             for idx, num_prefix_row in enumerate(num_prefix.cpu().numpy()):          ...

[View in documentation](modeling_udop.py_docs.md)

### `ocr_points`

Occurrences: 6

Context: ...e_length - 1)         * sequence_length     )     ocr_points = ocr_points_x + ocr_points_y     # make sure bou...

[View in documentation](modeling_udop.py_docs.md)

### `ocr_points_x`

Occurrences: 2

Context: ...k.     """      sequence_length = num_patches     ocr_points_x = torch.clip(         torch.floor((bbox[:, :, 0] ...

[View in documentation](modeling_udop.py_docs.md)

### `ocr_points_y`

Occurrences: 2

Context: ..._length).long(), 0, sequence_length - 1     )     ocr_points_y = (         torch.clip(torch.floor((bbox[:, :, 1]...

[View in documentation](modeling_udop.py_docs.md)

### `output_attentions`

Occurrences: 49

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_attentions=True` is passed or when `config.output_attentions...

[View in documentation](modeling_udop.py_docs.md)

### `output_hidden_states`

Occurrences: 27

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_hidden_states=True` is passed or when `config.output_hidden_sta...

[View in documentation](modeling_udop.py_docs.md)

### `pad_sequence`

Occurrences: 4

Context: ...t.view(-1, 4)      return visual_bbox_input   def pad_sequence(seq, target_len, pad_value=0):     if isinstance(...

[View in documentation](modeling_udop.py_docs.md)

### `pad_token_id`

Occurrences: 10

Context: ...n_id = self.config.decoder_start_token_id         pad_token_id = self.config.pad_token_id          assert decode...

[View in documentation](modeling_udop.py_docs.md)

### `pad_value`

Occurrences: 2

Context: ...al_bbox_input   def pad_sequence(seq, target_len, pad_value=0):     if isinstance(seq, torch.Tensor):        ...

[View in documentation](modeling_udop.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...call, so it looses the flag             if module.padding_idx is not None and not getattr(module.weight, "_is_h...

[View in documentation](modeling_udop.py_docs.md)

### `padding_mask`

Occurrences: 4

Context: ...length = attention_mask.shape[-1]                 padding_mask = causal_mask[:, :, :, :mask_length] + attention_...

[View in documentation](modeling_udop.py_docs.md)

### `past_key_values`

Occurrences: 60

Context: ...at the output of the last layer of the model. If `past_key_values` is used only         the last hidden-state of th...

[View in documentation](modeling_udop.py_docs.md)

### `past_key_values_length`

Occurrences: 5

Context: ...place             past_key_values = None          past_key_values_length = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_udop.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...il         # to infer the attention mask.         past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_udop.py_docs.md)

### `patch_embed`

Occurrences: 9

Context: ...t",         "encoder.embed_patches.proj.weight": "patch_embed.proj.weight",  # TODO tie weights for patch embed...

[View in documentation](modeling_udop.py_docs.md)

### `patch_inds`

Occurrences: 6

Context: ...     inputs_embeds += repeated_vision_embeds      patch_inds = torch.full_like(image_embeddings[:, :, 0], True...

[View in documentation](modeling_udop.py_docs.md)

### `patch_sequence_length`

Occurrences: 9

Context: ...e that `sequence_length = token_sequence_length + patch_sequence_length + 1` where `1` is for [CLS]             token. Se...

[View in documentation](modeling_udop.py_docs.md)

### `patch_size`

Occurrences: 21

Context: ...or]] = None   def get_visual_bbox(image_size=224, patch_size=16):     image_feature_pool_shape = [image_size /...

[View in documentation](modeling_udop.py_docs.md)

### `pixel_values`

Occurrences: 18

Context: ...h_size, stride=patch_size)      def forward(self, pixel_values):         batch_size, num_channels, height, width...

[View in documentation](modeling_udop.py_docs.md)

### `position_bias`

Occurrences: 29

Context: ...mask=None,         key_value_states=None,         position_bias=None,         past_key_values=None,         query...

[View in documentation](modeling_udop.py_docs.md)

### `position_bias_masked`

Occurrences: 2

Context: ...ition_bias = position_bias + causal_mask          position_bias_masked = position_bias         scores += position_bias_m...

[View in documentation](modeling_udop.py_docs.md)

### `post_init`

Occurrences: 4

Context: ...as = self._get_relative_bias(config)         self.post_init()      @staticmethod     def _get_relative_bias(c...

[View in documentation](modeling_udop.py_docs.md)

### `predicted_ids`

Occurrences: 2

Context: ...      >>> # autoregressive generation         >>> predicted_ids = model.generate(**encoding)         >>> print(pr...

[View in documentation](modeling_udop.py_docs.md)

### `prefix_bucket`

Occurrences: 8

Context: ...ing pretrained model with subsequent additions of prefix_bucket.     """      def __init__(         self,        ...

[View in documentation](modeling_udop.py_docs.md)

### `prepare_input`

Occurrences: 5

Context: ...ead, self.num_heads)      @abstractmethod     def prepare_input(         self,         attention_mask: Optional[T...

[View in documentation](modeling_udop.py_docs.md)

### `query_length`

Occurrences: 15

Context: ...turn relative_buckets      def compute_bias(self, query_length, key_length, device=None, cache_position=None):  ...

[View in documentation](modeling_udop.py_docs.md)

### `query_position`

Occurrences: 1

Context: ... position is defined as         memory_position - query_position, i.e. the distance in tokens from the attending p...

[View in documentation](modeling_udop.py_docs.md)

### `query_states`

Occurrences: 5

Context: ...attention = key_value_states is not None          query_states = self.q(hidden_states)         query_states = qu...

[View in documentation](modeling_udop.py_docs.md)

### `random`

Occurrences: 3

Context: ...ort collections import logging import math import random from abc import ABC, abstractmethod from collecti...

[View in documentation](modeling_udop.py_docs.md)

### `real_seq_length`

Occurrences: 2

Context: ...eal length of queries (aka with past)             real_seq_length = query_length if query_length is not None else c...

[View in documentation](modeling_udop.py_docs.md)

### `relative_attention_bias`

Occurrences: 15

Context: ...lf.config.d_model             init.normal_(module.relative_attention_bias.weight, mean=0.0, std=factor * ((d_model) ** -0.5...

[View in documentation](modeling_udop.py_docs.md)

### `relative_attention_max_distance`

Occurrences: 3

Context: ...onfig.relative_attention_num_buckets         self.relative_attention_max_distance = config.relative_attention_max_distance         ...

[View in documentation](modeling_udop.py_docs.md)

### `relative_attention_num_buckets`

Occurrences: 15

Context: ...n_bias = has_relative_attention_bias         self.relative_attention_num_buckets = config.relative_attention_num_buckets         s...

[View in documentation](modeling_udop.py_docs.md)

### `relative_bias`

Occurrences: 5

Context: ...t weights from encoder position bias         self.relative_bias = self._get_relative_bias(config)         self.po...

[View in documentation](modeling_udop.py_docs.md)

### `relative_bias_args`

Occurrences: 2

Context: ...   """     bias_list = []     if hasattr(config, "relative_bias_args"):         for bias_kwargs_org in config.relative...

[View in documentation](modeling_udop.py_docs.md)

### `relative_bias_list`

Occurrences: 2

Context: ...onfig) -> RelativePositionBiasAggregated:         relative_bias_list = create_relative_bias(config)         return Rel...

[View in documentation](modeling_udop.py_docs.md)

### `relative_buckets`

Occurrences: 4

Context: ...in the range [0, num_buckets)         """         relative_buckets = 0         if bidirectional:             num_buc...

[View in documentation](modeling_udop.py_docs.md)

### `relative_position`

Occurrences: 24

Context: ...  @staticmethod     def _relative_position_bucket(relative_position, bidirectional=True, num_buckets=32, max_distance...

[View in documentation](modeling_udop.py_docs.md)

### `relative_position_bucket`

Occurrences: 2

Context: ...ition  # shape (query_length, key_length)         relative_position_bucket = self._relative_position_bucket(             rel...

[View in documentation](modeling_udop.py_docs.md)

### `relative_position_if_large`

Occurrences: 5

Context: ...gger bins in positions up to max_distance         relative_position_if_large = max_exact + (             torch.log(relative_po...

[View in documentation](modeling_udop.py_docs.md)

### `relative_positions`

Occurrences: 1

Context: ...e_position and larger buckets for larger absolute relative_positions. All relative         positions >=max_distance ma...

[View in documentation](modeling_udop.py_docs.md)

### `repeated_vision_embeds`

Occurrences: 3

Context: ...box.mean(-1) == 0.0) | (bbox.mean(-1) == 1.0)     repeated_vision_embeds = torch.gather(         image_embeddings, 1, ocr_...

[View in documentation](modeling_udop.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ... self.training:                     position_bias.requires_grad = True             else:                 position...

[View in documentation](modeling_udop.py_docs.md)

### `return_dict`

Occurrences: 32

Context: ...e=False,         output_attentions=False,         return_dict=True,         cache_position=None,     ):        ...

[View in documentation](modeling_udop.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...>>> inputs = processor(image, words, boxes=boxes, return_tensors="pt")          >>> decoder_input_ids = torch.tens...

[View in documentation](modeling_udop.py_docs.md)

### `right_position_embeddings`

Occurrences: 2

Context: ...self.y_position_embeddings(bbox[:, :, 1])         right_position_embeddings = self.x_position_embeddings(bbox[:, :, 2])      ...

[View in documentation](modeling_udop.py_docs.md)

### `rp_bucket`

Occurrences: 9

Context: ... self.prepare_input(attention_mask, bbox)         rp_bucket: Tensor = get_relative_position_bucket(          ...

[View in documentation](modeling_udop.py_docs.md)

### `scaled_dot_product_attention`

Occurrences: 1

Context: ...      # using left padding. This is required by F.scaled_dot_product_attention memory-efficient attention path.             # De...

[View in documentation](modeling_udop.py_docs.md)

### `scaling_factor`

Occurrences: 17

Context: ...ance(tok1, tok2) == distance(tok2, tok1).         scaling_factor (`int`, *optional*, defaults to 1):             D...

[View in documentation](modeling_udop.py_docs.md)

### `self_attention_cache`

Occurrences: 2

Context: ...           curr_past_key_values = past_key_values.self_attention_cache         else:             curr_past_key_values = ...

[View in documentation](modeling_udop.py_docs.md)

### `self_attention_outputs`

Occurrences: 3

Context: ...True,         cache_position=None,     ):         self_attention_outputs = self.layer[0](             hidden_states,      ...

[View in documentation](modeling_udop.py_docs.md)

### `seq_length`

Occurrences: 9

Context: ...tes).         """         # Input is (batch_size, seq_length, dim)         # Mask is (batch_size, 1, 1, key_le...

[View in documentation](modeling_udop.py_docs.md)

### `sequence_length`

Occurrences: 25

Context: ...state (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):         Sequence of hidden-state...

[View in documentation](modeling_udop.py_docs.md)

### `sequence_output`

Occurrences: 4

Context: ...cache_position=cache_position,         )          sequence_output = decoder_outputs[0]          if self.config.tie_...

[View in documentation](modeling_udop.py_docs.md)

### `set_input_embeddings`

Occurrences: 9

Context: ...(self):         return self.embed_tokens      def set_input_embeddings(self, new_embeddings):         self.embed_tokens ...

[View in documentation](modeling_udop.py_docs.md)

### `shifted_input_ids`

Occurrences: 8

Context: ...   )          # shift inputs to the right         shifted_input_ids = input_ids.new_zeros(input_ids.shape)         sh...

[View in documentation](modeling_udop.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...  >>> print(processor.batch_decode(predicted_ids, skip_special_tokens=True)[0])         9/30/92         ```"""         ...

[View in documentation](modeling_udop.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...mer"     input_modalities = ["image", "text"]     supports_gradient_checkpointing = True      _can_compile_fullgraph = False     _k...

[View in documentation](modeling_udop.py_docs.md)

### `target_len`

Occurrences: 3

Context: ... return visual_bbox_input   def pad_sequence(seq, target_len, pad_value=0):     if isinstance(seq, torch.Tenso...

[View in documentation](modeling_udop.py_docs.md)

### `target_length`

Occurrences: 8

Context: ...1]         if using_compilable_cache:             target_length = past_key_values.get_max_cache_shape()         e...

[View in documentation](modeling_udop.py_docs.md)

### `target_seg`

Occurrences: 2

Context: ...ulate means     bbox = bbox.to(torch.float64)     target_seg = (bbox.mean(-1) == 0.0) | (bbox.mean(-1) == 1.0)...

[View in documentation](modeling_udop.py_docs.md)

### `target_sequence_length`

Occurrences: 4

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, target_sequence_length)`, *optional*):             Indices of decoder in...

[View in documentation](modeling_udop.py_docs.md)

### `text_pair`

Occurrences: 1

Context: ...        >>> encoding = processor(image, question, text_pair=words, boxes=boxes, return_tensors="pt")         ...

[View in documentation](modeling_udop.py_docs.md)

### `tie_encoder_decoder`

Occurrences: 2

Context: ...r_config.use_cache = False         encoder_config.tie_encoder_decoder = False         self.encoder = UdopStack(encoder_...

[View in documentation](modeling_udop.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...if hasattr(module, "lm_head") and not self.config.tie_word_embeddings:                 init.normal_(module.lm_head.weig...

[View in documentation](modeling_udop.py_docs.md)

### `token_sequence_length`

Occurrences: 3

Context: ...corner.              Note that `sequence_length = token_sequence_length + patch_sequence_length + 1` where `1` is for [CL...

[View in documentation](modeling_udop.py_docs.md)

### `torch`

Occurrences: 136

Context: ...s from typing import Any, Optional, Union  import torch from torch import Tensor, nn from torch.nn import...

[View in documentation](modeling_udop.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ...n  import torch from torch import Tensor, nn from torch.nn import CrossEntropyLoss  from transformers import...

[View in documentation](modeling_udop.py_docs.md)

### `torch.nn.attention.flex_attention`

Occurrences: 1

Context: ..., )   if is_torch_flex_attn_available():     from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_a...

[View in documentation](modeling_udop.py_docs.md)

### `transformer_layers`

Occurrences: 1

Context: ...e60475d59f95ed6b5be3d/mesh_tensorflow/transformer/transformer_layers.py#L593          Translate relative position to a...

[View in documentation](modeling_udop.py_docs.md)

### `transformers`

Occurrences: 18

Context: ...r, nn from torch.nn import CrossEntropyLoss  from transformers import UdopConfig from transformers.modeling_outp...

[View in documentation](modeling_udop.py_docs.md)

### `transformers.modeling_outputs`

Occurrences: 1

Context: ...opyLoss  from transformers import UdopConfig from transformers.modeling_outputs import (     Seq2SeqLMOutput,     Seq2SeqModelOut...

[View in documentation](modeling_udop.py_docs.md)

### `transformers.models.gptj.modeling_gptj.GPTJModel._prepare_4d_causal_attention_mask_with_cache_position`

Occurrences: 1

Context: ... causal_mask      @staticmethod     # Copied from transformers.models.gptj.modeling_gptj.GPTJModel._prepare_4d_causal_attention_mask_with_cache_position     def _prepare_4d_causal_attention_mask_with_ca...

[View in documentation](modeling_udop.py_docs.md)

### `transformers.models.gptj.modeling_gptj.GPTJModel._update_causal_mask`

Occurrences: 1

Context: ...ll_cross_attentions,         )      # Copied from transformers.models.gptj.modeling_gptj.GPTJModel._update_causal_mask     def _update_causal_mask(         self,       ...

[View in documentation](modeling_udop.py_docs.md)

### `transformers.models.prophetnet.modeling_prophetnet.ProphetNetPreTrainedModel._shift_right`

Occurrences: 1

Context: ...=factor * ((d_model) ** -0.5))      # Copied from transformers.models.prophetnet.modeling_prophetnet.ProphetNetPreTrainedModel._shift_right with ProphetNet->Udop     def _shift_right(self, ...

[View in documentation](modeling_udop.py_docs.md)

### `transformers.models.t5.modeling_t5.T5Attention`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.t5.modeling_t5.T5Attention with T5->Udop class UdopAttention(nn.Module):    ...

[View in documentation](modeling_udop.py_docs.md)

### `transformers.models.t5.modeling_t5.T5Block`

Occurrences: 1

Context: ...utput them         return outputs   # Copied from transformers.models.t5.modeling_t5.T5Block with T5->Udop class UdopBlock(GradientCheckpointi...

[View in documentation](modeling_udop.py_docs.md)

### `transformers.models.t5.modeling_t5.T5DenseActDense`

Occurrences: 1

Context: ...eturn self.weight * hidden_states   # Copied from transformers.models.t5.modeling_t5.T5DenseActDense with T5->Udop class UdopDenseActDense(nn.Module):...

[View in documentation](modeling_udop.py_docs.md)

### `transformers.models.t5.modeling_t5.T5DenseGatedActDense`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.t5.modeling_t5.T5DenseGatedActDense with T5->Udop class UdopDenseGatedActDense(nn.Mod...

[View in documentation](modeling_udop.py_docs.md)

### `transformers.models.t5.modeling_t5.T5LayerCrossAttention`

Occurrences: 1

Context: ...utput them         return outputs   # Copied from transformers.models.t5.modeling_t5.T5LayerCrossAttention with T5->Udop class UdopLayerCrossAttention(nn.Mo...

[View in documentation](modeling_udop.py_docs.md)

### `transformers.models.t5.modeling_t5.T5LayerFF`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.t5.modeling_t5.T5LayerFF with T5->Udop class UdopLayerFF(nn.Module):     d...

[View in documentation](modeling_udop.py_docs.md)

### `transformers.models.t5.modeling_t5.T5LayerNorm`

Occurrences: 1

Context: ...         return shifted_input_ids   # Copied from transformers.models.t5.modeling_t5.T5LayerNorm with T5->Udop class UdopLayerNorm(nn.Module):    ...

[View in documentation](modeling_udop.py_docs.md)

### `transformers.models.t5.modeling_t5.T5LayerSelfAttention`

Occurrences: 1

Context: ..._weights,)         return outputs   # Copied from transformers.models.t5.modeling_t5.T5LayerSelfAttention with T5->Udop class UdopLayerSelfAttention(nn.Mod...

[View in documentation](modeling_udop.py_docs.md)

### `trunc_normal_`

Occurrences: 1

Context: ...f isinstance(module, nn.Conv2d):             init.trunc_normal_(module.weight, mean=0.0, std=factor)             ...

[View in documentation](modeling_udop.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...s = nn.functional.softmax(scores.float(), dim=-1).type_as(scores)         attn_weights = nn.functional.drop...

[View in documentation](modeling_udop.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t deepcopy from dataclasses import dataclass from typing import Any, Optional, Union  import torch from to...

[View in documentation](modeling_udop.py_docs.md)

### `upper_position_embeddings`

Occurrences: 2

Context: ...self.x_position_embeddings(bbox[:, :, 0])         upper_position_embeddings = self.y_position_embeddings(bbox[:, :, 1])      ...

[View in documentation](modeling_udop.py_docs.md)

### `use_cache`

Occurrences: 41

Context: ...t_key_values (`Cache`, *optional*, returned when `use_cache=True` is passed or when `config.use_cache=True`):...

[View in documentation](modeling_udop.py_docs.md)

### `use_return_dict`

Occurrences: 4

Context: ..._dict if return_dict is not None else self.config.use_return_dict          # input embeddings processing          i...

[View in documentation](modeling_udop.py_docs.md)

### `using_compilable_cache`

Occurrences: 3

Context: ...h() if past_key_values is not None else 0         using_compilable_cache = past_key_values.is_compileable if past_key_valu...

[View in documentation](modeling_udop.py_docs.md)

### `value_states`

Occurrences: 9

Context: ... generated id, we can subsequently re-use all key/value_states from cache                 curr_past_key_values =...

[View in documentation](modeling_udop.py_docs.md)

### `variance_epsilon`

Occurrences: 2

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modeling_udop.py_docs.md)

### `vertical_position`

Occurrences: 2

Context: ...      # get y positions of middle of bbox         vertical_position: Tensor = bbox[:, :, [1, 3]].mean(dim=-1)        ...

[View in documentation](modeling_udop.py_docs.md)

### `visual_attention_mask`

Occurrences: 4

Context: ...nds))]     if attention_mask is not None:         visual_attention_mask = [torch.tensor([1] * len(item)).to(attention_mas...

[View in documentation](modeling_udop.py_docs.md)

### `visual_bbox`

Occurrences: 27

Context: ...mage_embeddings,     inputs_embeds,     bbox,     visual_bbox,     attention_mask=None,     num_patches=14,    ...

[View in documentation](modeling_udop.py_docs.md)

### `visual_bbox_input`

Occurrences: 4

Context: ...visual_bbox_y /= image_feature_pool_shape[0]      visual_bbox_input = torch.stack(         [             visual_bbox_...

[View in documentation](modeling_udop.py_docs.md)

### `visual_bbox_x`

Occurrences: 4

Context: ...size // patch_size, image_size // patch_size]     visual_bbox_x = torch.arange(0, 1.0 * (image_feature_pool_shape...

[View in documentation](modeling_udop.py_docs.md)

### `visual_bbox_y`

Occurrences: 4

Context: ...visual_bbox_x /= image_feature_pool_shape[1]      visual_bbox_y = torch.arange(0, 1.0 * (image_feature_pool_shape...

[View in documentation](modeling_udop.py_docs.md)

### `vocab_size`

Occurrences: 7

Context: ...s         self.embed_tokens = nn.Embedding(config.vocab_size, config.d_model)         self.embed_patches = Udo...

[View in documentation](modeling_udop.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...x is None and self.is_decoder:             logger.warning_once(                 f"Instantiating a decoder {self....

[View in documentation](modeling_udop.py_docs.md)

### `x_position_embeddings`

Occurrences: 3

Context: ...ddings = max_2d_position_embeddings          self.x_position_embeddings = nn.Embedding(max_2d_position_embeddings, hidden...

[View in documentation](modeling_udop.py_docs.md)

### `y_position_embeddings`

Occurrences: 3

Context: ...2d_position_embeddings, hidden_size)         self.y_position_embeddings = nn.Embedding(max_2d_position_embeddings, hidden...

[View in documentation](modeling_udop.py_docs.md)

### `zeros_like`

Occurrences: 5

Context: ...stack(         [pad_sequence(item, max_len, torch.zeros_like(image_embeddings[0, 0])) for item in input_vision...

[View in documentation](modeling_udop.py_docs.md)

