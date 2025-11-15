# Keywords: modeling_deepseek_vl_hybrid.py

**File**: `src/transformers/models/deepseek_vl_hybrid/modeling_deepseek_vl_hybrid.py`
**Keywords extracted**: 143

---

## Keyword Index

### `AutoImageProcessor`

Occurrences: 1

Context: ...ges. Pixel values can be obtained using         [`AutoImageProcessor`]. """   @auto_docstring class DeepseekVLHybridMo...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `AutoModel`

Occurrences: 4

Context: ...to_docstring, can_return_tuple from ..auto import AutoModel from .configuration_deepseek_vl_hybrid import Dee...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `Cache`

Occurrences: 9

Context: ...initialization as init from ...cache_utils import Cache from ...generation import GenerationMixin from .....

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `DeepseekVLHybridAligner`

Occurrences: 2

Context: ...f.conv2(features)         return features   class DeepseekVLHybridAligner(nn.Module):     def __init__(self, config: Deepse...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `DeepseekVLHybridBaseModelOutputWithPast`

Occurrences: 2

Context: ...to speed up sequential decoding).     """ ) class DeepseekVLHybridBaseModelOutputWithPast(ModelOutput):     r"""     last_hidden_state (`to...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `DeepseekVLHybridCausalLMOutputWithPast`

Occurrences: 2

Context: ...odel (or autoregressive) outputs.     """ ) class DeepseekVLHybridCausalLMOutputWithPast(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `DeepseekVLHybridConfig`

Occurrences: 4

Context: ...del from .configuration_deepseek_vl_hybrid import DeepseekVLHybridConfig   @dataclass @auto_docstring(     custom_intro=""...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `DeepseekVLHybridForConditionalGeneration`

Occurrences: 2

Context: ... output.shape[-1])          return output   class DeepseekVLHybridForConditionalGeneration(DeepseekVLHybridPreTrainedModel, GenerationMixin)...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `DeepseekVLHybridLayerNorm`

Occurrences: 4

Context: ...Optional[tuple[torch.FloatTensor]] = None   class DeepseekVLHybridLayerNorm(nn.LayerNorm):     r"""LayerNorm that supports tw...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `DeepseekVLHybridModel`

Occurrences: 4

Context: ...ros_(module.bias)         elif isinstance(module, DeepseekVLHybridModel):             init.zeros_(module.high_res_vision_...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `DeepseekVLHybridPreTrainedModel`

Occurrences: 4

Context: ...         return encodings   @auto_docstring class DeepseekVLHybridPreTrainedModel(PreTrainedModel):     config: DeepseekVLHybridCon...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `DeepseekVLSamVisionNeck`

Occurrences: 2

Context: ...forward(features)         return features   class DeepseekVLSamVisionNeck(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `DeepseekVLSamVisionProj`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class DeepseekVLSamVisionProj(nn.Module):     def __init__(self, config, output...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `FloatTensor`

Occurrences: 25

Context: ...elOutput):     r"""     last_hidden_state (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_s...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ache_utils import Cache from ...generation import GenerationMixin from ...modeling_outputs import ModelOutput from ...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # Copyright 2025 Deepseek AI and The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `LayerNorm`

Occurrences: 2

Context: ...sor]] = None   class DeepseekVLHybridLayerNorm(nn.LayerNorm):     r"""LayerNorm that supports two data format...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `LlamaDecoderLayer`

Occurrences: 1

Context: ...nt_checkpointing = True     _no_split_modules = ["LlamaDecoderLayer"]     _skip_keys_device_placement = ["past_key_va...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `LongTensor`

Occurrences: 9

Context: ..._placeholder_mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTensor, image_features...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `ModelOutput`

Occurrences: 3

Context: ...t GenerationMixin from ...modeling_outputs import ModelOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...nnels_last", "channels_first"]:             raise NotImplementedError(f"Unsupported data format: {data_format}")       ...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `Optional`

Occurrences: 31

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch import torch.nn as nn  from ...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ... import ModelOutput from ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...ing head (scores for each vocabulary token before SoftMax).     past_key_values (`Cache`, *optional*, retur...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from ..auto imp...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...t PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...pe[0] * image_features.shape[1]             raise ValueError(                 f"Image features and image token...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `__init__`

Occurrences: 12

Context: ..._size, channels, height, width).     """      def __init__(self, normalized_shape, *, eps=1e-6, data_format=...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ..._assignment = False      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...t_size),             mode="bilinear",             align_corners=False,         )         features = self.conv1(fe...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `attention_mask`

Occurrences: 9

Context: ...lues: Optional[torch.FloatTensor] = None,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `auto_docstring`

Occurrences: 7

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from ..auto import AutoModel fr...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...nedModel):     config: DeepseekVLHybridConfig     base_model_prefix = "model"     input_modalities = ["image", "text"...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `batch_size`

Occurrences: 13

Context: ...last_hidden_state (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):         Sequenc...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `cache_position`

Occurrences: 10

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         input...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `cache_utils`

Occurrences: 3

Context: ...n  from ... import initialization as init from ...cache_utils import Cache from ...generation import Generation...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple from ..auto import AutoModel from .configuration_...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `causal_mask`

Occurrences: 1

Context: ...skip_keys_device_placement = ["past_key_values", "causal_mask"]     _supports_flash_attn = True     _supports_s...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `channels_first`

Occurrences: 6

Context: ...orts two data formats: channels_last (default) or channels_first.     The ordering of the dimensions in the inputs...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `channels_last`

Occurrences: 4

Context: ...    r"""LayerNorm that supports two data formats: channels_last (default) or channels_first.     The ordering of ...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `configuration_deepseek_vl_hybrid`

Occurrences: 1

Context: ...n_return_tuple from ..auto import AutoModel from .configuration_deepseek_vl_hybrid import DeepseekVLHybridConfig   @dataclass @auto_...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `custom_args`

Occurrences: 2

Context: ...e_mask      @can_return_tuple     @auto_docstring(custom_args=DEEPSEEK_VL_COMMON_CUSTOM_ARGS)     def forward( ...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...kVLHybridConfig   @dataclass @auto_docstring(     custom_intro="""     Base class for DeepseekVLHybrid model's o...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `data_format`

Occurrences: 8

Context: ...def __init__(self, normalized_shape, *, eps=1e-6, data_format="channels_last", **kwargs):         super().__ini...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...tions under the License.  from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `deepseek_vl_hybrid`

Occurrences: 1

Context: ...omatically generated from src/transformers/models/deepseek_vl_hybrid/modular_deepseek_vl_hybrid.py. #               Do...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...s_keys = {"lm_head.weight": "model.language_model.embed_tokens.weight"}     output_modalities = "text"     _can_...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `expand_as`

Occurrences: 2

Context: ...ial_image_mask = special_image_mask.unsqueeze(-1).expand_as(inputs_embeds).to(inputs_embeds.device)         i...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `fan_out`

Occurrences: 1

Context: ...        init.kaiming_normal_(module.weight, mode="fan_out", nonlinearity="relu")             if module.bias...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `forward`

Occurrences: 8

Context: ...)         self.data_format = data_format      def forward(self, features: torch.Tensor) -> torch.Tensor:   ...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `from`

Occurrences: 14

Context: ...#           This file was automatically generated from src/transformers/models/deepseek_vl_hybrid/modula...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `from_config`

Occurrences: 3

Context: ...]          self.high_res_vision_model = AutoModel.from_config(config.high_res_vision_config)         self.high_...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `get_high_res_image_features`

Occurrences: 2

Context: ..._values)         high_res_vision_encodings = self.get_high_res_image_features(high_res_pixel_values)         images_embeds = se...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `get_image_features`

Occurrences: 2

Context: ...nguage_model.set_input_embeddings(value)      def get_image_features(self, pixel_values, high_res_pixel_values):      ...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `get_input_embeddings`

Occurrences: 7

Context: ...nal processing.         self.post_init()      def get_input_embeddings(self):         return self.language_model.get_inp...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `get_low_res_image_features`

Occurrences: 2

Context: ...es_pixel_values):         vision_encodings = self.get_low_res_image_features(pixel_values)         high_res_vision_encodings =...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `get_placeholder_mask`

Occurrences: 1

Context: ..._encodings)         return images_embeds      def get_placeholder_mask(         self, input_ids: torch.LongTensor, input...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `global_attn_index`

Occurrences: 2

Context: ...e // config.vision_config.patch_size         self.global_attn_index = config.high_res_vision_config.global_attn_index...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `global_attn_indexes`

Occurrences: 1

Context: ...global_attn_index = config.high_res_vision_config.global_attn_indexes[0]          self.high_res_vision_model = AutoMode...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `global_hidden_state`

Occurrences: 6

Context: ...     hidden_states = output.hidden_states         global_hidden_state = hidden_states[self.global_attn_index + 1]  # +1...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...m_config(config=config.text_config)          self.gradient_checkpointing = False         # Initialize weights and apply fi...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `hidden_size`

Occurrences: 10

Context: ...atTensor` of shape `(batch_size, sequence_length, hidden_size)`):         Sequence of hidden-states at the outp...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `hidden_states`

Occurrences: 23

Context: ...e     past_key_values: Optional[Cache] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None     at...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `high_res_in_channels`

Occurrences: 2

Context: ...annels = config.vision_config.hidden_size         high_res_in_channels = config.high_res_vision_config.output_channels *...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `high_res_pixel_values`

Occurrences: 13

Context: ...lpha)   DEEPSEEK_VL_COMMON_CUSTOM_ARGS = r"""     high_res_pixel_values (`torch.FloatTensor` of shape `(batch_size, num_c...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `high_res_vision_alpha`

Occurrences: 3

Context: ...eekVLHybridModel):             init.zeros_(module.high_res_vision_alpha)   DEEPSEEK_VL_COMMON_CUSTOM_ARGS = r"""     high...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `high_res_vision_config`

Occurrences: 5

Context: ...hidden_size         high_res_in_channels = config.high_res_vision_config.output_channels * 4         out_channels = config...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `high_res_vision_encodings`

Occurrences: 6

Context: ...,         vision_encodings: torch.Tensor,         high_res_vision_encodings: torch.Tensor,     ) -> torch.Tensor:         vis...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `high_res_vision_model`

Occurrences: 2

Context: ...ision_config.global_attn_indexes[0]          self.high_res_vision_model = AutoModel.from_config(config.high_res_vision_co...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `high_res_vision_neck`

Occurrences: 2

Context: ...onfig(config.high_res_vision_config)         self.high_res_vision_neck = DeepseekVLSamVisionNeck(config.high_res_vision_...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `high_res_vision_proj`

Occurrences: 5

Context: ...near(in_channels, out_channels // 2)         self.high_res_vision_proj = nn.Linear(high_res_in_channels, out_channels //...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `image_attention_mask`

Occurrences: 7

Context: ...            if input_ids is None:                 image_attention_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `image_embeds`

Occurrences: 3

Context: ...puts_embeds).to(inputs_embeds.device)             image_embeds = self.get_image_features(pixel_values, high_res_...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `image_features`

Occurrences: 8

Context: ...rch.LongTensor, inputs_embeds: torch.FloatTensor, image_features: torch.FloatTensor     ):         """         Obt...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `image_hidden_states`

Occurrences: 9

Context: ...      input) to speed up sequential decoding.     image_hidden_states (`tuple(torch.FloatTensor)`, *optional*):        ...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...FloatTensor` of shape `(batch_size, num_channels, image_size, image_size), *optional*):         The tensors co...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `image_token_id`

Occurrences: 4

Context: ...dings()(                 torch.tensor(self.config.image_token_id, dtype=torch.long, device=inputs_embeds.device)  ...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `images_embeds`

Occurrences: 2

Context: ...res_image_features(high_res_pixel_values)         images_embeds = self.aligner(vision_encodings, high_res_vision_...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `in_channels`

Occurrences: 2

Context: ...ybridConfig):         super().__init__()          in_channels = config.vision_config.hidden_size         high_r...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...port torch import torch.nn as nn  from ... import initialization as init from ...cache_utils import Cache from ......

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...ule.weight, mean=0.0, std=self.config.text_config.initializer_range)             if module.bias is not None:         ...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `input_ids`

Occurrences: 16

Context: ...beds      def get_placeholder_mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTens...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...LHybridConfig     base_model_prefix = "model"     input_modalities = ["image", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `inputs_embeds`

Occurrences: 29

Context: ..._mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTensor, image_features: torch.FloatTe...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...ttention blocks and optionally if         `config.is_encoder_decoder=True` in the cross-attention blocks) that can be ...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `kaiming_normal_`

Occurrences: 1

Context: ...f isinstance(module, nn.Conv2d):             init.kaiming_normal_(module.weight, mode="fan_out", nonlinearity="relu...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `kernel_size`

Occurrences: 4

Context: ...onv2d(config.hidden_size, config.output_channels, kernel_size=1, bias=False)         self.layer_norm1 = Deepsee...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `kv_cache`

Occurrences: 2

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidden-states (k...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `language_model`

Occurrences: 7

Context: ...r = DeepseekVLHybridAligner(config)          self.language_model = AutoModel.from_config(config=config.text_config...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `last_hidden_state`

Occurrences: 10

Context: ...aseModelOutputWithPast(ModelOutput):     r"""     last_hidden_state (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "model.language_model.embed_tokens.weigh...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `lm_output`

Occurrences: 5

Context: ...er(image_attention_mask, image_features)          lm_output = self.language_model(             inputs_embeds=...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `logits_to_keep`

Occurrences: 10

Context: ...        use_cache: Optional[bool] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(                 logits=logits, labels=labels, vo...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `masked_scatter`

Occurrences: 1

Context: ....dtype)             inputs_embeds = inputs_embeds.masked_scatter(image_attention_mask, image_features)          lm...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `model_inputs`

Occurrences: 4

Context: ...ts_to_keep=None,         **kwargs,     ):         model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_outputs import ModelOutput from ...modeling_utils import ...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...om ...modeling_outputs import ModelOutput from ...modeling_utils import PreTrainedModel from ...processing_utils i...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `modular_deepseek_vl_hybrid`

Occurrences: 2

Context: ...d from src/transformers/models/deepseek_vl_hybrid/modular_deepseek_vl_hybrid.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `n_image_features`

Occurrences: 2

Context: ...k].numel() != image_features.numel():             n_image_features = image_features.shape[0] * image_features.shape[...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `n_image_tokens`

Occurrences: 2

Context: ... input_ids == self.config.image_token_id          n_image_tokens = special_image_mask.sum()         special_image_...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...ports_param_buffer_assignment = False      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `normalized_shape`

Occurrences: 2

Context: ..., height, width).     """      def __init__(self, normalized_shape, *, eps=1e-6, data_format="channels_last", **kwar...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...alues (`torch.FloatTensor` of shape `(batch_size, num_channels, image_size, image_size), *optional*):         Th...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `num_images`

Occurrences: 2

Context: ...the output of the image embeddings, `(batch_size, num_images,         sequence_length, hidden_size)`.         ...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `out_channels`

Occurrences: 5

Context: ...igh_res_vision_config.output_channels * 4         out_channels = config.text_config.hidden_size          self.vi...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `output_channels`

Occurrences: 10

Context: ...self.conv1 = nn.Conv2d(config.hidden_size, config.output_channels, kernel_size=1, bias=False)         self.layer_no...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `output_hidden_states`

Occurrences: 1

Context: ...           pixel_values=pixel_values,             output_hidden_states=True,             return_dict=True,         )    ...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `output_modalities`

Occurrences: 1

Context: ...: "model.language_model.embed_tokens.weight"}     output_modalities = "text"     _can_compile_fullgraph = True      d...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `output_size`

Occurrences: 8

Context: ...onProj(nn.Module):     def __init__(self, config, output_size: int = 24):         super().__init__()         se...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `past_key_values`

Occurrences: 21

Context: ...tput of the last layer of the model.          If `past_key_values` is used only the last hidden-state of the sequen...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ....vision_config.image_size // config.vision_config.patch_size         self.global_attn_index = config.high_res_...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `pixel_values`

Occurrences: 19

Context: ...beddings(value)      def get_image_features(self, pixel_values, high_res_pixel_values):         vision_encodings...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `position_ids`

Occurrences: 6

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `post_init`

Occurrences: 2

Context: ... weights and apply final processing.         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...s=outputs.image_hidden_states,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...           output_hidden_states=True,             return_dict=True,         )         last_hidden_state = outpu...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `seq_len`

Occurrences: 1

Context: ...h_size, hidden_size, height, width -> batch_size, seq_len, hidden_size         output = output.permute(0, 2...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `sequence_length`

Occurrences: 5

Context: ...state (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):         Sequence of hidden-state...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `set_input_embeddings`

Occurrences: 4

Context: ...lf.language_model.get_input_embeddings()      def set_input_embeddings(self, value):         self.language_model.set_inp...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `special_image_mask`

Occurrences: 9

Context: ...    """         if input_ids is None:             special_image_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...del"     input_modalities = ["image", "text"]     supports_gradient_checkpointing = True     _no_split_modules = ["LlamaDecoderLaye...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `text_config`

Occurrences: 6

Context: ...output_channels * 4         out_channels = config.text_config.hidden_size          self.vision_proj = nn.Linear...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `torch`

Occurrences: 55

Context: ...aclass from typing import Optional, Union  import torch import torch.nn as nn  from ... import initializa...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ...yping import Optional, Union  import torch import torch.nn as nn  from ... import initialization as init fro...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `typing`

Occurrences: 1

Context: ... License.  from dataclasses import dataclass from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `use_cache`

Occurrences: 10

Context: ...t_key_values (`Cache`, *optional*, returned when `use_cache=True` is passed or when `config.use_cache=True`):...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `vision_config`

Occurrences: 4

Context: ... super().__init__()          in_channels = config.vision_config.hidden_size         high_res_in_channels = config...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `vision_encodings`

Occurrences: 6

Context: ...channels)      def forward(         self,         vision_encodings: torch.Tensor,         high_res_vision_encodings:...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `vision_model`

Occurrences: 2

Context: ...os(1))         self.config = config          self.vision_model = AutoModel.from_config(config.vision_config)    ...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `vision_proj`

Occurrences: 2

Context: ...ls = config.text_config.hidden_size          self.vision_proj = nn.Linear(in_channels, out_channels // 2)      ...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...r` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores of the language mod...

[View in documentation](modeling_deepseek_vl_hybrid.py_docs.md)

