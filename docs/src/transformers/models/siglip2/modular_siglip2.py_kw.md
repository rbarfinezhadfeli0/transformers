# Keywords: modular_siglip2.py

**File**: `src/transformers/models/siglip2/modular_siglip2.py`
**Keywords extracted**: 152

---

## Keyword Index

### `AutoImageProcessor`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoImageProcessor, Siglip2ForImageClassification         >>> import...

[View in documentation](modular_siglip2.py_docs.md)

### `AutoModel`

Occurrences: 4

Context: ...      >>> from transformers import AutoProcessor, AutoModel         >>> from transformers.image_utils import ...

[View in documentation](modular_siglip2.py_docs.md)

### `AutoProcessor`

Occurrences: 6

Context: ...ort requests         >>> from transformers import AutoProcessor, Siglip2VisionModel          >>> model = Siglip2V...

[View in documentation](modular_siglip2.py_docs.md)

### `BaseModelOutput`

Occurrences: 2

Context: ...ormers.models.siglip.modeling_siglip import (     BaseModelOutput,     BaseModelOutputWithPooling,     ImageClassif...

[View in documentation](modular_siglip2.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 8

Context: ...modeling_siglip import (     BaseModelOutput,     BaseModelOutputWithPooling,     ImageClassifierOutput,     SiglipForImageCla...

[View in documentation](modular_siglip2.py_docs.md)

### `FloatTensor`

Occurrences: 8

Context: ...ddings      def forward(self, pixel_values: torch.FloatTensor, spatial_shapes: torch.LongTensor) -> torch.Tenso...

[View in documentation](modular_siglip2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modular_siglip2.py_docs.md)

### `Image`

Occurrences: 6

Context: ...s:          ```python         >>> from PIL import Image         >>> import requests         >>> from tran...

[View in documentation](modular_siglip2.py_docs.md)

### `ImageClassifierOutput`

Occurrences: 3

Context: ...eModelOutput,     BaseModelOutputWithPooling,     ImageClassifierOutput,     SiglipForImageClassification,     SiglipMode...

[View in documentation](modular_siglip2.py_docs.md)

### `LongTensor`

Occurrences: 16

Context: ...ings: torch.Tensor,         spatial_shapes: torch.LongTensor,         max_length: int,     ) -> torch.Tensor: ...

[View in documentation](modular_siglip2.py_docs.md)

### `Optional`

Occurrences: 24

Context: ...limitations under the License. from typing import Optional  import torch import torch.nn as nn import torch....

[View in documentation](modular_siglip2.py_docs.md)

### `PreTrainedConfig`

Occurrences: 2

Context: ...ecture.      Configuration objects inherit from [`PreTrainedConfig`] and can be used to control the model outputs. R...

[View in documentation](modular_siglip2.py_docs.md)

### `Siglip2Config`

Occurrences: 2

Context: ...= num_patches         del self.image_size   class Siglip2Config(SiglipConfig):     pass   class Siglip2VisionOutp...

[View in documentation](modular_siglip2.py_docs.md)

### `Siglip2ForImageClassification`

Occurrences: 4

Context: ...on_model_output=vision_outputs,         )   class Siglip2ForImageClassification(SiglipForImageClassification):     # Update: add ...

[View in documentation](modular_siglip2.py_docs.md)

### `Siglip2Model`

Occurrences: 3

Context: ...en_states=output_hidden_states,         )   class Siglip2Model(SiglipModel):     # Update: add `spatial_shapes` ...

[View in documentation](modular_siglip2.py_docs.md)

### `Siglip2MultiheadAttentionPoolingHead`

Occurrences: 1

Context: ...glip2TextModel(SiglipTextModel):     pass   class Siglip2MultiheadAttentionPoolingHead(SiglipMultiheadAttentionPoolingHead):     def __i...

[View in documentation](modular_siglip2.py_docs.md)

### `Siglip2Output`

Occurrences: 3

Context: ...xtOutput(SiglipTextModelOutput):     pass   class Siglip2Output(SiglipOutput):     pass   class Siglip2VisionEmbe...

[View in documentation](modular_siglip2.py_docs.md)

### `Siglip2PreTrainedModel`

Occurrences: 2

Context: ...onal_embeddings         return embeddings   class Siglip2PreTrainedModel(SiglipPreTrainedModel):     pass   class Siglip2V...

[View in documentation](modular_siglip2.py_docs.md)

### `Siglip2TextConfig`

Occurrences: 2

Context: .....utils.generic import check_model_inputs   class Siglip2TextConfig(SiglipTextConfig):     pass   class Siglip2Vision...

[View in documentation](modular_siglip2.py_docs.md)

### `Siglip2TextModel`

Occurrences: 2

Context: ...ons=encoder_outputs.attentions,         )   class Siglip2TextModel(SiglipTextModel):     pass   class Siglip2Multihe...

[View in documentation](modular_siglip2.py_docs.md)

### `Siglip2TextOutput`

Occurrences: 1

Context: ...Output(SiglipVisionModelOutput):     pass   class Siglip2TextOutput(SiglipTextModelOutput):     pass   class Siglip2O...

[View in documentation](modular_siglip2.py_docs.md)

### `Siglip2VisionConfig`

Occurrences: 8

Context: ...ip2TextConfig(SiglipTextConfig):     pass   class Siglip2VisionConfig(SiglipVisionConfig):     r"""     This is the con...

[View in documentation](modular_siglip2.py_docs.md)

### `Siglip2VisionEmbeddings`

Occurrences: 1

Context: ...ass Siglip2Output(SiglipOutput):     pass   class Siglip2VisionEmbeddings(nn.Module):     def __init__(self, config: Siglip...

[View in documentation](modular_siglip2.py_docs.md)

### `Siglip2VisionModel`

Occurrences: 9

Context: ...iguration class to store the configuration of a [`Siglip2VisionModel`]. It is used to instantiate a     Siglip2 vision...

[View in documentation](modular_siglip2.py_docs.md)

### `Siglip2VisionOutput`

Occurrences: 1

Context: ...ass Siglip2Config(SiglipConfig):     pass   class Siglip2VisionOutput(SiglipVisionModelOutput):     pass   class Siglip...

[View in documentation](modular_siglip2.py_docs.md)

### `Siglip2VisionTransformer`

Occurrences: 1

Context: ...nedModel(SiglipPreTrainedModel):     pass   class Siglip2VisionTransformer(SiglipVisionTransformer):     def __init__(self, ...

[View in documentation](modular_siglip2.py_docs.md)

### `SiglipConfig`

Occurrences: 2

Context: ...formers.models.siglip.configuration_siglip import SiglipConfig, SiglipTextConfig, SiglipVisionConfig from transf...

[View in documentation](modular_siglip2.py_docs.md)

### `SiglipForImageClassification`

Occurrences: 2

Context: ...OutputWithPooling,     ImageClassifierOutput,     SiglipForImageClassification,     SiglipModel,     SiglipMultiheadAttentionPoo...

[View in documentation](modular_siglip2.py_docs.md)

### `SiglipModel`

Occurrences: 2

Context: ...fierOutput,     SiglipForImageClassification,     SiglipModel,     SiglipMultiheadAttentionPoolingHead,     Sig...

[View in documentation](modular_siglip2.py_docs.md)

### `SiglipMultiheadAttentionPoolingHead`

Occurrences: 2

Context: ...iglipForImageClassification,     SiglipModel,     SiglipMultiheadAttentionPoolingHead,     SiglipOutput,     SiglipPreTrainedModel,    ...

[View in documentation](modular_siglip2.py_docs.md)

### `SiglipOutput`

Occurrences: 2

Context: ...del,     SiglipMultiheadAttentionPoolingHead,     SiglipOutput,     SiglipPreTrainedModel,     SiglipTextModel, ...

[View in documentation](modular_siglip2.py_docs.md)

### `SiglipPreTrainedModel`

Occurrences: 2

Context: ...tiheadAttentionPoolingHead,     SiglipOutput,     SiglipPreTrainedModel,     SiglipTextModel,     SiglipTextModelOutput, ...

[View in documentation](modular_siglip2.py_docs.md)

### `SiglipTextConfig`

Occurrences: 2

Context: ....siglip.configuration_siglip import SiglipConfig, SiglipTextConfig, SiglipVisionConfig from transformers.models.sigl...

[View in documentation](modular_siglip2.py_docs.md)

### `SiglipTextModel`

Occurrences: 2

Context: ...     SiglipOutput,     SiglipPreTrainedModel,     SiglipTextModel,     SiglipTextModelOutput,     SiglipVisionModel...

[View in documentation](modular_siglip2.py_docs.md)

### `SiglipTextModelOutput`

Occurrences: 2

Context: ...  SiglipPreTrainedModel,     SiglipTextModel,     SiglipTextModelOutput,     SiglipVisionModel,     SiglipVisionModelOutp...

[View in documentation](modular_siglip2.py_docs.md)

### `SiglipVisionConfig`

Occurrences: 2

Context: ...ion_siglip import SiglipConfig, SiglipTextConfig, SiglipVisionConfig from transformers.models.siglip.modeling_siglip i...

[View in documentation](modular_siglip2.py_docs.md)

### `SiglipVisionModel`

Occurrences: 2

Context: ...  SiglipTextModel,     SiglipTextModelOutput,     SiglipVisionModel,     SiglipVisionModelOutput,     SiglipVisionTra...

[View in documentation](modular_siglip2.py_docs.md)

### `SiglipVisionModelOutput`

Occurrences: 2

Context: ...SiglipTextModelOutput,     SiglipVisionModel,     SiglipVisionModelOutput,     SiglipVisionTransformer, )  from ...modeling...

[View in documentation](modular_siglip2.py_docs.md)

### `SiglipVisionTransformer`

Occurrences: 2

Context: ...glipVisionModel,     SiglipVisionModelOutput,     SiglipVisionTransformer, )  from ...modeling_attn_mask_utils import _prep...

[View in documentation](modular_siglip2.py_docs.md)

### `__init__`

Occurrences: 8

Context: ... configuration = model.config     ```"""      def __init__(         self,         hidden_size=768,         i...

[View in documentation](modular_siglip2.py_docs.md)

### `_prepare_4d_attention_mask`

Occurrences: 3

Context: ...ormer, )  from ...modeling_attn_mask_utils import _prepare_4d_attention_mask from ...utils import auto_docstring, filter_out_n...

[View in documentation](modular_siglip2.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...                 mode="bilinear",                 align_corners=False,                 antialias=True,           ...

[View in documentation](modular_siglip2.py_docs.md)

### `attention_dropout`

Occurrences: 2

Context: ...n used by the layer normalization layers.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_siglip2.py_docs.md)

### `attention_mask`

Occurrences: 23

Context: ...(config)      # Update: add `spatial_shapes` and `attention_mask`     def forward(         self,         pixel_val...

[View in documentation](modular_siglip2.py_docs.md)

### `attn_mask`

Occurrences: 1

Context: ...self.attention(probe, hidden_state, hidden_state, attn_mask=attention_mask)[0]          residual = hidden_sta...

[View in documentation](modular_siglip2.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...t _prepare_4d_attention_mask from ...utils import auto_docstring, filter_out_non_signature_kwargs from ...utils.ge...

[View in documentation](modular_siglip2.py_docs.md)

### `batch_size`

Occurrences: 22

Context: ...ensor`):                 Spatial shapes of shape (batch_size, 2) to resize the positional embeddings to       ...

[View in documentation](modular_siglip2.py_docs.md)

### `big_vision`

Occurrences: 2

Context: ...# Adapted from https://github.com/google-research/big_vision/blob/01edb81a4716f93a48be43b3a4af14e29cdb3a7f/big...

[View in documentation](modular_siglip2.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...non_signature_kwargs from ...utils.generic import check_model_inputs   class Siglip2TextConfig(SiglipTextConfig):     ...

[View in documentation](modular_siglip2.py_docs.md)

### `configuration_siglip`

Occurrences: 1

Context: ....functional as F  from transformers.models.siglip.configuration_siglip import SiglipConfig, SiglipTextConfig, SiglipVisi...

[View in documentation](modular_siglip2.py_docs.md)

### `embed_dim`

Occurrences: 10

Context: ...nit__()         self.config = config         self.embed_dim = config.hidden_size         self.patch_size = co...

[View in documentation](modular_siglip2.py_docs.md)

### `encoder_attention_mask`

Occurrences: 3

Context: ...ch_size, 1, tgt_seq_len, src_seq_len]             encoder_attention_mask = _prepare_4d_attention_mask(attention_mask, hidd...

[View in documentation](modular_siglip2.py_docs.md)

### `encoder_outputs`

Occurrences: 4

Context: ... encoder_attention_mask = attention_mask          encoder_outputs: BaseModelOutput = self.encoder(             inpu...

[View in documentation](modular_siglip2.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 2

Context: ...tention_mask from ...utils import auto_docstring, filter_out_non_signature_kwargs from ...utils.generic import check_model_inputs  ...

[View in documentation](modular_siglip2.py_docs.md)

### `forward`

Occurrences: 7

Context: ... Dimensionality of the "intermediate" (i.e., feed-forward) layer in the Transformer encoder.         num_hi...

[View in documentation](modular_siglip2.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...sionModel          >>> model = Siglip2VisionModel.from_pretrained("google/siglip2-base-patch16-224")         >>> pr...

[View in documentation](modular_siglip2.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` `"quick_gelu"` are supported.         layer_nor...

[View in documentation](modular_siglip2.py_docs.md)

### `gelu_pytorch_tanh`

Occurrences: 2

Context: ...t (`str` or `function`, *optional*, defaults to `"gelu_pytorch_tanh"`):             The non-linear activation functio...

[View in documentation](modular_siglip2.py_docs.md)

### `get_image_features`

Occurrences: 2

Context: ...on_signature_kwargs()     @auto_docstring     def get_image_features(         self,         pixel_values: Optional[tor...

[View in documentation](modular_siglip2.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ...     The size (resolution) of each patch.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](modular_siglip2.py_docs.md)

### `hidden_size`

Occurrences: 3

Context: ...Config`] for more information.      Args:         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](modular_siglip2.py_docs.md)

### `hidden_state`

Occurrences: 13

Context: ...config.num_attention_heads      def forward(self, hidden_state: torch.Tensor, attention_mask: Optional[torch.Ten...

[View in documentation](modular_siglip2.py_docs.md)

### `hidden_states`

Occurrences: 7

Context: ...lf.config.output_hidden_states         )          hidden_states = self.embeddings(pixel_values, spatial_shapes)  ...

[View in documentation](modular_siglip2.py_docs.md)

### `https`

Occurrences: 2

Context: ... Siglip2     [google/siglip2-base-patch16-naflex](https://huggingface.co/google/siglip2-base-patch16-nafl...

[View in documentation](modular_siglip2.py_docs.md)

### `image_embeds`

Occurrences: 7

Context: ...n_states=output_hidden_states,         )          image_embeds = vision_outputs.pooler_output         text_embed...

[View in documentation](modular_siglip2.py_docs.md)

### `image_features`

Occurrences: 2

Context: ...f the input images.          Returns:             image_features (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modular_siglip2.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...l be random if seed is not set above.         >>> image_processor = AutoImageProcessor.from_pretrained("google/sigl...

[View in documentation](modular_siglip2.py_docs.md)

### `image_size`

Occurrences: 9

Context: ...  self.num_patches = num_patches         del self.image_size   class Siglip2Config(SiglipConfig):     pass   c...

[View in documentation](modular_siglip2.py_docs.md)

### `image_text`

Occurrences: 1

Context: ...48be43b3a4af14e29cdb3a7f/big_vision/trainers/proj/image_text/siglip2.py#L287             eye = torch.eye(logit...

[View in documentation](modular_siglip2.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...rocessor, AutoModel         >>> from transformers.image_utils import load_image          >>> url = "http://imag...

[View in documentation](modular_siglip2.py_docs.md)

### `in_features`

Occurrences: 1

Context: ...    self.patch_embedding = nn.Linear(             in_features=config.num_channels * self.patch_size * self.patc...

[View in documentation](modular_siglip2.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...tion_mask`     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         pixel...

[View in documentation](modular_siglip2.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...puts: BaseModelOutput = self.encoder(             inputs_embeds=hidden_states,             attention_mask=encoder...

[View in documentation](modular_siglip2.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ... the encoder layers and the pooler layer.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](modular_siglip2.py_docs.md)

### `last_hidden_state`

Occurrences: 10

Context: ...n_states=output_hidden_states,         )          last_hidden_state = encoder_outputs.last_hidden_state         last_...

[View in documentation](modular_siglip2.py_docs.md)

### `layer_norm_eps`

Occurrences: 2

Context: ..."gelu_new"` `"quick_gelu"` are supported.         layer_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](modular_siglip2.py_docs.md)

### `load_image`

Occurrences: 2

Context: ...         >>> from transformers.image_utils import load_image          >>> url = "http://images.cocodataset.org...

[View in documentation](modular_siglip2.py_docs.md)

### `logit_bias`

Occurrences: 3

Context: ...t().to(text_embeds.device))          logit_scale, logit_bias = self.logit_scale.to(text_embeds.device), self.l...

[View in documentation](modular_siglip2.py_docs.md)

### `logit_scale`

Occurrences: 3

Context: ...image_embeds.t().to(text_embeds.device))          logit_scale, logit_bias = self.logit_scale.to(text_embeds.dev...

[View in documentation](modular_siglip2.py_docs.md)

### `logits_per_image`

Occurrences: 6

Context: ...   ...     outputs = model(**inputs)          >>> logits_per_image = outputs.logits_per_image         >>> probs = to...

[View in documentation](modular_siglip2.py_docs.md)

### `logits_per_text`

Occurrences: 10

Context: ...e)          # cosine similarity as logits         logits_per_text = torch.matmul(text_embeds, image_embeds.t().to(t...

[View in documentation](modular_siglip2.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(labels, logits, self.config)          return Imag...

[View in documentation](modular_siglip2.py_docs.md)

### `manual_seed`

Occurrences: 1

Context: ...ge         >>> import requests          >>> torch.manual_seed(3)  # doctest: +IGNORE_RESULT         >>> url = "...

[View in documentation](modular_siglip2.py_docs.md)

### `max_length`

Occurrences: 7

Context: ...        spatial_shapes: torch.LongTensor,         max_length: int,     ) -> torch.Tensor:         """         ...

[View in documentation](modular_siglip2.py_docs.md)

### `max_num_patches`

Occurrences: 1

Context: ...               Pixel values of shape (batch_size, max_num_patches, num_channels * patch_size * patch_size)         ...

[View in documentation](modular_siglip2.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...elOutput,     SiglipVisionTransformer, )  from ...modeling_attn_mask_utils import _prepare_4d_attention_mask from ...utils i...

[View in documentation](modular_siglip2.py_docs.md)

### `modeling_siglip`

Occurrences: 1

Context: ...iglipVisionConfig from transformers.models.siglip.modeling_siglip import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modular_siglip2.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...age, return_tensors="pt")          >>> with torch.no_grad():         ...     image_features = model.get_ima...

[View in documentation](modular_siglip2.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](modular_siglip2.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         num_channels (`int`, *optional*, defaults to 3):             N...

[View in documentation](modular_siglip2.py_docs.md)

### `num_heads`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.num_heads = config.num_attention_heads      def forward(sel...

[View in documentation](modular_siglip2.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...orward) layer in the Transformer encoder.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](modular_siglip2.py_docs.md)

### `num_labels`

Occurrences: 3

Context: ...Indices should be in `[0, ...,             config.num_labels - 1]`. If `config.num_labels == 1` a regression l...

[View in documentation](modular_siglip2.py_docs.md)

### `num_patches`

Occurrences: 8

Context: ...  Number of channels in the input images.         num_patches (`int`, *optional*, defaults to 256):            ...

[View in documentation](modular_siglip2.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...ts_per_text.device)             m1_diag1 = -torch.ones_like(logits_per_text) + 2 * eye             loglik = t...

[View in documentation](modular_siglip2.py_docs.md)

### `out_features`

Occurrences: 1

Context: ... * self.patch_size * self.patch_size,             out_features=self.embed_dim,         )          self.num_patch...

[View in documentation](modular_siglip2.py_docs.md)

### `output_attentions`

Occurrences: 26

Context: ...        spatial_shapes: torch.LongTensor,         output_attentions: Optional[bool] = None,         output_hidden_sta...

[View in documentation](modular_siglip2.py_docs.md)

### `output_dim`

Occurrences: 1

Context: ...tures (`torch.FloatTensor` of shape `(batch_size, output_dim`): The image embeddings obtained by             a...

[View in documentation](modular_siglip2.py_docs.md)

### `output_hidden_states`

Occurrences: 26

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,     ) -> BaseModelOutputW...

[View in documentation](modular_siglip2.py_docs.md)

### `patch_embedding`

Occurrences: 3

Context: ...self.patch_size = config.patch_size          self.patch_embedding = nn.Linear(             in_features=config.num_c...

[View in documentation](modular_siglip2.py_docs.md)

### `patch_embeds`

Occurrences: 2

Context: ...dtype = self.patch_embedding.weight.dtype         patch_embeds = self.patch_embedding(pixel_values.to(dtype=targ...

[View in documentation](modular_siglip2.py_docs.md)

### `patch_size`

Occurrences: 10

Context: ...number of patches in the image with the size of (`patch_size`, `patch_size`).             The image is resized...

[View in documentation](modular_siglip2.py_docs.md)

### `pixel_attention_mask`

Occurrences: 18

Context: ...onModel):     # Update: add `spatial_shapes` and `pixel_attention_mask`     @check_model_inputs(tie_last_hidden_states=F...

[View in documentation](modular_siglip2.py_docs.md)

### `pixel_values`

Occurrences: 17

Context: ...lted_positional_embeddings      def forward(self, pixel_values: torch.FloatTensor, spatial_shapes: torch.LongTen...

[View in documentation](modular_siglip2.py_docs.md)

### `pool_mask`

Occurrences: 3

Context: ... if pixel_attention_mask is not None:             pool_mask = pixel_attention_mask[..., None].to(sequence_out...

[View in documentation](modular_siglip2.py_docs.md)

### `pooled_output`

Occurrences: 3

Context: ...den_state = outputs.last_hidden_state         >>> pooled_output = outputs.pooler_output  # pooled features       ...

[View in documentation](modular_siglip2.py_docs.md)

### `pooler_output`

Occurrences: 7

Context: ...= self.post_layernorm(last_hidden_state)          pooler_output = self.head(last_hidden_state, attention_mask) if...

[View in documentation](modular_siglip2.py_docs.md)

### `position_embedding`

Occurrences: 2

Context: ...ng_size = int(self.num_patches**0.5)         self.position_embedding = nn.Embedding(self.num_patches, self.embed_dim) ...

[View in documentation](modular_siglip2.py_docs.md)

### `position_embedding_size`

Occurrences: 3

Context: ...elf.num_patches = config.num_patches         self.position_embedding_size = int(self.num_patches**0.5)         self.positio...

[View in documentation](modular_siglip2.py_docs.md)

### `position_ids`

Occurrences: 3

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         retur...

[View in documentation](modular_siglip2.py_docs.md)

### `positional_embeddings`

Occurrences: 13

Context: ...hod     def resize_positional_embeddings(         positional_embeddings: torch.Tensor,         spatial_shapes: torch.Long...

[View in documentation](modular_siglip2.py_docs.md)

### `post_layernorm`

Occurrences: 1

Context: ...ast_hidden_state         last_hidden_state = self.post_layernorm(last_hidden_state)          pooler_output = self....

[View in documentation](modular_siglip2.py_docs.md)

### `predicted_class_idx`

Occurrences: 2

Context: ...model predicts one of the two classes         >>> predicted_class_idx = logits.argmax(-1).item()         >>> print("Pre...

[View in documentation](modular_siglip2.py_docs.md)

### `quick_gelu`

Occurrences: 1

Context: ...            `"relu"`, `"selu"` and `"gelu_new"` `"quick_gelu"` are supported.         layer_norm_eps (`float`,...

[View in documentation](modular_siglip2.py_docs.md)

### `requests`

Occurrences: 6

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import AutoProcesso...

[View in documentation](modular_siglip2.py_docs.md)

### `resize_positional_embeddings`

Occurrences: 2

Context: ...tches, self.embed_dim)      @staticmethod     def resize_positional_embeddings(         positional_embeddings: torch.Tensor,    ...

[View in documentation](modular_siglip2.py_docs.md)

### `resized_embeddings`

Occurrences: 7

Context: ...    height, width = spatial_shapes[i]             resized_embeddings = F.interpolate(                 positional_embed...

[View in documentation](modular_siglip2.py_docs.md)

### `resized_positional_embeddings`

Occurrences: 2

Context: ...elf.position_embedding_size, -1         )         resized_positional_embeddings = self.resize_positional_embeddings(             ...

[View in documentation](modular_siglip2.py_docs.md)

### `resulted_positional_embeddings`

Occurrences: 4

Context: ...urce_dtype = positional_embeddings.dtype          resulted_positional_embeddings = torch.empty(             (batch_size, max_lengt...

[View in documentation](modular_siglip2.py_docs.md)

### `return_loss`

Occurrences: 3

Context: ...n_ids: Optional[torch.LongTensor] = None,         return_loss: Optional[bool] = None,         output_attentions...

[View in documentation](modular_siglip2.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...aw)          >>> inputs = processor(images=image, return_tensors="pt")          >>> outputs = model(**inputs)     ...

[View in documentation](modular_siglip2.py_docs.md)

### `seq_len`

Occurrences: 1

Context: ...= "flash_attention_2":             # [batch_size, seq_len] -> [batch_size, 1, tgt_seq_len, src_seq_len]    ...

[View in documentation](modular_siglip2.py_docs.md)

### `sequence_output`

Occurrences: 7

Context: ...n_states=output_hidden_states,         )          sequence_output = outputs.last_hidden_state          # average po...

[View in documentation](modular_siglip2.py_docs.md)

### `source_dtype`

Occurrences: 3

Context: ...bed_dim = positional_embeddings.shape[-1]         source_dtype = positional_embeddings.dtype          resulted_p...

[View in documentation](modular_siglip2.py_docs.md)

### `source_len`

Occurrences: 2

Context: ...tention_mask is not None:             target_len, source_len = probe.shape[1], hidden_state.shape[1]          ...

[View in documentation](modular_siglip2.py_docs.md)

### `spatial_shapes`

Occurrences: 31

Context: ...     positional_embeddings: torch.Tensor,         spatial_shapes: torch.LongTensor,         max_length: int,     )...

[View in documentation](modular_siglip2.py_docs.md)

### `src_seq_len`

Occurrences: 1

Context: ...ch_size, seq_len] -> [batch_size, 1, tgt_seq_len, src_seq_len]             encoder_attention_mask = _prepare_4d...

[View in documentation](modular_siglip2.py_docs.md)

### `target_dtype`

Occurrences: 2

Context: ...ddings to already patchified pixel values         target_dtype = self.patch_embedding.weight.dtype         patch...

[View in documentation](modular_siglip2.py_docs.md)

### `target_height`

Occurrences: 3

Context: ...            # (1, dim, height, width) -> (1, dim, target_height, target_width)             height, width = spatia...

[View in documentation](modular_siglip2.py_docs.md)

### `target_len`

Occurrences: 4

Context: ...       if attention_mask is not None:             target_len, source_len = probe.shape[1], hidden_state.shape[...

[View in documentation](modular_siglip2.py_docs.md)

### `target_width`

Occurrences: 3

Context: ...1, dim, height, width) -> (1, dim, target_height, target_width)             height, width = spatial_shapes[i]   ...

[View in documentation](modular_siglip2.py_docs.md)

### `text_embeds`

Occurrences: 10

Context: ...age_embeds = vision_outputs.pooler_output         text_embeds = text_outputs.pooler_output          # normalize...

[View in documentation](modular_siglip2.py_docs.md)

### `text_model`

Occurrences: 1

Context: ...  text_outputs: BaseModelOutputWithPooling = self.text_model(             input_ids=input_ids,             att...

[View in documentation](modular_siglip2.py_docs.md)

### `text_model_output`

Occurrences: 1

Context: ...           image_embeds=image_embeds,             text_model_output=text_outputs,             vision_model_output=vis...

[View in documentation](modular_siglip2.py_docs.md)

### `text_outputs`

Occurrences: 3

Context: ...n_states=output_hidden_states,         )          text_outputs: BaseModelOutputWithPooling = self.text_model(   ...

[View in documentation](modular_siglip2.py_docs.md)

### `tgt_seq_len`

Occurrences: 1

Context: ...       # [batch_size, seq_len] -> [batch_size, 1, tgt_seq_len, src_seq_len]             encoder_attention_mask ...

[View in documentation](modular_siglip2.py_docs.md)

### `tie_last_hidden_states`

Occurrences: 1

Context: ...nd `pixel_attention_mask`     @check_model_inputs(tie_last_hidden_states=False)     @auto_docstring     def forward(      ...

[View in documentation](modular_siglip2.py_docs.md)

### `torch`

Occurrences: 64

Context: ... the License. from typing import Optional  import torch import torch.nn as nn import torch.nn.functional ...

[View in documentation](modular_siglip2.py_docs.md)

### `torch.nn`

Occurrences: 3

Context: ... from typing import Optional  import torch import torch.nn as nn import torch.nn.functional as F  from trans...

[View in documentation](modular_siglip2.py_docs.md)

### `torch.nn.functional`

Occurrences: 2

Context: ...tional  import torch import torch.nn as nn import torch.nn.functional as F  from transformers.models.siglip.configurati...

[View in documentation](modular_siglip2.py_docs.md)

### `transformers`

Occurrences: 8

Context: ...ch.nn as nn import torch.nn.functional as F  from transformers.models.siglip.configuration_siglip import SiglipC...

[View in documentation](modular_siglip2.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ... import AutoProcessor, AutoModel         >>> from transformers.image_utils import load_image          >>> url = "http://imag...

[View in documentation](modular_siglip2.py_docs.md)

### `transformers.models.siglip.configuration_siglip`

Occurrences: 1

Context: ...ch.nn as nn import torch.nn.functional as F  from transformers.models.siglip.configuration_siglip import SiglipConfig, SiglipTextConfig, SiglipVisi...

[View in documentation](modular_siglip2.py_docs.md)

### `transformers.models.siglip.modeling_siglip`

Occurrences: 1

Context: ...Config, SiglipTextConfig, SiglipVisionConfig from transformers.models.siglip.modeling_siglip import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modular_siglip2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import Optional  import torch import torch.nn as ...

[View in documentation](modular_siglip2.py_docs.md)

### `use_head`

Occurrences: 1

Context: ...f.head(last_hidden_state, attention_mask) if self.use_head else None          return BaseModelOutputWithPool...

[View in documentation](modular_siglip2.py_docs.md)

### `vision_model`

Occurrences: 4

Context: ...ooled features         ```"""         return self.vision_model(             pixel_values=pixel_values,          ...

[View in documentation](modular_siglip2.py_docs.md)

### `vision_model_output`

Occurrences: 1

Context: ...      text_model_output=text_outputs,             vision_model_output=vision_outputs,         )   class Siglip2ForImage...

[View in documentation](modular_siglip2.py_docs.md)

### `vision_outputs`

Occurrences: 5

Context: ...eatures(**inputs)         ```         """         vision_outputs: BaseModelOutputWithPooling = self.vision_model( ...

[View in documentation](modular_siglip2.py_docs.md)

