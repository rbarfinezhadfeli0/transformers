# Keywords: modeling_tvlt.py

**File**: `src/transformers/models/deprecated/tvlt/modeling_tvlt.py`
**Keywords extracted**: 275

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...EntropyLoss, MSELoss  from ....activations import ACT2FN from ....modeling_layers import GradientCheckpoin...

[View in documentation](modeling_tvlt.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ....activations ...

[View in documentation](modeling_tvlt.py_docs.md)

### `BaseModelOutput`

Occurrences: 2

Context: ...eckpointingLayer from ....modeling_outputs import BaseModelOutput, SequenceClassifierOutput from ....modeling_utils...

[View in documentation](modeling_tvlt.py_docs.md)

### `BertModel`

Occurrences: 1

Context: ... attention mask is (precomputed for all layers in BertModel forward() function)             attention_scores ...

[View in documentation](modeling_tvlt.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 2

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ....activations import ACT2FN from...

[View in documentation](modeling_tvlt.py_docs.md)

### `FloatTensor`

Occurrences: 61

Context: ...ons.      Args:         last_hidden_state (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_s...

[View in documentation](modeling_tvlt.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ons import ACT2FN from ....modeling_layers import GradientCheckpointingLayer from ....modeling_outputs import BaseModelOutput,...

[View in documentation](modeling_tvlt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 MURGe-Lab and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_tvlt.py_docs.md)

### `LayerNorm`

Occurrences: 5

Context: ...Output(config)         self.layernorm_before = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)   ...

[View in documentation](modeling_tvlt.py_docs.md)

### `LongTensor`

Occurrences: 10

Context: ...ch are not (0).         pixel_ids_restore (`torch.LongTensor` of shape `(batch_size, pixel_patch_length)`):   ...

[View in documentation](modeling_tvlt.py_docs.md)

### `ModelOutput`

Occurrences: 5

Context: ...mport PreTrainedModel from ....utils import (     ModelOutput,     add_start_docstrings,     add_start_docstrin...

[View in documentation](modeling_tvlt.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...     self.config = config         self.layer = nn.ModuleList([TvltLayer(config) for _ in range(config.num_hidd...

[View in documentation](modeling_tvlt.py_docs.md)

### `Optional`

Occurrences: 38

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_tvlt.py_docs.md)

### `PreTrainedModel`

Occurrences: 4

Context: ...ceClassifierOutput from ....modeling_utils import PreTrainedModel from ....utils import (     ModelOutput,     add_...

[View in documentation](modeling_tvlt.py_docs.md)

### `PyTorch`

Occurrences: 4

Context: ...rmissions and # limitations under the License. """PyTorch TVLT model."""  import collections.abc import mat...

[View in documentation](modeling_tvlt.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 4

Context: ...from ....modeling_outputs import BaseModelOutput, SequenceClassifierOutput from ....modeling_utils import PreTrainedModel fr...

[View in documentation](modeling_tvlt.py_docs.md)

### `TvltAttention`

Occurrences: 2

Context: ...den_states)          return hidden_states   class TvltAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_tvlt.py_docs.md)

### `TvltAudioEmbeddings`

Occurrences: 2

Context: ...       return embeddings, attention_masks   class TvltAudioEmbeddings(nn.Module):     """Construct the patch and positi...

[View in documentation](modeling_tvlt.py_docs.md)

### `TvltAudioPatchEmbeddings`

Occurrences: 2

Context: ...per().__init__()          self.patch_embeddings = TvltAudioPatchEmbeddings(config)         self.num_patches = self.patch_emb...

[View in documentation](modeling_tvlt.py_docs.md)

### `TvltConfig`

Occurrences: 7

Context: ...urn_docstrings, ) from .configuration_tvlt import TvltConfig   logger = logging.get_logger(__name__)  _CONFIG_...

[View in documentation](modeling_tvlt.py_docs.md)

### `TvltDecoder`

Occurrences: 3

Context: ...DecoderOutput(ModelOutput):     """     Class for TvltDecoder's outputs, with potential hidden states and atten...

[View in documentation](modeling_tvlt.py_docs.md)

### `TvltDecoderOutput`

Occurrences: 2

Context: ...orch.FloatTensor, ...]] = None   @dataclass class TvltDecoderOutput(ModelOutput):     """     Class for TvltDecoder's...

[View in documentation](modeling_tvlt.py_docs.md)

### `TvltEncoder`

Occurrences: 2

Context: ...utput,) + outputs          return outputs   class TvltEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_tvlt.py_docs.md)

### `TvltForAudioVisualClassification`

Occurrences: 4

Context: ...ieval.     """,     TVLT_START_DOCSTRING, ) class TvltForAudioVisualClassification(TvltPreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_tvlt.py_docs.md)

### `TvltForPreTraining`

Occurrences: 7

Context: ...rainingOutput(ModelOutput):     """     Class for TvltForPreTraining's outputs, with potential hidden states and atten...

[View in documentation](modeling_tvlt.py_docs.md)

### `TvltForPreTrainingOutput`

Occurrences: 4

Context: ...orch.FloatTensor, ...]] = None   @dataclass class TvltForPreTrainingOutput(ModelOutput):     """     Class for TvltForPreTra...

[View in documentation](modeling_tvlt.py_docs.md)

### `TvltIntermediate`

Occurrences: 2

Context: ... if we output them         return outputs   class TvltIntermediate(nn.Module):     def __init__(self, config: TvltCo...

[View in documentation](modeling_tvlt.py_docs.md)

### `TvltLayer`

Occurrences: 4

Context: ...    """     The residual connection is defined in TvltLayer instead of here (as is the case with other models...

[View in documentation](modeling_tvlt.py_docs.md)

### `TvltMAEHead`

Occurrences: 3

Context: ..._image_channels             self.pixel_mae_head = TvltMAEHead(config, pixel_mae_output_dim)             audio_m...

[View in documentation](modeling_tvlt.py_docs.md)

### `TvltMatchingHead`

Occurrences: 2

Context: ...f.task_matching:             self.matching_head = TvltMatchingHead(config)          if self.task_mae:             se...

[View in documentation](modeling_tvlt.py_docs.md)

### `TvltModel`

Occurrences: 7

Context: ...ltModelOutput(ModelOutput):     """     Class for TvltModel's outputs, with potential hidden states and atten...

[View in documentation](modeling_tvlt.py_docs.md)

### `TvltModelOutput`

Occurrences: 4

Context: ...R_DOC = "ZinengTang/tvlt-base"   @dataclass class TvltModelOutput(ModelOutput):     """     Class for TvltModel's o...

[View in documentation](modeling_tvlt.py_docs.md)

### `TvltOutput`

Occurrences: 2

Context: ...den_states)          return hidden_states   class TvltOutput(nn.Module):     def __init__(self, config: TvltCo...

[View in documentation](modeling_tvlt.py_docs.md)

### `TvltPixelEmbeddings`

Occurrences: 2

Context: ...attention_masks, label_masks, ids_restore   class TvltPixelEmbeddings(nn.Module):     """Construct the patch and positi...

[View in documentation](modeling_tvlt.py_docs.md)

### `TvltPixelPatchEmbeddings`

Occurrences: 2

Context: ...per().__init__()          self.patch_embeddings = TvltPixelPatchEmbeddings(config)         self.num_patches_per_image = self...

[View in documentation](modeling_tvlt.py_docs.md)

### `TvltPooler`

Occurrences: 2

Context: ... attentions=outputs.attentions,         )   class TvltPooler(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_tvlt.py_docs.md)

### `TvltPreTrainedModel`

Occurrences: 5

Context: ...attentions=all_self_attentions,         )   class TvltPreTrainedModel(PreTrainedModel):     """     An abstract class t...

[View in documentation](modeling_tvlt.py_docs.md)

### `TvltProcessor`

Occurrences: 22

Context: ...ixel values. Pixel values can be obtained using [`TvltProcessor`]. See [`TvltProcessor.__call__`] for            ...

[View in documentation](modeling_tvlt.py_docs.md)

### `TvltSelfAttention`

Occurrences: 2

Context: ...ranspose(1, 2)          return embeddings   class TvltSelfAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_tvlt.py_docs.md)

### `TvltSelfOutput`

Occurrences: 2

Context: ... (context_layer,)          return outputs   class TvltSelfOutput(nn.Module):     """     The residual connection i...

[View in documentation](modeling_tvlt.py_docs.md)

### `ValueError`

Occurrences: 8

Context: ..._channels != self.num_channels:             raise ValueError(                 "Make sure that the channel dime...

[View in documentation](modeling_tvlt.py_docs.md)

### `ZinengTang`

Occurrences: 7

Context: ...FIG_FOR_DOC = "TvltConfig" _CHECKPOINT_FOR_DOC = "ZinengTang/tvlt-base"   @dataclass class TvltModelOutput(Mod...

[View in documentation](modeling_tvlt.py_docs.md)

### `__init__`

Occurrences: 36

Context: ...ct the patch and position embeddings."""      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_tvlt.py_docs.md)

### `_prune_heads`

Occurrences: 1

Context: ..., self.audio_embeddings.patch_embeddings      def _prune_heads(self, heads_to_prune):         """         Prunes...

[View in documentation](modeling_tvlt.py_docs.md)

### `add_start_docstrings`

Occurrences: 4

Context: ...odel from ....utils import (     ModelOutput,     add_start_docstrings,     add_start_docstrings_to_model_forward,     l...

[View in documentation](modeling_tvlt.py_docs.md)

### `add_start_docstrings_to_model_forward`

Occurrences: 4

Context: ... (     ModelOutput,     add_start_docstrings,     add_start_docstrings_to_model_forward,     logging,     replace_return_docstrings, ) fr...

[View in documentation](modeling_tvlt.py_docs.md)

### `all_head_size`

Occurrences: 5

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_tvlt.py_docs.md)

### `all_hidden_states`

Occurrences: 14

Context: ...s=False,         return_dict=True,     ):         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_tvlt.py_docs.md)

### `all_self_attentions`

Occurrences: 10

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          for ...

[View in documentation](modeling_tvlt.py_docs.md)

### `attention_head_size`

Occurrences: 4

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_tvlt.py_docs.md)

### `attention_mask`

Occurrences: 14

Context: ...0, 2, 1, 3)      def forward(self, hidden_states, attention_mask=None, output_attentions=False):         mixed_que...

[View in documentation](modeling_tvlt.py_docs.md)

### `attention_masks`

Occurrences: 12

Context: ...p   def random_masking(sequence, noise, len_keep, attention_masks=None):     """     Perform random masking by per-...

[View in documentation](modeling_tvlt.py_docs.md)

### `attention_output`

Occurrences: 5

Context: ...ates, attention_mask, output_attentions)          attention_output = self.output(self_outputs[0], hidden_states)    ...

[View in documentation](modeling_tvlt.py_docs.md)

### `attention_probs`

Occurrences: 5

Context: ...ze the attention scores to probabilities.         attention_probs = nn.Softmax(dim=-1)(attention_scores)          #...

[View in documentation](modeling_tvlt.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...v_bias)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)      def transpose_for_scores(self, x):         ...

[View in documentation](modeling_tvlt.py_docs.md)

### `attention_scores`

Occurrences: 6

Context: ...nd "key" to get the raw attention scores.         attention_scores = torch.matmul(query_layer, key_layer.transpose(-...

[View in documentation](modeling_tvlt.py_docs.md)

### `audio_decoder_input`

Occurrences: 11

Context: ...d_pixel_patches, decoder_hidden_size]             audio_decoder_input = self.encoder_to_decoder(                 audio_...

[View in documentation](modeling_tvlt.py_docs.md)

### `audio_decoder_outputs`

Occurrences: 2

Context: ...input + self.decoder_audio_type_embed             audio_decoder_outputs = self.decoder(audio_decoder_input)             a...

[View in documentation](modeling_tvlt.py_docs.md)

### `audio_embedding_output`

Occurrences: 5

Context: ...xel_embeddings(pixel_values, pixel_mask)          audio_embedding_output, audio_mask = self.audio_embeddings(audio_values,...

[View in documentation](modeling_tvlt.py_docs.md)

### `audio_embeddings`

Occurrences: 4

Context: ...ddings = TvltPixelEmbeddings(config)         self.audio_embeddings = TvltAudioEmbeddings(config)         self.encode...

[View in documentation](modeling_tvlt.py_docs.md)

### `audio_ids_restore`

Occurrences: 10

Context: ...ing the ids permutation of pixel masking.         audio_ids_restore (`torch.LongTensor` of shape `(batch_size, audio_...

[View in documentation](modeling_tvlt.py_docs.md)

### `audio_label_masks`

Occurrences: 10

Context: ...hes are masked (1) and which are not (0).         audio_label_masks (`torch.FloatTensor` of shape `(batch_size, audio...

[View in documentation](modeling_tvlt.py_docs.md)

### `audio_len_keep`

Occurrences: 2

Context: ...audio_patch_size[1]             audio_mask_noise, audio_len_keep = generate_audio_mask_noise(                 audi...

[View in documentation](modeling_tvlt.py_docs.md)

### `audio_logits`

Occurrences: 8

Context: ... Pixel reconstruction             logits.         audio_logits (`torch.FloatTensor` of shape             `(batch...

[View in documentation](modeling_tvlt.py_docs.md)

### `audio_mae_head`

Occurrences: 2

Context: ...num_audio_channels             )             self.audio_mae_head = TvltMAEHead(config, audio_mae_output_dim)      ...

[View in documentation](modeling_tvlt.py_docs.md)

### `audio_mae_loss`

Occurrences: 2

Context: ...s on removed patches         return loss      def audio_mae_loss(self, audio_values, audio_predictions, mask):    ...

[View in documentation](modeling_tvlt.py_docs.md)

### `audio_mae_output_dim`

Occurrences: 2

Context: ...MAEHead(config, pixel_mae_output_dim)             audio_mae_output_dim = (                 self.config.audio_patch_size[...

[View in documentation](modeling_tvlt.py_docs.md)

### `audio_mask`

Occurrences: 19

Context: ...eep   def generate_audio_mask_noise(audio_values, audio_mask=None, mask_ratio=0.75, mask_type="patch-level", f...

[View in documentation](modeling_tvlt.py_docs.md)

### `audio_mask_noise`

Occurrences: 2

Context: ...th // self.config.audio_patch_size[1]             audio_mask_noise, audio_len_keep = generate_audio_mask_noise(     ...

[View in documentation](modeling_tvlt.py_docs.md)

### `audio_mask_ratio`

Occurrences: 1

Context: ...udio_mask,                 mask_ratio=self.config.audio_mask_ratio,                 mask_type=self.config.audio_mask...

[View in documentation](modeling_tvlt.py_docs.md)

### `audio_mask_token`

Occurrences: 2

Context: ... 1, config.decoder_hidden_size))             self.audio_mask_token = nn.Parameter(torch.zeros(1, 1, config.decoder_h...

[View in documentation](modeling_tvlt.py_docs.md)

### `audio_mask_type`

Occurrences: 1

Context: ...mask_ratio,                 mask_type=self.config.audio_mask_type,                 freq_len=num_freq_patches,      ...

[View in documentation](modeling_tvlt.py_docs.md)

### `audio_patch_length`

Occurrences: 3

Context: ...masks (`torch.FloatTensor` of shape `(batch_size, audio_patch_length)`):             Tensor indicating which audio pat...

[View in documentation](modeling_tvlt.py_docs.md)

### `audio_patch_size`

Occurrences: 15

Context: ..._freq_patches = config.frequency_length // config.audio_patch_size[1]         self.pos_embed_a = nn.Parameter(torch....

[View in documentation](modeling_tvlt.py_docs.md)

### `audio_pixel_length`

Occurrences: 1

Context: ...         loss = loss.mean(dim=-1)  # [batch_size, audio_pixel_length], mean loss per patch         loss = (loss * mask...

[View in documentation](modeling_tvlt.py_docs.md)

### `audio_predictions`

Occurrences: 2

Context: ... loss      def audio_mae_loss(self, audio_values, audio_predictions, mask):         patchified_audio_values = self.pa...

[View in documentation](modeling_tvlt.py_docs.md)

### `audio_sequence_length`

Occurrences: 1

Context: ...state (`torch.FloatTensor` of shape `(batch_size, audio_sequence_length, hidden_size)`):             Audio sequence of hi...

[View in documentation](modeling_tvlt.py_docs.md)

### `audio_sequence_output`

Occurrences: 5

Context: ...uence_output[:, 1 : 1 + masked_pixel_len]         audio_sequence_output = sequence_output[:, 1 + masked_pixel_len :]     ...

[View in documentation](modeling_tvlt.py_docs.md)

### `audio_values`

Occurrences: 25

Context: ...n noise, len_keep   def generate_audio_mask_noise(audio_values, audio_mask=None, mask_ratio=0.75, mask_type="pat...

[View in documentation](modeling_tvlt.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...d     models.     """      config: TvltConfig     base_model_prefix = "tvlt"     main_input_name = "pixel_values"    ...

[View in documentation](modeling_tvlt.py_docs.md)

### `batch_size`

Occurrences: 61

Context: ...last_hidden_state (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):             Seq...

[View in documentation](modeling_tvlt.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 2

Context: ... config):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_tvlt.py_docs.md)

### `class`

Occurrences: 28

Context: ...INT_FOR_DOC = "ZinengTang/tvlt-base"   @dataclass class TvltModelOutput(ModelOutput):     """     Class f...

[View in documentation](modeling_tvlt.py_docs.md)

### `cls_embedding`

Occurrences: 2

Context: ... self.encoder = TvltEncoder(config)          self.cls_embedding = nn.Parameter(torch.zeros(1, 1, config.hidden_si...

[View in documentation](modeling_tvlt.py_docs.md)

### `collections.abc`

Occurrences: 4

Context: ...er the License. """PyTorch TVLT model."""  import collections.abc import math from copy import deepcopy from datacl...

[View in documentation](modeling_tvlt.py_docs.md)

### `concatenate_mask`

Occurrences: 3

Context: ...s on removed patches         return loss      def concatenate_mask(self, mask_token, sequence, ids_restore):        ...

[View in documentation](modeling_tvlt.py_docs.md)

### `config_class`

Occurrences: 3

Context: ...ce_return_docstrings(output_type=TvltModelOutput, config_class=_CONFIG_FOR_DOC)     def forward(         self,  ...

[View in documentation](modeling_tvlt.py_docs.md)

### `configuration_tvlt`

Occurrences: 1

Context: ...  logging,     replace_return_docstrings, ) from .configuration_tvlt import TvltConfig   logger = logging.get_logger(_...

[View in documentation](modeling_tvlt.py_docs.md)

### `context_layer`

Occurrences: 8

Context: ...on_probs = self.dropout(attention_probs)          context_layer = torch.matmul(attention_probs, value_layer)     ...

[View in documentation](modeling_tvlt.py_docs.md)

### `copy`

Occurrences: 2

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](modeling_tvlt.py_docs.md)

### `dataclass`

Occurrences: 4

Context: ...from copy import deepcopy from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_tvlt.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...ns.abc import math from copy import deepcopy from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_tvlt.py_docs.md)

### `decoder_audio_pos_embed`

Occurrences: 2

Context: ...th // config.audio_patch_size[1]             self.decoder_audio_pos_embed = nn.Parameter(                 torch.zeros(1, nu...

[View in documentation](modeling_tvlt.py_docs.md)

### `decoder_audio_type_embed`

Occurrences: 2

Context: ...q_patches, decoder_hidden_size))             self.decoder_audio_type_embed = nn.Parameter(torch.zeros(1, 1, decoder_hidden_s...

[View in documentation](modeling_tvlt.py_docs.md)

### `decoder_config`

Occurrences: 6

Context: ...elf, config):         super().__init__()          decoder_config = deepcopy(config)         decoder_config.hidden_...

[View in documentation](modeling_tvlt.py_docs.md)

### `decoder_freq_embed`

Occurrences: 2

Context: ...coder_hidden_size)             )             self.decoder_freq_embed = nn.Parameter(torch.zeros(1, num_freq_patches, d...

[View in documentation](modeling_tvlt.py_docs.md)

### `decoder_hidden_size`

Occurrences: 16

Context: ...nfig)         decoder_config.hidden_size = config.decoder_hidden_size         decoder_config.num_hidden_layers = config...

[View in documentation](modeling_tvlt.py_docs.md)

### `decoder_intermediate_size`

Occurrences: 1

Context: ...        decoder_config.intermediate_size = config.decoder_intermediate_size         self.decoder_layers = nn.ModuleList(     ...

[View in documentation](modeling_tvlt.py_docs.md)

### `decoder_layers`

Occurrences: 2

Context: ...e = config.decoder_intermediate_size         self.decoder_layers = nn.ModuleList(             [TvltLayer(decoder_c...

[View in documentation](modeling_tvlt.py_docs.md)

### `decoder_num_attention_heads`

Occurrences: 1

Context: ...      decoder_config.num_attention_heads = config.decoder_num_attention_heads         decoder_config.intermediate_size = config...

[View in documentation](modeling_tvlt.py_docs.md)

### `decoder_num_hidden_layers`

Occurrences: 2

Context: ...        decoder_config.num_hidden_layers = config.decoder_num_hidden_layers         decoder_config.num_attention_heads = conf...

[View in documentation](modeling_tvlt.py_docs.md)

### `decoder_pixel_pos_embed`

Occurrences: 2

Context: ...embeddings.num_patches_per_image             self.decoder_pixel_pos_embed = nn.Parameter(torch.zeros(1, num_patches_per_ima...

[View in documentation](modeling_tvlt.py_docs.md)

### `decoder_pixel_type_embed`

Occurrences: 2

Context: ...um_frames, decoder_hidden_size))             self.decoder_pixel_type_embed = nn.Parameter(torch.zeros(1, 1, decoder_hidden_s...

[View in documentation](modeling_tvlt.py_docs.md)

### `decoder_temporal_embed`

Occurrences: 2

Context: ...per_image, decoder_hidden_size))             self.decoder_temporal_embed = nn.Parameter(torch.zeros(1, config.num_frames, ...

[View in documentation](modeling_tvlt.py_docs.md)

### `deepcopy`

Occurrences: 2

Context: ...port collections.abc import math from copy import deepcopy from dataclasses import dataclass from typing imp...

[View in documentation](modeling_tvlt.py_docs.md)

### `embedding_output`

Occurrences: 3

Context: ...        batch_size = pixel_values.size(0)         embedding_output = torch.cat(             [self.cls_embedding.repe...

[View in documentation](modeling_tvlt.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_tvlt.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ...ention_mask(attention_mask, input_shape)          encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_tvlt.py_docs.md)

### `encoder_to_decoder`

Occurrences: 3

Context: ...nfig)          if self.task_mae:             self.encoder_to_decoder = nn.Linear(config.hidden_size, config.decoder_hi...

[View in documentation](modeling_tvlt.py_docs.md)

### `extended_attention_mask`

Occurrences: 3

Context: ...    input_shape = embedding_output.size()         extended_attention_mask = None         if attention_mask is not None:    ...

[View in documentation](modeling_tvlt.py_docs.md)

### `first_token_tensor`

Occurrences: 2

Context: ...()      def forward(self, hidden_states):         first_token_tensor = hidden_states[:, 0]         pooled_output = sel...

[View in documentation](modeling_tvlt.py_docs.md)

### `forward`

Occurrences: 19

Context: ...den_size))          self.config = config      def forward(self, pixel_values, attention_masks=None):       ...

[View in documentation](modeling_tvlt.py_docs.md)

### `freq_embed`

Occurrences: 2

Context: ...m_freq_patches, config.hidden_size))         self.freq_embed = nn.Parameter(torch.zeros(1, self.num_freq_patch...

[View in documentation](modeling_tvlt.py_docs.md)

### `freq_len`

Occurrences: 4

Context: ...k=None, mask_ratio=0.75, mask_type="patch-level", freq_len=8):     """Generate noise for audio masking."""  ...

[View in documentation](modeling_tvlt.py_docs.md)

### `frequency_length`

Occurrences: 7

Context: ...den_size))         self.num_freq_patches = config.frequency_length // config.audio_patch_size[1]         self.pos_em...

[View in documentation](modeling_tvlt.py_docs.md)

### `from`

Occurrences: 15

Context: ...VLT model."""  import collections.abc import math from copy import deepcopy from dataclasses import data...

[View in documentation](modeling_tvlt.py_docs.md)

### `from_pretrained`

Occurrences: 7

Context: ...  configuration. Check out the [`~PreTrainedModel.from_pretrained`] method to load the model weights. """  TVLT_INP...

[View in documentation](modeling_tvlt.py_docs.md)

### `generate_audio_mask_noise`

Occurrences: 2

Context: ...1 - mask_ratio))     return noise, len_keep   def generate_audio_mask_noise(audio_values, audio_mask=None, mask_ratio=0.75, m...

[View in documentation](modeling_tvlt.py_docs.md)

### `generate_pixel_mask_noise`

Occurrences: 2

Context: ...ional[tuple[torch.FloatTensor, ...]] = None   def generate_pixel_mask_noise(pixel_values, pixel_mask=None, mask_ratio=0.75): ...

[View in documentation](modeling_tvlt.py_docs.md)

### `get_extended_attention_mask`

Occurrences: 1

Context: ... None:             extended_attention_mask = self.get_extended_attention_mask(attention_mask, input_shape)          encoder_out...

[View in documentation](modeling_tvlt.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.pixel_embeddings.patch...

[View in documentation](modeling_tvlt.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...uration_tvlt import TvltConfig   logger = logging.get_logger(__name__)  _CONFIG_FOR_DOC = "TvltConfig" _CHECKP...

[View in documentation](modeling_tvlt.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      def forward(         self,         h...

[View in documentation](modeling_tvlt.py_docs.md)

### `heads_to_prune`

Occurrences: 3

Context: ...ings.patch_embeddings      def _prune_heads(self, heads_to_prune):         """         Prunes heads of the model. ...

[View in documentation](modeling_tvlt.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_tvlt.py_docs.md)

### `hidden_dim`

Occurrences: 3

Context: ...random     noise. sequence: [batch_size, seq_len, hidden_dim], sequence     """      batch_size, seq_len, hidd...

[View in documentation](modeling_tvlt.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 2

Context: ...en_size)         self.dropout = nn.Dropout(config.hidden_dropout_prob)      def forward(self, hidden_states: torch.Tens...

[View in documentation](modeling_tvlt.py_docs.md)

### `hidden_size`

Occurrences: 46

Context: ...atTensor` of shape `(batch_size, sequence_length, hidden_size)`):             Sequence of hidden-states at the ...

[View in documentation](modeling_tvlt.py_docs.md)

### `hidden_states`

Occurrences: 73

Context: ...ing the ids permutation of audio masking.         hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_tvlt.py_docs.md)

### `ids_keep`

Occurrences: 3

Context: ..._shuffle, dim=1)      # keep the first subset     ids_keep = ids_shuffle[:, :len_keep]     sequence_masked =...

[View in documentation](modeling_tvlt.py_docs.md)

### `ids_restore`

Occurrences: 6

Context: ...=1)  # ascend: small is keep, large is remove     ids_restore = torch.argsort(ids_shuffle, dim=1)      # keep t...

[View in documentation](modeling_tvlt.py_docs.md)

### `ids_shuffle`

Occurrences: 3

Context: ...uence.shape      # sort noise for each sample     ids_shuffle = torch.argsort(noise, dim=1)  # ascend: small is...

[View in documentation](modeling_tvlt.py_docs.md)

### `image_patch_size`

Occurrences: 13

Context: ...ape             `(batch_size, pixel_patch_length, image_patch_size ** 3 * pixel_num_channels)`): Pixel reconstructio...

[View in documentation](modeling_tvlt.py_docs.md)

### `image_size`

Occurrences: 15

Context: ...self, config):         super().__init__()         image_size, patch_size = config.image_size, config.image_pat...

[View in documentation](modeling_tvlt.py_docs.md)

### `images_mixed`

Occurrences: 2

Context: ...andom.randn(num_frames, 3, 224, 224))         >>> images_mixed = list(np.random.randn(num_frames, 3, 224, 224)) ...

[View in documentation](modeling_tvlt.py_docs.md)

### `input_dict`

Occurrences: 6

Context: ...m_pretrained("ZinengTang/tvlt-base")          >>> input_dict = processor(images, audio, sampling_rate=44100, r...

[View in documentation](modeling_tvlt.py_docs.md)

### `input_shape`

Occurrences: 2

Context: ...mask[:, :1], pixel_mask, audio_mask], 1)          input_shape = embedding_output.size()         extended_attent...

[View in documentation](modeling_tvlt.py_docs.md)

### `input_tensor`

Occurrences: 3

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_tvlt.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_tvlt.py_docs.md)

### `intermediate_size`

Occurrences: 3

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_tvlt.py_docs.md)

### `kernel_size`

Occurrences: 2

Context: ...projection = nn.Conv2d(num_channels, hidden_size, kernel_size=patch_size, stride=patch_size)      def forward(s...

[View in documentation](modeling_tvlt.py_docs.md)

### `key_layer`

Occurrences: 2

Context: ..._query_layer = self.query(hidden_states)          key_layer = self.transpose_for_scores(self.key(hidden_state...

[View in documentation](modeling_tvlt.py_docs.md)

### `label_masks`

Occurrences: 6

Context: ...erate the binary mask: 0 is keep, 1 is remove     label_masks = torch.ones([batch_size, seq_len], device=sequen...

[View in documentation](modeling_tvlt.py_docs.md)

### `last_audio_hidden_state`

Occurrences: 4

Context: ...he output of the last layer of the model.         last_audio_hidden_state (`torch.FloatTensor` of shape `(batch_size, audio...

[View in documentation](modeling_tvlt.py_docs.md)

### `last_hidden_state`

Occurrences: 4

Context: ... hidden states and attentions.      Args:         last_hidden_state (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_tvlt.py_docs.md)

### `last_pixel_hidden_state`

Occurrences: 4

Context: ...he output of the last layer of the model.         last_pixel_hidden_state (`torch.FloatTensor` of shape `(batch_size, pixel...

[View in documentation](modeling_tvlt.py_docs.md)

### `layer_module`

Occurrences: 4

Context: ...() if output_attentions else None          for i, layer_module in enumerate(self.layer):             if output_h...

[View in documentation](modeling_tvlt.py_docs.md)

### `layer_norm_eps`

Occurrences: 5

Context: ...ore = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.layernorm_after = nn.LayerNorm(conf...

[View in documentation](modeling_tvlt.py_docs.md)

### `layer_num`

Occurrences: 1

Context: ...unes heads of the model. heads_to_prune: dict of {layer_num: list of heads to prune in this layer} See base  ...

[View in documentation](modeling_tvlt.py_docs.md)

### `layer_output`

Occurrences: 6

Context: ...norm is also applied after self-attention         layer_output = self.layernorm_after(hidden_states)         lay...

[View in documentation](modeling_tvlt.py_docs.md)

### `layer_outputs`

Occurrences: 6

Context: ...all_hidden_states + (hidden_states,)              layer_outputs = layer_module(hidden_states, attention_mask, out...

[View in documentation](modeling_tvlt.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ...den_size, eps=config.layer_norm_eps)         self.layernorm_after = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_tvlt.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ...    self.output = TvltOutput(config)         self.layernorm_before = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_tvlt.py_docs.md)

### `len_keep`

Occurrences: 7

Context: ...evice=pixel_values.device)  # noise in [0, 1]     len_keep = int(seq_len * (1 - mask_ratio))     return nois...

[View in documentation](modeling_tvlt.py_docs.md)

### `loss_fct`

Occurrences: 6

Context: ... self.matching_head(sequence_output)              loss_fct = BCEWithLogitsLoss()             loss = loss_fct...

[View in documentation](modeling_tvlt.py_docs.md)

### `loss_type`

Occurrences: 2

Context: ...if labels is not None:             if self.config.loss_type == "regression":                 loss_fct = MSELo...

[View in documentation](modeling_tvlt.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...ig: TvltConfig     base_model_prefix = "tvlt"     main_input_name = "pixel_values"     supports_gradient_checkpoint...

[View in documentation](modeling_tvlt.py_docs.md)

### `mask_audio`

Occurrences: 6

Context: ... Only set to True in TvltForPreTraining.          mask_audio (`bool`, *optional*):             Whether to mask...

[View in documentation](modeling_tvlt.py_docs.md)

### `mask_pixel`

Occurrences: 6

Context: ... [`TvltProcessor.__call__`] for details.          mask_pixel (`bool`, *optional*):             Whether to mask...

[View in documentation](modeling_tvlt.py_docs.md)

### `mask_ratio`

Occurrences: 6

Context: ...e_pixel_mask_noise(pixel_values, pixel_mask=None, mask_ratio=0.75):     """Generate noise for audio masking.""...

[View in documentation](modeling_tvlt.py_docs.md)

### `mask_token`

Occurrences: 2

Context: ...      return loss      def concatenate_mask(self, mask_token, sequence, ids_restore):         batch_size, seq_...

[View in documentation](modeling_tvlt.py_docs.md)

### `mask_tokens`

Occurrences: 2

Context: ...ch_size, seq_length, dim = sequence.shape         mask_tokens = mask_token.repeat(batch_size, ids_restore.shape...

[View in documentation](modeling_tvlt.py_docs.md)

### `mask_type`

Occurrences: 4

Context: ...e(audio_values, audio_mask=None, mask_ratio=0.75, mask_type="patch-level", freq_len=8):     """Generate noise...

[View in documentation](modeling_tvlt.py_docs.md)

### `masked_pixel_len`

Occurrences: 3

Context: ...put, audio_embedding_output], 1         )         masked_pixel_len = pixel_embedding_output.size(1)          attenti...

[View in documentation](modeling_tvlt.py_docs.md)

### `matching_head`

Occurrences: 2

Context: ...          if self.task_matching:             self.matching_head = TvltMatchingHead(config)          if self.task_...

[View in documentation](modeling_tvlt.py_docs.md)

### `matching_logits`

Occurrences: 7

Context: ...):             Pixel reconstruction loss.         matching_logits (`torch.FloatTensor` of shape `(batch_size, 1)`):...

[View in documentation](modeling_tvlt.py_docs.md)

### `math`

Occurrences: 2

Context: ...rch TVLT model."""  import collections.abc import math from copy import deepcopy from dataclasses import...

[View in documentation](modeling_tvlt.py_docs.md)

### `mixed_query_layer`

Occurrences: 2

Context: ...tion_mask=None, output_attentions=False):         mixed_query_layer = self.query(hidden_states)          key_layer = ...

[View in documentation](modeling_tvlt.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...Loss  from ....activations import ACT2FN from ....modeling_layers import GradientCheckpointingLayer from ....modeli...

[View in documentation](modeling_tvlt.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...layers import GradientCheckpointingLayer from ....modeling_outputs import BaseModelOutput, SequenceClassifierOutput ...

[View in documentation](modeling_tvlt.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...aseModelOutput, SequenceClassifierOutput from ....modeling_utils import PreTrainedModel from ....utils import (   ...

[View in documentation](modeling_tvlt.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...xt_layer.permute(0, 2, 1, 3).contiguous()         new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_tvlt.py_docs.md)

### `new_x_shape`

Occurrences: 2

Context: ...)      def transpose_for_scores(self, x):         new_x_shape = x.size()[:-1] + (self.num_attention_heads, self...

[View in documentation](modeling_tvlt.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_tvlt.py_docs.md)

### `num_audio_channels`

Occurrences: 2

Context: ...     )         num_channels, hidden_size = config.num_audio_channels, config.hidden_size          spectrogram_size = (...

[View in documentation](modeling_tvlt.py_docs.md)

### `num_audio_patches`

Occurrences: 3

Context: ..._mask (`torch.FloatTensor` of shape `(batch_size, num_audio_patches)`):             Audio masks. Audio masks can be o...

[View in documentation](modeling_tvlt.py_docs.md)

### `num_channels`

Occurrences: 31

Context: ...tTensor` of shape `(batch_size, patch_size ** 2 * num_channels)`):             Pixel reconstruction logits.     ...

[View in documentation](modeling_tvlt.py_docs.md)

### `num_classes`

Occurrences: 2

Context: ... audiovisual loss. Indices should be in `[0, ..., num_classes-1]` where num_classes             refers to the n...

[View in documentation](modeling_tvlt.py_docs.md)

### `num_frames`

Occurrences: 29

Context: ...mporal_embed = nn.Parameter(torch.zeros(1, config.num_frames, config.hidden_size))         self.pos_embed_v = ...

[View in documentation](modeling_tvlt.py_docs.md)

### `num_freq_patches`

Occurrences: 15

Context: ...rch.zeros(1, 1, config.hidden_size))         self.num_freq_patches = config.frequency_length // config.audio_patch_s...

[View in documentation](modeling_tvlt.py_docs.md)

### `num_heads`

Occurrences: 3

Context: ...nsor` (one for each layer) of shape `(batch_size, num_heads, sequence_length,             sequence_length)`. ...

[View in documentation](modeling_tvlt.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...duleList([TvltLayer(config) for _ in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modeling_tvlt.py_docs.md)

### `num_image_channels`

Occurrences: 2

Context: ...h_size         num_channels, hidden_size = config.num_image_channels, config.hidden_size          image_size = image_s...

[View in documentation](modeling_tvlt.py_docs.md)

### `num_labels`

Occurrences: 4

Context: ...labels (`torch.LongTensor` of shape `(batch_size, num_labels)`, *optional*):             Labels for computing ...

[View in documentation](modeling_tvlt.py_docs.md)

### `num_masked_audio_patches`

Occurrences: 1

Context: ...dio_sequence_output             )  # [batch_size, num_masked_audio_patches, decoder_hidden_size]             num_frames = pi...

[View in documentation](modeling_tvlt.py_docs.md)

### `num_masked_pixel_patches`

Occurrences: 1

Context: ...xel_sequence_output             )  # [batch_size, num_masked_pixel_patches, decoder_hidden_size]             audio_decoder_i...

[View in documentation](modeling_tvlt.py_docs.md)

### `num_patches`

Occurrences: 7

Context: ...s = TvltAudioPatchEmbeddings(config)         self.num_patches = self.patch_embeddings.num_patches          self...

[View in documentation](modeling_tvlt.py_docs.md)

### `num_patches_height`

Occurrences: 6

Context: ...nnels, height, width = pixel_values.shape         num_patches_height = pixel_values.shape[3] // self.image_patch_size[...

[View in documentation](modeling_tvlt.py_docs.md)

### `num_patches_per_image`

Occurrences: 14

Context: ...s = TvltPixelPatchEmbeddings(config)         self.num_patches_per_image = self.patch_embeddings.num_patches_per_image    ...

[View in documentation](modeling_tvlt.py_docs.md)

### `num_patches_width`

Occurrences: 6

Context: ...lues.shape[3] // self.image_patch_size[0]         num_patches_width = pixel_values.shape[4] // self.image_patch_size[...

[View in documentation](modeling_tvlt.py_docs.md)

### `num_pixel_patches`

Occurrences: 1

Context: ..._mask (`torch.FloatTensor` of shape `(batch_size, num_pixel_patches)`):             Pixel masks. Pixel masks can be o...

[View in documentation](modeling_tvlt.py_docs.md)

### `num_time_patches`

Occurrences: 8

Context: ...pe[:2]     if mask_type == "frame-level":         num_time_patches = seq_len // freq_len         noise = (          ...

[View in documentation](modeling_tvlt.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...mport TvltProcessor, TvltModel         >>> import numpy as np         >>> import torch          >>> num_f...

[View in documentation](modeling_tvlt.py_docs.md)

### `output_attentions`

Occurrences: 38

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_attentions=True` is passed or when `config.output_attentions...

[View in documentation](modeling_tvlt.py_docs.md)

### `output_dim`

Occurrences: 2

Context: ...AEHead(nn.Module):     def __init__(self, config, output_dim=None):         super().__init__()         self.co...

[View in documentation](modeling_tvlt.py_docs.md)

### `output_hidden_states`

Occurrences: 30

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_hidden_states=True` is passed or when `config.output_hidden_sta...

[View in documentation](modeling_tvlt.py_docs.md)

### `output_type`

Occurrences: 3

Context: ..._INPUTS_DOCSTRING)     @replace_return_docstrings(output_type=TvltModelOutput, config_class=_CONFIG_FOR_DOC)   ...

[View in documentation](modeling_tvlt.py_docs.md)

### `padded_sequence`

Occurrences: 4

Context: ...ze, ids_restore.shape[1] - seq_length, 1)         padded_sequence = torch.cat([sequence, mask_tokens], dim=1)      ...

[View in documentation](modeling_tvlt.py_docs.md)

### `patch_embeddings`

Occurrences: 8

Context: ...config):         super().__init__()          self.patch_embeddings = TvltPixelPatchEmbeddings(config)         self.n...

[View in documentation](modeling_tvlt.py_docs.md)

### `patch_shape`

Occurrences: 3

Context: ... * (spectrogram_size[0] // patch_size[0])         patch_shape = (spectrogram_size[0] // patch_size[0], spectrog...

[View in documentation](modeling_tvlt.py_docs.md)

### `patch_size`

Occurrences: 27

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, patch_size ** 2 * num_channels)`):             Pixel reconst...

[View in documentation](modeling_tvlt.py_docs.md)

### `patchified_audio_values`

Occurrences: 8

Context: ...width = width // self.audio_patch_size[1]         patchified_audio_values = audio_values.reshape(             shape=(      ...

[View in documentation](modeling_tvlt.py_docs.md)

### `patchified_pixel_values`

Occurrences: 8

Context: ...lues.shape[4] // self.image_patch_size[1]         patchified_pixel_values = pixel_values.reshape(             shape=(      ...

[View in documentation](modeling_tvlt.py_docs.md)

### `patchify_audio`

Occurrences: 2

Context: ...)         return patchified_pixel_values      def patchify_audio(self, audio_values):         """         audio_va...

[View in documentation](modeling_tvlt.py_docs.md)

### `patchify_pixel`

Occurrences: 2

Context: ...inal processing         self.post_init()      def patchify_pixel(self, pixel_values):         """         pixel_va...

[View in documentation](modeling_tvlt.py_docs.md)

### `pixel_decoder_input`

Occurrences: 10

Context: ...store if return_dict else outputs[6]              pixel_decoder_input = self.encoder_to_decoder(                 pixel_...

[View in documentation](modeling_tvlt.py_docs.md)

### `pixel_decoder_outputs`

Occurrences: 2

Context: ...input + self.decoder_pixel_type_embed             pixel_decoder_outputs = self.decoder(pixel_decoder_input)             p...

[View in documentation](modeling_tvlt.py_docs.md)

### `pixel_embedding_output`

Occurrences: 6

Context: ...ot None else self.config.use_return_dict          pixel_embedding_output, pixel_mask = self.pixel_embeddings(pixel_values,...

[View in documentation](modeling_tvlt.py_docs.md)

### `pixel_embeddings`

Occurrences: 4

Context: ...onfig)         self.config = config          self.pixel_embeddings = TvltPixelEmbeddings(config)         self.audio_...

[View in documentation](modeling_tvlt.py_docs.md)

### `pixel_ids_restore`

Occurrences: 10

Context: ...hes are masked (1) and which are not (0).         pixel_ids_restore (`torch.LongTensor` of shape `(batch_size, pixel_...

[View in documentation](modeling_tvlt.py_docs.md)

### `pixel_label_masks`

Occurrences: 10

Context: ...he output of the last layer of the model.         pixel_label_masks (`torch.FloatTensor` of shape `(batch_size, pixel...

[View in documentation](modeling_tvlt.py_docs.md)

### `pixel_len_keep`

Occurrences: 2

Context: ...     if mask_pixel:             pixel_mask_noise, pixel_len_keep = generate_pixel_mask_noise(                 pixe...

[View in documentation](modeling_tvlt.py_docs.md)

### `pixel_logits`

Occurrences: 8

Context: ...):             Matching objective logits.         pixel_logits (`torch.FloatTensor` of shape             `(batch...

[View in documentation](modeling_tvlt.py_docs.md)

### `pixel_mae_head`

Occurrences: 2

Context: ...* self.config.num_image_channels             self.pixel_mae_head = TvltMAEHead(config, pixel_mae_output_dim)      ...

[View in documentation](modeling_tvlt.py_docs.md)

### `pixel_mae_loss`

Occurrences: 2

Context: ...)         return patchified_audio_values      def pixel_mae_loss(self, pixel_values, pixel_predictions, mask):    ...

[View in documentation](modeling_tvlt.py_docs.md)

### `pixel_mae_output_dim`

Occurrences: 2

Context: ...ch.zeros(1, 1, decoder_hidden_size))              pixel_mae_output_dim = self.config.image_patch_size[0] ** 2 * self.con...

[View in documentation](modeling_tvlt.py_docs.md)

### `pixel_mask`

Occurrences: 19

Context: ...one   def generate_pixel_mask_noise(pixel_values, pixel_mask=None, mask_ratio=0.75):     """Generate noise for...

[View in documentation](modeling_tvlt.py_docs.md)

### `pixel_mask_mixed`

Occurrences: 4

Context: ... [`TvltProcessor.__call__`] for details.          pixel_mask_mixed (`torch.FloatTensor` of shape `(batch_size, num_c...

[View in documentation](modeling_tvlt.py_docs.md)

### `pixel_mask_noise`

Occurrences: 2

Context: ...restore = None         if mask_pixel:             pixel_mask_noise, pixel_len_keep = generate_pixel_mask_noise(     ...

[View in documentation](modeling_tvlt.py_docs.md)

### `pixel_mask_ratio`

Occurrences: 1

Context: ...ut, pixel_mask=pixel_mask, mask_ratio=self.config.pixel_mask_ratio             )             pixel_embedding_output,...

[View in documentation](modeling_tvlt.py_docs.md)

### `pixel_mask_token`

Occurrences: 2

Context: ...decoder_hidden_size, bias=True)              self.pixel_mask_token = nn.Parameter(torch.zeros(1, 1, config.decoder_h...

[View in documentation](modeling_tvlt.py_docs.md)

### `pixel_num_channels`

Occurrences: 1

Context: ...size, pixel_patch_length, image_patch_size ** 3 * pixel_num_channels)`): Pixel reconstruction             logits.     ...

[View in documentation](modeling_tvlt.py_docs.md)

### `pixel_patch_length`

Occurrences: 3

Context: ...masks (`torch.FloatTensor` of shape `(batch_size, pixel_patch_length)`):             Tensor indicating which pixel pat...

[View in documentation](modeling_tvlt.py_docs.md)

### `pixel_pixel_length`

Occurrences: 1

Context: ...         loss = loss.mean(dim=-1)  # [batch_size, pixel_pixel_length], mean loss per patch         loss = (loss * mask...

[View in documentation](modeling_tvlt.py_docs.md)

### `pixel_predictions`

Occurrences: 2

Context: ...alues      def pixel_mae_loss(self, pixel_values, pixel_predictions, mask):         patchified_pixel_values = self.pa...

[View in documentation](modeling_tvlt.py_docs.md)

### `pixel_sequence_length`

Occurrences: 1

Context: ...state (`torch.FloatTensor` of shape `(batch_size, pixel_sequence_length, hidden_size)`):             Pixel sequence of hi...

[View in documentation](modeling_tvlt.py_docs.md)

### `pixel_sequence_output`

Occurrences: 5

Context: ...output = self.layernorm(sequence_output)          pixel_sequence_output = sequence_output[:, 1 : 1 + masked_pixel_len]   ...

[View in documentation](modeling_tvlt.py_docs.md)

### `pixel_values`

Occurrences: 31

Context: ...sor, ...]] = None   def generate_pixel_mask_noise(pixel_values, pixel_mask=None, mask_ratio=0.75):     """Genera...

[View in documentation](modeling_tvlt.py_docs.md)

### `pixel_values_mixed`

Occurrences: 8

Context: ...ssor.__call__`] for             details.          pixel_values_mixed (`torch.FloatTensor` of shape `(batch_size, num_f...

[View in documentation](modeling_tvlt.py_docs.md)

### `pooled_output`

Occurrences: 4

Context: ... first_token_tensor = hidden_states[:, 0]         pooled_output = self.dense(first_token_tensor)         pooled_o...

[View in documentation](modeling_tvlt.py_docs.md)

### `pos_embed_a`

Occurrences: 2

Context: ...length // config.audio_patch_size[1]         self.pos_embed_a = nn.Parameter(torch.zeros(1, self.num_patches //...

[View in documentation](modeling_tvlt.py_docs.md)

### `pos_embed_v`

Occurrences: 2

Context: ...fig.num_frames, config.hidden_size))         self.pos_embed_v = nn.Parameter(torch.zeros(1, self.num_patches_pe...

[View in documentation](modeling_tvlt.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_tvlt.py_docs.md)

### `prune_heads`

Occurrences: 1

Context: ...:             self.encoder.layer[layer].attention.prune_heads(heads)      @add_start_docstrings_to_model_forwar...

[View in documentation](modeling_tvlt.py_docs.md)

### `qkv_bias`

Occurrences: 3

Context: ...nfig.hidden_size, self.all_head_size, bias=config.qkv_bias)         self.key = nn.Linear(config.hidden_size,...

[View in documentation](modeling_tvlt.py_docs.md)

### `query_layer`

Occurrences: 2

Context: ...ose_for_scores(self.value(hidden_states))         query_layer = self.transpose_for_scores(mixed_query_layer)   ...

[View in documentation](modeling_tvlt.py_docs.md)

### `random_masking`

Occurrences: 3

Context: ...1 - mask_ratio))     return noise, len_keep   def random_masking(sequence, noise, len_keep, attention_masks=None):...

[View in documentation](modeling_tvlt.py_docs.md)

### `repeat_interleave`

Occurrences: 4

Context: ...eat(1, num_frames, 1)         embeddings += torch.repeat_interleave(self.temporal_embed[:, :num_frames], self.num_pat...

[View in documentation](modeling_tvlt.py_docs.md)

### `replace_return_docstrings`

Occurrences: 4

Context: ...art_docstrings_to_model_forward,     logging,     replace_return_docstrings, ) from .configuration_tvlt import TvltConfig   l...

[View in documentation](modeling_tvlt.py_docs.md)

### `return_dict`

Occurrences: 34

Context: ...alse,         output_hidden_states=False,         return_dict=True,     ):         all_hidden_states = () if ou...

[View in documentation](modeling_tvlt.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...t = processor(images, audio, sampling_rate=44100, return_tensors="pt")          >>> outputs = model(**input_dict) ...

[View in documentation](modeling_tvlt.py_docs.md)

### `sampling_rate`

Occurrences: 3

Context: ...        >>> input_dict = processor(images, audio, sampling_rate=44100, return_tensors="pt")          >>> outputs ...

[View in documentation](modeling_tvlt.py_docs.md)

### `self_attention_outputs`

Occurrences: 3

Context: ...tion_mask=None, output_attentions=False):         self_attention_outputs = self.attention(             self.layernorm_befo...

[View in documentation](modeling_tvlt.py_docs.md)

### `self_outputs`

Occurrences: 3

Context: ...tion_mask=None, output_attentions=False):         self_outputs = self.attention(hidden_states, attention_mask, o...

[View in documentation](modeling_tvlt.py_docs.md)

### `seq_len`

Occurrences: 11

Context: ...rate noise for audio masking."""      batch_size, seq_len = pixel_values.shape[:2]     noise = torch.rand((...

[View in documentation](modeling_tvlt.py_docs.md)

### `seq_len_dim`

Occurrences: 1

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = TvltAttention(config...

[View in documentation](modeling_tvlt.py_docs.md)

### `seq_length`

Occurrences: 4

Context: ...states` (patch embeddings) of shape `(batch_size, seq_length, hidden_size)` to be consumed by a     Transforme...

[View in documentation](modeling_tvlt.py_docs.md)

### `sequence_length`

Occurrences: 10

Context: ...state (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):             Sequence of hidden-s...

[View in documentation](modeling_tvlt.py_docs.md)

### `sequence_masked`

Occurrences: 2

Context: ...bset     ids_keep = ids_shuffle[:, :len_keep]     sequence_masked = torch.gather(sequence, dim=1, index=ids_keep.un...

[View in documentation](modeling_tvlt.py_docs.md)

### `sequence_output`

Occurrences: 11

Context: ...       return_dict=return_dict,         )         sequence_output = encoder_outputs[0]         if self.layernorm is...

[View in documentation](modeling_tvlt.py_docs.md)

### `spectrogram_length`

Occurrences: 3

Context: ...self, config):         super().__init__()         spectrogram_length, frequency_length, patch_size = (             con...

[View in documentation](modeling_tvlt.py_docs.md)

### `spectrogram_size`

Occurrences: 11

Context: ...g.num_audio_channels, config.hidden_size          spectrogram_size = (spectrogram_length, frequency_length)         ...

[View in documentation](modeling_tvlt.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...= "tvlt"     main_input_name = "pixel_values"     supports_gradient_checkpointing = True   TVLT_START_DOCSTRING = r"""     This mod...

[View in documentation](modeling_tvlt.py_docs.md)

### `task_mae`

Occurrences: 5

Context: ...task_matching = config.task_matching         self.task_mae = config.task_mae         if not (self.task_match...

[View in documentation](modeling_tvlt.py_docs.md)

### `task_matching`

Occurrences: 5

Context: ...onfig)         self.config = config          self.task_matching = config.task_matching         self.task_mae = co...

[View in documentation](modeling_tvlt.py_docs.md)

### `temporal_embed`

Occurrences: 2

Context: ...rch.zeros(1, 1, config.hidden_size))         self.temporal_embed = nn.Parameter(torch.zeros(1, config.num_frames, ...

[View in documentation](modeling_tvlt.py_docs.md)

### `torch`

Occurrences: 127

Context: ...aclass from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_tvlt.py_docs.md)

### `torch.nn`

Occurrences: 3

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_tvlt.py_docs.md)

### `total_loss`

Occurrences: 5

Context: ...not None else self.config.use_return_dict         total_loss = 0.0          if self.task_matching:            ...

[View in documentation](modeling_tvlt.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...    Examples:          ```python         >>> from transformers import TvltProcessor, TvltModel         >>> impor...

[View in documentation](modeling_tvlt.py_docs.md)

### `transpose_for_scores`

Occurrences: 4

Context: ...out(config.attention_probs_dropout_prob)      def transpose_for_scores(self, x):         new_x_shape = x.size()[:-1] + (...

[View in documentation](modeling_tvlt.py_docs.md)

### `turns`

Occurrences: 2

Context: ...atchEmbeddings(nn.Module):     """     This class turns `pixel_values` of shape `(batch_size, num_channel...

[View in documentation](modeling_tvlt.py_docs.md)

### `type_embed_a`

Occurrences: 2

Context: ...= self.patch_embeddings.num_patches          self.type_embed_a = nn.Parameter(torch.zeros(1, 1, config.hidden_si...

[View in documentation](modeling_tvlt.py_docs.md)

### `type_embed_v`

Occurrences: 2

Context: ...ch_embeddings.num_patches_per_image          self.type_embed_v = nn.Parameter(torch.zeros(1, 1, config.hidden_si...

[View in documentation](modeling_tvlt.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t deepcopy from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_tvlt.py_docs.md)

### `use_mean_pooling`

Occurrences: 1

Context: ...ros(1, 1, config.hidden_size))          if config.use_mean_pooling:             self.layernorm = None         else: ...

[View in documentation](modeling_tvlt.py_docs.md)

### `use_return_dict`

Occurrences: 3

Context: ..._dict if return_dict is not None else self.config.use_return_dict          pixel_embedding_output, pixel_mask = sel...

[View in documentation](modeling_tvlt.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ...spose_for_scores(self.key(hidden_states))         value_layer = self.transpose_for_scores(self.value(hidden_sta...

[View in documentation](modeling_tvlt.py_docs.md)

### `with`

Occurrences: 12

Context: ... # you may not use this file except in compliance with the License. # You may obtain a copy of the Licen...

[View in documentation](modeling_tvlt.py_docs.md)

