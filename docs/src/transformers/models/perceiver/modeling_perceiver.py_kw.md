# Keywords: modeling_perceiver.py

**File**: `src/transformers/models/perceiver/modeling_perceiver.py`
**Keywords extracted**: 352

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_perceiver.py_docs.md)

### `AbstractPreprocessor`

Occurrences: 6

Context: ...ype=dtype)         return fourier_pos_enc   class AbstractPreprocessor(nn.Module):     @property     def num_channels(se...

[View in documentation](modeling_perceiver.py_docs.md)

### `AutoImageProcessor`

Occurrences: 6

Context: ...   ```python         >>> from transformers import AutoImageProcessor, PerceiverForImageClassificationLearned         >...

[View in documentation](modeling_perceiver.py_docs.md)

### `AutoTokenizer`

Occurrences: 4

Context: ...   ```python         >>> from transformers import AutoTokenizer, PerceiverForMaskedLM         >>> import torch   ...

[View in documentation](modeling_perceiver.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initi...

[View in documentation](modeling_perceiver.py_docs.md)

### `BaseModelOutputWithCrossAttentions`

Occurrences: 3

Context: ...ons import ACT2FN from ...modeling_outputs import BaseModelOutputWithCrossAttentions from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_perceiver.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...mport abc import math from collections.abc import Callable, Mapping from dataclasses import dataclass from f...

[View in documentation](modeling_perceiver.py_docs.md)

### `ClassificationDecoder`

Occurrences: 1

Context: ... used to embed tokens         >>> # - we define a ClassificationDecoder, which can be used to decode the         >>> # fi...

[View in documentation](modeling_perceiver.py_docs.md)

### `Conv2DDownsample`

Occurrences: 3

Context: ...ro_pad_2d(input), self.weight, self.bias)   class Conv2DDownsample(nn.Module):     """Downsamples 4x by applying a 2...

[View in documentation](modeling_perceiver.py_docs.md)

### `Conv2dSamePadding`

Occurrences: 2

Context: ...time, channels, height, width)"         )   class Conv2dSamePadding(nn.Conv2d):     """     Conv2d layer with padding...

[View in documentation](modeling_perceiver.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 5

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init ...

[View in documentation](modeling_perceiver.py_docs.md)

### `FloatTensor`

Occurrences: 64

Context: ...lOutput(ModelOutput):     r"""     logits (`torch.FloatTensor` of shape `(batch_size, num_labels)`):         Cl...

[View in documentation](modeling_perceiver.py_docs.md)

### `FlowDecoder`

Occurrences: 1

Context: ...points is not None:             raise ValueError("FlowDecoder doesn't support subsampling yet.")         return...

[View in documentation](modeling_perceiver.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 Deepmind and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_perceiver.py_docs.md)

### `Image`

Occurrences: 9

Context: ...  >>> import requests         >>> from PIL import Image          >>> # EXAMPLE 1: using the Perceiver to ...

[View in documentation](modeling_perceiver.py_docs.md)

### `ImageNet`

Occurrences: 9

Context: ...eiver for image classification, for tasks such as ImageNet.      This model uses learned position embeddings...

[View in documentation](modeling_perceiver.py_docs.md)

### `ImagePreprocessor`

Occurrences: 1

Context: ...r to classify images         >>> # - we define an ImagePreprocessor, which can be used to embed images         >>> co...

[View in documentation](modeling_perceiver.py_docs.md)

### `LayerNorm`

Occurrences: 4

Context: ... Layer normalization         self.layernorm1 = nn.LayerNorm(q_dim)         self.layernorm2 = nn.LayerNorm(kv_...

[View in documentation](modeling_perceiver.py_docs.md)

### `LongTensor`

Occurrences: 9

Context: ..., text, audio, video, etc.         labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optio...

[View in documentation](modeling_perceiver.py_docs.md)

### `ModalitySizeType`

Occurrences: 2

Context: ....configuration_perceiver import PerceiverConfig   ModalitySizeType = Mapping[str, int] PreprocessorOutputType = tupl...

[View in documentation](modeling_perceiver.py_docs.md)

### `ModelOutput`

Occurrences: 5

Context: ...hunking_to_forward, meshgrid from ...utils import ModelOutput, auto_docstring, logging, torch_int from .configu...

[View in documentation](modeling_perceiver.py_docs.md)

### `ModuleDict`

Occurrences: 3

Context: ...  super().__init__()         self.modalities = nn.ModuleDict(modalities)         self.subsampled_index_dims = ...

[View in documentation](modeling_perceiver.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...ers.append(layer)          self.self_attends = nn.ModuleList(self_attention_layers)      def forward(         ...

[View in documentation](modeling_perceiver.py_docs.md)

### `MultiHead`

Occurrences: 1

Context: ...True,     ):         super().__init__()         # MultiHead attention         if is_cross_attention and qk_ch...

[View in documentation](modeling_perceiver.py_docs.md)

### `NotImplementedError`

Occurrences: 9

Context: ...         if labels is not None:             raise NotImplementedError("Optical flow training is not yet supported")    ...

[View in documentation](modeling_perceiver.py_docs.md)

### `ParameterDict`

Occurrences: 4

Context: ...ializer_range)         elif isinstance(module, nn.ParameterDict):             for modality in module:            ...

[View in documentation](modeling_perceiver.py_docs.md)

### `PerceiverAbstractDecoder`

Occurrences: 12

Context: ... self,         config,         decoder: Optional["PerceiverAbstractDecoder"] = None,         input_preprocessor: Preprocesso...

[View in documentation](modeling_perceiver.py_docs.md)

### `PerceiverAbstractPositionEncoding`

Occurrences: 3

Context: ...urn torch.stack(array_index_grid, dim=-1)   class PerceiverAbstractPositionEncoding(nn.Module, metaclass=abc.ABCMeta):     """Perceiv...

[View in documentation](modeling_perceiver.py_docs.md)

### `PerceiverAttention`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class PerceiverAttention(nn.Module):     """Attention module, including a ...

[View in documentation](modeling_perceiver.py_docs.md)

### `PerceiverAudioPostprocessor`

Occurrences: 2

Context: ...            modalities={                 "audio": PerceiverAudioPostprocessor(config, in_channels=config.output_num_channels), ...

[View in documentation](modeling_perceiver.py_docs.md)

### `PerceiverAudioPreprocessor`

Occurrences: 2

Context: ...            modalities={                 "audio": PerceiverAudioPreprocessor(                     config,                     ...

[View in documentation](modeling_perceiver.py_docs.md)

### `PerceiverBasicDecoder`

Occurrences: 9

Context: ...eprocessor=text_preprocessor,             decoder=PerceiverBasicDecoder(                 config,                 output_n...

[View in documentation](modeling_perceiver.py_docs.md)

### `PerceiverBasicVideoAutoencodingDecoder`

Occurrences: 2

Context: ..."label": 1.0},         )          image_decoder = PerceiverBasicVideoAutoencodingDecoder(             config,             # Autoencoding, ...

[View in documentation](modeling_perceiver.py_docs.md)

### `PerceiverClassificationDecoder`

Occurrences: 12

Context: ....     PerceiverImagePreprocessor,         ...     PerceiverClassificationDecoder,         ... )         >>> import torch         >...

[View in documentation](modeling_perceiver.py_docs.md)

### `PerceiverClassificationPostprocessor`

Occurrences: 2

Context: ...annels, out_channels=3),                 "label": PerceiverClassificationPostprocessor(config, in_channels=config.output_num_channels), ...

[View in documentation](modeling_perceiver.py_docs.md)

### `PerceiverClassifierOutput`

Occurrences: 13

Context: ... and multimodal     autoencoding.     """ ) class PerceiverClassifierOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_perceiver.py_docs.md)

### `PerceiverConfig`

Occurrences: 28

Context: ...g, torch_int from .configuration_perceiver import PerceiverConfig   ModalitySizeType = Mapping[str, int] Preprocess...

[View in documentation](modeling_perceiver.py_docs.md)

### `PerceiverDecoder`

Occurrences: 1

Context: ...ype = None,     ):         r"""         decoder (`PerceiverDecoder`, *optional*):             Decoder module that tr...

[View in documentation](modeling_perceiver.py_docs.md)

### `PerceiverDecoderOutput`

Occurrences: 9

Context: ... with potential cross-attentions.     """ ) class PerceiverDecoderOutput(ModelOutput):     r"""     logits (`torch.FloatTe...

[View in documentation](modeling_perceiver.py_docs.md)

### `PerceiverEmbeddingDecoder`

Occurrences: 2

Context: ...    ),         )         self.embedding_decoder = PerceiverEmbeddingDecoder(config)          # Initialize weights and apply f...

[View in documentation](modeling_perceiver.py_docs.md)

### `PerceiverEmbeddings`

Occurrences: 2

Context: ...Optional[tuple[torch.FloatTensor]] = None   class PerceiverEmbeddings(nn.Module):     """Construct the latent embedding...

[View in documentation](modeling_perceiver.py_docs.md)

### `PerceiverEncoder`

Occurrences: 2

Context: ...layer_output)         return layer_output   class PerceiverEncoder(nn.Module):     """The Perceiver Encoder: a scala...

[View in documentation](modeling_perceiver.py_docs.md)

### `PerceiverForImageClassificationConvProcessing`

Occurrences: 4

Context: ...del`] into classification logits.     """ ) class PerceiverForImageClassificationConvProcessing(PerceiverPreTrainedModel):     def __init__(self,...

[View in documentation](modeling_perceiver.py_docs.md)

### `PerceiverForImageClassificationFourier`

Occurrences: 4

Context: ...del`] into classification logits.     """ ) class PerceiverForImageClassificationFourier(PerceiverPreTrainedModel):     def __init__(self,...

[View in documentation](modeling_perceiver.py_docs.md)

### `PerceiverForImageClassificationLearned`

Occurrences: 7

Context: ...ieve a top-1 accuracy of 72.7 on ImageNet.      [`PerceiverForImageClassificationLearned`] uses [`~models.perceiver.modeling_perceiver.Per...

[View in documentation](modeling_perceiver.py_docs.md)

### `PerceiverForMaskedLM`

Occurrences: 4

Context: ...ver for masked language modeling.     """ ) class PerceiverForMaskedLM(PerceiverPreTrainedModel):     def __init__(self,...

[View in documentation](modeling_perceiver.py_docs.md)

### `PerceiverForMultimodalAutoencoding`

Occurrences: 6

Context: ...oencoding, for tasks such as Kinetics-700.      [`PerceiverForMultimodalAutoencoding`] uses [`~models.perceiver.modeling_perceiver.Per...

[View in documentation](modeling_perceiver.py_docs.md)

### `PerceiverForOpticalFlow`

Occurrences: 5

Context: ...tical flow, for tasks such as Sintel and KITTI. [`PerceiverForOpticalFlow`] uses     [`~models.perceiver.modeling_perceiver...

[View in documentation](modeling_perceiver.py_docs.md)

### `PerceiverForSequenceClassification`

Occurrences: 4

Context: ...erceiver for text classification.     """ ) class PerceiverForSequenceClassification(PerceiverPreTrainedModel):     def __init__(self,...

[View in documentation](modeling_perceiver.py_docs.md)

### `PerceiverFourierPositionEncoding`

Occurrences: 2

Context: ...sition_encoding_kwargs")         output_pos_enc = PerceiverFourierPositionEncoding(**fourier_position_encoding_kwargs)     else:    ...

[View in documentation](modeling_perceiver.py_docs.md)

### `PerceiverImagePreprocessor`

Occurrences: 12

Context: .....     PerceiverTextPreprocessor,         ...     PerceiverImagePreprocessor,         ...     PerceiverClassificationDecoder, ...

[View in documentation](modeling_perceiver.py_docs.md)

### `PerceiverImageProcessor`

Occurrences: 2

Context: ...rmers import PerceiverConfig, PerceiverTokenizer, PerceiverImageProcessor, PerceiverModel         >>> from transformers.mod...

[View in documentation](modeling_perceiver.py_docs.md)

### `PerceiverLayer`

Occurrences: 5

Context: ...dden_states)         return hidden_states   class PerceiverLayer(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_perceiver.py_docs.md)

### `PerceiverMLP`

Occurrences: 2

Context: ... if we output them         return outputs   class PerceiverMLP(nn.Module):     """A Transformer-style dense modu...

[View in documentation](modeling_perceiver.py_docs.md)

### `PerceiverMaskedLMOutput`

Occurrences: 3

Context: ...'s masked language model outputs.     """ ) class PerceiverMaskedLMOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_perceiver.py_docs.md)

### `PerceiverModel`

Occurrences: 19

Context: ...the attention mask (precomputed for all layers in PerceiverModel forward() function)             attention_scores ...

[View in documentation](modeling_perceiver.py_docs.md)

### `PerceiverModelOutput`

Occurrences: 3

Context: ... attentions and cross-attentions.     """ ) class PerceiverModelOutput(ModelOutput):     r"""     logits (`torch.FloatTe...

[View in documentation](modeling_perceiver.py_docs.md)

### `PerceiverMultiModalPostprocessor`

Occurrences: 1

Context: ...  Finally, [`~models.perceiver.modeling_perceiver.PerceiverMultiModalPostprocessor`] is used to turn this tensor into an     actual ...

[View in documentation](modeling_perceiver.py_docs.md)

### `PerceiverMultimodalDecoder`

Occurrences: 4

Context: ...oder.      [`~models.perceiver.modeling_perceiver.PerceiverMultimodalDecoder`] is used to decode the latent representation of ...

[View in documentation](modeling_perceiver.py_docs.md)

### `PerceiverMultimodalPostprocessor`

Occurrences: 2

Context: ...=False,         )          output_postprocessor = PerceiverMultimodalPostprocessor(             modalities={                 "audio"...

[View in documentation](modeling_perceiver.py_docs.md)

### `PerceiverMultimodalPreprocessor`

Occurrences: 3

Context: ...ing`] uses [`~models.perceiver.modeling_perceiver.PerceiverMultimodalPreprocessor`] to     preprocess the 3 modalities: images, aud...

[View in documentation](modeling_perceiver.py_docs.md)

### `PerceiverOneHotPreprocessor`

Occurrences: 2

Context: ...le=1,                 ),                 "label": PerceiverOneHotPreprocessor(config),             },             mask_probs={"...

[View in documentation](modeling_perceiver.py_docs.md)

### `PerceiverOpticalFlowDecoder`

Occurrences: 3

Context: ...mages, and [`~models.perceiver.modeling_perceiver.PerceiverOpticalFlowDecoder`] to decode the latent     representation of [`Pe...

[View in documentation](modeling_perceiver.py_docs.md)

### `PerceiverPreTrainedModel`

Occurrences: 10

Context: ...oss_attentions,         )   @auto_docstring class PerceiverPreTrainedModel(PreTrainedModel):     config: PerceiverConfig    ...

[View in documentation](modeling_perceiver.py_docs.md)

### `PerceiverProjectionDecoder`

Occurrences: 1

Context: ...=None):         raise NotImplementedError   class PerceiverProjectionDecoder(PerceiverAbstractDecoder):     """     Baseline p...

[View in documentation](modeling_perceiver.py_docs.md)

### `PerceiverProjectionPostprocessor`

Occurrences: 2

Context: ...ig.output_num_channels),                 "image": PerceiverProjectionPostprocessor(in_channels=config.output_num_channels, out_chann...

[View in documentation](modeling_perceiver.py_docs.md)

### `PerceiverSelfAttention`

Occurrences: 2

Context: ...(batch_size, -1, -1)  # Thanks, Phil Wang   class PerceiverSelfAttention(nn.Module):     """Multi-headed {cross, self}-att...

[View in documentation](modeling_perceiver.py_docs.md)

### `PerceiverSelfOutput`

Occurrences: 2

Context: ... (context_layer,)          return outputs   class PerceiverSelfOutput(nn.Module):     def __init__(self, config, input_...

[View in documentation](modeling_perceiver.py_docs.md)

### `PerceiverTextPreprocessor`

Occurrences: 5

Context: ...eiver.modeling_perceiver import (         ...     PerceiverTextPreprocessor,         ...     PerceiverImagePreprocessor,     ...

[View in documentation](modeling_perceiver.py_docs.md)

### `PerceiverTokenizer`

Occurrences: 2

Context: ...    >>> from transformers import PerceiverConfig, PerceiverTokenizer, PerceiverImageProcessor, PerceiverModel         ...

[View in documentation](modeling_perceiver.py_docs.md)

### `PerceiverTrainablePositionEncoding`

Occurrences: 3

Context: ...le, "position_embeddings") and isinstance(module, PerceiverTrainablePositionEncoding):             init.normal_(module.position_embedd...

[View in documentation](modeling_perceiver.py_docs.md)

### `PostprocessorType`

Occurrences: 5

Context: ...essorType = Callable[..., PreprocessorOutputType] PostprocessorType = Callable[..., Any]  logger = logging.get_logger...

[View in documentation](modeling_perceiver.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...WithCrossAttentions from ...modeling_utils import PreTrainedModel from ...pytorch_utils import apply_chunking_to_fo...

[View in documentation](modeling_perceiver.py_docs.md)

### `PreprocessorOutputType`

Occurrences: 3

Context: ...iverConfig   ModalitySizeType = Mapping[str, int] PreprocessorOutputType = tuple[torch.Tensor, Optional[torch.Tensor], tor...

[View in documentation](modeling_perceiver.py_docs.md)

### `PreprocessorType`

Occurrences: 5

Context: ...rch.Tensor, Optional[torch.Tensor], torch.Tensor] PreprocessorType = Callable[..., PreprocessorOutputType] Postproce...

[View in documentation](modeling_perceiver.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Perceiver model."""  import abc import math from ...

[View in documentation](modeling_perceiver.py_docs.md)

### `SoftMax`

Occurrences: 3

Context: ...egression if config.num_labels==1) scores (before SoftMax).     """      logits: Optional[torch.FloatTensor...

[View in documentation](modeling_perceiver.py_docs.md)

### `TextPreprocessor`

Occurrences: 1

Context: ...ver to classify texts         >>> # - we define a TextPreprocessor, which can be used to embed tokens         >>> # ...

[View in documentation](modeling_perceiver.py_docs.md)

### `ValueError`

Occurrences: 31

Context: ...f qk_channels % num_heads != 0:             raise ValueError(f"qk_channels ({qk_channels}) must be divisible b...

[View in documentation](modeling_perceiver.py_docs.md)

### `__add__`

Occurrences: 2

Context: ...from functools import reduce from operator import __add__ from typing import Any, Optional, Union  import n...

[View in documentation](modeling_perceiver.py_docs.md)

### `__init__`

Occurrences: 70

Context: ...  """Construct the latent embeddings."""      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_perceiver.py_docs.md)

### `_build_network_inputs`

Occurrences: 5

Context: ...sample          return inp_dim + pos_dim      def _build_network_inputs(         self, inputs: torch.Tensor, network_inpu...

[View in documentation](modeling_perceiver.py_docs.md)

### `_check_or_build_spatial_positions`

Occurrences: 2

Context: ... -1, -1)         return position_embeddings   def _check_or_build_spatial_positions(pos, index_dims, batch_size):     """     Checks ...

[View in documentation](modeling_perceiver.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...nly image processor      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_perceiver.py_docs.md)

### `_linspace`

Occurrences: 2

Context: ...ims[1], .., index_dims[-1], N)`.     """      def _linspace(n_xels_per_dim):         return torch.linspace(st...

[View in documentation](modeling_perceiver.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...w_width),             mode="bicubic",             align_corners=False,         )         position_embeddings = po...

[View in documentation](modeling_perceiver.py_docs.md)

### `all_cross_attentions`

Occurrences: 5

Context: ...tions = () if output_attentions else None         all_cross_attentions = () if output_attentions else None          # Ap...

[View in documentation](modeling_perceiver.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...ple, BaseModelOutputWithCrossAttentions]:         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_perceiver.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None         all_c...

[View in documentation](modeling_perceiver.py_docs.md)

### `apply_chunking_to_forward`

Occurrences: 2

Context: ...port PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward, meshgrid from ...utils import ModelOutput, auto_...

[View in documentation](modeling_perceiver.py_docs.md)

### `array_index_grid`

Occurrences: 2

Context: ...ls_per_dim) for n_xels_per_dim in index_dims]     array_index_grid = meshgrid(*dim_ranges, indexing="ij")      retur...

[View in documentation](modeling_perceiver.py_docs.md)

### `attention_mask`

Occurrences: 40

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.FloatTensor] = None,         inpu...

[View in documentation](modeling_perceiver.py_docs.md)

### `attention_output`

Occurrences: 9

Context: ...s,         )          # Output projection         attention_output = self.output(self_outputs[0])          # Optiona...

[View in documentation](modeling_perceiver.py_docs.md)

### `attention_outputs`

Occurrences: 3

Context: ...l] = False,     ) -> tuple[torch.Tensor]:         attention_outputs = self.attention(             hidden_states,     ...

[View in documentation](modeling_perceiver.py_docs.md)

### `attention_probs`

Occurrences: 5

Context: ...ze the attention scores to probabilities.         attention_probs = nn.Softmax(dim=-1)(attention_scores)          #...

[View in documentation](modeling_perceiver.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...annels)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)      def transpose_for_scores(self, x, channels_...

[View in documentation](modeling_perceiver.py_docs.md)

### `attention_scores`

Occurrences: 6

Context: ...and keys to get the raw attention scores.         attention_scores = torch.matmul(queries, keys.transpose(-1, -2))  ...

[View in documentation](modeling_perceiver.py_docs.md)

### `audio_chunk_size`

Occurrences: 3

Context: ... = np.prod((16, 224, 224)) // nchunks         >>> audio_chunk_size = audio.shape[1] // model.config.samples_per_patc...

[View in documentation](modeling_perceiver.py_docs.md)

### `audio_samples_per_frame`

Occurrences: 1

Context: ...     n_audio_samples = config.num_frames * config.audio_samples_per_frame          input_preprocessor = PerceiverMultimodal...

[View in documentation](modeling_perceiver.py_docs.md)

### `auto_docstring`

Occurrences: 22

Context: ...rward, meshgrid from ...utils import ModelOutput, auto_docstring, logging, torch_int from .configuration_perceiver...

[View in documentation](modeling_perceiver.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...PreTrainedModel):     config: PerceiverConfig     base_model_prefix = "perceiver"     main_input_name = "inputs"     ...

[View in documentation](modeling_perceiver.py_docs.md)

### `batch_size`

Occurrences: 78

Context: ...  r"""     logits (`torch.FloatTensor` of shape `(batch_size, num_labels)`):         Classification (or regres...

[View in documentation](modeling_perceiver.py_docs.md)

### `broadcast_to`

Occurrences: 5

Context: ...tput_index_dims)[None, :]             pos = torch.broadcast_to(pos[None], [batch_size, pos.shape[0], pos.shape[1...

[View in documentation](modeling_perceiver.py_docs.md)

### `build_linear_positions`

Occurrences: 2

Context: ..., -1)], dim=-1)     return per_pos_features   def build_linear_positions(index_dims, output_range=(-1.0, 1.0)):     """   ...

[View in documentation](modeling_perceiver.py_docs.md)

### `build_position_encoding`

Occurrences: 4

Context: ...ns,         )   # Below: position encodings   def build_position_encoding(     position_encoding_type,     out_channels=Non...

[View in documentation](modeling_perceiver.py_docs.md)

### `channels_per_head`

Occurrences: 2

Context: ...pout_prob)      def transpose_for_scores(self, x, channels_per_head):         new_x_shape = x.size()[:-1] + (self.num...

[View in documentation](modeling_perceiver.py_docs.md)

### `chunk_idx`

Occurrences: 5

Context: ...        >>> # process the first chunk         >>> chunk_idx = 0         >>> subsampling = {         ...     "...

[View in documentation](modeling_perceiver.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 3

Context: ...e,     ):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_perceiver.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... Perceiver model."""  import abc import math from collections.abc import Callable, Mapping from dataclasses import ...

[View in documentation](modeling_perceiver.py_docs.md)

### `common_channel_size`

Occurrences: 5

Context: ...or _, decoder in self.modalities.items())         common_channel_size = max_channel_size + self.min_padding_size       ...

[View in documentation](modeling_perceiver.py_docs.md)

### `concat_or_add_pos`

Occurrences: 21

Context: ...sition_encoding_type="trainable",         ...     concat_or_add_pos="concat",         ...     project_pos_dim=256,   ...

[View in documentation](modeling_perceiver.py_docs.md)

### `concat_pos`

Occurrences: 18

Context: ...ion_encoding_kwargs_preprocessor = {             "concat_pos": True,             "max_resolution": (224, 224),...

[View in documentation](modeling_perceiver.py_docs.md)

### `concat_preprocessed_input`

Occurrences: 10

Context: ...ng, don't pass inputs to the queries.             concat_preprocessed_input=False,             output_shape=config.output_sha...

[View in documentation](modeling_perceiver.py_docs.md)

### `configuration_perceiver`

Occurrences: 1

Context: ...lOutput, auto_docstring, logging, torch_int from .configuration_perceiver import PerceiverConfig   ModalitySizeType = Mappi...

[View in documentation](modeling_perceiver.py_docs.md)

### `context_layer`

Occurrences: 8

Context: ...on_probs = self.dropout(attention_probs)          context_layer = torch.matmul(attention_probs, values)          ...

[View in documentation](modeling_perceiver.py_docs.md)

### `conv_after_patches`

Occurrences: 2

Context: ...l convolutional layer after patches.         self.conv_after_patches = (             nn.Linear(conv_after_patching_in_...

[View in documentation](modeling_perceiver.py_docs.md)

### `conv_after_patching`

Occurrences: 9

Context: ...s",             spatial_downsample=1,             conv_after_patching=True,             conv_after_patching_in_channels...

[View in documentation](modeling_perceiver.py_docs.md)

### `conv_after_patching_in_channels`

Occurrences: 4

Context: ...            conv_after_patching=True,             conv_after_patching_in_channels=54,             temporal_downsample=2,           ...

[View in documentation](modeling_perceiver.py_docs.md)

### `convnet_num_layers`

Occurrences: 4

Context: ...ing with conv is currently restricted             convnet_num_layers = math.log(spatial_downsample, 4)             con...

[View in documentation](modeling_perceiver.py_docs.md)

### `convnet_num_layers_is_int`

Occurrences: 2

Context: ...ers = math.log(spatial_downsample, 4)             convnet_num_layers_is_int = convnet_num_layers == np.round(convnet_num_laye...

[View in documentation](modeling_perceiver.py_docs.md)

### `cross_attention`

Occurrences: 2

Context: ...Construct the cross attention layer.         self.cross_attention = PerceiverLayer(             config,            ...

[View in documentation](modeling_perceiver.py_docs.md)

### `cross_attention_shape_for_attention`

Occurrences: 4

Context: ...on and qk_channels is None:             if config.cross_attention_shape_for_attention == "q":                 qk_channels = q_dim      ...

[View in documentation](modeling_perceiver.py_docs.md)

### `cross_attention_widening_factor`

Occurrences: 1

Context: ...kv_dim=kv_dim,             widening_factor=config.cross_attention_widening_factor,             use_query_residual=config.use_query_...

[View in documentation](modeling_perceiver.py_docs.md)

### `cross_attentions`

Occurrences: 37

Context: ...ns: Optional[tuple[torch.FloatTensor]] = None     cross_attentions: Optional[tuple[torch.FloatTensor]] = None   @dat...

[View in documentation](modeling_perceiver.py_docs.md)

### `custom_intro`

Occurrences: 12

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Base class for Perceiver base model's out...

[View in documentation](modeling_perceiver.py_docs.md)

### `d_latents`

Occurrences: 27

Context: ....Parameter(torch.randn(config.num_latents, config.d_latents))      def forward(self, batch_size: int):       ...

[View in documentation](modeling_perceiver.py_docs.md)

### `d_model`

Occurrences: 11

Context: ...els if input_preprocessor is not None else config.d_model         )         self.decoder = decoder         ...

[View in documentation](modeling_perceiver.py_docs.md)

### `dataclass`

Occurrences: 5

Context: ... import Callable, Mapping from dataclasses import dataclass from functools import reduce from operator import...

[View in documentation](modeling_perceiver.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...rom collections.abc import Callable, Mapping from dataclasses import dataclass from functools import reduce fro...

[View in documentation](modeling_perceiver.py_docs.md)

### `decoder_kwargs`

Occurrences: 9

Context: ...ration.     """      def __init__(self, config, **decoder_kwargs):         super().__init__()          self.num_la...

[View in documentation](modeling_perceiver.py_docs.md)

### `decoder_outputs`

Occurrences: 16

Context: ...ubsampled_output_points             )             decoder_outputs = self.decoder(                 decoder_query,   ...

[View in documentation](modeling_perceiver.py_docs.md)

### `decoder_queries`

Occurrences: 3

Context: ...sampled_points = subsampled_points or {}          decoder_queries = {}         for modality, decoder in self.modali...

[View in documentation](modeling_perceiver.py_docs.md)

### `decoder_query`

Occurrences: 13

Context: ...utput_modality_sizes = modality_sizes             decoder_query = self.decoder.decoder_query(                 inp...

[View in documentation](modeling_perceiver.py_docs.md)

### `decoding_cross_attention`

Occurrences: 2

Context: ...not self.position_encoding_only:             self.decoding_cross_attention = PerceiverLayer(                 config,        ...

[View in documentation](modeling_perceiver.py_docs.md)

### `depends`

Occurrences: 1

Context: ...alues.      The shape of the output of this class depends on how one defines the output queries (also calle...

[View in documentation](modeling_perceiver.py_docs.md)

### `dim_d`

Occurrences: 5

Context: ...ut dimensions are ordered as: [dim_1, dim_2, ..., dim_d,       sin(pi*f_1*dim_1), ..., sin(pi*f_K*dim_1),...

[View in documentation](modeling_perceiver.py_docs.md)

### `dim_i`

Occurrences: 1

Context: ...cos(pi*f_1*dim_d), ..., cos(pi*f_K*dim_d)], where dim_i is pos[:, i] and f_k is the       kth frequency b...

[View in documentation](modeling_perceiver.py_docs.md)

### `dim_ranges`

Occurrences: 2

Context: ..., steps=n_xels_per_dim, dtype=torch.float32)      dim_ranges = [_linspace(n_xels_per_dim) for n_xels_per_dim i...

[View in documentation](modeling_perceiver.py_docs.md)

### `elsewhere`

Occurrences: 2

Context: ...ion_encoding_type == "none":  # Queries come from elsewhere             raise ValueError(                 "Yo...

[View in documentation](modeling_perceiver.py_docs.md)

### `embed`

Occurrences: 5

Context: ...e define a TextPreprocessor, which can be used to embed tokens         >>> # - we define a Classification...

[View in documentation](modeling_perceiver.py_docs.md)

### `embedding_decoder`

Occurrences: 2

Context: ...gs_decoder,             ),         )         self.embedding_decoder = PerceiverEmbeddingDecoder(config)          # In...

[View in documentation](modeling_perceiver.py_docs.md)

### `embedding_dim`

Occurrences: 1

Context: ... = nn.Embedding(num_embeddings=config.vocab_size, embedding_dim=config.d_model)         self.position_embeddings ...

[View in documentation](modeling_perceiver.py_docs.md)

### `embedding_layer`

Occurrences: 3

Context: ...   outputs.logits if return_dict else outputs[0], embedding_layer=self.perceiver.input_preprocessor.embeddings     ...

[View in documentation](modeling_perceiver.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...lf.invert_attention_mask(attention_mask)          embedding_output = self.embeddings(batch_size=batch_size)         ...

[View in documentation](modeling_perceiver.py_docs.md)

### `embeddings_without_pos`

Occurrences: 3

Context: ...polate_pos_encoding: bool = False,     ):         embeddings_without_pos = self.embeddings(inputs)          seq_length = i...

[View in documentation](modeling_perceiver.py_docs.md)

### `encoder_outputs`

Occurrences: 11

Context: ...= self.embeddings(batch_size=batch_size)          encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_perceiver.py_docs.md)

### `encoding_size`

Occurrences: 4

Context: ...      num_dims = len(self.max_resolution)         encoding_size = self.num_bands * num_dims         if not self.s...

[View in documentation](modeling_perceiver.py_docs.md)

### `extended_attention_mask`

Occurrences: 3

Context: ..._size, num_heads, seq_length, seq_length]         extended_attention_mask = self.invert_attention_mask(attention_mask)     ...

[View in documentation](modeling_perceiver.py_docs.md)

### `feed_forward_chunk`

Occurrences: 2

Context: ...put = apply_chunking_to_forward(             self.feed_forward_chunk, self.chunk_size_feed_forward, self.seq_len_dim, ...

[View in documentation](modeling_perceiver.py_docs.md)

### `final_inputs`

Occurrences: 2

Context: ...lly, concatenate along the time dimension         final_inputs = torch.cat(padded_ls, dim=1)          return fin...

[View in documentation](modeling_perceiver.py_docs.md)

### `final_layer`

Occurrences: 2

Context: ...se_query_residual,             )             self.final_layer = nn.Linear(num_channels, output_num_channels) if...

[View in documentation](modeling_perceiver.py_docs.md)

### `final_project`

Occurrences: 8

Context: ...        use_query_residual=False,                 final_project=False,                 trainable_position_encodin...

[View in documentation](modeling_perceiver.py_docs.md)

### `forward`

Occurrences: 45

Context: ...n(config.num_latents, config.d_latents))      def forward(self, batch_size: int):         return self.laten...

[View in documentation](modeling_perceiver.py_docs.md)

### `fourier_pos_enc`

Occurrences: 2

Context: ...al_positions(pos, index_dims, batch_size)         fourier_pos_enc = generate_fourier_features(             pos,    ...

[View in documentation](modeling_perceiver.py_docs.md)

### `fourier_position_encoding_kwargs`

Occurrences: 12

Context: ...            spatial_downsample=1,                 fourier_position_encoding_kwargs=fourier_position_encoding_kwargs_preprocessor,   ...

[View in documentation](modeling_perceiver.py_docs.md)

### `fourier_position_encoding_kwargs_decoder`

Occurrences: 2

Context: ...            "concat_pos": True,         }         fourier_position_encoding_kwargs_decoder = {             "concat_pos": True,             "...

[View in documentation](modeling_perceiver.py_docs.md)

### `fourier_position_encoding_kwargs_preprocessor`

Occurrences: 6

Context: ...onfig):         super().__init__(config)          fourier_position_encoding_kwargs_preprocessor = {             "concat_pos": True,             "...

[View in documentation](modeling_perceiver.py_docs.md)

### `freq_bands`

Occurrences: 2

Context: ...# Nyquist frequency at the target resolution:     freq_bands = torch.stack(         [torch.linspace(start=min_...

[View in documentation](modeling_perceiver.py_docs.md)

### `from`

Occurrences: 32

Context: ...Torch Perceiver model."""  import abc import math from collections.abc import Callable, Mapping from dat...

[View in documentation](modeling_perceiver.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...ensor of coordinates             indices = [torch.from_numpy(x) for x in np.unravel_index(subsampled_points.cp...

[View in documentation](modeling_perceiver.py_docs.md)

### `from_pretrained`

Occurrences: 12

Context: ...port torch          >>> tokenizer = AutoTokenizer.from_pretrained("deepmind/language-perceiver")         >>> model ...

[View in documentation](modeling_perceiver.py_docs.md)

### `functools`

Occurrences: 1

Context: ...e, Mapping from dataclasses import dataclass from functools import reduce from operator import __add__ from t...

[View in documentation](modeling_perceiver.py_docs.md)

### `generate_fourier_features`

Occurrences: 2

Context: ...out = self.max_pool(out)         return out   def generate_fourier_features(pos, num_bands, max_resolution=(224, 224), concat...

[View in documentation](modeling_perceiver.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.latents    ...

[View in documentation](modeling_perceiver.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...cessorType = Callable[..., Any]  logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_perceiver.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...factor * input_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_perceiver.py_docs.md)

### `hidden_states`

Occurrences: 56

Context: ...den_state: Optional[torch.FloatTensor] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None     at...

[View in documentation](modeling_perceiver.py_docs.md)

### `image_chunk_size`

Occurrences: 3

Context: ...der queries         >>> nchunks = 128         >>> image_chunk_size = np.prod((16, 224, 224)) // nchunks         >>> ...

[View in documentation](modeling_perceiver.py_docs.md)

### `image_decoder`

Occurrences: 2

Context: ..., "audio": 0.0, "label": 1.0},         )          image_decoder = PerceiverBasicVideoAutoencodingDecoder(        ...

[View in documentation](modeling_perceiver.py_docs.md)

### `image_preprocessor`

Occurrences: 3

Context: ...           "sine_only": False,         }          image_preprocessor = PerceiverImagePreprocessor(             config,...

[View in documentation](modeling_perceiver.py_docs.md)

### `image_processor`

Occurrences: 8

Context: ...an then do a forward pass as follows:         >>> image_processor = PerceiverImageProcessor()         >>> url = "ht...

[View in documentation](modeling_perceiver.py_docs.md)

### `image_size`

Occurrences: 7

Context: ...embed images         >>> config = PerceiverConfig(image_size=224)         >>> preprocessor = PerceiverImagePre...

[View in documentation](modeling_perceiver.py_docs.md)

### `in_channels`

Occurrences: 26

Context: ...     "audio": PerceiverAudioPostprocessor(config, in_channels=config.output_num_channels),                 "ima...

[View in documentation](modeling_perceiver.py_docs.md)

### `index_dim`

Occurrences: 2

Context: ...els         self._index_dims = index_dims         index_dim = np.prod(index_dims)         self.position_embed...

[View in documentation](modeling_perceiver.py_docs.md)

### `index_dims`

Occurrences: 35

Context: ...coding_kwargs=dict(num_channels=config.d_latents, index_dims=1),         ...     use_query_residual=True,     ...

[View in documentation](modeling_perceiver.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...sLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_perceiver.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ....normal_(module.weight, mean=0.0, std=self.config.initializer_range)             if module.bias is not None:         ...

[View in documentation](modeling_perceiver.py_docs.md)

### `inp_dim`

Occurrences: 8

Context: ...elf.prep_type in ("conv1x1", "conv"):             inp_dim = self.out_channels         elif self.prep_type =...

[View in documentation](modeling_perceiver.py_docs.md)

### `input_channels`

Occurrences: 3

Context: ...Output(nn.Module):     def __init__(self, config, input_channels, output_channels):         super().__init__()    ...

[View in documentation](modeling_perceiver.py_docs.md)

### `input_ids`

Occurrences: 16

Context: ...>>> inputs = tokenizer(text, return_tensors="pt").input_ids          >>> with torch.no_grad():         ...   ...

[View in documentation](modeling_perceiver.py_docs.md)

### `input_is_dict`

Occurrences: 5

Context: ... postprocessor class for that modality.           input_is_dict (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modeling_perceiver.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ... = "perceiver"     main_input_name = "inputs"     input_modalities = "image"  # techinically can be anything but HF ...

[View in documentation](modeling_perceiver.py_docs.md)

### `input_preprocessor`

Occurrences: 20

Context: ...ional["PerceiverAbstractDecoder"] = None,         input_preprocessor: PreprocessorType = None,         output_postproc...

[View in documentation](modeling_perceiver.py_docs.md)

### `input_size`

Occurrences: 10

Context: ...low attention."""      def __init__(self, config, input_size, widening_factor):         super().__init__()    ...

[View in documentation](modeling_perceiver.py_docs.md)

### `input_without_pos`

Occurrences: 4

Context: ...der in self.modalities.items():             # Get input_without_pos for this modality if it exists.             input...

[View in documentation](modeling_perceiver.py_docs.md)

### `inputs_mask`

Occurrences: 11

Context: ...puts: Optional[torch.FloatTensor] = None,         inputs_mask: Optional[torch.FloatTensor] = None,         outp...

[View in documentation](modeling_perceiver.py_docs.md)

### `inputs_with_pos`

Occurrences: 6

Context: ...f self.concat_or_add_pos == "concat":             inputs_with_pos = torch.cat([inputs, pos_enc], dim=-1)         el...

[View in documentation](modeling_perceiver.py_docs.md)

### `inputs_without_pos`

Occurrences: 27

Context: ... is not None:             inputs, modality_sizes, inputs_without_pos = self.input_preprocessor(                 inputs...

[View in documentation](modeling_perceiver.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_perceiver.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 18

Context: ... ones it has been trained on, by         setting `interpolate_pos_encoding` to `True` in the forward of the model. This will...

[View in documentation](modeling_perceiver.py_docs.md)

### `invert_attention_mask`

Occurrences: 1

Context: ...eq_length]         extended_attention_mask = self.invert_attention_mask(attention_mask)          embedding_output = self....

[View in documentation](modeling_perceiver.py_docs.md)

### `is_cross_attention`

Occurrences: 15

Context: ...f __init__(         self,         config,         is_cross_attention=False,         qk_channels=None,         v_channe...

[View in documentation](modeling_perceiver.py_docs.md)

### `is_temporal`

Occurrences: 4

Context: ... # In this case, for convenience, we will declare is_temporal variable,         # which will show whether the d...

[View in documentation](modeling_perceiver.py_docs.md)

### `is_tracing`

Occurrences: 1

Context: ...for dynamic input shapes         if not torch.jit.is_tracing() and height == new_height and width == new_width...

[View in documentation](modeling_perceiver.py_docs.md)

### `kernel_size`

Occurrences: 4

Context: ...2 + (k - 2 * (k // 2)) - 1, k // 2) for k in self.kernel_size[::-1]])         )      def forward(self, input): ...

[View in documentation](modeling_perceiver.py_docs.md)

### `kv_dim`

Occurrences: 17

Context: ...         num_heads=1,         q_dim=None,         kv_dim=None,     ):         super().__init__()         s...

[View in documentation](modeling_perceiver.py_docs.md)

### `labels`

Occurrences: 42

Context: ...nsor` of shape `(1,)`, *optional*, returned when `labels` is provided):         Masked language modeling (...

[View in documentation](modeling_perceiver.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...   logits: Optional[torch.FloatTensor] = None     last_hidden_state: Optional[torch.FloatTensor] = None     hidden_st...

[View in documentation](modeling_perceiver.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...range(self.config.num_blocks):             for i, layer_module in enumerate(self.self_attends):                 ...

[View in documentation](modeling_perceiver.py_docs.md)

### `layer_output`

Occurrences: 8

Context: ...ttentions if we output attention weights          layer_output = apply_chunking_to_forward(             self.fee...

[View in documentation](modeling_perceiver.py_docs.md)

### `layer_outputs`

Occurrences: 9

Context: ...n the latents (hidden_states) and inputs:         layer_outputs = self.cross_attention(             hidden_states...

[View in documentation](modeling_perceiver.py_docs.md)

### `loss_fct`

Occurrences: 9

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss()  # -100 index = padding toke...

[View in documentation](modeling_perceiver.py_docs.md)

### `loss_function`

Occurrences: 3

Context: ...   if labels is not None:             loss = self.loss_function(labels, logits, self.config)          if not retu...

[View in documentation](modeling_perceiver.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...verConfig     base_model_prefix = "perceiver"     main_input_name = "inputs"     input_modalities = "image"  # tech...

[View in documentation](modeling_perceiver.py_docs.md)

### `mask_prob`

Occurrences: 2

Context: ...ality].expand(batch_size, -1, -1)                 mask_prob = self.mask_probs[modality]                 mask ...

[View in documentation](modeling_perceiver.py_docs.md)

### `mask_probs`

Occurrences: 9

Context: ...tPreprocessor(config),             },             mask_probs={"image": 0.0, "audio": 0.0, "label": 1.0},      ...

[View in documentation](modeling_perceiver.py_docs.md)

### `mask_token`

Occurrences: 3

Context: ...  if modality in self.mask_probs:                 mask_token = self.mask[modality].expand(batch_size, -1, -1) ...

[View in documentation](modeling_perceiver.py_docs.md)

### `mask_token_id`

Occurrences: 2

Context: ...    >>> inputs["input_ids"][0, 52:61] = tokenizer.mask_token_id         >>> labels = tokenizer(text, padding="max...

[View in documentation](modeling_perceiver.py_docs.md)

### `masked_lm_loss`

Occurrences: 5

Context: ....input_preprocessor.embeddings         )          masked_lm_loss = None         if labels is not None:            ...

[View in documentation](modeling_perceiver.py_docs.md)

### `masked_tokens_predictions`

Occurrences: 2

Context: ...logits.shape)         [1, 2048, 262]          >>> masked_tokens_predictions = logits[0, 52:61].argmax(dim=-1).tolist()       ...

[View in documentation](modeling_perceiver.py_docs.md)

### `math`

Occurrences: 4

Context: ..."""PyTorch Perceiver model."""  import abc import math from collections.abc import Callable, Mapping fro...

[View in documentation](modeling_perceiver.py_docs.md)

### `max_channel_size`

Occurrences: 4

Context: ...     def num_query_channels(self) -> int:         max_channel_size = max(decoder.num_query_channels for _, decoder i...

[View in documentation](modeling_perceiver.py_docs.md)

### `max_length`

Occurrences: 3

Context: ...g."         >>> inputs = tokenizer(text, padding="max_length", return_tensors="pt")         >>> # mask " missi...

[View in documentation](modeling_perceiver.py_docs.md)

### `max_pool`

Occurrences: 2

Context: ...tity()         self.relu = nn.ReLU()         self.max_pool = nn.MaxPool2d(kernel_size=3, stride=2)      def ...

[View in documentation](modeling_perceiver.py_docs.md)

### `max_position_embeddings`

Occurrences: 3

Context: ...or.num_channels,             "index_dims": config.max_position_embeddings,         }          self.perceiver = PerceiverMod...

[View in documentation](modeling_perceiver.py_docs.md)

### `max_resolution`

Occurrences: 18

Context: ... = {             "concat_pos": True,             "max_resolution": (224, 224),             "num_bands": 64,       ...

[View in documentation](modeling_perceiver.py_docs.md)

### `min_freq`

Occurrences: 2

Context: ...band.     """      batch_size = pos.shape[0]      min_freq = 1.0     # Nyquist frequency at the target resol...

[View in documentation](modeling_perceiver.py_docs.md)

### `min_padding_size`

Occurrences: 13

Context: ...or = PerceiverMultimodalPreprocessor(             min_padding_size=4,             modalities={                 "audi...

[View in documentation](modeling_perceiver.py_docs.md)

### `modality_sizes`

Occurrences: 37

Context: ...put_preprocessor is not None:             inputs, modality_sizes, inputs_without_pos = self.input_preprocessor(   ...

[View in documentation](modeling_perceiver.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_outputs import BaseModelOutputWithCrossAttentions from .....

[View in documentation](modeling_perceiver.py_docs.md)

### `modeling_perceiver`

Occurrences: 13

Context: ...el         >>> from transformers.models.perceiver.modeling_perceiver import (         ...     PerceiverTextPreprocesso...

[View in documentation](modeling_perceiver.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...import BaseModelOutputWithCrossAttentions from ...modeling_utils import PreTrainedModel from ...pytorch_utils impo...

[View in documentation](modeling_perceiver.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_perceiver.py_docs.md)

### `n_audio_samples`

Occurrences: 4

Context: ...onfig):         super().__init__(config)          n_audio_samples = config.num_frames * config.audio_samples_per_fr...

[View in documentation](modeling_perceiver.py_docs.md)

### `n_channels`

Occurrences: 1

Context: ...atTensor` of shape `(batch_size, sequence_length, n_channels)`: The Fourier position embeddings. If       `con...

[View in documentation](modeling_perceiver.py_docs.md)

### `n_xels_per_dim`

Occurrences: 4

Context: ..., index_dims[-1], N)`.     """      def _linspace(n_xels_per_dim):         return torch.linspace(start=output_rang...

[View in documentation](modeling_perceiver.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...xt_layer.permute(0, 2, 1, 3).contiguous()         new_context_layer_shape = context_layer.size()[:-2] + (hiddens,)         ...

[View in documentation](modeling_perceiver.py_docs.md)

### `new_height`

Occurrences: 4

Context: ..._positions = position_embeddings.shape[0]         new_height = new_width = torch_int(num_positions**0.5)      ...

[View in documentation](modeling_perceiver.py_docs.md)

### `new_width`

Occurrences: 4

Context: ...position_embeddings.shape[0]         new_height = new_width = torch_int(num_positions**0.5)          # always...

[View in documentation](modeling_perceiver.py_docs.md)

### `new_x_shape`

Occurrences: 2

Context: ...e_for_scores(self, x, channels_per_head):         new_x_shape = x.size()[:-1] + (self.num_heads, channels_per_h...

[View in documentation](modeling_perceiver.py_docs.md)

### `no_grad`

Occurrences: 4

Context: ... but HF impl has only image processor      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_perceiver.py_docs.md)

### `num_bands`

Occurrences: 20

Context: ...       "max_resolution": (224, 224),             "num_bands": 64,             "sine_only": False,         }  ...

[View in documentation](modeling_perceiver.py_docs.md)

### `num_blocks`

Occurrences: 1

Context: ...ore than once:         for _ in range(self.config.num_blocks):             for i, layer_module in enumerate(se...

[View in documentation](modeling_perceiver.py_docs.md)

### `num_channels`

Occurrences: 58

Context: ...ne:             qk_channels = q_dim         # V's num_channels determines the shape of the output of QKV-attenti...

[View in documentation](modeling_perceiver.py_docs.md)

### `num_classes`

Occurrences: 4

Context: ..._attentions=output_attentions)          # B x 1 x num_classes -> B x num_classes         logits = decoder_outpu...

[View in documentation](modeling_perceiver.py_docs.md)

### `num_cross_attend_heads`

Occurrences: 1

Context: ...atents}) must be divisible by"                 f" num_cross_attend_heads ({config.num_cross_attention_heads})."           ...

[View in documentation](modeling_perceiver.py_docs.md)

### `num_cross_attention_heads`

Occurrences: 3

Context: ...           )         if config.d_latents % config.num_cross_attention_heads != 0:             raise ValueError(              ...

[View in documentation](modeling_perceiver.py_docs.md)

### `num_dimensions`

Occurrences: 5

Context: ...""      @property     @abc.abstractmethod     def num_dimensions(self) -> int:         raise NotImplementedError  ...

[View in documentation](modeling_perceiver.py_docs.md)

### `num_dims`

Occurrences: 2

Context: ...f positional encodings last dimension."""         num_dims = len(self.max_resolution)         encoding_size ...

[View in documentation](modeling_perceiver.py_docs.md)

### `num_embeddings`

Occurrences: 1

Context: ...g = config         self.embeddings = nn.Embedding(num_embeddings=config.vocab_size, embedding_dim=config.d_model) ...

[View in documentation](modeling_perceiver.py_docs.md)

### `num_features`

Occurrences: 1

Context: ...        )         self.batchnorm = nn.BatchNorm2d(num_features=out_channels) if use_batchnorm else nn.Identity()...

[View in documentation](modeling_perceiver.py_docs.md)

### `num_frames`

Occurrences: 5

Context: ...ls)         >>> # patches have shape (batch_size, num_frames, num_channels, height, width)         >>> # the a...

[View in documentation](modeling_perceiver.py_docs.md)

### `num_heads`

Occurrences: 29

Context: ...k_channels=None,         v_channels=None,         num_heads=1,         q_dim=None,         kv_dim=None,     )...

[View in documentation](modeling_perceiver.py_docs.md)

### `num_labels`

Occurrences: 43

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, num_labels)`):         Classification (or regression if conf...

[View in documentation](modeling_perceiver.py_docs.md)

### `num_latents`

Occurrences: 3

Context: ...   self.latents = nn.Parameter(torch.randn(config.num_latents, config.d_latents))      def forward(self, batch_...

[View in documentation](modeling_perceiver.py_docs.md)

### `num_layers`

Occurrences: 2

Context: ...ling."""      def __init__(         self,         num_layers: int = 1,         in_channels: int = 3,         o...

[View in documentation](modeling_perceiver.py_docs.md)

### `num_outputs`

Occurrences: 6

Context: ... },                 ),             },             num_outputs=None,             output_num_channels=config.outp...

[View in documentation](modeling_perceiver.py_docs.md)

### `num_positions`

Occurrences: 2

Context: ...height: int, width: int) -> torch.Tensor:         num_positions = position_embeddings.shape[0]         new_height...

[View in documentation](modeling_perceiver.py_docs.md)

### `num_query_channels`

Occurrences: 14

Context: ...or      @property     @abc.abstractmethod     def num_query_channels(self):         raise NotImplementedError      @ab...

[View in documentation](modeling_perceiver.py_docs.md)

### `num_samples`

Occurrences: 3

Context: ...same common_channel_size.             batch_size, num_samples, num_channels = output.shape             pos_enc ...

[View in documentation](modeling_perceiver.py_docs.md)

### `num_self_attend_heads`

Occurrences: 1

Context: ...atents}) must be divisible by"                 f" num_self_attend_heads ({config.num_self_attention_heads})."            ...

[View in documentation](modeling_perceiver.py_docs.md)

### `num_self_attends_per_block`

Occurrences: 1

Context: ...tention_layers = []         for _ in range(config.num_self_attends_per_block):             layer = PerceiverLayer(            ...

[View in documentation](modeling_perceiver.py_docs.md)

### `num_self_attention_heads`

Occurrences: 3

Context: ...hese shapes.         if config.d_latents % config.num_self_attention_heads != 0:             raise ValueError(              ...

[View in documentation](modeling_perceiver.py_docs.md)

### `num_z_channels`

Occurrences: 2

Context: ...:             raise ValueError(                 f"num_z_channels ({config.d_latents}) must be divisible by"       ...

[View in documentation](modeling_perceiver.py_docs.md)

### `numpy`

Occurrences: 2

Context: ..._ from typing import Any, Optional, Union  import numpy as np import torch from torch import nn from torc...

[View in documentation](modeling_perceiver.py_docs.md)

### `operator`

Occurrences: 1

Context: ...mport dataclass from functools import reduce from operator import __add__ from typing import Any, Optional, ...

[View in documentation](modeling_perceiver.py_docs.md)

### `out_channels`

Occurrences: 34

Context: ...    ...     spatial_downsample=1,         ...     out_channels=256,         ...     position_encoding_type="trai...

[View in documentation](modeling_perceiver.py_docs.md)

### `output_attentions`

Occurrences: 60

Context: ...mask: Optional[torch.FloatTensor] = None,         output_attentions: Optional[bool] = False,     ) -> tuple[torch.Ten...

[View in documentation](modeling_perceiver.py_docs.md)

### `output_channels`

Occurrences: 8

Context: ...):     def __init__(self, config, input_channels, output_channels):         super().__init__()         self.dense =...

[View in documentation](modeling_perceiver.py_docs.md)

### `output_hidden_states`

Occurrences: 32

Context: ...utput_attentions: Optional[bool] = False,         output_hidden_states: Optional[bool] = False,         return_dict: Opt...

[View in documentation](modeling_perceiver.py_docs.md)

### `output_image_shape`

Occurrences: 5

Context: ...=image_preprocessor.num_channels,                 output_image_shape=config.train_size,                 rescale_factor...

[View in documentation](modeling_perceiver.py_docs.md)

### `output_index_dims`

Occurrences: 13

Context: ...ut_num_channels=config.d_latents,                 output_index_dims=config.max_position_embeddings,  # we need to def...

[View in documentation](modeling_perceiver.py_docs.md)

### `output_modality_sizes`

Occurrences: 3

Context: ...ampled_output_points is not None:                 output_modality_sizes = {                     "audio": subsampled_outpu...

[View in documentation](modeling_perceiver.py_docs.md)

### `output_num_channels`

Occurrences: 31

Context: ...cDecoder(                 config,                 output_num_channels=config.d_latents,                 output_index_di...

[View in documentation](modeling_perceiver.py_docs.md)

### `output_padded`

Occurrences: 5

Context: ...annels - num_channels],             )             output_padded = torch.cat([output, padding], dim=2)            ...

[View in documentation](modeling_perceiver.py_docs.md)

### `output_pos_enc`

Occurrences: 3

Context: ...pass trainable_position_encoding_kwargs")         output_pos_enc = PerceiverTrainablePositionEncoding(**trainable_...

[View in documentation](modeling_perceiver.py_docs.md)

### `output_position_encodings`

Occurrences: 7

Context: ... your own when querying the decoder.         self.output_position_encodings = None         self.position_encoding_type = posi...

[View in documentation](modeling_perceiver.py_docs.md)

### `output_postprocessor`

Occurrences: 9

Context: ...ut_preprocessor: PreprocessorType = None,         output_postprocessor: PostprocessorType = None,     ):         r"""   ...

[View in documentation](modeling_perceiver.py_docs.md)

### `output_range`

Occurrences: 4

Context: ...features   def build_linear_positions(index_dims, output_range=(-1.0, 1.0)):     """     Generate an array of po...

[View in documentation](modeling_perceiver.py_docs.md)

### `output_shape`

Occurrences: 11

Context: ...     concat_preprocessed_input=False,             output_shape=config.output_shape,             output_num_chann...

[View in documentation](modeling_perceiver.py_docs.md)

### `output_size`

Occurrences: 6

Context: ...            return self.output_position_encodings.output_size()         if self.final_project:             retu...

[View in documentation](modeling_perceiver.py_docs.md)

### `padded_ls`

Occurrences: 2

Context: ... a predictable ordering to the modalities         padded_ls = [padded[k] for k in sorted(padded.keys())]     ...

[View in documentation](modeling_perceiver.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...call, so it looses the flag             if module.padding_idx is not None and not getattr(module.weight, "_is_h...

[View in documentation](modeling_perceiver.py_docs.md)

### `per_pos_features`

Occurrences: 12

Context: ...sion.     # Output is size [n, d * num_bands]     per_pos_features = pos[0, :, :][:, :, None] * freq_bands[None, :, ...

[View in documentation](modeling_perceiver.py_docs.md)

### `pixel_values`

Occurrences: 19

Context: ...uts = image_processor(image, return_tensors="pt").pixel_values          >>> with torch.no_grad():         ...   ...

[View in documentation](modeling_perceiver.py_docs.md)

### `pos_dim`

Occurrences: 8

Context: ...         if self.project_pos_dim > 0:             pos_dim = self.project_pos_dim         else:             ...

[View in documentation](modeling_perceiver.py_docs.md)

### `pos_emb`

Occurrences: 15

Context: ...ion_encoding_type == "trainable":                 pos_emb = self.output_position_encodings(batch_size)     ...

[View in documentation](modeling_perceiver.py_docs.md)

### `pos_enc`

Occurrences: 16

Context: ...osition_encoding_type == "trainable":             pos_enc = self.position_embeddings(batch_size, interpolat...

[View in documentation](modeling_perceiver.py_docs.md)

### `position_embeddings`

Occurrences: 31

Context: ....initializer_range)         elif hasattr(module, "position_embeddings") and isinstance(module, PerceiverTrainablePositi...

[View in documentation](modeling_perceiver.py_docs.md)

### `position_encoding_kwargs`

Occurrences: 13

Context: ...  position_encoding_type="fourier",             # position_encoding_kwargs             fourier_position_encoding_kwargs=four...

[View in documentation](modeling_perceiver.py_docs.md)

### `position_encoding_only`

Occurrences: 10

Context: ...            use_query_residual=False,             position_encoding_only=True,             position_encoding_type="fourier...

[View in documentation](modeling_perceiver.py_docs.md)

### `position_encoding_type`

Occurrences: 53

Context: ...        ...     out_channels=256,         ...     position_encoding_type="trainable",         ...     concat_or_add_pos="c...

[View in documentation](modeling_perceiver.py_docs.md)

### `position_ids`

Occurrences: 2

Context: ...ts)          seq_length = inputs.shape[1]         position_ids = torch.arange(0, seq_length, device=inputs.devic...

[View in documentation](modeling_perceiver.py_docs.md)

### `positions_projection`

Occurrences: 9

Context: ... the position encoding to a target dimension:     positions_projection = nn.Linear(out_channels, project_pos_dim) if pro...

[View in documentation](modeling_perceiver.py_docs.md)

### `post_init`

Occurrences: 8

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_perceiver.py_docs.md)

### `postproc_type`

Occurrences: 4

Context: ...         Number of channels in the input.         postproc_type (`str`, *optional*, defaults to `"patches"`):    ...

[View in documentation](modeling_perceiver.py_docs.md)

### `predicted_class_idx`

Occurrences: 6

Context: ...icts one of the 1000 ImageNet classes         >>> predicted_class_idx = logits.argmax(-1).item()         >>> print("Pre...

[View in documentation](modeling_perceiver.py_docs.md)

### `prep_type`

Occurrences: 32

Context: ...rocessor(         ...     config,         ...     prep_type="conv1x1",         ...     spatial_downsample=1, ...

[View in documentation](modeling_perceiver.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_perceiver.py_docs.md)

### `project_pos_dim`

Occurrences: 24

Context: ....     concat_or_add_pos="concat",         ...     project_pos_dim=256,         ...     trainable_position_encoding_...

[View in documentation](modeling_perceiver.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward, meshgrid from ....

[View in documentation](modeling_perceiver.py_docs.md)

### `q_dim`

Occurrences: 18

Context: ...    v_channels=None,         num_heads=1,         q_dim=None,         kv_dim=None,     ):         super()...

[View in documentation](modeling_perceiver.py_docs.md)

### `q_head_dim`

Occurrences: 2

Context: ...-1, -2))          batch_size, num_heads, seq_len, q_head_dim = queries.shape         _, _, _, v_head_dim = val...

[View in documentation](modeling_perceiver.py_docs.md)

### `qk_channels`

Occurrences: 33

Context: ...config,         is_cross_attention=False,         qk_channels=None,         v_channels=None,         num_heads=...

[View in documentation](modeling_perceiver.py_docs.md)

### `qk_channels_per_head`

Occurrences: 3

Context: ...        self.v_channels = v_channels         self.qk_channels_per_head = self.qk_channels // num_heads         self.v_ch...

[View in documentation](modeling_perceiver.py_docs.md)

### `query_mask`

Occurrences: 9

Context: ...               z=sequence_output,                 query_mask=extended_attention_mask,                 output_a...

[View in documentation](modeling_perceiver.py_docs.md)

### `reduce`

Occurrences: 2

Context: ...ataclasses import dataclass from functools import reduce from operator import __add__ from typing import A...

[View in documentation](modeling_perceiver.py_docs.md)

### `requests`

Occurrences: 8

Context: ...... )         >>> import torch         >>> import requests         >>> from PIL import Image          >>> # ...

[View in documentation](modeling_perceiver.py_docs.md)

### `rescale_factor`

Occurrences: 5

Context: ...ut_image_shape=config.train_size,                 rescale_factor=100.0,                 # decoder kwargs          ...

[View in documentation](modeling_perceiver.py_docs.md)

### `restructure`

Occurrences: 3

Context: ...ttentions=decoder_outputs.cross_attentions)   def restructure(modality_sizes: ModalitySizeType, inputs: torch.T...

[View in documentation](modeling_perceiver.py_docs.md)

### `return_dict`

Occurrences: 66

Context: ...ut_hidden_states: Optional[bool] = False,         return_dict: Optional[bool] = True,     ) -> Union[tuple, Bas...

[View in documentation](modeling_perceiver.py_docs.md)

### `return_tensors`

Occurrences: 9

Context: ...hello world"         >>> inputs = tokenizer(text, return_tensors="pt").input_ids          >>> with torch.no_grad()...

[View in documentation](modeling_perceiver.py_docs.md)

### `samples_per_patch`

Occurrences: 11

Context: ...         prep_type="patches",                     samples_per_patch=config.samples_per_patch,                 ),     ...

[View in documentation](modeling_perceiver.py_docs.md)

### `self_attends`

Occurrences: 2

Context: ...self_attention_layers.append(layer)          self.self_attends = nn.ModuleList(self_attention_layers)      def f...

[View in documentation](modeling_perceiver.py_docs.md)

### `self_attention_layers`

Occurrences: 3

Context: ...es by applying this block more than once.         self_attention_layers = []         for _ in range(config.num_self_atten...

[View in documentation](modeling_perceiver.py_docs.md)

### `self_attention_widening_factor`

Occurrences: 1

Context: ...d_latents,                 widening_factor=config.self_attention_widening_factor,             )             self_attention_layers....

[View in documentation](modeling_perceiver.py_docs.md)

### `self_outputs`

Occurrences: 3

Context: ...l] = False,     ) -> tuple[torch.Tensor]:         self_outputs = self.self(             hidden_states,          ...

[View in documentation](modeling_perceiver.py_docs.md)

### `seq_len`

Occurrences: 4

Context: ...ranspose(-1, -2))          batch_size, num_heads, seq_len, q_head_dim = queries.shape         _, _, _, v_he...

[View in documentation](modeling_perceiver.py_docs.md)

### `seq_len_dim`

Occurrences: 2

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = PerceiverAttention( ...

[View in documentation](modeling_perceiver.py_docs.md)

### `seq_length`

Occurrences: 6

Context: ...priately."                 )          batch_size, seq_length, _ = inputs.size()         device = inputs.device...

[View in documentation](modeling_perceiver.py_docs.md)

### `sequence_length`

Occurrences: 4

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores ...

[View in documentation](modeling_perceiver.py_docs.md)

### `sequence_output`

Occurrences: 5

Context: ...       return_dict=return_dict,         )         sequence_output = encoder_outputs[0]          logits = None      ...

[View in documentation](modeling_perceiver.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...:         return self.embeddings.latents      def set_input_embeddings(self, value):         self.embeddings.latents = v...

[View in documentation](modeling_perceiver.py_docs.md)

### `sine_only`

Occurrences: 18

Context: ..., 224),             "num_bands": 64,             "sine_only": False,         }         trainable_position_enc...

[View in documentation](modeling_perceiver.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_perceiver.py_docs.md)

### `space_to_depth`

Occurrences: 2

Context: ...re- and post-processor classes for Perceiver. def space_to_depth(frames: torch.Tensor, temporal_block_size: int = ...

[View in documentation](modeling_perceiver.py_docs.md)

### `spatial_block_size`

Occurrences: 20

Context: ...ames: torch.Tensor, temporal_block_size: int = 1, spatial_block_size: int = 1) -> torch.Tensor:     """     Space to d...

[View in documentation](modeling_perceiver.py_docs.md)

### `spatial_downsample`

Occurrences: 21

Context: ...     ...     prep_type="conv1x1",         ...     spatial_downsample=1,         ...     out_channels=256,         ... ...

[View in documentation](modeling_perceiver.py_docs.md)

### `subsampled_index_dims`

Occurrences: 9

Context: ...       num_channels: Optional[int] = 128,         subsampled_index_dims: Optional[int] = None,         qk_channels: Optio...

[View in documentation](modeling_perceiver.py_docs.md)

### `subsampled_output_points`

Occurrences: 11

Context: ...mask: Optional[torch.FloatTensor] = None,         subsampled_output_points: Optional[dict[str, torch.Tensor]] = None,       ...

[View in documentation](modeling_perceiver.py_docs.md)

### `subsampled_points`

Occurrences: 20

Context: ...      inputs, modality_sizes, inputs_without_pos, subsampled_points=subsampled_output_points             )           ...

[View in documentation](modeling_perceiver.py_docs.md)

### `temporal_block_size`

Occurrences: 7

Context: ...rceiver. def space_to_depth(frames: torch.Tensor, temporal_block_size: int = 1, spatial_block_size: int = 1) -> torch.T...

[View in documentation](modeling_perceiver.py_docs.md)

### `temporal_downsample`

Occurrences: 11

Context: ...  conv_after_patching_in_channels=54,             temporal_downsample=2,             position_encoding_type="fourier", ...

[View in documentation](modeling_perceiver.py_docs.md)

### `text_preprocessor`

Occurrences: 5

Context: ...onfig):         super().__init__(config)          text_preprocessor = PerceiverTextPreprocessor(config)          trai...

[View in documentation](modeling_perceiver.py_docs.md)

### `torch`

Occurrences: 233

Context: ...t Any, Optional, Union  import numpy as np import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_perceiver.py_docs.md)

### `torch.nn`

Occurrences: 3

Context: ...umpy as np import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_perceiver.py_docs.md)

### `torch_int`

Occurrences: 2

Context: ...tils import ModelOutput, auto_docstring, logging, torch_int from .configuration_perceiver import PerceiverCon...

[View in documentation](modeling_perceiver.py_docs.md)

### `train_size`

Occurrences: 3

Context: ..._bands": 64,             "max_resolution": config.train_size,             "sine_only": False,             "con...

[View in documentation](modeling_perceiver.py_docs.md)

### `trainable_position_encoding_kwargs`

Occurrences: 14

Context: ...   num_channels=config.d_latents,         ...     trainable_position_encoding_kwargs=dict(num_channels=config.d_latents, index_dims=1)...

[View in documentation](modeling_perceiver.py_docs.md)

### `trainable_position_encoding_kwargs_decoder`

Occurrences: 10

Context: ...ssor = PerceiverTextPreprocessor(config)          trainable_position_encoding_kwargs_decoder = {             "num_channels": text_preprocessor...

[View in documentation](modeling_perceiver.py_docs.md)

### `trainable_position_encoding_kwargs_preprocessor`

Occurrences: 2

Context: ...onfig):         super().__init__(config)          trainable_position_encoding_kwargs_preprocessor = {"num_channels": 256, "index_dims": config.imag...

[View in documentation](modeling_perceiver.py_docs.md)

### `transformers`

Occurrences: 9

Context: ...    Examples:          ```python         >>> from transformers import PerceiverConfig, PerceiverTokenizer, Perce...

[View in documentation](modeling_perceiver.py_docs.md)

### `transformers.models.perceiver.modeling_perceiver`

Occurrences: 1

Context: ...erImageProcessor, PerceiverModel         >>> from transformers.models.perceiver.modeling_perceiver import (         ...     PerceiverTextPreprocesso...

[View in documentation](modeling_perceiver.py_docs.md)

### `transpose_for_scores`

Occurrences: 4

Context: ...out(config.attention_probs_dropout_prob)      def transpose_for_scores(self, x, channels_per_head):         new_x_shape ...

[View in documentation](modeling_perceiver.py_docs.md)

### `typing`

Occurrences: 1

Context: ...s import reduce from operator import __add__ from typing import Any, Optional, Union  import numpy as np i...

[View in documentation](modeling_perceiver.py_docs.md)

### `unravel_index`

Occurrences: 3

Context: ...r, the inputs aren't flattened, that's why we use unravel_index             # to get the indices for the unflatte...

[View in documentation](modeling_perceiver.py_docs.md)

### `use_batchnorm`

Occurrences: 4

Context: ... int = 3,         out_channels: int = 64,         use_batchnorm: bool = True,     ):         """         Construc...

[View in documentation](modeling_perceiver.py_docs.md)

### `use_query_residual`

Occurrences: 25

Context: ...         q_dim=None,         kv_dim=None,         use_query_residual=True,     ):         super().__init__()         #...

[View in documentation](modeling_perceiver.py_docs.md)

### `use_return_dict`

Occurrences: 8

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if self.input_preprocessor is not None: ...

[View in documentation](modeling_perceiver.py_docs.md)

### `v_channels`

Occurrences: 29

Context: ...ttention=False,         qk_channels=None,         v_channels=None,         num_heads=1,         q_dim=None,   ...

[View in documentation](modeling_perceiver.py_docs.md)

### `v_channels_per_head`

Occurrences: 2

Context: ...head = self.qk_channels // num_heads         self.v_channels_per_head = self.v_channels // num_heads          # Layer n...

[View in documentation](modeling_perceiver.py_docs.md)

### `v_head_dim`

Occurrences: 2

Context: ..._len, q_head_dim = queries.shape         _, _, _, v_head_dim = values.shape         hiddens = self.num_heads *...

[View in documentation](modeling_perceiver.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...r` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores of the language mod...

[View in documentation](modeling_perceiver.py_docs.md)

### `widening_factor`

Occurrences: 12

Context: ...n."""      def __init__(self, config, input_size, widening_factor):         super().__init__()         self.dense1 ...

[View in documentation](modeling_perceiver.py_docs.md)

### `x_idx`

Occurrences: 1

Context: ...rray             # unravel_index returns a tuple (x_idx, y_idx, ...)             # stack to get the [n, d...

[View in documentation](modeling_perceiver.py_docs.md)

### `y_idx`

Occurrences: 1

Context: ...          # unravel_index returns a tuple (x_idx, y_idx, ...)             # stack to get the [n, d] tenso...

[View in documentation](modeling_perceiver.py_docs.md)

