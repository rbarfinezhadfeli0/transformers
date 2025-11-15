# Keywords: modeling_flava.py

**File**: `src/transformers/models/flava/modeling_flava.py`
**Keywords extracted**: 363

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_flava.py_docs.md)

### `AutoImageProcessor`

Occurrences: 6

Context: ...es. Codebook pixel values can be obtained using [`AutoImageProcessor`] by passing                 `return_codebook_pix...

[View in documentation](modeling_flava.py_docs.md)

### `AutoProcessor`

Occurrences: 9

Context: ...import torch         >>> from transformers import AutoProcessor, FlavaModel          >>> model = FlavaModel.from_...

[View in documentation](modeling_flava.py_docs.md)

### `AutoTokenizer`

Occurrences: 5

Context: ...n the vocabulary. Indices can be obtained using [`AutoTokenizer`]. See             [`PreTrainedTokenizer.encode`]...

[View in documentation](modeling_flava.py_docs.md)

### `BaseModelOutput`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling from ...modeling_util...

[View in documentation](modeling_flava.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 27

Context: ... from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_flava.py_docs.md)

### `BertModel`

Occurrences: 1

Context: ... attention mask is (precomputed for all layers in BertModel forward() function)             attention_scores ...

[View in documentation](modeling_flava.py_docs.md)

### `BoolTensor`

Occurrences: 7

Context: ...h.Tensor,         bool_masked_pos: Optional[torch.BoolTensor] = None,         interpolate_pos_encoding: bool =...

[View in documentation](modeling_flava.py_docs.md)

### `DALL`

Occurrences: 3

Context: ...red by DALLE Encoder in https://github.com/openai/DALL-E/blob/5be4b236bc3ade6943662354117a0e83752cc322/d...

[View in documentation](modeling_flava.py_docs.md)

### `DataCollatorForMaskedLanguageModeling`

Occurrences: 1

Context: ... using [`AutoTokenizer`] along with             [`DataCollatorForMaskedLanguageModeling`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_flava.py_docs.md)

### `FLAVA`

Occurrences: 13

Context: ...s and # limitations under the License. """PyTorch FLAVA model."""  import collections import math from co...

[View in documentation](modeling_flava.py_docs.md)

### `FlavaAttention`

Occurrences: 2

Context: ...den_states)          return hidden_states   class FlavaAttention(nn.Module):     def __init__(self, config: FlavaP...

[View in documentation](modeling_flava.py_docs.md)

### `FlavaConfig`

Occurrences: 6

Context: ... torch_int from .configuration_flava import (     FlavaConfig,     FlavaImageCodebookConfig,     FlavaImageConf...

[View in documentation](modeling_flava.py_docs.md)

### `FlavaEncoder`

Occurrences: 4

Context: ...utput,) + outputs          return outputs   class FlavaEncoder(nn.Module):     def __init__(self, config: FlavaC...

[View in documentation](modeling_flava.py_docs.md)

### `FlavaForPreTraining`

Occurrences: 8

Context: ...o_docstring(     custom_intro="""     Output from FlavaForPreTraining containing embeddings, and outputs from individua...

[View in documentation](modeling_flava.py_docs.md)

### `FlavaForPreTrainingOutput`

Occurrences: 3

Context: ...d `text_embeddings` respectively.     """ ) class FlavaForPreTrainingOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_flava.py_docs.md)

### `FlavaGlobalContrastiveHead`

Occurrences: 2

Context: ...self.seq_relationship(x)         return x   class FlavaGlobalContrastiveHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_flava.py_docs.md)

### `FlavaITMHead`

Occurrences: 2

Context: ...     x = self.decoder(x)         return x   class FlavaITMHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_flava.py_docs.md)

### `FlavaImageCodebook`

Occurrences: 9

Context: ...to get image tokens for an image.     """ ) class FlavaImageCodebook(FlavaPreTrainedModel):     base_model_prefix = ""...

[View in documentation](modeling_flava.py_docs.md)

### `FlavaImageCodebookBlock`

Occurrences: 3

Context: ...torch.Tensor:         return self.path(x)   class FlavaImageCodebookBlock(nn.Module):     def __init__(self, in_size: int, ...

[View in documentation](modeling_flava.py_docs.md)

### `FlavaImageCodebookConfig`

Occurrences: 3

Context: ...configuration_flava import (     FlavaConfig,     FlavaImageCodebookConfig,     FlavaImageConfig,     FlavaMultimodalConfig,...

[View in documentation](modeling_flava.py_docs.md)

### `FlavaImageCodebookLayerGroup`

Occurrences: 5

Context: ...th(x) + self.post_gain * self.res_path(x)   class FlavaImageCodebookLayerGroup(nn.Module):     def __init__(self, num_blocks: in...

[View in documentation](modeling_flava.py_docs.md)

### `FlavaImageCodebookResPath`

Occurrences: 2

Context: ...modal_output=multimodal_output,         )   class FlavaImageCodebookResPath(nn.Module):     def __init__(self, in_size: int, ...

[View in documentation](modeling_flava.py_docs.md)

### `FlavaImageConfig`

Occurrences: 7

Context: ...   FlavaConfig,     FlavaImageCodebookConfig,     FlavaImageConfig,     FlavaMultimodalConfig,     FlavaTextConfig, ...

[View in documentation](modeling_flava.py_docs.md)

### `FlavaImageEmbeddings`

Occurrences: 3

Context: ...lob/master/timm/models/image_transformer.py class FlavaImageEmbeddings(nn.Module):     """     Construct the CLS token, ...

[View in documentation](modeling_flava.py_docs.md)

### `FlavaImageModel`

Occurrences: 11

Context: ...ddings which are basically the pooled output of [`FlavaImageModel`].     image_output (`BaseModelOutputWithPooling`...

[View in documentation](modeling_flava.py_docs.md)

### `FlavaImageProcessor`

Occurrences: 2

Context: ...             `return_codebook_pixels=True`. See [`FlavaImageProcessor.__call__`] for details.          Examples:       ...

[View in documentation](modeling_flava.py_docs.md)

### `FlavaIntermediate`

Occurrences: 2

Context: ... if we output them         return outputs   class FlavaIntermediate(nn.Module):     def __init__(self, config: FlavaP...

[View in documentation](modeling_flava.py_docs.md)

### `FlavaLayer`

Occurrences: 3

Context: ...    """     The residual connection is defined in FlavaLayer (same as ViTLayer) instead of here (as is the cas...

[View in documentation](modeling_flava.py_docs.md)

### `FlavaLosses`

Occurrences: 5

Context: ...etraining losses from FLAVA model     """ ) class FlavaLosses(ModelOutput):     r"""     mim (`torch.FloatTenso...

[View in documentation](modeling_flava.py_docs.md)

### `FlavaMaskedPredictionHead`

Occurrences: 6

Context: ...nit_weights(module)         if isinstance(module, FlavaMaskedPredictionHead):             init.zeros_(module.bias)         el...

[View in documentation](modeling_flava.py_docs.md)

### `FlavaModel`

Occurrences: 14

Context: ...o_docstring(     custom_intro="""     Output from FlavaModel containing embeddings and outputs from individual...

[View in documentation](modeling_flava.py_docs.md)

### `FlavaModelOutput`

Occurrences: 2

Context: ...d `text_embeddings` respectively.     """ ) class FlavaModelOutput(ModelOutput):     r"""     image_embeddings (`tor...

[View in documentation](modeling_flava.py_docs.md)

### `FlavaMultimodalConfig`

Occurrences: 6

Context: ...avaImageCodebookConfig,     FlavaImageConfig,     FlavaMultimodalConfig,     FlavaTextConfig, )   logger = logging.get_lo...

[View in documentation](modeling_flava.py_docs.md)

### `FlavaMultimodalModel`

Occurrences: 8

Context: ...s `None` or `False`):         The output of the [`FlavaMultimodalModel`].     """      image_embeddings: Optional[torch....

[View in documentation](modeling_flava.py_docs.md)

### `FlavaOutput`

Occurrences: 3

Context: ...den_states)          return hidden_states   class FlavaOutput(nn.Module):     def __init__(self, config: FlavaP...

[View in documentation](modeling_flava.py_docs.md)

### `FlavaPooler`

Occurrences: 5

Context: ... attentions=all_self_attentions         )   class FlavaPooler(nn.Module):     def __init__(self, config: FlavaP...

[View in documentation](modeling_flava.py_docs.md)

### `FlavaPossibleConfigs`

Occurrences: 8

Context: ...ALE_CLAMP_MIN = 0 LOGIT_SCALE_CLAMP_MAX = 4.6052  FlavaPossibleConfigs = Union[FlavaTextConfig, FlavaImageConfig, FlavaM...

[View in documentation](modeling_flava.py_docs.md)

### `FlavaPreTrainedModel`

Occurrences: 8

Context: ...     return pooled_output   @auto_docstring class FlavaPreTrainedModel(PreTrainedModel):     config: FlavaConfig     bas...

[View in documentation](modeling_flava.py_docs.md)

### `FlavaPredictionHeadTransform`

Occurrences: 2

Context: ...         return self.blocks(pixel_values)   class FlavaPredictionHeadTransform(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_flava.py_docs.md)

### `FlavaSelfAttention`

Occurrences: 2

Context: ...out(embeddings)         return embeddings   class FlavaSelfAttention(nn.Module):     def __init__(self, config: FlavaP...

[View in documentation](modeling_flava.py_docs.md)

### `FlavaSelfOutput`

Occurrences: 2

Context: ... (context_layer,)          return outputs   class FlavaSelfOutput(nn.Module):     """     The residual connection i...

[View in documentation](modeling_flava.py_docs.md)

### `FlavaTextConfig`

Occurrences: 6

Context: ... FlavaImageConfig,     FlavaMultimodalConfig,     FlavaTextConfig, )   logger = logging.get_logger(__name__)  _CHEC...

[View in documentation](modeling_flava.py_docs.md)

### `FlavaTextEmbeddings`

Occurrences: 2

Context: ...atten(2).transpose(1, 2)         return x   class FlavaTextEmbeddings(nn.Module):     """Construct the embeddings from ...

[View in documentation](modeling_flava.py_docs.md)

### `FlavaTextModel`

Occurrences: 14

Context: ...ddings which are basically the pooled output of [`FlavaTextModel`].     text_output (`BaseModelOutputWithPooling`,...

[View in documentation](modeling_flava.py_docs.md)

### `FloatTensor`

Occurrences: 59

Context: ...delOutput):     r"""     image_embeddings (`torch.FloatTensor` of shape `(batch_size, output_dim)`, *optional*,...

[View in documentation](modeling_flava.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_flava.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...8 # Copyright 2022 Meta Platforms authors and The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modeling_flava.py_docs.md)

### `Image`

Occurrences: 12

Context: ... is absent and `mim_weight` > 0.):         Masked Image Modeling loss as used in BeIT calculated only for...

[View in documentation](modeling_flava.py_docs.md)

### `LayerNorm`

Occurrences: 12

Context: ...ype_vocab_size, config.hidden_size)          self.LayerNorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_flava.py_docs.md)

### `LongTensor`

Occurrences: 17

Context: ...hPooling]:         r"""         input_ids (`torch.LongTensor` of shape `(batch_size, text_seq_length)`):      ...

[View in documentation](modeling_flava.py_docs.md)

### `ModelOutput`

Occurrences: 4

Context: ...utils import PreTrainedModel from ...utils import ModelOutput, auto_docstring, filter_out_non_signature_kwargs,...

[View in documentation](modeling_flava.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...     self.config = config         self.layer = nn.ModuleList([FlavaLayer(config) for _ in range(config.num_hid...

[View in documentation](modeling_flava.py_docs.md)

### `OrderedDict`

Occurrences: 5

Context: ...t collections import math from collections import OrderedDict from dataclasses import dataclass from typing imp...

[View in documentation](modeling_flava.py_docs.md)

### `PatchEmbeddings`

Occurrences: 3

Context: ...k_token else None         self.patch_embeddings = PatchEmbeddings(             image_size=config.image_size,       ...

[View in documentation](modeling_flava.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...elOutputWithPooling from ...modeling_utils import PreTrainedModel from ...utils import ModelOutput, auto_docstring,...

[View in documentation](modeling_flava.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 10

Context: ...tained using [`AutoTokenizer`]. See             [`PreTrainedTokenizer.encode`] and [`PreTrainedTokenizer.__call__`] for...

[View in documentation](modeling_flava.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch FLAVA model."""  import collections import math f...

[View in documentation](modeling_flava.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ...image_codebook is None:                     raise RuntimeError(                         "`return_loss` is set to...

[View in documentation](modeling_flava.py_docs.md)

### `TypeError`

Occurrences: 3

Context: ....text_config, FlavaTextConfig):             raise TypeError(                 "config.text_config is expected ...

[View in documentation](modeling_flava.py_docs.md)

### `ValueError`

Occurrences: 8

Context: ...idth != self.image_size[1]:                 raise ValueError(                     f"Input image size ({height}...

[View in documentation](modeling_flava.py_docs.md)

### `__init__`

Occurrences: 48

Context: ...Optionally, also the mask token.     """      def __init__(self, config: FlavaImageConfig, use_mask_token: b...

[View in documentation](modeling_flava.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...heckpointing = True      @torch.no_grad()     def _init_weights(self, module: Union[nn.Linear, nn.Conv2d, nn.Laye...

[View in documentation](modeling_flava.py_docs.md)

### `_resize_to_2d`

Occurrences: 7

Context: ...imodal_encoder          self.post_init()      def _resize_to_2d(self, x: torch.Tensor):         if x.dim() > 2:  ...

[View in documentation](modeling_flava.py_docs.md)

### `add_pooling_layer`

Occurrences: 9

Context: ...     def __init__(self, config: FlavaImageConfig, add_pooling_layer: bool = True):         r"""         add_pooling_l...

[View in documentation](modeling_flava.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...w_width),             mode="bicubic",             align_corners=False,         )          patch_pos_embed = patch...

[View in documentation](modeling_flava.py_docs.md)

### `all_gather`

Occurrences: 6

Context: ...               # `torch.distributed.nn.functional.all_gather` does backprop on all active workers             ...

[View in documentation](modeling_flava.py_docs.md)

### `all_head_size`

Occurrences: 5

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_flava.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...,     ) -> Union[tuple, BaseModelOutput]:         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_flava.py_docs.md)

### `all_none`

Occurrences: 6

Context: ...text: Optional[torch.FloatTensor] = None      def all_none(self) -> bool:         all_none = True         fo...

[View in documentation](modeling_flava.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          for ...

[View in documentation](modeling_flava.py_docs.md)

### `attention_head_size`

Occurrences: 6

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_flava.py_docs.md)

### `attention_mask`

Occurrences: 42

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_flava.py_docs.md)

### `attention_mask_image`

Occurrences: 2

Context: ...                     seq_len += 1                 attention_mask_image = torch.ones(batch_size, seq_len, device=image_mm...

[View in documentation](modeling_flava.py_docs.md)

### `attention_multimodal`

Occurrences: 3

Context: ...evice=image_mm_projection.device)                 attention_multimodal = torch.cat([attention_mask_image, attention_mask...

[View in documentation](modeling_flava.py_docs.md)

### `attention_output`

Occurrences: 4

Context: ...t_attentions=output_attentions         )          attention_output = self.output(self_outputs[0], hidden_states)    ...

[View in documentation](modeling_flava.py_docs.md)

### `attention_probs`

Occurrences: 5

Context: ...ze the attention scores to probabilities.         attention_probs = nn.functional.softmax(attention_scores, dim=-1)...

[View in documentation](modeling_flava.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...v_bias)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)      def forward(         self,         hidden_s...

[View in documentation](modeling_flava.py_docs.md)

### `attention_scores`

Occurrences: 6

Context: ...nd "key" to get the raw attention scores.         attention_scores = torch.matmul(query_layer, key_layer.transpose(-...

[View in documentation](modeling_flava.py_docs.md)

### `auto_docstring`

Occurrences: 18

Context: ...PreTrainedModel from ...utils import ModelOutput, auto_docstring, filter_out_non_signature_kwargs, logging, torch_...

[View in documentation](modeling_flava.py_docs.md)

### `base_model_prefix`

Occurrences: 5

Context: ...del(PreTrainedModel):     config: FlavaConfig     base_model_prefix = "flava"     input_modalities = ["image", "text"...

[View in documentation](modeling_flava.py_docs.md)

### `batch_size`

Occurrences: 53

Context: ... image_embeddings (`torch.FloatTensor` of shape `(batch_size, output_dim)`, *optional*, returned when `pixel_v...

[View in documentation](modeling_flava.py_docs.md)

### `book_masked_pos`

Occurrences: 2

Context: ...:         The logits for MIM unimodal loss. Uses `book_masked_pos` to get masked patches. The flattened output is  ...

[View in documentation](modeling_flava.py_docs.md)

### `bool_masked_pos`

Occurrences: 35

Context: ...y the pooled output of [`FlavaImageModel`]. Uses `bool_masked_pos`         to create masked images.     image_maske...

[View in documentation](modeling_flava.py_docs.md)

### `buffered_token_type_ids`

Occurrences: 2

Context: ... hasattr(self, "token_type_ids"):                 buffered_token_type_ids = self.token_type_ids[:, :seq_length]            ...

[View in documentation](modeling_flava.py_docs.md)

### `buffered_token_type_ids_expanded`

Occurrences: 2

Context: ...lf.token_type_ids[:, :seq_length]                 buffered_token_type_ids_expanded = buffered_token_type_ids.expand(input_shape[0], ...

[View in documentation](modeling_flava.py_docs.md)

### `ce_ignore_index`

Occurrences: 8

Context: ...t = config.global_contrastive_weight         self.ce_ignore_index = config.ce_ignore_index         self.itm_weight ...

[View in documentation](modeling_flava.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 2

Context: ... -> None:         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_flava.py_docs.md)

### `class_pos_embed`

Occurrences: 2

Context: ...         return self.position_embeddings          class_pos_embed = self.position_embeddings[:, :1]         patch_p...

[View in documentation](modeling_flava.py_docs.md)

### `cls_token`

Occurrences: 6

Context: ... use_mask_token or config.mask_token         self.cls_token = nn.Parameter(torch.zeros(1, 1, config.hidden_si...

[View in documentation](modeling_flava.py_docs.md)

### `cls_tokens`

Occurrences: 4

Context: ... [CLS] token to the embedded patch tokens         cls_tokens = self.cls_token.expand(batch_size, -1, -1)      ...

[View in documentation](modeling_flava.py_docs.md)

### `codebook_pixel_value`

Occurrences: 1

Context: ...      raise ValueError(                         "`codebook_pixel_value` are required to generate `mim_labels` if loss is...

[View in documentation](modeling_flava.py_docs.md)

### `codebook_pixel_values`

Occurrences: 6

Context: ...t")         >>> inputs = dict(pixel_values=inputs.codebook_pixel_values)          >>> outputs = model.get_codebook_indice...

[View in documentation](modeling_flava.py_docs.md)

### `collections`

Occurrences: 4

Context: ...r the License. """PyTorch FLAVA model."""  import collections import math from collections import OrderedDict f...

[View in documentation](modeling_flava.py_docs.md)

### `configuration_flava`

Occurrences: 1

Context: ...ut_non_signature_kwargs, logging, torch_int from .configuration_flava import (     FlavaConfig,     FlavaImageCodebookC...

[View in documentation](modeling_flava.py_docs.md)

### `context_layer`

Occurrences: 8

Context: ...on_probs = self.dropout(attention_probs)          context_layer = torch.matmul(attention_probs, value_layer)     ...

[View in documentation](modeling_flava.py_docs.md)

### `contrastive_logits_per_image`

Occurrences: 3

Context: ... loss is calculated on masked pairs in FLAVA.     contrastive_logits_per_image (`torch.FloatTensor` of shape `(image_batch_size,...

[View in documentation](modeling_flava.py_docs.md)

### `contrastive_logits_per_text`

Occurrences: 3

Context: ...s is calculated on unmasked images and texts.     contrastive_logits_per_text (`torch.FloatTensor` of shape `(text_batch_size, ...

[View in documentation](modeling_flava.py_docs.md)

### `cross_entropy`

Occurrences: 7

Context: ...oss:                     mim_loss = nn.functional.cross_entropy(                         mim_logits.view(-1, self...

[View in documentation](modeling_flava.py_docs.md)

### `custom_intro`

Occurrences: 5

Context: ...ltimodalConfig]   @dataclass @auto_docstring(     custom_intro="""     Output from FlavaModel containing embeddi...

[View in documentation](modeling_flava.py_docs.md)

### `dall_e`

Occurrences: 1

Context: ...L-E/blob/5be4b236bc3ade6943662354117a0e83752cc322/dall_e/encoder.py#L42 @auto_docstring(     custom_intro=...

[View in documentation](modeling_flava.py_docs.md)

### `dataclass`

Occurrences: 4

Context: ...ctions import OrderedDict from dataclasses import dataclass from typing import Any, Optional, Union  import t...

[View in documentation](modeling_flava.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...ort math from collections import OrderedDict from dataclasses import dataclass from typing import Any, Optional...

[View in documentation](modeling_flava.py_docs.md)

### `description`

Occurrences: 1

Context: ...AVA Pretraining losses. Check `FlavaLosses` class description for the information on         the keys.     imag...

[View in documentation](modeling_flava.py_docs.md)

### `embed_dim`

Occurrences: 3

Context: ...    num_channels=config.num_channels,             embed_dim=config.hidden_size,         )         num_patches...

[View in documentation](modeling_flava.py_docs.md)

### `embedding_output`

Occurrences: 4

Context: ...rror("You have to specify pixel_values")          embedding_output = self.embeddings(             pixel_values, bool...

[View in documentation](modeling_flava.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_flava.py_docs.md)

### `encoder_outputs`

Occurrences: 15

Context: ...oding=interpolate_pos_encoding         )          encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_flava.py_docs.md)

### `end_index`

Occurrences: 2

Context: ..._image = multimodal_masked_embeddings             end_index = image_masked_embeddings.size(1) - 1            ...

[View in documentation](modeling_flava.py_docs.md)

### `extended_attention_mask`

Occurrences: 4

Context: ...es(input_shape, device=input_ids.device)          extended_attention_mask: torch.Tensor = self.get_extended_attention_mask(...

[View in documentation](modeling_flava.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 3

Context: ...from ...utils import ModelOutput, auto_docstring, filter_out_non_signature_kwargs, logging, torch_int from .configuration_flava imp...

[View in documentation](modeling_flava.py_docs.md)

### `first_token_tensor`

Occurrences: 2

Context: ...rresponding         # to the first token.         first_token_tensor = hidden_states[:, 0]         pooled_output = sel...

[View in documentation](modeling_flava.py_docs.md)

### `flava_losses`

Occurrences: 6

Context: ...c_loss *= self.global_contrastive_weight          flava_losses = FlavaLosses(             mim=mim_loss,         ...

[View in documentation](modeling_flava.py_docs.md)

### `flava_masked_output`

Occurrences: 13

Context: ...             return_dict=True,         )          flava_masked_output = self.flava(             input_ids=input_ids_mas...

[View in documentation](modeling_flava.py_docs.md)

### `flava_output`

Occurrences: 14

Context: ...            input_ids_masked = input_ids          flava_output = self.flava(             input_ids=input_ids,   ...

[View in documentation](modeling_flava.py_docs.md)

### `forward`

Occurrences: 27

Context: ...lass_pos_embed, patch_pos_embed), dim=1)      def forward(         self,         pixel_values: torch.Tensor...

[View in documentation](modeling_flava.py_docs.md)

### `from`

Occurrences: 40

Context: ...h FLAVA model."""  import collections import math from collections import OrderedDict from dataclasses i...

[View in documentation](modeling_flava.py_docs.md)

### `from_pretrained`

Occurrences: 12

Context: ...essor, FlavaModel          >>> model = FlavaModel.from_pretrained("{0}")         >>> processor = AutoProcessor.from...

[View in documentation](modeling_flava.py_docs.md)

### `gc_labels`

Occurrences: 5

Context: ...)              logits_per_image, logits_per_text, gc_labels = self.global_contrastive_head(                 i...

[View in documentation](modeling_flava.py_docs.md)

### `gc_loss`

Occurrences: 4

Context: ...oss = mlm_loss = mmm_text_loss = mmm_image_loss = gc_loss = itm_loss = None         mim_logits = mlm_logits...

[View in documentation](modeling_flava.py_docs.md)

### `gc_loss_image`

Occurrences: 2

Context: ...ask]              if return_loss:                 gc_loss_image = nn.functional.cross_entropy(logits_per_image, g...

[View in documentation](modeling_flava.py_docs.md)

### `gc_loss_text`

Occurrences: 2

Context: ...ropy(logits_per_image, gc_labels)                 gc_loss_text = nn.functional.cross_entropy(logits_per_text, gc...

[View in documentation](modeling_flava.py_docs.md)

### `get_codebook_indices`

Occurrences: 4

Context: ... vocab. Used to generate labels for MIM. Use     `get_codebook_indices` to get image tokens for an image.     """ ) clas...

[View in documentation](modeling_flava.py_docs.md)

### `get_codebook_probs`

Occurrences: 1

Context: ...   return torch.argmax(z_logits, axis=1)      def get_codebook_probs(self, pixel_values: torch.Tensor) -> torch.Tensor...

[View in documentation](modeling_flava.py_docs.md)

### `get_extended_attention_mask`

Occurrences: 2

Context: ...     extended_attention_mask: torch.Tensor = self.get_extended_attention_mask(             attention_mask, input_shape, input_i...

[View in documentation](modeling_flava.py_docs.md)

### `get_image_features`

Occurrences: 2

Context: ...on_signature_kwargs()     @auto_docstring     def get_image_features(         self,         pixel_values: torch.Tensor...

[View in documentation](modeling_flava.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...ayer else None          self.post_init()      def get_input_embeddings(self) -> nn.Module:         return self.embedding...

[View in documentation](modeling_flava.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...Config,     FlavaTextConfig, )   logger = logging.get_logger(__name__)  _CHECKPOINT_FOR_CODEBOOK_DOC = "facebo...

[View in documentation](modeling_flava.py_docs.md)

### `get_rank`

Occurrences: 1

Context: ...    labels = local_batch_size * torch.distributed.get_rank() + torch.arange(                 local_batch_siz...

[View in documentation](modeling_flava.py_docs.md)

### `get_text_features`

Occurrences: 2

Context: ...on_signature_kwargs()     @auto_docstring     def get_text_features(         self,         input_ids: torch.Tensor,  ...

[View in documentation](modeling_flava.py_docs.md)

### `get_world_size`

Occurrences: 1

Context: ...ize(0)             world_size = torch.distributed.get_world_size()              if self.global_backprop_contrastiv...

[View in documentation](modeling_flava.py_docs.md)

### `global_backprop_contrastive`

Occurrences: 3

Context: ...nit__()         self.config = config         self.global_backprop_contrastive = config.global_backprop_contrastive      def for...

[View in documentation](modeling_flava.py_docs.md)

### `global_contrastive`

Occurrences: 3

Context: ... calculated on         masked pairs in FLAVA.     global_contrastive (`torch.FloatTensor` of shape `(1,)`, *optional*,...

[View in documentation](modeling_flava.py_docs.md)

### `global_contrastive_head`

Occurrences: 2

Context: ...edPredictionHead(config.text_config)         self.global_contrastive_head = FlavaGlobalContrastiveHead(config)          sel...

[View in documentation](modeling_flava.py_docs.md)

### `global_contrastive_weight`

Occurrences: 5

Context: ...n `input_ids` and `pixel_values` are present and `global_contrastive_weight` > 0.):         Contrastive loss for image-text s...

[View in documentation](modeling_flava.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      def forward(         self,         h...

[View in documentation](modeling_flava.py_docs.md)

### `hid_size`

Occurrences: 7

Context: ...nt, **kwargs):         super().__init__()         hid_size = out_size // 4          path = OrderedDict()    ...

[View in documentation](modeling_flava.py_docs.md)

### `hidden_act`

Occurrences: 6

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_flava.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...n_size))         self.dropout = nn.Dropout(config.hidden_dropout_prob)         self.patch_size = config.patch_size     ...

[View in documentation](modeling_flava.py_docs.md)

### `hidden_size`

Occurrences: 47

Context: ...cls_token = nn.Parameter(torch.zeros(1, 1, config.hidden_size))         self.mask_token = nn.Parameter(torch.ze...

[View in documentation](modeling_flava.py_docs.md)

### `hidden_states`

Occurrences: 67

Context: ...out_prob)      def forward(         self,         hidden_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modeling_flava.py_docs.md)

### `id_path`

Occurrences: 3

Context: ...         if in_size != out_size:             self.id_path = nn.Conv2d(in_size, out_size, kernel_size=1, pad...

[View in documentation](modeling_flava.py_docs.md)

### `image_attention_mask`

Occurrences: 9

Context: ...n_ids: Optional[torch.LongTensor] = None,         image_attention_mask: Optional[torch.Tensor] = None,         skip_mult...

[View in documentation](modeling_flava.py_docs.md)

### `image_batch_size`

Occurrences: 2

Context: ..._logits_per_image (`torch.FloatTensor` of shape `(image_batch_size, text_batch_size)`):         The scaled dot produ...

[View in documentation](modeling_flava.py_docs.md)

### `image_codebook`

Occurrences: 9

Context: ...   }      def __init__(self, config: FlavaConfig, image_codebook: Optional[nn.Module] = None):         r"""       ...

[View in documentation](modeling_flava.py_docs.md)

### `image_codebook_config`

Occurrences: 2

Context: ...ise, it will be initialized using the             image_codebook_config defined in the config first as the first paramete...

[View in documentation](modeling_flava.py_docs.md)

### `image_config`

Occurrences: 12

Context: ..."             )          if not isinstance(config.image_config, FlavaImageConfig):             raise TypeError( ...

[View in documentation](modeling_flava.py_docs.md)

### `image_embedding`

Occurrences: 4

Context: ...al.normalize(text_embedding, dim=-1)              image_embedding = self.flava.image_projection(image_embeddings[:,...

[View in documentation](modeling_flava.py_docs.md)

### `image_embeddings`

Occurrences: 36

Context: ...outputs from individual encoders.      Note that `image_embeddings` and `text_embeddigns` returned are similar to po...

[View in documentation](modeling_flava.py_docs.md)

### `image_embeddings_all`

Occurrences: 7

Context: ...e(0), device=image_embeddings.device)             image_embeddings_all = [image_embeddings]             text_embeddings_...

[View in documentation](modeling_flava.py_docs.md)

### `image_features`

Occurrences: 4

Context: ...d which aren't (0).          Returns:             image_features (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_flava.py_docs.md)

### `image_hidden_size`

Occurrences: 3

Context: ...idden_size = text_config.hidden_size         self.image_hidden_size = image_config.hidden_size         self.mm_hidden...

[View in documentation](modeling_flava.py_docs.md)

### `image_masked_embeddings`

Occurrences: 10

Context: ...  The output of the [`FlavaMultimodalModel`].     image_masked_embeddings (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_flava.py_docs.md)

### `image_masked_output`

Occurrences: 4

Context: ..._masked_pos`         to create masked images.     image_masked_output (`BaseModelOutputWithPooling`, *optional*, return...

[View in documentation](modeling_flava.py_docs.md)

### `image_mm_projection`

Occurrences: 6

Context: ...ddings = None         image_states = None         image_mm_projection = None         image_output = None         if pix...

[View in documentation](modeling_flava.py_docs.md)

### `image_model`

Occurrences: 4

Context: ...ining checkpoints.     base_model_prefix = "flava.image_model"     main_input_name = "pixel_values"     input_m...

[View in documentation](modeling_flava.py_docs.md)

### `image_num_patches`

Occurrences: 10

Context: ...ed_pos (`torch.BoolTensor` of shape `(batch_size, image_num_patches)`):             Boolean masked positions. Indicat...

[View in documentation](modeling_flava.py_docs.md)

### `image_output`

Occurrences: 20

Context: ...lly the pooled output of [`FlavaImageModel`].     image_output (`BaseModelOutputWithPooling`, *optional*, return...

[View in documentation](modeling_flava.py_docs.md)

### `image_outputs`

Occurrences: 2

Context: ...eatures(**inputs)         ```         """         image_outputs: BaseModelOutputWithPooling = self.image_model(  ...

[View in documentation](modeling_flava.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...ned("{_CHECKPOINT_FOR_CODEBOOK_DOC}")         >>> image_processor = AutoImageProcessor.from_pretrained("{_CHECKPOIN...

[View in documentation](modeling_flava.py_docs.md)

### `image_projection`

Occurrences: 7

Context: ...ontrastive loss or retrieval use a FLAVA model's `image_projection` and     `text_projection` layers on `image_embed...

[View in documentation](modeling_flava.py_docs.md)

### `image_size`

Occurrences: 15

Context: ...f.patch_embeddings = PatchEmbeddings(             image_size=config.image_size,             patch_size=config....

[View in documentation](modeling_flava.py_docs.md)

### `image_states`

Occurrences: 3

Context: ...s=True`")         image_embeddings = None         image_states = None         image_mm_projection = None        ...

[View in documentation](modeling_flava.py_docs.md)

### `image_to_mm_projection`

Occurrences: 2

Context: ...elf.config.logit_scale_init_value))          self.image_to_mm_projection = nn.Linear(self.image_hidden_size, self.mm_hidde...

[View in documentation](modeling_flava.py_docs.md)

### `image_transformer`

Occurrences: 2

Context: ...tman/pytorch-image-models/blob/master/timm/models/image_transformer.py class FlavaImageEmbeddings(nn.Module):     """...

[View in documentation](modeling_flava.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ocessor, FlavaModel         >>> from transformers.image_utils import load_image          >>> model = FlavaModel...

[View in documentation](modeling_flava.py_docs.md)

### `image_vocab_size`

Occurrences: 7

Context: ...Tensor` of shape `(batch_size, num_image_patches, image_vocab_size)` or of shape `(total_masked_patches, image_vocab...

[View in documentation](modeling_flava.py_docs.md)

### `in_size`

Occurrences: 8

Context: ...odebookResPath(nn.Module):     def __init__(self, in_size: int, out_size: int, **kwargs):         super()._...

[View in documentation](modeling_flava.py_docs.md)

### `individual`

Occurrences: 2

Context: ...FlavaModel containing embeddings and outputs from individual encoders.      Note that `image_embeddings` and `...

[View in documentation](modeling_flava.py_docs.md)

### `inference_mode`

Occurrences: 2

Context: ...tensors="pt"         ... )         >>> with torch.inference_mode():         ...     text_features = model.get_text...

[View in documentation](modeling_flava.py_docs.md)

### `init_codebook`

Occurrences: 2

Context: ...        if self.image_codebook is None and config.init_codebook:             self.image_codebook = FlavaImageCode...

[View in documentation](modeling_flava.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_flava.py_docs.md)

### `input_channels`

Occurrences: 5

Context: ... self.num_groups = config.num_groups         self.input_channels = config.input_channels         self.num_blocks_p...

[View in documentation](modeling_flava.py_docs.md)

### `input_ids`

Occurrences: 40

Context: ...ch_size, output_dim)`, *optional*, returned when `input_ids` are present):         The text embeddings which ...

[View in documentation](modeling_flava.py_docs.md)

### `input_ids_masked`

Occurrences: 21

Context: ...hen `mim_labels` and `pixel_values` are present, `input_ids_masked` is absent and `mim_weight` > 0.):         Masked...

[View in documentation](modeling_flava.py_docs.md)

### `input_modalities`

Occurrences: 4

Context: ...: FlavaConfig     base_model_prefix = "flava"     input_modalities = ["image", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_flava.py_docs.md)

### `input_shape`

Occurrences: 7

Context: ...ds: Optional[torch.Tensor] = None,     ):         input_shape = input_ids.size()         seq_length = input_sha...

[View in documentation](modeling_flava.py_docs.md)

### `input_tensor`

Occurrences: 3

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_flava.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...h.long, device=self.position_ids.device)          inputs_embeds = self.word_embeddings(input_ids)         token_t...

[View in documentation](modeling_flava.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_flava.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_flava.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 15

Context: ...ransformers.models.vit.modeling_vit.ViTEmbeddings.interpolate_pos_encoding     def interpolate_pos_encoding(self, embeddings...

[View in documentation](modeling_flava.py_docs.md)

### `is_available`

Occurrences: 1

Context: ...exp(logit_scale)         if not torch.distributed.is_available() or not torch.distributed.is_initialized():     ...

[View in documentation](modeling_flava.py_docs.md)

### `is_initialized`

Occurrences: 1

Context: ...stributed.is_available() or not torch.distributed.is_initialized():             labels = torch.arange(image_embedd...

[View in documentation](modeling_flava.py_docs.md)

### `is_tracing`

Occurrences: 1

Context: ...for dynamic input shapes         if not torch.jit.is_tracing() and num_patches == num_positions and height == ...

[View in documentation](modeling_flava.py_docs.md)

### `itm_head`

Occurrences: 2

Context: ...edPredictionHead(config.text_config)         self.itm_head = FlavaITMHead(config)         self.mmm_image_hea...

[View in documentation](modeling_flava.py_docs.md)

### `itm_labels`

Occurrences: 6

Context: ...nsor` of shape `(1,)`, *optional*, returned when `itm_labels`, `input_ids_masked`, `pixel_values` are present ...

[View in documentation](modeling_flava.py_docs.md)

### `itm_logits`

Occurrences: 8

Context: ...d` has some of             the tokens masked.     itm_logits (`torch.FloatTensor` of shape `(batch_size, 2)`, ...

[View in documentation](modeling_flava.py_docs.md)

### `itm_loss`

Occurrences: 4

Context: ...loss = mmm_text_loss = mmm_image_loss = gc_loss = itm_loss = None         mim_logits = mlm_logits = mmm_text...

[View in documentation](modeling_flava.py_docs.md)

### `itm_weight`

Occurrences: 5

Context: ...nput_ids_masked`, `pixel_values` are present and `itm_weight` > 0.):         Image Text Matching (ITM) loss ca...

[View in documentation](modeling_flava.py_docs.md)

### `kernel_size`

Occurrences: 9

Context: ...f.projection = nn.Conv2d(num_channels, embed_dim, kernel_size=patch_size, stride=patch_size)      def forward(s...

[View in documentation](modeling_flava.py_docs.md)

### `key_layer`

Occurrences: 2

Context: ...e)             .transpose(1, 2)         )         key_layer = (             self.key(hidden_states)          ...

[View in documentation](modeling_flava.py_docs.md)

### `last_hidden_state`

Occurrences: 6

Context: ...None)         return BaseModelOutput(             last_hidden_state=hidden_states, hidden_states=all_hidden_states, a...

[View in documentation](modeling_flava.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...() if output_attentions else None          for i, layer_module in enumerate(self.layer):             if output_h...

[View in documentation](modeling_flava.py_docs.md)

### `layer_norm_eps`

Occurrences: 7

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_flava.py_docs.md)

### `layer_output`

Occurrences: 6

Context: ...norm is also applied after self-attention         layer_output = self.layernorm_after(hidden_states)         lay...

[View in documentation](modeling_flava.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...all_hidden_states + (hidden_states,)              layer_outputs = layer_module(hidden_states, attention_mask, out...

[View in documentation](modeling_flava.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ...den_size, eps=config.layer_norm_eps)         self.layernorm_after = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_flava.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ...O: Check fp32 layer norm possibility         self.layernorm_before = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_flava.py_docs.md)

### `load_image`

Occurrences: 2

Context: ...         >>> from transformers.image_utils import load_image          >>> model = FlavaModel.from_pretrained("...

[View in documentation](modeling_flava.py_docs.md)

### `local_batch_size`

Occurrences: 3

Context: ...all = [text_embeddings]         else:             local_batch_size = image_embeddings.size(0)             world_size...

[View in documentation](modeling_flava.py_docs.md)

### `logit_scale`

Occurrences: 6

Context: ...e, FlavaModel):             init.constant_(module.logit_scale, self.config.logit_scale_init_value)   @auto_docs...

[View in documentation](modeling_flava.py_docs.md)

### `logit_scale_init_value`

Occurrences: 2

Context: ...   init.constant_(module.logit_scale, self.config.logit_scale_init_value)   @auto_docstring class FlavaImageModel(FlavaPre...

[View in documentation](modeling_flava.py_docs.md)

### `logits_per_image`

Occurrences: 10

Context: ...ngs_all = torch.cat(text_embeddings_all)          logits_per_image = torch.matmul(image_embeddings, text_embeddings_...

[View in documentation](modeling_flava.py_docs.md)

### `logits_per_text`

Occurrences: 8

Context: ...ddings_all.transpose(0, 1)) * temperature         logits_per_text = torch.matmul(text_embeddings, image_embeddings_...

[View in documentation](modeling_flava.py_docs.md)

### `loss_info`

Occurrences: 3

Context: ...        Total loss calculated for this model.     loss_info (`FlavaLosses`):         Detailed info for FLAVA ...

[View in documentation](modeling_flava.py_docs.md)

### `main_input_name`

Occurrences: 3

Context: ....     base_model_prefix = "flava.image_model"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_flava.py_docs.md)

### `mask_token`

Occurrences: 5

Context: ...        use_mask_token = use_mask_token or config.mask_token         self.cls_token = nn.Parameter(torch.zeros...

[View in documentation](modeling_flava.py_docs.md)

### `mask_tokens`

Occurrences: 4

Context: ...      if bool_masked_pos is not None:             mask_tokens = self.mask_token.expand(batch_size, seq_len, -1)...

[View in documentation](modeling_flava.py_docs.md)

### `masked_tokens`

Occurrences: 12

Context: ...mage[:, -mim_labels.size(1) :, :]                 masked_tokens = mim_labels.ne(self.ce_ignore_index)            ...

[View in documentation](modeling_flava.py_docs.md)

### `math`

Occurrences: 2

Context: ...yTorch FLAVA model."""  import collections import math from collections import OrderedDict from dataclas...

[View in documentation](modeling_flava.py_docs.md)

### `max_length`

Occurrences: 3

Context: ...   text=["a photo of a cat", "a photo of a dog"], max_length=77, padding="max_length", return_tensors="pt"    ...

[View in documentation](modeling_flava.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...   self.position_embeddings = nn.Embedding(config.max_position_embeddings, config.hidden_size)         self.token_type_embe...

[View in documentation](modeling_flava.py_docs.md)

### `mim_head`

Occurrences: 5

Context: ...ead.bias": "mmm_text_head.decoder.bias",         "mim_head.bias": "mim_head.decoder.bias",         "mlm_head...

[View in documentation](modeling_flava.py_docs.md)

### `mim_labels`

Occurrences: 27

Context: ...nsor` of shape `(1,)`, *optional*, returned when `mim_labels` and `pixel_values` are present, `input_ids_maske...

[View in documentation](modeling_flava.py_docs.md)

### `mim_labels_filtered`

Occurrences: 4

Context: ...m_labels.ne(self.ce_ignore_index)                 mim_labels_filtered = mim_labels[masked_tokens]                 seque...

[View in documentation](modeling_flava.py_docs.md)

### `mim_logits`

Occurrences: 9

Context: ...  The output of the [`FlavaMultimodalModel`].     mim_logits (`torch.FloatTensor` of shape `(batch_size, num_i...

[View in documentation](modeling_flava.py_docs.md)

### `mim_loss`

Occurrences: 4

Context: ...utput.multimodal_embeddings          total_loss = mim_loss = mlm_loss = mmm_text_loss = mmm_image_loss = gc_...

[View in documentation](modeling_flava.py_docs.md)

### `mim_weight`

Occurrences: 5

Context: ...s` are present, `input_ids_masked` is absent and `mim_weight` > 0.):         Masked Image Modeling loss as use...

[View in documentation](modeling_flava.py_docs.md)

### `mlm_head`

Occurrences: 5

Context: ...mim_head.bias": "mim_head.decoder.bias",         "mlm_head.bias": "mlm_head.decoder.bias",         "mmm_imag...

[View in documentation](modeling_flava.py_docs.md)

### `mlm_labels`

Occurrences: 18

Context: ...nsor` of shape `(1,)`, *optional*, returned when `mlm_labels` and `input_ids_masked` are present, `pixel_value...

[View in documentation](modeling_flava.py_docs.md)

### `mlm_labels_filtered`

Occurrences: 4

Context: ...m_labels.ne(self.ce_ignore_index)                 mlm_labels_filtered = mlm_labels[masked_tokens]                 seque...

[View in documentation](modeling_flava.py_docs.md)

### `mlm_logits`

Occurrences: 9

Context: ...l_masked_pos` has some of the patches masked.     mlm_logits (`torch.FloatTensor` of shape `(batch_size, text_...

[View in documentation](modeling_flava.py_docs.md)

### `mlm_loss`

Occurrences: 4

Context: ...modal_embeddings          total_loss = mim_loss = mlm_loss = mmm_text_loss = mmm_image_loss = gc_loss = itm_...

[View in documentation](modeling_flava.py_docs.md)

### `mlm_weight`

Occurrences: 5

Context: ...asked` are present, `pixel_values` is absent and `mlm_weight` > 0.):         Masked Language Modeling loss as ...

[View in documentation](modeling_flava.py_docs.md)

### `mm_hidden_size`

Occurrences: 3

Context: ...dden_size = image_config.hidden_size         self.mm_hidden_size = multimodal_config.hidden_size          self.tex...

[View in documentation](modeling_flava.py_docs.md)

### `mmm_image`

Occurrences: 3

Context: ...s is calculated on unmasked images and texts.     mmm_image (`torch.FloatTensor` of shape `(1,)`, *optional*,...

[View in documentation](modeling_flava.py_docs.md)

### `mmm_image_head`

Occurrences: 5

Context: ...mlm_head.bias": "mlm_head.decoder.bias",         "mmm_image_head.bias": "mmm_image_head.decoder.bias",     }      ...

[View in documentation](modeling_flava.py_docs.md)

### `mmm_image_logits`

Occurrences: 9

Context: ...culated on unmasked images and         texts.     mmm_image_logits (`torch.FloatTensor` of shape `(batch_size, num_i...

[View in documentation](modeling_flava.py_docs.md)

### `mmm_image_loss`

Occurrences: 4

Context: ...otal_loss = mim_loss = mlm_loss = mmm_text_loss = mmm_image_loss = gc_loss = itm_loss = None         mim_logits = ...

[View in documentation](modeling_flava.py_docs.md)

### `mmm_image_weight`

Occurrences: 5

Context: ...l_values` and `input_ids_masked` are present and `mmm_image_weight` > 0.):         Masked Multimodal Modeling loss's...

[View in documentation](modeling_flava.py_docs.md)

### `mmm_text`

Occurrences: 3

Context: ...mponent calculated on paired image-text data.     mmm_text (`torch.FloatTensor` of shape `(1,)`, *optional*,...

[View in documentation](modeling_flava.py_docs.md)

### `mmm_text_head`

Occurrences: 5

Context: ...d to xxx.bias     _tied_weights_keys = {         "mmm_text_head.bias": "mmm_text_head.decoder.bias",         "mim...

[View in documentation](modeling_flava.py_docs.md)

### `mmm_text_logits`

Occurrences: 9

Context: ...l_masked_pos` has some of the patches masked.     mmm_text_logits (`torch.FloatTensor` of shape `(batch_size, text_...

[View in documentation](modeling_flava.py_docs.md)

### `mmm_text_loss`

Occurrences: 4

Context: ...dings          total_loss = mim_loss = mlm_loss = mmm_text_loss = mmm_image_loss = gc_loss = itm_loss = None     ...

[View in documentation](modeling_flava.py_docs.md)

### `mmm_text_weight`

Occurrences: 5

Context: ...l_values` and `input_ids_masked` are present and `mmm_text_weight` > 0.):         Masked Multimodal Modeling loss's...

[View in documentation](modeling_flava.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_flava.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPoolin...

[View in documentation](modeling_flava.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...seModelOutput, BaseModelOutputWithPooling from ...modeling_utils import PreTrainedModel from ...utils import Model...

[View in documentation](modeling_flava.py_docs.md)

### `modeling_vit`

Occurrences: 3

Context: ...config      # Copied from transformers.models.vit.modeling_vit.ViTEmbeddings.interpolate_pos_encoding     def in...

[View in documentation](modeling_flava.py_docs.md)

### `multimodal_config`

Occurrences: 7

Context: ..."             )          if not isinstance(config.multimodal_config, FlavaMultimodalConfig):             raise TypeEr...

[View in documentation](modeling_flava.py_docs.md)

### `multimodal_embeddings`

Occurrences: 16

Context: ...        The output of the [`FlavaTextModel`].     multimodal_embeddings (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_flava.py_docs.md)

### `multimodal_input`

Occurrences: 2

Context: ...          attention_multimodal = None             multimodal_input = torch.cat([image_mm_projection, text_mm_project...

[View in documentation](modeling_flava.py_docs.md)

### `multimodal_masked_embeddings`

Occurrences: 18

Context: ...        The output of the [`FlavaTextModel`].     multimodal_masked_embeddings (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_flava.py_docs.md)

### `multimodal_masked_output`

Occurrences: 4

Context: ...ally the pooled output of [`FlavaTextModel`].     multimodal_masked_output (`BaseModelOutputWithPooling`, *optional*, return...

[View in documentation](modeling_flava.py_docs.md)

### `multimodal_model`

Occurrences: 4

Context: ...ining checkpoints.     base_model_prefix = "flava.multimodal_model"     main_input_name = "hidden_states"      def _...

[View in documentation](modeling_flava.py_docs.md)

### `multimodal_output`

Occurrences: 19

Context: ...ally the pooled output of [`FlavaTextModel`].     multimodal_output (`BaseModelOutputWithPooling`, returned when `inp...

[View in documentation](modeling_flava.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...xt_layer.permute(0, 2, 1, 3).contiguous()         new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_flava.py_docs.md)

### `new_height`

Occurrences: 2

Context: ... 1:]          dim = embeddings.shape[-1]          new_height = height // self.patch_size         new_width = w...

[View in documentation](modeling_flava.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...   new_height = height // self.patch_size         new_width = width // self.patch_size          sqrt_num_posi...

[View in documentation](modeling_flava.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...upports_gradient_checkpointing = True      @torch.no_grad()     def _init_weights(self, module: Union[nn.Li...

[View in documentation](modeling_flava.py_docs.md)

### `num_attention_heads`

Occurrences: 9

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_flava.py_docs.md)

### `num_blocks`

Occurrences: 2

Context: ...bookLayerGroup(nn.Module):     def __init__(self, num_blocks: int, num_layers: int, in_size: int, out_size: in...

[View in documentation](modeling_flava.py_docs.md)

### `num_blocks_per_group`

Occurrences: 7

Context: ...put_channels = config.input_channels         self.num_blocks_per_group = config.num_blocks_per_group         self.hidden...

[View in documentation](modeling_flava.py_docs.md)

### `num_channels`

Occurrences: 8

Context: ...        patch_size=config.patch_size,             num_channels=config.num_channels,             embed_dim=config...

[View in documentation](modeling_flava.py_docs.md)

### `num_groups`

Occurrences: 3

Context: ...onfig)          self.config = config         self.num_groups = config.num_groups         self.input_channels =...

[View in documentation](modeling_flava.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...uleList([FlavaLayer(config) for _ in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modeling_flava.py_docs.md)

### `num_image_patches`

Occurrences: 3

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, num_image_patches, image_vocab_size)` or of shape `(total_masked_pa...

[View in documentation](modeling_flava.py_docs.md)

### `num_layers`

Occurrences: 10

Context: ...  def __init__(self, in_size: int, out_size: int, num_layers: int, **kwargs):         super().__init__()      ...

[View in documentation](modeling_flava.py_docs.md)

### `num_patches`

Occurrences: 8

Context: ...  embed_dim=config.hidden_size,         )         num_patches = self.patch_embeddings.num_patches         self....

[View in documentation](modeling_flava.py_docs.md)

### `num_positions`

Occurrences: 3

Context: ...    num_patches = embeddings.shape[1] - 1         num_positions = self.position_embeddings.shape[1] - 1          ...

[View in documentation](modeling_flava.py_docs.md)

### `out_size`

Occurrences: 11

Context: ...(nn.Module):     def __init__(self, in_size: int, out_size: int, **kwargs):         super().__init__()      ...

[View in documentation](modeling_flava.py_docs.md)

### `output_attentions`

Occurrences: 43

Context: ...tion_mask: Optional[torch.Tensor] = None,         output_attentions: bool = False,     ) -> Union[tuple[torch.Tensor,...

[View in documentation](modeling_flava.py_docs.md)

### `output_blocks`

Occurrences: 4

Context: ...f.num_groups * self.num_blocks_per_group          output_blocks = OrderedDict()         output_blocks["relu"] = n...

[View in documentation](modeling_flava.py_docs.md)

### `output_dim`

Occurrences: 11

Context: ...dings (`torch.FloatTensor` of shape `(batch_size, output_dim)`, *optional*, returned when `pixel_values` are p...

[View in documentation](modeling_flava.py_docs.md)

### `output_hidden_states`

Occurrences: 37

Context: ...         output_attentions: bool = False,         output_hidden_states: bool = False,         return_dict: bool = True, ...

[View in documentation](modeling_flava.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...ocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(...

[View in documentation](modeling_flava.py_docs.md)

### `padding_idx`

Occurrences: 1

Context: ....Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embedd...

[View in documentation](modeling_flava.py_docs.md)

### `patch_embeddings`

Occurrences: 5

Context: ...n_size)) if use_mask_token else None         self.patch_embeddings = PatchEmbeddings(             image_size=config....

[View in documentation](modeling_flava.py_docs.md)

### `patch_pos_embed`

Occurrences: 10

Context: ...s_embed = self.position_embeddings[:, :1]         patch_pos_embed = self.position_embeddings[:, 1:]          dim = ...

[View in documentation](modeling_flava.py_docs.md)

### `patch_size`

Occurrences: 19

Context: ...        image_size=config.image_size,             patch_size=config.patch_size,             num_channels=confi...

[View in documentation](modeling_flava.py_docs.md)

### `pixel_values`

Occurrences: 61

Context: ...ch_size, output_dim)`, *optional*, returned when `pixel_values` are present):         The image embeddings which...

[View in documentation](modeling_flava.py_docs.md)

### `pooled_output`

Occurrences: 17

Context: ... first_token_tensor = hidden_states[:, 0]         pooled_output = self.dense(first_token_tensor)         pooled_o...

[View in documentation](modeling_flava.py_docs.md)

### `pooler_output`

Occurrences: 3

Context: ...   last_hidden_state=sequence_output,             pooler_output=pooled_output,             hidden_states=encoder_...

[View in documentation](modeling_flava.py_docs.md)

### `pos_mask`

Occurrences: 10

Context: ...             return_dict=True,         )          pos_mask = None          image_embeddings = flava_output.i...

[View in documentation](modeling_flava.py_docs.md)

### `pos_pairs`

Occurrences: 4

Context: ...       if itm_labels is not None:                 pos_pairs = itm_labels.ne(0)                 pos_mask = tor...

[View in documentation](modeling_flava.py_docs.md)

### `position_embeddings`

Occurrences: 11

Context: ... = self.patch_embeddings.num_patches         self.position_embeddings = nn.Parameter(torch.zeros(1, num_patches + 1, co...

[View in documentation](modeling_flava.py_docs.md)

### `position_ids`

Occurrences: 21

Context: ... nn.Dropout(config.hidden_dropout_prob)         # position_ids (1, len position emb) is contiguous in memory and...

[View in documentation](modeling_flava.py_docs.md)

### `post_gain`

Occurrences: 2

Context: ...kwargs):         super().__init__()          self.post_gain = 1 / (num_layers**2)          if in_size != out_...

[View in documentation](modeling_flava.py_docs.md)

### `post_init`

Occurrences: 6

Context: ...fig) if add_pooling_layer else None          self.post_init()      def get_input_embeddings(self) -> nn.Modul...

[View in documentation](modeling_flava.py_docs.md)

### `projection_dim`

Occurrences: 4

Context: ...l_config = config.multimodal_config          self.projection_dim = config.projection_dim         self.text_hidden_...

[View in documentation](modeling_flava.py_docs.md)

### `qkv_bias`

Occurrences: 3

Context: ...nfig.hidden_size, self.all_head_size, bias=config.qkv_bias)         self.key = nn.Linear(config.hidden_size,...

[View in documentation](modeling_flava.py_docs.md)

### `query_layer`

Occurrences: 2

Context: ...size, seq_length, _ = hidden_states.shape         query_layer = (             self.query(hidden_states)        ...

[View in documentation](modeling_flava.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ... memory and exported when serialized         self.register_buffer(             "position_ids", torch.arange(config....

[View in documentation](modeling_flava.py_docs.md)

### `requests`

Occurrences: 8

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import AutoProcesso...

[View in documentation](modeling_flava.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ...param in self.parameters():                 param.requires_grad = False      def get_codebook_indices(self, pixel...

[View in documentation](modeling_flava.py_docs.md)

### `res_path`

Occurrences: 2

Context: ...       self.id_path = nn.Identity()          self.res_path = FlavaImageCodebookResPath(in_size, out_size)   ...

[View in documentation](modeling_flava.py_docs.md)

### `return_codebook_pixels`

Occurrences: 6

Context: ...`AutoImageProcessor`] by passing                 `return_codebook_pixels=True`. See [`FlavaImageProcessor.__call__`] for d...

[View in documentation](modeling_flava.py_docs.md)

### `return_dict`

Occurrences: 42

Context: ...      output_hidden_states: bool = False,         return_dict: bool = True,     ) -> Union[tuple, BaseModelOutp...

[View in documentation](modeling_flava.py_docs.md)

### `return_loss`

Occurrences: 17

Context: ... (`torch.FloatTensor`, *optional*, returned when `return_loss` is True):         Total loss calculated for this...

[View in documentation](modeling_flava.py_docs.md)

### `return_masks`

Occurrences: 1

Context: ...mage],         ...     text=text,         ...     return_masks=True,         ...     return_codebook_pixels=True...

[View in documentation](modeling_flava.py_docs.md)

### `return_tensors`

Occurrences: 6

Context: ... of a dog"], max_length=77, padding="max_length", return_tensors="pt"         ... )         >>> with torch.inferen...

[View in documentation](modeling_flava.py_docs.md)

### `self_attention_outputs`

Occurrences: 3

Context: ...sor, torch.Tensor], tuple[torch.Tensor]]:         self_attention_outputs = self.attention(             self.layernorm_befo...

[View in documentation](modeling_flava.py_docs.md)

### `self_outputs`

Occurrences: 3

Context: ...sor, torch.Tensor], tuple[torch.Tensor]]:         self_outputs = self.attention(             hidden_states, atte...

[View in documentation](modeling_flava.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ...ng=interpolate_pos_encoding)          batch_size, seq_len, _ = embeddings.size()         if bool_masked_pos...

[View in documentation](modeling_flava.py_docs.md)

### `seq_len_dim`

Occurrences: 1

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = FlavaAttention(confi...

[View in documentation](modeling_flava.py_docs.md)

### `seq_length`

Occurrences: 9

Context: ...):         input_shape = input_ids.size()         seq_length = input_shape[1]          if position_ids is None...

[View in documentation](modeling_flava.py_docs.md)

### `seq_relationship`

Occurrences: 2

Context: ...   self.pooler = FlavaPooler(config)         self.seq_relationship = nn.Linear(config.hidden_size, 2)      def forwa...

[View in documentation](modeling_flava.py_docs.md)

### `sequence_for_image`

Occurrences: 14

Context: ...multimodal_masked_embeddings is None:             sequence_for_image = image_masked_embeddings              if mim_lab...

[View in documentation](modeling_flava.py_docs.md)

### `sequence_for_text`

Occurrences: 14

Context: ...multimodal_masked_embeddings is None:             sequence_for_text = text_masked_embeddings             if mlm_label...

[View in documentation](modeling_flava.py_docs.md)

### `sequence_output`

Occurrences: 18

Context: ...       return_dict=return_dict,         )         sequence_output = encoder_outputs[0]         sequence_output = se...

[View in documentation](modeling_flava.py_docs.md)

### `set_input_embeddings`

Occurrences: 2

Context: ... return self.embeddings.patch_embeddings      def set_input_embeddings(self, value: nn.Module):         self.embeddings....

[View in documentation](modeling_flava.py_docs.md)

### `skip_multimodal_encoder`

Occurrences: 6

Context: ...n `input_ids` and `pixel_values` are present and `skip_multimodal_encoder` is `None` or `False`):         The multimodal em...

[View in documentation](modeling_flava.py_docs.md)

### `skip_unmasked_multimodal_encoder`

Occurrences: 11

Context: ...n `input_ids` and `pixel_values` are present and `skip_unmasked_multimodal_encoder` is `None` or `False`):         The multimodal em...

[View in documentation](modeling_flava.py_docs.md)

### `sqrt_num_positions`

Occurrences: 3

Context: ...    new_width = width // self.patch_size          sqrt_num_positions = torch_int(num_positions**0.5)         patch_pos...

[View in documentation](modeling_flava.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 2

Context: ...ava"     input_modalities = ["image", "text"]     supports_gradient_checkpointing = True      @torch.no_grad()     def _init_weight...

[View in documentation](modeling_flava.py_docs.md)

### `text_batch_size`

Occurrences: 2

Context: ...(`torch.FloatTensor` of shape `(image_batch_size, text_batch_size)`):         The scaled dot product scores between...

[View in documentation](modeling_flava.py_docs.md)

### `text_config`

Occurrences: 12

Context: ..._init__(config)          if not isinstance(config.text_config, FlavaTextConfig):             raise TypeError(  ...

[View in documentation](modeling_flava.py_docs.md)

### `text_embeddigns`

Occurrences: 1

Context: ... encoders.      Note that `image_embeddings` and `text_embeddigns` returned are similar to pooled output returned f...

[View in documentation](modeling_flava.py_docs.md)

### `text_embedding`

Occurrences: 4

Context: ...d self.global_contrastive_weight > 0:             text_embedding = self.flava.text_projection(text_embeddings[:, 0...

[View in documentation](modeling_flava.py_docs.md)

### `text_embeddings`

Occurrences: 31

Context: ...ext_projection` layers on `image_embeddings` and `text_embeddings` respectively.     """ ) class FlavaModelOutput(M...

[View in documentation](modeling_flava.py_docs.md)

### `text_embeddings_all`

Occurrences: 7

Context: ...e_embeddings_all = [image_embeddings]             text_embeddings_all = [text_embeddings]         else:             loc...

[View in documentation](modeling_flava.py_docs.md)

### `text_features`

Occurrences: 4

Context: ...ary#token-type-ids)          Returns:             text_features (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_flava.py_docs.md)

### `text_hidden_size`

Occurrences: 3

Context: ...ojection_dim = config.projection_dim         self.text_hidden_size = text_config.hidden_size         self.image_hidd...

[View in documentation](modeling_flava.py_docs.md)

### `text_masked_embeddings`

Occurrences: 9

Context: ...es `bool_masked_pos` to create masked images.     text_masked_embeddings (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_flava.py_docs.md)

### `text_masked_output`

Occurrences: 4

Context: ...ally the pooled output of [`FlavaTextModel`].     text_masked_output (`BaseModelOutputWithPooling`, *optional*, return...

[View in documentation](modeling_flava.py_docs.md)

### `text_mm_projection`

Occurrences: 4

Context: ...eddings = None         text_states = None         text_mm_projection = None         text_output = None         if inpu...

[View in documentation](modeling_flava.py_docs.md)

### `text_model`

Occurrences: 4

Context: ...ining checkpoints.     base_model_prefix = "flava.text_model"     input_modalities = "text"      def __init__(...

[View in documentation](modeling_flava.py_docs.md)

### `text_output`

Occurrences: 20

Context: ...ally the pooled output of [`FlavaTextModel`].     text_output (`BaseModelOutputWithPooling`, *optional*, return...

[View in documentation](modeling_flava.py_docs.md)

### `text_outputs`

Occurrences: 2

Context: ...eatures(**inputs)         ```         """         text_outputs: BaseModelOutputWithPooling = self.text_model(   ...

[View in documentation](modeling_flava.py_docs.md)

### `text_projection`

Occurrences: 7

Context: ...l use a FLAVA model's `image_projection` and     `text_projection` layers on `image_embeddings` and `text_embedding...

[View in documentation](modeling_flava.py_docs.md)

### `text_seq_len`

Occurrences: 7

Context: ...ensor` of shape `(batch_size, image_num_patches + text_seq_len, hidden_size)`):             The concatenated hid...

[View in documentation](modeling_flava.py_docs.md)

### `text_seq_length`

Occurrences: 6

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, text_seq_length, text_vocab_size)` or of shape `(total_masked_seq...

[View in documentation](modeling_flava.py_docs.md)

### `text_states`

Occurrences: 3

Context: ...ates[-1])          text_embeddings = None         text_states = None         text_mm_projection = None         ...

[View in documentation](modeling_flava.py_docs.md)

### `text_to_mm_projection`

Occurrences: 2

Context: ...ge_hidden_size, self.mm_hidden_size)         self.text_to_mm_projection = nn.Linear(self.text_hidden_size, self.mm_hidden...

[View in documentation](modeling_flava.py_docs.md)

### `text_vocab_size`

Occurrences: 7

Context: ...atTensor` of shape `(batch_size, text_seq_length, text_vocab_size)` or of shape `(total_masked_seq_length, text_voc...

[View in documentation](modeling_flava.py_docs.md)

### `to_tuple`

Occurrences: 10

Context: ...ional[BaseModelOutputWithPooling] = None      def to_tuple(self) -> tuple[Any]:         return tuple(       ...

[View in documentation](modeling_flava.py_docs.md)

### `token_type`

Occurrences: 1

Context: ..."Construct the embeddings from word, position and token_type embeddings."""      def __init__(self, config):  ...

[View in documentation](modeling_flava.py_docs.md)

### `token_type_embeddings`

Occurrences: 4

Context: ...tion_embeddings, config.hidden_size)         self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hid...

[View in documentation](modeling_flava.py_docs.md)

### `token_type_ids`

Occurrences: 28

Context: ...     )         self.register_buffer(             "token_type_ids", torch.zeros(self.position_ids.size(), dtype=tor...

[View in documentation](modeling_flava.py_docs.md)

### `torch`

Occurrences: 213

Context: ...s from typing import Any, Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_flava.py_docs.md)

### `torch_int`

Occurrences: 2

Context: ...string, filter_out_non_signature_kwargs, logging, torch_int from .configuration_flava import (     FlavaConfi...

[View in documentation](modeling_flava.py_docs.md)

### `total_loss`

Occurrences: 4

Context: ...lava_masked_output.multimodal_embeddings          total_loss = mim_loss = mlm_loss = mmm_text_loss = mmm_image...

[View in documentation](modeling_flava.py_docs.md)

### `total_masked_patches`

Occurrences: 2

Context: ...m_image_patches, image_vocab_size)` or of shape `(total_masked_patches, image_vocab_size)` , *optional*, returned when `...

[View in documentation](modeling_flava.py_docs.md)

### `total_masked_seq_length`

Occurrences: 2

Context: ... text_seq_length, text_vocab_size)` or of shape `(total_masked_seq_length, text_vocab_size)`, *optional*, returned when `in...

[View in documentation](modeling_flava.py_docs.md)

### `transform_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.transform_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_flava.py_docs.md)

### `transformer_outputs`

Occurrences: 2

Context: ...ne      def to_tuple(self) -> tuple[Any]:         transformer_outputs = [             "text_output",             "image...

[View in documentation](modeling_flava.py_docs.md)

### `transformers`

Occurrences: 10

Context: ...e         self.config = config      # Copied from transformers.models.vit.modeling_vit.ViTEmbeddings.interpolate...

[View in documentation](modeling_flava.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...import AutoProcessor, FlavaModel         >>> from transformers.image_utils import load_image          >>> model = FlavaModel...

[View in documentation](modeling_flava.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTEmbeddings.interpolate_pos_encoding`

Occurrences: 1

Context: ...e         self.config = config      # Copied from transformers.models.vit.modeling_vit.ViTEmbeddings.interpolate_pos_encoding     def interpolate_pos_encoding(self, embeddings...

[View in documentation](modeling_flava.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTIntermediate.forward`

Occurrences: 1

Context: ...ate_act_fn = config.hidden_act      # Copied from transformers.models.vit.modeling_vit.ViTIntermediate.forward     def forward(self, hidden_states: torch.Tensor...

[View in documentation](modeling_flava.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTOutput.forward`

Occurrences: 1

Context: ...ut(config.hidden_dropout_prob)      # Copied from transformers.models.vit.modeling_vit.ViTOutput.forward     def forward(self, hidden_states: torch.Tensor...

[View in documentation](modeling_flava.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...             mask = bool_masked_pos.unsqueeze(-1).type_as(mask_tokens)             embeddings = embeddings ...

[View in documentation](modeling_flava.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ... self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hidden_size)          self.LayerNorm = nn...

[View in documentation](modeling_flava.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rderedDict from dataclasses import dataclass from typing import Any, Optional, Union  import torch from to...

[View in documentation](modeling_flava.py_docs.md)

### `use_cls_token`

Occurrences: 6

Context: ...ule, FlavaMultimodalModel):             if module.use_cls_token:                 init.zeros_(module.cls_token)   ...

[View in documentation](modeling_flava.py_docs.md)

### `use_mask_token`

Occurrences: 4

Context: ...     def __init__(self, config: FlavaImageConfig, use_mask_token: bool = False) -> None:         super().__init__(...

[View in documentation](modeling_flava.py_docs.md)

### `use_pool`

Occurrences: 3

Context: ...nt, num_layers: int, in_size: int, out_size: int, use_pool: bool = True):         super().__init__()        ...

[View in documentation](modeling_flava.py_docs.md)

### `use_return_dict`

Occurrences: 4

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if pixel_values is None:             rai...

[View in documentation](modeling_flava.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ...e)             .transpose(1, 2)         )         value_layer = (             self.value(hidden_states)        ...

[View in documentation](modeling_flava.py_docs.md)

### `vision_transformer`

Occurrences: 2

Context: ...ino/blob/de9ee3df6cf39fac952ab558447af1fa1365362a/vision_transformer.py#L174-L194, and         - https://github.com/fa...

[View in documentation](modeling_flava.py_docs.md)

### `vocab_size`

Occurrences: 12

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token...

[View in documentation](modeling_flava.py_docs.md)

### `word`

Occurrences: 2

Context: ...(nn.Module):     """Construct the embeddings from word, position and token_type embeddings."""      def ...

[View in documentation](modeling_flava.py_docs.md)

### `word_embeddings`

Occurrences: 4

Context: ... config):         super().__init__()         self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_flava.py_docs.md)

### `world_size`

Occurrences: 3

Context: ...batch_size = image_embeddings.size(0)             world_size = torch.distributed.get_world_size()             ...

[View in documentation](modeling_flava.py_docs.md)

### `z_logits`

Occurrences: 4

Context: ...indices(**inputs)         ```         """         z_logits = self.blocks(pixel_values)         return torch....

[View in documentation](modeling_flava.py_docs.md)

### `zeros_like`

Occurrences: 2

Context: ...se:                 image_embeddings_all = [torch.zeros_like(text_embeddings) for _ in range(world_size)]     ...

[View in documentation](modeling_flava.py_docs.md)

