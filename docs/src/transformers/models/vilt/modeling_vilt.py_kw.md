# Keywords: modeling_vilt.py

**File**: `src/transformers/models/vilt/modeling_vilt.py`
**Keywords extracted**: 224

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...port CrossEntropyLoss  from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_vilt.py_docs.md)

### `BaseModelOutput`

Occurrences: 2

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPooling,     MaskedLMOutp...

[View in documentation](modeling_vilt.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 3

Context: ...odeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPooling,     MaskedLMOutput,     ModelOutput,     Sequenc...

[View in documentation](modeling_vilt.py_docs.md)

### `BertModel`

Occurrences: 1

Context: ... attention mask is (precomputed for all layers in BertModel forward() function)             attention_scores ...

[View in documentation](modeling_vilt.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 4

Context: ...t torch from torch import nn from torch.nn import CrossEntropyLoss  from ...activations import ACT2FN from ...modeli...

[View in documentation](modeling_vilt.py_docs.md)

### `FloatTensor`

Occurrences: 45

Context: ...ionOutput(ModelOutput):     r"""     loss (`torch.FloatTensor` of shape `(1,)`, *optional*, returned when `labe...

[View in documentation](modeling_vilt.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_vilt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...ding=utf-8 # Copyright 2022 NAVER AI Labs and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_vilt.py_docs.md)

### `Image`

Occurrences: 12

Context: ...class ViltPatchEmbeddings(nn.Module):     """     Image to Patch Embedding.     """      def __init__(sel...

[View in documentation](modeling_vilt.py_docs.md)

### `LayerNorm`

Occurrences: 11

Context: ...ype_vocab_size, config.hidden_size)          self.LayerNorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_vilt.py_docs.md)

### `LongTensor`

Occurrences: 27

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.F...

[View in documentation](modeling_vilt.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...seModelOutputWithPooling,     MaskedLMOutput,     ModelOutput,     SequenceClassifierOutput,     TokenClassifie...

[View in documentation](modeling_vilt.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...     self.config = config         self.layer = nn.ModuleList([ViltLayer(config) for _ in range(config.num_hidd...

[View in documentation](modeling_vilt.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...         if labels is not None:             raise NotImplementedError("Training is not yet supported.")          output...

[View in documentation](modeling_vilt.py_docs.md)

### `Optional`

Occurrences: 71

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_vilt.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...pytorch_utils import meshgrid from ...uti...

[View in documentation](modeling_vilt.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch ViLT model."""  import collections.abc import mat...

[View in documentation](modeling_vilt.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 5

Context: ...Pooling,     MaskedLMOutput,     ModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_ut...

[View in documentation](modeling_vilt.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...egression if config.num_labels==1) scores (before SoftMax).     hidden_states (`list[tuple(torch.FloatTenso...

[View in documentation](modeling_vilt.py_docs.md)

### `TextEmbeddings`

Occurrences: 2

Context: ... # text embeddings         self.text_embeddings = TextEmbeddings(config)         # patch embeddings         self.c...

[View in documentation](modeling_vilt.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...   ModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modeling_vilt.py_docs.md)

### `ValueError`

Occurrences: 8

Context: ..._channels != self.num_channels:             raise ValueError(                 "Make sure that the channel dime...

[View in documentation](modeling_vilt.py_docs.md)

### `ViltAttention`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class ViltAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_vilt.py_docs.md)

### `ViltConfig`

Occurrences: 5

Context: ...ocstring, logging from .configuration_vilt import ViltConfig   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](modeling_vilt.py_docs.md)

### `ViltEmbeddings`

Occurrences: 3

Context: ...al[list[tuple[torch.FloatTensor]]] = None   class ViltEmbeddings(nn.Module):     """     Construct the text and pa...

[View in documentation](modeling_vilt.py_docs.md)

### `ViltEncoder`

Occurrences: 2

Context: ...utput,) + outputs          return outputs   class ViltEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_vilt.py_docs.md)

### `ViltForImageAndTextRetrieval`

Occurrences: 4

Context: ... retrieval, e.g. MSCOCO and F30K.     """ ) class ViltForImageAndTextRetrieval(ViltPreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_vilt.py_docs.md)

### `ViltForImagesAndTextClassification`

Occurrences: 5

Context: ...(     custom_intro="""     Class for outputs of [`ViltForImagesAndTextClassification`].     """ ) class ViltForImagesAndTextClassifica...

[View in documentation](modeling_vilt.py_docs.md)

### `ViltForImagesAndTextClassificationOutput`

Occurrences: 3

Context: ...ForImagesAndTextClassification`].     """ ) class ViltForImagesAndTextClassificationOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_vilt.py_docs.md)

### `ViltForMaskedLM`

Occurrences: 4

Context: ...n top as done during pretraining.     """ ) class ViltForMaskedLM(ViltPreTrainedModel):     _tied_weights_keys = { ...

[View in documentation](modeling_vilt.py_docs.md)

### `ViltForQuestionAnswering`

Occurrences: 4

Context: ...estion answering, e.g. for VQAv2.     """ ) class ViltForQuestionAnswering(ViltPreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_vilt.py_docs.md)

### `ViltForTokenClassification`

Occurrences: 2

Context: ...ons=attentions,         )   @auto_docstring class ViltForTokenClassification(ViltPreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_vilt.py_docs.md)

### `ViltIntermediate`

Occurrences: 2

Context: ...modeling_vit.ViTIntermediate with ViT->Vilt class ViltIntermediate(nn.Module):     def __init__(self, config: ViltCo...

[View in documentation](modeling_vilt.py_docs.md)

### `ViltLayer`

Occurrences: 4

Context: ...    """     The residual connection is defined in ViltLayer instead of here (as is the case with other models...

[View in documentation](modeling_vilt.py_docs.md)

### `ViltMLMHead`

Occurrences: 2

Context: ...vilt = ViltModel(config)         self.mlm_score = ViltMLMHead(config)          # Initialize weights and apply f...

[View in documentation](modeling_vilt.py_docs.md)

### `ViltModel`

Occurrences: 9

Context: ...gs", "ViltSelfAttention"]   @auto_docstring class ViltModel(ViltPreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_vilt.py_docs.md)

### `ViltOutput`

Occurrences: 2

Context: ...s.vit.modeling_vit.ViTOutput with ViT->Vilt class ViltOutput(nn.Module):     def __init__(self, config: ViltCo...

[View in documentation](modeling_vilt.py_docs.md)

### `ViltPatchEmbeddings`

Occurrences: 2

Context: ...fig.hidden_size))         self.patch_embeddings = ViltPatchEmbeddings(config)         num_patches = self.patch_embeddin...

[View in documentation](modeling_vilt.py_docs.md)

### `ViltPooler`

Occurrences: 2

Context: ... eps=config.layer_norm_eps)         self.pooler = ViltPooler(config) if add_pooling_layer else None          #...

[View in documentation](modeling_vilt.py_docs.md)

### `ViltPreTrainedModel`

Occurrences: 8

Context: ...elf_attentions,         )   @auto_docstring class ViltPreTrainedModel(PreTrainedModel):     config: ViltConfig     base...

[View in documentation](modeling_vilt.py_docs.md)

### `ViltPredictionHeadTransform`

Occurrences: 2

Context: ... attentions=outputs.attentions,         )   class ViltPredictionHeadTransform(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_vilt.py_docs.md)

### `ViltProcessor`

Occurrences: 10

Context: ...   ```python         >>> from transformers import ViltProcessor, ViltModel         >>> from PIL import Image     ...

[View in documentation](modeling_vilt.py_docs.md)

### `ViltSelfAttention`

Occurrences: 3

Context: ....to(dtype=target_dtype))         return x   class ViltSelfAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_vilt.py_docs.md)

### `ViltSelfOutput`

Occurrences: 2

Context: ...t.modeling_vit.ViTSelfOutput with ViT->Vilt class ViltSelfOutput(nn.Module):     """     The residual connection i...

[View in documentation](modeling_vilt.py_docs.md)

### `__init__`

Occurrences: 38

Context: ...re equivalent to ViT embeddings.     """      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_vilt.py_docs.md)

### `add_pooling_layer`

Occurrences: 4

Context: ...tPreTrainedModel):     def __init__(self, config, add_pooling_layer=True):         r"""         add_pooling_layer (bo...

[View in documentation](modeling_vilt.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...         mode="bilinear",                         align_corners=True,                     ),                     ...

[View in documentation](modeling_vilt.py_docs.md)

### `all_head_size`

Occurrences: 5

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_vilt.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...s=False,         return_dict=True,     ):         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_vilt.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          for ...

[View in documentation](modeling_vilt.py_docs.md)

### `as_tuple`

Occurrences: 2

Context: ...image_length)          valid_idx = x_mask.nonzero(as_tuple=False)         non_valid_idx = (1 - x_mask).nonze...

[View in documentation](modeling_vilt.py_docs.md)

### `attention_head_size`

Occurrences: 6

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_vilt.py_docs.md)

### `attention_mask`

Occurrences: 35

Context: ...forward(         self,         input_ids,         attention_mask,         token_type_ids,         pixel_values,   ...

[View in documentation](modeling_vilt.py_docs.md)

### `attention_output`

Occurrences: 5

Context: ...ates, attention_mask, output_attentions)          attention_output = self.output(self_outputs[0], hidden_states)    ...

[View in documentation](modeling_vilt.py_docs.md)

### `attention_probs`

Occurrences: 5

Context: ...ze the attention scores to probabilities.         attention_probs = nn.Softmax(dim=-1)(attention_scores)          #...

[View in documentation](modeling_vilt.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...v_bias)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)      def forward(self, hidden_states, attention_...

[View in documentation](modeling_vilt.py_docs.md)

### `attention_scores`

Occurrences: 6

Context: ...nd "key" to get the raw attention scores.         attention_scores = torch.matmul(query_layer, key_layer.transpose(-...

[View in documentation](modeling_vilt.py_docs.md)

### `auto_docstring`

Occurrences: 15

Context: ...ytorch_utils import meshgrid from ...utils import auto_docstring, logging from .configuration_vilt import ViltConf...

[View in documentation](modeling_vilt.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...odel(PreTrainedModel):     config: ViltConfig     base_model_prefix = "vilt"     input_modalities = ["image", "text"]...

[View in documentation](modeling_vilt.py_docs.md)

### `batch_size`

Occurrences: 26

Context: ... loss.     logits (`torch.FloatTensor` of shape `(batch_size, config.num_labels)`):         Classification (or...

[View in documentation](modeling_vilt.py_docs.md)

### `binary_cross_entropy_with_logits`

Occurrences: 1

Context: ...o(logits.device)             loss = nn.functional.binary_cross_entropy_with_logits(logits, labels) * labels.shape[1]             # s...

[View in documentation](modeling_vilt.py_docs.md)

### `buffered_token_type_ids`

Occurrences: 2

Context: ... hasattr(self, "token_type_ids"):                 buffered_token_type_ids = self.token_type_ids[:, :seq_length]            ...

[View in documentation](modeling_vilt.py_docs.md)

### `buffered_token_type_ids_expanded`

Occurrences: 2

Context: ...lf.token_type_ids[:, :seq_length]                 buffered_token_type_ids_expanded = buffered_token_type_ids.expand(input_shape[0], ...

[View in documentation](modeling_vilt.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 2

Context: ... config):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_vilt.py_docs.md)

### `cls_token`

Occurrences: 2

Context: ...s(config)         # patch embeddings         self.cls_token = nn.Parameter(torch.zeros(1, 1, config.hidden_si...

[View in documentation](modeling_vilt.py_docs.md)

### `cls_tokens`

Occurrences: 2

Context: ..., 1]].view(batch_size, -1, num_channels)          cls_tokens = self.cls_token.expand(batch_size, -1, -1)      ...

[View in documentation](modeling_vilt.py_docs.md)

### `collections.abc`

Occurrences: 3

Context: ...er the License. """PyTorch ViLT model."""  import collections.abc import math from dataclasses import dataclass fro...

[View in documentation](modeling_vilt.py_docs.md)

### `configuration_vilt`

Occurrences: 1

Context: ...rom ...utils import auto_docstring, logging from .configuration_vilt import ViltConfig   logger = logging.get_logger(_...

[View in documentation](modeling_vilt.py_docs.md)

### `context_layer`

Occurrences: 8

Context: ...on_probs = self.dropout(attention_probs)          context_layer = torch.matmul(attention_probs, value_layer)     ...

[View in documentation](modeling_vilt.py_docs.md)

### `custom_intro`

Occurrences: 5

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Class for outputs of [`ViltForImagesAndTe...

[View in documentation](modeling_vilt.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...llections.abc import math from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_vilt.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...odel."""  import collections.abc import math from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_vilt.py_docs.md)

### `effective_resolution`

Occurrences: 4

Context: ... # if res is 384 x 640, 12 * 20 = 240             effective_resolution = x_h * x_w             max_image_length = effect...

[View in documentation](modeling_vilt.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ... self.config.image_size), device=device)          embedding_output, attention_mask = self.embeddings(             in...

[View in documentation](modeling_vilt.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_vilt.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ...ention_mask(attention_mask, input_shape)          encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_vilt.py_docs.md)

### `extended_attention_mask`

Occurrences: 2

Context: ...ed to make it broadcastable to all heads.         extended_attention_mask: torch.Tensor = self.get_extended_attention_mask(...

[View in documentation](modeling_vilt.py_docs.md)

### `first_token_tensor`

Occurrences: 2

Context: ...rresponding         # to the first token.         first_token_tensor = hidden_states[:, 0]         pooled_output = sel...

[View in documentation](modeling_vilt.py_docs.md)

### `forward`

Occurrences: 25

Context: ..., x_mask, (patch_index, (height, width))      def forward(         self,         input_ids,         attenti...

[View in documentation](modeling_vilt.py_docs.md)

### `from`

Occurrences: 26

Context: ...iLT model."""  import collections.abc import math from dataclasses import dataclass from typing import O...

[View in documentation](modeling_vilt.py_docs.md)

### `from_pretrained`

Occurrences: 10

Context: ...llo world"          >>> processor = ViltProcessor.from_pretrained("dandelin/vilt-b32-mlm")         >>> model = Vilt...

[View in documentation](modeling_vilt.py_docs.md)

### `from_seq_length`

Occurrences: 1

Context: ... a self-attention mask of dimensions [batch_size, from_seq_length, to_seq_length]         # ourselves in which case...

[View in documentation](modeling_vilt.py_docs.md)

### `full_like`

Occurrences: 1

Context: ...s + self.token_type_embeddings(             torch.full_like(image_masks, image_token_type_idx, dtype=torch.lo...

[View in documentation](modeling_vilt.py_docs.md)

### `get_extended_attention_mask`

Occurrences: 1

Context: ...     extended_attention_mask: torch.Tensor = self.get_extended_attention_mask(attention_mask, input_shape)          encoder_out...

[View in documentation](modeling_vilt.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.text_embedd...

[View in documentation](modeling_vilt.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...uration_vilt import ViltConfig   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_vilt.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_output_embeddings(self):         return self.mlm_score.decoder     ...

[View in documentation](modeling_vilt.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      def forward(         self,         h...

[View in documentation](modeling_vilt.py_docs.md)

### `hidden_act`

Occurrences: 6

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_vilt.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...en_size)         self.dropout = nn.Dropout(config.hidden_dropout_prob)         self.config = config      def visual_emb...

[View in documentation](modeling_vilt.py_docs.md)

### `hidden_size`

Occurrences: 46

Context: ...ch layer) of shape `(batch_size, sequence_length, hidden_size)`.         Hidden-states of the model at the outp...

[View in documentation](modeling_vilt.py_docs.md)

### `hidden_states`

Occurrences: 70

Context: ...onfig.num_labels==1) scores (before SoftMax).     hidden_states (`list[tuple(torch.FloatTensor)]`, *optional*, re...

[View in documentation](modeling_vilt.py_docs.md)

### `image_batch_size`

Occurrences: 3

Context: ...fy either pixel_values or image_embeds")          image_batch_size = pixel_values.shape[0] if pixel_values is not No...

[View in documentation](modeling_vilt.py_docs.md)

### `image_embeds`

Occurrences: 41

Context: ...       pixel_mask,         inputs_embeds,         image_embeds,         image_token_type_idx=1,     ):         #...

[View in documentation](modeling_vilt.py_docs.md)

### `image_masks`

Occurrences: 4

Context: ...f image_embeds is None:             image_embeds, image_masks, patch_index = self.visual_embed(                ...

[View in documentation](modeling_vilt.py_docs.md)

### `image_size`

Occurrences: 14

Context: ..., width = x.shape         patch_dim = self.config.image_size // self.config.patch_size         spatial_pos = s...

[View in documentation](modeling_vilt.py_docs.md)

### `image_token_type_idx`

Occurrences: 9

Context: ...     inputs_embeds,         image_embeds,         image_token_type_idx=1,     ):         # PART 1: text embeddings      ...

[View in documentation](modeling_vilt.py_docs.md)

### `inferred_token`

Occurrences: 4

Context: ...l = len(re.findall("\[MASK\]", text))         >>> inferred_token = [text]          >>> # gradually fill in the MAS...

[View in documentation](modeling_vilt.py_docs.md)

### `input_ids`

Occurrences: 41

Context: ..., width))      def forward(         self,         input_ids,         attention_mask,         token_type_ids, ...

[View in documentation](modeling_vilt.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...ig: ViltConfig     base_model_prefix = "vilt"     input_modalities = ["image", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_vilt.py_docs.md)

### `input_shape`

Occurrences: 9

Context: ...e):         if input_ids is not None:             input_shape = input_ids.size()         else:             inpu...

[View in documentation](modeling_vilt.py_docs.md)

### `input_tensor`

Occurrences: 3

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_vilt.py_docs.md)

### `inputs_embeds`

Occurrences: 33

Context: ...        pixel_values,         pixel_mask,         inputs_embeds,         image_embeds,         image_token_type_i...

[View in documentation](modeling_vilt.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_vilt.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_vilt.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...projection = nn.Conv2d(num_channels, hidden_size, kernel_size=patch_size, stride=patch_size)      def forward(s...

[View in documentation](modeling_vilt.py_docs.md)

### `key_layer`

Occurrences: 2

Context: ...e)             .transpose(1, 2)         )         key_layer = (             self.key(hidden_states)          ...

[View in documentation](modeling_vilt.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...None)         return BaseModelOutput(             last_hidden_state=hidden_states,             hidden_states=all_hidd...

[View in documentation](modeling_vilt.py_docs.md)

### `last_hidden_states`

Occurrences: 1

Context: ...        >>> outputs = model(**inputs)         >>> last_hidden_states = outputs.last_hidden_state         ```"""       ...

[View in documentation](modeling_vilt.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...() if output_attentions else None          for i, layer_module in enumerate(self.layer):             if output_h...

[View in documentation](modeling_vilt.py_docs.md)

### `layer_norm_eps`

Occurrences: 5

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_vilt.py_docs.md)

### `layer_output`

Occurrences: 6

Context: ...norm is also applied after self-attention         layer_output = self.layernorm_after(hidden_states)         lay...

[View in documentation](modeling_vilt.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...all_hidden_states + (hidden_states,)              layer_outputs = layer_module(hidden_states, attention_mask, out...

[View in documentation](modeling_vilt.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ...den_size, eps=config.layer_norm_eps)         self.layernorm_after = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_vilt.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ...    self.output = ViltOutput(config)         self.layernorm_before = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_vilt.py_docs.md)

### `loss_fct`

Occurrences: 6

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss()  # -100 index = padding toke...

[View in documentation](modeling_vilt.py_docs.md)

### `masked_lm_loss`

Occurrences: 5

Context: ...m_logits = self.mlm_score(text_features)          masked_lm_loss = None         if labels is not None:            ...

[View in documentation](modeling_vilt.py_docs.md)

### `math`

Occurrences: 2

Context: ...rch ViLT model."""  import collections.abc import math from dataclasses import dataclass from typing imp...

[View in documentation](modeling_vilt.py_docs.md)

### `max_image_length`

Occurrences: 11

Context: ... def visual_embed(self, pixel_values, pixel_mask, max_image_length=200):         _, _, ph, pw = self.patch_embedding...

[View in documentation](modeling_vilt.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...   self.position_embeddings = nn.Embedding(config.max_position_embeddings, config.hidden_size)         self.token_type_embe...

[View in documentation](modeling_vilt.py_docs.md)

### `meshgrid`

Occurrences: 2

Context: ...port PreTrainedModel from ...pytorch_utils import meshgrid from ...utils import auto_docstring, logging from...

[View in documentation](modeling_vilt.py_docs.md)

### `mlm_ids`

Occurrences: 2

Context: ....shape[1] - 1, :]         ...         mlm_values, mlm_ids = mlm_logits.softmax(dim=-1).max(dim=-1)         ...

[View in documentation](modeling_vilt.py_docs.md)

### `mlm_logits`

Occurrences: 9

Context: ...values=encoding.pixel_values)         ...         mlm_logits = outputs.logits[0]  # shape (seq_len, vocab_size...

[View in documentation](modeling_vilt.py_docs.md)

### `mlm_score`

Occurrences: 6

Context: ...rainedModel):     _tied_weights_keys = {         "mlm_score.decoder.weight": "vilt.embeddings.text_embeddings...

[View in documentation](modeling_vilt.py_docs.md)

### `mlm_values`

Occurrences: 3

Context: ... : input_ids.shape[1] - 1, :]         ...         mlm_values, mlm_ids = mlm_logits.softmax(dim=-1).max(dim=-1)...

[View in documentation](modeling_vilt.py_docs.md)

### `modality_type_vocab_size`

Occurrences: 1

Context: ... self.token_type_embeddings = nn.Embedding(config.modality_type_vocab_size, config.hidden_size)         self.dropout = nn.Dr...

[View in documentation](modeling_vilt.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...pyLoss  from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_vilt.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modeling_vilt.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...pytorch_utils impo...

[View in documentation](modeling_vilt.py_docs.md)

### `modeling_vit`

Occurrences: 3

Context: ...n outputs   # Copied from transformers.models.vit.modeling_vit.ViTSelfOutput with ViT->Vilt class ViltSelfOutput...

[View in documentation](modeling_vilt.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...xt_layer.permute(0, 2, 1, 3).contiguous()         new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_vilt.py_docs.md)

### `new_embeddings`

Occurrences: 3

Context: ...core.decoder      def set_output_embeddings(self, new_embeddings):         self.mlm_score.decoder = new_embeddings...

[View in documentation](modeling_vilt.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...he MASK tokens, one by one         >>> with torch.no_grad():         ...     for i in range(tl):         .....

[View in documentation](modeling_vilt.py_docs.md)

### `non_valid_idx`

Occurrences: 3

Context: ...alid_idx = x_mask.nonzero(as_tuple=False)         non_valid_idx = (1 - x_mask).nonzero(as_tuple=False)         un...

[View in documentation](modeling_vilt.py_docs.md)

### `non_valid_nums`

Occurrences: 2

Context: ...nums = [v.size(0) for v in valid_row_idx]         non_valid_nums = [v.size(0) for v in non_valid_row_idx]         ...

[View in documentation](modeling_vilt.py_docs.md)

### `non_valid_row_idx`

Occurrences: 3

Context: ...lid_idx[:, 0] == u] for u in unique_rows]         non_valid_row_idx = [non_valid_idx[non_valid_idx[:, 0] == u] for u ...

[View in documentation](modeling_vilt.py_docs.md)

### `num_attention_heads`

Occurrences: 9

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_vilt.py_docs.md)

### `num_channels`

Occurrences: 12

Context: ..._mask[:, 0].sum(dim=2)[:, 0]          batch_size, num_channels, height, width = x.shape         patch_dim = self...

[View in documentation](modeling_vilt.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...duleList([ViltLayer(config) for _ in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modeling_vilt.py_docs.md)

### `num_images`

Occurrences: 14

Context: ...tModel(config)          # Classifier head         num_images = config.num_images         self.classifier = nn....

[View in documentation](modeling_vilt.py_docs.md)

### `num_labels`

Occurrences: 16

Context: ...:         Classification (or regression if config.num_labels==1) loss.     logits (`torch.FloatTensor` of shap...

[View in documentation](modeling_vilt.py_docs.md)

### `num_patches`

Occurrences: 12

Context: ..._embeddings = ViltPatchEmbeddings(config)         num_patches = self.patch_embeddings.num_patches         self....

[View in documentation](modeling_vilt.py_docs.md)

### `output_attentions`

Occurrences: 39

Context: ...forward(self, hidden_states, attention_mask=None, output_attentions=False):         batch_size, seq_length, _ = hidde...

[View in documentation](modeling_vilt.py_docs.md)

### `output_hidden_states`

Occurrences: 34

Context: ...(torch.FloatTensor)]`, *optional*, returned when `output_hidden_states=True` is passed or when `config.output_hidden_sta...

[View in documentation](modeling_vilt.py_docs.md)

### `pad_choice`

Occurrences: 2

Context: ...[valid_choice])             else:                 pad_choice = torch.multinomial(torch.ones(nv).float(), p, re...

[View in documentation](modeling_vilt.py_docs.md)

### `pad_nums`

Occurrences: 2

Context: ... = [v.size(0) for v in non_valid_row_idx]         pad_nums = [max_image_length - v for v in valid_nums]     ...

[View in documentation](modeling_vilt.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...ocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(...

[View in documentation](modeling_vilt.py_docs.md)

### `padding_idx`

Occurrences: 1

Context: ....Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embedd...

[View in documentation](modeling_vilt.py_docs.md)

### `patch_dim`

Occurrences: 3

Context: ...ze, num_channels, height, width = x.shape         patch_dim = self.config.image_size // self.config.patch_siz...

[View in documentation](modeling_vilt.py_docs.md)

### `patch_embeddings`

Occurrences: 4

Context: ...rch.zeros(1, 1, config.hidden_size))         self.patch_embeddings = ViltPatchEmbeddings(config)         num_patches...

[View in documentation](modeling_vilt.py_docs.md)

### `patch_index`

Occurrences: 13

Context: ...ose(1, 2)         # Set `device` here, otherwise `patch_index` will always be on `CPU` and will fail near the e...

[View in documentation](modeling_vilt.py_docs.md)

### `patch_size`

Occurrences: 17

Context: ...patch_dim = self.config.image_size // self.config.patch_size         spatial_pos = self.position_embeddings[:,...

[View in documentation](modeling_vilt.py_docs.md)

### `pixel_mask`

Occurrences: 25

Context: ... config      def visual_embed(self, pixel_values, pixel_mask, max_image_length=200):         _, _, ph, pw = se...

[View in documentation](modeling_vilt.py_docs.md)

### `pixel_values`

Occurrences: 53

Context: ... self.config = config      def visual_embed(self, pixel_values, pixel_mask, max_image_length=200):         _, _,...

[View in documentation](modeling_vilt.py_docs.md)

### `pooled_output`

Occurrences: 10

Context: ..._output = self.layernorm(sequence_output)         pooled_output = self.pooler(sequence_output) if self.pooler is ...

[View in documentation](modeling_vilt.py_docs.md)

### `pooler_output`

Occurrences: 10

Context: ...   last_hidden_state=sequence_output,             pooler_output=pooled_output,             hidden_states=encoder_...

[View in documentation](modeling_vilt.py_docs.md)

### `pooler_outputs`

Occurrences: 3

Context: ...er of images in the input."             )         pooler_outputs = []         hidden_states = [] if output_hidden_...

[View in documentation](modeling_vilt.py_docs.md)

### `pos_embed`

Occurrences: 8

Context: ...ew(1, num_channels, patch_dim, patch_dim)         pos_embed = torch.cat(             [                 nn.fun...

[View in documentation](modeling_vilt.py_docs.md)

### `position_embeddings`

Occurrences: 7

Context: ... = self.patch_embeddings.num_patches         self.position_embeddings = nn.Parameter(torch.zeros(1, num_patches + 1, co...

[View in documentation](modeling_vilt.py_docs.md)

### `position_ids`

Occurrences: 9

Context: ... nn.Dropout(config.hidden_dropout_prob)         # position_ids (1, len position emb) is contiguous in memory and...

[View in documentation](modeling_vilt.py_docs.md)

### `post_init`

Occurrences: 6

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_vilt.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...pytorch_utils import meshgrid from ...utils import auto_docstri...

[View in documentation](modeling_vilt.py_docs.md)

### `qkv_bias`

Occurrences: 3

Context: ...nfig.hidden_size, self.all_head_size, bias=config.qkv_bias)         self.key = nn.Linear(config.hidden_size,...

[View in documentation](modeling_vilt.py_docs.md)

### `query_layer`

Occurrences: 2

Context: ...size, seq_length, _ = hidden_states.shape         query_layer = (             self.query(hidden_states)        ...

[View in documentation](modeling_vilt.py_docs.md)

### `rank_output`

Occurrences: 2

Context: ...l(config)          # Classifier head         self.rank_output = nn.Linear(config.hidden_size, 1)          # Ini...

[View in documentation](modeling_vilt.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ... memory and exported when serialized         self.register_buffer(             "position_ids", torch.arange(config....

[View in documentation](modeling_vilt.py_docs.md)

### `requests`

Occurrences: 11

Context: ...     >>> from PIL import Image         >>> import requests          >>> # prepare image and text         >>>...

[View in documentation](modeling_vilt.py_docs.md)

### `return_dict`

Occurrences: 47

Context: ...alse,         output_hidden_states=False,         return_dict=True,     ):         all_hidden_states = () if ou...

[View in documentation](modeling_vilt.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...lm")          >>> inputs = processor(image, text, return_tensors="pt")         >>> outputs = model(**inputs)      ...

[View in documentation](modeling_vilt.py_docs.md)

### `selected_token`

Occurrences: 1

Context: ..._token = [processor.decode(encoded)]          >>> selected_token = ""         >>> encoded = processor.tokenizer(in...

[View in documentation](modeling_vilt.py_docs.md)

### `self_attention_outputs`

Occurrences: 3

Context: ...tion_mask=None, output_attentions=False):         self_attention_outputs = self.attention(             self.layernorm_befo...

[View in documentation](modeling_vilt.py_docs.md)

### `self_outputs`

Occurrences: 3

Context: ...tion_mask=None, output_attentions=False):         self_outputs = self.attention(hidden_states, attention_mask, o...

[View in documentation](modeling_vilt.py_docs.md)

### `seq_len`

Occurrences: 1

Context: ...         mlm_logits = outputs.logits[0]  # shape (seq_len, vocab_size)         ...         # only take into...

[View in documentation](modeling_vilt.py_docs.md)

### `seq_len_dim`

Occurrences: 1

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = ViltAttention(config...

[View in documentation](modeling_vilt.py_docs.md)

### `seq_length`

Occurrences: 7

Context: ... input_shape = inputs_embeds.size()[:-1]          seq_length = input_shape[1]          if position_ids is None...

[View in documentation](modeling_vilt.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ... the output of each layer) of shape `(batch_size, sequence_length, hidden_size)`.         Hidden-states of the mode...

[View in documentation](modeling_vilt.py_docs.md)

### `sequence_output`

Occurrences: 13

Context: ...       return_dict=return_dict,         )         sequence_output = encoder_outputs[0]         sequence_output = se...

[View in documentation](modeling_vilt.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...beddings.text_embeddings.word_embeddings      def set_input_embeddings(self, value):         self.embeddings.text_embedd...

[View in documentation](modeling_vilt.py_docs.md)

### `set_output_embeddings`

Occurrences: 1

Context: ...):         return self.mlm_score.decoder      def set_output_embeddings(self, new_embeddings):         self.mlm_score.dec...

[View in documentation](modeling_vilt.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...> output = processor.decode(encoded.input_ids[0], skip_special_tokens=True)         >>> print(output)         a bunch o...

[View in documentation](modeling_vilt.py_docs.md)

### `spatial_pos`

Occurrences: 2

Context: ...nfig.image_size // self.config.patch_size         spatial_pos = self.position_embeddings[:, 1:, :].transpose(1,...

[View in documentation](modeling_vilt.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...ilt"     input_modalities = ["image", "text"]     supports_gradient_checkpointing = True     _no_split_modules = ["ViltEmbeddings",...

[View in documentation](modeling_vilt.py_docs.md)

### `target_dtype`

Occurrences: 2

Context: ... set in the configuration."             )         target_dtype = self.projection.weight.dtype         x = self.p...

[View in documentation](modeling_vilt.py_docs.md)

### `text_batch_size`

Occurrences: 3

Context: ...cify either input_ids or inputs_embeds")          text_batch_size, seq_length = input_shape         device = input_...

[View in documentation](modeling_vilt.py_docs.md)

### `text_embeddings`

Occurrences: 5

Context: ..._init__()          # text embeddings         self.text_embeddings = TextEmbeddings(config)         # patch embeddin...

[View in documentation](modeling_vilt.py_docs.md)

### `text_embeds`

Occurrences: 6

Context: ...     ):         # PART 1: text embeddings         text_embeds = self.text_embeddings(             input_ids=inp...

[View in documentation](modeling_vilt.py_docs.md)

### `text_features`

Occurrences: 2

Context: ...s is not None else inputs_embeds.shape[1]         text_features, _ = (sequence_output[:, :text_seq_len], sequence...

[View in documentation](modeling_vilt.py_docs.md)

### `text_input_size`

Occurrences: 2

Context: ... )          sequence_output = outputs[0]          text_input_size = input_ids.shape[1] if input_ids is not None els...

[View in documentation](modeling_vilt.py_docs.md)

### `text_seq_len`

Occurrences: 3

Context: ...idden states into text and image features         text_seq_len = input_ids.shape[1] if input_ids is not None els...

[View in documentation](modeling_vilt.py_docs.md)

### `text_sequence_length`

Occurrences: 1

Context: ...labels (`torch.LongTensor` of shape `(batch_size, text_sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modeling_vilt.py_docs.md)

### `to_seq_length`

Occurrences: 1

Context: ... mask of dimensions [batch_size, from_seq_length, to_seq_length]         # ourselves in which case we just need t...

[View in documentation](modeling_vilt.py_docs.md)

### `token_type`

Occurrences: 1

Context: ..."Construct the embeddings from word, position and token_type embeddings."""      def __init__(self, config):  ...

[View in documentation](modeling_vilt.py_docs.md)

### `token_type_embeddings`

Occurrences: 7

Context: ...odality type (text/patch) embeddings         self.token_type_embeddings = nn.Embedding(config.modality_type_vocab_size, c...

[View in documentation](modeling_vilt.py_docs.md)

### `token_type_ids`

Occurrences: 30

Context: ...       input_ids,         attention_mask,         token_type_ids,         pixel_values,         pixel_mask,       ...

[View in documentation](modeling_vilt.py_docs.md)

### `torch`

Occurrences: 121

Context: ...aclass from typing import Optional, Union  import torch from torch import nn from torch.nn import CrossEn...

[View in documentation](modeling_vilt.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torch.nn import CrossEntropyLoss  from ...activations impo...

[View in documentation](modeling_vilt.py_docs.md)

### `transform_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.transform_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_vilt.py_docs.md)

### `transformers`

Occurrences: 8

Context: ...t_layer,)          return outputs   # Copied from transformers.models.vit.modeling_vit.ViTSelfOutput with ViT->V...

[View in documentation](modeling_vilt.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTIntermediate`

Occurrences: 1

Context: ...utput them         return outputs   # Copied from transformers.models.vit.modeling_vit.ViTIntermediate with ViT->Vilt class ViltIntermediate(nn.Module):...

[View in documentation](modeling_vilt.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTOutput`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.vit.modeling_vit.ViTOutput with ViT->Vilt class ViltOutput(nn.Module):     d...

[View in documentation](modeling_vilt.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTSelfOutput`

Occurrences: 1

Context: ...t_layer,)          return outputs   # Copied from transformers.models.vit.modeling_vit.ViTSelfOutput with ViT->Vilt class ViltSelfOutput(nn.Module):  ...

[View in documentation](modeling_vilt.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ... self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hidden_size)          self.LayerNorm = nn...

[View in documentation](modeling_vilt.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport math from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_vilt.py_docs.md)

### `unique_rows`

Occurrences: 3

Context: ...dx = (1 - x_mask).nonzero(as_tuple=False)         unique_rows = valid_idx[:, 0].unique()         valid_row_idx ...

[View in documentation](modeling_vilt.py_docs.md)

### `use_return_dict`

Occurrences: 6

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if input_ids is not None and inputs_embe...

[View in documentation](modeling_vilt.py_docs.md)

### `valid_choice`

Occurrences: 2

Context: ...ad_nums)):             if p <= 0:                 valid_choice = torch.multinomial(torch.ones(v).float(), max_im...

[View in documentation](modeling_vilt.py_docs.md)

### `valid_idx`

Occurrences: 4

Context: ...tive_resolution.max(), max_image_length)          valid_idx = x_mask.nonzero(as_tuple=False)         non_vali...

[View in documentation](modeling_vilt.py_docs.md)

### `valid_nums`

Occurrences: 3

Context: ...id_idx[:, 0] == u] for u in unique_rows]          valid_nums = [v.size(0) for v in valid_row_idx]         non_...

[View in documentation](modeling_vilt.py_docs.md)

### `valid_row_idx`

Occurrences: 4

Context: ...   unique_rows = valid_idx[:, 0].unique()         valid_row_idx = [valid_idx[valid_idx[:, 0] == u] for u in uniqu...

[View in documentation](modeling_vilt.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ...e)             .transpose(1, 2)         )         value_layer = (             self.value(hidden_states)        ...

[View in documentation](modeling_vilt.py_docs.md)

### `visual_embed`

Occurrences: 2

Context: ...opout_prob)         self.config = config      def visual_embed(self, pixel_values, pixel_mask, max_image_length=...

[View in documentation](modeling_vilt.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token...

[View in documentation](modeling_vilt.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...     elif input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             input_shap...

[View in documentation](modeling_vilt.py_docs.md)

### `word`

Occurrences: 1

Context: ...(nn.Module):     """Construct the embeddings from word, position and token_type embeddings."""      def ...

[View in documentation](modeling_vilt.py_docs.md)

### `word_embeddings`

Occurrences: 5

Context: ... config):         super().__init__()         self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_vilt.py_docs.md)

### `x_mask`

Occurrences: 21

Context: ...  x = self.patch_embeddings(pixel_values)         x_mask = pixel_mask[:, None, :, :].float()         x_mas...

[View in documentation](modeling_vilt.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...s + self.token_type_embeddings(             torch.zeros_like(attention_mask, dtype=torch.long, device=text_emb...

[View in documentation](modeling_vilt.py_docs.md)

