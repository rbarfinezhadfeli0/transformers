# Keywords: modeling_llava_next.py

**File**: `src/transformers/models/llava_next/modeling_llava_next.py`
**Keywords extracted**: 192

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache from ...generati...

[View in documentation](modeling_llava_next.py_docs.md)

### `AutoModel`

Occurrences: 3

Context: ...ing, can_return_tuple, logging from ..auto import AutoModel from .configuration_llava_next import LlavaNextCo...

[View in documentation](modeling_llava_next.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...ort requests         >>> from transformers import AutoProcessor, LlavaNextForConditionalGeneration          >>> m...

[View in documentation](modeling_llava_next.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 2

Context: ...shAttentionKwargs from ...modeling_outputs import BaseModelOutputWithPast, ModelOutput from ...modeling_utils import PreTra...

[View in documentation](modeling_llava_next.py_docs.md)

### `Cache`

Occurrences: 8

Context: ...ivations import ACT2FN from ...cache_utils import Cache from ...generation import GenerationMixin from .....

[View in documentation](modeling_llava_next.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...ion from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_llava_next.py_docs.md)

### `FloatTensor`

Occurrences: 21

Context: ...uential decoding.     image_hidden_states (`torch.FloatTensor`, *optional*):         A `torch.FloatTensor` of s...

[View in documentation](modeling_llava_next.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ache_utils import Cache from ...generation import GenerationMixin from ...image_processing_utils import select_best...

[View in documentation](modeling_llava_next.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_llava_next.py_docs.md)

### `Image`

Occurrences: 4

Context: ...    logger.warning_once(                         "Image feature shape does not line up with the provided ...

[View in documentation](modeling_llava_next.py_docs.md)

### `LlamaDecoderLayer`

Occurrences: 1

Context: ...nt_checkpointing = True     _no_split_modules = ["LlamaDecoderLayer"]     _skip_keys_device_placement = "past_key_val...

[View in documentation](modeling_llava_next.py_docs.md)

### `LlavaMultiModalProjector`

Occurrences: 1

Context: ...ied from transformers.models.llava.modeling_llava.LlavaMultiModalProjector with Llava->LlavaNext class LlavaNextMultiModalPr...

[View in documentation](modeling_llava_next.py_docs.md)

### `LlavaNext`

Occurrences: 2

Context: ...ocstring(     custom_intro="""     Base class for LlavaNext causal language model (or autoregressive) outputs...

[View in documentation](modeling_llava_next.py_docs.md)

### `LlavaNextCausalLMOutputWithPast`

Occurrences: 3

Context: ...odel (or autoregressive) outputs.     """ ) class LlavaNextCausalLMOutputWithPast(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_llava_next.py_docs.md)

### `LlavaNextConfig`

Occurrences: 5

Context: ...t AutoModel from .configuration_llava_next import LlavaNextConfig   logger = logging.get_logger(__name__)   def get...

[View in documentation](modeling_llava_next.py_docs.md)

### `LlavaNextForConditionalGeneration`

Occurrences: 4

Context: ...on backbone and a language model.     """ ) class LlavaNextForConditionalGeneration(LlavaNextPreTrainedModel, GenerationMixin):     _...

[View in documentation](modeling_llava_next.py_docs.md)

### `LlavaNextModel`

Occurrences: 4

Context: ...ros_(module.bias)         elif isinstance(module, LlavaNextModel):             embed_std = 1 / math.sqrt(self.conf...

[View in documentation](modeling_llava_next.py_docs.md)

### `LlavaNextModelOutputWithPast`

Occurrences: 3

Context: ...ith hidden states and attentions.     """ ) class LlavaNextModelOutputWithPast(BaseModelOutputWithPast):     r"""     past_key_v...

[View in documentation](modeling_llava_next.py_docs.md)

### `LlavaNextMultiModalProjector`

Occurrences: 2

Context: ...vaMultiModalProjector with Llava->LlavaNext class LlavaNextMultiModalProjector(nn.Module):     def __init__(self, config: LlavaN...

[View in documentation](modeling_llava_next.py_docs.md)

### `LlavaNextPreTrainedModel`

Occurrences: 4

Context: ...     return hidden_states   @auto_docstring class LlavaNextPreTrainedModel(PreTrainedModel):     config: LlavaNextConfig    ...

[View in documentation](modeling_llava_next.py_docs.md)

### `LongTensor`

Occurrences: 12

Context: ...resolution.      Args:         image_size (`torch.LongTensor` or `np.ndarray` or `tuple[int, int]`):          ...

[View in documentation](modeling_llava_next.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ....modeling_outputs import BaseModelOutputWithPast, ModelOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_llava_next.py_docs.md)

### `Optional`

Occurrences: 40

Context: ...m dataclasses import dataclass from typing import Optional, Union  import numpy as np import torch from torc...

[View in documentation](modeling_llava_next.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...thPast, ModelOutput from ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_llava_next.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...rmissions and # limitations under the License. """PyTorch Llava-NeXT model."""  import math from dataclasse...

[View in documentation](modeling_llava_next.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...ing head (scores for each vocabulary token before SoftMax).     past_key_values (`Cache`, *optional*, retur...

[View in documentation](modeling_llava_next.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ....

[View in documentation](modeling_llava_next.py_docs.md)

### `TypeError`

Occurrences: 5

Context: ...t isinstance(grid_pinpoints, list):         raise TypeError("grid_pinpoints should be a list of tuples or lis...

[View in documentation](modeling_llava_next.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...t PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_llava_next.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...s, num_channels, height, width)             raise ValueError(f"pixel_values of shape {pixel_values.shape}, exp...

[View in documentation](modeling_llava_next.py_docs.md)

### `__init__`

Occurrences: 6

Context: ... LlavaNextMultiModalProjector(nn.Module):     def __init__(self, config: LlavaNextConfig):         super()._...

[View in documentation](modeling_llava_next.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...tion_backend = True      @torch.no_grad()     def _init_weights(self, module):         std = getattr(self.config,...

[View in documentation](modeling_llava_next.py_docs.md)

### `_prepare_4d_causal_attention_mask_with_cache_position`

Occurrences: 2

Context: ... transformers.models.gptj.modeling_gptj.GPTJModel._prepare_4d_causal_attention_mask_with_cache_position     def _prepare_4d_causal_attention_mask_with_ca...

[View in documentation](modeling_llava_next.py_docs.md)

### `all_feat_len`

Occurrences: 1

Context: ...        image_features (`torch.Tensor` of shape `(all_feat_len, embed_dim)`)             feature_lens (`list[int...

[View in documentation](modeling_llava_next.py_docs.md)

### `attention_mask`

Occurrences: 18

Context: ...sizes: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modeling_llava_next.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ..auto import Aut...

[View in documentation](modeling_llava_next.py_docs.md)

### `base_image_feature`

Occurrences: 2

Context: ...   if image_feature.shape[0] > 1:                 base_image_feature = image_feature[0]                 image_feature ...

[View in documentation](modeling_llava_next.py_docs.md)

### `base_model_prefix`

Occurrences: 2

Context: ...PreTrainedModel):     config: LlavaNextConfig     base_model_prefix = ""     input_modalities = ["image", "text"]    ...

[View in documentation](modeling_llava_next.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...te(**inputs, max_length=30)         >>> processor.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modeling_llava_next.py_docs.md)

### `batch_size`

Occurrences: 13

Context: ...tional*):         A `torch.FloatTensor` of size `(batch_size, num_images, sequence_length, hidden_size)`.     ...

[View in documentation](modeling_llava_next.py_docs.md)

### `best_resolution`

Occurrences: 2

Context: ...}")         image_size = image_size.tolist()      best_resolution = select_best_resolution(image_size, grid_pinpoin...

[View in documentation](modeling_llava_next.py_docs.md)

### `cache_position`

Occurrences: 15

Context: ...      return_dict: Optional[bool] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_llava_next.py_docs.md)

### `cache_utils`

Occurrences: 3

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache from ...generation import Generation...

[View in documentation](modeling_llava_next.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ..auto import AutoModel from .confi...

[View in documentation](modeling_llava_next.py_docs.md)

### `causal_mask`

Occurrences: 14

Context: ...and requires no inversion or slicing.             causal_mask = attention_mask         else:             min_dt...

[View in documentation](modeling_llava_next.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "[INST]  \nWhat is shown in thi...

[View in documentation](modeling_llava_next.py_docs.md)

### `configuration_llava_next`

Occurrences: 1

Context: ...tuple, logging from ..auto import AutoModel from .configuration_llava_next import LlavaNextConfig   logger = logging.get_log...

[View in documentation](modeling_llava_next.py_docs.md)

### `current_aspect_ratio`

Occurrences: 2

Context: ...pect_ratio = original_width / original_height     current_aspect_ratio = current_width / current_height      if original...

[View in documentation](modeling_llava_next.py_docs.md)

### `current_height`

Occurrences: 5

Context: ...iginal_height, original_width = original_size     current_height, current_width = tensor.shape[1:]      original_a...

[View in documentation](modeling_llava_next.py_docs.md)

### `current_width`

Occurrences: 5

Context: ...riginal_width = original_size     current_height, current_width = tensor.shape[1:]      original_aspect_ratio = o...

[View in documentation](modeling_llava_next.py_docs.md)

### `custom_intro`

Occurrences: 4

Context: ...unpadded_tensor   @dataclass @auto_docstring(     custom_intro="""     Base class for Llava outputs, with hidden...

[View in documentation](modeling_llava_next.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...XT model."""  import math from dataclasses import dataclass from typing import Optional, Union  import numpy ...

[View in documentation](modeling_llava_next.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ..."""PyTorch Llava-NeXT model."""  import math from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_llava_next.py_docs.md)

### `embed_dim`

Occurrences: 4

Context: ...mages, each of shape `(num_patches, image_length, embed_dim)`)                 List of image feature tensor, ...

[View in documentation](modeling_llava_next.py_docs.md)

### `embed_std`

Occurrences: 4

Context: ...f isinstance(module, LlavaNextModel):             embed_std = 1 / math.sqrt(self.config.text_config.hidden_si...

[View in documentation](modeling_llava_next.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...s_keys = {"lm_head.weight": "model.language_model.embed_tokens.weight"}      def __init__(self, config: LlavaNex...

[View in documentation](modeling_llava_next.py_docs.md)

### `expand_as`

Occurrences: 1

Context: ...ial_image_mask = special_image_mask.unsqueeze(-1).expand_as(inputs_embeds).to(inputs_embeds.device)         i...

[View in documentation](modeling_llava_next.py_docs.md)

### `feature_lens`

Occurrences: 7

Context: ...of shape `(all_feat_len, embed_dim)`)             feature_lens (`list[int]`)                 token length of eac...

[View in documentation](modeling_llava_next.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...                (sequence_length, target_length), fill_value=min_dtype, dtype=dtype, device=cache_position.dev...

[View in documentation](modeling_llava_next.py_docs.md)

### `forward`

Occurrences: 4

Context: ...nfig.multimodal_projector_bias         )      def forward(self, image_features):         hidden_states = se...

[View in documentation](modeling_llava_next.py_docs.md)

### `from`

Occurrences: 30

Context: ...nse. """PyTorch Llava-NeXT model."""  import math from dataclasses import dataclass from typing import O...

[View in documentation](modeling_llava_next.py_docs.md)

### `from_config`

Occurrences: 2

Context: ...t__(config)         self.vision_tower = AutoModel.from_config(config.vision_config)          self.multi_modal_p...

[View in documentation](modeling_llava_next.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...    >>> model = LlavaNextForConditionalGeneration.from_pretrained("llava-hf/llava-v1.6-mistral-7b-hf")         >>> ...

[View in documentation](modeling_llava_next.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(**inputs, max_length=30)        ...

[View in documentation](modeling_llava_next.py_docs.md)

### `get_anyres_image_grid_shape`

Occurrences: 2

Context: ...fig   logger = logging.get_logger(__name__)   def get_anyres_image_grid_shape(image_size, grid_pinpoints, patch_size):     """ ...

[View in documentation](modeling_llava_next.py_docs.md)

### `get_decoder`

Occurrences: 3

Context: ...):         self.language_model = decoder      def get_decoder(self):         return self.language_model      de...

[View in documentation](modeling_llava_next.py_docs.md)

### `get_image_features`

Occurrences: 4

Context: ... return new_image_features, feature_lens      def get_image_features(         self,         pixel_values: torch.FloatT...

[View in documentation](modeling_llava_next.py_docs.md)

### `get_input_embeddings`

Occurrences: 6

Context: ...ot None else -1         self.post_init()      def get_input_embeddings(self):         return self.language_model.get_inp...

[View in documentation](modeling_llava_next.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...va_next import LlavaNextConfig   logger = logging.get_logger(__name__)   def get_anyres_image_grid_shape(image...

[View in documentation](modeling_llava_next.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...  self.model.set_input_embeddings(value)      def get_output_embeddings(self) -> nn.Module:         return self.lm_head  ...

[View in documentation](modeling_llava_next.py_docs.md)

### `get_placeholder_mask`

Occurrences: 2

Context: ...         )         return image_features      def get_placeholder_mask(         self, input_ids: torch.LongTensor, input...

[View in documentation](modeling_llava_next.py_docs.md)

### `get_text_config`

Occurrences: 1

Context: ...ttr(self.config, "initializer_range", self.config.get_text_config().initializer_range)          if isinstance(modul...

[View in documentation](modeling_llava_next.py_docs.md)

### `grid_pinpoints`

Occurrences: 11

Context: ...__)   def get_anyres_image_grid_shape(image_size, grid_pinpoints, patch_size):     """     Calculate the shape of ...

[View in documentation](modeling_llava_next.py_docs.md)

### `hidden_size`

Occurrences: 11

Context: ...f size `(batch_size, num_images, sequence_length, hidden_size)`.         image_hidden_states of the model produ...

[View in documentation](modeling_llava_next.py_docs.md)

### `hidden_states`

Occurrences: 15

Context: ...e     past_key_values: Optional[Cache] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None     at...

[View in documentation](modeling_llava_next.py_docs.md)

### `hs_pool`

Occurrences: 2

Context: ...s[vision_feature_layer]         else:             hs_pool = [image_features.hidden_states[layer_idx] for la...

[View in documentation](modeling_llava_next.py_docs.md)

### `image_feature`

Occurrences: 31

Context: ...    """         Reshape, unpad and then pack each image_feature into a single image_features tensor containing al...

[View in documentation](modeling_llava_next.py_docs.md)

### `image_features`

Occurrences: 32

Context: ...l_projector_bias         )      def forward(self, image_features):         hidden_states = self.linear_1(image_fea...

[View in documentation](modeling_llava_next.py_docs.md)

### `image_grid_pinpoints`

Occurrences: 2

Context: ...sizes[image_idx],                     self.config.image_grid_pinpoints,                     self.config.vision_config.im...

[View in documentation](modeling_llava_next.py_docs.md)

### `image_hidden_states`

Occurrences: 9

Context: ...lues` input) to speed up sequential decoding.     image_hidden_states (`torch.FloatTensor`, *optional*):         A `tor...

[View in documentation](modeling_llava_next.py_docs.md)

### `image_idx`

Occurrences: 3

Context: ...atures = []         feature_lens = []         for image_idx, image_feature in enumerate(image_features):     ...

[View in documentation](modeling_llava_next.py_docs.md)

### `image_length`

Occurrences: 2

Context: ...f length num_images, each of shape `(num_patches, image_length, embed_dim)`)                 List of image featu...

[View in documentation](modeling_llava_next.py_docs.md)

### `image_newline`

Occurrences: 15

Context: ...nfig.hidden_size)             init.normal_(module.image_newline, mean=0.0, std=embed_std)   @auto_docstring(     ...

[View in documentation](modeling_llava_next.py_docs.md)

### `image_num_patches`

Occurrences: 4

Context: ...ture_select_strategy         )          # ! infer image_num_patches from image_sizes         image_num_patches = [   ...

[View in documentation](modeling_llava_next.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...image_processing_utils import select_best_resolution from ...modeling_fl...

[View in documentation](modeling_llava_next.py_docs.md)

### `image_size`

Occurrences: 26

Context: ...ogger(__name__)   def get_anyres_image_grid_shape(image_size, grid_pinpoints, patch_size):     """     Calcula...

[View in documentation](modeling_llava_next.py_docs.md)

### `image_size_to_num_patches`

Occurrences: 2

Context: ...n height // patch_size, width // patch_size   def image_size_to_num_patches(image_size, grid_pinpoints, patch_size: int):    ...

[View in documentation](modeling_llava_next.py_docs.md)

### `image_sizes`

Occurrences: 23

Context: ...    def pack_image_features(self, image_features, image_sizes, vision_feature_select_strategy, image_newline=No...

[View in documentation](modeling_llava_next.py_docs.md)

### `image_token_id`

Occurrences: 2

Context: ...dings()(                 torch.tensor(self.config.image_token_id, dtype=torch.long, device=inputs_embeds.device)  ...

[View in documentation](modeling_llava_next.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_llava_next.py_docs.md)

### `initializer_range`

Occurrences: 2

Context: ...elf, module):         std = getattr(self.config, "initializer_range", self.config.get_text_config().initializer_range...

[View in documentation](modeling_llava_next.py_docs.md)

### `input_ids`

Occurrences: 14

Context: ...ures      def get_placeholder_mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTens...

[View in documentation](modeling_llava_next.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...g: LlavaNextConfig     base_model_prefix = ""     input_modalities = ["image", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_llava_next.py_docs.md)

### `inputs_embeds`

Occurrences: 26

Context: ..._mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTensor, image_features: torch.FloatTe...

[View in documentation](modeling_llava_next.py_docs.md)

### `key_value_length`

Occurrences: 4

Context: ...l 4D mask of shape `(batch_size, 1, query_length, key_value_length)` from a 2D mask of shape         `(batch_size, k...

[View in documentation](modeling_llava_next.py_docs.md)

### `kv_cache`

Occurrences: 2

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidden-states (k...

[View in documentation](modeling_llava_next.py_docs.md)

### `language_model`

Occurrences: 14

Context: ...    _checkpoint_conversion_mapping = {         r"^language_model.model": "language_model",     }     base_model_pr...

[View in documentation](modeling_llava_next.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ... return LlavaNextModelOutputWithPast(             last_hidden_state=outputs.last_hidden_state,             past_key_v...

[View in documentation](modeling_llava_next.py_docs.md)

### `layer_idx`

Occurrences: 2

Context: ...          hs_pool = [image_features.hidden_states[layer_idx] for layer_idx in vision_feature_layer]          ...

[View in documentation](modeling_llava_next.py_docs.md)

### `list`

Occurrences: 24

Context: ...).         grid_pinpoints (`List`):             A list containing possible resolutions. Each item in the...

[View in documentation](modeling_llava_next.py_docs.md)

### `lm_head`

Occurrences: 6

Context: ... "model.image_newline",         r"^language_model.lm_head": "lm_head",     }     _tied_weights_keys = {"lm_...

[View in documentation](modeling_llava_next.py_docs.md)

### `logits_to_keep`

Occurrences: 7

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_llava_next.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(                 logits=logits, labels=labels, vo...

[View in documentation](modeling_llava_next.py_docs.md)

### `mask_length`

Occurrences: 4

Context: ...ntiguous memory for in-place edit                 mask_length = attention_mask.shape[-1]                 paddin...

[View in documentation](modeling_llava_next.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...mask_length] = causal_mask[:, :, :, :mask_length].masked_fill(                     padding_mask, min_dtype     ...

[View in documentation](modeling_llava_next.py_docs.md)

### `masked_scatter`

Occurrences: 1

Context: ...      )             inputs_embeds = inputs_embeds.masked_scatter(special_image_mask, image_features)          outp...

[View in documentation](modeling_llava_next.py_docs.md)

### `math`

Occurrences: 3

Context: ... License. """PyTorch Llava-NeXT model."""  import math from dataclasses import dataclass from typing imp...

[View in documentation](modeling_llava_next.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...      >>> generate_ids = model.generate(**inputs, max_length=30)         >>> processor.batch_decode(generate_i...

[View in documentation](modeling_llava_next.py_docs.md)

### `min_dtype`

Occurrences: 3

Context: ...l_mask = attention_mask         else:             min_dtype = torch.finfo(dtype).min             causal_mask ...

[View in documentation](modeling_llava_next.py_docs.md)

### `model_inputs`

Occurrences: 4

Context: ...ant to forward image inputs to the model          model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modeling_llava_next.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...ssing_utils import select_best_resolution from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_outp...

[View in documentation](modeling_llava_next.py_docs.md)

### `modeling_gptj`

Occurrences: 1

Context: ...method     # Copied from transformers.models.gptj.modeling_gptj.GPTJModel._prepare_4d_causal_attention_mask_with_...

[View in documentation](modeling_llava_next.py_docs.md)

### `modeling_llava`

Occurrences: 1

Context: ... = None   # Copied from transformers.models.llava.modeling_llava.LlavaMultiModalProjector with Llava->LlavaNext cl...

[View in documentation](modeling_llava_next.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_outputs import BaseModelOutputWithPast, ModelOutput from ...

[View in documentation](modeling_llava_next.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...port BaseModelOutputWithPast, ModelOutput from ...modeling_utils import PreTrainedModel from ...processing_utils i...

[View in documentation](modeling_llava_next.py_docs.md)

### `multi_modal_projector`

Occurrences: 6

Context: ...l.from_config(config.vision_config)          self.multi_modal_projector = LlavaNextMultiModalProjector(config)         em...

[View in documentation](modeling_llava_next.py_docs.md)

### `multimodal_patch_merge_type`

Occurrences: 1

Context: ...m_patches, dim=0)          # NOTE we only support multimodal_patch_merge_type == "spatial_unpad"         image_features, featur...

[View in documentation](modeling_llava_next.py_docs.md)

### `multimodal_projector_bias`

Occurrences: 2

Context: ....text_config.hidden_size,             bias=config.multimodal_projector_bias,         )         self.act = ACT2FN[config.proje...

[View in documentation](modeling_llava_next.py_docs.md)

### `n_image_tokens`

Occurrences: 2

Context: ... input_ids == self.config.image_token_id          n_image_tokens = special_image_mask.sum()         special_image_...

[View in documentation](modeling_llava_next.py_docs.md)

### `new_height`

Occurrences: 2

Context: ...e_factor = current_width / original_width         new_height = int(round(original_height * scale_factor, 7))  ...

[View in documentation](modeling_llava_next.py_docs.md)

### `new_image_features`

Occurrences: 3

Context: ... each image in image_features         """         new_image_features = []         feature_lens = []         for image_...

[View in documentation](modeling_llava_next.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...factor = current_height / original_height         new_width = int(round(original_width * scale_factor, 7))   ...

[View in documentation](modeling_llava_next.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...   _supports_attention_backend = True      @torch.no_grad()     def _init_weights(self, module):         st...

[View in documentation](modeling_llava_next.py_docs.md)

### `num_channels`

Occurrences: 3

Context: ...        The image tensor, assumed to be of shape (num_channels, height, width).         original_size (`tuple`):...

[View in documentation](modeling_llava_next.py_docs.md)

### `num_feature_layers`

Occurrences: 2

Context: ...ize * the number of vision feature layers         num_feature_layers = 1 if isinstance(config.vision_feature_layer, in...

[View in documentation](modeling_llava_next.py_docs.md)

### `num_images`

Occurrences: 5

Context: ...      A `torch.FloatTensor` of size `(batch_size, num_images, sequence_length, hidden_size)`.         image_hi...

[View in documentation](modeling_llava_next.py_docs.md)

### `num_patch`

Occurrences: 2

Context: ...width)             _pixel_values_list = [pix_val[:num_patch] for pix_val, num_patch in zip(pixel_values, imag...

[View in documentation](modeling_llava_next.py_docs.md)

### `num_patch_height`

Occurrences: 3

Context: ....config.vision_config.patch_size                  num_patch_height, num_patch_width = get_anyres_image_grid_shape(  ...

[View in documentation](modeling_llava_next.py_docs.md)

### `num_patch_width`

Occurrences: 3

Context: ...fig.patch_size                  num_patch_height, num_patch_width = get_anyres_image_grid_shape(                   ...

[View in documentation](modeling_llava_next.py_docs.md)

### `num_patches`

Occurrences: 10

Context: ...inpoints)     height, width = best_resolution     num_patches = 0     # consider change to ceil(height/patch_si...

[View in documentation](modeling_llava_next.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...aclass from typing import Optional, Union  import numpy as np import torch from torch import nn  from ......

[View in documentation](modeling_llava_next.py_docs.md)

### `original_aspect_ratio`

Occurrences: 2

Context: ...ent_height, current_width = tensor.shape[1:]      original_aspect_ratio = original_width / original_height     current_as...

[View in documentation](modeling_llava_next.py_docs.md)

### `original_height`

Occurrences: 4

Context: ...       original_size = original_size.tolist()     original_height, original_width = original_size     current_heigh...

[View in documentation](modeling_llava_next.py_docs.md)

### `original_size`

Occurrences: 8

Context: ...     return num_patches   def unpad_image(tensor, original_size):     """     Unpads a PyTorch tensor of a padded...

[View in documentation](modeling_llava_next.py_docs.md)

### `original_width`

Occurrences: 4

Context: ...ize = original_size.tolist()     original_height, original_width = original_size     current_height, current_width...

[View in documentation](modeling_llava_next.py_docs.md)

### `output_attentions`

Occurrences: 14

Context: ...        use_cache: Optional[bool] = None,         output_attentions: Optional[bool] = None,         output_hidden_sta...

[View in documentation](modeling_llava_next.py_docs.md)

### `output_hidden_states`

Occurrences: 15

Context: ... image_features = self.vision_tower(pixel_values, output_hidden_states=True)         # If we have one vision feature lay...

[View in documentation](modeling_llava_next.py_docs.md)

### `pack_image_features`

Occurrences: 4

Context: ...elf):         return self.language_model      def pack_image_features(self, image_features, image_sizes, vision_feature...

[View in documentation](modeling_llava_next.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...odel.from_config(config.text_config)         self.pad_token_id = self.config.pad_token_id if self.config.pad_tok...

[View in documentation](modeling_llava_next.py_docs.md)

### `padding_mask`

Occurrences: 4

Context: ...length = attention_mask.shape[-1]                 padding_mask = causal_mask[:, :, :, :mask_length] + attention_...

[View in documentation](modeling_llava_next.py_docs.md)

### `past_key_values`

Occurrences: 19

Context: ...utWithPast(BaseModelOutputWithPast):     r"""     past_key_values (`Cache`, *optional*, returned when `use_cache=Tr...

[View in documentation](modeling_llava_next.py_docs.md)

### `patch_size`

Occurrences: 12

Context: ...yres_image_grid_shape(image_size, grid_pinpoints, patch_size):     """     Calculate the shape of the image pa...

[View in documentation](modeling_llava_next.py_docs.md)

### `pix_val`

Occurrences: 2

Context: ... height, width)             _pixel_values_list = [pix_val[:num_patch] for pix_val, num_patch in zip(pixel_v...

[View in documentation](modeling_llava_next.py_docs.md)

### `pixel_values`

Occurrences: 23

Context: ...    def get_image_features(         self,         pixel_values: torch.FloatTensor,         image_sizes: torch.Te...

[View in documentation](modeling_llava_next.py_docs.md)

### `position_ids`

Occurrences: 6

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modeling_llava_next.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...fig.pad_token_id is not None else -1         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_llava_next.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...s=outputs.image_hidden_states,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modeling_llava_next.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_llava_next.py_docs.md)

### `projector_hidden_act`

Occurrences: 1

Context: ..._bias,         )         self.act = ACT2FN[config.projector_hidden_act]         self.linear_2 = nn.Linear(             c...

[View in documentation](modeling_llava_next.py_docs.md)

### `query_length`

Occurrences: 2

Context: ...reates a causal 4D mask of shape `(batch_size, 1, query_length, key_value_length)` from a 2D mask of shape      ...

[View in documentation](modeling_llava_next.py_docs.md)

### `requests`

Occurrences: 2

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import AutoProcesso...

[View in documentation](modeling_llava_next.py_docs.md)

### `return_dict`

Occurrences: 6

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_llava_next.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...>>> inputs = processor(images=image, text=prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modeling_llava_next.py_docs.md)

### `scale_factor`

Occurrences: 4

Context: ...inal_aspect_ratio > current_aspect_ratio:         scale_factor = current_width / original_width         new_heig...

[View in documentation](modeling_llava_next.py_docs.md)

### `select_best_resolution`

Occurrences: 3

Context: ...rationMixin from ...image_processing_utils import select_best_resolution from ...modeling_flash_attention_utils import Fla...

[View in documentation](modeling_llava_next.py_docs.md)

### `selected_image_feature`

Occurrences: 5

Context: ...sinstance(vision_feature_layer, int):             selected_image_feature = image_features.hidden_states[vision_feature_lay...

[View in documentation](modeling_llava_next.py_docs.md)

### `sequence_length`

Occurrences: 8

Context: ...ch.FloatTensor` of size `(batch_size, num_images, sequence_length, hidden_size)`.         image_hidden_states of th...

[View in documentation](modeling_llava_next.py_docs.md)

### `set_decoder`

Occurrences: 3

Context: ...nguage_model.set_input_embeddings(value)      def set_decoder(self, decoder):         self.language_model = dec...

[View in documentation](modeling_llava_next.py_docs.md)

### `set_input_embeddings`

Occurrences: 4

Context: ...lf.language_model.get_input_embeddings()      def set_input_embeddings(self, value):         self.language_model.set_inp...

[View in documentation](modeling_llava_next.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> processor.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_llava_next.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_llava_next.py_docs.md)

### `spatial_unpad`

Occurrences: 1

Context: ...E we only support multimodal_patch_merge_type == "spatial_unpad"         image_features, feature_lens = self.pack...

[View in documentation](modeling_llava_next.py_docs.md)

### `special_image_mask`

Occurrences: 11

Context: ...    """         if input_ids is None:             special_image_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modeling_llava_next.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...= ""     input_modalities = ["image", "text"]     supports_gradient_checkpointing = True     _no_split_modules = ["LlamaDecoderLaye...

[View in documentation](modeling_llava_next.py_docs.md)

### `target_length`

Occurrences: 4

Context: ...rch.Tensor,         sequence_length: int,         target_length: int,         dtype: torch.dtype,         cache_p...

[View in documentation](modeling_llava_next.py_docs.md)

### `text_config`

Occurrences: 11

Context: ...den_size * num_feature_layers,             config.text_config.hidden_size,             bias=config.multimodal_p...

[View in documentation](modeling_llava_next.py_docs.md)

### `torch`

Occurrences: 75

Context: ...import Optional, Union  import numpy as np import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_llava_next.py_docs.md)

### `transformers`

Occurrences: 5

Context: ... our [kv cache guide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidd...

[View in documentation](modeling_llava_next.py_docs.md)

### `transformers.models.gptj.modeling_gptj.GPTJModel._prepare_4d_causal_attention_mask_with_cache_position`

Occurrences: 1

Context: ...model_inputs      @staticmethod     # Copied from transformers.models.gptj.modeling_gptj.GPTJModel._prepare_4d_causal_attention_mask_with_cache_position     def _prepare_4d_causal_attention_mask_with_ca...

[View in documentation](modeling_llava_next.py_docs.md)

### `transformers.models.llava.modeling_llava.LlavaMultiModalProjector`

Occurrences: 1

Context: ...ptional[torch.FloatTensor] = None   # Copied from transformers.models.llava.modeling_llava.LlavaMultiModalProjector with Llava->LlavaNext class LlavaNextMultiModalPr...

[View in documentation](modeling_llava_next.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport math from dataclasses import dataclass from typing import Optional, Union  import numpy as np import...

[View in documentation](modeling_llava_next.py_docs.md)

### `unpad_image`

Occurrences: 2

Context: ...    num_patches += 1     return num_patches   def unpad_image(tensor, original_size):     """     Unpads a PyTo...

[View in documentation](modeling_llava_next.py_docs.md)

### `unpadded_tensor`

Occurrences: 3

Context: ...ding = (current_height - new_height) // 2         unpadded_tensor = tensor[:, padding : current_height - padding, :...

[View in documentation](modeling_llava_next.py_docs.md)

### `use_cache`

Occurrences: 10

Context: ...t_key_values (`Cache`, *optional*, returned when `use_cache=True` is passed or when `config.use_cache=True`):...

[View in documentation](modeling_llava_next.py_docs.md)

### `use_return_dict`

Occurrences: 1

Context: ..._dict if return_dict is not None else self.config.use_return_dict         vision_feature_layer = (             visi...

[View in documentation](modeling_llava_next.py_docs.md)

### `vision_config`

Occurrences: 6

Context: ...    self.linear_1 = nn.Linear(             config.vision_config.hidden_size * num_feature_layers,             con...

[View in documentation](modeling_llava_next.py_docs.md)

### `vision_feature_layer`

Occurrences: 28

Context: ...      num_feature_layers = 1 if isinstance(config.vision_feature_layer, int) else len(config.vision_feature_layer)      ...

[View in documentation](modeling_llava_next.py_docs.md)

### `vision_feature_select_strategy`

Occurrences: 35

Context: ...image_features(self, image_features, image_sizes, vision_feature_select_strategy, image_newline=None):         """         Reshape...

[View in documentation](modeling_llava_next.py_docs.md)

### `vision_tower`

Occurrences: 6

Context: ...g):         super().__init__(config)         self.vision_tower = AutoModel.from_config(config.vision_config)    ...

[View in documentation](modeling_llava_next.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...r` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores of the language mod...

[View in documentation](modeling_llava_next.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...lt"                 ):                     logger.warning_once(                         "Image feature shape doe...

[View in documentation](modeling_llava_next.py_docs.md)

