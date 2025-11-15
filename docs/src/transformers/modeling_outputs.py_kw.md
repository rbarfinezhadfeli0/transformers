# Keywords: modeling_outputs.py

**File**: `src/transformers/modeling_outputs.py`
**Keywords extracted**: 103

---

## Keyword Index

### `BackboneOutput`

Occurrences: 1

Context: ...orch.FloatTensor, ...]] = None   @dataclass class BackboneOutput(ModelOutput):     """     Base class for outputs ...

[View in documentation](modeling_outputs.py_docs.md)

### `BaseModelOutput`

Occurrences: 1

Context: ...from .utils import ModelOutput   @dataclass class BaseModelOutput(ModelOutput):     """     Base class for model's ...

[View in documentation](modeling_outputs.py_docs.md)

### `BaseModelOutputWithCrossAttentions`

Occurrences: 1

Context: ...orch.FloatTensor, ...]] = None   @dataclass class BaseModelOutputWithCrossAttentions(ModelOutput):     """     Base class for model's ...

[View in documentation](modeling_outputs.py_docs.md)

### `BaseModelOutputWithNoAttention`

Occurrences: 1

Context: ...orch.FloatTensor, ...]] = None   @dataclass class BaseModelOutputWithNoAttention(ModelOutput):     """     Base class for model's ...

[View in documentation](modeling_outputs.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 1

Context: ...orch.FloatTensor, ...]] = None   @dataclass class BaseModelOutputWithPast(ModelOutput):     """     Base class for model's ...

[View in documentation](modeling_outputs.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 1

Context: ...orch.FloatTensor, ...]] = None   @dataclass class BaseModelOutputWithPastAndCrossAttentions(ModelOutput):     """     Base class for model's ...

[View in documentation](modeling_outputs.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 1

Context: ...orch.FloatTensor, ...]] = None   @dataclass class BaseModelOutputWithPooling(ModelOutput):     """     Base class for model's ...

[View in documentation](modeling_outputs.py_docs.md)

### `BaseModelOutputWithPoolingAndCrossAttentions`

Occurrences: 1

Context: ...orch.FloatTensor, ...]] = None   @dataclass class BaseModelOutputWithPoolingAndCrossAttentions(ModelOutput):     """     Base class for model's ...

[View in documentation](modeling_outputs.py_docs.md)

### `BaseModelOutputWithPoolingAndNoAttention`

Occurrences: 1

Context: ...orch.FloatTensor, ...]] = None   @dataclass class BaseModelOutputWithPoolingAndNoAttention(ModelOutput):     """     Base class for model's ...

[View in documentation](modeling_outputs.py_docs.md)

### `BaseModelOutputWithPoolingAndProjection`

Occurrences: 1

Context: ...orch.FloatTensor, ...]] = None   @dataclass class BaseModelOutputWithPoolingAndProjection(ModelOutput):     """     Base class for model's ...

[View in documentation](modeling_outputs.py_docs.md)

### `Cache`

Occurrences: 31

Context: ... Optional  import torch  from .cache_utils import Cache, EncoderDecoderCache from .utils import ModelOutp...

[View in documentation](modeling_outputs.py_docs.md)

### `DepthEstimatorOutput`

Occurrences: 1

Context: ...orch.FloatTensor, ...]] = None   @dataclass class DepthEstimatorOutput(ModelOutput):     """     Base class for outputs ...

[View in documentation](modeling_outputs.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 28

Context: ...al  import torch  from .cache_utils import Cache, EncoderDecoderCache from .utils import ModelOutput   @dataclass class...

[View in documentation](modeling_outputs.py_docs.md)

### `FloatTensor`

Occurrences: 563

Context: ...ons.      Args:         last_hidden_state (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_s...

[View in documentation](modeling_outputs.py_docs.md)

### `FutureWarning`

Occurrences: 1

Context: ... retrieve the final output instead.",             FutureWarning,         )         return self.reconstruction ...

[View in documentation](modeling_outputs.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modeling_outputs.py_docs.md)

### `ImageClassifierOutput`

Occurrences: 1

Context: ...orch.FloatTensor, ...]] = None   @dataclass class ImageClassifierOutput(ModelOutput):     """     Base class for outputs ...

[View in documentation](modeling_outputs.py_docs.md)

### `ImageClassifierOutputWithNoAttention`

Occurrences: 1

Context: ...orch.FloatTensor, ...]] = None   @dataclass class ImageClassifierOutputWithNoAttention(ModelOutput):     """     Base class for outputs ...

[View in documentation](modeling_outputs.py_docs.md)

### `ImageSuperResolutionOutput`

Occurrences: 1

Context: ...orch.FloatTensor, ...]] = None   @dataclass class ImageSuperResolutionOutput(ModelOutput):     """     Base class for outputs ...

[View in documentation](modeling_outputs.py_docs.md)

### `MaskedImageModelingOutput`

Occurrences: 1

Context: ...onal[torch.FloatTensor] = None   @dataclass class MaskedImageModelingOutput(ModelOutput):     """     Base class for outputs ...

[View in documentation](modeling_outputs.py_docs.md)

### `ModelOutput`

Occurrences: 44

Context: ...ort Cache, EncoderDecoderCache from .utils import ModelOutput   @dataclass class BaseModelOutput(ModelOutput): ...

[View in documentation](modeling_outputs.py_docs.md)

### `MoeModelOutputWithPast`

Occurrences: 1

Context: ...ple[torch.FloatTensor]] = None   @dataclass class MoeModelOutputWithPast(ModelOutput):     """     Base class for model's ...

[View in documentation](modeling_outputs.py_docs.md)

### `MultipleChoiceModelOutput`

Occurrences: 1

Context: ...orch.FloatTensor, ...]] = None   @dataclass class MultipleChoiceModelOutput(ModelOutput):     """     Base class for outputs ...

[View in documentation](modeling_outputs.py_docs.md)

### `NextSentencePredictorOutput`

Occurrences: 1

Context: ...ple[torch.FloatTensor]] = None   @dataclass class NextSentencePredictorOutput(ModelOutput):     """     Base class for outputs ...

[View in documentation](modeling_outputs.py_docs.md)

### `Optional`

Occurrences: 243

Context: ...m dataclasses import dataclass from typing import Optional  import torch  from .cache_utils import Cache, En...

[View in documentation](modeling_outputs.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 1

Context: ...orch.FloatTensor, ...]] = None   @dataclass class QuestionAnsweringModelOutput(ModelOutput):     """     Base class for outputs ...

[View in documentation](modeling_outputs.py_docs.md)

### `SemanticSegmenterOutput`

Occurrences: 1

Context: ...orch.FloatTensor, ...]] = None   @dataclass class SemanticSegmenterOutput(ModelOutput):     """     Base class for outputs ...

[View in documentation](modeling_outputs.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 1

Context: ...orch.FloatTensor, ...]] = None   @dataclass class SequenceClassifierOutput(ModelOutput):     """     Base class for outputs ...

[View in documentation](modeling_outputs.py_docs.md)

### `SequenceClassifierOutputWithPast`

Occurrences: 1

Context: ...orch.FloatTensor, ...]] = None   @dataclass class SequenceClassifierOutputWithPast(ModelOutput):     """     Base class for outputs ...

[View in documentation](modeling_outputs.py_docs.md)

### `SoftMax`

Occurrences: 20

Context: ...ing head (scores for each vocabulary token before SoftMax).         past_key_values (`Cache`, *optional*, r...

[View in documentation](modeling_outputs.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 1

Context: ...orch.FloatTensor, ...]] = None   @dataclass class TokenClassifierOutput(ModelOutput):     """     Base class for outputs ...

[View in documentation](modeling_outputs.py_docs.md)

### `add_cross_attention`

Occurrences: 4

Context: ...eturned when `output_attentions=True` and `config.add_cross_attention=True` is passed or when `config.output_attentions...

[View in documentation](modeling_outputs.py_docs.md)

### `add_router_probs`

Occurrences: 9

Context: ...put_router_logits=True` is passed or when `config.add_router_probs=True`):             Tuple of `torch.FloatTensor` ...

[View in documentation](modeling_outputs.py_docs.md)

### `aux_loss`

Occurrences: 6

Context: ...           z_loss for the sparse modules.         aux_loss (`torch.FloatTensor`, *optional*, returned when `...

[View in documentation](modeling_outputs.py_docs.md)

### `batch_size`

Occurrences: 201

Context: ...last_hidden_state (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):             Seq...

[View in documentation](modeling_outputs.py_docs.md)

### `bool_masked_pos`

Occurrences: 1

Context: ...nsor` of shape `(1,)`, *optional*, returned when `bool_masked_pos` is provided):             Reconstruction loss.  ...

[View in documentation](modeling_outputs.py_docs.md)

### `cache_utils`

Occurrences: 20

Context: ... from typing import Optional  import torch  from .cache_utils import Cache, EncoderDecoderCache from .utils imp...

[View in documentation](modeling_outputs.py_docs.md)

### `class`

Occurrences: 85

Context: ...Cache from .utils import ModelOutput   @dataclass class BaseModelOutput(ModelOutput):     """     Base cl...

[View in documentation](modeling_outputs.py_docs.md)

### `conv_dim`

Occurrences: 1

Context: ...atTensor` of shape `(batch_size, sequence_length, conv_dim[-1])`):             Sequence of extracted feature...

[View in documentation](modeling_outputs.py_docs.md)

### `cross_attentions`

Occurrences: 28

Context: ... in the self-attention             heads.         cross_attentions (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_outputs.py_docs.md)

### `dataclass`

Occurrences: 44

Context: ...License.  import warnings from dataclasses import dataclass from typing import Optional  import torch  from ....

[View in documentation](modeling_outputs.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...itations under the License.  import warnings from dataclasses import dataclass from typing import Optional  imp...

[View in documentation](modeling_outputs.py_docs.md)

### `decoder_attentions`

Occurrences: 18

Context: ...s the optional initial embedding outputs.         decoder_attentions (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_outputs.py_docs.md)

### `decoder_aux_loss`

Occurrences: 1

Context: ..._aux_loss: Optional[torch.FloatTensor] = None     decoder_aux_loss: Optional[torch.FloatTensor] = None     past_key_...

[View in documentation](modeling_outputs.py_docs.md)

### `decoder_hidden_states`

Occurrences: 18

Context: ...` input) to speed up sequential decoding.         decoder_hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_outputs.py_docs.md)

### `decoder_router_logits`

Occurrences: 4

Context: ... in the             self-attention heads.         decoder_router_logits (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_outputs.py_docs.md)

### `decoder_z_loss`

Occurrences: 1

Context: ...er_z_loss: Optional[torch.FloatTensor] = None     decoder_z_loss: Optional[torch.FloatTensor] = None     encoder_a...

[View in documentation](modeling_outputs.py_docs.md)

### `encoder_attentions`

Occurrences: 18

Context: ...s the optional initial embedding outputs.         encoder_attentions (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_outputs.py_docs.md)

### `encoder_aux_loss`

Occurrences: 1

Context: ...er_z_loss: Optional[torch.FloatTensor] = None     encoder_aux_loss: Optional[torch.FloatTensor] = None     decoder_a...

[View in documentation](modeling_outputs.py_docs.md)

### `encoder_hidden_states`

Occurrences: 18

Context: ...e last layer of the encoder of the model.         encoder_hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_outputs.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 18

Context: ...ted average in the cross-attention heads.         encoder_last_hidden_state (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_outputs.py_docs.md)

### `encoder_router_logits`

Occurrences: 4

Context: ... in the             self-attention heads.         encoder_router_logits (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_outputs.py_docs.md)

### `encoder_z_loss`

Occurrences: 1

Context: ...   logits: Optional[torch.FloatTensor] = None     encoder_z_loss: Optional[torch.FloatTensor] = None     decoder_z...

[View in documentation](modeling_outputs.py_docs.md)

### `end_logits`

Occurrences: 4

Context: ...      Span-start scores (before SoftMax).         end_logits (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_outputs.py_docs.md)

### `extract_features`

Occurrences: 2

Context: ...he output of the last layer of the model.         extract_features (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_outputs.py_docs.md)

### `feature_maps`

Occurrences: 2

Context: ...lass for outputs of backbones.      Args:         feature_maps (`tuple(torch.FloatTensor)` of shape `(batch_size...

[View in documentation](modeling_outputs.py_docs.md)

### `from`

Occurrences: 9

Context: ...# limitations under the License.  import warnings from dataclasses import dataclass from typing import O...

[View in documentation](modeling_outputs.py_docs.md)

### `future_values`

Occurrences: 1

Context: ...or` of shape `(1,)`, *optional*, returned when a `future_values` is provided):             Distributional loss.  ...

[View in documentation](modeling_outputs.py_docs.md)

### `hidden_size`

Occurrences: 80

Context: ...atTensor` of shape `(batch_size, sequence_length, hidden_size)`):             Sequence of hidden-states at the ...

[View in documentation](modeling_outputs.py_docs.md)

### `hidden_states`

Occurrences: 66

Context: ...he output of the last layer of the model.         hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_outputs.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ... the second dimension of the input tensors. (see *input_ids* above).              Classification scores (befo...

[View in documentation](modeling_outputs.py_docs.md)

### `input_size`

Occurrences: 5

Context: ...Tensor` of shape `(batch_size,)` or `(batch_size, input_size)`, *optional*):             Shift values of each ...

[View in documentation](modeling_outputs.py_docs.md)

### `is_encoder_decoder`

Occurrences: 5

Context: ...tion blocks and optionally if             `config.is_encoder_decoder=True` in the cross-attention blocks) that can be ...

[View in documentation](modeling_outputs.py_docs.md)

### `kv_cache`

Occurrences: 19

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).              Contains pre-computed hidden-state...

[View in documentation](modeling_outputs.py_docs.md)

### `last_hidden_state`

Occurrences: 32

Context: ... hidden states and attentions.      Args:         last_hidden_state (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_outputs.py_docs.md)

### `logits`

Occurrences: 46

Context: ...odeling loss (for next-token prediction).         logits (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_outputs.py_docs.md)

### `logits_height`

Occurrences: 1

Context: ...Tensor` of shape `(batch_size, config.num_labels, logits_height, logits_width)`):             Classification scor...

[View in documentation](modeling_outputs.py_docs.md)

### `logits_width`

Occurrences: 1

Context: ...e `(batch_size, config.num_labels, logits_height, logits_width)`):             Classification scores for each pi...

[View in documentation](modeling_outputs.py_docs.md)

### `next_sentence_label`

Occurrences: 1

Context: ...nsor` of shape `(1,)`, *optional*, returned when `next_sentence_label` is provided):             Next sequence predicti...

[View in documentation](modeling_outputs.py_docs.md)

### `num_bins`

Occurrences: 1

Context: ...atTensor` of shape `(batch_size, sequence_length, num_bins)`):             The predicted spectrogram.       ...

[View in documentation](modeling_outputs.py_docs.md)

### `num_channels`

Occurrences: 10

Context: ...state (`torch.FloatTensor` of shape `(batch_size, num_channels, height, width)`):             Sequence of hidden...

[View in documentation](modeling_outputs.py_docs.md)

### `num_choices`

Occurrences: 2

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, num_choices)`):             *num_choices* is the second dimen...

[View in documentation](modeling_outputs.py_docs.md)

### `num_experts`

Occurrences: 9

Context: ...ch layer) of shape `(batch_size, sequence_length, num_experts)`.              Router logits of the encoder mode...

[View in documentation](modeling_outputs.py_docs.md)

### `num_heads`

Occurrences: 62

Context: ...nsor` (one for each layer) of shape `(batch_size, num_heads, sequence_length,             sequence_length)`. ...

[View in documentation](modeling_outputs.py_docs.md)

### `num_labels`

Occurrences: 19

Context: ...          Classification (or regression if config.num_labels==1) loss.         logits (`torch.FloatTensor` of ...

[View in documentation](modeling_outputs.py_docs.md)

### `num_params`

Occurrences: 1

Context: ....FloatTensor` of shape `(batch_size, num_samples, num_params)`):             Parameters of the chosen distribu...

[View in documentation](modeling_outputs.py_docs.md)

### `num_samples`

Occurrences: 3

Context: ...arams (`torch.FloatTensor` of shape `(batch_size, num_samples, num_params)`):             Parameters of the cho...

[View in documentation](modeling_outputs.py_docs.md)

### `output_attentions`

Occurrences: 126

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_attentions=True` is passed or when `config.output_attentions...

[View in documentation](modeling_outputs.py_docs.md)

### `output_hidden_states`

Occurrences: 102

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_hidden_states=True` is passed or when `config.output_hidden_sta...

[View in documentation](modeling_outputs.py_docs.md)

### `output_router_logits`

Occurrences: 5

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_router_logits=True` is passed or when `config.add_router_probs=...

[View in documentation](modeling_outputs.py_docs.md)

### `output_router_probs`

Occurrences: 8

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_router_probs=True` and `config.add_router_probs=True` is passe...

[View in documentation](modeling_outputs.py_docs.md)

### `past_key_values`

Occurrences: 63

Context: ... of the last layer of the model.              If `past_key_values` is used only the last hidden-state of the sequen...

[View in documentation](modeling_outputs.py_docs.md)

### `patch_size`

Occurrences: 6

Context: ... the output of each layer) of shape `(batch_size, patch_size, hidden_size)`.              Hidden-states of the...

[View in documentation](modeling_outputs.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...ned do not necessarily have the same size as the `pixel_values` passed as inputs. This is             to avoid d...

[View in documentation](modeling_outputs.py_docs.md)

### `pooler_output`

Occurrences: 8

Context: ...he output of the last layer of the model.         pooler_output (`torch.FloatTensor` of shape `(batch_size, hidde...

[View in documentation](modeling_outputs.py_docs.md)

### `predicted_depth`

Occurrences: 2

Context: ...regression if config.num_labels==1) loss.         predicted_depth (`torch.FloatTensor` of shape `(batch_size, heigh...

[View in documentation](modeling_outputs.py_docs.md)

### `prediction_length`

Occurrences: 2

Context: ....FloatTensor` of shape `(batch_size, num_samples, prediction_length)` or `(batch_size, num_samples, prediction_length...

[View in documentation](modeling_outputs.py_docs.md)

### `project_dim`

Occurrences: 1

Context: ... `torch.FloatTensor` of shape `(batch_size,config.project_dim)`.              Text embeddings before the projec...

[View in documentation](modeling_outputs.py_docs.md)

### `projection_state`

Occurrences: 2

Context: ... in the self-attention             heads.         projection_state (`tuple(torch.FloatTensor)`, returned when `outpu...

[View in documentation](modeling_outputs.py_docs.md)

### `router_logits`

Occurrences: 8

Context: ...         aux_loss for the sparse modules.         router_logits (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_outputs.py_docs.md)

### `router_probs`

Occurrences: 4

Context: ... in the self-attention             heads.         router_probs (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_outputs.py_docs.md)

### `sequence_length`

Occurrences: 212

Context: ...state (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):             Sequence of hidden-s...

[View in documentation](modeling_outputs.py_docs.md)

### `start_logits`

Occurrences: 4

Context: ...-Entropy for the start and end positions.         start_logits (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_outputs.py_docs.md)

### `static_features`

Occurrences: 4

Context: ...o rescale back to the original magnitude.         static_features (`torch.FloatTensor` of shape `(batch_size, featu...

[View in documentation](modeling_outputs.py_docs.md)

### `torch`

Occurrences: 564

Context: ...ort dataclass from typing import Optional  import torch  from .cache_utils import Cache, EncoderDecoderCa...

[View in documentation](modeling_outputs.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t warnings from dataclasses import dataclass from typing import Optional  import torch  from .cache_utils ...

[View in documentation](modeling_outputs.py_docs.md)

### `use_cache`

Occurrences: 38

Context: ...t_key_values (`Cache`, *optional*, returned when `use_cache=True` is passed or when `config.use_cache=True`):...

[View in documentation](modeling_outputs.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...r` of shape `(batch_size, sequence_length, config.vocab_size)`):             Prediction scores of the language...

[View in documentation](modeling_outputs.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...ions and # limitations under the License.  import warnings from dataclasses import dataclass from typing imp...

[View in documentation](modeling_outputs.py_docs.md)

### `xvector_output_dim`

Occurrences: 2

Context: ...`torch.FloatTensor` of shape `(batch_size, config.xvector_output_dim)`):             Classification hidden states befo...

[View in documentation](modeling_outputs.py_docs.md)

### `z_loss`

Occurrences: 8

Context: ... in the self-attention             heads.         z_loss (`torch.FloatTensor`, *optional*, returned when `...

[View in documentation](modeling_outputs.py_docs.md)

